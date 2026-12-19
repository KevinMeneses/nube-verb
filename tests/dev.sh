#!/bin/zsh
# Copia de prueba del worktree en REAPER ("Nube Verb Dev", Effects/Nube Verb Dev/nube_verb.jsfx) y corre un script de
# pruebas contra ella. Uso: tests/dev.sh [run.sh|demos.sh|...] (por defecto run.sh). Borrar la carpeta al unir.
cd "$(dirname "$0")/.."
python3 tools/build.py >/dev/null || exit 1
D="$HOME/Library/Application Support/REAPER/Effects/Nube Verb Dev"; mkdir -p "$D"
sed "1s/^desc:Nube Verb - /desc:Nube Verb Dev - /" nube_verb.jsfx > "$D/nube_verb.jsfx"
NUBE_FX="JS:Nube Verb Dev/nube_verb.jsfx" exec zsh "tests/${1:-run.sh}" "${@:2}"
