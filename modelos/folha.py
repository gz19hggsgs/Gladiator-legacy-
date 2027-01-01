"""Junta os retratos numa folha com nome, tamanho em studs e triangulos (roda fora do Blender, com Pillow)."""
import sys, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = sys.argv[1]; d = json.load(open(f"{D}/d.json")); L, n = d["lado"], len(d["dados"]); c = d["colunas"] or (n if n <= 4 else (n + 1) // 2); r = (n + c - 1) // c; e = L / 420
fonte = lambda t, b=True: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", int(t * e))
y, x = np.mgrid[0:L, 0:L] / L; t = np.clip(1 - np.hypot((x - .5) / .78, (y - .52) / .80), 0, 1)[..., None] ** 1.3
a, b = ((.05, .065, .12), (.20, .27, .42)) if d["escuro"] else ((.50, .57, .68), (.86, .90, .95)); F = (np.array(a) * (1 - t) + np.array(b) * t); P = int(54 * e)
W = Image.new("RGB", (c * L, r * (L + P)), (24, 28, 40)); dr = ImageDraw.Draw(W)
for i, (nome, tam, tri) in enumerate(d["dados"]):
    im = np.load(f"{D}/{i}.npy") / 255.; q = im[..., :3] * im[..., 3:] + F * (1 - im[..., 3:])
    if os.path.exists(f"{D}/{i}b.npy"):
        g = np.load(f"{D}/{i}b.npy") / 255.; g = Image.fromarray((g[..., :3] * g[..., 3:] * 255).astype(np.uint8)); s = sum(np.asarray(g.filter(ImageFilter.GaussianBlur(k * e))) / 255. * f for k, f in ((7, .7), (26, .95))); q = 1 - (1 - q) * (1 - np.clip(s * (1.7 if d["escuro"] else .7), 0, .9))
    im = Image.fromarray((np.clip(q, 0, 1) * 255).astype(np.uint8)); X, Y = (i % c) * L, (i // c) * (L + P); W.paste(im, (X, Y)); dr.text((X + 12 * e, Y + L + 6 * e), nome, font=fonte(17), fill=(240, 236, 226)); dr.text((X + 12 * e, Y + L + 29 * e), f"{tam} studs   {tri} tri", font=fonte(14, False), fill=(160, 176, 200))
    if d["capas"]: os.makedirs(d["capas"], exist_ok=True); im.save(f"{d['capas']}/{nome}.jpg", quality=90)
W.save(d["sai"], quality=92)
