#!/bin/bash
#
# doc-to-md.sh — erzeugt je Patch im doc-Baum eine Markdown-Kurzdokumentation.
#
# Gleiches Format wie bei den Externals (Kopf mit PDF-Link zuerst, Kennzahlen,
# Beschreibung, "## Ablauf"), aber ohne die Sektion "Beteiligte Klassen":
# bei 351 Patches würde dieselbe Klassenbeschreibung hundertfach im Korpus
# stehen und im RAG fast identische Chunks erzeugen. Die Semantik steht
# stattdessen einmal zentral in doc/pd-klassen.md (siehe doc-classes-md.sh).
#
# Aufruf:
#   ./doc-to-md.sh
#   DOC_DIR=doc ./doc-to-md.sh          # anderer Baum
#   WITH_CLASSES=1 ./doc-to-md.sh       # Klassenliste doch je Patch

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
DOC_DIR="${DOC_DIR:-doc}"
WITH_CLASSES="${WITH_CLASSES:-0}"

# Skripte liegen in der Repo-Wurzel; DOC_DIR ist relativ dazu
case "$DOC_DIR" in
    /*) export SRC_DIR="$DOC_DIR" ;;
    *)  export SRC_DIR="$DOC_DIR" ;;
esac
export TITLE="${TITLE:-Pure Data documentation (doc)}"
export WITH_CLASSES

exec "$SCRIPT_DIR/pd-externals-to-md.sh"
