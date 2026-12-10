#!/bin/bash
#
# pd-externals-to-md.sh
# Erzeugt .md-Dateien (lesbare Kurzdokumentation pro Patch) für ein Pd-External.
#
# Vorbild: README.md-Erzeugung aus pd-pandoc-converter-pdf4.sh und die
#          Abschnitts-Bildung "## Datei: $name" aus pd-pandoc-converter.sh.
#          Aufbau pro Datei:
#            - Titel + Einordnung (Help-Patch / Beispiel / External)
#            - Metadaten-Block: PDF-Link ZUERST (Arcana augmentiert den ersten
#              Link), dann Patch-Quelle, dann Rohtext
#            - Kennzahlen aus `pdtk parse --json`
#            - Beschreibung: die "#X text"-Kommentare des Patches
#            - Objekt-Inventar: die "#X obj/msg/…"-Zeilen (ohne Koordinaten)
#
# Ablage wie in doc/: die .md liegt NEBEN der .pd.
#
# Aufruf:
#   EXTERNAL=lct ./pd-externals-to-md.sh
#   OUT_DIR=staging EXTERNAL=lct ./pd-externals-to-md.sh
#
# Ausgabe: <Verzeichnis der .pd>/<name>.md   bzw.  $OUT_DIR/md/<rel>.md

set -uo pipefail
shopt -s nullglob

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
. "$SCRIPT_DIR/pd-externals-common.sh"

SRC_DIR="${SRC_DIR:-}"
EXTERNAL="${EXTERNAL:-}"
OUT_DIR="${OUT_DIR:-}"          # leer = direkt neben die .pd
PDTK="${PDTK:-$HOME/.cargo/bin/pdtk}"
MAX_OBJECTS="${MAX_OBJECTS:-80}"
TRACE="${TRACE:-$SCRIPT_DIR/pd-trace.py}"
SLIM="${SLIM:-0}"                  # 0 = volle Fassung für Menschen, 1 = schlank (nur für Indizes)
MAX_TRACE_LINES="${MAX_TRACE_LINES:-40}"          # schlanker Modus
MAX_TRACE_LINES_FULL="${MAX_TRACE_LINES_FULL:-120}"  # Lesefassung
# With_CLASSES: nur auf Wunsch je Patch; im schlanken Modus nie
WITH_CLASSES="${WITH_CLASSES:-}"
if [ -z "$WITH_CLASSES" ]; then
    if [ "$SLIM" = "1" ]; then WITH_CLASSES=0; else WITH_CLASSES=1; fi
fi
resolve_src_dir

[ -x "$PDTK" ] || fail "pdtk nicht gefunden/ausführbar: $PDTK"
command -v jq >/dev/null 2>&1 || fail "jq ist nicht installiert (brew install jq)"

# Metadaten des Externals (Autor, Repository, Lizenz) — Datei external.json
META="$SRC_DIR/external.json"
meta_feld() {
    [ -f "$META" ] || return 1
    python3 -c 'import json,sys; d=json.load(open(sys.argv[1],encoding="utf-8")); print(d.get(sys.argv[2],""))' "$META" "$1" 2>/dev/null
}
META_AUTHOR="$(meta_feld author)"
META_REPO="$(meta_feld repository)"
META_LICENSE="$(meta_feld license)"
META_HOMEPAGE="$(meta_feld homepage)"
META_TITLE="$(meta_feld title)"

# Anzeigename: "<Titel aus external.json bzw. README.md> (<slug>)"
if [ -n "$META_TITLE" ]; then
    TITLE="${TITLE:-$META_TITLE ($(basename "$SRC_DIR"))}"
else
    TITLE="${TITLE:-$(title_for "$SRC_DIR")}"
fi
url_prefix="$(url_prefix_for "$SRC_DIR")"

echo "${BLUE}========================================${NC}"
echo "${BLUE}$TITLE → Markdown${NC}"
echo "${BLUE}========================================${NC}"
echo "  Quelle:   $SRC_DIR"
echo "  BASE_URL: $BASE_URL${url_prefix:+/$url_prefix}/…"
if [ -n "$OUT_DIR" ]; then
    echo "  Ausgabe:  $OUT_DIR/md (Staging)"
else
    echo "  Ausgabe:  neben der jeweiligen .pd"
fi

TOTAL=0
FAILED=0

while IFS= read -r -d '' file; do
    rel="${file#"$SRC_DIR"/}"
    rel_base="${rel%.pd}"
    name="$(basename "$rel_base")"
    subdir="$(dirname "$rel_base")"

    [ -n "$rel_base" ] || continue

    # --- Einordnung -------------------------------------------------------
    case "$name" in
        *-help) kind="Help-Patch" ;;
        *)      case "$subdir" in
                    Examples*|examples*) kind="Beispiel-Patch" ;;
                    *)                   kind="External / Abstraktion" ;;
                esac ;;
    esac
    case "$subdir" in
        .) group="$TITLE" ;;
        *) group="$TITLE / $subdir" ;;
    esac

    # --- Kennzahlen über pdtk --------------------------------------------
    if ! parse_json="$("$PDTK" parse "$file" --json 2>/dev/null)"; then
        echo "  ${RED}❌ pdtk parse fehlgeschlagen: $rel${NC}"
        FAILED=$((FAILED + 1))
        continue
    fi
    objects="$(printf '%s'  "$parse_json" | jq -r '.objects      // 0')"
    conns="$(printf '%s'    "$parse_json" | jq -r '.connections  // 0')"
    depth="$(printf '%s'    "$parse_json" | jq -r '.max_depth    // 0')"
    canvases="$(printf '%s' "$parse_json" | jq -r '.canvases     // 0')"
    warn_n="$(printf '%s'   "$parse_json" | jq -r '(.warnings // []) | length')"
    warn_txt="$(printf '%s' "$parse_json" | jq -r '(.warnings // [])[]' 2>/dev/null | paste -sd ';' -)"

    # --- Kommentare (#X text) --------------------------------------------
    # Pd maskiert "," und ";" in Kommentaren als "\," und "\;" — für die
    # Markdown-Ausgabe werden diese Escapes wieder aufgelöst.
    comments="$(grep -E '^#X text([[:space:]]|$)' "$file" 2>/dev/null \
        | sed -E 's/^#X text([[:space:]]+-?[0-9.]+){2}[[:space:]]*//' \
        | sed -E 's/[[:space:]]*;[[:space:]]*$//' \
        | sed -E 's/\\,/,/g; s/\\;/;/g' \
        | sed -E 's/^[[:space:]]+//')"

    # --- Objekt-Inventar (#X obj/msg/…) ----------------------------------
    objs="$(grep -E '^#X (obj|msg|floatatom|symbolatom|listbox)([[:space:]]|$)' "$file" 2>/dev/null \
        | sed -E 's/^#X (obj|msg|floatatom|symbolatom|listbox)([[:space:]]+-?[0-9.]+){2}[[:space:]]*//' \
        | sed -E 's/[[:space:]]*;[[:space:]]*$//' \
        | sed -E 's/^[[:space:]]+//' \
        | grep -v '^$')"

    # Inventar zusammenfassen: gleiche Objektzeilen mit Anzahl (×N), Reihenfolge
    # des ersten Vorkommens bleibt erhalten.
    obj_total="$(printf '%s\n' "$objs" | grep -c . || true)"
    obj_lines="$(printf '%s\n' "$objs" | awk '
        { if (!($0 in seen)) { seen[$0] = 1; order[++n] = $0 } cnt[$0]++ }
        END {
            for (i = 1; i <= n; i++) {
                if (cnt[order[i]] > 1)
                    printf "- `%s` ×%d\n", order[i], cnt[order[i]]
                else
                    printf "- `%s`\n", order[i]
            }
        }')"
    obj_n="$(printf '%s\n' "$obj_lines" | grep -c . || true)"

    if [ -n "$OUT_DIR" ]; then
        target="$OUT_DIR/md/$rel_base.md"
        mkdir -p "$(dirname "$target")"
    else
        target="${file%.pd}.md"
    fi

    {
        printf '# %s\n\n' "$name"
        printf '%s · `%s`\n\n' "$group" "$kind"
        if [ -n "$META_AUTHOR" ] || [ -n "$META_REPO" ]; then
            printf '**Autor'
            [ -n "$META_LICENSE" ] && printf '/Lizenz'
            printf ':** %s' "${META_AUTHOR:-—}"
            [ -n "$META_LICENSE" ] && printf ' (%s)' "$META_LICENSE"
            if [ -n "$META_REPO" ]; then
                printf ' · **Repository:** <%s>' "$META_REPO"
            fi
            printf '\n\n'
        fi

        # ERSTER Link = PDF (Arcana-Augmentierung)
        printf '**PDF:** <%s>\n' "$BASE_URL${url_prefix:+/$url_prefix}/$rel_base.pdf#L1"
        printf '**Patch:** <%s>\n' "$BASE_URL${url_prefix:+/$url_prefix}/$rel#L1"
        printf '**Rohtext (txt):** <%s>\n\n' "$BASE_URL${url_prefix:+/$url_prefix}/$rel_base$TXT_EXT#L1"

        if [ "$SLIM" = "1" ]; then
            printf '_%s Objekte · %s Verbindungen · Tiefe %s · %s Canvas-Ebene(n)_\n\n' \
                "$objects" "$conns" "$depth" "$canvases"
        else
            printf '## Kennzahlen\n\n'
            printf '| Kennzahl | Wert |\n|---|---|\n'
            printf '| Objekte | %s |\n' "$objects"
            printf '| Verbindungen | %s |\n' "$conns"
            printf '| Verschachtelungstiefe | %s |\n' "$depth"
            printf '| Canvas-Ebenen | %s |\n\n' "$canvases"
        fi

        printf '## Beschreibung\n\n'
        if [ -n "$comments" ]; then
            printf '%s\n\n' "$comments"
        else
            printf '_(keine Kommentare im Patch)_\n\n'
        fi

        # Ablauf: benannte Knoten + Flussrichtung + Inlet-Semantik
        # (erzeugt von pd-trace.py aus <patch>.json + pd_class_semantics.py)
        if [ -f "$TRACE" ]; then
            trace_args=""
            [ "$WITH_CLASSES" = "1" ] || trace_args="--no-classes"
            trace_args="$trace_args --no-repeats"
            if [ "$SLIM" = "1" ]; then
                trace_args="$trace_args --max-lines $MAX_TRACE_LINES"
            else
                trace_args="$trace_args --max-lines $MAX_TRACE_LINES_FULL"
            fi
            # shellcheck disable=SC2086
            python3 "$TRACE" "$file" $trace_args || printf '## Ablauf\n\n_(nicht erzeugt)_\n'
        else
            printf '## Ablauf\n\n_(Renderer pd-trace.py fehlt)_\n'
        fi
        printf '\n'

        # Objektliste: nur in der Lesefassung (im Index wäre sie ein Duplikat
        # der .pd.txt und würde viele kleine Chunks erzeugen)
        if [ "$SLIM" != "1" ]; then
            printf '## Objekte\n\n'
            if [ -n "$obj_lines" ]; then
                if [ "$obj_n" -gt "$MAX_OBJECTS" ]; then
                    printf '%s\n' "$obj_lines" | head -n "$MAX_OBJECTS"
                    printf '\n_… %s weitere Objekt-Typen (siehe .pd.txt)_\n' "$((obj_n - MAX_OBJECTS))"
                else
                    printf '%s\n' "$obj_lines"
                fi
                printf '\n'
            else
                printf '_(keine Objekte gefunden)_\n\n'
            fi
        fi

        if [ "${warn_n:-0}" -gt 0 ] 2>/dev/null; then
            printf '> ⚠️ pdtk meldet %s Warnung(en): %s\n' "$warn_n" "${warn_txt:-—}"
        fi
    } > "$target"

    echo "  ${GREEN}✅${NC} ${target#"$PWD"/}  ($objects Objekte, $obj_n Objekt-Typen (roh: $obj_total))"
    TOTAL=$((TOTAL + 1))
done < <(find "$SRC_DIR" -name '*.pd' -type f -print0 | sort -z)

echo
echo "${BLUE}----------------------------------------${NC}"
echo "  MD erzeugt:    $TOTAL"
[ "$FAILED" -gt 0 ] && echo "  ${RED}fehlgeschlagen: $FAILED${NC}"
echo "${BLUE}----------------------------------------${NC}"

[ "$TOTAL" -gt 0 ] || exit 1
