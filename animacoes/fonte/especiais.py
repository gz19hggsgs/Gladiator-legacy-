"""Fichas dos equipamentos que nao cortam: arcos, bestas, cajados, grimorios, manoplas, garras, chicotes, escudos e armaduras."""
from fichas import *; import fichas as FI
def graus(R):      # matriz -> (x, y, z) na ordem rx @ ry @ rz
    return np.degrees(np.stack([np.arctan2(-R[..., 1, 2], R[..., 2, 2]), np.arcsin(np.clip(R[..., 0, 2], -1, 1)), np.arctan2(-R[..., 0, 1], R[..., 0, 0])], -1))
def minimo(a, b):      # menor giro que leva a direcao a ate b
    v = np.cross(a, b); s = np.linalg.norm(v, axis=-1, keepdims=True); c = (a * b).sum(-1, keepdims=True); return rv(v / np.maximum(s, 1e-9) * np.arctan2(s, c))
def limpo(d): return {k: v for k, v in d.items() if k[0] != "_"}
def quadros(arma, nome, passos, ev=(), ciclo=False, **op):
    """Clipe escrito chave a chave. O canal que nao aparece no comeco ou no fim fica no valor neutro."""
    c = Clipe(arma, nome, passos[-1][0], ciclo, **op); passos = [(t, limpo(x)) for t, x in passos]; nomes = set().union(*[set(x) for _, x in passos]); ini, fim = passos[0][1], passos[-1][1]
    for n in nomes:
        z = ZERO.get(n) or SOLTA.get(n) or ((0, 2, 0) if n == "c" else None)
        if n not in ini: ini[n] = fim.get(n, z if z is not None else next(x[n] for _, x in passos if n in x))
        if n not in fim: fim[n] = ini.get(n)
    for t, x in passos: c.k(t, **x)
    for n, t in ev: c.marca(n, t)
    return c
def espelha_q(d): return espelha(d)
# ============================================================ 13 arcos
def flecha(c):
    """A flecha anda com a corda enquanto esta encaixada e com a mao direita enquanto vem da aljava."""
    a = c.a; u = a.un["E"]; n = a.id + "Flecha"; P, A = c.arma["E"]; Q = A @ u.R.T; o = P - Q @ u.p; pv = np.array(PECAS_[n]["pv"]); nk0 = R0T_(u, pv); pouso = np.array([nk0[0], nk0[1], -.1]); N = c.N
    px = c.puxa[:, None]; nk = nk0 + np.concatenate([-.15 * np.clip(px * 2, 0, 1), px * 0, px * PUXA], 1); M = P + vz(A, nk); tip = norma(P + vz(A, pouso) - M)
    for t0, t1 in getattr(c, "na_mao", ()):
        h, Rh = c.CF["RightHand"]; palma = h + vz(Rh, np.array([0, -.3, 0])); i = (c.ts >= t0) & (c.ts <= t1); w = macio((c.ts - t0) / (t1 - t0))[:, None]; d0 = norma(vz(c.Rp, np.array([-.25, -.9, .35]))); d = norma(d0 * (1 - w) + tip * w + np.array([.0, .0, -.6]) * (w * (1 - w) * 2)); wm = np.clip((w - .8) / .2, 0, 1); M = np.where(i[:, None], palma * (1 - wm) + M * wm, M); tip = np.where(i[:, None], d, tip)
    R = minimo(vz(A, np.array([0, 0, -1.])), tip) @ Q; c.pecas[n] = np.concatenate([vz(T(Q), M - o) - pv, graus(T(Q) @ R)], 1)
from arma import PECAS as PECAS_, R0T as R0T_, ITENS as ITENS_
AP = lambda p=(62, 0, 0), y=.45, arf=0, tomba=8, **k: une(pose(p, (-1.25, y, 1.55), (0, 90 + arf, 0, tomba), mao="E", solta="D", lead="E", larg=.5, comp=.72, cima=-.3), cD=42, wD=1, **k)
def tiro(arma, F, nome, prep, mira_, solta, t=(.2, .3, .06, .12, .34), ini=None, fim=None, forca=1., n=1, recarga=True, antes=()):
    """Levanta, puxa, segura, solta, busca outra flecha. prep / mira_ / solta = poses do corpo; t = (levanta, puxa, segura, solta, recarrega)."""
    G = F["guarda"]; ini = ini or G; a, b, h, s, r = t; t1 = a; t2 = a + b; t3 = t2 + h; t4 = t3 + s; t5 = t4 + r * .42; t6 = t4 + r * .8; t7 = t4 + r + .1; fo = dict(wD=0, hD=(1.75, .7, -.35, 0, 0, 0), cD=55)
    alj = dict(wD=0, hD=(.95, 1.25, -.25, 0, 0, 0), cD=70); pas = [(0, ini)] + list(antes) + [(t1, une(prep, puxa=.12)), (t2, une(mira_, puxa=forca)), (t3, une(mira_, puxa=forca * 1.04)), (t4, une(solta, fo))]
    fim_ = fim or G
    if recarga: pas += [(t5, une(solta, alj, p=tuple(x * .8 for x in solta["p"]))), (t6, une(G, wD=1, cD=30)), (t7, fim_)]
    else: pas += [(t4 + .3, une(fim_, wD=0, hD=(1.3, -.5, .7), cD=10))]
    c = quadros(arma, nome, pas); d = c.ch["puxa"]; c.ch["puxa"] = [k for k in d if k[0] <= t3 + 1e-6] + [(t3 + .025, (-.16,)), (t3 + .055, (.1,)), (t3 + .09, (-.05,)), (t3 + .13, (0,)), (c.dur, (0,))]
    c.ch["wD"] = [k for k in c.ch["wD"] if k[0] <= t3 + 1e-6] + [(t3 + .03, (0,))] + [k for k in c.ch["wD"] if k[0] > t3 + .03]
    c.marca("Puxa", t1); c.marca("Disparo", t3 + .01)
    if recarga: c.some(arma.id + "Flecha", t3 + .01, t5); c.na_mao = [(t5, t6)]; c.marca("PegaFlecha", t5); c.marca("Encaixa", t6)
    else: c.some(arma.id + "Flecha", t3 + .01, 99)
    c.marca("Corrente", t4 + r * .5); c.passa = une(fim_); return c
def arco_clipes(a, F):
    G, D = F["guarda"], F["descanso"]; r = [equipar(a, F, G), equipar(a, F, G, True), respira(a, "descanso", D, 3.3, .05), respira(a, "guarda", G, 1.7, .06), anda(a, "andar", F["andar"], "andar", 1, 1.5), anda(a, "correr", F["correr"], "correr", 1, 1.5)] + salto(a, F["correr"], 1.5)
    M = AP(**F.get("mira", {})); r.append(quadros(a, "mirar_entra", [(0, G), (.2, une(M, puxa=.15)), (.55, une(M, puxa=1))], [("Puxa", .2)])); m = respira(a, "mirar", une(M, puxa=1), 1.6, .025); r.append(m)
    so = F["solta"]; r.append(tiro(a, F, "disparar", M, M, so, (.02, .02, .03, .12, .4), ini=une(M, puxa=1)))
    c = quadros(a, "recarregar", [(0, une(G, wD=0, hD=(1.3, -.6, .5))), (.3, une(G, wD=0, hD=(.95, 1.25, -.25), cD=70, c=(-6, 8, 4))), (.42, une(G, wD=0, hD=(.98, 1.35, -.2), cD=70, c=(-4, 6, 2))), (.78, une(G, wD=1, cD=30, c=(0, 16, 0))), (.95, G)]); c.some(a.id + "Flecha", -1, .36); c.na_mao = [(.36, .78)]; c.marca("PegaFlecha", .36); c.marca("Encaixa", .78); r.append(c)
    for i, x in enumerate(F["tiros"]): r.append(x(a, F, f"leve{i + 1}"))
    r.append(F["pesado"](a, F, "pesado")); r += [respira(a, "defesa", F["defesa"], 1.3, .04), bloqueio(a, F, F["defesa"]), F["contra"](a, F, "contra"), inspecionar(a, F, F["inspecionar"])]
    for c in r:
        c.pc.setdefault(a.id + "Flecha", [(0, (0,) * 6)]); c.depois = flecha
        if c.nome == "descanso" or c.nome == "inspecionar": c.op["sem"] = ("Flecha",)
    return r
SOLTA_A = une(AP((70, -4, 0), arf=-6, tomba=2), c=(0, 2, 0))
def arco_golpe(a, F, nome, prep, bate, passa, t=(.14, .09, .09, .3)):
    """Arco usado como bastao: bate com a ponta."""
    G = F["guarda"]; t1, t2, t3, t4 = t[0], t[0] + t[1], sum(t[:3]), sum(t); c = quadros(a, nome, [(0, F["defesa"] if nome == "contra" else G), (t1, prep), (t2, bate), (t3, passa), (t4, G)], [("Impacto", t2), ("Corrente", t3)]); c.passa = passa; return c
ae = lambda p, m, ang, o, **k: une(pose(p, m, ang, o, mao="E", solta="D", **k))
@ficha("ArcoEspiritual")
def _(a):
    G = une(ae((36, 3, 0), (-1.15, -.2, 1.35), (-58, 76, 0, 30), None, larg=.5, comp=.6, cima=-.28), wD=1); D = ae((-6, 0, 0), (-1.4, -.95, .5), (-20, 62, 0, 8), (1.5, -1.25, .15), larg=.42, comp=.25, cima=-.05)
    defe = ae((-14, 3, 0), (-.5, .25, 1.35), (0, 90, 90, 38), (.75, -.1, 1.2), cima=-.45)
    return dict(proprio=arco_clipes, peso=1.5, guarda=G, descanso=D, andar=dict(p=(0, 0, 0), mE=(-1.4, -.9, .5), aE=(-16, 60, 0, 8), hD=(1.45, -1.05, .2), solta=dict(E=.25, D=1)), correr=dict(p=(-6, 5, 0), mE=(-1.45, -.7, .3), aE=(-30, 30, 0, 20), hD=(1.35, -.6, .35), solta=dict(E=.2, D=1)),
        solta=SOLTA_A, defesa=defe, tiros=[lambda a, F, n: tiro(a, F, n, AP((56, 0, 0)), AP((62, -2, 0)), SOLTA_A, (.16, .2, .03, .1, .32), forca=.8), lambda a, F, n: tiro(a, F, n, AP((50, 4, 0)), AP((58, 8, 0), q=(0, -.75, .1, 28, 3, 0)), une(SOLTA_A, q=(0, -.78, .05, 28, 2, 0)), (.18, .2, .03, .1, .32), forca=.85), lambda a, F, n: tiro(a, F, n, AP((58, -4, 0)), AP((68, -8, 0), arf=7), une(SOLTA_A, q=(0, -.2, -.15, 36, -4, 0)), (.18, .26, .08, .12, .36), forca=1)],
        pesado=lambda a, F, n: tiro(a, F, n, AP((50, 6, 0), q=(0, -.55, -.1, 25, 4, 0), pe=(-.55, .95, 0, 4, 0), pd=(.6, -.8, 0, 60, 0)), AP((70, -5, 0), q=(0, -.5, -.25, 34, -2, 0), pe=(-.55, .95, 0, 4, 0), pd=(.6, -.8, 0, 60, 0)), une(SOLTA_A, q=(0, -.42, .05, 34, -2, 0), pe=(-.55, .95, 0, 4, 0), pd=(.6, -.8, 0, 60, 0)), (.3, .5, .28, .16, .45), forca=1.25),
        contra=lambda a, F, n: arco_golpe(a, F, n, ae((-50, 4, 0), (-1.2, .1, .9), (-70, 50, 0, 0), (1.2, -.2, .8)), ae((16, 10, 0), (-.7, .2, 1.5), (10, 30, 90), (1.5, -.4, .1), lead="D"), ae((46, 8, 0), (.1, .1, 1.3), (80, 24, 90), (1.55, -.4, -.3), lead="D")),
        coldre={"E": ("UpperTorso", (-.25, .1, .78), eixo3((.5, .86, 0), (0, 0, 1)))}, equipar=dict(p=(-26, 4, -4), com=dict(cE=45), via=dict(mE=(-1.65, .7, .2), aE=(-70, 90, 0, 0)), meio=ae((-10, 0, 0), (-1.2, .6, 1.0), (-30, 90, 0, 0), (1.3, -.7, .5))),
        inspecionar=[(.6, ae((4, 2, 0), (-.75, .05, 1.3), (0, 90, 60, 10), (.8, .1, 1.1), c=(-6, 4, 0))), (1.2, dict(mE=(-.75, .25, 1.3), aE=(0, 90, 110, 0), hD=(.35, .55, 1.3), c=(-4, -6, 0))), (1.8, dict(mE=(-.75, .1, 1.3), aE=(0, 90, 40, 20), hD=(.2, -.2, 1.35), c=(-6, 6, 4))), (2.4, dict(mE=(-1.3, -.3, 1.0), aE=(-10, 76, 0, 10), hD=(1.4, -.9, .4), c=(0, 2, 0)))])
@ficha("ArcoTsuru")
def _(a):
    G = une(ae((44, 2, 0), (-1.25, .15, 1.45), (-52, 86, 0, -10), None, larg=.42, comp=.5, cima=-.2), wD=1); D = ae((0, 0, 0), (-1.25, -.6, .8), (20, 84, 0, -12), (1.1, -.95, -.3), larg=.36, comp=.18, cima=-.02)
    defe = ae((-10, 0, 0), (-.55, .3, 1.35), (0, 90, 90, -30), (.9, .3, 1.0), cima=-.35)
    def gira(a, F, n):      # volta inteira e atira no fim do giro
        g1 = ae((-40, 2, 0), (-1.2, .0, 1.1), (-60, 70, 0, 0), (.6, .1, 1.1)); c = tiro(a, F, n, une(AP((56, 0, 0))), AP((64, -2, 0)), SOLTA_A, (.42, .14, .04, .1, .34), forca=.9); d = c.ch
        d["q"] = [(0, d["q"][0][1]), (.12, (0, -.35, 0, -60, 2, 0)), (.26, (0, -.12, 0, -190, -2, 0)), (.42, (0, -.3, .05, -360 + 28, 2, 0))] + [(t, v[:3] + (v[3] - 360,) + v[4:]) for t, v in d["q"][2:]]; d["p"] = [(0, d["p"][0][1]), (.12, (-40, 3, 0)), (.27, (-180, 2, 0)), (.42, (-360 + 50, 0, 0))] + [(t, (v[0] - 360,) + v[1:]) for t, v in d["p"][2:]]; c.ch["c"] = [(0, (0, 2, 0)), (.12, (-20, 2, 0)), (.34, (-330, 2, 0)), (.42, (-360, 2, 0)), (c.dur, (-360, 2, 0))]
        b1, b2 = girapes(base("E", .5, .3), -115), girapes(base("D", .5, .3), -245); L = {k: d[k][-1][1] for k in ("pe", "pd")}; L0 = {k: d[k][0][1] for k in ("pe", "pd")}; M = AP()
        for k in ("pe", "pd"): d[k] = [(0, L0[k]), (.15, b1[k]), (.3, b2[k]), (.42, girapes({x: M[x] for x in ("pe", "pd")}, -360)[k]), (.95, girapes(L, -360)[k]), (c.dur, girapes(L, -360)[k])]
        av = d["aE"]; d["aE"] = [(t, (v[0] - 360,) + tuple(v[1:])) if t > .4 else (t, v) for t, v in av]; d["aE"][1:1] = [(.14, (-80, 74, 0, 0)), (.28, (-215, 80, 0, 0))]; return c
    def pula(a, F, n, h=1.5, t=(.34, .2, .1, .12, .4), f=1.):
        ar = AP((64, 8, 0), arf=-16); c = tiro(a, F, n, ar, ar, une(SOLTA_A, p=(70, 6, 0), aE=(0, 74, 0, 4)), t, forca=f); d = c.ch; t3 = sum(t[:3]); d["q"] = [(0, d["q"][0][1]), (.12, (0, -.6, 0, 20, 8, 0)), (.3, (0, h * .75, .1, 30, 0, 0)), (t3 - .1, (0, h, .15, 32, 4, 0)), (t3 + .05, (0, h * .8, .15, 32, 4, 0)), (t3 + .24, (0, -.55, .1, 24, 8, 0)), (c.dur, d["q"][-1][1])]
        for k, l, z in (("pe", -1, .5), ("pd", 1, -.4)): d[k] = [(0, d[k][0][1]), (.13, (l * .5, z, 0, 10, 0)), (.3, (l * .5, z * .9, h * .8 + .3, 8, 35)), (t3, (l * .55, z * 1.2, h + .25, 8, 25)), (t3 + .2, (l * .6, z * 1.2, 0, 12, 0)), (c.dur, d[k][-1][1])]
        return c
    return dict(proprio=arco_clipes, peso=1, guarda=G, descanso=D, andar=dict(p=(0, 0, 0), mE=(-1.35, -.35, .8), aE=(-24, 86, 0, -12), hD=(1.45, -1.05, .2), solta=dict(E=.12, D=.9)), correr=dict(p=(0, 8, 0), mE=(-1.5, -.5, -.1), aE=(-100, 40, 0, 0), hD=(1.45, -.6, -.2), solta=dict(E=.1, D=.3)), mira=dict(tomba=-16),
        solta=SOLTA_A, defesa=defe, tiros=[lambda a, F, n: tiro(a, F, n, AP((52, 0, 0), tomba=-16), AP((60, -2, 0), tomba=-16), SOLTA_A, (.13, .16, .02, .09, .28), forca=.75), lambda a, F, n: tiro(a, F, n, AP((60, 2, 0), tomba=-60, y=.3), AP((66, 4, 0), tomba=-64, y=.3), une(SOLTA_A, aE=(0, 86, 0, -50)), (.14, .16, .02, .09, .28), forca=.8), gira, pula],
        pesado=lambda a, F, n: pula(a, F, n, 2.2, (.36, .34, .2, .14, .46), 1.25), contra=lambda a, F, n: arco_golpe(a, F, n, ae((40, 2, 0), (-.6, .3, 1.3), (60, 60, 0), (1.4, .1, .4)), ae((-20, 6, 0), (-1.2, .2, 1.45), (-10, 26, -90), (1.2, -.5, .6)), ae((-50, 4, 0), (-1.6, .1, .7), (-90, 22, -90), (.9, -.3, .9)), (.12, .08, .08, .26)),
        coldre={"E": ("UpperTorso", (.2, .1, .8), eixo3((-.5, .86, 0), (0, 0, -1)))}, equipar=dict(p=(-20, 2, -4), com=dict(cE=45), via=dict(mE=(-1.65, .75, .2), aE=(-70, 90, 0, 0)), meio=ae((20, 0, 0), (-1.0, .9, 1.0), (40, 90, 180, 0), (1.2, -.5, .7))),
        inspecionar=[(.5, ae((0, 2, 0), (-.5, .1, 1.35), (0, 90, 90, 0), (.7, .2, 1.1), c=(0, 2, 0))), (1.1, dict(mE=(-.5, .5, 1.35), aE=(0, 92, 180, 0), hD=(.5, .6, 1.2), c=(0, -8, 0))), (1.7, dict(mE=(-.5, .5, 1.35), aE=(0, 92, 270, 0), hD=(.5, .6, 1.2), c=(0, -8, 0))), (2.3, dict(mE=(-1.0, -.1, 1.1), aE=(20, 84, 360, -12), hD=(1.2, -.5, .6), c=(0, 2, 0)))])
# ============================================================ 14 bestas
ab = lambda p, m, ang, o=None, **k: une(pose(p, m, ang, o, **{kk: v for kk, v in k.items() if kk in ("lead", "larg", "comp", "cima", "frente")}), **{"wE": 1, "puxa": 1, **{kk: v for kk, v in k.items() if kk not in ("lead", "larg", "comp", "cima", "frente")}})
def tiro_besta(a, F, nome, mira_, t=(.18, .1, .2, .3), ini=None, forca=1., arma_=None, pos=None):
    """Aponta, dispara, leva o coice e arma de novo."""
    G = F["guarda"]; t1 = t[0]; t2 = t1 + t[1]; t3 = t2 + .05; t4 = t2 + t[2]; m = mira_["mD"]; ang = tuple(mira_["aD"]) + (0,) * (3 - len(mira_["aD"])); p = mira_["p"]; k = forca; q = mira_["q"]
    coice = une(mira_, mD=(m[0], m[1] + .08 * k, m[2] - .3 * k), aD=(ang[0] + 3 * k, ang[1] + 15 * k, ang[2]), p=(p[0] + 6 * k, p[1] - 7 * k, p[2]), q=(q[0], q[1], q[2] - .14 * k) + tuple(q[3:]), c=(0, -3, 0), puxa=0); volta_ = une(mira_, aD=(ang[0], ang[1] + 3, ang[2]), puxa=0)
    pas = [(0, ini or G), (t1, mira_), (t2, mira_), (t3, coice), (t4, volta_)]; fim = arma_(a, F, t4) if arma_ else [(t4 + t[3] * .6, une(G, puxa=1)), (t4 + t[3], G)]; c = quadros(a, nome, pas + fim); c.ch["puxa"] = [(t_, v) for t_, v in c.ch["puxa"] if t_ <= t2 + 1e-6] + [(t2 + .03, (-.08,)), (t2 + .06, (.04,)), (t2 + .1, (0,))] + [(t_, v) for t_, v in c.ch["puxa"] if t_ > t2 + .12]; c.marca("Disparo", t2 + .01); c.marca("Corrente", t4 + t[3] * .4); c.passa = une(G); return c
def manivela(a, F, t0, voltas_=1, dv=.22, gira_peca=None):
    """A mao esquerda roda a manivela e a corda volta para tras."""
    G = F["arma_pose"]; r = []; n = voltas_ * 4; u = a.un["D"]; base_ = u.apoio
    for i in range(n + 1): th = np.radians(-90 + 90 * i); alvo = np.array([.62, -.07 + .34 * np.cos(th), .72 + .34 * np.sin(th)]); r.append((t0 + .12 + dv * i / 4 * 1., une(G, ap=tuple(alvo - base_), puxa=min(1, i / n), c=(4, 14, 0))))
    return r + [(r[-1][0] + .16, F["guarda"])]
def besta_clipes(a, F):
    G, D = F["guarda"], F["descanso"]; r = [equipar(a, F, G), equipar(a, F, G, True), respira(a, "descanso", D, 3.4, .05), respira(a, "guarda", G, 1.7, .05), anda(a, "andar", F["andar"], "andar", .6, 3), anda(a, "correr", F["correr"], "correr", .6, 3)] + salto(a, F["correr"], 3)
    M = F["mira"]; r.append(quadros(a, "mirar_entra", [(0, G), (.24, une(M, aD=(M["aD"][0], M["aD"][1] + 3, 0))), (.34, M)])); r.append(respira(a, "mirar", M, 1.8, .02)); r.append(tiro_besta(a, F, "disparar", M, (.01, .03, .22, .3), ini=M, arma_=F["rapido"])); r.append(F["recarga"](a, F)); r += F["ataques"](a, F); r += [respira(a, "defesa", F["defesa"], 1.3, .04), bloqueio(a, F, F["defesa"]), inspecionar(a, F, F["inspecionar"])]
    for c in r:
        if c.nome == "inspecionar": c.ch.setdefault("puxa", [(0, (1,))])
        c.ch.setdefault("puxa", [(0, (1,))]); man = a.id + "Manivela"
        if man in a.malha:      # a manivela gira junto com a corda que volta
            c.pc[man] = [(0, (0,) * 6)]; c.depois = gira_manivela
    return r
def gira_manivela(c):
    d = np.diff(c.puxa, prepend=c.puxa[:1]); sobe = np.cumsum(np.where((d > 0) & (d < .2), d, 0)); tot = sobe[-1]; v = np.zeros((c.N, 6)); v[:, 5] = sobe * 360 * getattr(c, "voltas_", 1); c.pecas[c.a.id + "Manivela"] = v
def coronhada(a, F, nome, dupla=False, ini=None):
    G = F["guarda"]; c = quadros(a, nome, [(0, ini or G), (.16, ab((44, 2, 4), (.95, -.2, .9), (50, -20, 0), (-.9, .1, 1.1), wE=0)), (.25, ab((-30, 10, 0), (.75, .3, 1.35), (120, 26, 0), (-1.3, -.2, .5), wE=0, lead="D", comp=.7)), (.33, ab((-44, 12, 0), (.6, .35, 1.3), (134, 30, 0), (-1.4, -.3, .3), wE=0, lead="D", comp=.7)), (.62, G)], [("Impacto", .25), ("Corrente", .36)]); c.passa = G; return c
@ficha("BestaAna")
def _(a):
    G = ab((26, 4, 0), (.5, -.15, 1.35), (-10, -16, 0), cima=-.34, larg=.7); M = ab((36, 4, 0), (.05, .02, 1.62), (0, 0, 0), cima=-.38, larg=.66, comp=.6); AR = ab((14, 10, 0), (.55, -.35, 1.25), (-24, 22, 0), cima=-.36, larg=.7)
    def rec(a, F): c = quadros(a, "recarregar", [(0, une(G, puxa=0)), (.3, une(AR, puxa=0, c=(4, 12, 0)))] + manivela(a, F, .32, 3, .3)); c.voltas_ = 3; c.marca("Manivela", .44); c.marca("Encaixa", c.dur - .2); return c
    def ataques(a, F):
        cruz = ab((26, 14, 0), (.1, -.05, 1.62), (0, -2, 0), cima=-.95, comp=.62); r = [tiro_besta(a, F, "leve1", M, (.17, .05, .2, .3), arma_=F["rapido"]), coronhada(a, F, "leve2"), tiro_besta(a, F, "leve3", ab((20, 2, 0), (.6, -.4, 1.35), (0, 2, 0), cima=-.45), (.16, .05, .2, .3), arma_=F["rapido"])]
        p = tiro_besta(a, F, "pesado", cruz, (.34, .34, .3, .4), forca=1.7, arma_=F["rapido"]); p.marca("Carrega", .2); r.append(p); c = tiro_besta(a, F, "contra", ab((34, 6, 0), (.05, .0, 1.6), (0, 0, 0), cima=-.5), (.12, .03, .18, .28), ini=F["defesa"], arma_=F["rapido"]); r.append(c); return r
    return dict(proprio=besta_clipes, peso=3, guarda=G, mira=M, arma_pose=AR, rapido=lambda a, F, t0: manivela(a, F, t0, 1, .3), recarga=rec, ataques=ataques, descanso=ab((-4, 2, 0), (1.05, -.1, .95), (14, 64, 0), (-1.5, -1.25, .15), wE=0, cima=-.1, larg=.6, comp=.2), andar=dict(p=(0, 3, 0), mD=(1.05, -.1, .95), aD=(14, 62, 0), hE=(-1.45, -1.05, .2), puxa=1, solta=dict(D=.08, E=1)), correr=dict(p=(10, 7, 0), mD=(.55, -.35, 1.25), aD=(-42, 18, 0), wE=1, puxa=1),
        defesa=ab((20, 4, 0), (.45, .05, 1.35), (-82, 8, 0), cima=-.5, larg=.75), coldre={"D": ("UpperTorso", (.1, -.25, 1.18), eixo3((-.35, .94, 0), (1, 0, 0)))}, equipar=dict(p=(26, 4, 4), com=dict(puxa=1, cD=35), meio=ab((20, 0, 0), (.95, .5, 1.0), (10, 60, 0), (-.9, .2, 1.1), wE=0)),
        inspecionar=[(.6, ab((-8, 4, 0), (.35, .0, 1.35), (-50, 26, 0), c=(-6, 10, 0))), (1.2, dict(mD=(.35, .1, 1.35), aD=(-50, 30, 34), c=(-8, 8, 8))), (1.8, dict(mD=(.35, .05, 1.35), aD=(-60, 26, -30), c=(-8, 10, -6))), (2.5, ab((0, 2, 0), (.8, .2, 1.2), (0, 40, 0), c=(0, -2, 0)))])
@ficha("BestaEscorpiao")
def _(a):
    G = ab((22, 7, 0), (.6, -.4, 1.3), (-4, -6, 0), cima=-.5, larg=.82); M = ab((34, 8, 0), (.05, .28, 1.58), (0, 0, 0), cima=-.5, larg=.8, comp=.62); AR = ab((6, 30, 0), (.35, -.55, 1.15), (0, -64, 0), cima=-.45, larg=.75, comp=.2)
    def puxao(a, F, t0, t=(.14, .2, .16)):      # aponta para o chao e puxa a corda com a mao esquerda
        u = a.un["D"]; co = lambda k: tuple(np.array([0, .46 + .95 * (1 - k), 1.0]) - u.apoio); return [(t0 + t[0], une(AR, ap=co(0), puxa=0, c=(0, 22, 0))), (t0 + t[0] + t[1], une(AR, ap=co(1), puxa=1, p=(6, 14, 0), c=(0, 18, 0), q=(0, -.25, -.05, 3, 6, 0))), (t0 + sum(t), F["guarda"])]
    def rec(a, F): c = quadros(a, "recarregar", [(0, une(G, puxa=0))] + puxao(a, F, .0, (.34, .34, .42))); c.marca("Manivela", .36); c.marca("Encaixa", .7); return c
    def ataques(a, F):
        saca = ab((-10, 10, 0), (.75, -.5, 1.3), (0, 4, 0), cima=-.7, larg=.85); ferrao = quadros(a, "leve2", [(0, G), (.18, ab((30, -8, 0), (.8, .4, 1.0), (20, 60, 0))), (.27, ab((-14, 26, 0), (.4, .35, 1.55), (0, -48, 0), lead="D", comp=.75, cima=-.55)), (.35, ab((-18, 32, 0), (.4, .1, 1.5), (0, -60, 0), lead="D", comp=.75, cima=-.6)), (.66, G)], [("Impacto", .27), ("Corrente", .38)]); ferrao.passa = G
        r = [tiro_besta(a, F, "leve1", saca, (.13, .04, .16, .3), arma_=F["rapido"]), ferrao, tiro_besta(a, F, "leve3", M, (.16, .05, .18, .3), arma_=F["rapido"])]; sal = ab((20, -6, 0), (.3, .2, 1.5), (0, -10, 0), cima=.0); p = tiro_besta(a, F, "pesado", sal, (.42, .12, .26, .4), forca=1.6, arma_=F["rapido"])
        d = p.ch; d["q"] = [(0, d["q"][0][1]), (.14, (0, -.75, .1, 11, 12, 0)), (.34, (0, 1.2, -.35, 10, -8, 0)), (.54, (0, 1.35, -.6, 10, -6, 0)), (.64, (0, 1.0, -.8, 10, -10, 0)), (.84, (0, -.6, -.7, 10, 8, 0))] + [(t, v) for t, v in d["q"] if t > .9]
        for k, l, z in (("pe", -1, .5), ("pd", 1, -.5)): d[k] = [(0, d[k][0][1]), (.15, (l * .8, z, 0, 14, 0)), (.34, (l * .7, z + .2, 1.2, 10, 30)), (.56, (l * .7, z + .1, 1.5, 10, 20)), (.82, (l * .8, z - .7, 0, 14, 0)), (1.1, (l * .8, z - .7, 0, 14, 0)), (p.dur, d[k][-1][1])]
        p.marca("Carrega", .1); r.append(p); r.append(tiro_besta(a, F, "contra", saca, (.1, .03, .16, .28), ini=F["defesa"], arma_=F["rapido"])); return r
    return dict(proprio=besta_clipes, peso=3, guarda=G, mira=M, arma_pose=AR, rapido=lambda a, F, t0: puxao(a, F, t0), recarga=rec, ataques=ataques, descanso=ab((6, 3, 0), (1.3, -1.0, .6), (-14, -46, 0), (-1.5, -1.2, .25), wE=0, cima=-.14, larg=.66, comp=.22), andar=dict(p=(4, 3, 0), mD=(1.3, -.95, .6), aD=(-12, -42, 0), hE=(-1.45, -1.05, .2), puxa=1, solta=dict(D=.2, E=1)), correr=dict(p=(8, 9, 0), mD=(.7, -.5, 1.2), aD=(-30, -18, 0), wE=1, puxa=1),
        defesa=ab((16, 8, 0), (.5, .1, 1.35), (-70, 34, 0), cima=-.6, larg=.85), coldre={"D": ("UpperTorso", (-.1, -.3, 1.05), eixo3((.35, .94, 0), (1, 0, 0)))}, equipar=dict(p=(26, 4, 4), com=dict(puxa=1, cD=35), meio=ab((-10, 6, 0), (.9, .3, 1.1), (0, 50, 0), (-.9, .0, 1.1), wE=0)),
        inspecionar=[(.5, ab((0, 4, 0), (.55, .1, 1.35), (-30, 10, 0), (-.5, .9, 1.1), wE=0, c=(-4, 6, 0))), (.9, dict(hE=(-.1, .75, 1.2), c=(-4, 2, 6))), (1.2, dict(hE=(-.5, .95, 1.0), c=(0, -8, -4), p=(8, -6, 0))), (1.7, dict(mD=(.55, .1, 1.35), aD=(-46, 14, 0), hE=(-.7, .2, 1.2), c=(-6, 10, 0), p=(0, 4, 0))), (2.3, ab((4, 3, 0), (1.0, -.4, 1.0), (-10, -20, 0), (-1.2, -.7, .6), wE=0, c=(0, 2, 0)))])
# ============================================================ 15 cajados
def orbe_gira(c):      # os aneis do astrolabio giram sozinhos e disparam quando a magia sai
    n = c.a.id + "Aneis"
    if n not in c.a.malha: return
    t = c.ts; w = np.full(c.N, 60.); [w.__iadd__(900 * np.exp(-.5 * ((t - e) / .22) ** 2)) for nome, e in c.ev if nome == "Magia"]; ang = np.cumsum(w) / FPS
    if c.ciclo: ang = t / c.dur * 360 * max(1, round(c.dur * 60 / 360 + .3))
    else: ang = ang * (round(ang[-1] / 360) * 360 / ang[-1] if ang[-1] > 180 else 1)
    v = np.zeros((c.N, 6)); v[:, 4] = ang; v[:, 3] = 8 * np.sin(2 * np.pi * t / c.dur); c.pecas[n] = v
P_ = GO.P
CAJ = {
    "raio": GO.g(P_((40, -2, 4), (1.3, .25, .55), (30, 78, 0), o=(-.3, .6, 1.25), co=20), P_((-34, 12, 0), (.9, .25, 1.55), (0, 14, 0), o=(-1.5, -.1, .2)), P_((-38, 13, 0), (.9, .22, 1.55), (0, 11, 0), o=(-1.55, -.2, 0.)), pe="D", fundo=.25, magia="raio"),
    "arco": GO.g(P_((-50, 2, -4), (.0, .1, 1.2), (-80, 50, 0), o=(-1.45, -.4, .3)), P_((4, 5, 0), (.85, .35, 1.45), (0, 34, 0), o=(-1.2, .4, .8)), P_((46, 0, 6), (1.45, .5, .8), (76, 46, 0), o=(-.6, .6, 1.2)), pe="E", magia="arco"),
    "bate": GO.g(P_((8, -8, 0), (.8, 1.0, 1.05), (0, 92, 0), o=(-.9, .9, .9), co=25), P_((0, 12, 0), (.75, -.55, 1.25), (0, 91, 0), o=(-1.5, -.2, .7)), P_((0, 16, 0), (.75, -.62, 1.25), (0, 90, 0), o=(-1.6, .1, .6)), pe="D", magia="chao", racha=True),
    "espiral": GO.g({**P_((-20, 0, 0), (.6, .1, 1.4), (0, 90, 0), o=(-.9, .3, 1.1)), "gD": (0, 0, 0, 0, 0, 0)}, {**P_((-34, 10, 0), (.75, .25, 1.55), (0, 90, 0), o=(-1.4, .3, .5)), "gD": (0, 0, 0, 0, 0, 360)}, {**P_((-36, 12, 0), (.8, .25, 1.55), (0, 86, 0), o=(-1.5, .2, .3)), "gD": (0, 0, 0, 0, 0, 380)}, pe="D", magia="espiral"),
    "ceu": GO.g(P_((20, 14, 0), (.9, -.5, 1.1), (20, 60, 0), o=(-.9, -.5, 1.1)), P_((0, -16, 0), (1.0, 1.45, .6), (0, 96, 0), o=(-1.1, 1.5, .4), co=30, c=(0, -22, 0)), P_((0, -18, 0), (1.0, 1.5, .6), (0, 98, 0), o=(-1.4, 1.35, .3), co=30, c=(0, -24, 0)), pe="D", magia="ceu"),
    "sopro": GO.g(P_((30, -6, 4), (1.1, .5, .8), (20, 100, 0), o=(-.5, .5, 1.3), co=20), P_((-20, 14, 0), (.55, .4, 1.5), (0, 30, 0), o=(-.25, .2, 1.45)), P_((-10, 16, 0), (.6, .4, 1.5), (16, 26, 0), o=(-.3, .2, 1.4)), pe="D", magia="sopro"),
    "vareta": GO.g(P_((44, -4, 6), (1.3, .8, .4), (12, 128, 0), o=(-.7, .1, 1.1), co=35), P_((-14, 15, 4), (.7, .2, 1.4), (-4, 20, 20), o=(-1.4, -.4, .3)), P_((-44, 18, 6), (.2, -.4, 1.3), (-70, -10, 40), o=(-1.55, -.5, -.1)), pe="D"),
}
@ficha("CajadoAstrolabio")
def _(a):
    G = pose((20, 2, 0), (1.15, .1, 1.05), (4, 74, 0), (-.95, .25, 1.15), cima=-.2, larg=.48); return dict(lib=CAJ, peso=2, guarda=G, descanso=pose((-4, 0, 0), (1.45, -.05, .65), (0, 90, 0), (-1.1, -.85, -.3), cima=-.03, larg=.38, comp=.16), andar=dict(p=(0, 0, 0), mD=(1.45, -.1, .7), aD=(0, 84, 0), hE=(-1.1, -.85, -.3), solta=dict(D=.35, E=.05)), correr=dict(p=(8, 5, 0), mD=(1.5, -.6, .3), aD=(0, 26, 0), hE=(-1.35, -.6, .35), solta=dict(D=.4, E=1)),
        defesa=pose((10, 2, 0), (.35, .2, 1.4), (-10, 74, 0, 0), (-.8, .5, 1.3), cima=-.36), combo=["raio", "arco", "espiral", "bate"], pesado=com(CAJ["ceu"]), contra="raio", coldre=COSTAS_H(.0), depois=orbe_gira,
        equipar=dict(p=(18, 2, 4), sobe=.85, com=dict(cD=40), meio=dict(p=(0, -2, 0), mD=(1.1, .6, 1.0), aD=(0, 90, 0), hE=(-1.0, .4, .9))), inspecionar=[(.7, dict(p=(0, 0, 0), mD=(.7, -.25, 1.3), aD=(0, 86, 0), hE=(-.35, .95, 1.1), c=(4, -14, 0))), (1.4, dict(mD=(.7, -.1, 1.3), aD=(0, 88, 90), hE=(-.1, 1.1, 1.15), c=(2, -18, 6))), (2.1, dict(mD=(.7, -.2, 1.3), aD=(0, 88, 180), hE=(-.4, .95, 1.1), c=(6, -14, -4))), (2.7, dict(mD=(1.2, -.1, 1.0), aD=(0, 89, 360), hE=(-1.1, -.5, .6), c=(0, 0, 0)))])
@ficha("CajadoDragonete")
def _(a):
    G = pose((14, 8, 0), (1.0, -.15, 1.15), (-4, 70, 0), (-.9, -.1, 1.2), cima=-.36, larg=.62); return dict(lib=CAJ, peso=2.5, guarda=G, descanso=pose((6, 6, 2), (.55, -.05, 1.2), (4, 86, 0), cima=-.12, larg=.46, comp=.16, wE=1), andar=dict(p=(2, 6, 0), mD=(1.3, -.05, .95), aD=(0, 82, 0), hE=(-1.45, -1.05, .25), solta=dict(D=.5, E=1)), correr=dict(p=(4, 9, 0), mD=(.9, -.25, 1.15), aD=(40, 56, 0), hE=(-1.3, -.5, .4), solta=dict(D=.1, E=.9)),
        defesa=pose((0, 8, 0), (.45, .15, 1.35), (-30, 66, 0), cima=-.55, larg=.72, wE=1), combo=["sopro", "vareta", "bate"], pesado=com(CAJ["ceu"], magia="raizes"), contra="sopro", coldre=COSTAS_H(.0, -1),
        equipar=dict(p=(18, 4, 4), sobe=.85, com=dict(cD=40), meio=dict(p=(0, 6, 0), mD=(.8, .2, 1.25), aD=(0, 88, 0), hE=(-.5, .7, 1.1))), inspecionar=[(.6, dict(p=(6, 4, 0), mD=(.6, -.55, 1.25), aD=(0, 86, 0), wE=0, hE=(-.3, .9, 1.15), c=(4, -2, 4))), (.95, dict(hE=(-.05, .7, 1.3), c=(4, 4, 8))), (1.25, dict(hE=(-.3, .9, 1.15), c=(4, 0, 4))), (1.55, dict(hE=(-.05, .7, 1.3), c=(4, 4, 8))), (1.9, dict(hE=(-.7, .7, 1.1), c=(0, -4, -8), mD=(.6, -.5, 1.25), aD=(0, 86, 30))), (2.6, dict(mD=(.58, -.1, 1.2), aD=(0, 86, 0), wE=.6, c=(4, 2, 0)))])
# ============================================================ 16 grimorios: fechado no peito, aberto flutuando
lv = lambda p, m, ang, D, E_, capa=0., **k: une(pose(p, mao="E", **{kk: v for kk, v in k.items() if kk in ("lead", "larg", "comp", "cima", "frente")}), dict(mE=m, aE=ang, hD=D, hE=E_, fE=1, _capa=capa), **{kk: v for kk, v in k.items() if kk not in ("lead", "larg", "comp", "cima", "frente")})
def livro(a, nome, passos, ev=(), ciclo=False, flutua=0., **op):
    """Como quadros(), mas a capa do livro abre e fecha junto (graus em _capa)."""
    c = quadros(a, nome, passos, ev, ciclo, **op); n = a.id + "Capa"
    if n in a.malha: [c.peca(n, t, (0, 0, 0), (0, -x.get("_capa", 0), 0)) for t, x in passos]
    c.flutua = flutua
    if flutua: c.depois = boia
    return c
def boia(c):      # o livro solto no ar sobe e desce e balanca
    t = c.ts; P, A = c.arma["E"]; w = getattr(c, "solto", None); w = np.ones(c.N) if w is None else np.interp(t, *zip(*w)); f = 2 * np.pi * (max(1, round(c.dur * .55)) / c.dur if c.ciclo else .55); y = c.flutua * w * np.sin(f * t); c.arma["E"] = (P + np.stack([0 * y, y, 0 * y], 1), rx(w * 4 * np.sin(f * t + 1)) @ rz(w * 3 * np.sin(f * t)) @ A); h = c.CF["LeftHand"]; u = c.a.un["E"]; B = h[1] @ GR @ u.B; g = h[0] + vz(h[1], np.array([0, -.15, 0])); c.desvio["E"] = (vz(T(B), c.arma["E"][0] - g), T(B) @ c.arma["E"][1])
def livro_clipes(a, F):
    G, D = F["guarda"], F["descanso"]; r = []; ab_, f = F["abre"], F.get("fecha", 0)
    eq = une(NEUTRO, mE=F["quadril"], aE=(-90, 0, 0), fE=1, _capa=f, posse=0); pg = une(NEUTRO, p=(-16, 4, -4), mE=F["quadril"], aE=(-90, 0, 0), fE=1, hE=(-1.75, -1.0, .75), hD=(1.0, -.5, 1.0), _capa=f, posse=0, c=(-16, 8, 0)); sob = une(G, mE=(-1.15, .0, 2.0), aE=(-60, 20, 0), hE=(-1.35, -.55, 1.1), hD=(1.0, -.3, 1.2), _capa=f * .7, posse=1)
    c = livro(a, "equipar", [(0, eq), (.2, pg), (.3, une(pg, posse=1)), (.62, sob), (1.0, une(G, posse=1))], [("Pegou", .24), ("CirculoAbre", .62)], flutua=.05); c.solto = [(0, 0), (.3, 0), (.8, 1)]; r.append(c)
    c = livro(a, "guardar", [(0, une(G, posse=1)), (.34, sob), (.62, une(pg, posse=1)), (.74, pg), (.94, eq)], [("CirculoFecha", .12), ("Guardou", .7)], flutua=.05); c.solto = [(0, 1), (.3, .6), (.62, 0)]; r.append(c)
    def solto_(c, v=.05): c.flutua = v; c.depois = boia; n = a.id + "Capa"; return c
    def capa(c, g): 
        if a.id + "Capa" in a.malha: c.peca(a.id + "Capa", 0, (0, 0, 0), (0, -g, 0))
        return c
    r.append(capa(respira(a, "descanso", D, 3.4, .05), D["_capa"])); c = solto_(respira(a, "guarda", G, 2.4, .05), .08)
    if a.id + "Capa" in a.malha: [c.peca(a.id + "Capa", t, (0, 0, 0), (0, -G["_capa"] - x, 0)) for t, x in ((0, 0), (.9, -12), (1.2, 8), (2.4, 0))]
    r.append(c); r.append(capa(anda(a, "andar", F["andar"], "andar", .5, 1.5), D["_capa"])); r.append(solto_(capa(anda(a, "correr", F["correr"], "correr", .5, 1.5), F["correr"]["_capa"]), .06)); r += [solto_(capa(c, F["correr"]["_capa"]), .05) for c in salto(a, F["correr"], 1.5)]
    r += F["magias"](a, F); r.append(solto_(capa(respira(a, "defesa", F["defesa"], 1.3, .04), F["defesa"]["_capa"]), .05)); r.append(capa(bloqueio(a, F, F["defesa"]), F["defesa"]["_capa"])); i = F["inspecionar"]; r.append(livro(a, "inspecionar", [(0, D)] + i + [(i[-1][0] + .6, D)], flutua=.04)); r[-1].solto = [(0, 0), (i[0][0], 1), (i[-1][0], 1), (i[-1][0] + .5, 0)]; return r
def conjura(a, F, nome, prep, bate, passa, t=(.22, .1, .12, .3), tipo="raio", ini=None, circ=True):
    G = F["guarda"]; t1 = t[0]; t2 = t1 + t[1]; t3 = t2 + t[2]; t4 = t3 + t[3]; c = livro(a, nome, [(0, ini or G), (t1, prep), (t2, bate), (t3, passa), (t4, G)], [("CirculoAbre", .02), ("Carrega", t1 * .4), ("Magia", t2), ("Corrente", t3), ("CirculoFecha", t4 - .08)], flutua=.05); c.magia = tipo; c.passa = passa; return c
@ficha("GrimorioDevorador")
def _(a):
    D = lv((0, 4, 0), (.2, -.3, .92), (0, 0, 0), (1.12, -.28, 1.2, 0, 0, 0), (-1.22, -.45, 1.2, 0, 0, 0), 0, cima=-.12, larg=.5, comp=.24); G = lv((8, 4, 0), (.25, .05, 2.0), (0, 72, 0), (1.0, -.5, 1.35), (-1.0, -.35, 1.5), 125, cima=-.32, larg=.64, comp=.5)
    def magias(a, F):
        mord = lambda n, lado, ini=None: conjura(a, F, n, lv((lado * 26, -6, 0), (.25 + lado * .5, .5, 1.6), (lado * 20, 40, 0), (1.1, .2, 1.1), (-1.1, .3, 1.1), 150), lv((-lado * 24, 16, 0), (.2, .1, 4.3), (0, 12, 0), (.8, .2, 1.6), (-.8, .3, 1.6), 150, lead="D" if lado > 0 else "E", comp=.72), lv((-lado * 26, 18, 0), (.2, .0, 4.5), (0, 10, 0), (.8, .1, 1.6), (-.8, .2, 1.6), 4, lead="D" if lado > 0 else "E", comp=.72), (.2, .1, .08, .34), "mordida", ini)
        ling = conjura(a, F, "leve3", lv((-10, 6, 0), (.2, -.3, 1.7), (0, 84, 0), (.9, .4, 1.3), (-.9, .5, 1.3), 110), lv((8, -12, 0), (.25, 1.1, 1.9), (0, 50, 0), (1.3, 1.2, .7), (-1.3, 1.3, .7), 170, c=(0, -14, 0)), lv((8, -13, 0), (.25, 1.15, 1.9), (0, 48, 0), (1.45, 1.1, .5), (-1.45, 1.2, .5), 170, c=(0, -16, 0)), (.26, .1, .16, .34), "sombras")
        pes = conjura(a, F, "pesado", lv((0, 22, 0), (.2, -.5, 1.9), (0, 90, 0), (1.15, -.75, 1.2), (-1.15, -.65, 1.2), 20, cima=-.7, larg=.8), lv((0, -16, 0), (.25, 1.9, 2.2), (0, 30, 0), (1.35, 1.35, .6), (-1.35, 1.4, .6), 178, larg=.85, cima=-.3, c=(0, -18, 0)), lv((0, 10, 0), (.25, 1.5, 3.0), (0, 20, 0), (.9, .5, 1.5), (-.9, .55, 1.5), 170, larg=.85, cima=-.5), (.55, .16, .3, .45), "devora"); cont = mord("contra", 1, F["defesa"]); return [mord("leve1", 1), mord("leve2", -1), ling, pes, cont]
    return dict(proprio=livro_clipes, peso=1.5, guarda=G, descanso=D, abre=125, fecha=0, quadril=(-1.5, -1.5, .35), magias=magias, andar=dict(p=(0, 3, 0), mE=(.2, -.3, .92), aE=(0, 0, 0), hD=(1.45, -1.05, .2), hE=(-1.22, -.45, 1.2), fE=1, solta=dict(D=1)), correr=dict(p=(0, 9, 0), mE=(-.1, .2, 2.1), aE=(0, 30, 0), hD=(1.35, -.6, .35), hE=(-1.35, -.6, .35), fE=1, _capa=30, solta=dict(D=1, E=1)),
        defesa=lv((0, 6, 0), (.25, .1, 1.9), (0, -4, 0), (.95, .1, 1.45), (-.95, .2, 1.45), 60, cima=-.5, larg=.75), coldre={"E": ("LowerTorso", (-1.32, -.5, -.15), ry(90.))},
        inspecionar=[(.5, lv((0, 2, 0), (.2, .2, 1.7), (0, 20, 0), (1.1, .0, 1.2), (-1.1, .1, 1.2), 10, c=(0, 4, 0))), (.95, lv((0, 6, 0), (.2, .25, 1.75), (0, 40, 0), (.55, .55, 1.5), (-1.1, .2, 1.2), 60, c=(0, 8, 0))), (1.12, lv((-4, -12, 0), (.2, .35, 2.0), (0, 20, 0), (1.5, .8, .5), (-1.3, .5, .6), 2, c=(-4, -12, 4))), (1.5, lv((-4, -10, 0), (.2, .3, 2.0), (0, 20, 0), (1.5, .7, .6), (-1.3, .4, .7), 20, c=(-10, 4, 8))), (2.2, lv((0, 4, 0), (.2, .0, 1.5), (0, 10, 0), (.9, .5, 1.3), (-1.2, -.2, 1.2), 0, c=(4, 8, 0)))])
@ficha("LivroMundos")
def _(a):
    D = lv((4, 5, 0), (-.1, -.42, 1.55), (0, -12, 0), (1.05, -.3, 1.2), (-.95, -.75, 1.25), 0, cima=-.08, larg=.42, comp=.2, c=(0, 16, 0)); G = lv((-6, 0, 0), (0, .0, 2.0), (0, -16, 0), (1.15, .0, 1.25), (-1.15, .1, 1.25), cima=-.18, larg=.44, comp=.34)
    def magias(a, F):
        pag = lambda n, l: conjura(a, F, n, lv((l * 22, 0, 0), (-l * .3, .1, 1.8), (l * 16, -14, 0), (1.3 if l > 0 else .9, .3 if l > 0 else .1, .8 if l > 0 else 1.2), (-.9 if l > 0 else -1.3, .2, 1.2 if l > 0 else .8), 0), lv((-l * 22, 7, 0), (l * .1, .1, 2.2), (-l * 10, -20, 0), (.75 if l > 0 else 1.2, .4, 1.75 if l > 0 else .9), (-1.2 if l > 0 else -.75, .4, .9 if l > 0 else 1.75), 0, lead="D" if l > 0 else "E"), lv((-l * 30, 8, 0), (l * .1, .1, 2.2), (-l * 14, -18, 0), (.3 if l > 0 else 1.3, .5, 1.75 if l > 0 else .7), (-1.3 if l > 0 else -.3, .4, .7 if l > 0 else 1.75), 0, lead="D" if l > 0 else "E"), (.18, .09, .1, .28), "pagina")
        gira = conjura(a, F, "leve3", lv((0, 6, 0), (0, -.3, 1.8), (0, 0, 0), (.7, .1, 1.5), (-.7, .2, 1.5), 0), lv((0, -8, 0), (0, .9, 1.9), (180, -6, 0), (1.5, .6, .8), (-1.5, .7, .8), 0, c=(0, -8, 0)), lv((0, -10, 0), (0, 1.0, 1.9), (350, -6, 0), (1.7, .5, .5), (-1.7, .6, .5), 0, c=(0, -10, 0)), (.24, .16, .2, .3), "luas"); g = gira.ch["aE"]; g[-1] = (g[-1][0], (360, g[-1][1][1], 0))
        mun = conjura(a, F, "leve4", lv((0, -6, 0), (0, .3, 1.5), (0, -30, 0), (.8, .2, 1.0), (-.8, .3, 1.0), 0), lv((0, 14, 0), (0, .15, 2.7), (0, -50, 0), (.6, .3, 1.8), (-.6, .4, 1.8), 0, lead="D", comp=.66), lv((0, 15, 0), (0, .15, 2.8), (0, -50, 0), (.65, .25, 1.8), (-.65, .35, 1.8), 0, lead="D", comp=.66), (.2, .1, .14, .32), "mundo")
        pes = conjura(a, F, "pesado", lv((0, 14, 0), (0, -.5, 1.8), (0, 0, 0), (1.0, -.7, 1.3), (-1.0, -.6, 1.3), 0, cima=-.5), lv((0, -16, 0), (0, 1.7, 1.7), (180, -4, 0), (1.45, 1.35, .5), (-1.45, 1.4, .5), 0, cima=.35, pe=(-.3, .2, .55, 6, 30), pd=(.3, -.25, .35, 10, 50), c=(0, -20, 0)), lv((0, -12, 0), (0, 1.8, 1.8), (360, -4, 0), (1.7, .9, .5), (-1.7, 1.0, .5), 0, cima=.55, pe=(-.3, .25, .75, 6, 35), pd=(.3, -.3, .5, 10, 55), c=(0, -14, 0)), (.5, .3, .5, .5), "ceu"); g = pes.ch["aE"]; g[-1] = (g[-1][0], (360, g[-1][1][1], 0)); cont = pag("contra", 1); cont.ch["p"][0] = (0, tuple(F["defesa"]["p"])); return [pag("leve1", 1), pag("leve2", -1), gira, mun, pes, cont]
    return dict(proprio=livro_clipes, peso=1, guarda=G, descanso=D, abre=0, quadril=(-1.5, -1.4, .3), magias=magias, andar=dict(p=(0, 2, 0), mE=(-.1, -.38, 1.55), aE=(0, -10, 0), hD=(1.45, -1.05, .2), hE=(-.95, -.72, 1.25), fE=1, solta=dict(D=1)), correr=dict(p=(0, 9, 0), mE=(-1.2, .3, 1.9), aE=(0, -8, 0), hD=(1.35, -.6, .35), hE=(-1.35, -.6, .35), fE=1, _capa=0, solta=dict(D=1, E=1)),
        defesa=lv((0, 2, 0), (0, .05, 1.95), (0, -80, 0), (1.0, .2, 1.5), (-1.0, .3, 1.5), 0, cima=-.3, larg=.6), coldre={"E": ("LowerTorso", (-1.3, -.3, 0), ry(90.) @ rx(90.))},
        inspecionar=[(.5, lv((0, 6, 0), (0, -.2, 1.85), (0, -4, 0), (.95, .95, 1.25), (-1.1, -.3, 1.3), 0, c=(0, 16, 0))), (.95, lv((0, 4, 0), (0, -.25, 1.85), (0, -4, 0), (-.2, 1.2, 1.4), (-1.1, -.3, 1.3), 0, c=(-10, 14, 0))), (1.22, lv((0, 3, 0), (0, -.1, 1.9), (6, -4, 0), (1.2, 1.1, 1.1), (-1.1, -.1, 1.3), 0, c=(0, 10, 3))), (1.6, lv((0, 2, 0), (0, .1, 1.85), (20, -4, 0), (1.3, .25, 1.2), (-1.1, .2, 1.3), 0, c=(0, 6, 6))), (2.3, lv((0, -2, 0), (0, .4, 1.8), (-20, 0, 0), (1.15, .3, 1.3), (-1.15, .3, 1.3), 0, c=(0, -6, -6)))])
# ============================================================ 17 manoplas e 18 garras: as maos sao a arma
pu = lambda p, D, E_, **k: une(pose(p, **{kk: v for kk, v in k.items() if kk in ("lead", "larg", "comp", "cima", "frente")}), dict(hD=D, hE=E_), **{kk: v for kk, v in k.items() if kk not in ("lead", "larg", "comp", "cima", "frente")})
def soco(p1, d1, e1, p2, d2, e2, p3, d3, e3, **k):
    op = {kk: k.pop(kk) for kk in ("c1", "c2", "c3") if kk in k}; f = lambda p, d, e, c: dict(p=p, hD=d, hE=e, **c); return GO.g(f(p1, d1, e1, op.get("c1", {})), f(p2, d2, e2, op.get("c2", {})), f(p3, d3, e3, op.get("c3", {})), **k)
SOCOS = {
    "jab": soco((-26, 2, 0), (1.05, .1, .7), (-.95, .25, .8), (38, 8, 0), (.95, .25, .75), (-.55, .5, 1.85), (40, 9, 0), (.95, .25, .75), (-.55, .48, 1.85), pe="E", leve=True),
    "direto": soco((44, 2, 2), (1.35, .15, .1), (-.6, .25, 1.1), (-42, 13, 0), (.6, .45, 1.88), (-1.0, .2, .55), (-46, 15, 0), (.55, .42, 1.86), (-1.05, .15, .45), pe="D", fundo=.2),
    "cruzado": soco((52, 4, 6), (1.75, .1, .2), (-.6, .3, 1.1), (-10, 12, 2), (1.1, .35, 1.5), (-.95, .2, .8), (-56, 13, -4), (-.1, .3, 1.55), (-1.15, .1, .35), pe="D"),
    "gancho_e": soco((-50, 4, -6), (.7, .3, 1.1), (-1.75, .0, .2), (10, 10, -2), (.95, .25, .8), (-1.1, .35, 1.5), (54, 11, 4), (1.15, .1, .35), (.1, .3, 1.5), pe="E"),
    "uppercut": soco((36, 26, 6), (1.3, -1.15, .5), (-.6, .3, 1.1), (-18, 2, -3), (.55, .55, 1.45), (-1.1, .1, .6), (-34, -14, -6), (.45, 1.45, .85), (-1.3, -.1, .3), pe="D"),
    "martelo": soco((0, -20, 0), (.45, 1.6, .25), (-.45, 1.6, .25), (0, 42, 0), (.4, -.3, 1.6), (-.4, -.3, 1.6), (0, 48, 0), (.4, -.5, 1.5), (-.4, -.5, 1.5), pe="D", racha=True, chao=True, c1=dict(cD=25, cE=25), fundo=.15),
    "palmas": soco((0, -8, 0), (1.85, .5, .2), (-1.85, .5, .2), (0, 12, 0), (.5, .3, 1.6), (-.5, .3, 1.6), (0, 14, 0), (.45, .3, 1.58), (-.45, .3, 1.58), pe="D"),
    "patada_d": soco((46, -8, 8), (1.5, 1.15, .1), (-.6, .2, 1.1), (-8, 18, 4), (.75, .3, 1.55), (-1.0, .1, .7), (-52, 24, 6), (-.25, -.75, 1.3), (-1.2, .0, .2), pe="D"),
    "patada_e": soco((-46, -8, -8), (.6, .2, 1.1), (-1.5, 1.15, .1), (8, 18, -4), (1.0, .1, .7), (-.75, .3, 1.55), (52, 24, -6), (1.2, .0, .2), (.25, -.75, 1.3), pe="E"),
    "rasga_sobe": soco((40, 26, 6), (1.35, -1.2, .3), (-.8, .1, 1.1), (-10, 4, -2), (.8, .2, 1.5), (-1.1, .1, .6), (-36, -12, -6), (.3, 1.4, .8), (-1.4, .0, .2), pe="D"),
    "cruz": soco((0, -12, 0), (1.5, 1.05, .15), (-1.5, 1.05, .15), (0, 18, 0), (.45, .25, 1.6), (-.45, .25, 1.6), (0, 28, 0), (-.65, -.6, 1.25), (.65, -.75, 1.0), pe="D"),
    "abre": soco((0, 14, 0), (-.55, .0, 1.25), (.55, .15, 1.05), (0, 2, 0), (.9, .3, 1.6), (-.9, .3, 1.6), (0, -10, 0), (1.8, .5, .3), (-1.8, .5, .3), pe="E"),
    "giro": soco((56, 4, 3), (1.6, .2, .4), (-.8, .0, 1.1), (-6, 9, 0), (1.0, .2, 1.5), (-1.7, .2, .5), (-56, 9, -2), (.1, .1, 1.5), (-1.75, .2, -.3), pe="D", volta=True),
    "bote": soco((0, 20, 0), (1.1, -.3, .5), (-1.1, -.3, .5), (0, 26, 0), (.6, .3, 1.75), (-.6, .3, 1.75), (0, 34, 0), (.5, -.35, 1.6), (-.5, -.35, 1.6), pe="D", pulo=.9, fundo=.45),
    "mergulho": soco((0, -14, 0), (1.9, .8, -.2), (-1.9, .8, -.2), (0, 36, 0), (.6, -.1, 1.65), (-.6, -.1, 1.65), (0, 46, 0), (.2, -.7, 1.3), (-.2, -.7, 1.3), pe="D", pulo=1.7, chao=True),
}
def mao_clipes(a, F):
    """Manoplas e garras: vestidas nas maos, aparecem quando o heroi fecha os punhos."""
    G, D = F["guarda"], F["descanso"]; r = []; k = .8 + .1 * F["peso"]; pecas = list(a.malha); e = F["equipar"]; c = quadros(a, "equipar", [(0, NEUTRO)] + [(t * k, x) for t, x in e] + [((e[-1][0] + .34) * k, G)], [("Pegou", F["surge"] * k), ("Impacto", e[F.get("bate", 0)][0] * k)])
    for i, n in enumerate(sorted(pecas, key=lambda x: ("Hand" in x, x))): t0 = F["surge"] * k + .03 * i; c.some(n, -1, t0); c.peca(n, 0, (0, .9, 0), (0, 200, 0)); c.peca(n, t0, (0, .9, 0), (0, 200, 0)); c.peca(n, t0 + .16, (0, 0, 0), (0, 0, 0)); c.peca(n, 99, (0, 0, 0), (0, 0, 0))
    for n in pecas: c.pc[n] = [(min(t, c.dur), v) for t, v in c.pc[n]]
    r.append(c); r.append(inverte(c, "guardar", .92)); r += [respira(a, "descanso", D, 3.1 + .1 * F["peso"], .05), respira(a, "guarda", G, F.get("pulso", 1.1), F.get("quica", .1), F.get("extra_guarda")), anda(a, "andar", F["andar"], "andar", F.get("balanca", 1.2), F["peso"]), anda(a, "correr", F["correr"], "correr", F.get("balanca", 1), F["peso"])] + salto(a, F["correr"], F["peso"]); ini = None
    for i, n in enumerate(F["combo"]): x = SOCOS[n] if isinstance(n, str) else n; c = golpe(a, f"leve{i + 1}", x, F, G, F["peso"], ini, F.get("ritmo", 1)); ini = c.passa; r.append(c)
    x = F["pesado"]; r.append(golpe(a, "pesado", SOCOS[x] if isinstance(x, str) else x, F, G, F["peso"], None, 1, pesado=True)); r += [respira(a, "defesa", F["defesa"], 1.2, .04), bloqueio(a, F, F["defesa"]), golpe(a, "contra", com(SOCOS[F["contra"]], fundo=.3), F, G, max(1, F["peso"] - .5), F["defesa"], .9), inspecionar(a, F, F["inspecionar"])]; return r
def inverte(c, nome, ritmo=1.):
    """O mesmo movimento de tras para a frente."""
    d = Clipe(c.a, nome, c.dur * ritmo, False, **c.op); d.ch = {k: [(round((c.dur - t) * ritmo, 4), v) for t, v in reversed(x)] for k, x in c.ch.items()}; d.pc = {k: [(round((c.dur - t) * ritmo, 4), v) for t, v in reversed(x)] for k, x in c.pc.items()}; d.sumiu = [(p, (c.dur - b) * ritmo, 99 if a_ < 0 else (c.dur - a_) * ritmo) for p, a_, b in c.sumiu]; d.ev = [({"Pegou": "Guardou"}.get(n, n), (c.dur - t) * ritmo) for n, t in c.ev if n != "Impacto"]
    d.agarra = [(m, p_, [((c.dur - t) * ritmo, v) for t, v in reversed(pk)], [((c.dur - t) * ritmo, v) for t, v in reversed(wk)]) for m, p_, pk, wk in getattr(c, "agarra", [])]
    if getattr(c, "depois", None): d.depois = c.depois
    return d
@ficha("PunhosVulcao")
def _(a):
    G = pu((24, 12, 0), (.95, .1, .95), (-.7, .2, 1.3), larg=.85, comp=.5, cima=-.5); bt = lambda d: pu((0, 10, 0), (d, -.1, 1.45), (-d, -.1, 1.45), larg=.75, cima=-.3)
    return dict(proprio=mao_clipes, peso=4, larg=.85, guarda=G, pulso=1.7, quica=.07, descanso=pu((0, 8, 0), (1.65, -1.2, .35), (-1.65, -1.2, .35), larg=.68, comp=.15, cima=-.16), andar=dict(p=(0, 9, 0), hD=(1.65, -1.1, .3), hE=(-1.65, -1.1, .3), solta=dict(D=.8, E=.8)), correr=dict(p=(0, 16, 0), hD=(1.5, -.75, .4), hE=(-1.5, -.75, .4), solta=dict(D=1, E=1)), balanca=1.5,
        defesa=pu((0, 10, 0), (.52, .35, 1.25), (-.52, .35, 1.25), larg=.85, cima=-.6, comp=.35, cD=-10, cE=-10), combo=["direto", "cruzado", "martelo"], pesado=com(SOCOS["martelo"], pulo=1.3), contra="uppercut", surge=.16, bate=1, equipar=[(.22, pu((0, 4, 0), (1.5, .1, .9), (-1.5, .1, .9))), (.36, bt(.36)), (.46, bt(.75)), (.58, bt(.36))],
        inspecionar=[(.5, pu((0, 4, 0), (.45, .1, 1.4, 0, 0, 0), (-1.5, -.9, .5), c=(6, 12, 0))), (1.0, pu((0, 2, 0), (.45, .3, 1.4, 0, 80, 0), (-1.5, -.9, .5), c=(6, 6, 0))), (1.6, pu((0, 2, 0), (1.4, -.8, .6), (-.45, .3, 1.4, 0, -80, 0), c=(-6, 6, 0))), (2.0, bt(.9)), (2.14, bt(.36)), (2.4, pu((0, -6, 0), (1.2, .2, 1.0), (-1.2, .2, 1.0), c=(0, -8, 0)))])
@ficha("PatasNemeia")
def _(a):
    G = pu((20, 20, 0), (1.1, -.1, 1.15), (-.9, .05, 1.35), larg=.8, comp=.6, cima=-.62); return dict(proprio=mao_clipes, peso=3, larg=.8, guarda=G, pulso=1.5, quica=.09, descanso=pu((0, 12, 0), (1.5, -1.1, .55), (-1.5, -1.1, .55), larg=.6, comp=.24, cima=-.24), andar=dict(p=(0, 15, 0), hD=(1.4, -1.0, .6), hE=(-1.4, -1.0, .6), solta=dict(D=1, E=1)), correr=dict(p=(0, 28, 0), q=(0, -.08, 0, 0, 10, 0), hD=(1.2, -.9, .8), hE=(-1.2, -.9, .8), solta=dict(D=1.2, E=1.2)),
        defesa=pu((0, 16, 0), (.5, .3, 1.35), (-.5, .15, 1.15), larg=.8, cima=-.7), combo=["patada_d", "patada_e", "palmas", "bote"], pesado=com(SOCOS["bote"], pulo=1.5, racha=True), contra="patada_d", surge=.14, bate=2, equipar=[(.2, pu((0, 16, 0), (.6, .1, 1.3), (-.6, .1, 1.3))), (.4, pu((0, -18, 0), (1.7, .9, .3), (-1.7, .9, .3), c=(0, -22, 0), larg=.7)), (.66, pu((0, 24, 0), (1.0, -.5, 1.4), (-1.0, -.5, 1.4), larg=.85, cima=-.65, c=(0, 0, 0)))],
        inspecionar=[(.5, pu((0, 6, 0), (.5, .2, 1.4, 0, 90, 0), (-1.4, -.9, .6), c=(6, 10, 0))), (.95, pu((0, 4, 0), (.5, .55, 1.25, 0, 30, 0), (-1.4, -.9, .6), c=(8, 14, 8))), (1.3, pu((0, 4, 0), (.55, .75, 1.15, 0, 30, 0), (-1.4, -.9, .6), c=(8, 6, 4))), (1.6, pu((0, 4, 0), (.5, .55, 1.25, 0, 30, 0), (-1.4, -.9, .6), c=(8, 14, 8))), (2.2, pu((0, -14, 0), (1.6, .5, .7), (-1.6, .5, .7), c=(0, -18, 0))), (2.6, pu((0, 10, 0), (1.3, -.6, .9), (-1.3, -.6, .9), c=(0, 2, 0)))])
@ficha("GarrasTigre")
def _(a):
    G = pu((34, 8, 0), (.85, -.15, 1.0), (-.6, .4, 1.55), larg=.7, comp=.75, cima=-.6); return dict(proprio=mao_clipes, peso=1.5, larg=.72, guarda=G, pulso=1.6, quica=.05, descanso=pu((0, 0, 0), (1.35, -1.25, .1), (-1.35, -1.25, .1), larg=.4, comp=.1, cima=-.02), andar=dict(p=(0, 2, 0), hD=(1.4, -1.1, .2), hE=(-1.4, -1.1, .2), solta=dict(D=.9, E=.9)), correr=dict(p=(0, 10, 0), hD=(1.5, -.6, -.45), hE=(-1.5, -.6, -.45), solta=dict(D=.12, E=.12)),
        defesa=pu((18, 2, 0), (.5, .55, 1.3), (-.5, -.15, 1.35), larg=.7, comp=.6, cima=-.55), combo=["patada_d", "patada_e", "rasga_sobe", "cruz", "giro"], ritmo=.92, pesado=com(SOCOS["cruz"], pulo=1.3, fundo=.3), contra="rasga_sobe", surge=.12, bate=1, equipar=[(.2, pu((0, 0, 0), (.5, .1, 1.1), (-.5, .1, 1.1), larg=.42)), (.34, pu((0, -4, 0), (1.55, .3, .8), (-1.55, .3, .8), larg=.5)), (.5, pu((0, 6, 0), (-.3, .1, 1.3), (.3, .2, 1.1), larg=.6, cima=-.4))],
        inspecionar=[(.5, pu((0, 2, 0), (.5, .35, 1.35, 0, 80, 0), (-1.3, -1.0, .4), c=(6, 6, 0))), (1.0, pu((0, 0, 0), (.3, .45, 1.35, 0, 20, 0), (-.5, .35, 1.3), c=(0, 2, 0))), (1.4, pu((0, 0, 0), (.95, .35, 1.3, 0, 20, 0), (-.9, .4, 1.3), c=(0, 2, 0))), (2.0, pu((0, 12, 0), (.25, .2, 1.45), (-.4, .2, 1.4), larg=.4, comp=.1, c=(0, 20, 0))), (2.5, pu((0, 2, 0), (1.2, -.6, .7), (-1.2, -.6, .7), larg=.4, c=(0, 2, 0)))])
@ficha("GarrasMorcego")
def _(a):
    G = pu((0, 26, 0), (.55, .35, 1.05), (-.55, .2, 1.2), larg=.62, comp=.5, cima=-.72, cD=40, cE=40); return dict(proprio=mao_clipes, peso=1, larg=.66, guarda=G, pulso=1.0, quica=.08, descanso=pu((0, 10, 0), (.5, .15, 1.0), (-.5, .0, 1.15), larg=.36, comp=.12, cima=-.12, cD=25, cE=25), andar=dict(p=(0, 12, 0), hD=(.6, .05, 1.0), hE=(-.6, -.1, 1.1), solta=dict(D=.12, E=.12)), correr=dict(p=(0, 24, 0), hD=(1.75, .2, -.5), hE=(-1.75, .2, -.5), solta=dict(D=.1, E=.1)),
        defesa=pu((0, 18, 0), (-.3, .5, 1.15), (.3, .3, 1.3), larg=.6, cima=-.7, cD=45, cE=45), combo=["abre", "cruz", "rasga_sobe", "mergulho"], ritmo=.88, pesado=com(SOCOS["mergulho"], pulo=2.3), contra="abre", surge=.16, bate=1, equipar=[(.22, pu((0, 30, 0), (.4, .1, 1.0), (-.4, .0, 1.2), larg=.5, cima=-.6, c=(0, 30, 0))), (.46, pu((0, -14, 0), (1.9, .9, .0), (-1.9, .9, .0), larg=.6, cima=-.1, c=(0, -16, 0))), (.6, pu((0, -10, 0), (1.9, .7, -.1), (-1.9, .7, -.1), larg=.6, cima=-.1, c=(0, -10, 0)))],
        inspecionar=[(.5, pu((0, 6, 0), (.45, .6, 1.25, 0, 60, 0), (-.5, -.1, 1.1), larg=.36, c=(8, 4, 6))), (1.1, pu((0, 4, 0), (.3, .75, 1.2, 0, 100, 0), (-.5, .0, 1.1), larg=.36, c=(4, -4, -8))), (1.7, pu((10, -8, 0), (1.8, .7, .1), (-.5, .2, 1.1), larg=.4, c=(26, -4, 0))), (2.2, pu((-10, -8, 0), (1.8, .7, .1), (-1.8, .8, .1), larg=.4, c=(-20, -4, 0))), (2.6, pu((0, 8, 0), (.6, .2, 1.1), (-.6, .1, 1.15), larg=.36, c=(0, 4, 0)))])
# ============================================================ 19 chicotes: a corda e simulada a partir da mao
def chicote(c):
    """Corda de verdade: massa, gravidade, arrasto, chao e corpo. Devolve o giro de cada pedaco."""
    a = c.a; u = a.un["D"]; P, A = c.arma["D"]; seg = [n for n in (f"{a.id}Corda1", f"{a.id}Corda2", f"{a.id}Corda3", f"{a.id}Corda4", a.id + "Boca", a.id + "Ponta") if n in a.malha]; J = [R0T_(u, np.array(PECAS_[n]["pv"])) for n in seg]; J.append(R0T_(u, next(np.array(e[0], float) for p_, b_, *e in a.d["e"] if b_ == "RastroPonta"))); J = np.array(J); L = np.linalg.norm(np.diff(J, axis=0), axis=1); d0 = np.diff(J, axis=0) / L[:, None]; n = len(seg); sub = 6; dt = 1 / (FPS * sub); mola = c.op.get("rijo", .05)
    caixas = ["UpperTorso", "LowerTorso", "LeftUpperLeg", "RightUpperLeg", "LeftLowerLeg", "RightLowerLeg", "Head"]
    def roda_(seq, X, V0, guarda_):
        for f0, f1 in seq:
            for s_ in range(sub):
                w = (s_ + 1) / sub; h = P[f0] * (1 - w) + P[f1] * w; Af = A[f0] * (1 - w) + A[f1] * w; base_ = h + Af @ J[0]; V = (X - V0) * .992; V0 = X.copy(); X = X + V + np.array([0, -60 * dt * dt, 0]); X[0] = base_; alvo = base_ + Af @ np.array([0, L[0], 0]); X[1] += (alvo - X[1]) * .16; alvo2 = X[1] + (X[1] - X[0]) / L[0] * L[1]; X[2] += (alvo2 - X[2]) * mola
                for _ in range(10):
                    X[0] = base_
                    for i in range(n): v = X[i + 1] - X[i]; l = np.linalg.norm(v) + 1e-9; e = v * (1 - L[i] / l); p0 = 0 if i == 0 else .5; X[i] += e * p0; X[i + 1] -= e * (1 - p0)
                for nm in caixas:
                    C, M = c.CF[nm][0][f1], c.CF[nm][1][f1]; l = (X[2:] - C) @ M; hh = TAM[nm] / 2 + .22; de = hh - np.abs(l); k = (de > 0).all(1)
                    if k.any(): j = de.argmin(1); ii = np.nonzero(k)[0]; l[ii, j[ii]] += de[ii, j[ii]] * np.where(l[ii, j[ii]] >= 0, 1, -1); X[2:][ii] = l[ii] @ M.T + C
                X[:, 1] = np.maximum(X[:, 1], .16); baixo = X[:, 1] < .2; V0[baixo] += (X - V0)[baixo] * .25
            if guarda_ is not None: guarda_.append(X.copy())
        return X, V0
    X = P[0] + J @ A[0].T; X, V0 = roda_([(0, 0)] * 70, X, X.copy(), None); g = []
    if c.ciclo:
        vol = [(i, i + 1) for i in range(c.N - 1)]; X, V0 = roda_(vol * 2, X, V0, None); g = [X.copy()]; roda_(vol, X, V0, g)
    else: g = [X.copy()]; roda_([(i, i + 1) for i in range(c.N - 1)], X, V0, g)
    X = np.array(g); Q = A @ u.R.T; W = Q.copy(); D_ = A.copy(); R = []
    if c.ciclo: w = macio(np.clip((c.ts - c.dur * .7) / (c.dur * .3), 0, 1))[:, None, None]; X = X + w * (X[:1] - X[-1:])
    for i, nm in enumerate(seg):
        d = norma(X[:, i + 1] - X[:, i]); M = minimo(vz(D_, d0[i]), d); W2 = M @ W; v = np.zeros((c.N, 6)); v[:, 3:] = graus(T(W) @ W2); c.pecas[nm] = v; W = W2; D_ = M @ D_
    c.ponta = X[:, -1]
CH = {
    "estalo": GO.g(GO.P((40, -8, 6), (1.35, 1.3, -.05), (10, 150, 0), o=(-.8, .1, 1.0), co=40), GO.P((-26, 14, 2), (.7, .5, 1.6), (0, 24, 0), o=(-1.45, -.4, .2)), GO.P((-32, 18, 2), (.7, .3, 1.6), (0, 8, 0), o=(-1.5, -.45, .1)), pe="D"),
    "varre": GO.g(GO.P((62, 0, 3), (1.75, .3, .1), (130, 20, 90), o=(-.7, 0, 1.1), co=40), GO.P((-10, 9, 0), (.95, .1, 1.5), (-10, 8, 90), o=(-1.45, -.3, .2), co=20), GO.P((-62, 9, -3), (-.05, -.05, 1.3), (-110, 8, 88), o=(-1.6, -.4, -.3)), pe="D"),
    "volta": GO.g(GO.P((-62, 8, -4), (-.3, -.1, 1.15), (-125, 10, -70), o=(-1.5, -.6, 0)), GO.P((6, 5, -2), (.95, .3, 1.5), (4, 20, -84), o=(-1.35, -.4, .35), co=25), GO.P((54, -3, -6), (1.6, .7, .6), (95, 34, -80), o=(-.9, -.2, .95), co=40), pe="E"),
    "laca": GO.g(GO.P((-20, 4, 0), (.9, .3, 1.5), (-4, 20, 0), o=(-1.1, -.2, .9)), GO.P((46, -12, 6), (1.5, .0, .3), (30, 60, 0), o=(-.5, .2, 1.25), co=30), GO.P((56, -14, 8), (1.55, -.1, .05), (40, 66, 0), o=(-.4, .25, 1.3), co=30), pe="E", fundo=-.1),
    "helice": GO.g(GO.P((16, -6, 4), (1.1, 1.55, .3), (-120, 120, 0), o=(-1.2, .3, .7), co=40), GO.P((-20, 20, 2), (.65, .3, 1.55), (0, -6, 0), o=(-1.5, -.5, .1)), GO.P((-26, 28, 2), (.6, -.2, 1.5), (0, -20, 0), o=(-1.55, -.5, 0)), pe="D", via=GO.P((30, -4, 4), (1.3, 1.5, .1), (60, 130, 0), o=(-1.2, .2, .7)), fundo=.15),
}
@ficha("VinhaCarnivora")
def _(a):
    G = pose((30, 6, 2), (1.35, -.1, .85), (20, 30, 0), (-.85, .1, 1.25), cima=-.36, larg=.7); return dict(lib=CH, peso=2, guarda=G, depois=chicote, op=dict(sem=("Corda", "Boca", "Luz", "Ponta")), op_defesa=dict(sem=("Corda", "Boca", "Luz", "Ponta")), descanso=pose((4, 1, 0), (1.45, -.95, .5), (10, -30, 0), CINTO_E, cima=-.08, larg=.5, comp=.26), andar=dict(p=(2, 1, 0), mD=(1.45, -.85, .5), aD=(10, -16, 0), hE=(-1.45, -1.05, .2), solta=dict(D=.35, E=1)), correr=dict(p=(8, 4, 0), mD=(1.5, -.4, .4), aD=(30, 30, 0), hE=(-1.35, -.6, .35), solta=dict(D=.3, E=1)),
        defesa=pose((20, 3, 0), (.75, .5, 1.35), (-80, 20, 0), (-.95, .0, 1.25), cima=-.46), combo=["estalo", "varre", "laca"], pesado=com(CH["helice"], racha=True), contra="volta", coldre={"D": ("LowerTorso", (1.28, .15, .1), eixo3((.1, -.99, .1), (1, 0, 0)))}, equipar=dict(p=(18, 4, 4), op=dict(sem=("Corda", "Boca", "Luz", "Ponta")), meio=dict(p=(30, 0, 4), mD=(1.5, .8, .5), aD=(30, 90, 0))),
        op_insp=dict(sem=("Corda", "Boca", "Luz", "Ponta")), inspecionar=[(.6, dict(p=(0, 2, 0), mD=(.85, .4, 1.3), aD=(0, 84, 0), hE=(-.9, -.2, 1.1), c=(8, -4, 0))), (1.3, dict(mD=(.85, .5, 1.3), aD=(10, 88, 0), hE=(-.1, .7, 1.4), c=(6, -8, 6))), (1.55, dict(mD=(.95, .4, 1.2), aD=(20, 80, 0), hE=(-1.2, .3, .8), p=(0, -10, 0), c=(0, -10, -6))), (2.3, dict(p=(4, 2, 0), mD=(1.3, -.4, .9), aD=(10, 20, 0), hE=(-1.3, -.7, .5), c=(4, 6, 0)))])
@ficha("EspinhaWyrm")
def _(a):
    G = pose((40, 2, 2), (1.5, .2, .6), (34, 20, 0), (-.7, .25, 1.3), cima=-.25, larg=.56, comp=.58); return dict(lib=CH, peso=1.5, guarda=G, depois=chicote, op=dict(sem=("Corda", "Boca", "Luz", "Ponta")), op_defesa=dict(sem=("Corda", "Boca", "Luz", "Ponta")), descanso=pose((-6, 0, 0), (1.35, -.7, .75), (-10, -10, 0), (-1.1, -.8, -.35), cima=-.04, larg=.42, comp=.24), andar=dict(p=(0, 0, 0), mD=(1.4, -.75, .65), aD=(0, -8, 0), hE=(-1.1, -.8, -.35), solta=dict(D=.35, E=.05)), correr=dict(p=(0, 7, 0), mD=(1.6, -.4, -.3), aD=(160, 0, 0), hE=(-1.35, -.6, .35), solta=dict(D=.15, E=1)),
        defesa=pose((10, 0, 0), (.4, .8, 1.35), (-70, 40, 0), (-1.0, .3, 1.1), cima=-.35), combo=["varre", "volta", "estalo", "helice"], ritmo=.95, pesado=com(CH["estalo"], pulo=1.3, racha=True), contra="laca", coldre={"D": ("LowerTorso", (1.28, .15, .1), eixo3((.1, -.99, .1), (1, 0, 0)))}, equipar=dict(p=(18, 4, 4), op=dict(sem=("Corda", "Boca", "Luz", "Ponta")), meio=dict(p=(-20, 4, 0), mD=(1.0, .2, 1.4), aD=(-30, 20, 0))),
        op_insp=dict(sem=("Corda", "Boca", "Luz", "Ponta")), inspecionar=[(.5, dict(p=(0, 0, 0), mD=(1.0, .7, 1.2), aD=(0, 20, 0), hE=(-1.1, -.6, .2), c=(10, -6, 0))), (1.1, dict(mD=(1.2, .9, 1.0), aD=(60, 20, 0), c=(14, -10, 0))), (1.7, dict(mD=(.7, .8, 1.3), aD=(-40, 20, 0), hE=(-.6, .1, 1.3), c=(-4, -8, 0))), (2.3, dict(mD=(1.2, -.3, 1.0), aD=(0, 0, 0), hE=(-1.1, -.7, -.1), c=(4, 6, 0)))])
# ============================================================ 20 escudos
es = lambda p, m, ang, o, **k: pose(p, m, ang, o, mao="E", solta="D", **k)
def esc(p1, m1, a1, o1, p2, m2, a2, o2, p3, m3, a3, o3, **k): f = lambda p, m, a_, o: dict(p=p, mE=m, aE=a_, hD=o); return GO.g(f(p1, m1, a1, o1), f(p2, m2, a2, o2), f(p3, m3, a3, o3), **k)
ESC = {
    "empurra": esc((-34, 4, 0), (-.9, -.1, .85), (-10, -4, 0), (1.3, -.2, .4), (36, 14, 0), (-.45, .2, 1.75), (0, 6, 0), (1.2, -.2, .3), (38, 15, 0), (-.45, .2, 1.75), (0, 8, 0), (1.25, -.25, .25), pe="E", fundo=.3),
    "canto": esc((-54, 6, -4), (-1.5, .1, .5), (-80, 0, 10), (.7, .1, 1.1), (6, 10, 0), (-.9, .25, 1.55), (-70, 0, 0), (1.1, -.1, .7), (54, 10, 4), (.1, .2, 1.45), (30, 0, 0), (1.5, -.3, .0), pe="E"),
    "sobe": esc((-26, 26, -6), (-.9, -.9, .9), (0, 30, 0), (.9, .0, 1.0), (20, 0, 2), (-.5, .5, 1.5), (0, -40, 0), (1.2, -.2, .5), (34, -14, 5), (-.45, 1.25, 1.0), (0, -70, 0), (1.4, -.4, .2), pe="E"),
    "crava": esc((-10, -12, 0), (-.7, 1.1, .8), (0, -20, 0), (1.0, .8, .9), (6, 30, 0), (-.45, -.55, 1.4), (0, 0, 0), (1.3, -.6, .6), (6, 32, 0), (-.45, -.62, 1.4), (0, 2, 0), (1.35, -.6, .5), pe="E", racha=True, chao=True),
    "giro": esc((-52, 6, -3), (-1.5, .1, .6), (-90, 0, 8), (.7, .1, 1.1), (0, 9, 0), (-1.0, .2, 1.45), (-80, 0, 0), (1.3, .0, .6), (48, 9, 2), (-.1, .2, 1.45), (20, 0, 0), (1.6, -.1, .0), pe="E", volta=True),
    "soco": esc((40, 2, 2), (-.55, .1, 1.35), (0, 0, 0), (1.35, .1, .1), (-38, 12, 0), (-1.0, .1, 1.0), (-20, 0, 0), (.6, .45, 1.85), (-42, 13, 0), (-1.05, .1, .95), (-24, 0, 0), (.55, .42, 1.84), pe="D"),
}
@ficha("EscudoStonehaven")
def _(a):
    G = es((-20, 8, 0), (-.6, .0, 1.3), (-4, 2, 0), (1.15, .0, .9), larg=.8, comp=.55, cima=-.5); return dict(lib=ESC, peso=3.5, larg=.8, guarda=G, descanso=es((0, 2, 0), (-1.45, -.5, .55), (-66, 0, 0), (1.5, -1.25, .2), cima=-.08, larg=.56, comp=.2), andar=dict(p=(0, 3, 0), mE=(-1.45, -.4, .55), aE=(-60, 0, 0), hD=(1.45, -1.05, .2), solta=dict(E=.12, D=1)), correr=dict(p=(-8, 10, 0), mE=(-.95, -.05, 1.1), aE=(-22, 4, 0), hD=(1.35, -.6, .35), solta=dict(E=.1, D=1)),
        defesa=es((-12, 12, 0), (-.28, .15, 1.4), (0, 2, 0), (.55, .0, 1.1), larg=.9, comp=.6, cima=-.85), combo=["empurra", "canto", "crava"], pesado=com(ESC["empurra"], fundo=.75, racha=True), contra="sobe", coldre={"E": ("UpperTorso", (0, .05, .72), ry(180.))}, equipar=dict(p=(-26, 4, -4), com=dict(cE=45), via=dict(mE=(-1.7, .5, .0), aE=(-100, 0, 0)), meio=es((-20, 2, 0), (-1.3, .4, 1.1), (-40, 0, 0), (1.3, -.6, .5))),
        inspecionar=[(.5, es((0, 4, 0), (-.5, .1, 1.35), (-30, 10, 0), (.5, .1, 1.35), c=(-6, 8, 0))), (.75, dict(hD=(.35, .1, 1.1), c=(-6, 10, 0))), (.9, dict(hD=(.55, .2, 1.45))), (1.05, dict(hD=(.35, .1, 1.1))), (1.2, dict(hD=(.55, .2, 1.45))), (1.8, es((0, 0, 0), (-.6, .5, 1.7), (112, 0, 0), (1.1, .3, 1.0), c=(-4, -6, 0))), (2.5, es((0, 0, 0), (-1.0, .0, 1.45), (-24, 0, 0), (1.3, -.7, .5), c=(0, 2, 0)))])
@ficha("EscudoDraconico")
def _(a):
    G = es((-34, 6, 0), (-.5, .1, 1.35), (-6, 0, 6), (1.35, .1, .6), larg=.66, comp=.62, cima=-.42); return dict(lib=ESC, peso=2.5, larg=.68, guarda=G, descanso=es((-8, 0, 0), (-1.2, -.25, .9), (-44, 0, 0), (1.5, -1.25, .2), cima=-.05, larg=.46, comp=.24), andar=dict(p=(-4, 1, 0), mE=(-1.2, -.25, .9), aE=(-40, 0, 0), hD=(1.45, -1.05, .2), solta=dict(E=.14, D=1)), correr=dict(p=(0, 8, 0), mE=(-1.55, -.2, .2), aE=(-80, 0, 0), hD=(1.35, -.6, .35), solta=dict(E=.15, D=1)),
        defesa=es((-30, 8, 0), (-.3, .2, 1.45), (4, 0, 0), (.9, -.1, .9), larg=.78, comp=.66, cima=-.66), combo=["soco", "empurra", "sobe", "giro"], pesado=com(ESC["crava"], pulo=1.3), contra="canto", coldre={"E": ("UpperTorso", (0, .0, .72), ry(180.))}, equipar=dict(p=(-26, 4, -4), com=dict(cE=45), via=dict(mE=(-1.7, .5, .0), aE=(-100, 0, 0)), meio=es((10, 0, 0), (-.6, .7, 1.2), (0, -40, 0), (1.3, -.3, .6))),
        inspecionar=[(.6, es((0, 2, 0), (-.75, .2, 1.8), (95, 0, 0), (.7, .2, 1.1), c=(-4, 4, 0))), (1.2, es((0, 2, 0), (-.75, .3, 1.8), (102, 0, 0), (.15, .45, 1.5), c=(-4, 0, 0))), (1.6, es((0, 2, 0), (-.75, .3, 1.8), (102, 10, 0), (-.2, .3, 1.5), c=(-6, 2, 4))), (2.3, es((0, 0, 0), (-.95, .1, 1.45), (-24, 0, 0), (1.3, -.6, .5), c=(0, 2, 0)))])

# ============================================================ 21 a 25 armaduras: vestir peca por peca com as maos
co = lambda p, D=(1.5, -1.3, .25), E_=(-1.5, -1.3, .25), c=None, **k: une(pu(p, D, E_, **k), **({} if c is None else dict(c=c)))
def armadura_clipes(a, F):
    """Cada peca chega na mao, corre pelo corpo ate o lugar e trava. Despir e o mesmo caminho de volta."""
    V = F["vestir"]; c = quadros(a, "vestir", V["passos"], [("Encaixe", t) for t in V["trava"]] + list(V.get("ev", []))); c.agarra = V.get("agarra", [])
    for n in a.malha:
        suf = n.split("_", 1)[1]; k = V["pecas"][suf]; c.some(n, -1, k[0][0])
        for t, *x in k: c.peca(n, t, *x)
        if k[0][0] > 0: c.peca(n, 0, *k[0][1:])
        if k[-1][0] < c.dur: c.peca(n, c.dur, *k[-1][1:])
    c.depois = V.get("depois"); r = [c, inverte(c, "tirar", .85)]; i = F["inspecionar"]; X = F["exibir"]; c = quadros(a, "inspecionar", [(0, X)] + i["passos"] + [(i["passos"][-1][0] + .5, X)], i.get("ev", [])); c.agarra = i.get("agarra", []); r.append(c); r.append(respira(a, "exibir", X, F.get("folego", 3.4), F.get("sobe", .06), F.get("extra"))); r[0].brilho = F.get("brilho"); return r
O3 = (0, 0, 0)
def nas_maos(c):      # o elmo fica entre as duas palmas ate pousar na cabeca
    n = next(iter(c.a.malha)); w = np.interp(c.ts, *zip(*sorted(c.solto)))[:, None] if hasattr(c, "solto") else 0
    palma = [c.CF[l + "Hand"][0] + vz(c.CF[l + "Hand"][1], np.array([0, -.15, 0])) for l in ("Left", "Right")]; meio = (palma[0] + palma[1]) / 2; C, M = c.CF["Head"]; U = c.Rp @ rx(np.interp(c.ts, *zip(*sorted(c.inclina)))); w = macio(w); R = rv(vr(M @ T(U)) * w) @ U; p = meio * (1 - w) + C * w + vz(U, np.array([0, c.sobe_, 0])) * (1 - w); v = np.zeros((c.N, 6)); v[:, :3] = vz(T(M), p - C); v[:, 3:] = graus(T(M) @ R); c.pecas[n] = v
def elmo(a, F, passos, solto, inclina, sobe_, trava, ev=()):
    F2 = dict(F, vestir=dict(passos=passos, trava=[trava], ev=ev, pecas={"Head": [(0., O3, O3)]}, depois=nas_maos)); r = armadura_clipes(a, F2); r[0].sumiu = []; r[1].sumiu = []; d = r[0].dur
    for c, k in ((r[0], 1.), (r[1], .85)): f = (lambda t: t) if c is r[0] else (lambda t: (d - t) * .85); c.solto = [(f(t), v) for t, v in solto]; c.inclina = [(f(t), v) for t, v in inclina]; c.sobe_ = sobe_; c.pc = {}
    return r
@ficha("ElmoGladiador")
def _(a):
    X = co((-8, -3, 0), (-.42, -.12, 1.12), (.38, .1, .98), c=(-4, -4, 0), larg=.62, comp=.2, cima=-.06, cD=-14, cE=-14)
    def cl(a, F): return elmo(a, F, [(0, co((0, 12, 0), (.95, -.45, 1.45), (-.95, -.45, 1.45), c=(0, 26, 0), larg=.5, comp=.3)), (.3, co((0, 10, 0), (.95, -.35, 1.45), (-.95, -.35, 1.45), c=(0, 24, 0), larg=.5, comp=.3)), (.66, co((0, -6, 0), (1.05, 2.0, .55), (-1.05, 2.0, .55), c=(0, -14, 0), larg=.55, comp=.3, cD=25, cE=25)), (.9, co((0, 4, 0), (1.0, 1.25, .2), (-1.0, 1.25, .2), c=(0, 6, 0), larg=.6, comp=.3, cima=-.3, cD=25, cE=25)), (1.02, co((0, 6, 0), (1.0, 1.2, .2), (-1.0, 1.2, .2), c=(0, 12, 0), larg=.6, comp=.3, cima=-.34, cD=25, cE=25)), (1.3, co((0, -6, 0), (1.5, .2, .9), (-1.5, .2, .9), c=(0, -12, 0), larg=.62, comp=.3)), (1.75, X)], [(0, 0), (.8, 0), (.92, 1), (1.75, 1)], [(0, -14), (.4, -8), (.7, 14), (.92, 0), (1.75, 0)], .1, .92, [("Brilho", 1.3)])
    return dict(proprio=cl, peso=1, guarda=X, descanso=X, exibir=X, sobe=.05, inspecionar=dict(passos=[(.45, co((0, -2, 0), (.62, 1.15, 1.0), (.38, -.1, 1.0), c=(0, 4, 0), larg=.62, comp=.2)), (.95, co((6, -2, 0), (.62, 1.15, 1.0), (.38, -.1, 1.0), c=(52, 0, 0), larg=.62, comp=.2)), (1.55, co((-6, -2, 0), (.62, 1.15, 1.0), (.38, -.1, 1.0), c=(-52, 0, 0), larg=.62, comp=.2)), (2.05, co((0, -8, 0), (1.0, 1.25, .1), (-1.0, 1.25, .1), c=(0, -12, 0), larg=.62, comp=.2)), (2.3, co((0, 4, 0), (1.0, 1.2, .1), (-1.0, 1.2, .1), c=(0, 12, 0), larg=.62, comp=.2))], ev=[("Toque", .45), ("Encaixe", 2.3)]))
@ficha("KabutoOni")
def _(a):
    X = co((0, 8, 0), (1.35, -.95, .15), (-1.35, -.95, .15), c=(0, 12, 0), larg=.78, comp=.1, cima=-.22, cD=55, cE=55)
    def cl(a, F): return elmo(a, F, [(0, co((0, 18, 0), (1.05, -.75, 1.35), (-1.05, -.75, 1.35), c=(0, 34, 0), larg=.7, comp=.35, cima=-.6)), (.4, co((0, 16, 0), (1.05, -.7, 1.35), (-1.05, -.7, 1.35), c=(0, 34, 0), larg=.7, comp=.35, cima=-.6)), (.8, co((0, -4, 0), (1.2, 1.95, .5), (-1.2, 1.95, .5), c=(0, -6, 0), larg=.72, comp=.3, cima=-.3, cD=25, cE=25)), (1.1, co((0, 8, 0), (1.15, 1.25, .2), (-1.15, 1.25, .2), c=(0, 14, 0), larg=.76, comp=.25, cima=-.4, cD=25, cE=25)), (1.4, co((0, 4, 0), (.45, .75, 1.0), (-.45, .75, 1.0), c=(0, -6, 0), larg=.76, comp=.2, cima=-.3)), (1.6, co((0, 4, 0), (.75, .6, 1.1), (-.75, .6, 1.1), c=(0, -4, 0), larg=.76, comp=.2, cima=-.3)), (2.1, X)], [(0, 0), (.98, 0), (1.1, 1), (2.1, 1)], [(0, -20), (.5, -14), (.85, 14), (1.1, 0), (2.1, 0)], .15, 1.1, [("Laco", 1.6), ("Brilho", 1.9)])
    return dict(proprio=cl, peso=2, guarda=X, descanso=X, exibir=X, sobe=.08, folego=2.8, inspecionar=dict(passos=[(.5, co((0, 2, 0), (.6, 1.05, 1.05), (-1.35, -.95, .15), c=(0, -4, 0), larg=.78, cE=55)), (.95, co((0, 2, 0), (.6, 1.45, .9), (-1.35, -.95, .15), c=(0, -14, 0), larg=.78, cE=55)), (1.35, co((0, 24, 0), (1.2, -.7, .9), (-1.2, -.7, .9), c=(-26, 16, 8), larg=.85, cima=-.6)), (1.75, co((0, 24, 0), (1.2, -.7, .9), (-1.2, -.7, .9), c=(26, 16, -8), larg=.85, cima=-.6)), (2.1, co((0, -10, 0), (1.75, .1, .6), (-1.75, .1, .6), c=(0, -16, 0), larg=.85, cima=-.3))], ev=[("Toque", .5), ("Sopro", 2.05)]))
@ficha("PeitoralBronze")
def _(a):
    X = co((0, -6, 0), (1.3, -.85, .1), (-1.3, -.85, .1), c=(0, -5, 0), larg=.66, comp=.15, cima=-.08, cD=60, cE=60); seg = co((0, 6, 0), (1.15, .1, 1.75), (-1.15, .1, 1.75), c=(0, 16, 0), larg=.55, comp=.35)
    V = dict(passos=[(0, seg), (.3, co((0, 2, 0), (1.15, .15, 1.75), (-1.15, .15, 1.75), c=(0, 12, 0), larg=.55, comp=.35)), (.5, co((0, -4, 0), (1.15, .1, .85), (-1.15, .1, .85), c=(0, 4, 0), larg=.6, comp=.3)), (.78, co((0, 8, 0), (.95, -1.15, .75), (-.95, -1.15, .75), c=(0, 22, 0), larg=.6, comp=.3)), (.95, co((0, 2, 0), (1.15, -1.1, .55), (-1.15, -1.1, .55), c=(0, 16, 0), larg=.6, comp=.3)), (1.2, co((16, 0, 0), (-1.0, 1.05, 1.0), (-1.4, -1.0, .4), c=(-26, 6, 0), larg=.6, comp=.3)), (1.32, co((18, 2, 0), (-1.05, .85, .75), (-1.4, -1.0, .4), c=(-26, 8, 0), larg=.6, comp=.3)), (1.56, co((-16, 0, 0), (1.4, -1.0, .4), (1.0, 1.05, 1.0), c=(26, 6, 0), larg=.6, comp=.3)), (1.68, co((-18, 2, 0), (1.4, -1.0, .4), (1.05, .85, .75), c=(26, 8, 0), larg=.6, comp=.3)), (2.15, X)], trava=[.5, .95, 1.32, 1.68],
        pecas={"UpperTorso": [(0., (0, -.15, -1.3), (-14, 0, 0)), (.3, (0, -.1, -1.3), (-4, 0, 0)), (.5, O3, O3)], "LowerTorso": [(.62, (0, -.25, -.7), (10, 0, 0)), (.78, (0, -.2, -.3), O3), (.95, O3, O3)], "LeftUpperArm": [(1.02, (.3, .5, -.9), (-20, 0, 20)), (1.2, (0, .4, -.3), (0, 0, 10)), (1.32, O3, O3)], "RightUpperArm": [(1.38, (-.3, .5, -.9), (-20, 0, -20)), (1.56, (0, .4, -.3), (0, 0, -10)), (1.68, O3, O3)]}, ev=[("Brilho", 1.9)])
    return dict(proprio=armadura_clipes, peso=3, guarda=X, descanso=X, exibir=X, vestir=V, sobe=.07, inspecionar=dict(passos=[(.4, co((14, -4, 0), (.95, .0, 1.5), (-1.3, -.85, .1), larg=.66, cE=60)), (.55, co((-6, -2, 0), (-.15, .15, .95), (-1.3, -.85, .1), larg=.66, cE=60)), (.72, co((8, -3, 0), (.5, .1, 1.35), (-1.3, -.85, .1), larg=.66, cE=60)), (.86, co((-6, -2, 0), (-.15, .15, .95), (-1.3, -.85, .1), larg=.66, cE=60)), (1.4, co((0, 2, 8), (1.45, -.9, .4), (-1.45, -.9, .4), c=(40, 10, 0), larg=.66)), (1.9, co((0, 2, -8), (1.45, -.9, .4), (-1.45, -.9, .4), c=(-40, 10, 0), larg=.66)), (2.3, co((0, -12, 0), (1.6, -.3, .3), (-1.6, -.3, .3), c=(0, -12, 0), larg=.7))], ev=[("Batida", .55), ("Batida", .86)]))
@ficha("DouOni")
def _(a):
    X = co((0, 4, 0), (1.55, -.75, .55), (-1.55, -.75, .55), c=(0, 8, 0), larg=.85, comp=.1, cima=-.3, cD=35, cE=35); alto = co((0, -6, 0), (1.0, 1.9, .5), (-1.0, 1.9, .5), c=(0, -12, 0), larg=.7, comp=.2, cima=-.15, cD=25, cE=25)
    V = dict(passos=[(0, co((0, 14, 0), (1.0, -.7, 1.45), (-1.0, -.7, 1.45), c=(0, 26, 0), larg=.7, cima=-.5)), (.42, alto), (.58, alto), (.8, co((0, 6, 0), (1.25, .25, .8), (-1.25, .25, .8), c=(0, 10, 0), larg=.8, cima=-.5)), (1.05, co((0, 10, 0), (.55, -1.05, 1.0), (-.55, -1.05, 1.0), c=(0, 24, 0), larg=.8, cima=-.45)), (1.22, co((0, 2, 0), (1.25, -1.0, .85), (-1.25, -1.0, .85), c=(0, 14, 0), larg=.8, cima=-.4)), (1.5, co((0, -10, 0), (1.5, .9, .3), (-1.5, .9, .3), c=(0, -14, 0), larg=.85, cima=-.3)), (1.64, co((0, 10, 0), (1.35, .0, .9), (-1.35, .0, .9), c=(0, 12, 0), larg=.9, cima=-.55)), (2.15, X)], trava=[.8, 1.22, 1.64],
        pecas={"UpperTorso": [(0., (0, -.9, -1.35), (-30, 0, 0)), (.42, (0, 2.1, -.5), (-8, 0, 0)), (.58, (0, 2.15, -.35), O3), (.8, O3, O3)], "LowerTorso": [(.9, (0, .1, -.8), (-12, 0, 0)), (1.05, (0, 0, -.25), O3), (1.22, O3, O3)], "LeftUpperArm": [(1.36, (-.9, 1.3, 0), (0, 0, -40)), (1.5, (-.35, .6, 0), (0, 0, -18)), (1.64, O3, O3)], "RightUpperArm": [(1.36, (.9, 1.3, 0), (0, 0, 40)), (1.5, (.35, .6, 0), (0, 0, 18)), (1.64, O3, O3)]}, ev=[("Brilho", 1.66)])
    return dict(proprio=armadura_clipes, peso=4, guarda=X, descanso=X, exibir=X, vestir=V, sobe=.1, folego=2.9, inspecionar=dict(passos=[(.45, co((18, 2, 0), (-1.05, .8, .95), (-1.5, -.9, .4), c=(-34, 10, 0), larg=.85)), (.95, co((-18, 2, 0), (1.5, -.9, .4), (1.05, .8, .95), c=(34, 10, 0), larg=.85)), (1.4, co((0, 20, 0), (1.3, -.5, 1.0), (-1.3, -.5, 1.0), c=(0, 22, 0), larg=.95, cima=-.75)), (1.75, co((0, -16, 0), (1.7, .5, .5), (-1.7, .5, .5), c=(0, -20, 0), larg=.95, cima=-.4)), (2.2, co((0, -14, 0), (1.72, .55, .5), (-1.72, .55, .5), c=(0, -18, 0), larg=.95, cima=-.42))], ev=[("Toque", .45), ("Toque", .95), ("Sopro", 1.72)]))
perna_ = lambda d, t0, t1, t2, alto_=-1.1: [(t0, (0, alto_, 0), (0, 0, 0)), (t1, (0, alto_ * .96, 0), (0, 0, 0)), (t2, O3, O3)]
@ficha("CalcasArenario")
def _(a):
    X = co((-10, -2, 2), (1.2, -1.1, .3), (-1.5, -1.2, .3), c=(8, 0, 0), larg=.5, comp=.16, cima=-.08, frente=0, cD=50); dobra = co((0, 62, 0), (.95, -.75, 1.1), (-.95, -.75, 1.1), c=(0, 50, 0), larg=.5, comp=.12, cima=-.75, frente=-.35)
    V = dict(passos=[(0, co((0, 30, 0), (1.0, -1.0, 1.1), (-1.0, -1.0, 1.1), c=(0, 40, 0), larg=.5, comp=.12, cima=-.4)), (.3, dobra), (.42, dobra), (.78, co((0, 4, 0), (1.05, -1.1, .85), (-1.05, -1.1, .85), c=(0, 18, 0), larg=.5, comp=.14, cima=-.15)), (.86, co((0, -3, 0), (1.05, -1.0, .85), (-1.05, -1.0, .85), c=(0, 10, 0), larg=.5, comp=.14, cima=.02)), (1.12, co((0, 10, 0), (.25, -1.1, 1.1), (-.25, -1.1, 1.1), c=(0, 28, 0), larg=.5, comp=.14, cima=-.2)), (1.28, co((0, 6, 0), (.85, -1.05, 1.0), (-.25, -1.1, 1.1), c=(0, 24, 0), larg=.5, comp=.14, cima=-.2)), (1.75, X)], trava=[.86, 1.28],
        pecas={"LowerTorso": [(.3, (0, -1.5, -.2), O3), (.42, (0, -1.45, -.2), O3), (.84, O3, O3)], "LeftUpperLeg": perna_(-1, .3, .42, .82), "RightUpperLeg": perna_(1, .3, .42, .82)}, ev=[("Laco", 1.28), ("Brilho", 1.5)])
    chuta = lambda l: co((l * 10, 4, 0), (1.5, -.4, .6) if l > 0 else (1.3, -.2, 1.0), (-1.3, -.2, 1.0) if l > 0 else (-1.5, -.4, .6), c=(0, 16, 0), larg=.45, comp=.1, cima=-.1, **({"pd": (.45, .55, 1.15, 0, 12)} if l > 0 else {"pe": (-.45, .55, 1.15, 0, 12)}))
    return dict(proprio=armadura_clipes, peso=1.5, guarda=X, descanso=X, exibir=X, vestir=V, inspecionar=dict(passos=[(.45, chuta(1)), (.6, chuta(1)), (1.0, une(chuta(-1))), (1.15, une(chuta(-1))), (1.6, co((24, 8, 0), (1.3, -1.1, .5), (-1.3, -1.1, .5), c=(30, 36, 0), larg=.55, comp=.2)), (2.1, co((-24, 8, 0), (1.3, -1.1, .5), (-1.3, -1.1, .5), c=(-30, 36, 0), larg=.55, comp=.2))], agarra=[("E", "RightUpperLeg", [(0, (0, .1, -.75))], [(0, 0), (.2, 0), (.45, 1), (.6, 1), (.8, 0), (2.6, 0)]), ("D", "LeftUpperLeg", [(0, (0, .1, -.75))], [(0, 0), (.75, 0), (1.0, 1), (1.15, 1), (1.4, 0), (2.6, 0)])], ev=[("Batida", .45), ("Batida", 1.0)]))
@ficha("HakamaOni")
def _(a):
    X = co((0, 6, 0), (1.35, -1.05, .75), (-1.35, -1.05, .75), c=(0, 4, 0), larg=.95, comp=.05, cima=-.5, cD=30, cE=30); dobra = co((0, 56, 0), (1.05, -.8, 1.0), (-1.05, -.8, 1.0), c=(0, 46, 0), larg=.6, comp=.1, cima=-.85, frente=-.3)
    V = dict(passos=[(0, co((0, 30, 0), (1.0, -1.0, 1.1), (-1.0, -1.0, 1.1), c=(0, 40, 0), larg=.6, comp=.1, cima=-.5)), (.34, dobra), (.48, dobra), (.9, co((0, 0, 0), (1.05, -1.05, .85), (-1.05, -1.05, .85), c=(0, 14, 0), larg=.6, comp=.1, cima=-.05)), (1.15, co((0, 10, 0), (-.25, -1.1, 1.1), (.25, -1.15, 1.15), c=(0, 28, 0), larg=.65, comp=.1, cima=-.25)), (1.3, co((0, 2, 0), (1.35, -.9, .9), (-1.35, -.9, .9), c=(0, 18, 0), larg=.65, comp=.1, cima=-.2)), (1.6, co((0, 10, -12), (1.3, -1.0, .8), (-1.3, -1.0, .8), c=(0, 0, 0), larg=.95, comp=.05, cima=-.35, pd=(1.25, 0, .95, 30, 8))), (1.82, X), (2.2, X)], trava=[.9, 1.3], pecas={"LowerTorso": [(.34, (0, -1.5, -.2), O3), (.48, (0, -1.45, -.2), O3), (.88, O3, O3)], "LeftUpperLeg": perna_(-1, .34, .48, .86), "RightUpperLeg": perna_(1, .34, .48, .86)}, ev=[("Laco", 1.3), ("Racha", 1.82), ("Brilho", 1.9)])
    shiko = lambda l, h: co((0, 12, -l * 16), (1.35, -1.05, .75), (-1.35, -1.05, .75), c=(0, 2, 0), larg=.95, comp=.05, cima=-.3, **({"pd": (1.5, 0, h, 30, 10)} if l > 0 else {"pe": (-1.5, 0, h, 30, 10)}))
    return dict(proprio=armadura_clipes, peso=3, guarda=X, descanso=X, exibir=X, vestir=V, sobe=.09, inspecionar=dict(passos=[(.55, shiko(1, 1.3)), (.7, shiko(1, 1.35)), (.9, X), (1.35, shiko(-1, 1.3)), (1.5, shiko(-1, 1.35)), (1.7, X), (2.1, co((0, 16, 0), (1.3, -1.05, .8), (-1.3, -1.05, .8), c=(0, 10, 0), larg=1.0, comp=.05, cima=-.8))], ev=[("Racha", .9), ("Racha", 1.7)]))
def greva(l, p, alt=.85, **k): return co((l * 8, 34, 0), (1.0, -.9, 1.2), (-1.0, -.9, 1.2), c=(l * 6, 44, 0), larg=.5, comp=.1, cima=-.45, frente=-.2, **{("pd" if l > 0 else "pe"): (l * .42, .62, alt, 0, 6)}, **k)
@ficha("GrevasFerro")
def _(a):
    X = co((6, -2, 0), (1.45, -1.25, .3), (-1.3, -1.0, .2), c=(-6, 0, 0), larg=.62, comp=.3, cima=-.1, cE=55); baixo = lambda y: (0, y, -.72)
    V = dict(passos=[(0, co((0, 20, 0), larg=.5, comp=.1, c=(0, 36, 0))), (.34, greva(1, 0)), (.72, greva(1, 0)), (.9, co((0, 22, 0), (1.2, -1.0, .8), (-1.2, -1.0, .8), c=(0, 38, 0), larg=.5, comp=.1, cima=-.3)), (1.2, greva(-1, 0)), (1.58, greva(-1, 0)), (1.76, co((0, 10, 0), larg=.6, comp=.2, c=(0, 24, 0), cima=-.3)), (1.95, co((0, 0, 0), larg=.6, comp=.2, c=(0, 4, 0), pd=(.6, -.1, .5, 10, 0))), (2.08, co((0, 6, 0), larg=.62, comp=.3, c=(0, 6, 0), cima=-.25)), (2.45, X)], trava=[.58, .72, 1.44, 1.58],
        pecas={"RightLowerLeg": [(.3, (0, -.8, -.9), (30, 0, 0)), (.4, (0, -.3, -.7), (14, 0, 0)), (.58, O3, O3)], "RightFoot": [(.5, (0, -.1, -.8), (-20, 0, 0)), (.72, O3, O3)], "LeftLowerLeg": [(1.16, (0, -.8, -.9), (30, 0, 0)), (1.26, (0, -.3, -.7), (14, 0, 0)), (1.44, O3, O3)], "LeftFoot": [(1.36, (0, -.1, -.8), (-20, 0, 0)), (1.58, O3, O3)]},
        agarra=[(m, L + "LowerLeg", [(0, (sx * .72, -.35, -.55)), (t, (sx * .72, -.35, -.7)), (t + .24, (sx * .74, .25, -.2)), (t + .38, (sx * .74, -.3, -.3))], [(0, 0), (t - .2, 0), (t, 1), (t + .36, 1), (t + .56, 0), (2.45, 0)]) for L, t in (("Right", .34), ("Left", 1.2)) for m, sx in (("D", 1), ("E", -1))], ev=[("Racha", 2.08), ("Brilho", 2.2)])
    return dict(proprio=armadura_clipes, peso=3, guarda=X, descanso=X, exibir=X, vestir=V, inspecionar=dict(passos=[(.45, co((10, 8, 0), c=(20, 34, 0), larg=.5, pd=(.6, .75, .35, 20, -22))), (.95, co((10, 8, 0), c=(20, 34, 0), larg=.5, pd=(.6, .75, .35, -18, -22))), (1.3, co((0, 2, 0), c=(0, 14, 0), larg=.55, pd=(.6, .3, .9, 8, 0))), (1.45, co((0, 10, 0), c=(0, 14, 0), larg=.62, comp=.3, cima=-.3)), (1.95, co((-12, 8, 0), c=(-22, 34, 0), larg=.5, pe=(-.6, .75, .35, 20, -22)))], ev=[("Racha", 1.45)]))
@ficha("SuneateOni")
def _(a):
    X = co((-6, 10, 0), (1.2, -.9, .9), (-1.45, -1.2, .4), c=(0, 2, 0), larg=.8, comp=.45, cima=-.5); baixo = co((0, 40, 0), (1.0, -.9, 1.2), (-1.0, -.9, 1.2), c=(0, 30, 0), larg=.55, comp=.1, cima=-1.25, frente=-.35)
    V = dict(passos=[(0, co((0, 16, 0), larg=.55, comp=.1, c=(0, 30, 0))), (.36, baixo), (.8, une(baixo, c=(0, 24, 0))), (1.1, une(baixo, c=(0, 24, 0))), (1.4, co((0, -12, 0), (1.6, .2, .5), (-1.6, .2, .5), c=(0, -16, 0), larg=.6, comp=.1, cima=.0)), (1.6, co((0, -2, 0), (1.5, -.4, .7), (-1.5, -.4, .7), c=(0, -4, 0), larg=.8, comp=.45, pd=(.8, -.45, .7, 24, 0))), (1.75, co((0, 16, 0), (1.25, -.9, .9), (-1.45, -1.1, .5), c=(0, 8, 0), larg=.8, comp=.45, cima=-.7)), (2.15, X)], trava=[.62, 1.04],
        pecas={"RightLowerLeg": [(.34, (.3, -.5, -.9), (24, 0, 0)), (.44, (.1, -.3, -.5), (10, 0, 0)), (.62, O3, O3)], "LeftLowerLeg": [(.34, (-.3, -.5, -.9), (24, 0, 0)), (.44, (-.1, -.3, -.5), (10, 0, 0)), (.62, O3, O3)], "RightFoot": [(.74, (0, .1, -.9), O3), (1.04, O3, O3)], "LeftFoot": [(.74, (0, .1, -.9), O3), (1.04, O3, O3)]},
        agarra=[(m, L + "LowerLeg", [(0, (sx * .72, -.3, -.5)), (.44, (sx * .72, -.35, -.4)), (.62, (sx * .74, .25, -.1)), (.8, (sx * .5, -.45, -.75)), (1.04, (sx * .6, -.5, -.5))], [(0, 0), (.12, 0), (.36, 1), (1.1, 1), (1.3, 0), (2.15, 0)]) for L, m, sx in (("Right", "D", 1), ("Left", "E", -1))], ev=[("Racha", 1.75), ("Sopro", 1.45), ("Brilho", 1.8)])
    garra = co((20, 14, 0), (1.3, -.7, .9), (-1.3, -.7, .9), c=(10, 26, 0), larg=.7, comp=.2, cima=-.4, pd=(.75, .7, .55, 10, -30)); return dict(proprio=armadura_clipes, peso=3, guarda=X, descanso=X, exibir=X, vestir=V, folego=2.9, sobe=.08, inspecionar=dict(passos=[(.45, garra), (.62, une(garra, pd=(.75, .95, .05, 10, 0), c=(10, 30, 0))), (.95, une(garra, pd=(.8, -.2, .12, 10, 0), c=(10, 24, 0))), (1.3, co((-20, 14, 0), (1.3, -.7, .9), (-1.3, -.7, .9), c=(-10, 26, 0), larg=.7, comp=.2, cima=-.4, pe=(-.75, .7, .55, 10, -30))), (1.5, co((-20, 18, 0), (1.3, -.7, .9), (-1.3, -.7, .9), c=(-10, 30, 0), larg=.7, comp=.6, cima=-.6)), (2.0, co((0, -6, 0), (1.5, -.3, .7), (-1.5, -.3, .7), c=(0, -10, 0), larg=.8, comp=.4, cima=-.3))], ev=[("Racha", .62), ("Racha", 1.5), ("Sopro", 1.95)]))
def antebraco(l, t, sobe_=.0): return co((-l * 14, 4, 0), (.75, -.05, 1.25) if l > 0 else (.1, .15, 1.45), (-.1, .15, 1.45) if l > 0 else (-.75, -.05, 1.25), c=(l * 16, 20, 0), larg=.5, comp=.3, **{("cD" if l > 0 else "cE"): 30})
def luva(l, t):
    L = "Right" if l > 0 else "Left"; m = "E" if l > 0 else "D"; return (m, L + "LowerArm", [(0, (-l * .2, -1.0, -.7)), (t, (-l * .2, -1.0, -.7)), (t + .24, (-l * .2, -.1, -.72)), (t + .42, (-l * .5, -.2, -.66)), (t + .5, (-l * .1, .1, -.74))], [(0, 0), (t - .18, 0), (t, 1), (t + .5, 1), (t + .66, 0), (9, 0)])
@ficha("BracadeirasCouro")
def _(a):
    X = co((10, 2, 0), (.5, .0, 1.25), (-.3, .0, 1.2), c=(-4, 2, 0), larg=.6, comp=.35, cima=-.16)
    V = dict(passos=[(0, co((0, 6, 0), (1.0, -.7, 1.0), (-1.0, -.7, 1.0), c=(0, 20, 0), larg=.5, comp=.3)), (.28, antebraco(-1, 0)), (.8, antebraco(-1, 0)), (1.1, antebraco(1, 0)), (1.62, antebraco(1, 0)), (1.84, co((20, 4, 0), (1.2, -.1, .9), (-.35, .15, 1.45), larg=.6, comp=.35)), (1.95, co((-4, 6, 0), (.15, .1, 1.4), (-.45, .15, 1.45), larg=.6, comp=.35)), (2.4, X)], trava=[.52, .7, 1.34, 1.52],
        pecas={"LeftLowerArm": [(.2, (0, -1.1, 0), (0, 90, 0)), (.28, (0, -1.05, 0), (0, 60, 0)), (.52, O3, O3)], "LeftHand": [(.46, (0, -.9, 0), (0, 60, 0)), (.7, O3, O3)], "RightLowerArm": [(1.02, (0, -1.1, 0), (0, -90, 0)), (1.1, (0, -1.05, 0), (0, -60, 0)), (1.34, O3, O3)], "RightHand": [(1.28, (0, -.9, 0), (0, -60, 0)), (1.52, O3, O3)]}, agarra=[luva(-1, .28), luva(1, 1.1)], ev=[("Laco", .78), ("Laco", 1.6), ("Batida", 1.95), ("Brilho", 2.0)])
    return dict(proprio=armadura_clipes, peso=1, guarda=X, descanso=X, exibir=X, vestir=V, sobe=.05, inspecionar=dict(passos=[(.45, co((0, 4, 0), (.5, .25, 1.35, 0, 0, 0), (-.95, -.7, 1.0), c=(6, 14, 0), larg=.6)), (.9, co((0, 4, 0), (.5, .3, 1.35, 0, 90, 0), (-.95, -.7, 1.0), c=(6, 14, 0), larg=.6)), (1.35, co((0, 4, 0), (.95, -.7, 1.0), (-.5, .25, 1.35, 0, 0, 0), c=(-6, 14, 0), larg=.6)), (1.8, co((0, 4, 0), (.95, -.7, 1.0), (-.5, .3, 1.35, 0, -90, 0), c=(-6, 14, 0), larg=.6)), (2.15, co((0, 2, 0), (1.15, .2, 1.1), (-1.15, .2, 1.1), larg=.6)), (2.27, co((0, 6, 0), (.5, .1, 1.35), (-.5, .1, 1.35), larg=.6))], ev=[("Batida", 2.27)]))
@ficha("KoteOni")
def _(a):
    X = co((-8, 10, 0), (.95, -.3, 1.15), (-1.2, -.6, 1.0), c=(0, 2, 0), larg=.8, comp=.3, cima=-.45, cD=25, cE=25); cruz = co((0, 20, 0), (-.5, .15, 1.2), (.5, -.1, 1.15), c=(0, 22, 0), larg=.75, comp=.2, cima=-.55)
    V = dict(passos=[(0, co((0, 8, 0), (1.0, -.7, 1.0), (-1.0, -.7, 1.0), c=(0, 16, 0), larg=.6, comp=.2)), (.34, cruz), (.5, une(cruz, q=(0, -.62, 0, 0, 8, 0))), (.72, co((0, -14, 0), (1.85, .45, .5), (-1.85, .45, .5), c=(0, -16, 0), larg=.8, comp=.2, cima=-.2)), (.95, co((0, -12, 0), (1.85, .5, .5), (-1.85, .5, .5), c=(0, -14, 0), larg=.8, comp=.2, cima=-.2)), (1.25, co((0, 4, 0), (.6, .35, 1.3, 0, 90, 0), (-.6, .25, 1.35, 0, -90, 0), c=(0, 14, 0), larg=.8, comp=.2, cima=-.35)), (1.45, co((0, 8, 0), (.6, .3, 1.35, 0, 0, 0), (-.6, .2, 1.4, 0, 0, 0), c=(0, 16, 0), larg=.8, comp=.2, cima=-.4)), (1.95, X)], trava=[.74, .9],
        pecas={"LeftLowerArm": [(.44, (0, -1.5, 0), (0, 180, 0)), (.56, (0, -1.1, 0), (0, 120, 0)), (.74, O3, O3)], "RightLowerArm": [(.44, (0, -1.5, 0), (0, -180, 0)), (.56, (0, -1.1, 0), (0, -120, 0)), (.74, O3, O3)], "LeftHand": [(.64, (0, -1.0, 0), (0, 90, 0)), (.9, O3, O3)], "RightHand": [(.64, (0, -1.0, 0), (0, -90, 0)), (.9, O3, O3)]}, ev=[("Sopro", .7), ("Brilho", .92)])
    return dict(proprio=armadura_clipes, peso=2.5, guarda=X, descanso=X, exibir=X, vestir=V, folego=2.8, sobe=.08, inspecionar=dict(passos=[(.45, co((0, 8, 0), (.55, .35, 1.3, 0, 90, 0), (-1.2, -.6, 1.0), c=(6, 12, 6), larg=.8, cima=-.4)), (.95, co((0, 6, 0), (.55, .55, 1.2, 0, 20, 0), (-1.2, -.6, 1.0), c=(6, 4, 10), larg=.8, cima=-.4)), (1.4, co((0, 8, 0), (1.2, -.6, 1.0), (-.55, .35, 1.3, 0, -90, 0), c=(-6, 12, -6), larg=.8, cima=-.4)), (1.8, cruz), (2.0, co((0, -12, 0), (1.85, .45, .5), (-1.85, .45, .5), c=(0, -14, 0), larg=.85, cima=-.3)), (2.35, co((0, -10, 0), (1.85, .5, .5), (-1.85, .5, .5), c=(0, -12, 0), larg=.85, cima=-.3))], ev=[("Sopro", 2.0)]))
