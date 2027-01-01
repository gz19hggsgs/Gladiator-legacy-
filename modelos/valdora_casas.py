"""Valdora, cidade dos aventureiros: enxaimel acolhedor de telhado alto."""
# IDEIA     cidade erguida por quem voltou de viagem: cada casa guarda um pedaco do caminho, e o telhado ja nasce torto de tanto ouvir historia
# SILHUETA  telhado de cobre muito alto com a cumeeira afundada no meio, andar que avanca sobre a rua, torre-mirante com bandeira
# CORES     60 reboco creme #e4d0aa | 30 telha cobre #b4623f e madeira #69483a | 10 salvia #6f9068; pedra lavanda do bioma na base
# MEDIDAS   planta A 16x16 studs, B 24x16; terreo 12, andar 10; porta 6.8
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urbe import *
familia("ValdoraCasas", 101)
REB = tinta("pedra", "#ead6b4", rachaduras=.18); VIG = tinta("madeira", "#6b4939", veio=1.3); TAB = tinta("madeira", "#8a6044", veio=1.1); TEL = tinta("telha", "#b4623f", musgo=.10, cor2="#7d8a4e"); FOR = tinta("madeira", "#5a4036"); PED = tinta("pedra", LAV, musgo=.3, cor2=MUSGO, rachaduras=.3); TIJ = tinta("telha", "#b07a5c"); SAL = tinta("pintura", "#6f9068"); FER = tinta("metal", "#45434f"); VID = tinta("vidro", "#ffd48a", rug=.5, aceso=.55); TEC = tinta("tecido", "#3f7c78"); OURO = tinta("ouro", "#d9a24c")

def f_janela(w=1.35, h=1.75, folhas=True):
    def f():
        C = vao(w, h); marco("jm", C, .17, .20, VIG); vidro("jv", C, VID); B = Blocos("jt", VIG, bis=.03, irr=.005); L = Lado(0, 0, w); B.em(L, 0, h / 2, .09, h, .11, y=.04); B.em(L, 0, h * .62, w, .09, .11, y=.04); B.em(L, 0, -.20, w + .7, .18, .36); B.fim()
        if folhas:
            S = Blocos("jf", SAL, bis=.04, irr=.008, tom=.5)
            for s in (-1, 1):
                for i in range(2): S.em(L, s * (w / 2 + .40 + .34 * (i - .5)), h / 2, .32, h * .98, .10)
                for z in (.2, .8): S.em(L, s * (w / 2 + .40), h * z, .66, .16, .16)
            S.fim()
    return f
JAN, JANP = Molde(f_janela()), Molde(f_janela(1.1, 1.3, False))
def f_floreira():
    caixa("fl", (1.7, .46, .40), pos=(0, -.28, -.62), bisel=.04, tinta=TAB); M = Maco("flm", SALVIA); R = rnd("fl")
    for i in range(7): M.folha(i, (R.uniform(-.7, .7), -.30, -.25), (R.uniform(-.6, .6), R.uniform(-.9, -.1), R.uniform(.5, 1)), (0, -1, .5), .46, .30)
    M.fim(.5)
    flores("fc", [(-.6, -.46, .02), (-.05, -.44, .14), (.55, -.48, .0)], tons=("#9a7fc4", "#e4d6f4")); flores("fd", [(-.32, -.50, -.06), (.28, -.46, .10)], tons=("#c8603c", "#f3c08c"))
FLO = Molde(f_floreira)
def f_porta(w=1.9, h=3.4):
    def f():
        C = vao(w, h, "arco", 8, .55); marco("pm", C, .26, .26, VIG, fecha=False); vidro("pf", C, FOR); folha_tabuas("pt", C, 5, .12, TAB, y=.05)
        for z in (.75, 2.35): ferragem(f"pd{z}", w * .78, z, .07, FER, y=.16)
        argola("pa", .15, .04, pos=(w * .30, -.24, 1.5), lados=6, sec=4, tinta=FER)
        P = [(x, z) for x, z in vao(w * .42, .5, "arco", 6)]; marco("pjm", [(x, z + 2.45 - .28) for x, z in P], .06, .20, FER); vidro("pjv", [(x, z + 2.17) for x, z in P], VID, y=-.14, esp=.06)
    return f
POR = Molde(f_porta())
LAN = Molde(lambda: (lanterna("lt"), tubo("lb", [(0, .55, .12), (0, .2, .22), (0, 0, .16), (0, 0, -.03)], .05, n=4, lados=5, tinta=FER)))
def base(v, W, D, portas, alto=2):
    L = lados(W, D); B = Blocos(v + "pb", PED, bis=.10, irr=.05, tom=1.1)
    for k, q in L.items():
        for i in range(alto): B.fiada(q, i * .62, .62, .30 - .07 * i, (1.1, 1.9), pula=portas if k == "f" else (), x0=-q.L / 2 - .2, x1=q.L / 2 + .2)
    B.fim(); return L
def tijolos(v, L, pts):
    """Reboco caido: mostra os tijolos de baixo."""
    B = Blocos(v + "tj", TIJ, bis=.03, irr=.015, tom=1.3)
    for x, z in pts:
        for i, (n, d) in enumerate(((2, .1), (3, 0), (2, .22), (1, .05))): [B.em(L, x + (j - (n - 1) / 2) * .50 + d, z + i * .25, .46, .21, .05) for j in range(n)]
    B.fim()
def casa(v, W, D, portas, janelas, post, diag, fl=(), jx=JAN):
    corpo(v + "c", W, D, 0, HT, REB); L = base(v, W, D, [(p - 1.25, p + 1.25) for p in portas]); E = Blocos(v + "vg", VIG, bis=.05, irr=.02)
    for k, q in L.items():
        enxaimel(E, q, 1.24 if k != "f" or not portas else 1.24, HT, post[k]) if k != "f" else [E.em(q, 0, HT - .21, q.L + .25, .42, .19)] + [E.em(q, x, 3.45, .42, 4.4, .15) for x in post[k]] + [E.em(q, (a + b) / 2, 1.44, b - a, .40, .17) for a, b in _trechos(q.L, [(p - 1.2, p + 1.2) for p in portas])]
        for a, b, z0, z1 in diag.get(k, ()): E.viga(q, (a, z0), (b, z1), .34, .11)
        for i, (x, z) in enumerate(janelas.get(k, ())): jx.em(f"{v}j{k}{i}", q, x, z)
    E.fim()
    for p in portas: POR.em(v + "po", L["f"], p, .42); degraus(v + f"{p}", L["f"], p, 2.3, 2, .21, .75, PED)
    for k, x, z in fl: FLO.em(f"{v}fo{k}{x}", L[k], x, z)
    return L
def _trechos(L, vaos):
    x, r = -L / 2, []
    for a, b in sorted(vaos): r.append((x, a)); x = b
    return [q for q in r + [(x, L / 2)] if q[1] - q[0] > .2]

with variante("ValdoraTerreoA", -52) as v:
    L = casa(v, 8, 8, [-1.7], {"f": [(2.0, 2.3)], "d": [(-1.6, 2.3), (1.8, 2.3)], "t": [(0, 2.3)], "e": [(0, 2.3)]}, {"f": [-3.8, .25, 3.8], "d": [-4, 0, 4], "t": [-4, -1.9, 1.9, 4], "e": [-4, -1.9, 1.9, 4]}, {"e": [(-3.6, -2.1, 1.7, 5.4), (3.6, 2.1, 1.7, 5.4)], "t": [(-3.6, -2.1, 1.7, 5.4), (3.6, 2.1, 1.7, 5.4)]}, [("f", 2.0, 2.3)])
    tijolos(v, L["f"], [(3.1, 4.55)]); tijolos(v + "2", L["d"], [(-3.0, 1.7)]); LAN.em(v, L["f"], -.15, 4.5, .55); hera(v + "h", L["d"], [(3.3, 1.6, .8), (3.5, 2.8, .7), (3.2, 4.0, .7), (3.5, 5.1, .6)], 34)
    # capuz da porta
    for s in (-1, 1): mover(placa(f"{v}cz{s}", [(0, 0), (0, 1.0), (.95, 1.0)], .18, centro=False, bisel=.03, tinta=VIG), rot=(0, 0, -90), pos=(-1.7 + s * 1.35, -4, 3.75))
    S = agua(3.2, 2.0, .9, .35, .15, 1.1, 0); o = [telhas(v + "ct", S, lambda t: 3.5, 2, .8, TEL), laje(v + "cf", S, FOR, 2, 2)]; mover(o, pos=(-1.7, -4, 4.55))
with variante("ValdoraTerreoB", -39) as v:
    L = casa(v, 12, 8, [0], {"f": [(-3.8, 2.3), (3.8, 2.3)], "d": [(0, 2.3)], "t": [(-3, 2.3), (3, 2.3)], "e": [(0, 2.3)]}, {"f": [-5.8, -1.75, 1.75, 5.8], "d": [-4, -1.9, 1.9, 4], "t": [-6, 0, 6], "e": [-4, -1.9, 1.9, 4]}, {"d": [(-3.6, -2.1, 1.7, 5.4), (3.6, 2.1, 1.7, 5.4)], "e": [(-3.6, -2.1, 1.7, 5.4), (3.6, 2.1, 1.7, 5.4)], "t": [(-.3, -1.6, 1.7, 5.4), (.3, 1.6, 1.7, 5.4)]}, [("f", -3.8, 2.3), ("f", 3.8, 2.3)])
    tijolos(v, L["f"], [(-5.0, 4.6)]); tijolos(v + "2", L["t"], [(4.9, 1.8)]); [LAN.em(f"{v}{s}", L["f"], s * 1.55, 4.3, .55) for s in (-1, 1)]; hera(v + "h", L["f"], [(5.3, 1.6, .7), (5.4, 3.0, .6), (5.2, 4.2, .6), (5.4, 5.2, .5)], 30)
with variante("ValdoraTerreoLoja", -25.5) as v:
    L = casa(v, 12, 8, [3.9], {"d": [(0, 2.3)], "t": [(-3, 2.3), (3, 2.3)], "e": [(0, 2.3)]}, {"f": [-5.8, 2.35, 5.8], "d": [-4, -1.9, 1.9, 4], "t": [-6, 0, 6], "e": [-4, -1.9, 1.9, 4]}, {"d": [(-3.6, -2.1, 1.7, 5.4), (3.6, 2.1, 1.7, 5.4)], "e": [(-3.6, -2.1, 1.7, 5.4), (3.6, 2.1, 1.7, 5.4)]}); q = L["f"]
    # vitrine larga com balcao e toldo de salvia
    C = vao(6.6, 2.5); o = [marco(v + "vm", C, .24, .24, VIG), vidro(v + "vv", C, VID)]; B = Blocos(v + "vt", VIG, bis=.04); f0 = Lado(0, 0, 6.6); [B.em(f0, x, 1.25, .16, 2.5, .15) for x in (-1.65, 0, 1.65)]; B.em(f0, 0, 1.75, 6.6, .14, .15); o.append(B.fim()); mover(o, pos=q.p(-1.85, 1.95))
    o = [caixa(v + "bc", (6.9, 1.1, .22), pos=(0, -.55, 1.55), bisel=.05, tinta=TAB)] + [caixa(f"{v}bp{i}", (.3, .8, .9), pos=(x, -.4, .68), bisel=.04, tinta=VIG) for i, x in enumerate((-3.0, 0, 3.0))]; mover(o, pos=q.p(-1.85, .1))
    TO = Molde(lambda: chapa("to", lambda u, t: ((u - .5) * 1.0, -1.9 * t, -.95 * t - .12 * math.sin(math.pi * t) * 0 - (.28 * (1 if t > .99 else 0)) + .05 * math.cos((u - .5) * math.pi)), nu=2, nv=3, esp=.07, tinta=tinta("tecido", "#6f9068"))); TC = Molde(lambda: chapa("tc", lambda u, t: ((u - .5) * 1.0, -1.9 * t, -.95 * t - (.28 * (1 if t > .99 else 0)) + .05 * math.cos((u - .5) * math.pi)), nu=2, nv=3, esp=.07, tinta=tinta("tecido", "#eadfc4")))
    for i in range(7): (TO if i % 2 == 0 else TC).poe(f"{v}{i}", pos=q.p(-1.85 + (i - 3) * 1.0, 5.35, .05))
    for s in (-1, 1): tubo(f"{v}tb{s}", [q.p(-1.85 + s * 3.45, 3.9, 0), q.p(-1.85 + s * 3.45, 4.35, 1.85)], .06, n=2, lados=5, tinta=FER)
    R = rnd(v)   # mercadoria do aventureiro: mapas enrolados, frascos e caixas
    for i in range(4): mover(torno(f"{v}mp{i}", [(0, 0), (.13, .01), (.13, 1.1), (0, 1.11)], 7, bisel=0, tinta=tinta("tecido", "#dcc79a")), rot=(90, 0, 76 + i * 9), pos=q.p(-4.6 + i * .30, 1.92, .9))
    for i, c in enumerate(("#6aa39a", "#a77fb5", "#c9714c")): torno(f"{v}fr{i}", [(0, 0), (.20, .02), (.24, .22), (.09, .42), (.10, .58), (0, .58)], 8, bisel=0, pos=q.p(-1.9 + i * .55, 1.87, .55 + .12 * (i % 2)), tinta=tinta("liquido", c))
    caixa(v + "cx", (.9, .6, .5), pos=q.p(.6, 1.87, .55), rot=(0, 0, 12), bisel=.04, tinta=TAB); LAN.em(v, q, 2.25, 4.9, .55)

def andar(v, W, D, jan, post, diag):
    corpo(v + "c", W, D, 0, HA, REB); L = lados(W, D); E = Blocos(v + "vg", VIG, bis=.05, irr=.02); L0 = lados(W - .7, D - .7)
    for k, q in L.items():
        enxaimel(E, q, 0, HA, post[k]); n = round(q.L / 1.25); [E.em(L0[k], -L0[k].L / 2 + L0[k].L * (i + .5) / n, -.16, .34, .32, .48) for i in range(n)]
        for a, b, z0, z1 in diag.get(k, ()): E.viga(q, (a, z0), (b, z1), .34, .11)
        for i, (x, z) in enumerate(jan.get(k, ())): JAN.em(f"{v}j{k}{i}", q, x, z)
    E.fim(); return L
with variante("ValdoraAndarA", -12.5) as v:
    L = andar(v, 8.7, 8.7, {"f": [(-1.9, 1.5), (1.9, 1.5)], "d": [(0, 1.5)], "t": [(0, 1.5)], "e": [(0, 1.5)]}, {"f": [-4.3, 0, 4.3], "d": [-4.3, -1.9, 1.9, 4.3], "t": [-4.3, -1.9, 1.9, 4.3], "e": [-4.3, -1.9, 1.9, 4.3]}, {k: [(-4.0, -2.15, .5, 4.5), (4.0, 2.15, .5, 4.5)] for k in "dte"}); FLO.em(v, L["f"], -1.9, 1.5); tijolos(v, L["f"], [(3.5, 3.7)])
with variante("ValdoraAndarB", 1) as v:
    L = andar(v, 12.7, 8.7, {"f": [(-3.9, 1.5), (0, 1.5), (3.9, 1.5)], "d": [(0, 1.5)], "t": [(-2.2, 1.5), (2.2, 1.5)], "e": [(0, 1.5)]}, {"f": [-6.3, -1.95, 1.95, 6.3], "d": [-4.3, -1.9, 1.9, 4.3], "t": [-6.3, -4.0, 0, 4.0, 6.3], "e": [-4.3, -1.9, 1.9, 4.3]}, {"d": [(-4.0, -2.15, .5, 4.5), (4.0, 2.15, .5, 4.5)], "e": [(-4.0, -2.15, .5, 4.5), (4.0, 2.15, .5, 4.5)], "t": [(-6.0, -4.3, .5, 4.5), (6.0, 4.3, .5, 4.5)]}); [FLO.em(f"{v}{x}", L["f"], x, 1.5) for x in (-3.9, 3.9)]; tijolos(v, L["f"], [(-5.5, 3.6)]); hera(v + "h", L["f"], [(5.9, .6, .5), (6.0, 1.8, .6), (5.7, 3.0, .6)], 20)

def empenas(v, W, D, h, S, jz=1.6):
    for a in (90, 270):
        q = Lado(a, W / 2 - .02, D); E = Blocos(f"{v}ev{a}", VIG, bis=.05, irr=.02); E.em(q, 0, .2, D + .1, .42, .2); E.em(q, 0, h * .60, D * .30, .36, .15); E.em(q, 0, h * .78, .36, h * .34, .14); [E.viga(q, (s * D * .40, .4), (s * 1.0, h * .58), .34, .12) for s in (-1, 1)]; [E.em(q, s * 1.0, jz + .55, .30, 2.3, .13) for s in (-1, 1)]; E.fim(); JANP.em(f"{v}ej{a}", q, 0, jz)
with variante("ValdoraTelhadoA", 14.5) as v:
    S = duas_aguas(v, 8.7, 8.7, 6.6, TEL, FOR, VIG, sela=.55, p=1.28, fi=7, tw=1.2, parede=REB, tcapa=tinta("telha", "#95502f")); empenas(v, 8.7, 8.7, 6.6, S)
with variante("ValdoraTelhadoB", 28.5) as v:
    S = duas_aguas(v, 12.7, 8.7, 6.6, TEL, FOR, VIG, sela=.75, p=1.28, fi=7, tw=1.2, parede=REB, tcapa=tinta("telha", "#95502f")); empenas(v, 12.7, 8.7, 6.6, S)
    def lucarna():
        c = corpo("lc", 2.3, 3.4, 0, 2.2, REB); mover(c, pos=(0, 1.7, 0)); q = Lado(0, 0, 2.3); E = Blocos("le", VIG, bis=.04); [E.em(q, s * 1.0, 1.1, .32, 2.2, .14) for s in (-1, 1)]; E.em(q, 0, .15, 2.5, .30, .18); E.em(q, 0, 2.12, 2.5, .26, .16); E.fim(); JANP.em("lj", q, 0, .45)
        s = agua(3.4, 2.3, 1.7, .45, .35, 1.1, 0); o = [x for a in (0, 180) for x in Molde(lambda: (telhas("lt", s, lambda t: 4.1, 3, .95, TEL), laje("lf", s, FOR, 2, 2), tabeira("l1", s, 1, VIG, .38, .16, n=1), tabeira("l2", s, -1, VIG, .38, .16, n=1))).poe("l", rot=(0, 0, a))]; mover(o, rot=(0, 0, 90), pos=(0, 1.5, 2.2)); e = placa("lg", [(-1.15, 0), (1.15, 0), (0, 1.6)], .2, centro=False, bisel=0, pos=(0, .1, 2.15), tinta=REB)
    LU = Molde(lucarna); [LU.poe(f"{v}lu{x}", pos=(x, -3.75, .95)) for x in (-3.1, 3.1)]

with variante("ValdoraTorre", 42) as v:
    corpo(v + "c", 5, 5, 0, 15, REB); L = lados(5, 5); B = Blocos(v + "pb", PED, bis=.10, irr=.05, tom=1.1); E = Blocos(v + "vg", VIG, bis=.05, irr=.02); L2 = lados(6.2, 6.2)
    for k, q in L.items():
        for i in range(8): B.fiada(q, i * .72, .72, .30 - .02 * i, (1.1, 1.9), x0=-2.75, x1=2.75, pula=[(-1.2, 1.2)] if k == "f" and i < 6 else ())
        enxaimel(E, q, 5.8, 15, [-2.5, 2.5]); E.em(q, 0, 10.4, 5.2, .42, .18); [E.viga(q, (-2.1 * s, 6.3), (2.1 * s, 10.2), .30, .10) for s in ((1,) if k in "fd" else (-1,))]; JANP.em(f"{v}j{k}", q, 0, 11.6); [E.em(q, x, 14.75, .36, .36, .85) for x in (-2, -.7, .7, 2)]
        # mirante: guarda-corpo e pilares
        r = L2[k]; E.em(r, 0, 17.0, 6.5, .28, .18, y=-.25, tras=.2); E.em(r, 0, 15.6, 6.5, .30, .18, y=-.25, tras=.2); [E.em(r, x, 16.3, .22, 1.3, .12, y=-.25, tras=.2) for x in (-2.2, -1.1, 0, 1.1, 2.2)]
    B.fim(); E.fim(); POR.em(v, L["f"], 0, .42); degraus(v, L["f"], 0, 2.3, 2, .21, .75, PED); caixa(v + "pi", (6.5, 6.5, .34), pos=(0, 0, 15.1), bisel=.06, tinta=TAB)
    for x in (-2.95, 2.95):
        for y in (-2.95, 2.95): caixa(f"{v}pl{x}{y}", (.42, .42, 4.2), pos=(x, y, 15.3), bisel=.05, tinta=VIG)
    o = []; antes = {q.name for q in pecas()}; quatro_aguas(v, 6.3, 6.3, 5.6, TEL, FOR, VIG, b=.9, p=1.35, canto=.25, fi=6, tw=1.15, ate=.96); torno(v + "pn", [(.34, 5.1), (.22, 5.6), (.10, 6.2), (.16, 6.4), (0, 6.7)], 8, bisel=0, tinta=OURO); tubo(v + "ma", [(0, 0, 6.5), (0, 0, 9.0)], .07, n=2, lados=5, tinta=FER)
    f = pano(v + "bd", 2.6, 1.3, TEC, onda=.22, ponta=0); mover(f, rot=(0, 0, 0), pos=(1.35, 0, 8.9)); mover([q for q in pecas() if q.name not in antes], pos=(0, 0, 19.4))
    LAN.em(v, L["f"], 1.6, 5.4, .55); hera(v + "h", L["d"], [(1.8, 1, .8), (1.6, 3, .8), (1.9, 5, .8), (1.5, 7, .7)], 36)

with variante("ValdoraVaranda", 53) as v:
    q = Lado(0, 0, 8); S0 = agua(8, 6.6, 1.5, .35, .3, 1.0, .12); S = lambda u, t: S0(u, t) + Vector((0, 0, 4.3))
    telhas(v + "t", S, lambda t: 8.6, 4, 1.15, tinta("telha", "#b4623f", musgo=.04, cor2="#7d8a4e")); laje(v + "f", S, FOR, 4, 2); [tabeira(f"{v}tb{s}", S, s, VIG, .42, .18) for s in (-1, 1)]; caixa(v + "ps", (8, 3.3, .42), pos=(0, -1.65, 0), bisel=.07, tinta=TAB); P = Blocos(v + "pd", PED, bis=.08); [P.fiada(Lado(a, o, l, c), 0, .34, .14, (.9, 1.6)) for a, o, l, c in ((0, 1.65, 8, (0, -1.65)), (90, 4, 3.3, (0, -1.65)), (270, 4, 3.3, (0, -1.65)))]; P.fim()
    for x in (-3.7, -1.25, 1.25, 3.7): caixa(f"{v}p{x}", (.36, .36, 4.0), pos=(x, -3.05, .35), bisel=.05, tinta=VIG); [mover(caixa(f"{v}m{x}{s}", (.22, .22, 1.2), bisel=.03, tinta=VIG), rot=(0, 40 * s, 0), pos=(x - s * .05, -3.05, 3.2)) for s in (-1, 1)]
    caixa(v + "fr", (8.3, .36, .36), pos=(0, -3.05, 4.1), bisel=.05, tinta=VIG); E = Blocos(v + "gc", VIG, bis=.04)
    for a, b in ((-3.7, -1.25), (1.25, 3.7)): m = (a + b) / 2; E.em(Lado(0, 3.0, 8), m, 1.55, b - a, .22, .14, tras=.14); [E.em(Lado(0, 3.0, 8), m + k * .5, .95, .16, 1.1, .10, tras=.10) for k in (-1.5, -.5, .5, 1.5)]
    E.fim(); LAN.poe(v, pos=(-1.25, -3.3, 3.9))
with variante("ValdoraSacada", 61.5) as v:
    E = Blocos(v + "g", VIG, bis=.04); caixa(v + "p", (4.2, 1.7, .26), pos=(0, -.85, -.1), bisel=.05, tinta=TAB); [mover(placa(f"{v}m{x}", [(0, 0), (0, -1.1), (1.35, 0)], .24, centro=False, bisel=.03, tinta=VIG), rot=(0, 0, -90), pos=(x, 0, -.1)) for x in (-1.6, 1.6)]
    for L in (Lado(0, 1.6, 4.2), Lado(90, 2.0, 1.6, (0, -.8)), Lado(270, 2.0, 1.6, (0, -.8))): E.em(L, 0, 1.45, L.L + .1, .22, .12, tras=.12); n = round(L.L / .55); [E.em(L, -L.L / 2 + L.L * (i + .5) / n, .8, .15, 1.15, .08, tras=.08) for i in range(n)]
    E.fim(); [caixa(f"{v}c{x}", (.26, .26, 1.75), pos=(x, -1.6, .05), bisel=.04, tinta=VIG) for x in (-2, 2)]; FLO.poe(v, pos=(0, -1.72, 1.25)); pano(v + "b", 1.1, 1.7, TEC, pos=(0, -1.86, .0), ponta=.25, onda=.05)
with variante("ValdoraChamine", 66.5) as v:
    corpo(v + "c", 1.5, 1.3, -1.5, 5.6, TIJ); B = Blocos(v + "b", TIJ, bis=.04, irr=.02, tom=1.3); P = Blocos(v + "p", PED, bis=.07)
    for k, q in lados(1.5, 1.3).items(): [B.fiada(q, -1.4 + i * .34, .34, .06, (.5, .75)) for i in range(15)]; [P.em(q, 0, z, q.L + w, h, d) for z, h, d, w in ((3.9, .36, .22, .44), (3.5, .24, .12, .24))]
    B.fim(); P.fim(); caixa(v + "t", (1.95, 1.75, .2), pos=(0, 0, 4.05), bisel=.05, tinta=PED); [torno(f"{v}po{x}", [(.26, 4.2), (.22, 4.9), (.30, 4.95), (.30, 5.1), (.18, 5.1), (.16, 4.6), (0, 4.6)], 8, bisel=0, pos=(x, 0, 0), tinta=TEL) for x in (-.36, .36)]
with variante("ValdoraPlaca", 70) as v:
    tubo(v + "b", [(0, .1, 0), (0, -2.0, 0)], .09, n=2, lados=6, ponta="reta", tinta=FER); tubo(v + "c", [(0, .1, -.9), (0, -.7, -.65), (0, -1.1, -.05)], .05, n=5, lados=5, tinta=FER); torno(v + "bo", [(.16, 0), (.16, .06), (0, .1)], 7, bisel=0, rot=(90, 0, 0), pos=(0, -1.95, 0), tinta=OURO)
    for y in (-.55, -1.65): tubo(f"{v}f{y}", [(0, y, 0), (0, y, -.35)], .035, n=2, lados=4, tinta=FER)
    o = placa(v + "t", [(-.8, .75), (-.8, -.35), (0, -.85), (.8, -.35), (.8, .75)], .18, centro=False, bisel=.05, tinta=TAB); c = [o]
    for s in (1, -1): k = [torno(f"{v}k{s}", [(0, 0), (.30, .0), (.28, .62), (0, .62)], 8, bisel=0, pos=(-.06, 0, -.35), tinta=OURO), torno(f"{v}e{s}", [(0, .60), (.33, .58), (.28, .76), (0, .82)], 8, bisel=0, pos=(-.06, 0, -.35), tinta=tinta("neve", "#f3ead2")), argola(f"{v}a{s}", .18, .05, pos=(.30, 0, -.05), lados=8, sec=5, tinta=OURO)]; mover(k, pos=(0, -.10, 0), rot=(0, 0, 0 if s > 0 else 180)); c += k
    mover(c, rot=(0, 0, 90), pos=(0, -1.1, -1.1))
entrega(PASTA, sem_chao=("ValdoraAndarA", "ValdoraAndarB", "ValdoraTelhadoA", "ValdoraTelhadoB", "ValdoraSacada", "ValdoraChamine", "ValdoraPlaca"), colunas=4)
