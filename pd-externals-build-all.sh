#!/bin/bash
#
# pd-externals-build-all.sh
# Erzeugt für JEDES External unter $EXTERNALS_ROOT die Doku-Artefakte:
#   txt (Patch 1:1) · pdf (aus den im Pd-GUI gedruckten .ps) · json · md (mit Ablauf)
#
# Ein External ist ein Unterordner von pure-data/externals/ mit .pd-Dateien.
# Der Ordnername ist der Slug und erscheint in den URLs:
#   https://github.com/einkilometer/pure-data/tree/main/externals/<slug>/<patch>.pdf
#
# Aufruf:
#   ./pd-externals-build-all.sh                     # alle Externals
#   EXTERNAL=lct ./pd-externals-build-all.sh      # nur eines
#   OUT_DIR=staging ./pd-externals-build-all.sh     # nach staging/<slug>/{txt,pdf,json,md}
#   PDF_FALLBACK=1 ./pd-externals-build-all.sh      # ohne .ps den Renderer nutzen

set -uo pipefail
shopt -s nullglob

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
. "$SCRIPT_DIR/pd-externals-common.sh"

EXTERNAL="${EXTERNAL:-}"        # leer = alle Unterordner mit .pd
OUT_DIR="${OUT_DIR:-}"
PDF_FALLBACK="${PDF_FALLBACK:-0}"

[ -d "$EXTERNALS_ROOT" ] || { echo "${RED}Fehler: $EXTERNALS_ROOT nicht gefunden${NC}" >&2; exit 1; }

run_step() {
    local name="$1" script="$2"
    [ -x "$script" ] || chmod +x "$script" 2>/dev/null
    if ! "$script"; then
        echo "${RED}  Schritt '$name' fehlgeschlagen${NC}" >&2
        return 1
    fi
    return 0
}

# --- Ziele bestimmen -----------------------------------------------------------
targets=()
if [ -n "$EXTERNAL" ]; then
    targets=("$EXTERNALS_ROOT/$EXTERNAL")
else
    while IFS= read -r d; do
        targets+=("$d")
    done < <(find "$EXTERNALS_ROOT" -mindepth 1 -maxdepth 1 -type d | sort)
fi

status=0
ges_pd=0; ges_txt=0; ges_pdf=0; ges_json=0; ges_md=0
verarbeitet=0

for dir in "${targets[@]}"; do
    slug="$(basename "$dir")"

    if [ ! -d "$dir" ]; then
        echo "${RED}Fehler: External nicht gefunden: $dir${NC}" >&2
        status=1
        continue
    fi
    if [ -z "$(find "$dir" -maxdepth 1 -name '*.pd' -print -quit)" ]; then
        echo "${YELLOW}übersprungen: $slug (keine .pd im Wurzelverzeichnis)${NC}"
        continue
    fi

    verarbeitet=$((verarbeitet + 1))
    echo
    echo "${BLUE}================================================================${NC}"
    echo "${BLUE}External: $slug${NC}"
    echo "${BLUE}================================================================${NC}"

    export SRC_DIR="$dir"
    unset TITLE
    if [ -n "$OUT_DIR" ]; then
        export OUT_DIR="$OUT_DIR/$slug"
    else
        export OUT_DIR=""
    fi

    run_step txt "$SCRIPT_DIR/pd-externals-to-txt.sh" || status=1

    # PDF: exakt aus den im Pd-GUI gedruckten .ps; ohne .ps nur mit PDF_FALLBACK=1
    if [ -n "$(find "$dir" -name '*.ps' -type f -print -quit)" ]; then
        echo
        echo "${BLUE}PDF-Stufe: aus vorhandenen .ps (exakte Pd-Darstellung)${NC}"
        # Ghostscript ist nicht byte-deterministisch (IDs/Zeitstempel im PDF),
        # deshalb vorhandene PDFs standardmäßig behalten. Neu erzeugen: FORCE_PDF=1
        if [ -n "${FORCE_PDF:-}" ]; then
            export SKIP_EXISTING=0
        else
            export SKIP_EXISTING="${SKIP_EXISTING:-1}"
        fi
        run_step pdf "$SCRIPT_DIR/pd-externals-ps2pdf.sh" || status=1
    elif [ "$PDF_FALLBACK" = "1" ]; then
        echo
        echo "${YELLOW}PDF-Stufe: keine .ps gefunden → Fallback-Renderer${NC}"
        run_step pdf "$SCRIPT_DIR/pd-externals-to-pdf.sh" || status=1
    else
        echo
        echo "${YELLOW}PDF-Stufe übersprungen ($slug): keine .ps gefunden.${NC}"
        echo "  Erst die Patches im Pd-GUI drucken (Datei ▶ Print…), dann erneut starten."
    fi

    run_step json "$SCRIPT_DIR/pd-externals-to-json.sh" || status=1
    run_step md   "$SCRIPT_DIR/pd-externals-to-md.sh"   || status=1

    n_pd=$(find   "$dir" -name '*.pd' -type f   | wc -l | tr -d ' ')
    n_txt=$(find  "$dir" -name "*$TXT_EXT" -type f  | wc -l | tr -d ' ')
    n_pdf=$(find  "$dir" -name '*.pdf' -type f  | wc -l | tr -d ' ')
    n_json=$(find "$dir" -name '*.json' -type f | wc -l | tr -d ' ')
    n_md=$(find   "$dir" -name '*.md' -type f   | wc -l | tr -d ' ')

    echo
    echo "  ${slug}: $n_pd Patches · TXT $n_txt · PDF $n_pdf · JSON $n_json · MD $n_md"

    [ "$n_pdf" -lt "$n_pd" ] && echo "  ${YELLOW}⚠️  $((n_pd - n_pdf)) Patch(es) ohne PDF${NC}"

    ges_pd=$((ges_pd + n_pd)); ges_txt=$((ges_txt + n_txt))
    ges_pdf=$((ges_pdf + n_pdf)); ges_json=$((ges_json + n_json)); ges_md=$((ges_md + n_md))
done

echo
echo "${BLUE}================================================================${NC}"
echo "  Externals verarbeitet: $verarbeitet"
echo "  Patches: $ges_pd   TXT: $ges_txt   PDF: $ges_pdf   JSON: $ges_json   MD: $ges_md"
if [ -n "$OUT_DIR" ]; then
    echo "  Staging: $OUT_DIR/<slug>/"
fi
echo "${BLUE}================================================================${NC}"

exit $status
