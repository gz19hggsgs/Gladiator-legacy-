#!/usr/bin/env bash
# Gera a versao final de todas as familias das cidades, tres por vez.
cd "$(dirname "$0")"
for lote in "valdora_casas valdora_urbano ironhold_casas" "ironhold_urbano silverbrook_casas silverbrook_urbano" "stonehaven_casas stonehaven_urbano eldoria_casas" "eldoria_urbano ravenwood_casas ravenwood_urbano" "comum_carga comum_praca comum_caminho"; do
  bash gerar.sh --final $lote 2>&1 | grep -o "== [a-z_]*\|FALHOU.*\|Error.*\|[A-Za-z]*: [0-9.]* x.*malha(s)" | cut -c1-200
done
