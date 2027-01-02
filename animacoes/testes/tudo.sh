#!/bin/bash
# Bateria das animacoes, em paralelo. Uso: tudo.sh [pasta com as provas de exporta.py]
cd "$(dirname "$0")/../../interface/testes"; L=/opt/ferramentas/bin/lune; J=../../animacoes/testes/jogo.luau; P=()
for i in 0 1 2 3; do P+=("$J transicao:$i/4"); done; for p in basico mira vida corpos servidor celular peso; do P+=("$J $p"); done; for i in 0 1 2 3 4 5 6 7; do P+=("$J todas:$i/8"); done
T=$(mktemp -d); printf '%s\n' "${P[@]}" | xargs -P "$(nproc)" -I{} sh -c "timeout 110 $L run {} 2>&1 | grep -v '^Animacoes:\|maior tranco'" | tee "$T/a" | grep -v ' 0 falhas$' | cut -c1-320
if [ -n "$1" ]; then cd ../../animacoes/testes; printf 'fiel.luau %s 0/3\nfiel.luau %s 1/3\nfiel.luau %s 2/3\n' "$1" "$1" "$1" | xargs -P 3 -I{} sh -c "timeout 110 $L run {} 2>&1 | tail -4 | cut -c1-320"; fi
awk '/conferencias/ { c += $2; f += $4; n++ } END { print "SOMA:", n, "partes,", c, "conferencias,", f, "falhas" }' "$T/a"; rm -r "$T"
