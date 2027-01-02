#!/bin/bash
# uso: equipamentos/fonte/gerar.sh [--final] GladioRecruta KopeshSol ...   (4 ao mesmo tempo; sai em equipamentos/fonte/saida/<nome>)
[ -f /opt/ferramentas/env.sh ] && . /opt/ferramentas/env.sh; cd "$(dirname "$0")"; S=$(mktemp -d); export S; M=--rascunho; [ "$1" = --final ] && { M=; shift; }
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c "timeout 400 python3 \"\$FORJA\" rodar \$PWD/{}.py $M > $S/{}.log 2>&1"
for m in "$@"; do echo "== $(grep -vE 'MeshOpt|assado|folha de rev|agora abra|no total' $S/$m.log | grep -E 'forja|Error' | sed 's/\[forja\] //' | cut -c1-300 | tr '\n' '|')"; done
