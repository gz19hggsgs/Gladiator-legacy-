#!/bin/bash
# Refaz as imagens de docs/capturas/interface com a interface que o codigo monta. Uso: FONTE_JOGO=DenkOne-Regular.ttf capturas.sh
cd "$(dirname "$0")"; rm -f fotos/*; SAI=../../docs/capturas/interface; mkdir -p "$SAI"
Q="pc:Inicio pc:HUD pc-combate pc:Inventario pc:Equipamento pc:Pets pc-ranking pc:Ajustes pc-controles pc:Mapa pc-patente pc-confirma pc-semImagem deitado:Inicio deitado-combate deitado:Inventario deitado:Equipamento deitado:Pets deitado-ranking deitado:Ajustes deitado:Mapa deitado:Menu emPe-combate emPe:Inventario emPe:Equipamento emPe:Pets emPe-ranking emPe:Ajustes emPe:Mapa emPe:Menu tablet-combate tablet:Inventario"
printf '%s\n' $Q | xargs -P "$(nproc)" -I{} bash -c 'q={}; if [[ $q == *:* ]]; then /opt/ferramentas/bin/lune run prova.luau ${q%%:*} ${q##*:}; else /opt/ferramentas/bin/lune run cenas.luau $q; fi 2>&1 | grep -v "^ok$" | head -5'
node desenha.js "${FONTE_JOGO:?diga onde esta a fonte DenkOne}"
/opt/ferramentas/geo/bin/python - "$SAI" <<'P'
import glob, os, sys
from PIL import Image
S = sys.argv[1]; abre = lambda n: Image.open(f"fotos/{n}.png").convert("RGB")
for f in glob.glob("fotos/pc-*.png") + glob.glob("fotos/tablet-*.png"): Image.open(f).convert("RGB").save(f"{S}/{os.path.basename(f)[:-4].lower()}.jpg", quality=88)
def folha(nomes, col, alt, sai):      # celulares lado a lado
    I = [abre(n) for n in nomes]; I = [i.resize((round(i.width * alt / i.height), alt), Image.LANCZOS) for i in I]; w = max(i.width for i in I); g = 18; r = -(-len(I) // col); F = Image.new("RGB", (w * col + g * (col + 1), alt * r + g * (r + 1)), "#1d1a2b")
    for k, i in enumerate(I): F.paste(i, (g + (k % col) * (w + g), g + (k // col) * (alt + g)))
    F.save(f"{S}/{sai}.jpg", quality=88)
folha(["deitado-inicio", "deitado-combate", "deitado-Inventario", "deitado-Equipamento", "deitado-Pets", "deitado-ranking", "deitado-Ajustes", "deitado-Mapa", "deitado-Menu"], 3, 460, "celular-deitado"); folha(["emPe-combate", "emPe-Inventario", "emPe-Equipamento", "emPe-Pets", "emPe-ranking", "emPe-Ajustes", "emPe-Mapa", "emPe-Menu"], 4, 960, "celular-em-pe")
abre("deitado-combate").save(f"{S}/celular-hud.jpg", quality=90)
P
