"""Espalha as 108 pecas da biblioteca natural pelo relevo novo, por regiao, inclinacao, altura e distancia da agua.
Nada entra nas cidades, arena, masmorras, quedas ou bocas de caverna. Gera saida/plantas.npz e Dados.luau.
uso: python distribuir.py"""
import json, os, numpy as np
from scipy.ndimage import map_coordinates, distance_transform_edt as edt, gaussian_filter as gf
from scipy.spatial import cKDTree
import esculpir as E
A = os.path.dirname(os.path.abspath(__file__)); CAT = json.load(open(f"{A}/../../modelos/biblioteca/catalogo.json")); J = json.load(open(f"{E.D}/mundo.json")); L = E.L; suave, ruido = E.suave, E.ruido
R = {k: v for k, v in np.load(f"{A}/saida/relevo.npz").items()}; V = np.load(f"{A}/saida/voxel.npz"); mundo = np.load(f"{E.D}/mundo.npz"); H = R["H"]; n = E.n; eixo = np.arange(n) * 2. - L / 2
casca = R["casca"]; borda = edt(casca) * 2.; chao = np.where(casca, H + .15 - 1.5 * (1 - suave(0, 9, borda)), H); hv = map_coordinates(V["h"], np.meshgrid((eixo + L / 2 - 2) / 4, (eixo + L / 2 - 2) / 4, indexing="ij"), order=1, mode="nearest"); chao = np.maximum(chao, np.where(R["s"] > 9, hv, -99)); inc = gf(R["inc"].astype(np.float32), 1.5); flor = map_coordinates(mundo["flor"], np.meshgrid((eixo + L / 2 - 2) / 4, (eixo + L / 2 - 2) / 4, indexing="ij"), order=1, mode="nearest")
le = lambda a, x, z: map_coordinates(a, [(z + L / 2) / 2, (x + L / 2) / 2], order=1, mode="nearest"); rg = np.random.default_rng(7141)
GZZ, GXX = np.gradient(gf(H, 2.5), 2.); GXX, GZZ = np.clip(GXX, -.9, .9), np.clip(GZZ, -.9, .9); mancha = ruido(rg, 240, 3); mancha2 = ruido(rg, 70, 2); acima = gf(H, 9) - H; parede = gf((R["inc"] > 52).astype(np.float32), 3)
REG = dict(campos=[(0, 250), (300, 1500), (-150, 800), (600, 150), (-500, 250)], ancia=[(-1300, -300), (-1000, 350), (-1500, 300), (-900, -700)], prata=[(1150, 800), (900, 1400), (1500, 300)], serra=[(0, -1500), (1200, -1200), (-1300, -1500), (1700, -500)], brumas=[(-700, 1350), (-1400, 1200), (-400, 1550), (-1100, 950)]); NR = list(REG); PT = np.array([p for r in NR for p in REG[r]], float); PR = np.array([i for i, r in enumerate(NR) for _ in REG[r]])
W1, W2 = ruido(rg, 500, 2) * 130, ruido(rg, 500, 2) * 130
def regiao(x, z): i = PR[cKDTree(PT).query(np.c_[x + le(W1, x, z), z + le(W2, x, z)])[1]]; return np.where(le(H, x, z) > 255, NR.index("serra"), i)
SAI = []; OC = [np.zeros((0, 2)), np.zeros(0)]            # ocupado: pontos e raios
def livre(x, z, folga):
    ok = (np.abs(x) < 2030) & (np.abs(z) < 2030)
    for q in J["reservas"].values(): ok &= np.hypot(x - q["x"], z - q["z"]) > q["raio"] + folga + 14 * np.clip(1 + le(mancha2, x, z), 0, 2.2) * (q["raio"] > 100)
    for q in J["quedas"]: ok &= np.hypot(x - (q["x"] + q["lx"]) / 2, z - (q["z"] + q["lz"]) / 2) > q["meia"] + 4 + folga
    for c in J["cavernas"]: ok &= np.hypot(x - c["entrada"][0], z - c["entrada"][2]) > 20 + folga
    return ok
def grade(passo, sem):
    """Pontos bem espacados com desvio sorteado, para nao parecer plantado em fila."""
    r = np.random.default_rng(sem); k = int(L / passo); j, i = np.mgrid[0:k, 0:k]; x = (i + .5 * (j % 2) + r.uniform(-.42, .42, (k, k))) * passo - L / 2; z = (j + r.uniform(.08, .92, (k, k))) * passo - L / 2; return r, x.ravel(), z.ravel()
def poe(nomes, pesos, x, z, r, esc=(.85, 1.2), raio=3., enterra=.02, tomba=0., giro=None, y=None, folga=0., evita=True):
    """Filtra colisoes, sorteia a peca e grava. raio = espaco ocupado pela peca base."""
    global OC
    if evita and len(OC[1]) and len(x): d, i = cKDTree(OC[0]).query(np.c_[x, z], k=min(6, len(OC[1]))); m = (d > OC[1][i] + raio + folga).all(1); x, z = x[m], z[m]; y = y[m] if y is not None else None; giro = giro[m] if giro is not None else None
    if not len(x): return
    pesos = np.array(pesos, float); k = r.choice(len(nomes), len(x), p=pesos / pesos.sum()); e = r.uniform(*esc, len(x)); g = r.uniform(0, 360, len(x)) if giro is None else giro + r.uniform(-14, 14, len(x)); alt = np.array([CAT[q]["studs_no_jogo"][1] for q in nomes])[k]; yy = (le(chao, x, z) if y is None else y) - alt * e * enterra - .08; gx_, gz_ = le(GXX, x, z) * tomba, le(GZZ, x, z) * tomba; nn = np.sqrt(1 + gx_ ** 2 + gz_ ** 2); incl = np.round(-gx_ / nn * 100) * 1000 + np.round(-gz_ / nn * 100)
    SAI.extend(zip(np.array(nomes)[k], x, yy, z, g, e, incl)); OC = [np.r_[OC[0], np.c_[x, z]], np.r_[OC[1], np.full(len(x), raio)]]
def sorteia(passo, sem, prob):
    r, x, z = grade(passo, sem); p = prob(x, z); m = (r.random(len(x)) < p) & livre(x, z, 4); return r, x[m], z[m]
I, S, Y = (lambda x, z: le(inc, x, z)), (lambda x, z: le(R["s"], x, z)), (lambda x, z: le(H, x, z)); f_ = lambda x, z: np.clip(le(flor, x, z) * 1.25 + .25 * le(mancha, x, z) * (le(flor, x, z) > .05), 0, 1)
# 1. pedras grandes encostadas nos paredoes e arcos
r, x, z = sorteia(46, 1, lambda x, z: .50 * suave(.10, .5, le(parede, x, z)) * (S(x, z) > 16) * (I(x, z) < 46) * (Y(x, z) < 420)); gz, gx = np.gradient(gf(H, 4)); poe(["PenhascoA", "PenhascoB", "PenhascoD"], [1, 1, 1.3], x, z, r, (.55, 1.05), 13, .16, .15, np.degrees(np.arctan2(-le(gx, x, z), -le(gz, x, z))))
for x, z in ((-1180, 760), (820, -760), (1420, 180), (230, -1010)): poe(["ArcoNatural"], [1], np.array([x * 1.]), np.array([z * 1.]), r, (1.0, 1.25), 22, .12)
# pecas de cachoeira em volta de cada queda e escadarias na corredeira do Lago da Coroa
def fixa(nome, x, y, z, giro, e, raio=8):
    global OC
    SAI.append((nome, x, y, z, giro % 360, e, 0.)); OC = [np.r_[OC[0], [[x, z]]], np.r_[OC[1], [raio]]]
r = np.random.default_rng(41)
for q in J["quedas"]:
    d = np.array(q["dir"]); l = np.array([-d[1], d[0]]); g = np.degrees(np.arctan2(d[0], d[1])); m = q["meia"]; e = float(np.clip(m / 13, .55, 1.15)); al = q["topo"] - q["base"]
    for s in (-1, 1):
        p = np.array([q["x"], q["z"]]) + l * s * (m + 7 * e) + d * 1.5; fixa("ParedeMolhada", p[0], q["base"] - 2.5, p[1], g + s * 14, e * float(np.clip(al / 34, .8, 1.5)), 9 * e)
        p = np.array([q["x"], q["z"]]) + l * s * (m * .78 + 2) + d * (11 + 3 * s) * e; fixa("PedraDaQueda", p[0], q["base"] - 5.5 * e, p[1], g + s * 40, e * r.uniform(.62, .85), 6 * e)
    p = np.array([q["x"], q["z"]]) + d * (7 + al * .07) * e; fixa("AnelDeRespingo", p[0], q["base"] - 1.2 * e, p[1], g, e * 1.15, 4)
rio = mundo["rios"]; p = rio[(rio[:, 5] == 0) & (rio[:, 2] < 262) & (rio[:, 2] > 197)]
for i in np.linspace(4, len(p) - 8, 5).astype(int): d = p[i + 4, :2] - p[i - 4, :2]; fixa("EscadariaDagua", p[i, 0], p[i, 2] - 15.5, p[i, 1], np.degrees(np.arctan2(d[0], d[1])), 1.05, 9)
# pecas de caverna: no chao e no teto dos saloes, longe da boca
for c in J["cavernas"]:
    S_ = np.array(c["esferas"]); b = np.array(c["entrada"]); S_ = S_[np.hypot(S_[:, 0] - b[0], S_[:, 2] - b[2]) > 26]; S_ = S_[S_[:, 3] > 10.5]; usados = np.zeros((0, 2))
    for k, (x, y, z, ra) in enumerate(S_):
        for t, nomes, n_ in (("chao", ["EstalagmiteA", "EstalagmiteB", "CristalCiano", "CristalLilas", "CogumeloLume", "SinoLumeB", "FlorLua"], 2), ("teto", ["EstalactiteA", "EstalactiteB", "CortinaDePedra", "CordaoLume", "RaizPendente"], 1)):
            for _ in range(n_):
                a, q = r.uniform(0, 6.28), ra * r.uniform(.48, .70); px, pz = x + np.cos(a) * q, z + np.sin(a) * q; dd = np.hypot(S_[:, 0] - px, S_[:, 2] - pz); dentro = dd < S_[:, 3] * .78
                if not dentro.any() or (len(usados) and np.hypot(*(usados - [px, pz]).T).min() < 6.5): continue
                i = np.argmin(np.where(dentro, S_[:, 1] - S_[:, 3] * .42, 1e9)) if t == "chao" else np.argmin(np.where(dentro, dd / S_[:, 3], 1e9)); yy = S_[i, 1] - S_[i, 3] * .42 - .9 if t == "chao" else S_[i, 1] + np.sqrt(S_[i, 3] ** 2 - dd[i] ** 2) / 1.15 + .9; nome = nomes[r.choice(len(nomes), p=np.array([3, 3, 1, .8, 1.2, .8, .8]) / 10.6 if t == "chao" else np.array([3, 3, 1, 1.6, 1]) / 9.6)]; SAI.append((nome, px, yy, pz, r.uniform(0, 360), r.uniform(.45, .8), 0.)); usados = np.r_[usados, [[px, pz]]]
# 2. arvores por regiao
MIX = dict(campos=(["CarvalhoA", "CarvalhoB", "CarvalhoC", "CarvalhoD", "BordoA", "BordoC", "BetulaB"], [3, 3, 2, 3, 1.2, 1, .6]), ancia=(["CarvalhoA", "CarvalhoB", "CarvalhoD", "PinheiroB", "PinheiroD", "LunariaA", "LunariaB", "SecaA", "FetoArvore"], [3, 3, 2, 2, 1, .7, .5, .5, 1.2]), prata=(["BetulaA", "BetulaB", "BetulaC", "BordoA", "BordoB", "BordoC", "LunariaC"], [4, 3, 3, 1, 1.4, .8, .3]), serra=(["PinheiroA", "PinheiroB", "PinheiroC", "PinheiroD", "SecaB", "SecaC"], [5, 3, 4, 2, .35, .35]), brumas=(["SalgueiroA", "SalgueiroB", "SalgueiroC", "CarvalhoB", "BetulaC", "LunariaB", "SecaC", "FetoArvore"], [2, 2, 2, 1, 1.2, .6, .5, 1]))
dens = lambda x, z: np.where(regiao(x, z) == 3, .42 * suave(-.5, .6, le(mancha, x, z)) + .25 * f_(x, z), f_(x, z)) * (I(x, z) < 34) * (S(x, z) > 12) * (Y(x, z) < 470) * (le(parede, x, z) < .35)
r, x, z = sorteia(25, 2, lambda x, z: .80 * dens(x, z)); q = regiao(x, z)
for k, nome in enumerate(NR): m = q == k; poe(*MIX[nome], x[m], z[m], r, (.80, 1.25), 7.5, .015)
r, x, z = sorteia(95, 3, lambda x, z: .42 * (f_(x, z) < .15) * (I(x, z) < 20) * (S(x, z) > 16) * (Y(x, z) < 300)); q = regiao(x, z)
for k, nome in enumerate(NR): m = q == k; poe(*MIX[nome], x[m], z[m], r, (.95, 1.35), 9, .015)
r, x, z = sorteia(34, 4, lambda x, z: .30 * ((S(x, z) > 7) & (S(x, z) < 26)) * (I(x, z) < 30) * (Y(x, z) < 200)); poe(["SalgueiroA", "SalgueiroB", "SalgueiroC", "BetulaC"], [2, 2, 2, 1], x, z, r, (.85, 1.15), 8, .015)
# 3. rochas: pe de encosta, campo, margem
r, x, z = sorteia(19, 5, lambda x, z: .42 * suave(.05, .4, le(parede, x, z)) * (I(x, z) < 40) * (S(x, z) > 12) + .05 * (I(x, z) < 30) * (S(x, z) > 14) * (le(mancha2, x, z) > .45)); poe(["RochaA", "RochaB", "RochaC", "RochaD", "RochaE", "RochaF"], [2, 1, 2, 2, 2, 1.5], x, z, r, (.6, 1.25), 4.5, .14, .5)
r, x, z = sorteia(11, 6, lambda x, z: .34 * ((S(x, z) > -5) & (S(x, z) < 3.5)) * suave(-.2, .5, le(mancha2, x, z))); poe(["RochaA", "RochaC", "RochaD", "RochaE", "PedrasDeMargem"], [1, 1, 1, 1.6, 2], x, z, r, (.45, .95), 4, .24, .2, y=le(R["w"], x, z) - np.clip(-S(x, z), 0, 9) * .35 + .5)
# 4. raizes, troncos, arbustos
r, x, z = sorteia(38, 7, lambda x, z: .34 * (f_(x, z) > .35) * (I(x, z) < 26) * (S(x, z) > 10)); poe(["TroncoA", "TroncoB", "TroncoC", "TocoA", "TocoB", "RaizArco", "RaizGarra", "RaizJoelho", "RaizRasteira", "GalhosA", "GalhosB"], [1, 1, 1, 1.4, 1, .8, .8, 1.2, 1.2, .8, .8], x, z, r, (.75, 1.1), 6, .06, .8)
r, x, z = sorteia(15, 8, lambda x, z: (.20 * f_(x, z) + .035 + .10 * (le(mancha2, x, z) > .55)) * (I(x, z) < 34) * (S(x, z) > 9) * (Y(x, z) < 400)); poe(["ArbustoA", "ArbustoB", "ArbustoC", "ArbustoD", "ArbustoE"], [1, 1.2, 1, .7, .7], x, z, r, (.8, 1.3), 2.6, .05, .6)
# 5. chao da mata, flores, agua
umb = lambda x, z: f_(x, z) * (I(x, z) < 32) * (S(x, z) > 9) * (Y(x, z) < 360)
r, x, z = sorteia(12, 9, lambda x, z: .34 * umb(x, z)); poe(["SamambaiaA", "SamambaiaB", "LinguaDeVeado", "PlantaLeque", "TrevoA"], [3, 3, 2, .8, 1], x, z, r, (.8, 1.25), 1.6, .04, .7)
r, x, z = sorteia(21, 10, lambda x, z: .24 * umb(x, z)); q = regiao(x, z); m = np.isin(q, (1, 4)); poe(["CogumeloA", "CogumeloB", "CogumeloBola", "CogumeloC", "CogumeloD", "CogumeloGigante", "PlantaEspiral", "PlantaGuardaSol", "PlantaHarpa", "PlantaJarra"], [1.5, 1.5, 1, 1.5, 1.2, .5, .7, .7, .5, .6], x[m], z[m], r, (.8, 1.2), 2.2, .03)
r, x, z = sorteia(33, 11, lambda x, z: .20 * (f_(x, z) > .5) * umb(x, z)); q = regiao(x, z); m = np.isin(q, (1, 4)); poe(["CogumeloLume", "CoralEstrela", "FlorLua", "LanternaDeBrejo", "SinoLumeB", "TapeteDeEstrelas"], [1, 1, 1.2, 1, 1.2, 1.2], x[m], z[m], r, (.9, 1.25), 2.2, .03)
r, x, z = sorteia(9, 12, lambda x, z: .30 * (suave(.25, .8, le(mancha2, x, z)) * suave(.0, .6, le(mancha, x, z))) * (f_(x, z) < .3) * (I(x, z) < 24) * (S(x, z) > 10) * (Y(x, z) < 280)); poe(["FlorA", "FlorB", "FlorC", "FlorD", "FlorE", "FlorF"], [1, 1, 1.3, 1, .8, 1], x, z, r, (.85, 1.25), 1.2, .03)
r, x, z = sorteia(8, 13, lambda x, z: .36 * ((S(x, z) > -2.5) & (S(x, z) < 3.8)) * suave(-.3, .4, le(mancha2, x, z))); poe(["Taboa", "Junco", "IrisDeMargem"], [1.2, 1.6, 1.2], x, z, r, (.8, 1.15), 1.8, .06, y=np.maximum(le(chao, x, z), le(R["w"], x, z) - .9) + .2)
lago = lambda x, z: np.isin(np.round(le(R["w"], x, z), 1), [round(v, 1) for v in J["lagos"].values()]); r, x, z = sorteia(15, 14, lambda x, z: .36 * ((S(x, z) < -7) & (S(x, z) > -42)) * lago(x, z) * (le(mancha2, x, z) > .0)); poe(["Ninfeia", "VitoriaRegia"], [2.2, 1], x, z, r, (.8, 1.2), 3, 0, y=le(R["w"], x, z) + .16)
nomes = sorted({s[0] for s in SAI}); idx = {k: i for i, k in enumerate(nomes)}; D = np.array([[idx[s[0]], *s[1:]] for s in SAI]); np.savez_compressed(f"{A}/saida/plantas.npz", D=D, nomes=np.array(nomes))
cat = {k: CAT[k]["categoria"][3:] for k in nomes}; soma = {}; [soma.__setitem__(cat[s[0]], soma.get(cat[s[0]], 0) + 1) for s in SAI]; tri = sum(CAT[s[0]]["triangulos"] for s in SAI); print(len(SAI), "pecas,", len(nomes), "modelos usados,", f"{tri/1e6:.1f} milhoes de triangulos no mapa inteiro;", soma)
# texto compacto: uma linha por quadra de 256 studs; x z em decimos de stud, giro em graus, escala em centesimos
Q = {}
for s in SAI: Q.setdefault((int((s[1] + 2048) // 256), int((s[3] + 2048) // 256)), []).append(f"{idx[s[0]] + 1},{s[1]:.1f},{s[2]:.1f},{s[3]:.1f},{s[4] % 360:.0f},{s[5] * 100:.0f},{np.round(s[6] / 1000):.0f},{s[6] - np.round(s[6] / 1000) * 1000:.0f}")
open(f"{A}/studio/Plantas.luau", "w").write("--!nocheck\n-- Gerado por distribuir.py. Cada item: modelo, x, y, z, giro, escala %, normal x e z (x100)\nreturn {\n\tnomes = {" + ", ".join(f'"{k}"' for k in nomes) + "},\n\tquadras = {\n" + "".join(f'\t\t["{a:02d}_{b:02d}"] = "{";".join(v)}",\n' for (a, b), v in sorted(Q.items())) + "\t},\n}\n"); print("Plantas.luau", os.path.getsize(f"{A}/studio/Plantas.luau") // 1024, "KB; maior quadra", max(map(len, Q.values())))
