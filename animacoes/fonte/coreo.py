"""Monta os clipes: pega um golpe da biblioteca e da a ele tempo, peso, pernas e quadril conforme a arma."""
import copy
from clipe import *
def base(lado="E", larg=.62, comp=.5, fora=34, cima=-.3):      # pes abertos, um na frente
    f, t = (comp, 7), (-comp, fora); e, d = (f, t) if lado == "E" else (t, f); return dict(pe=(-larg, e[0], 0, e[1], 0), pd=(larg, d[0], 0, d[1], 0))
def espelha(d):
    """Troca direita e esquerda de uma pose."""
    r = {}; troca = {"pe": "pd", "pd": "pe", "mD": "mE", "mE": "mD", "aD": "aE", "aE": "aD", "hD": "hE", "hE": "hD", "cD": "cE", "cE": "cD", "gD": "gE", "gE": "gD", "fD": "fE", "fE": "fD", "wD": "wE", "wE": "wD"}
    for k, v in d.items():
        v = tuple(v) if isinstance(v, (tuple, list)) else v
        if k == "q": v = v + (0,) * (6 - len(v)); v = (-v[0], v[1], v[2], -v[3], v[4], -v[5])
        elif k in ("p", "c"): v = v + (0,) * (3 - len(v)); v = (-v[0], v[1], -v[2])
        elif k in ("pe", "pd", "mD", "mE"): v = (-v[0],) + v[1:]
        elif k in ("aD", "aE"): v = v + (0,) * (3 - len(v)); v = (-v[0], v[1], -v[2]) + tuple(-x for x in v[3:])
        elif k in ("hD", "hE", "gD", "gE"): v = v + (0,) * (6 - len(v)); v = (-v[0], v[1], v[2], v[3], -v[4], -v[5])
        r[troca.get(k, k)] = v
    return r
def une(*ds, **k):
    r = {}
    for d in ds: r.update(d or {})
    r.update(k); return r
def girapes(pose, ang):
    import math; a = math.radians(ang); c, s = math.cos(a), math.sin(a); r = {}
    for n, l in (("pe", -1), ("pd", 1)): x, f, u, o, b = (tuple(pose[n]) + (0,) * 5)[:5]; r[n] = (x * c + f * s, -x * s + f * c, u, o + l * ang, b)
    return r
TEMPO = {1: (.12, .075, .06, .02, .21), 1.5: (.14, .08, .07, .03, .24), 2: (.17, .085, .08, .045, .28), 2.5: (.2, .095, .085, .055, .32), 3: (.23, .1, .095, .07, .36), 3.5: (.27, .105, .1, .09, .4), 4: (.32, .11, .1, .12, .46), 4.5: (.36, .115, .1, .145, .51), 5: (.4, .12, .1, .17, .56)}
def traduz(P, mao="D", solta="E"):      # pose da biblioteca -> canais
    r = {"p": P["p"]}
    if "m" in P: r["m" + mao] = P["m"]
    if "a" in P: r["a" + mao] = P["a"]
    if "co" in P: r["c" + mao] = P["co"]
    if "o" in P: r["h" + solta] = P["o"]
    for k in ("q", "c", "pe", "pd", "mE", "aE", "hD", "hE", "cE", "cD", "ap", "gD", "gE", "puxa", "wE", "wD", "fD", "fE"):
        if k in P: r[k] = P[k]
    return r
def quadril(p, cima, frente, forca=1.): return (0, cima, frente, p[0] * .5, p[1] * .38, (p[2] if len(p) > 2 else 0) * .35)
def volta_inteira(ch, z):      # quem girou 360 na mao termina em 360, sem desfazer o giro
    v = tuple(ch[-1][1]) + (0,) * (6 - len(ch[-1][1])); return tuple(z[:3]) + tuple(z[i] + 360 * round((v[i] - z[i]) / 360) for i in (3, 4, 5))
def golpe(arma, nome, G, F, guarda, peso=2, ini=None, ritmo=1., forte=1., pesado=False, op=None, fim=None, pausa=0.):
    """G golpe da biblioteca (com poses ja em canais ou em P), F ficha da arma, guarda = pose final. ini = pose em que a mao ja esta (o golpe anterior do combo)."""
    t = [x * ritmo for x in TEMPO[peso]]
    if pesado: t = [t[0] * 1.75, t[1] * 1.08, t[2] * 1.15, t[3] * 2.2 + .03, t[4] * 1.2]
    if G.get("leve"): t = [t[0] * .85, t[1] * .9, t[2] * .7, t[3], t[4] * .9]
    if G.get("volta"): t[1] += .22 + .02 * peso
    if G.get("pulo"): t[1] += .2
    tp = t[0]; tg = tp + pausa + (.07 * peso * .4 if pesado else 0); tb = tg + t[1]; ts = tb + t[2]; th = ts + t[3]; tf = th + t[4]; c = Clipe(arma, nome, tf, **(op or {})); ini = ini or guarda; conv = lambda P: P if any(k in P for k in ("mD", "mE", "hD")) else traduz(P); A, B, Z = conv(G["prep"]), conv(G["bate"]), conv(G["passa"]); g0 = -360. if G.get("volta") else 0.
    if "corre" in G and "alonga" in F: A, B, Z = ({**X, "gD": (0, v * F["alonga"], 0)} for X, v in zip((A, B, Z), G["corre"]))
    lead = ini.get("_pe", "E"); novo = G.get("pe", lead); S0 = {k: ini[k] for k in ("pe", "pd") if k in ini}; fundo = G.get("fundo", 0) + (.15 if pesado else 0); L = base(novo, F.get("larg", .66), min(1.02, .55 + fundo * .7)); tras = "pe" if novo == "D" else "pd"; front = "pd" if novo == "D" else "pe"
    def q(P, cima, fr): return P["q"] if "q" in P else quadril(P["p"], cima, fr)
    at = min(.02 * peso, .07) * (1.3 if pesado else 1); gp = guarda["p"]; gq = guarda["q"]
    limpo = {k: v for k, v in ini.items() if not k.startswith("_")}; c.k(0, **limpo); soltos = ("gD", "gE", "ap", "puxa", "cD", "cE", "wE", "wD"); usados = [n for n in soltos if n in A or n in B or n in Z or n in limpo]; zero = lambda n: ZERO[n]
    for n in usados:
        if n not in limpo: c.k(0, **{n: zero(n)})
        elif n not in A: c.k(tp, **{n: guarda.get(n, zero(n))})
    if "via" in G: V = conv(G["via"]); c.k(tp * G.get("quando", .5), **{k: v for k, v in V.items() if k != "q"})
    # preparo: quadril primeiro, peito, maos e por ultimo a arma
    c.k(tp * .8, q=q(A, -.2 - .03 * peso, -.2 - .04 * peso)); c.k(tp * .9, p=A["p"]); resto = {k: v for k, v in A.items() if k not in ("p", "q", "aD", "aE", "pe", "pd", "gD", "gE")}; c.k(tp, **resto); c.k(tp + at * .5, **{k: A[k] for k in ("aD", "aE", "gD", "gE") if k in A})
    if tg > tp + .02: c.k(tg, q=tuple(np.array(c.ch["q"][-1][1]) + np.array((0, -.05, -.04, 2, 0, 0))), p=tuple(np.array(tuple(A["p"]) + (0,) * (3 - len(A["p"]))) * 1.06), **resto); c.k(tg + at * .5, **{k: A[k] for k in ("aD", "aE", "gD", "gE") if k in A})
    hit = une({k: v for k, v in B.items() if k not in ("p", "q", "pe", "pd")}); pb = tuple(B["p"]) + (0,) * (3 - len(B["p"])); pz = tuple(Z["p"]) + (0,) * (3 - len(Z["p"])); roda = lambda v: (v[0] + g0,) + tuple(v[1:])
    qb, qz = q(B, -.4 - .035 * peso - fundo * .35, .28 + fundo * .9), q(Z, -.48 - .045 * peso - fundo * .35, .34 + fundo * .95); rq = lambda v: tuple(v[:3]) + (v[3] + g0 * (1 if g0 else 0),) + tuple(v[4:])
    if g0:      # giro completo: os pes acompanham o corpo em dois passos
        m1, m2 = tg + (tb - tg) * .34, tg + (tb - tg) * .7; s1, s2 = girapes(base("E", .55, .3), -115), girapes(base("D", .55, .3), -245); c.k(tg, **une(S0)); c.k(m1, **s1); c.k(m2, **s2); c.k(tb - .01, **girapes(L, -360)); fim_pes = girapes({k: guarda[k] for k in ("pe", "pd")}, -360); c.k(0, c=(0, 2, 0)); c.k(tg, c=(-10, 2, 0)); c.k(tb - .03, c=(-360, 6, 0)); c.k(tf, c=(-360, 2, 0)); hh = {tras: 28}
    elif G.get("pulo"):
        h = G["pulo"]; m1 = tg + (tb - tg) * .45; c.k(tg * .7, **S0); c.k(tg, pe=(S0["pe"][0], S0["pe"][1], 0, 8, 40), pd=(S0["pd"][0], S0["pd"][1], 0, 20, 40), q=(0, -.1, .1, c.ch["q"][-1][1][3], -4, 0)); c.k(m1, pe=(-.5, .5, h + .35, 8, 25), pd=(.55, -.35, h + .1, 20, 55), q=(0, h, .25, A["p"][0] * .3, -6, 0)); c.k(tb - .02, **{front: L[front], tras: L[tras]}); fim_pes = {k: guarda[k] for k in ("pe", "pd")}; hh = {}
    else: c.k(tp * .75, **S0); c.k(tb - .015, **L); fim_pes = {k: guarda[k] for k in ("pe", "pd")}
    c.k(tb - .02, q=rq(qb)); c.k(tb - .012, p=roda(pb)); c.k(tb, **hit)
    pz2 = une({k: v for k, v in Z.items() if k not in ("p", "q", "pe", "pd")}); c.k(ts, **pz2); c.k(ts - .01, p=roda(pz)); c.k(ts + .02, q=rq(qz)); Lz = dict(L); Lz[tras] = tuple(L[tras][:3]) + (L[tras][3] * .6, 32); Lz = girapes(Lz, -360) if g0 else Lz
    c.k(ts, **Lz)
    solta = {k: v for k, v in pz2.items()}
    if t[3] > .03:      # segura: a arma assenta um pouco mais
        c.k(th, **{k: v for k, v in solta.items() if k not in ("aD", "aE")}); c.k(th, **{k: v for k, v in solta.items() if k in ("aD", "aE")}); c.k(th, p=roda((pz[0] * 1.02, pz[1] + 1.5, pz[2])), q=tuple(np.array(rq(qz)) + np.array((0, -.04, 0, 0, 0, 0))), **Lz)
    else: c.k(th, **Lz)
    Gd = fim or guarda; fq = tuple(gq) + (0,) * (6 - len(gq)); c.k(tf - (tf - th) * .12, q=rq(fq)); c.k(tf - (tf - th) * .06, p=roda(tuple(gp) + (0,) * (3 - len(gp)))); c.k(tf, **{k: v for k, v in Gd.items() if k not in ("q", "p", "pe", "pd") and not k.startswith("_")}, **({} if not g0 else {})); c.k(tf, q=rq(fq), p=roda(tuple(gp) + (0,) * (3 - len(gp))))
    for n in usados:
        if n not in Gd: c.k(tf, **{n: volta_inteira(c.ch[n], zero(n)) if n in ("gD", "gE") else zero(n)})
    c.k(th + (tf - th) * .78, **fim_pes); c.k(tf, **fim_pes); c.marca("Impacto", tb); c.marca("Corrente", ts + t[3] * .5)
    if G.get("racha"): c.marca("Racha", tb + .015)
    if G.get("magia"): c.marca("Carrega", tp * .3); c.marca("Magia", tb); c.magia = G["magia"]
    c.passa = une({k: v for k, v in pz2.items()}, p=pz, q=qz, pe=Lz["pe"] if not g0 else girapes({k: Lz[k] for k in ("pe", "pd")}, 360)["pe"], pd=Lz["pd"] if not g0 else girapes({k: Lz[k] for k in ("pe", "pd")}, 360)["pd"], _pe=novo); c.passa.update({n: tuple(c.passa[n][:3]) + tuple(x - 360 * round(x / 360) for x in (tuple(c.passa[n]) + (0,) * 6)[3:6]) for n in ("gD", "gE") if n in c.passa and len(c.passa[n]) > 3}); c.tb, c.ts_ = tb, ts; c.chao = G.get("chao"); return c
def no_chao(c, u="D"):
    """Golpe que precisa tocar o chao: abaixa a ponta ate encostar."""
    for _ in range(6):
        c.resolve(); i = int(round((c.ts_ + .01) * FPS)); P, A = c.arma[u]; un = c.a.un[u]; y = min((P[i] + np.concatenate([un.pts[n] for n in un.pecas]) @ A[i].T)[:, 1]); 
        if y < .14: return c
        k = "a" + u; c.ch[k] = [(t, (v[0], v[1] - min(14, y * 11 + 1.5), v[2])) if t > c.tb - .005 and t <= c.ts_ + c.dur * .2 and v[1] < 40 and t < c.dur - 1e-6 else (t, v) for t, v in c.ch[k]]
    return c
def respira(arma, nome, pose, dur=3.2, sobe=.05, extra=None, **o):
    """Parado: o peso passa de um pe para o outro e o peito respira."""
    c = Clipe(arma, nome, dur, True, **o); q = tuple(pose["q"]) + (0,) * (6 - len(pose["q"])); p = tuple(pose["p"]) + (0,) * (3 - len(pose["p"])); pose = {k: v for k, v in pose.items() if not k.startswith("_")}; c.k(0, **pose); d = .05
    for f, x, y, l in ((.25, d, -sobe * .9, 1), (.5, .0, 0, 0), (.75, -d, -sobe, -1)): c.k(dur * f, q=(q[0] + x, q[1] + y, q[2], q[3], q[4], q[5] + l * .8))
    for f, x in ((.3, 1.6), (.55, 0), (.8, 1.9)): c.k(dur * f, p=(p[0] + x * .6, p[1] + x, p[2]))
    for m in "DE":
        if "m" + m in pose: v = pose["m" + m]; c.k(dur * .36, **{"m" + m: (v[0], v[1] + .05, v[2])}); c.k(dur * .86, **{"m" + m: (v[0], v[1] + .06, v[2] + .01)})
        if "a" + m in pose: v = tuple(pose["a" + m]) + (0,) * (3 - len(pose["a" + m])); c.k(dur * .45, **{"a" + m: (v[0] + 1, v[1] - 2.2, v[2]) + tuple(v[3:])})
        if "h" + m in pose: v = tuple(pose["h" + m]) + (0,) * (6 - len(pose["h" + m])); c.k(dur * .4, **{"h" + m: (v[0], v[1] + .05, v[2]) + v[3:]})
    for t, x in extra or []: c.k(dur * t, **x)
    return c
def anda(arma, nome, leva, tipo="andar", balanca=1., peso=2, op=None):
    """Ciclo de passos. leva = pose do tronco e das maos (com 'solta': quanto cada mao livre balanca)."""
    corre = tipo == "correr"; D, R, Tc, h, bob, incl = (10.6, 2.35, .54, .95, .15, 12) if corre else (5.6, 2.3, .72, .36, .07, 3); Tc *= 1 + .03 * (peso - 2); D *= 1 + .01 * (2 - peso); duty = R / D if corre else .56; R = D * duty if not corre else R; R = min(R, 2.5); duty = R / D
    c = Clipe(arma, nome, Tc, True, anda=True, folga=.03, **(op or {})); c.avanca = D; p0 = tuple(leva["p"]) + (0,) * (3 - len(leva["p"])); n = 24; meio = .05 if corre else .1
    for j in range(n + 1):
        f = j / n
        for k, l, fa in (("pd", 1, 0), ("pe", -1, .5)):
            u = (f + fa) % 1.
            if u < duty: s = u / duty; x = R / 2 - R * s + meio; y = 0; b = -14 * max(0, 1 - s * 4) + (44 if corre else 34) * max(0, (s - .55) / .45) ** 1.5
            else: s = (u - duty) / (1 - duty); e = macio(s); x = -R / 2 + R * e + meio - (.35 if corre else .1) * np.sin(np.pi * s) * (1 - s); y = h * np.sin(np.pi * min(1, s * 1.05)) ** .9 * (1 - .35 * s); b = (44 if corre else 34) * (1 - s) ** .8 + (34 if corre else 10) * np.sin(np.pi * s) * (1 - s) - 14 * s ** 2
            c.k(f * Tc, **{k: (l * (.38 if corre else .42), float(x), float(max(0, y)), 5, float(b))})
    for j in range(8 + 1):
        f = j / 8; a = 2 * np.pi * f; ap = duty / 2; fase = 2 * np.pi * (f - ap); cima = -(.3 if corre else .2) - bob * np.cos(2 * fase) - .02 * peso; lado = .1 * np.cos(fase) * (.5 if corre else 1); gira = (13 if corre else 9) * np.cos(a + .25)
        ql = tuple(leva.get("q", (0,) * 6)) + (0,) * 6; c.k(f * Tc, q=(lado + ql[0], cima + ql[1], ql[2], -gira + ql[3], incl + ql[4], -2.5 * np.cos(fase) * (.6 if corre else 1)), p=(p0[0] + gira * .9 * balanca, p0[1] + (incl if corre else incl) + 1.5 * np.cos(2 * fase), p0[2] + 1.5 * np.cos(fase)))
        c.k(f * Tc, c=(p0[0] * .12, 2 + (3 if corre else 0), 0))
        s = np.cos(a + .25)      # +1: pe direito na frente, mao esquerda na frente
        for m, l in (("D", 1), ("E", -1)):
            amp = leva.get("solta", {}).get(m, 0.); vai = -l * s * amp
            if "m" + m in leva: v = leva["m" + m]; c.k(f * Tc, **{"m" + m: (v[0] - l * .05 * vai, v[1] + .06 * np.cos(2 * fase - .9) * (1.4 if corre else 1) + .16 * max(0, vai), v[2] + .42 * vai)})
            if "a" + m in leva: v = tuple(leva["a" + m]) + (0,) * (3 - len(leva["a" + m])); k_ = 1.2 if corre else 1; c.k(f * Tc, **{"a" + m: (v[0] + p0[0] * 0 + gira * .5, v[1] + 3.2 * k_ * np.cos(2 * fase - 1.4) - 10 * vai, v[2]) + tuple(v[3:])})
            if "h" + m in leva: v = tuple(leva["h" + m]) + (0,) * (6 - len(leva["h" + m])); c.k(f * Tc, **{"h" + m: (v[0] - l * .1 * abs(vai), v[1] + .05 * np.cos(2 * fase) + .22 * vai, v[2] + .62 * vai) + v[3:]})
    for k, v in leva.items():
        if k in ("cD", "cE", "ap", "wE", "wD", "gD", "gE", "fD", "fE", "puxa"): c.k(0, **{k: v})
    c.marca("Passo", 0.02); c.marca("Passo", Tc / 2 + .02); return c
def salto(arma, leva, peso=2, op=None):
    """Tres pedacos: sai do chao, fica no ar (ciclo), pousa."""
    L = {k: v for k, v in leva.items() if k not in ("solta", "q") and not k.startswith("_")}; p = tuple(leva["p"]) + (0,) * (3 - len(leva["p"])); g = p[0]; r = []
    def sobe(v, dy, dz=0): v = tuple(v); return (v[0] + (.12 if v[0] > 0 else -.12), v[1] + dy, v[2] + dz) + v[3:]
    def com(dy, da=0, **k): d = dict(L); [d.update({m: sobe(d[m], dy)}) for m in ("hD", "hE") if m in d]; [d.update({m: sobe(d[m], dy * .5)}) for m in ("mD", "mE") if m in d]; [d.update({m: (d[m][0], d[m][1] + da) + tuple(d[m][2:])}) for m in ("aD", "aE") if m in d]; d.update(k); return d
    c = Clipe(arma, "saltar", .42, **(op or {})); c.k(0, **com(-.2, -6, q=(0, -.55, 0, g * .4, 10, 0), p=(g, p[1] + 14, p[2]), pe=(-.5, .25, 0, 8, 0), pd=(.5, -.3, 0, 20, 10))); c.k(.1, **com(.3, 8, q=(0, .06, .05, g * .4, -3, 0), p=(g, p[1] - 4, p[2]), pe=(-.45, .15, 0, 8, 42), pd=(.5, -.35, 0, 14, 55))); c.k(.24, **com(.45, 5, q=(0, .0, 0, g * .4, -2, 0), p=(g, p[1] + 2, p[2]), pe=(-.5, .75, 1.05, 6, 10), pd=(.5, -.5, .55, 10, 52))); c.k(.42, **com(.4, 2, q=(0, 0, 0, g * .4, 0, 0), p=(g, p[1] + 4, p[2]), pe=(-.5, .65, .9, 6, 14), pd=(.5, -.45, .5, 10, 48))); c.marca("Saiu", .08); r.append(c)
    c = Clipe(arma, "cair", .9, True, **(op or {})); ar = com(.55, 6, q=(0, 0, 0, g * .4, 3, 0), p=(g, p[1] + 7, p[2]), pe=(-.58, .45, .62, 6, 18), pd=(.58, -.4, .42, 12, 40)); c.k(0, **ar); c.k(.3, **com(.68, 9, q=(0, 0, 0, g * .4, 2, 1.5), p=(g + 2, p[1] + 5, p[2] + 2), pe=(-.6, .52, .7, 6, 14), pd=(.58, -.46, .46, 12, 44))); c.k(.62, **com(.5, 3, q=(0, 0, 0, g * .4, 4, -1.5), p=(g - 2, p[1] + 8, p[2] - 2), pe=(-.56, .4, .58, 6, 22), pd=(.6, -.35, .4, 12, 36))); r.append(c)
    k = .9 + .08 * peso; c = Clipe(arma, "pousar", .46 * k, **(op or {})); c.k(0, **com(.3, 0, q=(0, -.1, 0, g * .4, 4, 0), p=(g, p[1] + 8, p[2]), pe=(-.6, .4, 0, 8, -8), pd=(.62, -.35, 0, 22, 12))); c.k(.11 * k, **com(-.3, -9, q=(0, -.72 - .05 * peso, .05, g * .4, 12, 0), p=(g, p[1] + 20, p[2]), pe=(-.6, .4, 0, 8, 0), pd=(.62, -.35, 0, 22, 14))); c.k(.2 * k, **com(-.26, -7, q=(0, -.68 - .05 * peso, .05, g * .4, 11, 0))); c.k(.46 * k, **com(0, 0, q=(0, -.24, 0, g * .4, 3, 0), p=p, pe=(-.56, .38, 0, 8, 0), pd=(.6, -.35, 0, 24, 0))); c.marca("Pousou", .02); r.append(c); return r
