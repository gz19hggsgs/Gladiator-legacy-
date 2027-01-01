"""Junta as folhas de variacoes em uma prancha por categoria (docs/capturas/biblioteca). Roda com Pillow."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.abspath(__file__)); D = f"{A}/../docs/capturas/biblioteca"; os.makedirs(D, exist_ok=True); cat = json.load(open(f"{A}/biblioteca/catalogo.json")); f = lambda t: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", t)
T = {"01-arvores": "Árvores", "02-arbustos-e-flores": "Arbustos, gramíneas, flores e samambaias", "03-cogumelos-e-fantasia": "Cogumelos e plantas de fantasia", "04-luminosas": "Plantas luminosas", "05-rochas": "Rochas e formações", "06-troncos-e-raizes": "Troncos, galhos e raízes", "07-agua-e-margem": "Água e margem", "08-cavernas": "Cavernas", "09-cachoeiras": "Cachoeiras"}
L = 360; K = L / 620; P = int(80 * K)
for c, t in T.items():
    fam = sorted({d["familia"] for d in cat.values() if d["categoria"] == c}, key=lambda q: [d["familia"] for d in cat.values()].index(q)); tiles = []
    for q in fam:
        im = Image.open(f"{A}/biblioteca/{c}/{q}/variacoes.jpg"); rel = [n for n, d in cat.items() if d["familia"] == q]; n = len(rel); cols = round(im.width / 620); h = im.height // ((n + cols - 1) // cols)
        for i in range(n): x, y = (i % cols) * 620, (i // cols) * h; tiles.append(im.crop((x, y, x + 620, y + h)).resize((L, int(h * K)), Image.LANCZOS))
    n = len(tiles); cols = 4 if n <= 8 else 5 if n <= 15 else 6; cols = 3 if n in (5, 6, 9) else cols; r = (n + cols - 1) // cols; H = tiles[0].height; W = Image.new("RGB", (cols * L, r * H + 64), (24, 28, 40)); d = ImageDraw.Draw(W); d.text((18, 14), t, font=f(30), fill=(244, 238, 224)); d.text((cols * L - 20, 24), f"{n} peças", font=f(18), fill=(150, 170, 200), anchor="ra")
    for i, q in enumerate(tiles): W.paste(q, ((i % cols) * L, 64 + (i // cols) * H))
    W.save(f"{D}/{c}.jpg", quality=90); print(c, n, W.size)
