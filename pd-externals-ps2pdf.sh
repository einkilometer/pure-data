#!/bin/bash
#
# pd-externals-ps2pdf.sh
# Konvertiert vorhandene PostScript-Dateien (.ps) eines Pd-Externals nach PDF.
#
# Hintergrund: Die .ps-Dateien entstehen im Pd-GUI über "Print"
# ($tkcanvas postscript, tcl/pd_menucommands.tcl) — das ist die exakte
# Darstellung. Diese Stufe macht daraus PDF, ohne die Grafik neu zu zeichnen.
#
# Warum Ghostscript und nicht CoreGraphics: CGPSConverter existiert in macOS 26
# zwar noch als API, liefert aber 0 Seiten (getestet) — der PostScript-Interpreter
# wurde entfernt. cupsfilter hat keinen PS→PDF-Filter mehr, pstopdf gibt es seit
# 10.9 nicht mehr.
#
# Konverter (in dieser Reihenfolge gesucht):
#   $GS                          explizit gesetzt
#   ps2pdf                       (Ghostscript-Wrapper im PATH)
#   gs                           (Ghostscript im PATH)
#   ../../tools/gs-env/bin/gs    (mitgelieferte Installation außerhalb des Repos)
#
# Hinweis: macOS 26 bringt keinen PS-Konverter mehr mit (kein ps2pdf/gs,
# pstopdf entfernt, cupsfilter ohne PS-Filter, CGPSConverter liefert 0 Seiten).
# Wenn kein Ghostscript vorhanden ist, legt das Skript die mitgelieferte
# Variante unter ../../tools/gs-env nicht selbst an — siehe Fehlermeldung.
#
# Aufruf:
#   EXTERNAL=lct ./pd-externals-ps2pdf.sh
#   OUT_DIR=staging EXTERNAL=lct ./pd-externals-ps2pdf.sh
#   SKIP_EXISTING=1 EXTERNAL=lct ./pd-externals-ps2pdf.sh   # vorhandene PDFs behalten
#
# Ausgabe: <Verzeichnis der .ps>/<name>.pdf   bzw.  $OUT_DIR/pdf/<rel>.pdf

set -uo pipefail
shopt -s nullglob

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
. "$SCRIPT_DIR/pd-externals-common.sh"

SRC_DIR="${SRC_DIR:-}"
EXTERNAL="${EXTERNAL:-}"
OUT_DIR="${OUT_DIR:-}"          # leer = direkt neben die .ps
SKIP_EXISTING="${SKIP_EXISTING:-0}"
resolve_src_dir

# --- Konverter bestimmen -------------------------------------------------------
BUNDLED_GS="${BUNDLED_GS:-$SCRIPT_DIR/../../tools/gs-env/bin/gs}"

CONVERTER=""
GS_BIN=""
if [ -n "${GS:-}" ]; then
    [ -x "$GS" ] || fail "GS ist gesetzt, aber nicht ausführbar: $GS"
    CONVERTER="gs"; GS_BIN="$GS"
elif command -v ps2pdf >/dev/null 2>&1; then
    CONVERTER="ps2pdf"
elif command -v gs >/dev/null 2>&1; then
    CONVERTER="gs"; GS_BIN="$(command -v gs)"
elif [ -x "$BUNDLED_GS" ]; then
    CONVERTER="gs"; GS_BIN="$BUNDLED_GS"
fi

echo "${BLUE}========================================${NC}"
echo "${BLUE}Pd-External: PS → PDF${NC}"
echo "${BLUE}========================================${NC}"
echo "  Quelle:    $SRC_DIR"
if [ -n "$OUT_DIR" ]; then
    echo "  Ausgabe:   $OUT_DIR/pdf (Staging)"
else
    echo "  Ausgabe:   neben der jeweiligen .ps"
fi

if [ -z "$CONVERTER" ]; then
    cat >&2 <<EOF
${RED}Kein PostScript-Konverter gefunden.${NC}

Weder "ps2pdf" noch "gs" sind im PATH. Auf macOS ist ab Werk keiner dabei
(cupsfilter kann PS nicht mehr nach PDF wandeln, pstopdf gibt es nicht mehr).

Eine mitgelieferte Installation liegt unter ../../tools/gs-env/bin/gs — fehlt sie,
kann sie ohne Systemeingriff so angelegt werden (micromamba, ca. 62 MB):

    cd ../../tools
    HOME=$PWD/home MAMBA_ROOT_PREFIX=$PWD/mamba-root \
      XDG_CACHE_HOME=$PWD/cache XDG_DATA_HOME=$PWD/data \
      ./bin/micromamba create -y -p $PWD/gs-env -c conda-forge ghostscript

Alternativ (baut auf macOS/Intel aus dem Quellcode, ohne Bottle):
    brew install ghostscript

Oder explizit setzen:
    GS=/pfad/zu/gs ./pd-externals-ps2pdf.sh
EOF
    exit 1
fi
if [ "$CONVERTER" = "gs" ]; then
    echo "  Konverter: gs $("$GS_BIN" --version 2>/dev/null)  ($GS_BIN)"
else
    echo "  Konverter: ps2pdf ($(command -v ps2pdf))"
fi

TOTAL=0
FAILED=0
SKIPPED=0
TMPDIR_RUN="$(mktemp -d "${TMPDIR:-/tmp}/ps2pdf.XXXXXX")" || fail "mktemp fehlgeschlagen"
trap 'rm -rf "$TMPDIR_RUN"' EXIT

while IFS= read -r -d '' ps; do
    rel="${ps#"$SRC_DIR"/}"
    rel_base="${rel%.ps}"

    # Pd schlägt im Druckdialog "<patch>.pd.ps" vor (rootname des Fensternamens
    # + .ps). Für die URLs muss die Datei aber "<patch>.pdf" heißen, also das
    # angehängte ".pd" entfernen.
    case "$rel_base" in
        *.pd) rel_base="${rel_base%.pd}" ;;
    esac

    if [ -z "$rel_base" ]; then
        SKIPPED=$((SKIPPED + 1))
        continue
    fi

    # Vermutlich veraltete Doppelung "<patch>.pd.pdf" (z. B. manuell im
    # Vorschau-Dialog erzeugt) — nur Hinweis, nicht löschen.
    if [ -f "$(dirname "$ps")/$(basename "$rel_base").pd.pdf" ]; then
        echo "  ${YELLOW}⚠️  daneben liegt noch $(basename "$rel_base").pd.pdf — bitte prüfen/entfernen${NC}"
    fi

    if [ -n "$OUT_DIR" ]; then
        target="$OUT_DIR/pdf/$rel_base.pdf"
        mkdir -p "$(dirname "$target")"
    else
        target="$(dirname "$ps")/$(basename "$rel_base").pdf"
    fi

    if [ "$SKIP_EXISTING" = "1" ] && [ -s "$target" ]; then
        echo "  ${YELLOW}⏭️${NC}  ${target#"$PWD"/}  (existiert)"
        SKIPPED=$((SKIPPED + 1))
        continue
    fi

    err="$TMPDIR_RUN/err"
    if [ "$CONVERTER" = "ps2pdf" ]; then
        ps2pdf "$ps" "$target" 2>"$err"
        rc=$?
    else
        # -dEPSCrop: Seitengröße = BoundingBox der .ps (wie der Vorschau-Dialog),
        # sonst landet die Grafik auf US-Letter.
        "$GS_BIN" -q -dSAFER -dBATCH -dNOPAUSE -dNOPROMPT -dEPSCrop \
           -sDEVICE=pdfwrite -dPDFSETTINGS=/prepress \
           -sOutputFile="$target" "$ps" 2>"$err"
        rc=$?
    fi

    if [ $rc -ne 0 ] || [ ! -s "$target" ]; then
        echo "  ${RED}❌ Konvertierung fehlgeschlagen: $rel${NC}"
        sed -n '1,3p' "$err" | sed 's/^/       /'
        rm -f "$target"
        FAILED=$((FAILED + 1))
        continue
    fi

    size=$(wc -c < "$target" | tr -d ' ')
    echo "  ${GREEN}✅${NC} ${target#"$PWD"/}  (${size} Bytes)"
    TOTAL=$((TOTAL + 1))
done < <(find "$SRC_DIR" -name '*.ps' -type f -print0 | sort -z)

echo
echo "${BLUE}----------------------------------------${NC}"
echo "  PDF erzeugt:   $TOTAL"
[ "$SKIPPED" -gt 0 ] && echo "  übersprungen:  $SKIPPED"
[ "$FAILED" -gt 0 ]  && echo "  ${RED}fehlgeschlagen: $FAILED${NC}"
if [ "$TOTAL" -eq 0 ] && [ "$FAILED" -eq 0 ]; then
    echo "  ${YELLOW}Keine .ps-Dateien gefunden — erst im Pd-GUI drucken.${NC}"
fi
echo "${BLUE}----------------------------------------${NC}"

[ "$FAILED" -eq 0 ]
