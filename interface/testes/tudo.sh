#!/bin/bash
# Bateria completa, dividida por aparelho e em paralelo. Uso: tudo.sh
cd "$(dirname "$0")"; L=(); for m in letra30 normal semImagem; do for a in emPe pequeno deitado emPeAlto tablet note controle pc; do L+=("telas:$a/$m"); done; done; for a in deitado pequeno emPe emPeAlto tablet; do L+=("polegar:$a"); done
LARGURA=900 LINHAS=12 ./partes.sh "${L[@]}" botoes:pc botoes:deitado botoes:emPe inventario combate ajustes arena pets servidor falhas interacao controle girar pacote mundo | grep -v "^TOTAL" | tee /dev/stderr 2>&1 >/dev/null | awk '/conferencias/ { c += $2; f += $4 } END { print "SOMA:", c, "conferencias,", f, "falhas" }'
