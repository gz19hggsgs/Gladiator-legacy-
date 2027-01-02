"""Monta as imagens do guia a partir das fotos de fotos.py. uso: galeria.py pasta_so pasta_corpo saida"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{AQ}/.."); from itens import *
so, co, sai = sys.argv[1:4]; os.makedirs(sai, exist_ok=True); FT = os.environ.get("FONTE_LOGO", "/tmp/claude-0/s/438595172566/scratchpad/fontes/DenkOne-Regular.ttf"); FT = FT if os.path.exists(FT) else "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"      # DenkOne, a letra da interface
f = lambda t: ImageFont.truetype(FT, t); CREME, OURO, APAGADO = "#f6ead0", "#f0b964", "#c9c2dc"
def cabe(d, x, t, tam, larg):
    while tam > 12 and d.textlength(t, font=f(tam)) > larg: tam -= 1
    return f(tam)
W, H = 480, 600; B = f"{AQ}/../biblioteca"
for c, (pasta, nome) in enumerate(CATS, 1):
    ids = [i for i in I if I[i][0] == c]; im = Image.new("RGB", (4 * W, H + 148), "#1b182a"); d = ImageDraw.Draw(im); d.text((24, 32), nome, font=f(34), fill=CREME, anchor="lm")
    for k, i in enumerate(ids):
        for q, p in enumerate((f"{so}/{i}.png", f"{co}/{i}_corpo.png")): im.paste(Image.open(p).resize((W, H), Image.LANCZOS), ((2 * k + q) * W, 64))
        d.text((2 * k * W + 22, 64 + H + 28), I[i][1], font=cabe(d, 0, I[i][1], 28, 2 * W - 44), fill=OURO, anchor="lm"); d.text((2 * k * W + 22, 64 + H + 60), I[i][3], font=cabe(d, 0, I[i][3], 18, 2 * W - 44), fill=CREME, anchor="lm")
        u = Image.new("RGB", (2 * W, H)); u.paste(im.crop((2 * k * W, 64, 2 * k * W + 2 * W, 64 + H)), (0, 0)); u.save(f"{B}/{pasta}/{i}/foto.jpg", quality=88)
    d.line((2 * W, 64, 2 * W, 64 + H), fill="#1b182a", width=4); im.save(f"{sai}/{pasta}.jpg", quality=88)
w, h = 300, 375; im = Image.new("RGB", (10 * w, 5 * (h + 34)), "#1b182a"); d = ImageDraw.Draw(im)
for k, i in enumerate(I): x, y = k % 10 * w, k // 10 * (h + 34); im.paste(Image.open(f"{so}/{i}.png").resize((w, h), Image.LANCZOS), (x, y)); d.text((x + w / 2, y + h + 17), I[i][1], font=cabe(d, 0, I[i][1], 20, w - 16), fill=CREME, anchor="mm")
im.save(f"{sai}/todos.jpg", quality=86); print(len(os.listdir(sai)), "imagens em", sai)
