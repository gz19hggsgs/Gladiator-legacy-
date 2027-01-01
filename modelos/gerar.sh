#!/bin/bash
# uso: modelos/gerar.sh [--final] carvalho rocha ...   (ate 3 ao mesmo tempo; sai em modelos/saida/<familia>)
# precisa do Blender e da skill roblox-modelagem-detalhada: FORJA = caminho do modelar.py dela
[ -f /opt/ferramentas/env.sh ] && . /opt/ferramentas/env.sh; cd "$(dirname "$0")"; S=$(mktemp -d); export S; M=--rascunho; [ "$1" = --final ] && { M=; shift; }
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c "timeout 400 python3 \"\$FORJA\" rodar \$PWD/{}.py $M > $S/{}.log 2>&1"
for m in "$@"; do echo "== $m: $(grep -vE 'MeshOpt|assado|folha de rev|agora abra|no total' $S/$m.log | grep forja | sed 's/\[forja\] //' | cut -c1-330 | tr '\n' '|')"; done
