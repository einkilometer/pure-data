#!/bin/bash
#
# pd-externals-to-pdf.sh
# FALLBACK: erzeugt eine schematische PDF-Abbildung direkt aus der .pd.
#   Der reguläre Weg ist pd-externals-ps2pdf.sh: die .ps entstehen im Pd-GUI
#   ("paste the subpatch to print as ps.pd"), daraus wird die exakte PDF-Darstellung
#   erzeugt. Dieses Skript ist nur für Patches gedacht, die ohne Druck vorliegen.
#
# Weg: pd-render-svg.py liest die .pd (Geometrie + Fontmetriken wie Pd) und
#      schreibt SVG, rsvg-convert macht daraus PDF. Damit bleibt der Text im
#      PDF als Text erhalten (durchsuchbar), anders als bei einem Rasterbild.
#
# Hintergrund: Pd selbst kann per CLI kein PostScript schreiben — `Print` im
# Pd-GUI ist `$tkcanvas postscript` (tcl/pd_menucommands.tcl) und braucht eine
# laufende GUI-Sitzung. Dieser Weg ist headless und reproduzierbar.
#
# Ablage wie in doc/: die .pdf liegt NEBEN der .pd.
#
# Aufruf:
#   EXTERNAL=lct ./pd-externals-to-pdf.sh
#   OUT_DIR=staging EXTERNAL=lct ./pd-externals-to-pdf.sh
#   KEEP_SVG=1 EXTERNAL=lct ./pd-externals-to-pdf.sh        # SVG zusätzlich behalten
#
# Ausgabe: <Verzeichnis der .pd>/<name>.pdf   bzw.  $OUT_DIR/pdf/<rel>.pdf

set -uo pipefail
shopt -s nullglob

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
. "$SCRIPT_DIR/pd-externals-common.sh"

SRC_DIR="${SRC_DIR:-}"
EXTERNAL="${EXTERNAL:-}"
OUT_DIR="${OUT_DIR:-}"          # leer = direkt neben die .pd
RENDERER="${RENDERER:-$SCRIPT_DIR/pd-render-svg.py}"
KEEP_SVG="${KEEP_SVG:-0}"
resolve_src_dir
[ -f "$RENDERER" ]     || fail "Renderer nicht gefunden: $RENDERER"
command -v python3 >/dev/null 2>&1      || fail "python3 nicht gefunden"
command -v rsvg-convert >/dev/null 2>&1 || fail "rsvg-convert nicht gefunden (brew install librsvg)"

echo "${BLUE}========================================${NC}"
echo "${BLUE}Pd-External → PDF${NC}"
echo "${BLUE}========================================${NC}"
echo "  Quelle:   $SRC_DIR"
echo "  Renderer: $(basename "$RENDERER")"
if [ -n "$OUT_DIR" ]; then
    echo "  Ausgabe:  $OUT_DIR/pdf (Staging)"
else
    echo "  Ausgabe:  neben der jeweiligen .pd"
fi

TOTAL=0
FAILED=0
SKIPPED=0
TMPDIR_RUN="$(mktemp -d "${TMPDIR:-/tmp}/pd2pdf.XXXXXX")" || fail "mktemp fehlgeschlagen"
trap 'rm -rf "$TMPDIR_RUN"' EXIT

while IFS= read -r -d '' file; do
    rel="${file#"$SRC_DIR"/}"
    rel_base="${rel%.pd}"

    if [ -z "$rel_base" ]; then
        echo "  ${YELLOW}⚠️  übersprungen (leerer Name): $file${NC}"
        SKIPPED=$((SKIPPED + 1))
        continue
    fi

    if [ -n "$OUT_DIR" ]; then
        target="$OUT_DIR/pdf/$rel_base.pdf"
        mkdir -p "$(dirname "$target")"
    else
        target="${file%.pd}.pdf"
    fi

    svg="$TMPDIR_RUN/$(basename "$rel_base").svg"

    if ! python3 "$RENDERER" "$file" -o "$svg" 2>"$TMPDIR_RUN/err"; then
        echo "  ${RED}❌ Rendern fehlgeschlagen: $rel${NC}"
        sed -n '1,3p' "$TMPDIR_RUN/err" | sed 's/^/       /'
        FAILED=$((FAILED + 1))
        continue
    fi

    if ! rsvg-convert -f pdf -o "$target" "$svg" 2>"$TMPDIR_RUN/err"; then
        echo "  ${RED}❌ rsvg-convert fehlgeschlagen: $rel${NC}"
        sed -n '1,3p' "$TMPDIR_RUN/err" | sed 's/^/       /'
        FAILED=$((FAILED + 1))
        continue
    fi

    if [ "$KEEP_SVG" = "1" ]; then
        cp "$svg" "${target%.pdf}.svg"
    fi

    size=$(wc -c < "$target" | tr -d ' ')
    echo "  ${GREEN}✅${NC} ${target#"$PWD"/}  (${size} Bytes)"
    TOTAL=$((TOTAL + 1))
done < <(find "$SRC_DIR" -name '*.pd' -type f -print0 | sort -z)

echo
echo "${BLUE}----------------------------------------${NC}"
echo "  PDF erzeugt:   $TOTAL"
[ "$SKIPPED" -gt 0 ] && echo "  übersprungen:  $SKIPPED"
[ "$FAILED" -gt 0 ]  && echo "  ${RED}fehlgeschlagen: $FAILED${NC}"
echo "${BLUE}----------------------------------------${NC}"

[ "$TOTAL" -gt 0 ] || exit 1
