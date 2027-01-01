#!/usr/bin/env bash
# Renderiza as fotos das cidades em docs/capturas/cidades, duas por vez:  bash fotos_cidades.sh [cena ...]
cd "$(dirname "$0")"; [ -f /opt/ferramentas/env.sh ] && . /opt/ferramentas/env.sh; D=../docs/capturas/cidades; mkdir -p "$D"; T=$(mktemp -d); PY=${PY:-/opt/ferramentas/geo/bin/python}; export D T PY BLENDER
uma() { timeout 400 "$BLENDER" -b --factory-startup -t 2 -P cidade_cena.py -- "$1" "$T/$1.jpg" 1600 "$2" 2>&1 | grep "pronta\|rror:"; "$PY" cena_final.py "$T/$1.jpg"; c=${1#linha_}; [ "$c" = "$1" ] && n="rua-$c" || n="casas-$(echo "$c" | tr 'A-Z' 'a-z')"; mv "$T/$1.jpg" "$D/$n.jpg"; }
export -f uma
L=("$@"); [ $# -eq 0 ] && L=(valdora ironhold silverbrook stonehaven eldoria ravenwood linha_Valdora linha_Ironhold linha_Silverbrook linha_Stonehaven linha_Eldoria linha_Ravenwood)
for c in "${L[@]}"; do case $c in linha_*) echo "$c 12";; *) echo "$c 24";; esac; done | xargs -P 2 -L 1 bash -c 'uma "$0" "$1"'
