#!/usr/bin/env python3
"""
check-corpus.py — prüft den erzeugten Doku-Bestand auf Vollständigkeit und
Integrität. Gedacht für den lokalen Lauf nach jedem Durchgang und für CI.

Geprüft wird pro Patch in jedem External (externals/<slug>/) und in doc/:
  * <patch>.pd.txt existiert und ist byte-identisch zur <patch>.pd
  * <patch>.json ist gültig, hat "online_pdf" als ersten Schlüssel und "objects"
  * <patch>.md enthält "## Ablauf", hat ausgeglichene Code-Fences und keinen
    "_(nicht erzeugt)_"-Platzhalter
  * die drei Links im JSON zeigen auf vorhandene Dateien
    (fehlende PDFs sind Warnungen, keine Fehler)

Zusätzlich: keine alten <patch>.txt-Duplikate mehr, keine unerwarteten Reste.

Aufruf:
    ./check-corpus.py            # Zusammenfassung
    ./check-corpus.py --quiet    # nur Fehler
Rückgabewert: 0 = alles in Ordnung, 1 = mindestens ein Fehler.
"""

import glob
import json
import os
import sys

FEHLER = []
WARNUNGEN = []


def fehler(ort, text):
    FEHLER.append(f"{ort}: {text}")


def warnung(ort, text):
    WARNUNGEN.append(f"{ort}: {text}")


def pruefe_patch(pd):
    stamm = pd[:-3]
    ort = os.path.relpath(pd)

    # 1) Patch-Text
    txt = stamm + ".pd.txt"
    if not os.path.exists(txt):
        fehler(ort, "kein .pd.txt")
    else:
        with open(pd, "rb") as a, open(txt, "rb") as b:
            if a.read() != b.read():
                fehler(ort, ".pd.txt ist nicht byte-identisch zur .pd")

    # 2) JSON
    js = stamm + ".json"
    if not os.path.exists(js):
        fehler(ort, "kein .json")
    else:
        try:
            daten = json.load(open(js, encoding="utf-8"))
        except Exception as ausnahme:
            fehler(ort, f".json nicht lesbar ({ausnahme})")
            daten = None
        if daten is not None:
            schluessel = list(daten)
            if not schluessel or schluessel[0] != "online_pdf":
                fehler(ort, f"erster JSON-Schlüssel ist {schluessel[0] if schluessel else '—'} statt online_pdf")
            if "objects" not in daten:
                fehler(ort, ".json ohne objects")
            for feld, endung in (("online_pdf", ".pdf"),
                                 ("online_patch", ".pd"),
                                 ("source_file", ".pd.txt")):
                ziel = daten.get(feld, "").split("#")[0].split("/")
                # Lokal prüfen: der Pfad endet auf <patch><endung>
                if not ziel or not ziel[-1].endswith(endung):
                    fehler(ort, f"{feld} verweist nicht auf eine {endung}-Datei")
                    continue
                lokal = stamm + endung
                if endung == ".pdf":
                    if not os.path.exists(lokal):
                        warnung(ort, "kein PDF daneben (online_pdf zeigt ins Leere)")
                elif not os.path.exists(lokal):
                    fehler(ort, f"{feld}-Ziel fehlt lokal ({os.path.basename(lokal)})")

    # 3) Markdown
    md = stamm + ".md"
    if not os.path.exists(md):
        fehler(ort, "kein .md")
    else:
        inhalt = open(md, encoding="utf-8").read()
        if "## Ablauf" not in inhalt:
            fehler(ort, ".md ohne '## Ablauf'")
        if "_(nicht erzeugt)_" in inhalt:
            fehler(ort, ".md mit Platzhalter '_(nicht erzeugt)_'")
        if inhalt.count("```") % 2:
            fehler(ort, ".md mit unausgeglichenen Code-Fences")
        if not inhalt.endswith("\n"):
            warnung(ort, ".md endet ohne Zeilenumbruch")


def main():
    still = "--quiet" in sys.argv

    if not os.path.isdir("externals") and not os.path.isdir("doc"):
        print("Bitte aus der Repo-Wurzel starten (externals/ und/oder doc/ erwartet).")
        return 2

    patches = sorted(glob.glob("externals/*/**/*.pd", recursive=True)
                     + glob.glob("doc/**/*.pd", recursive=True))

    for pd in patches:
        pruefe_patch(pd)

    # alte <patch>.txt-Duplikate (Schema vor der Umbenennung)
    for txt in glob.glob("externals/*/**/*.txt", recursive=True) + glob.glob("doc/**/*.txt", recursive=True):
        if txt.endswith(".pd.txt"):
            continue
        if os.path.exists(txt[:-4] + ".pd"):
            fehler(os.path.relpath(txt), "alte .txt-Kopie neben der .pd (Schema: .pd.txt)")

    if not still:
        print(f"Patches geprüft: {len(patches)}")
        print(f"Fehler:          {len(FEHLER)}")
        print(f"Warnungen:       {len(WARNUNGEN)}")

    for eintrag in FEHLER:
        print(f"FEHLER   {eintrag}")
    if not still:
        for eintrag in WARNUNGEN[:20]:
            print(f"WARNUNG  {eintrag}")
        if len(WARNUNGEN) > 20:
            print(f"WARNUNG  … {len(WARNUNGEN) - 20} weitere")

    return 1 if FEHLER else 0


if __name__ == "__main__":
    sys.exit(main())
