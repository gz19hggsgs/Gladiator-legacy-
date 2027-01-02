"""Junta os icones em folhas de 1024 (16 por folha), com contorno escuro e sombra dura de desenho.    uso: python folhas.py
Equipamentos: quatro folhas, com as fotos dos 50 modelos 3D (icones_equipamentos.py), mais manto, anel e amuleto, o pedestal e o elmo dourado (icones_enfeites.py)."""
import os, sys, json, numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
A = os.path.dirname(os.path.abspath(__file__)); L = 256
def acaba(a, lado=L, traco=5.2, somb=(5, 7)):
    """a: RGBA uint8 grande. Devolve lado x lado, com contorno e sombra dura."""
    im = Image.fromarray(a); cx = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox(); im = im.crop(cx); util = lado - 26; f = util / max(im.size); im = im.resize((max(1, round(im.width * f)), max(1, round(im.height * f))), Image.LANCZOS)
    t = Image.new("RGBA", (lado, lado)); t.paste(im, ((lado - im.width) // 2 - 1, (lado - im.height) // 2 - 2)); q = np.asarray(t, float) / 255; al = q[..., 3]; c = q[..., :3]
    y = c.mean(-1, keepdims=True); c = np.clip(y + (c - y) * 1.14, 0, 1); c = np.clip(c ** .90 * 1.03, 0, 1)
    d = edt(al < .5); tr = np.clip(traco / 2 + .8 - d, 0, 1); sh = np.roll(np.roll(np.clip(traco / 2 + .8 - d, 0, 1), somb[1], 0), somb[0], 1) * .42; esc = np.array([.110, .085, .160])
    A_ = np.maximum(al, tr); rgb = (c * al[..., None] + esc * (1 - al[..., None])); f_ = A_ + sh * (1 - A_); cor = (rgb * A_[..., None] + esc * (sh * (1 - A_))[..., None]) / np.maximum(f_, 1e-4)[..., None]; cor = np.where(f_[..., None] > 0, cor, esc)
    return Image.fromarray((np.clip(np.dstack([cor, f_]), 0, 1) * 255 + .5).astype("u1"))
def folha(nome, pasta, nomes, mais=None):
    F = Image.new("RGBA", (1024, 1024), (28, 22, 41, 0)); idx = {}
    for i, n in enumerate(nomes): x, y = i % 4 * L, i // 4 * L; F.paste(acaba(np.load(f"{pasta if os.path.exists(f'{pasta}/{n}.npy') else f'{A}/saida/arsenal'}/{n}.npy")), (x, y)); idx[n] = [x, y, L, L]
    if mais: mais(F, idx)
    F.save(f"{A}/../imagens/{nome}.png", optimize=True); return idx
def enfeites(F, idx):      # metade de baixo da quarta folha: pedestal (720 de largura) e elmo com louros
    a = Image.fromarray(np.load(f"{A}/saida/enfeites/Pedestal.npy")); a = a.crop(a.getchannel("A").getbbox()); w = 720; h = round(a.height * w / a.width); a = a.resize((w, h), Image.LANCZOS); q = np.asarray(a, float); q[..., :3] *= np.array([.84, .80, .86]); F.paste(Image.fromarray(q.astype("u1")), (0, 1024 - h - 2)); idx["Pedestal"] = [0, 1024 - h - 2, w, h]
    F.paste(acaba(np.load(f"{A}/saida/enfeites/ElmoOuro.npy"), 288, 4, (3, 4)), (734, 734)); idx["ElmoOuro"] = [734, 734, 288, 288]
if __name__ == "__main__":
    import re; R = {"molduras": {k: v for k, v in json.load(open(f"{A}/recortes.json")).items() if "r" in v}}
    R["realeza"] = json.load(open(f"{A}/recortes_realeza.json")); sys.path.insert(0, f"{A}/../../equipamentos"); from itens import I; E = [*I, "MantoBrumas", "AnelCobre", "AmuletoLunar"]
    for k in range(4): n = "arsenal" + (str(k + 1) if k else ""); R[n] = folha(n, f"{A}/saida/equipamentos", E[16 * k:16 * k + 16], enfeites if k == 3 else None)
    for k in ("reliquias", "espiritos", "categorias"): R[k] = folha(k, f"{A}/saida/{k}", re.findall(r'with icone\("(\w+)"', open(f"{A}/icones_{k}.py").read()))
    if os.path.exists(f"{A}/saida/logo/Logo.npy"):
        a = np.load(f"{A}/saida/logo/Logo.npy"); im = acaba(a, 1024, 9, (6, 10)); cx = im.getbbox(); im = im.crop((0, max(0, cx[1] - 6), 1024, min(1024, cx[3] + 6))); print("logo", im.size); im.save(f"{A}/../imagens/logo.png", optimize=True); R["logo"] = {"Logo": [0, 0, *im.size]}
    # escreve os recortes em Lua
    s = "--!strict\n-- Gerado por interface/arte/folhas.py: onde cada desenho esta dentro das folhas. Nao editar a mao.\nreturn {\n"
    for k, v in R.items():
        s += f"\t{k} = {{\n"
        for n, q in v.items(): r = q["r"] if isinstance(q, dict) else q; c = q.get("c") if isinstance(q, dict) else None; s += f"\t\t{n} = {{ {', '.join(map(str, r))}" + (f", corte = {{ {', '.join(map(str, c))} }}" if c else "") + " },\n"
        s += "\t},\n"
    open(f"{A}/../comum/Recortes.luau", "w").write(s + "}\n"); print({k: len(v) for k, v in R.items()})
