"""Junta render e distancia da cena: nevoa ao longe, halo nas luzes e um leve contraste. Roda com Pillow."""
import sys, json, os, numpy as np
from PIL import Image, ImageFilter
for s in sys.argv[1:]:
    b = s[:-4]; d = json.load(open(b + "_n.json")); I = np.asarray(Image.open(b + "_a.png").convert("RGB")) / 255.; D = (np.asarray(Image.open(b + "_d.png").convert("RGB")) / 255.)[..., :1]; h, f = d["nev"]; c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); H = I.shape[0]; g = np.linspace(0, 1, H)[:, None, None]
    F = c * (1 - .0 * g) if not d["ceu"] else c * (1 - np.clip(.55 - g, 0, 1) * .55 * np.array([1.0, .62, .28])); q = I * (1 - D ** 1.15 * f) + F * D ** 1.15 * f
    if d["ceu"]: m = (D > .995).astype(float); q = q * (1 - m) + F * m
    if d["brilho"]:
        v = I.max(-1, keepdims=True); k = Image.fromarray((I * np.clip((v - .62) / .3, 0, 1) * 255).astype(np.uint8)); soma = sum(np.asarray(k.filter(ImageFilter.GaussianBlur(H * r))) / 255. * p for r, p in ((.006, .5), (.022, .6), (.06, .5))); q = 1 - (1 - np.clip(q, 0, 1)) * (1 - np.clip(soma, 0, .85))
    q = np.clip(q, 0, 1); q = q + (q - .5) * .10 * (4 * q * (1 - q)); Image.fromarray((np.clip(q, 0, 1) * 255).astype(np.uint8)).save(s, quality=92); [os.remove(b + x) for x in ("_a.png", "_d.png", "_n.json")]
