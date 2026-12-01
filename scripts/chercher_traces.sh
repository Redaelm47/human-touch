#!/bin/sh
# Ancien point d'entrée, gardé pour compatibilité : appelle chercher_traces.py.
# Usage : chercher_traces.sh <dossier du dépôt> [--tout]
ICI=$(dirname "$0")
for PY in python3 python py; do
  if "$PY" -c "import sys" >/dev/null 2>&1; then
    exec "$PY" -I "$ICI/chercher_traces.py" "$@"
  fi
done
echo "Python introuvable (essayé : python3, python, py)." >&2
exit 1
