#!/bin/bash
# uso: interface/arte/gera_equipamentos.sh [Ids...]      fotografa os icones dos equipamentos (4 processos). Sem nomes: faz so os que faltam
[ -f /opt/ferramentas/env.sh ] && . /opt/ferramentas/env.sh; cd "$(dirname "$0")"; export OMP_NUM_THREADS=1; S=saida/equipamentos; mkdir -p $S; L=("$@"); [ $# = 0 ] || for i in "$@"; do rm -f "$S/$i.npy"; done
for volta in 1 2; do F=(); [ ${#L[@]} = 0 ] && mapfile -t L < <(ls -d ../../equipamentos/biblioteca/*/*/ | xargs -n1 basename); for i in "${L[@]}"; do [ -f "$S/$i.npy" ] || F+=("$i"); done; [ ${#F[@]} = 0 ] && break      # o Blender as vezes cai no meio de um lote: repete o que faltou
  for k in 0 1 2 3; do timeout 500 "$BLENDER" -b --factory-startup -P icones_equipamentos.py -- "$PWD/$S" $k 4 "${F[@]}" 2>&1 | grep -E "Error|rror:" & done; wait; done; echo "$(ls $S/*.npy | wc -l) icones"
