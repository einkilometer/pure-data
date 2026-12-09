#!/bin/bash
#
# doc-classes-md.sh — schreibt die Klassenreferenz einmal zentral nach
# doc/pd-klassen.md (statt sie in jede Patch-MD zu kopieren).
#
# Quelle ist pd_class_semantics.py (Funktion, Inlets, Outlets). Damit steht die
# Port-Semantik für alle Patches im Korpus genau einmal — die Patch-MDs
# verweisen über die Inlet-Annotationen an den Kanten darauf.
#
# Aufruf:
#   ./doc-classes-md.sh

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
DOC_DIR="${DOC_DIR:-doc}"
ZIEL="$DOC_DIR/pd-klassen.md"

python3 - "$SCRIPT_DIR/../pd_class_semantics.py" "$ZIEL" <<'PY'
import importlib.util, sys

quelldatei, ziel = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("sem", quelldatei)
sem = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sem)

klassen = sem.KLASSEN
zeilen = [
    "# Pd-Klassen: Ports und Rollen",
    "",
    "Referenz der Objektklassen, die in den Patches dieses Korpus vorkommen.",
    "Die Bedeutung der Inlets ist das Wissen, das ein Patch selbst nicht enthält —",
    "im JSON stehen nur Indizes und Kanten.",
    "",
    f"Umfang: {len(klassen)} Klassen. Erzeugt aus `pd_class_semantics.py`",
    "(nicht von Hand bearbeiten; bei Änderungen das Skript erneut laufen lassen).",
    "",
    "| Klasse | Funktion | Inlets | Outlets |",
    "|---|---|---|---|",
]
for name in sorted(klassen, key=str.lower):
    e = klassen[name]
    ins = " · ".join(f"{i}: {t}" for i, t in enumerate(e["in"])) or "—"
    outs = " · ".join(f"{i}: {t}" for i, t in enumerate(e["out"])) or "—"
    zeilen.append(f"| `{name}` | {e['desc']} | {ins} | {outs} |")
zeilen.append("")

open(ziel, "w", encoding="utf-8").write("\n".join(zeilen))
print(f"geschrieben: {ziel} ({len(klassen)} Klassen)")
PY
