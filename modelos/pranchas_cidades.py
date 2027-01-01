"""Junta as fotos das pecas em uma prancha por cidade e por familia comum (docs/capturas/cidades). Roda com Pillow."""
import json, os
from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.abspath(__file__)); D = f"{A}/../docs/capturas/cidades"; os.makedirs(D, exist_ok=True); cat = json.load(open(f"{A}/cidades/catalogo.json"))["pecas"]; f = lambda t: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", t)
P = [(f"pecas-{c.lower()}", f"{c}: {s}", [f"{c}Casas", f"{c}Urbano"]) for c, s in (("Valdora", "cidade dos aventureiros"), ("Ironhold", "cidade dos ferreiros"), ("Silverbrook", "cidade dos comerciantes"), ("Stonehaven", "cidade dos guerreiros"), ("Eldoria", "cidade dos encantamentos"), ("Ravenwood", "cidade dos espíritos"))] + [("pecas-comuns", "Objetos comuns às seis cidades", ["ComumCarga", "ComumPraca"]), ("pecas-caminhos", "Caminhos: um piso para cada cidade", ["ComumCaminho"])]
L = 330
for arq, t, fam in P:
    tiles = []
    for q in fam:
        rel = [n for n, d in cat.items() if d["familia"] == q]; im = Image.open(f"{A}/cidades/{cat[rel[0]]['cidade'] if not q.startswith('Comum') else 'Comum'}/{q}/variacoes.jpg"); n = len(rel); cols = round(im.width / 620); h = im.height // ((n + cols - 1) // cols)
        for i in range(n): x, y = (i % cols) * 620, (i // cols) * h; tiles.append(im.crop((x, y, x + 620, y + h)).resize((L, int(h * L / 620)), Image.LANCZOS))
    n = len(tiles); cols = 6; r = (n + cols - 1) // cols; H = tiles[0].height; W = Image.new("RGB", (cols * L, r * H + 64), (24, 28, 40)); d = ImageDraw.Draw(W); d.text((18, 14), t, font=f(30), fill=(244, 238, 224)); d.text((cols * L - 20, 24), f"{n} peças", font=f(18), fill=(150, 170, 200), anchor="ra")
    for i, q in enumerate(tiles): W.paste(q, ((i % cols) * L, 64 + (i // cols) * H))
    W.save(f"{D}/{arq}.jpg", quality=88); print(arq, n, W.size)
