#!/bin/bash
#
# pd-externals-common.sh — gemeinsame Konfiguration der External-Skripte.
#
# Wird von allen pd-externals-*.sh per "source" geladen, nicht direkt gestartet.
# Damit gibt es genau eine Stelle für Farben, Pfade, Slug-Auflösung und den
# Anzeigenamen — die Skripte selbst enthalten nur noch ihre eigene Aufgabe.
#
# Konvention: ein External ist ein Unterordner von $EXTERNALS_ROOT mit .pd-
# Dateien im Wurzelverzeichnis. Der Ordnername ist der Slug (z. B. "lct") und
# erscheint in allen URLs: …/externals/<slug>/<patch>.pdf#L1

RED=$'\033[0;31m'; GREEN=$'\033[0;32m'; YELLOW=$'\033[1;33m'
BLUE=$'\033[0;34m'; NC=$'\033[0m'

fail() { echo "${RED}Fehler: $*${NC}" >&2; exit 1; }

EXTERNALS_ROOT="${EXTERNALS_ROOT:-externals}"

# Endung der Patch-Textdatei. Die .pd selbst kann nicht in die RAG-Datenbank
# hochgeladen werden, deshalb liegt der Patch 1:1 als Text daneben. ".pd.txt"
# macht die Herkunft im Namen sichtbar; mit TXT_EXT=.txt lässt sich das
# umstellen (dann müssen JSON/MD neu erzeugt werden, weil die URLs folgen).
TXT_EXT="${TXT_EXT:-.pd.txt}"
REPO_DIR="${REPO_DIR:-pure-data}"
BASE_URL="${BASE_URL:-https://github.com/einkilometer/pure-data/tree/main}"

# Slugs aller Externals mit .pd im Wurzelverzeichnis, alphabetisch
available_externals() {
    local d
    while IFS= read -r d; do
        [ -n "$(find "$d" -maxdepth 1 -name '*.pd' -type f -print -quit 2>/dev/null)" ] \
            && printf '%s\n' "$(basename "$d")"
    done < <(find "$EXTERNALS_ROOT" -mindepth 1 -maxdepth 1 -type d 2>/dev/null | sort)
}

# SRC_DIR bestimmen:
#   - vom Aufrufer gesetzt (build-all) → übernehmen
#   - sonst EXTERNAL=<slug> verlangen (kein stiller Default auf ein bestimmtes External)
resolve_src_dir() {
    if [ -n "${SRC_DIR:-}" ] && [ -d "${SRC_DIR:-}" ]; then
        return 0
    fi
    local liste
    liste="$(available_externals | tr '\n' ' ' | sed 's/ *$//')"
    if [ -z "${EXTERNAL:-}" ]; then
        fail "EXTERNAL=<slug> nicht gesetzt.
  Vorhanden: ${liste:-keine}
  Beispiel:   EXTERNAL=lct $(basename "$0")"
    fi
    SRC_DIR="$EXTERNALS_ROOT/$EXTERNAL"
    [ -d "$SRC_DIR" ] || fail "External nicht gefunden: $SRC_DIR
  Vorhanden: ${liste:-keine}"
}

# Anzeigename eines Externals: "<Titel aus README.md> (<slug>)", sonst nur der Slug.
# Der Titel wird aus der ersten Markdown-Überschrift gelesen, damit für neue
# Externals nichts gepflegt werden muss. Überschreibbar per TITLE=...
title_for() {
    local dir="$1" slug full="" cand
    slug="$(basename "$dir")"
    for cand in "$dir/README.md" "$dir/README.MD" "$dir/readme.md" "$dir/README.txt"; do
        [ -f "$cand" ] || continue
        full="$(sed -n 's/^#[[:space:]]*//p' "$cand" | head -1)"
        [ -n "$full" ] && break
    done
    if [ -n "$full" ]; then printf '%s (%s)' "$full" "$slug"; else printf '%s' "$slug"; fi
}

# URL-Pfad ab Repo-Wurzel, z. B. "externals/lct".
# Funktioniert für Pfade relativ zur Repo-Wurzel ("externals/lct") und für
# Aufrufe aus dem übergeordneten Verzeichnis ("pure-data/externals/lct").
url_prefix_for() {
    local dir="$1" prefix
    prefix="${dir#./}"
    case "$prefix" in
        "$REPO_DIR"/*) prefix="${prefix#"$REPO_DIR"/}" ;;
    esac
    printf '%s' "$prefix"
}

# Ausgabeordner für ein External im Staging-Modus (leer = direkt neben die .pd)
out_dir_for() {
    local dir="$1"
    if [ -n "${OUT_DIR:-}" ]; then
        printf '%s/%s' "$OUT_DIR" "$(basename "$dir")"
    fi
}
