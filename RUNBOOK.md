# Runbook

Alle Läufe in der Reihenfolge, in der sie nötig sind. Die Befehle werden aus
der **Repo-Wurzel** ausgeführt (`pure-data/`). Was ein Skript im Einzelnen tut,
steht im Abschnitt „Using the scripts" der [README](README.md).

## 0. Einmalige Voraussetzungen

```bash
# Werkzeuge (macOS)
brew install jq librsvg            # jq für JSON, librsvg nur für den Fallback-Renderer
cargo install pdtk                 # Parser für Pd-Patches (crates.io, 0.6.5)
python3 -V                         # 3.9+ reicht

# Ghostscript (nicht mehr Teil von macOS) — entweder Systempaket …
brew install ghostscript
# … oder eine mitgelieferte Installation außerhalb des Repos:
#   ../../tools/gs-env/bin/gs   (wird automatisch gefunden)
# Sonst explizit:  export GS=/pfad/zu/gs
```

## 1. Ein neues External aufnehmen

```bash
# Quellen in den Ordner legen; der Ordnername ist der Slug und erscheint in allen URLs
rsync -a ~/pd-inventory/externals/<Projekt>-main/ externals/<slug>/

# external.json anlegen: Titel, Autor, Upstream-Repository, Lizenz
# (siehe externals/lct/external.json als Vorlage)

# Patches in Pure Data drucken ("paste the subpatch to print as ps.pd"),
# die PostScript-Dateien landen als <patch>.pd.ps neben den Patches.
# Sie sind bewusst NICHT im Repo (.gitignore: *.ps) — nur lokal als Vorlage.
```

## 2. Erzeugen

```bash
./pd-externals-build-all.sh                 # pdf, json, md für alle Externals
EXTERNAL=lct ./pd-externals-build-all.sh    # nur eines
OUT_DIR=staging ./pd-externals-build-all.sh # in einen Staging-Ordner statt daneben

# doc-Baum: Markdown je Patch und die zentrale Klassenreferenz
./doc-to-md.sh
./doc-classes-md.sh
./externals-index.sh        # externals/README.md mit Autor und Upstream-Repo

# Einzelne Schritte, wenn nur eines nötig ist:
EXTERNAL=lct ./pd-externals-to-json.sh
EXTERNAL=lct ./pd-externals-to-md.sh
EXTERNAL=lct ./pd-externals-ps2pdf.sh
```

Optionen, die man beim Erzeugen braucht:

| Aufruf | Wirkung |
|---|---|
| `FORCE_PDF=1 ./pd-externals-build-all.sh` | vorhandene PDFs neu aus den `.ps` erzeugen |
| `SKIP_EXISTING=1 ./pd-externals-ps2pdf.sh` | vorhandene PDFs behalten (Standard in build-all) |
| `SLIM=1 EXTERNAL=lct ./pd-externals-to-md.sh` | schlanke MD für Indizes (ohne Objekt-/Klassenliste, kurze Kette) |
| `WITH_CLASSES=0 EXTERNAL=lct ./pd-externals-to-md.sh` | volle MD, aber ohne Klassenliste |
| `MAX_TRACE_LINES_FULL=200 ./doc-to-md.sh` | längere Ablauf-Ketten in der Lesefassung |

## 3. Prüfen

```bash
./check-corpus.py          # Vollständigkeit und Integrität aller Patches
./check-corpus.py --quiet  # nur Fehler
```

Meldet als Fehler: fehlende `.json`/`.md`, veraltete `.pd.txt`-Kopien,
ungültiges JSON, falsche Schlüsselreihenfolge, fehlende `## Ablauf`-Sektion und
unausgeglichene Code-Fences. Fehlende PDFs sind Warnungen.

```bash
# Zusätzlich: erzeugt ein zweiter Lauf wirklich dasselbe?
git status --short          # sollte leer sein
```

## 4. Veröffentlichen

```bash
git add -A
git commit -m "<was sich geändert hat>"
git push origin main
```

## 5. Nach dem Push

GitHub Pages baut automatisch; das dauert etwa eine Minute. Danach prüfen:

```bash
curl -s -o /dev/null -w '%{http_code}\n' \
  https://einkilometer.github.io/pure-data/externals/lct/ramp-help.pdf
curl -s -o /dev/null -w '%{http_code}\n' \
  https://einkilometer.github.io/pure-data/doc/5.reference/metro-help.pd
```

Die Links in den JSON zeigen auf `github.com/…/tree/main/…` und leiten auf die
Blob-Ansicht um; ein `curl -L` braucht es nur, wenn man den Endstatus sehen will.

## 6. Automatik

| Workflow | Auslöser | Inhalt |
|---|---|---|
| `.github/workflows/validate.yml` | Push, Pull Request | `bash -n` über alle Skripte, `py_compile`, `check-corpus.py` |
| `.github/workflows/regenerate.yml` | manuell, monatlich | installiert `pdtk` und Ghostscript, erzeugt alles neu und schlägt fehl, wenn der committete Stand abweicht |

## 7. Bekannte Eigenheiten

* Seit 12/2026 gibt es keine `.pd.txt`-Kopien mehr — Arcana nimmt `.pd` direkt.
  Die Skripte `pd-externals-to-txt.sh` und `doc-to-pdtxt.sh` sind entfallen.
* Die `.ps`-Dateien sind nicht im Repo. Ein frischer Clone hat also keine
  Druckvorlagen; die PDFs selbst liegen aber bei, und `build-all` überspringt
  die PDF-Stufe, wenn keine `.ps` da sind.
* Ghostscript schreibt nicht byte-deterministisch (Zeitstempel im PDF). Deshalb
  bleiben vorhandene PDFs liegen; `FORCE_PDF=1` erzeugt sie neu und macht den
  Arbeitsbaum „schmutzig", obwohl der Inhalt gleich ist.
* `pdtk` kann unter Last sporadisch scheitern; `pd-trace.py` versucht es einmal
  erneut. Bleibt eine Datei trotzdem leer, meldet `check-corpus.py` sie.
* Ein abgebrochener Lauf (Stromausfall, Crash) kann eine Datei halb schreiben.
  Nach jedem Abbruch: `./check-corpus.py` und ein zweiter Lauf mit
  `git status --short`.
