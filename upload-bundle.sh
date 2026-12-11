#!/bin/bash
#
# upload-bundle.sh — stellt die Dateien zusammen, die in die Arcana-Sammlung
# "ragpd" hochgeladen werden.
#
# Auswahl:
#   * alle .htm                          (Handbuchseiten)
#   * .md, wenn daneben eine .htm liegt  (aus html2md.sh entstanden)
#   * alle .pd                           (Patch-Quelltext, Arcana nimmt sie jetzt direkt)
#   * alle .json                         (online_pdf + online_patch + Objektverkabelung)
#   * alle .txt                          (eigenständige Texte, z. B. User Guide, Presets)
#
# Bewusst NICHT dabei: die Patch-Markdowns (Lesedokumente für Menschen) und
# die PDFs (nur als verlinktes Ziel).
#
# Die Verzeichnisstruktur bleibt erhalten. Ausgabe ist ein Ordner plus MANIFEST.txt.
#
# Aufruf:
#   ./upload-bundle.sh                 # nach ../ragpd-upload
#   OUT=/pfad ./upload-bundle.sh       # anderer Zielordner
#   ZIP=1 ./upload-bundle.sh           # zusätzlich ein .zip daneben

set -uo pipefail
shopt -s nullglob

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR" || exit 1

OUT="${OUT:-../ragpd-upload}"
ZIP="${ZIP:-0}"

GREEN=$'\033[0;32m'; BLUE=$'\033[0;34m'; YELLOW=$'\033[1;33m'; NC=$'\033[0m'

[ -d doc ] || { echo "Bitte aus der Repo-Wurzel starten (doc/ erwartet)." >&2; exit 1; }

rm -rf "$OUT"
mkdir -p "$OUT"

manifest="$OUT/MANIFEST.txt"
{
    echo "Arcana-Sammlung ragpd"
    echo "erzeugt: $(date '+%Y-%m-%d %H:%M')"
    echo
} > "$manifest"

n_htm=0; n_md=0; n_pd=0; n_json=0; n_txt=0

# Nur echte Dateien mit Inhalt: keine versteckten Artefakte (z. B. das leere
# doc/.json des alten Generators) und keine 0-Byte-Dateien im Upload-Paket.
kopiere() {
    local quelle="$1"
    mkdir -p "$OUT/$(dirname "$quelle")"
    cp "$quelle" "$OUT/$quelle"
}

hochladen() {
    local datei="$1"
    case "$(basename "$datei")" in
        .*) return 1 ;;            # versteckte Dateien
    esac
    [ -s "$datei" ] || return 1    # leere Dateien
    return 0
}

# 1) .htm und die zugehörigen .md
while IFS= read -r -d '' htm; do
    hochladen "$htm" || continue
    kopiere "$htm"; n_htm=$((n_htm + 1))
    md="${htm%.htm}.md"
    if [ -f "$md" ]; then
        kopiere "$md"; n_md=$((n_md + 1))
    fi
done < <(find doc externals -name '*.htm' -type f -print0 | sort -z)

# 2) .pd, .json, .txt (NUL-getrennt, damit Leerzeichen in Namen nicht stören)
while IFS= read -r -d '' datei; do
    hochladen "$datei" || continue
    kopiere "$datei"; n_pd=$((n_pd + 1))
done < <(find doc externals -name '*.pd' -type f -print0 | sort -z)

while IFS= read -r -d '' datei; do
    hochladen "$datei" || continue
    kopiere "$datei"; n_json=$((n_json + 1))
done < <(find doc externals -name '*.json' -type f -print0 | sort -z)

while IFS= read -r -d '' datei; do
    hochladen "$datei" || continue
    kopiere "$datei"; n_txt=$((n_txt + 1))
done < <(find doc externals -name '*.txt' -type f -print0 | sort -z)

{
    echo "Umfang:"
    echo "  .htm   $n_htm"
    echo "  .md    $n_md   (nur die aus .htm entstandenen)"
    echo "  .pd    $n_pd"
    echo "  .json  $n_json"
    echo "  .txt   $n_txt"
    echo
    echo "Nicht enthalten: Patch-Markdowns (*.md ohne .htm daneben), PDFs sowie"
    echo "versteckte und leere Dateien. external.json (Autor, Repository, Lizenz)"
    echo "ist enthalten."
    echo
    echo "Dateien:"
    (cd "$OUT" && find . -type f ! -name MANIFEST.txt | sort | sed 's|^\./||')
} >> "$manifest"

groesse="$(du -sh "$OUT" | cut -f1)"
echo "${BLUE}Upload-Paket:${NC} $OUT  ($groesse)"
echo "  .htm $n_htm · .md $n_md · .pd $n_pd · .json $n_json · .txt $n_txt"

if [ "$ZIP" = "1" ]; then
    ziel="${OUT%/}.zip"
    (cd "$OUT/.." && zip -qr "$(basename "$ziel")" "$(basename "$OUT")")
    echo "${GREEN}Zip:${NC} $ziel ($(du -h "$ziel" | cut -f1))"
fi

echo
echo "${YELLOW}Hinweis:${NC} der Upload in Arcana braucht eine angemeldete Sitzung;"
echo "  die Dateien in $OUT im Browser in den Ordner ragpd ziehen."
