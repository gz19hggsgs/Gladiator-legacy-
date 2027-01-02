"""Chama prova.py em 4 processos e termina as fotos: fundo, halo do brilho e particulas simuladas.
uso: fotos.py pasta so|corpo [nomes...]      sai pasta/<nome>.png"""
import os, sys, json, subprocess, numpy as np
from PIL import Image, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{AQ}/.."); from itens import *
PX = {}
def tex(n):
    if n not in PX: a = f"{AQ}/../efeitos/texturas/{n}.png"; PX[n] = Image.open(a if os.path.exists(a) else f"{AQ}/../../efeitos/texturas/{n}.png").convert("RGBA")
    return PX[n]
def fundo(w, h, claro=False):
    a, b, c = ((.86, .84, .92), (.62, .59, .72), (.97, .95, 1)) if claro else ((.34, .32, .46), (.13, .12, .21), (.50, .47, .64)); y, x = np.mgrid[0:h, 0:w].astype(np.float32); t = (y / h)[..., None]; r = np.clip(1 - np.hypot((x - w / 2) / (w * .62), (y - h * .46) / (h * .56)), 0, 1)[..., None] ** 1.4
    return (np.array(a) * (1 - t) + np.array(b) * t) * (1 - r * .75) + np.array(c) * r * .75
def termina(sai, claro=False, chao=False):
    d = np.load(sai + ".npz"); im, br = d["im"] / 255., d["br"] / 255.; h, w = im.shape[:2]; J = json.load(open(sai + ".json")); B = fundo(w, h, claro); a = im[..., 3:]
    if chao:      # sombra macia no pe da figura
        L = np.where(a[..., 0].max(1) > .5)[0]; y1 = L[-1] - h * .012; cols = np.where(a[int(y1) - 20:, :, 0].max(0) > .5)[0]; cx, rx = (cols[0] + cols[-1]) / 2, (cols[-1] - cols[0]) * .75; y, x = np.mgrid[0:h, 0:w]; s = np.clip(1 - np.hypot((x - cx) / rx, (y - y1) / (rx * .30)), 0, 1) ** 1.2; B = B * (1 - .6 * s[..., None])
    R = im[..., :3] * a + B * (1 - a); g = Image.fromarray((np.clip(br[..., :3] * br[..., 3:], 0, 1) * 255).astype(np.uint8)); H = sum(np.asarray(g.filter(ImageFilter.GaussianBlur(w * k)), np.float32) / 255 * f for k, f in ((.008, .55), (.03, .55))); R = 1 - (1 - np.clip(R, 0, 1)) * (1 - np.clip(H, 0, 1))
    Z = np.asarray(Image.fromarray(d["z"]).resize((w, h), Image.BILINEAR)) if J["p"] else None
    for p in J["p"]:
        q = max(int(round(p["lado"])), 2); t = tex(p["tex"]).resize((q, q), Image.LANCZOS).rotate(p["ang"], expand=True, resample=Image.BICUBIC); T_ = np.asarray(t, np.float32) / 255; th, tw = T_.shape[:2]; x0, y0 = int(p["x"] - tw / 2), int(p["y"] - th / 2); xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + tw, w), min(y0 + th, h)
        if xa >= xb or ya >= yb: continue
        T_ = T_[ya - y0:yb - y0, xa - x0:xb - x0]; al = T_[..., 3:] * p["alfa"] * (Z[ya:yb, xa:xb, None] > p["dist"]); R[ya:yb, xa:xb] = R[ya:yb, xa:xb] * (1 - al * (1 - p["soma"])) + T_[..., :3] * np.array(p["cor"]) * al
    return Image.fromarray((np.clip(R, 0, 1) * 255).astype(np.uint8))
def poses(id):
    c = I[id][0]
    if c in VESTIR or c == 16: return "baixo", False
    if c == 20: return "esquerda", True
    if c == 14: return "direita", True
    if c == 13: return "esquerda", False
    return ("dois" if c in (4, 6) else "direita"), False
def roda(F, pasta, n=4, volta=1):
    os.makedirs(pasta, exist_ok=True); [os.remove(f["sai"] + ".npz") for f in F if os.path.exists(f["sai"] + ".npz")]; dados = f"{pasta}/receitas.json"; subprocess.run(["/opt/ferramentas/bin/lune", "run", "receitas.luau", dados], cwd=f"{AQ}/../efeitos", check=True); P = []
    for k in range(min(n, len(F))): j = f"{pasta}/trab{k}.json"; json.dump(dict(dados=dados, bib=os.path.abspath(f"{AQ}/../biblioteca"), fotos=F[k::n]), open(j, "w")); P.append(subprocess.Popen([os.environ["BLENDER"], "-b", "--factory-startup", "-P", f"{AQ}/prova.py", "--", j], stdout=open(f"{pasta}/log{k}.txt", "w"), stderr=subprocess.STDOUT))
    for p in P: p.wait()
    for k in range(len(P)): print("".join(l for l in open(f"{pasta}/log{k}.txt") if "[prova]" in l or "Error" in l or "rror:" in l), end="")
    falta = [f for f in F if not os.path.exists(f["sai"] + ".npz")]      # o Blender as vezes cai no meio de um lote longo: repete so o que faltou
    if falta and volta: roda(falta, pasta, n, 0)
    elif falta: sys.exit("sem foto: " + ", ".join(f["sai"].split("/")[-1] for f in falta))
CONJ = {"arenario": ["ElmoGladiador", "PeitoralBronze", "CalcasArenario", "GrevasFerro", "BracadeirasCouro", "GladioRecruta", "EscudoStonehaven"], "oni": ["KabutoOni", "DouOni", "HakamaOni", "SuneateOni", "KoteOni", "KatanaOni"]}
if __name__ == "__main__" and sys.argv[2] == "conjuntos":      # as duas armaduras completas, frente e costas, com arma
    pasta = os.path.abspath(sys.argv[1]); F = [dict(sai=f"{pasta}/{n}_{v}", itens=L, pose="direita", w=900, h=1200, giro=g, zoom=.94, cor=(.42, .34, .30)) for n, L in CONJ.items() for v, g in (("frente", (.62, -1, .16)), ("costas", (-.55, 1, .22)))]
    roda(F, pasta); [termina(f["sai"], chao=True).save(f["sai"] + ".png") for f in F]
elif __name__ == "__main__" and sys.argv[2] == "efeitos":      # de perto, no ponto do efeito, em fundo escuro e claro
    from PIL import ImageDraw, ImageFont
    pasta = os.path.abspath(sys.argv[1]); os.makedirs(pasta, exist_ok=True); subprocess.run(["/opt/ferramentas/bin/lune", "run", "receitas.luau", f"{pasta}/receitas.json"], cwd=f"{AQ}/../efeitos", check=True); R = json.load(open(f"{pasta}/receitas.json")); N = sys.argv[3:] or [i for i in I if R["ITENS"].get(i, {}).get("camadas")]; F = []; L = 300
    for id in N:
        p = next(e[2] for e in R["DADOS"]["ITENS"][id]["e"] if e[1] == "Efeito" + R["ITENS"][id]["camadas"][0][0]); alto = max(json.load(open(f"{AQ}/saida/{id}/ficha.json"))["tamanho"]); F.append(dict(sai=f"{pasta}/{id}_fx", itens=[id], w=L, h=L, giro=(.45, -1, .22), foco=(-p[0], p[2], p[1]), zoom=max(alto / 2.6, 1)))
    roda(F, pasta); c = 8; im = Image.new("RGB", (c * L, -(-len(F) // c) * (2 * L + 26)), "#1b182a"); d = ImageDraw.Draw(im); ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
    for k, f in enumerate(F): x, y = k % c * L, k // c * (2 * L + 26); im.paste(termina(f["sai"]), (x, y)); im.paste(termina(f["sai"], claro=True), (x, y + L)); d.text((x + L / 2, y + 2 * L + 13), I[N[k]][1], font=ft, fill="#f6ead0", anchor="mm")
    im.save(f"{pasta}/efeitos.jpg", quality=88)
elif __name__ == "__main__":
    pasta, modo, N = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3:] or list(I); F = []
    for id in N:
        if modo == "corpo": p, pr = poses(id); F.append(dict(sai=f"{pasta}/{id}_corpo", itens=[id], pose=p, pronto=pr, w=640, h=800, giro=(.75, -1, .20) if p != "baixo" else (.5, -1, .16), zoom=.94))
        else: F.append(dict(sai=f"{pasta}/{id}", itens=[id], w=640, h=800, giro=(.45, -1, .22), zoom=.88, cheio=1))
    roda(F, pasta); [termina(f["sai"], chao=modo == "corpo").save(f["sai"] + ".png") for f in F if os.path.exists(f["sai"] + ".npz")]
