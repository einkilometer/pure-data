#!/bin/bash
#
# doc-to-pdtxt.sh — stellt den doc-Baum auf dasselbe Schema wie externals/ um:
# Patch-Textdateien heißen <patch>.pd.txt statt <patch>.txt.
#
# Regeln (identisch zu den External-Skripten):
#   * Nur Dateien, die byte-identisch zu ihrer .pd sind, werden umbenannt.
#     Eigenständige Texte (00.INTRO.txt, FOLDERS.txt, …) bleiben unverändert.
#   * In den .json wird "source_file" auf .pd.txt#L1 umgestellt.
#
# Das Skript ist wiederholbar: bereits umbenannte Dateien werden übersprungen.
#
# Aufruf:
#   ./doc-to-pdtxt.sh            # Arbeitslauf
#   ./doc-to-pdtxt.sh --dry-run  # nur zeigen, was passieren würde

set -uo pipefail
shopt -s nullglob

DOC_DIR="${DOC_DIR:-doc}"
DRY_RUN=0
[ "${1:-}" = "--dry-run" ] && DRY_RUN=1

RED=$'\033[0;31m'; GREEN=$'\033[0;32m'; YELLOW=$'\033[1;33m'
BLUE=$'\033[0;34m'; NC=$'\033[0m'

[ -d "$DOC_DIR" ] || { echo "${RED}Fehler: $DOC_DIR nicht gefunden${NC}" >&2; exit 1; }

echo "${BLUE}========================================${NC}"
echo "${BLUE}doc: <patch>.txt → <patch>.pd.txt${NC}"
echo "${BLUE}========================================${NC}"
echo "  Verzeichnis: $DOC_DIR"
[ "$DRY_RUN" = "1" ] && echo "  ${YELLOW}Dry-Run — nichts wird geschrieben${NC}"

renamed=0; skipped=0; prose=0; conflict=0

while IFS= read -r txt; do
    pd="${txt%.txt}.pd"
    target="${txt%.txt}.pd.txt"

    # Nur echte Patch-Kopien anfassen
    if [ ! -f "$pd" ] || ! cmp -s "$txt" "$pd"; then
        prose=$((prose + 1))
        continue
    fi

    if [ -e "$target" ]; then
        echo "  ${YELLOW}⚠️  Ziel existiert bereits: $target${NC}"
        conflict=$((conflict + 1))
        continue
    fi

    if [ "$DRY_RUN" = "1" ]; then
        echo "  würde umbenennen: $txt → $target"
    else
        mv "$txt" "$target"
        echo "  ${GREEN}✅${NC} $target"
    fi
    renamed=$((renamed + 1))
done < <(find "$DOC_DIR" -name '*.txt' -type f ! -name '*.pd.txt' | sort)

# --- JSON: source_file auf .pd.txt umstellen -----------------------------------
json_fixed=0; json_skip=0
while IFS= read -r json; do
    grep -q '\.txt#L1' "$json" || { json_skip=$((json_skip + 1)); continue; }

    # lokalen Pfad aus der source_file-URL ableiten und prüfen, ob er als
    # .pd.txt existiert (sonst bleibt der Link unangetastet)
    url_path="$(sed -n 's/.*"source_file":"\([^"#]*\)#L1".*/\1/p' "$json" | head -1)"
    if [ -z "$url_path" ]; then
        json_skip=$((json_skip + 1)); continue
    fi
    rel="${url_path##*/doc/}"
    if [ "$rel" = "$url_path" ]; then
        json_skip=$((json_skip + 1)); continue
    fi

    if [ ! -f "$DOC_DIR/$rel" ] && [ -f "${DOC_DIR}/${rel%.txt}.pd.txt" ]; then
        if [ "$DRY_RUN" = "1" ]; then
            echo "  würde JSON anpassen: $json"
        else
            sed -i '' 's|\.txt#L1|.pd.txt#L1|g' "$json"
        fi
        json_fixed=$((json_fixed + 1))
    else
        json_skip=$((json_skip + 1))
    fi
done < <(find "$DOC_DIR" -name '*.json' -type f | sort)

echo
echo "${BLUE}----------------------------------------${NC}"
echo "  TXT umbenannt:   $renamed"
[ "$prose" -gt 0 ]    && echo "  eigener Text:    $prose (unverändert)"
[ "$conflict" -gt 0 ] && echo "  ${YELLOW}Konflikte:       $conflict${NC}"
echo "  JSON angepasst:  $json_fixed"
echo "  JSON unverändert:$json_skip"
echo "${BLUE}----------------------------------------${NC}"

[ "$conflict" -eq 0 ]
