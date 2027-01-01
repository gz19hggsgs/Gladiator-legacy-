"""Silverbrook, cidade dos comerciantes: fachadas altas de canal, empena em degraus e vitrines."""
# IDEIA     cada familia de mercadores mostra a riqueza na fachada, porque o imposto era cobrado pela largura: casas estreitas, altas e exibidas
# SILHUETA  empena em degraus ou em sino virada para a rua, gancho de carga no alto, cupula com relogio
# CORES     60 tijolo rosado #b57a70 e reboco claro #e6dfe4 | 30 ardosia #5d7496 | 10 prata e vinho #8c4a5f
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urbe import *
familia("SilverbrookCasas", 121)
TIJ = tinta("tijolo", "#b87d72", tamanho=.62, cor2="#9a6461"); BR = tinta("pedra", "#ded6dc", rachaduras=.15); PED = tinta("pedra", "#9a94a6", rachaduras=.25, musgo=.12, cor2=MUSGO); ARD = tinta("telha", "#5d7799", cor2="#7c86a8"); FOR = tinta("madeira", "#54464c"); MOL = tinta("pintura", "#efe8ea"); AZU = tinta("pintura", "#40648c"); VIN = tinta("pintura", "#8c4a5f"); VID = tinta("vidro", "#ffdc9c", rug=.4, aceso=.5); FER = tinta("metal", "#474a5a"); PRA = tinta("metal", "#b9c3d2"); OURO = tinta("ouro", "#dcae5a"); MAD = tinta("madeira", "#7a5646"); PET = tinta("petala", "#c86a86", cor2="#f0c9d4")
def f_jan(w=1.2, h=2.3, verga=True, arco=False):
    def f():
        C = vao(w, h, "arco", 5, .35) if arco else vao(w, h); marco("jm", C, .15, .14, MOL); vidro("jv", C, VID); L = Lado(0, 0, w); B = Blocos("jb", MOL, bis=.02, irr=0, tom=.2); B.em(L, 0, h / 2, .09, h, .09, y=.03); [B.em(L, 0, h * z, w, .08, .09, y=.03) for z in (.33, .66)]; B.em(L, 0, -.15, w + .55, .2, .34); B.fim()
        if verga: V = Blocos("jl", BR, bis=.05, irr=.01); V.em(L, 0, h + .30, w + .5, .34, .16); V.em(L, 0, h + .32, .36, .5, .24); V.fim()
    return f
JAN, JANA, JANP = Molde(f_jan()), Molde(f_jan(1.25, 2.5, True, True)), Molde(f_jan(.9, 1.3, False, True))
def f_floreira(): caixa("fl", (1.5, .42, .34), pos=(0, -.32, -.50), bisel=.03, tinta=AZU); M = Maco("flm", SALVIA); R = rnd("sfl"); [M.folha(i, (R.uniform(-.6, .6), -.34, -.2), (R.uniform(-.6, .6), R.uniform(-.9, -.1), R.uniform(.5, 1)), (0, -1, .5), .42, .28) for i in range(6)]; M.fim(.5); flores("fc", [(-.55, -.48, .0), (-.1, -.46, .12), (.35, -.5, -.02), (.62, -.46, .1)], tons=("#c86a86", "#f3d3dc"))
FLO = Molde(f_floreira)
def f_porta(w=1.7, h=3.5):
    def f():
        C = vao(w, h); marco("pm", C, .22, .22, MOL, fecha=False); vidro("pf", C, VIN); L = Lado(0, 0, w); B = Blocos("pb", VIN, bis=.05, irr=0, tom=.4); [B.em(L, s * .40, z, .62, hh, .12) for s in (-1, 1) for z, hh in ((.62, .8), (1.75, 1.2))]; B.fim(); D = Blocos("pd", BR, bis=.05, irr=.01); D.em(L, 0, 2.62, w, .14, .16); D.em(L, 0, h + .36, w + .9, .36, .42); D.fim(); vidro("pv", [(x, z + 2.72) for x, z in vao(w - .1, .74)], VID, y=-.03); torno("pa", [(.1, 0), (.12, .1), (0, .18)], 6, bisel=0, rot=(90, 0, 0), pos=(.62, -.1, 1.55), tinta=OURO)
        placa("pt", [(-1.25, 0), (1.25, 0), (0, .72)], .34, centro=False, bisel=.04, pos=(0, -.34, h + .52), tinta=BR)
    return f
POR = Molde(f_porta())
LAN = Molde(lambda: (lanterna("lt", .95, .25, "#474a5a", "#ffdca0", 4), tubo("lb", [(0, .55, -.3), (0, .3, .15), (0, 0, .2), (0, 0, -.03)], .05, n=5, lados=5, tinta=FER)))
def moeda_em(): torno("mo", [(.72, 0), (.72, .12), (.60, .16), (.60, .10), (0, .10)], 14, bisel=0, rot=(90, 0, 0), tinta=PRA); [torno(f"mp{s}", [(.20, 0), (.16, .07), (0, .07)], 7, bisel=0, rot=(90, 0, 0), pos=(s * .30, -.10, -.08), tinta=OURO) for s in (-1, 1)]; caixa("mb", (.78, .06, .07), pos=(0, -.13, .20), bisel=0, tinta=OURO); caixa("mh", (.07, .06, .74), pos=(0, -.13, -.36), bisel=0, tinta=OURO)
EMB = Molde(moeda_em)
def remendo():
    B = Blocos("rt", tinta("telha", "#c48a7c"), bis=.03, irr=.012, tom=1.3)
    for z, xs in ((0, (-.3, .3)), (.27, (-.6, 0, .6)), (.54, (-.3, .3, .9)), (.81, (0,))): [B.em(Lado(0, 0, 1), x, z, .56, .23, .06) for x in xs]
    B.fim()
REM = Molde(remendo)
def parede(v, W, D, H, jan={}, portas=(), vit=(), base=True, t=TIJ, cj=JAN):
    w, d = W - .2, D - .2; L = lados(w, d); corpo(v + "c", w, d, 0, H, t); B = Blocos(v + "b", BR, bis=.06, irr=.02, tom=.7)
    for k, q in L.items():
        m = round(H / .55); [B.em(q, s * (q.L / 2 - (.30 if i % 2 else .42)), i * H / m + H / m / 2, .62 if i % 2 else .86, H / m - .05, .10) for s in (-1, 1) for i in range(m)]; B.em(q, 0, H - .2, q.L + .55, .30, .30); B.em(q, 0, H - .48, q.L + .3, .24, .16)
        for i, (x, z) in enumerate(jan.get(k, ())): cj.em(f"{v}j{k}{i}", q, x, z)
    B.fim()
    if base: P = Blocos(v + "p", PED, bis=.08, irr=.03); [P.fiada(q, 0, .8, .22, (1.4, 2.2), pula=[(p - 1.1, p + 1.1) for p in portas] if k == "f" else (), x0=-q.L / 2 - .15, x1=q.L / 2 + .15) for k, q in L.items()]; P.fim()
    for k, xs in (("d", (-3.0, .2)), ("e", (2.4, -2.6)), ("t", (1.6,)), ("f", (-.9,) if not portas else ())): [REM.em(f"{v}{k}{i}", L[k], x, (.9, H - 2.0)[i % 2] + .2) for i, x in enumerate(xs) if t is TIJ]
    for p in portas: POR.em(v, L["f"], p, .4, .0); degraus(v, L["f"], p, 2.4, 2, .2, .7, BR)
    return L
def vitrine(v, q, x, w=3.0, h=3.3, cor=AZU):
    C = vao(w, h, "arco", 6, .55); o = [marco(v + "vm", C, .26, .26, cor), vidro(v + "vv", C, VID)]; B = Blocos(v + "vb", cor, bis=.03, irr=0, tom=.3); L = Lado(0, 0, w); [B.em(L, a, h * .45, .11, h * .9, .12, y=.03) for a in (-w / 6, w / 6)]; B.em(L, 0, h * .72, w, .11, .12, y=.03); B.em(L, 0, -.3, w + .6, .5, .5); [B.em(L, s * w * .25, -.75, w * .42, .5, .18) for s in (-1, 1)]; o.append(B.fim()); mover(o, pos=q.p(x, 1.35))
def toldo(v, q, x, z, w, n, cores, sai=1.9, cai=.9):
    f = lambda u, t: ((u - .5) * w / n, -sai * t, -cai * t ** 1.25 - (.32 if t > .99 else 0) * (1 - (abs(u - .5) * 2) ** 2 * .7)); M = [Molde(lambda c=c: chapa("to", f, nu=2, nv=3, esp=.06, tinta=c)) for c in cores]; [M[i % 2].em(f"{v}{i}", q, x + (i - (n - 1) / 2) * w / n, z, .05) for i in range(n)]; [tubo(f"{v}tb{s}", [q.p(x + s * (w / 2 - .1), z - 1.5, 0), q.p(x + s * (w / 2 - .1), z - cai, sai * .95)], .045, n=2, lados=4, tinta=FER) for s in (-1, 1)]
LIS = (tinta("tecido", "#41699a"), tinta("tecido", "#f0eaec"))
with variante("SilverbrookTerreoA", -56) as v:
    L = parede(v, 8, 8, HT, {"d": [(-1.8, 1.9), (1.8, 1.9)], "e": [(0, 1.9)], "t": [(0, 1.9)]}, [-2.2]); vitrine(v, L["f"], 1.55); LAN.em(v, L["f"], -.72, 4.3, .55); EMB.em(v, L["f"], 1.55, 5.15, .02, esc=.0001) if False else None
with variante("SilverbrookTerreoB", -42) as v:
    L = parede(v, 12, 8, HT, {"d": [(0, 1.9)], "e": [(0, 1.9)], "t": [(-3, 1.9), (3, 1.9)]}, [0]); [vitrine(f"{v}{s}", L["f"], s * 3.75, 3.1) for s in (-1, 1)]; toldo(v + "a", L["f"], -3.75, 5.3, 3.9, 5, LIS); toldo(v + "b", L["f"], 3.75, 5.3, 3.9, 5, LIS); EMB.em(v, L["f"], 0, 5.15, .05, esc=.8)
with variante("SilverbrookArcada", -27) as v:          # terreo aberto do mercado coberto
    B = Blocos(v + "b", BR, bis=.06, irr=.02, tom=.7); caixa(v + "ps", (12.2, 8.2, .35), pos=(0, 0, 0), bisel=.05, tinta=tinta("pedra", "#b9aeb6", rachaduras=.25)); sobre(caixa(v + "ft", (11.6, 7.6, .3), pos=(0, 0, 5.6), bisel=0, tinta=FOR), .3)
    for a, off, w, n in ((0, 3.9, 11.8, 3), (180, 3.9, 11.8, 3), (90, 5.9, 7.8, 2), (270, 5.9, 7.8, 2)):
        q = Lado(a, off, w); s = w / n; C = vao(s - 1.0, 4.3, "arco", 6)
        for i in range(n): P = [(s / 2, 0), (s / 2, 5.6), (-s / 2, 5.6), (-s / 2, 0)] + [(x, z) for x, z in C[::-1]]; o = placa(f"{v}a{a}{i}", P, .7, centro=False, bisel=0, pos=(0, 0, .3), tinta=TIJ); mover(o, rot=(0, 0, a), pos=q.p(-w / 2 + s * (i + .5), 0, -.35)); arco_pedras(B, q, -w / 2 + s * (i + .5), .3, C, .36, .12)
        B.em(q, 0, HT - .22, w + .5, .36, .34); B.em(q, 0, HT - .58, w + .2, .24, .18); [B.em(q, -w / 2 + s * i + (0 if 0 < i < n else .28 if i == 0 else -.28), z, .9 if 0 < i < n else .6, hh, p) for i in range(n + 1) for z, hh, p in ((.7, .8, .24), (2.65, .3, .22))]
    B.fim(); [LAN.poe(f"{v}{x}", pos=(x, 0, 5.3), esc=1.3) for x in (-3, 3)]; EMB.em(v, Lado(0, 3.9, 12), 0, 5.35, .1)
with variante("SilverbrookAndarA", -12.5) as v: L = parede(v, 8, 8, HA, {"f": [(-2.2, 1.3), (0, 1.3), (2.2, 1.3)], "d": [(-1.8, 1.3), (1.8, 1.3)], "e": [(0, 1.3)], "t": [(0, 1.3)]}, base=False); [FLO.em(f"{v}{x}", L["f"], x, 1.3) for x in (-2.2, 2.2)]
with variante("SilverbrookAndarB", 1) as v: L = parede(v, 12, 8, HA, {"f": [(-4.2, 1.2), (-2.1, 1.2), (2.1, 1.2), (4.2, 1.2)], "d": [(0, 1.2)], "e": [(0, 1.2)], "t": [(-3, 1.2), (3, 1.2)]}, base=False, t=tinta("pedra", "#e9dcd8", rachaduras=.12), cj=JANA); B = Blocos(v + "pl", BR, bis=.06); [B.em(L["f"], x, 2.3, .55, 3.6, .20) for x in (-5.6, -.0, 5.6)]; B.fim(); EMB.em(v, L["f"], 0, 3.0, .2, esc=.95); [FLO.em(f"{v}{x}", L["f"], x, 1.2) for x in (-4.2, 4.2)]
def degrau_empena(v, y, W, h, n, costas=False):
    """Fachada em degraus que passa por cima do telhado."""
    P, k = [], W / 2 / (n + .6)
    for i in range(n): x = W / 2 - k * i; z = h * (i + 1) / n * .92 + .1; P += [(x, z - h / n * .92 if i else 0), (x, z)]
    P += [(k * .6 + .5, P[-1][1]), (k * .6 + .5, h + 1.15)]; P = P + [(-a, b) for a, b in P[::-1]]; o = placa(v + "em", P, .55, centro=False, bisel=0, tinta=TIJ); B = Blocos(v + "eb", BR, bis=.05, irr=.01, tom=.6); q = Lado(0, .275, W)
    for i in range(n): x = W / 2 - k * (i + .5); z = h * (i + 1) / n * .92 + .1; [caixa(f"{v}ec{i}{s}", (k + .22, .85, .26), pos=(s * x, 0, z - .02), bisel=.04, tinta=BR) for s in (-1, 1)]
    caixa(v + "et", (k * 1.2 + 1.3, .9, .3), pos=(0, 0, h + 1.13), bisel=.05, tinta=BR); torno(v + "eo", [(.3, h + 1.4), (.16, h + 1.65), (.34, h + 2.0), (.1, h + 2.35), (0, h + 2.6)], 8, bisel=0, tinta=PRA); r = [o] + [x for x in pecas() if x.name.startswith((v + "ec", v + "et", v + "eo"))]; B.em(q, 0, .2, W + .2, .34, .18); B.fim(); r.append([x for x in pecas() if x.name == v + "eb"][0]); return r
with variante("SilverbrookTelhadoA", 14) as v:          # cumeeira de frente para tras, empena em degraus na rua
    antes = {o.name for o in pecas()}; S = duas_aguas(v, 7.2, 7.8, 6.2, ARD, FOR, MOL, b=.3, bl=-.1, p=1.0, sela=0, fi=8, tw=1.0, bico=.5, esp=.13, tab=False, tcapa=ARD); mover([o for o in pecas() if o.name not in antes], rot=(0, 0, 90)); 
    f = degrau_empena(v + "f", 0, 8.1, 6.0, 5); mover(f, pos=(0, -3.74, 0)); f2 = degrau_empena(v + "t", 0, 8.1, 6.0, 5); mover(f2, rot=(0, 0, 180)); mover(f2, pos=(0, 3.74, 0)); q = Lado(0, 4.0, 8); JANP.em(v, q, 0, 3.6); [JANP.em(f"{v}{x}", q, x, 1.0) for x in (-1.5, 1.5)]; JANP.em(v + "t", Lado(180, 4.0, 8), 0, 1.6)
    caixa(v + "gv", (.3, 1.9, .34), pos=(0, -4.7, 5.75), bisel=.04, tinta=MAD); torno(v + "gr", [(.26, 0), (.2, .07), (.26, .14), (0, .14)], 8, bisel=0, rot=(0, 90, 0), pos=(-.07, -5.45, 5.5), tinta=FER); tubo(v + "gc", [(0, -5.68, 5.5), (0, -5.68, 3.6)], .05, n=2, lados=4, tinta=tinta("corda", "#c2a878")); argola(v + "gg", .16, .05, pos=(0, -5.68, 3.42), lados=7, sec=4, tinta=FER)
def sino(v, h=5.0, w=5.0):
    """Frontao em sino com volutas."""
    P = [(w / 2, 0), (w / 2, h * .22), (w * .40, h * .30), (w * .30, h * .48), (w * .27, h * .72), (w * .17, h * .80), (w * .15, h * .92), (.0, h * 1.04)]; P = P + [(-a, b) for a, b in P[-2::-1]]; placa(v + "sp", P, .6, centro=False, bisel=0, tinta=TIJ); marco(v + "sm", P[1:-1], .02, .22, BR, fecha=False, dentro=.75, chanfro=.24); mover([x for x in pecas() if x.name == v + "sm"], pos=(0, -.3, 0)); torno(v + "so", [(.28, h * 1.02), (.14, h * 1.08), (.3, h * 1.16), (0, h * 1.28)], 8, bisel=0, tinta=PRA); [torno(f"{v}sv{s}", [(.42, 0), (.42, .75), (0, .75)], 9, bisel=0, rot=(-90, 0, 0), pos=(s * w * .45, -.42, h * .28), tinta=BR) for s in (-1, 1)]; JANP.poe(v + "s", pos=(0, -.31, h * .30))
with variante("SilverbrookTelhadoB", 27) as v:
    S = duas_aguas(v, 11.6, 8, 5.4, ARD, FOR, MOL, b=.5, bl=.25, p=1.1, sela=0, fi=7, tw=1.05, bico=.5, esp=.13, alto=.36, parede=TIJ); SI = Molde(lambda: sino("s")); SI.poe(v + "c", pos=(0, -3.75, 0), esc=1.15); LU = Molde(lambda: (sino("l", 3.4, 3.0), caixa("lc", (2.4, 3.0, 2.0), pos=(0, 2.0, 0), bisel=0, tinta=ARD)) ); [LU.poe(f"{v}{s}", pos=(s * 4.1, -3.7, .2), esc=.92) for s in (-1, 1)]; [JANP.em(f"{v}j{a}", Lado(a, 5.79, 8), 0, 1.5) for a in (90, 270)]
with variante("SilverbrookCupula", 38) as v:          # relogio da Casa de Leiloes: assenta na cumeeira
    pilar(v + "b", 0, 0, 4.2, 1.9, 1.75, BR, z=-1.6, bisel=.05); B = Blocos(v + "q", BR, bis=.06); MO = Molde(lambda: (torno("rb", [(1.25, 0), (1.25, .2), (1.02, .26), (1.02, .14), (0, .14)], 16, bisel=0, rot=(90, 0, 0), tinta=OURO), torno("rf", [(1.02, .16), (0, .17)], 16, bisel=0, rot=(90, 0, 0), tinta=MOL), *[caixa(f"rm{i}", (.09, .05, .24), pos=(math.sin(i * math.pi / 3) * .80, -.20, math.cos(i * math.pi / 3) * .80 - .12), rot=(0, 60 * i, 0), bisel=0, tinta=AZU) for i in range(6)], caixa("rp", (.12, .06, .66), pos=(0, -.24, -.05), bisel=0, tinta=AZU), mover(caixa("rq", (.12, .06, .50), pos=(0, 0, 0), bisel=0, tinta=AZU), rot=(0, 110, 0), pos=(0, -.24, 0))))
    for a in (0, 90, 180, 270): q = Lado(a, 1.78, 3.5); MO.em(f"{v}{a}", q, 0, .95, .04); B.em(q, 0, 2.45, 4.1, .3, .28)
    B.fim(); [torno(f"{v}c{i}", [(.28, 2.6), (.22, 2.8), (.2, 4.6), (.3, 4.8), (0, 4.8)], 8, bisel=0, pos=(x, y, 0), tinta=MOL) for i, (x, y) in enumerate(cantos(2.6, 2.6))]; caixa(v + "t", (3.7, 3.7, .34), pos=(0, 0, 4.8), bisel=.05, tinta=BR); torno(v + "s", [(.15, 4.7), (.2, 4.4), (.55, 3.5), (.75, 3.2), (.6, 3.2), (0, 3.6)], 9, bisel=0, tinta=OURO); chapeu(v, 1.55, 2.5, ARD, FOR, z=5.45, p=.8, b=.22, fi=5, tw=.9, esp=.12, ate=.95); torno(v + "p", [(.3, 7.45), (.12, 7.8), (.26, 8.1), (.08, 8.5), (0, 9.5)], 8, bisel=0, tinta=PRA)
with variante("SilverbrookChamine", 45) as v:
    corpo(v + "c", 1.3, 1.1, -2, 5.2, TIJ); B = Blocos(v + "b", BR, bis=.05)
    for q in lados(1.3, 1.1).values(): [B.em(q, 0, z, q.L + w, h, p) for z, h, p, w in ((3.0, .3, .22, .44), (2.65, .2, .1, .2), (.6, .22, .1, .2))]
    B.fim(); caixa(v + "t", (1.7, 1.5, .16), pos=(0, 0, 3.13), bisel=.04, tinta=BR); [torno(f"{v}p{x}", [(.2, 3.25), (.17, 4.3), (.26, 4.4), (.26, 4.55), (.13, 4.55), (0, 4.2)], 7, bisel=0, pos=(x, 0, 0), tinta=ARD) for x in (-.32, .32)]
with variante("SilverbrookSacada", 51.5) as v:
    caixa(v + "p", (4.6, 1.5, .24), pos=(0, -.75, 0), bisel=.05, tinta=BR); [mover(placa(f"{v}m{x}", [(0, 0), (0, -.9), (.3, -.8), (.55, -.35), (1.1, 0)], .28, centro=False, bisel=.03, tinta=BR), rot=(0, 0, -90), pos=(x, 0, 0)) for x in (-1.7, 1.7)]; [caixa(f"{v}r{i}", s, pos=p, bisel=0, tinta=FER) for i, (s, p) in enumerate((((4.5, .1, .12), (0, -1.42, 1.45)), ((.1, 1.4, .12), (-2.2, -.72, 1.45)), ((.1, 1.4, .12), (2.2, -.72, 1.45)), ((4.5, .08, .1), (0, -1.42, .45))))]; G = Molde(lambda: (caixa("gb", (.07, .07, 1.25), pos=(0, 0, .22), bisel=0, tinta=FER), argola("gr", .17, .035, pos=(0, 0, .95), lados=7, sec=4, tinta=FER))); [G.poe(f"{v}{i}", pos=(-2.1 + i * .6, -1.42, 0)) for i in range(8)]; FLO.poe(v, pos=(-1.1, -1.35, 1.35)); FLO.poe(v + "2", pos=(1.1, -1.35, 1.35))
with variante("SilverbrookPlaca", 57) as v:
    tubo(v + "b", [(0, .1, 0), (0, -2.1, 0)], .07, n=2, lados=5, tinta=FER); tubo(v + "c", [(0, .1, -1.0), (0, -.5, -.95), (0, -.9, -.5), (0, -.7, -.15), (0, -.45, -.35)], .05, n=8, lados=4, tinta=FER); [tubo(f"{v}f{y}", [(0, y, 0), (0, y, -.45)], .035, n=2, lados=4, tinta=FER) for y in (-.85, -1.65)]; c = [torno(v + "t", [(1.0, -.1), (1.0, .1), (0, .1)], 14, bisel=0, rot=(90, 0, 0), tinta=AZU)] + EMB.poe(v, pos=(0, -.1, 0), esc=1.1) + EMB.poe(v + "t", pos=(0, .1, 0), rot=(0, 0, 180), esc=1.1); mover(c, rot=(0, 0, 90), pos=(0, -1.25, -1.35)); torno(v + "o", [(.14, 0), (.1, .15), (0, .2)], 7, bisel=0, rot=(90, 0, 0), pos=(0, -2.1, 0), tinta=OURO)
entrega(PASTA, luz="#ffdca0", sem_chao=("SilverbrookAndarA", "SilverbrookAndarB", "SilverbrookTelhadoA", "SilverbrookTelhadoB", "SilverbrookCupula", "SilverbrookChamine", "SilverbrookSacada", "SilverbrookPlaca"), colunas=4)
