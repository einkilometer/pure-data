#!/bin/bash
#
# pd-externals-to-txt.sh
# Erzeugt .txt-Dateien (Pd-Patch 1:1 als Text) für ein Pd-External.
#
# Vorbild: pd2txt.sh und Abschnitt "PD→TXT" aus pd-pandoc-converter-pdf4.sh
#          (dort: cp "$f" "$OUTPUT_DIR/$dst/${name}.txt")
#
# Ablage wie in doc/: die .txt liegt NEBEN der .pd, damit sie unter derselben
# URL wie der Patch ausgeliefert wird (GitHub-Repo-Ansicht).
#
# Aufruf:
#   EXTERNAL=lct ./pd-externals-to-txt.sh
#   OUT_DIR=staging EXTERNAL=lct ./pd-externals-to-txt.sh   # nach staging/<slug>/txt/
#
# Ausgabe: <Verzeichnis der .pd>/<name>.txt   bzw.  $OUT_DIR/txt/<rel>.txt

set -uo pipefail
shopt -s nullglob

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
. "$SCRIPT_DIR/pd-externals-common.sh"

SRC_DIR="${SRC_DIR:-}"
EXTERNAL="${EXTERNAL:-}"
OUT_DIR="${OUT_DIR:-}"          # leer = direkt neben die .pd
resolve_src_dir

echo "${BLUE}========================================${NC}"
echo "${BLUE}Pd-External → TXT${NC}"
echo "${BLUE}========================================${NC}"
echo "  Quelle:  $SRC_DIR"
if [ -n "$OUT_DIR" ]; then
    echo "  Ausgabe: $OUT_DIR/txt (Staging)"
else
    echo "  Ausgabe: neben der jeweiligen .pd"
fi

TOTAL=0
SKIPPED=0

while IFS= read -r -d '' file; do
    rel="${file#"$SRC_DIR"/}"
    base="${rel%.pd}"

    # Schutz gegen leere Pfadbestandteile (verhindert Dateien wie ".txt")
    if [ -z "$base" ]; then
        echo "  ${YELLOW}⚠️  übersprungen (leerer Name): $file${NC}"
        SKIPPED=$((SKIPPED + 1))
        continue
    fi

    if [ -n "$OUT_DIR" ]; then
        target="$OUT_DIR/txt/$base$TXT_EXT"
        mkdir -p "$(dirname "$target")"
    else
        target="${file%.pd}$TXT_EXT"
    fi

    cp "$file" "$target"
    echo "  ${GREEN}✅${NC} ${target#"$PWD"/}"
    TOTAL=$((TOTAL + 1))
done < <(find "$SRC_DIR" -name '*.pd' -type f -print0 | sort -z)

echo
echo "${BLUE}----------------------------------------${NC}"
echo "  TXT erzeugt:  $TOTAL"
[ "$SKIPPED" -gt 0 ] && echo "  übersprungen: $SKIPPED"
echo "${BLUE}----------------------------------------${NC}"

[ "$TOTAL" -gt 0 ] || exit 1
