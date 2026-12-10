#!/bin/bash
#
# externals-index.sh — schreibt externals/README.md: Übersicht aller Externals
# mit Autor, Upstream-Repository und Lizenz.
#
# Quelle ist externals/<slug>/external.json:
#
#   {
#     "slug": "lct",
#     "title": "Live Coding Toolkit for Pure Data",
#     "abbreviation": "LCT",
#     "author": "Andrew R. Brown",
#     "repository": "https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data",
#     "homepage": "https://www.explodingart.com/arb/",
#     "license": "MIT",
#     "license_file": "LICENSE",
#     "year": 2021
#   }
#
# Aufruf:
#   ./externals-index.sh

set -uo pipefail
shopt -s nullglob

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR" || exit 1

RED=$'\033[0;31m'; GREEN=$'\033[0;32m'; YELLOW=$'\033[1;33m'; NC=$'\033[0m'

[ -d externals ] || { echo "${RED}Fehler: externals/ nicht gefunden${NC}" >&2; exit 1; }

ziel="externals/README.md"
tmp="$(mktemp "${TMPDIR:-/tmp}/extidx.XXXXXX")" || exit 1
trap 'rm -f "$tmp"' EXIT

{
    echo "# Externals"
    echo
    echo "Bibliotheken unter \`externals/\`, jeweils mit eigenem Upstream-Repository"
    echo "und eigener Lizenz. Erzeugt aus \`externals/<slug>/external.json\`"
    echo "durch \`externals-index.sh\` — nicht von Hand bearbeiten."
    echo
    echo "| Kürzel | Bibliothek | Autor | Repository | Lizenz | Umfang |"
    echo "|---|---|---|---|---|---|"
} > "$tmp"

anzahl=0
for meta in externals/*/external.json; do
    dir="$(dirname "$meta")"
    slug="$(basename "$dir")"
    titel="$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1],encoding="utf-8")).get("title",""))' "$meta" 2>/dev/null)"
    autor="$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1],encoding="utf-8")).get("author",""))' "$meta" 2>/dev/null)"
    repo="$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1],encoding="utf-8")).get("repository",""))' "$meta" 2>/dev/null)"
    lizenz="$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1],encoding="utf-8")).get("license",""))' "$meta" 2>/dev/null)"
    patches="$(find "$dir" -name '*.pd' -type f | wc -l | tr -d ' ')"
    [ -n "$titel" ] || titel="$slug"
    [ -n "$autor" ] || autor="—"
    [ -n "$lizenz" ] || lizenz="—"
    if [ -n "$repo" ]; then
        repo_spalte="<$repo>"
    else
        repo_spalte="—"
    fi
    printf '| `%s` | %s | %s | %s | %s | %s Patches |\n' \
        "$slug" "$titel" "$autor" "$repo_spalte" "$lizenz" "$patches" >> "$tmp"
    anzahl=$((anzahl + 1))
done

{
    echo
    echo "Die Lizenzen der Bibliotheken gelten jeweils für ihren Ordner und stehen"
    echo "dort als Datei (siehe \`license_file\` in der \`external.json\`); sie sind"
    echo "nicht die BSD-Lizenz der Pd-Dokumentation im \`doc\`-Ordner."
} >> "$tmp"

if [ "$anzahl" -eq 0 ]; then
    echo "${YELLOW}Warnung: keine external.json gefunden — nur der Rahmen wird geschrieben${NC}" >&2
fi

mv "$tmp" "$ziel"
trap - EXIT
echo "${GREEN}geschrieben:${NC} $ziel ($anzahl Externals)"
