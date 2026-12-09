#!/bin/bash
#
# pd-externals-to-json.sh
# Erzeugt .json-Dateien (Metadaten + Objekt-Verkabelung) für ein Pd-External.
#
# Vorbild: pure-data/pd2json.sh (die AKTUELLE Generation, byte-identisch
# reproduziert), d. h.:
#   - Schlüsselreihenfolge: online_pdf, online_patch, source_file
#     → "online_pdf" steht VORNE, damit das Arcana-Webinterface den ERSTEN
#       Link der Darstellung als PDF-Link augmentiert
#   - alle drei URLs mit "#L1"
#   - Kopfzeile einzeilig, danach die pdtk-Ausgabe pro Objekt
#   - KEIN abschließendes Newline (wie in den vorhandenen Dateien)
#
# URL-Basis: GitHub-Repo-Ansicht (wie in doc/ verwendet), Pfad relativ zur
#   Repo-Wurzel (REPO_DIR), z. B.
#   https://github.com/einkilometer/pure-data/tree/main/externals/<external>/<name>.pdf
#
# Ablage wie in doc/: die .json liegt NEBEN der .pd.
#
# Aufruf:
#   EXTERNAL=lct ./pd-externals-to-json.sh
#   OUT_DIR=staging EXTERNAL=lct ./pd-externals-to-json.sh
#
# Ausgabe: <Verzeichnis der .pd>/<name>.json   bzw.  $OUT_DIR/json/<rel>.json

set -uo pipefail
shopt -s nullglob

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
. "$SCRIPT_DIR/pd-externals-common.sh"

SRC_DIR="${SRC_DIR:-}"
EXTERNAL="${EXTERNAL:-}"
OUT_DIR="${OUT_DIR:-}"          # leer = direkt neben die .pd
PDTK="${PDTK:-$HOME/.cargo/bin/pdtk}"
resolve_src_dir

[ -x "$PDTK" ] || fail "pdtk nicht gefunden/ausführbar: $PDTK"
command -v jq >/dev/null 2>&1 || fail "jq ist nicht installiert (brew install jq)"

# Pfadanteil ab Repo-Wurzel, z. B. "externals/lct"
url_prefix="$(url_prefix_for "$SRC_DIR")"

echo "${BLUE}========================================${NC}"
echo "${BLUE}Pd-External → JSON${NC}"
echo "${BLUE}========================================${NC}"
echo "  Quelle:   $SRC_DIR"
echo "  BASE_URL: $BASE_URL${url_prefix:+/$url_prefix}/…"
if [ -n "$OUT_DIR" ]; then
    echo "  Ausgabe:  $OUT_DIR/json (Staging)"
else
    echo "  Ausgabe:  neben der jeweiligen .pd"
fi

TOTAL=0
FAILED=0
SKIPPED=0
WARNINGS=0
NO_PDF=0

while IFS= read -r -d '' file; do
    rel="${file#"$SRC_DIR"/}"
    rel_base="${rel%.pd}"

    if [ -z "$rel_base" ]; then
        echo "  ${YELLOW}⚠️  übersprungen (leerer Name): $file${NC}"
        SKIPPED=$((SKIPPED + 1))
        continue
    fi

    # Objektanzahl über pdtk ermitteln; bei Fehler Datei überspringen
    if ! parse_json="$("$PDTK" parse "$file" --json 2>/dev/null)"; then
        echo "  ${RED}❌ pdtk parse fehlgeschlagen: $rel${NC}"
        FAILED=$((FAILED + 1))
        continue
    fi
    objects="$(printf '%s' "$parse_json" | jq -r '.objects // 0')"
    warnings="$(printf '%s' "$parse_json" | jq -r '(.warnings // []) | length')"
    [ "${warnings:-0}" -gt 0 ] 2>/dev/null && WARNINGS=$((WARNINGS + 1))

    # PDF noch nicht vorhanden? (Hinweis, kein Abbruch)
    [ -f "${file%.pd}.pdf" ] || NO_PDF=$((NO_PDF + 1))

    if [ -n "$OUT_DIR" ]; then
        target="$OUT_DIR/json/$rel_base.json"
        mkdir -p "$(dirname "$target")"
    else
        target="${file%.pd}.json"
    fi

    # JSON: erstes Element = Metadaten (online_pdf ZUERST), dann pro Objekt
    # ein Eintrag aus "pdtk connections --index N --json".
    {
        printf '{"online_pdf":%s,"online_patch":%s,"source_file":%s,"objects":[' \
            "$(jq -Rn --arg u "$BASE_URL${url_prefix:+/$url_prefix}/$rel_base.pdf#L1" '$u')" \
            "$(jq -Rn --arg u "$BASE_URL${url_prefix:+/$url_prefix}/$rel#L1"      '$u')" \
            "$(jq -Rn --arg f "$BASE_URL${url_prefix:+/$url_prefix}/$rel_base$TXT_EXT#L1" '$f')"

        first=1
        for i in $(seq 0 $((objects - 1))); do
            [ $first -eq 0 ] && printf ','
            first=0
            "$PDTK" connections "$file" --index "$i" --json
        done
        printf ']}'
    } > "$target"

    echo "  ${GREEN}✅${NC} ${target#"$PWD"/}  ($objects Objekte)"
    TOTAL=$((TOTAL + 1))
done < <(find "$SRC_DIR" -name '*.pd' -type f -print0 | sort -z)

echo
echo "${BLUE}----------------------------------------${NC}"
echo "  JSON erzeugt:  $TOTAL"
[ "$WARNINGS" -gt 0 ] && echo "  mit Warnungen: $WARNINGS (siehe .warnings im JSON)"
[ "$SKIPPED" -gt 0 ]  && echo "  übersprungen:  $SKIPPED"
[ "$FAILED" -gt 0 ]   && echo "  ${RED}fehlgeschlagen: $FAILED${NC}"
[ "$NO_PDF" -gt 0 ]   && echo "  ${YELLOW}ohne PDF daneben: $NO_PDF → online_pdf-Link zeigt ins Leere${NC}"
echo "${BLUE}----------------------------------------${NC}"

[ "$TOTAL" -gt 0 ] || exit 1
