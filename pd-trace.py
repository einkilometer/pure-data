#!/usr/bin/env python3
"""
pd-trace.py — erzeugt aus einem Pd-Patch die Markdown-Sektion "## Ablauf".

Idee: Das JSON eines Patches enthält Knoten als Indizes und Kanten als
Zahlenpaare. Ein Sprachmodell muss daraus erst die Struktur rekonstruieren —
genau dort entstehen Reasoning-Schleifen. Diese Sektion liefert stattdessen:

  * benannte Knoten (Klassenname + Argumente + GUI-Label), nicht Indizes
  * die Kette in Flussrichtung, ausgehend von den Quellen
  * die Bedeutung des jeweiligen Inlets direkt an der Kante

Aufruf:  pd-trace.py patch.pd
         (gibt Markdown auf stdout aus; benötigt pdtk und patch.json daneben)
"""

import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pd_class_semantics import KLASSEN, info, inlet_text  # noqa: E402

PDTK = os.environ.get("PDTK", os.path.expanduser("~/.cargo/bin/pdtk"))
GUI = {"bng", "tgl", "nbx", "hsl", "vslider", "hslider", "vslider", "vradio",
       "vumeter", "cnv", "hsl", "listbox"}
ATOM = {"floatatom", "symbolatom", "listbox"}
MAX_LINES = 90
MAX_DEPTH = 8


def rest_of(raw):
    text = re.sub(r"^#X (obj|msg|floatatom|symbolatom|listbox)\s+-?\d+\s+-?\d+\s?",
                  "", raw.strip().rstrip(";"))
    # Pd maskiert Leerzeichen und Kommas in Namen: "Bang\ on\ start" -> "Bang on start"
    return text.replace("\\ ", " ").replace("\\,", ",").replace("\\;", ";")


def node_label(e):
    """Knotenname: Klasse + Argumente, GUI-Objekte mit ihrem Label."""
    cls = e["class"]
    rest = rest_of(e["raw"])
    toks = rest.split()

    if cls in ATOM and len(toks) >= 5:
        name = toks[4]
        rng = ""
        if cls == "floatatom" and (toks[1] != "0" or toks[2] != "0"):
            rng = f" [{toks[1]}–{toks[2]}]"
        if name not in ("-", "empty") and not re.fullmatch(r"-?[\d.]+", name):
            return f'{cls} „{name}“{rng}'
        return f"{cls}{rng}"

    if cls in GUI:
        for t in toks[1:8]:
            if t and t != "empty" and not re.fullmatch(r"-?[\d.]+", t) and not t.startswith("#"):
                return f'{cls} „{t}“'
        return cls

    if cls == "text":
        return f"Kommentar „{rest[:60]}“" if rest else "Kommentar"

    if cls == "msg":
        return f"msg „{rest[:40]}“" if rest else "msg"

    if cls == "restore":
        inner = rest.split()
        if inner and inner[0] == "pd" and len(inner) > 1:
            return f"Unterpatch „{inner[1]}“"
        if inner and inner[0] == "graph":
            return "Graph (Unterpatch)"
        return "Unterpatch"

    return rest if rest else cls


def load(pd_path):
    json_path = pd_path[:-3] + ".json"
    if not os.path.exists(json_path):
        return None, None
    data = json.load(open(json_path, encoding="utf-8"))
    # pdtk kann unter Last sporadisch scheitern — ein Wiederholungsversuch
    for versuch in range(2):
        out = subprocess.run([PDTK, "list", "--depth", "0", pd_path, "--json"],
                             capture_output=True, text=True)
        if out.returncode == 0:
            try:
                return data, json.loads(out.stdout)
            except json.JSONDecodeError:
                pass
        if versuch == 0:
            import time
            time.sleep(0.2)
    return None, None


def build(pd_path):
    data, listing = load(pd_path)
    if data is None:
        return None

    labels, class_of = {}, {}
    for e in listing:
        labels[e["index"]] = node_label(e)
        class_of[e["index"]] = e["class"]

    # Eindeutige Anzeigenamen: gleiche Labels mit Index unterscheiden
    seen = {}
    for i in sorted(labels):
        seen.setdefault(labels[i], []).append(i)
    for label, idxs in seen.items():
        if len(idxs) > 1:
            for i in idxs:
                labels[i] = f"{label} #{i}"

    out_edges, in_edges = {}, {}
    for o in data["objects"]:
        for e in o["outlets"]:
            out_edges.setdefault(o["index"], []).append((e["dst"], e["dst_inlet"]))
            in_edges.setdefault(e["dst"], []).append(o["index"])

    return labels, class_of, out_edges, in_edges


def render(pd_path, include_classes=True, max_lines=MAX_LINES, no_repeats=False):
    built = build(pd_path)
    if built is None:
        return "## Ablauf\n\n_(nicht erzeugt: `.json` neben dem Patch fehlt — erst `pd-externals-to-json.sh` laufen lassen)_\n"
    labels, class_of, out_edges, in_edges = built

    lines = ["## Ablauf", "",
             "> **Wie das zu lesen ist:** jede Zeile ist eine Verbindung im Patch —",
             "> links das sendende Objekt, rechts das empfangende. `(inlet N: …)` nennt den",
             "> Eingang, an dem die Verbindung landet, und was er bedeutet. Die Einrückung",
             "> zeigt, was das angesprochene Objekt daraufhin weiterreicht; ein Objekt kann",
             "> mehrere Ausgänge haben, deshalb entstehen Bäume.",
             ">",
             "> Pd setzt bei mehreren Eingängen zuerst den **rechten** und löst mit dem",
             "> **linken** die Ausgabe aus („heiß“/„kalt“) — diese Reihenfolge ist Teil der",
             "> Funktion eines Patches, nicht bloß eine Zeichenreihenfolge.",
             "",
             "Ketten in Flussrichtung, ausgehend von den Quellen "
             "(Bedienelemente, `loadbang`, Zahlenfelder):", "", "```text"]

    printed = set()
    truncated = False
    limit = max_lines

    def walk(node, prefix, depth, path):
        nonlocal truncated
        kids = out_edges.get(node, [])
        for n, (dst, dst_in) in enumerate(kids):
            if truncated:
                return
            if len(lines) >= limit:
                truncated = True
                return
            last = (n == len(kids) - 1)
            branch = "└─▶" if last else "├─▶"
            cls = class_of.get(dst, "")
            sem = inlet_text(cls, dst_in)
            tag = f"  (inlet {dst_in}" + (f": {sem}" if sem else "") + ")"
            wiederholt = (node, dst, dst_in) in printed
            if wiederholt and no_repeats:
                continue           # Kante steht schon oben — kein eigener Chunk dafür
            mark = "  … bereits oben" if wiederholt else ""
            printed.add((node, dst, dst_in))
            lines.append(f"{prefix}{branch} {labels.get(dst, dst)}{tag}{mark}")
            if not mark and depth < MAX_DEPTH and dst not in path:
                walk(dst, prefix + ("    " if last else "│   "), depth + 1, path | {dst})

    sources = [i for i in sorted(labels) if i not in in_edges
               and class_of.get(i) != "text" and out_edges.get(i)]
    for src in sources:
        if len(lines) >= limit:
            truncated = True
            break
        lines.append("")
        lines.append(labels[src])
        walk(src, "", 1, {src})

    if not sources:
        lines.append("(keine Quellen mit ausgehenden Kanten gefunden)")
    lines.append("```")
    if truncated:
        lines.append("")
        lines.append(f"_(Darstellung gekürzt — der Patch hat mehr als {limit} Kanten)_")

    if not include_classes:
        return "\n".join(lines) + "\n"

    # Beteiligte Klassen mit Rolle
    used = sorted({class_of[i] for i in labels if class_of.get(i) not in ("text", None)})
    lines += ["", "## Klassen in diesem Patch", "",
              "Kurzrolle der beteiligten Klassen; die vollständige Referenz mit",
              "allen Inlets und Outlets steht in `doc/pd-klassen.md`.", ""]
    for cls in used:
        k = info(cls)
        ins = " · ".join(f"{n}: {t}" for n, t in enumerate(k["in"])) if k["in"] else "—"
        lines.append(f"- `{cls}` — {k['desc']} · Inlets: {ins}")

    return "\n".join(lines) + "\n"


def main(argv):
    # Optionen sind keine Pfade: alles, was nicht mit '-' beginnt, ist der Patch
    args = [a for a in argv[1:] if not a.startswith("-")]
    if not args:
        print("Aufruf: pd-trace.py <patch.pd> [--no-classes] [--no-repeats] [--max-lines N]",
              file=sys.stderr)
        return 2
    include_classes = "--no-classes" not in argv
    no_repeats = "--no-repeats" in argv
    max_lines = MAX_LINES
    if "--max-lines" in argv:
        try:
            max_lines = int(argv[argv.index("--max-lines") + 1])
        except (IndexError, ValueError):
            print("--max-lines braucht eine Zahl", file=sys.stderr)
            return 2
    sys.stdout.write(render(args[0], include_classes=include_classes,
                            max_lines=max_lines, no_repeats=no_repeats))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
