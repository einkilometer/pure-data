#!/bin/bash
#
# doc-fill-pdfs.sh — füllt fehlende PDFs im doc-Baum aus dem ps/-Ordner.
#
# Hintergrund: die .json verlinken je Patch auf <patch>.pdf. Für einen Teil der
# Patches liegt das PDF nicht im doc-Baum, aber als Druckvorlage in ps/.
# Dieses Skript kopiert sie an die Stelle, die der Link erwartet.
#
# Quellen (in dieser Reihenfolge):
#   1. ps/<patch>.pdf      → wird kopiert
#   2. ps/<patch>.ps       → wird mit Ghostscript konvertiert (falls vorhanden)
# Patches ohne beides bleiben offen und werden am Ende gelistet.
#
# Aufruf:
#   ./doc-fill-pdfs.sh
#   ./doc-fill-pdfs.sh --dry-run

set -uo pipefail
shopt -s nullglob

DOC_DIR="${DOC_DIR:-doc}"
PS_DIR="${PS_DIR:-ps}"
DRY_RUN=0
[ "${1:-}" = "--dry-run" ] && DRY_RUN=1

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
BUNDLED_GS="$SCRIPT_DIR/../../tools/gs-env/bin/gs"

RED=$'\033[0;31m'; GREEN=$'\033[0;32m'; YELLOW=$'\033[1;33m'
BLUE=$'\033[0;34m'; NC=$'\033[0m'

[ -d "$DOC_DIR" ] || { echo "${RED}Fehler: $DOC_DIR nicht gefunden${NC}" >&2; exit 1; }
[ -d "$PS_DIR" ]  || { echo "${RED}Fehler: $PS_DIR nicht gefunden${NC}" >&2; exit 1; }

# Ghostscript nur laden, wenn wirklich konvertiert werden muss
GS_BIN=""
for cand in "${GS:-}" "$(command -v gs 2>/dev/null)" "$BUNDLED_GS"; do
    [ -n "$cand" ] && [ -x "$cand" ] && { GS_BIN="$cand"; break; }
done

echo "${BLUE}========================================${NC}"
echo "${BLUE}doc: fehlende PDFs aus ps/ ergänzen${NC}"
echo "${BLUE}========================================${NC}"
echo "  doc: $DOC_DIR    ps: $PS_DIR"
[ "$DRY_RUN" = "1" ] && echo "  ${YELLOW}Dry-Run — nichts wird geschrieben${NC}"

kopiert=0; konvertiert=0; offen=0
offen_liste=""

while IFS= read -r rel; do
    [ -n "$rel" ] || continue
    base="$(basename "$rel")"
    ziel="$DOC_DIR/$rel"

    [ -e "$ziel" ] && continue
    mkdir -p "$(dirname "$ziel")"

    if [ -f "$PS_DIR/$base" ]; then
        if [ "$DRY_RUN" = "1" ]; then
            echo "  würde kopieren: $PS_DIR/$base → $ziel"
        else
            cp "$PS_DIR/$base" "$ziel"
            echo "  ${GREEN}✅${NC} $rel  (aus ps/)"
        fi
        kopiert=$((kopiert + 1))
    elif [ -f "$PS_DIR/${base%.pdf}.ps" ] && [ -n "$GS_BIN" ]; then
        if [ "$DRY_RUN" = "1" ]; then
            echo "  würde konvertieren: $PS_DIR/${base%.pdf}.ps → $ziel"
        else
            if "$GS_BIN" -q -dSAFER -dBATCH -dNOPAUSE -dNOPROMPT -dEPSCrop \
                 -sDEVICE=pdfwrite -dPDFSETTINGS=/prepress \
                 -sOutputFile="$ziel" "$PS_DIR/${base%.pdf}.ps" 2>/dev/null && [ -s "$ziel" ]; then
                echo "  ${GREEN}✅${NC} $rel  (aus ps/ konvertiert)"
            else
                rm -f "$ziel"
                echo "  ${RED}❌${NC} Konvertierung fehlgeschlagen: ${base%.pdf}.ps"
                offen=$((offen + 1)); offen_liste+="$rel"$'\n'
                continue
            fi
        fi
        konvertiert=$((konvertiert + 1))
    else
        offen=$((offen + 1))
        offen_liste+="$rel"$'\n'
    fi
done < <(python3 - "$DOC_DIR" <<'PY'
import glob, json, os, sys
doc = sys.argv[1]
for j in sorted(glob.glob(os.path.join(doc, "**", "*.json"), recursive=True)):
    try:
        d = json.load(open(j, encoding="utf-8"))
    except Exception:
        continue
    url = d.get("online_pdf", "")
    rel = url.split("/doc/")[-1].split("#")[0]
    if rel and not os.path.exists(os.path.join(doc, rel)):
        print(rel)
PY
)

echo
echo "${BLUE}----------------------------------------${NC}"
echo "  kopiert:       $kopiert"
echo "  konvertiert:   $konvertiert"
echo "  ohne Vorlage:  $offen"
if [ "$offen" -gt 0 ]; then
    echo
    echo "  ${YELLOW}Patches ohne PDF-Vorlage in ps/ (müssen gedruckt werden):${NC}"
    printf '%s' "$offen_liste" | sed 's/^/    /'
fi
echo "${BLUE}----------------------------------------${NC}"
