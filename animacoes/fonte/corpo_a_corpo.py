"""Clipes que toda arma tem: tirar e guardar, defesa, bloqueio, contra-ataque e inspecao."""
from coreo import *; import golpes as GO
NEUTRO = dict(q=(0, -.06, 0, 0, 1, 0), p=(0, 1, 0), pe=(-.45, .1, 0, 8, 0), pd=(.45, -.12, 0, 12, 0), hD=(1.5, -1.32, .22), hE=(-1.5, -1.32, .22))
def pose(p, m=None, a=None, o=None, lead="E", larg=.62, comp=.5, cima=-.3, frente=0, mao="D", solta="E", **k):
    d = base(lead, larg, comp); d["q"] = (0, cima, frente, p[0] * .5, p[1] * .4, 0); d["p"] = p
    if m: d["m" + mao] = m
    if a: d["a" + mao] = a
    if o: d["h" + solta] = o
    d["_pe"] = lead; d.update(k); return d
def eixo3(Y, Xref):      # giro da arma guardada: lamina em Y, espessura perto de Xref
    Y = norma(np.array(Y, float)); X = np.array(Xref, float); X = norma(X - (X @ Y) * Y); return np.stack([X, Y, np.cross(X, Y)], -1)
def ach(R): return R
def equipar(arma, F, fim, guarda=False):
    """A mao vai ate a arma presa no corpo, pega, traz com um floreio e termina na postura. Guardar e o caminho de volta."""
    k = .8 + .1 * F["peso"]; t1, t2, t3, t4 = .24 * k, .36 * k, .62 * k, .95 * k; nome = "guardar" if guarda else "equipar"; un = arma.un; E = F["equipar"]; passos = []; n0 = dict(NEUTRO); n0["posse"] = 0
    for m in un: n0["f" + m] = 1
    peg, sai = {}, {}
    for m in un:
        onde, pc, R = arma.coldre[m]; s = E.get("sobe", 0.); ph = np.array(pc) + R[:, 1] * s
        if onde == "LowerTorso": ph = ph + np.array([0, -1.05, 0])
        peg["m" + m] = (ph[0], ph[1], -ph[2]); peg["a" + m] = R if E.get("pega") is None else E["pega"]; peg["f" + m] = 0; peg["g" + m] = (0, -s, 0)
    pp = E.get("p", (26, 4, 4)); peg = une({k_: v for k_, v in NEUTRO.items() if k_[0] == "p"}, peg, p=pp, q=(0, -.14, 0, pp[0] * .5, 2, 0), posse=0, **E.get("com", {}))
    for m in "DE":
        if m not in un and "h" + m not in peg: peg["h" + m] = NEUTRO["h" + m] if m == "E" else NEUTRO["h" + m]
    pegou = une(peg, posse=1); pegou = {k_: v for k_, v in pegou.items()}; meio = une({k_: v for k_, v in fim.items() if k_[0] != "_"}, {k_: v for k_, v in E["meio"].items()}, posse=1); meio.setdefault("gD", (0,)); 
    zer = {"g" + m: (0,) for m in un}; fi = une({k_: v for k_, v in fim.items() if k_[0] != "_"}, posse=1, **{k_: v for k_, v in zer.items() if k_ not in fim}); passos = [(0, n0), (t1, peg), (t2, pegou), (t3, une(zer, meio)), (t4, fi)]
    if guarda: d = t4 * .92; tt = [0, .3 * k, .56 * k, .68 * k, d]; seq = [fi, une(zer, meio), pegou, peg, n0]; passos = list(zip(tt, seq))
    c = Clipe(arma, nome, passos[-1][0], folga=0., **E.get("op", {}))
    chaves = set().union(*[set(x) for _, x in passos])
    for i, (t, x) in enumerate(passos):
        x = {a: b for a, b in x.items() if not a.startswith("_")}
        if i == 0:
            for m in un: x.setdefault("m" + m, (peg if not guarda else fi)["m" + m]); x.setdefault("a" + m, (peg if not guarda else fi)["a" + m])
            for a in chaves:
                if a[0] != "_" and a not in x and a not in ("mD", "mE", "aD", "aE"): x[a] = ZERO.get(a) or SOLTA.get(a) or next(y[a] for _, y in passos if a in y)
        c.k(t, **x)
    via = E.get("via") or ({x: y for m in un if arma.coldre[m][0] == "UpperTorso" and arma.coldre[m][2][1, 1] < -.3 for l in [1 if m == "D" else -1] for x, y in (("m" + m, (l * 1.32, 1.3, .25)), ("a" + m, (l * 4, 172, 0)))})
    if not via and arma.cat in (8, 9, 10, 11, 15): via = dict(mD=(1.5, .75, .3), aD=(30, 98, 0))      # haste sobe por cima do ombro e desce pelo lado
    if via:
        v0 = (t2 * .45 + t3 * .55) if not guarda else (tt[1] * .45 + tt[2] * .55); c.k(v0, **via)
    for f, m in E.get("floreio", []): c.k((t3 if not guarda else tt[1]) * f, **m)
    if guarda:
        for m in un: c.k(passos[3][0] + .06 * k, **{"f" + m: 0})
    c.marca("Pegou" if not guarda else "Guardou", (t1 + t2) / 2 if not guarda else tt[3] - .03); return c
def bloqueio(arma, F, D):
    c = Clipe(arma, "bloqueio", .44 + .03 * F["peso"], **F.get("op_defesa", {})); D = {k: v for k, v in D.items() if k[0] != "_"}; q = tuple(D["q"]) + (0,) * (6 - len(D["q"])); p = tuple(D["p"]) + (0,) * (3 - len(D["p"])); c.k(0, **D); b = {}
    for k, v in D.items():
        if k in ("mD", "mE"): b[k] = (v[0], v[1] - .06, v[2] - .26)
        elif k in ("hD", "hE"): b[k] = (v[0], v[1] - .05, v[2] - .2) + tuple(v[3:])
        elif k in ("aD", "aE") and not isinstance(v, np.ndarray): v = tuple(v) + (0,) * (3 - len(v)); b[k] = (v[0] + 5, v[1] + 9, v[2]) + tuple(v[3:])
    c.k(.05, q=(q[0], q[1] - .16, q[2] - .3, q[3] + 3, q[4] - 5, q[5]), p=(p[0] + 7, p[1] - 9, p[2] + 3), c=(4, -4, 2), **b); c.k(0, c=(0, 2, 0)); c.k(.16, q=(q[0], q[1] - .2, q[2] - .33, q[3] + 3, q[4] - 2, q[5]), p=(p[0] + 5, p[1] - 3, p[2] + 2), c=(2, 2, 0), **b); c.k(c.dur, **D); c.k(c.dur, c=(0, 2, 0))
    for n in ("pe", "pd"): v = D[n]; c.k(.07, **{n: (v[0], v[1] - .14, 0, v[3], 0)}); c.k(.24, **{n: (v[0], v[1] - .14, 0, v[3], 0)})
    c.marca("Choque", .03); return c
def inspecionar(arma, F, pos):
    """Olha a arma de perto. pos = [(tempo, pose parcial)], comeca e termina na postura de descanso."""
    G = {k: v for k, v in F["descanso"].items() if k[0] != "_"}; c = Clipe(arma, "inspecionar", pos[-1][0] + .55, **F.get("op_insp", {})); c.k(0, **G, c=(0, 2, 0)); ch = set()
    for t, x in pos: c.k(t, **x); ch |= set(x)
    c.k(c.dur, **G, c=(0, 2, 0))
    for a in ch:
        if a in ("gD", "gE"):
            v = pos[-1][1].get(a) or next(x[a] for _, x in reversed(pos) if a in x); v = tuple(v) + (0,) * (6 - len(v)); b = (tuple(G.get(a, (0,))) + (0,) * 6)[:6]; c.k(0, **{a: b}); c.ch[a] = [k for k in c.ch[a] if k[0] < c.dur - 1e-6]; c.k(c.dur, **{a: tuple(b[i] + (360 * round((v[i] - b[i]) / 360) if i > 2 else 0) for i in range(6))})
        elif a not in G and a != "c": z = ZERO.get(a) or SOLTA.get(a) or G.get(a); c.k(0, **{a: z}); c.k(c.dur, **{a: z})
    return c
