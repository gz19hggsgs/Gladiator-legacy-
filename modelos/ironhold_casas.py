"""Ironhold, cidade dos ferreiros: pedra escura, ferro rebitado e brasa."""
# IDEIA     a cidade inteira e uma armadura: as casas vestem elmos de chapa e respiram pelas chamines
# SILHUETA  telhado convexo de placas (elmo), pilares que abrem no pe, chamines enormes com anel de ferro
# CORES     60 basalto #6b6672 | 30 ferro #4a4853 e cobre velho #8a5638 | 10 brasa #ff8f3c
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urbe import *
familia("IronholdCasas", 111)
BLO = tinta("tijolo", "#67606a", tamanho=.9, cor2="#4b4652"); PED = tinta("pedra", "#7a7380", rachaduras=.4, cor2="#5b4f4e"); FER = tinta("metal", "#3b3a46", ferrugem=.15); CHA = tinta("metal", "#4d5162", ferrugem=.22); COB = tinta("metal", "#c0713c"); MAD = tinta("madeira", "#5b4236", veio=1.2); FOR = tinta("madeira", "#3f3230"); VID = tinta("vidro", "#ffab55", rug=.5, aceso=.65); CAR = tinta("pedra", "#2f2b31", rachaduras=.6); COU = tinta("couro", "#8a5638"); BRA = tinta("neon", "#ff8f3c"); TIJ = tinta("telha", "#9a5b45")
def f_jan(w=1.15, h=1.5, capuz=True):
    def f():
        C = vao(w, h, "arco", 4, .3); marco("jm", C, .24, .26, PED); vidro("jv", C, VID); L = Lado(0, 0, w); B = Blocos("jb", FER, bis=.02, irr=0, tom=.3); [B.em(L, x, h * .48, .10, h * .96, .12, y=.03) for x in (-w * .25, 0, w * .25)]; B.em(L, 0, h * .5, w, .10, .15, y=.03); B.em(L, 0, -.18, w + .75, .22, .40); B.fim()
        if capuz: loft("jc", [[(s * (w / 2 + .42), y, z) for y, z in ((.02, h + .62), (-.62, h + .22), (-.62, h + .10), (.02, h + .42))] for s in (-1, 1)], bisel=0, tinta=CHA)
    return f
JAN, JANP = Molde(f_jan()), Molde(f_jan(.9, 1.0, False))
def f_porta(w=2.1, h=3.6):
    def f():
        C = vao(w, h, "arco", 8, .8); vidro("pf", C, FOR); folha_tabuas("pt", C, 4, .14, MAD, y=.05); B = Blocos("pb", FER, bis=.04, irr=0, tom=.3); L = Lado(0, 0, w)
        for z in (.45, 1.7, 2.75): B.em(L, 0, z, w * .98, .34, .24); [B.em(L, x, z, .20, .20, .32, gira=45) for x in (-.75, -.25, .25, .75)]
        B.fim(); argola("pa", .20, .05, pos=(w * .28, -.32, 1.25), lados=6, sec=4, tinta=COB); A = Blocos("pr", PED, bis=.07, irr=.03, tom=1); arco_pedras(A, L, 0, 0, C, .62, .34); [A.em(L, s * (w / 2 + .30), z, .62 if i % 2 else .78, .78, .34) for s in (-1, 1) for i, z in enumerate((.42, 1.22, 2.02))]; A.fim()
    return f
POR = Molde(f_porta())
LAN = Molde(lambda: (lanterna("lt", 1.0, .28, "#4b4a57", "#ff9d4a", 4), tubo("lb", [(0, .6, .25), (0, .3, .25), (0, 0, .15), (0, 0, -.03)], .07, n=3, lados=4, tinta=FER)))
def engre(nome, r, n, t, esp=.2): P = [(math.cos(a) * r * k, math.sin(a) * r * k) for i in range(n) for a, k in ((math.tau * (i + d) / n, q) for d, q in ((-.27, .80), (-.17, 1), (.17, 1), (.27, .80)))]; return placa(nome, P, esp, centro=False, bisel=0, tinta=t)
def emblema():
    engre("eg", .85, 9, COB); torno("ec", [(.52, 0), (.52, .10), (0, .10)], 10, bisel=0, rot=(90, 0, 0), pos=(0, -.18, 0), tinta=FER); caixa("em", (.62, .16, .28), pos=(0, -.34, .12), bisel=.03, tinta=CHA); caixa("ek", (.12, .12, .62), pos=(0, -.34, -.42), bisel=0, tinta=MAD)
EMB = Molde(emblema)
def parede(v, W, D, H, portas=(), jan={}, base=True, quinas=True, band=True, oficina=False):
    w, d = W - .5, D - .5; L = lados(w, d)
    if not oficina: corpo(v + "c", w, d, 0, H, BLO)
    B = Blocos(v + "b", PED, bis=.09, irr=.05, tom=1.1); F = Blocos(v + "f", FER, bis=.04, irr=.01, tom=.4); n = round(H / .86); R = rnd(v)
    for k, q in L.items():
        if oficina and k == "f": continue
        livre = [(x - 1.15, x + 1.15) for x, z in jan.get(k, ())] + ([(x - 1.75, x + 1.75) for x in portas] if k == "f" else [])
        if base: B.fiada(q, 0, .95, .36, (1.3, 2.1), pula=[(x - 1.75, x + 1.75) for x in portas] if k == "f" else ())
        for i in range(1 if base else 0, n): B.fiada(q, i * H / n, H / n, .13, (1.2, 1.9), pula=livre, falha=.68, x0=-q.L / 2 + .6, x1=q.L / 2 - .6)
        if band: F.em(q, 0, H - .28, q.L + .3, .56, .24); m = round(q.L / 1.3); [F.em(q, -q.L / 2 + q.L * (i + .5) / m, H - .28, .24, .24, .36, gira=45) for i in range(m)]
        for i, (x, z) in enumerate(jan.get(k, ())): JAN.em(f"{v}j{k}{i}", q, x, z)
    B.fim(); F.fim()
    if quinas: P = Molde(lambda: (pilar_blocos("q", H - .1, .95 if base else .72, .58, PED), torno("qa", [(1.02, H * .55), (1.02, H * .55 + .34), (0, H * .55 + .34)], 4, bisel=0, rot=(0, 0, 45), tinta=FER))); [P.poe(f"{v}{i}", pos=(x, y, 0), rot=(0, 0, 90 * i)) for i, (x, y) in enumerate(cantos(w - .5, d - .5))]
    for p in portas: POR.em(v, L["f"], p, .32); degraus(v, L["f"], p, 2.7, 2, .17, .8, PED)
    return L
with variante("IronholdTerreoA", -58) as v:
    L = parede(v, 8, 8, HT, [-1.3], {"f": [(2.05, 2.3)], "d": [(0, 2.3)], "e": [(0, 2.3)], "t": [(0, 2.3)]}); LAN.em(v, L["f"], .55, 4.6, .6); tubo(v + "tb", [L["d"].p(2.6, .9, .25), L["d"].p(2.6, 4.3, .25), L["d"].p(2.5, 4.9, .3), L["d"].p(1.6, 5.1, .3), L["d"].p(1.0, 5.15, -.1)], .20, n=8, lados=7, tinta=COB); [torno(f"{v}tr{z}", [(.30, 0), (.30, .2), (0, .2)], 7, bisel=0, pos=L["d"].p(2.6, z, .25), tinta=FER) for z in (1.2, 3.8)]
with variante("IronholdTerreoB", -44) as v:
    L = parede(v, 12, 8, HT, [0], {"f": [(-3.8, 2.3), (3.8, 2.3)], "d": [(0, 2.3)], "e": [(0, 2.3)], "t": [(-3, 2.3), (3, 2.3)]}); [LAN.em(f"{v}{s}", L["f"], s * 2.15, 4.5, .6) for s in (-1, 1)]; EMB.em(v, L["f"], 0, 5.05, .15, esc=.85)
with variante("IronholdOficina", -30) as v:          # forja aberta
    cava(v, 11.5, 7.5, HT, tinta("tijolo", "#8d7468", tamanho=.9, cor2="#6a5650"), tinta("pedra", "#8d8583", rachaduras=.4), teto=FOR); L = parede(v, 12, 8, HT, (), {"d": [(0, 2.3)], "e": [(0, 2.3)], "t": [(0, 2.3)]}, oficina=True); q = L["f"]; F = Blocos(v + "fv", MAD, bis=.06); F.em(q, 0, HT - .45, 11.4, .85, .3, tras=.4); [F.viga(q, (s * 4.6, 3.9), (s * 3.3, 5.2), .42, .22, tras=.2) for s in (-1, 1)]; F.fim(); cravos(v + "fc", q, [-4, -2, 0, 2, 4], HT - .45, FER, .18, .4)
    # fornalha de pedra com coifa
    o = [pilar(v + "fb", 0, 0, 1.9, 1.75, 1.6, PED), caixa(v + "fk", (2.7, 2.7, .25), pos=(0, 0, 1.82), bisel=.05, tinta=CAR), torno(v + "fh", [(2.45, 3.5), (2.5, 3.8), (1.0, 5.3), (.9, 5.75), (0, 5.75)], 4, bisel=.04, rot=(0, 0, 45), tinta=CHA)] + [pilar(f"{v}fp{i}", x, y, 1.7, .22, .2, PED, z=1.9, bisel=0) for i, (x, y) in enumerate(cantos(2.7, 2.7))]; mover(o, pos=(-3.2, 1.3, .3)); R = rnd(v)
    for i in range(7): pedra(f"{v}br{i}", (.75, .7, .45), pos=(-3.2 + R.uniform(-.8, .8), 1.3 + R.uniform(-.8, .8), 2.32), cortes=6, bisel=0, tinta=CAR)
    for i in range(5): pedra(f"{v}bl{i}", (.55, .55, .42), pos=(-3.2 + R.uniform(-.7, .7), 1.1 + R.uniform(-.7, .6), 2.48), cortes=6, bisel=0, tinta=BRA, grupo="Luz")
    bigorna = lambda p: mover([caixa(v + "bt", (1.0, .8, .9), pos=(0, 0, 0), afinar=.9, bisel=.05, tinta=MAD), loft(v + "bg", [[(x, y * a, .9 + z) for y, z in ((-.28, b), (.28, b), (.28, c), (-.28, c))] for x, a, b, c in ((-.95, .15, .52, .66), (-.45, .9, .36, .68), (.5, 1, .34, .68), (.62, 1, .44, .68))], bisel=.03, tinta=FER), caixa(v + "bb", (.8, .5, .36), pos=(.05, 0, .88), afinar=.7, bisel=.03, tinta=FER)], pos=p); bigorna((-.2, -.6, .3))
    torno(v + "bq", [(.55, 0), (.68, .6), (.62, 1.2), (.52, 1.2), (.50, .95), (0, .95)], 9, bisel=.03, pos=(1.6, .3, .3), tinta=MAD); [torno(f"{v}ba{z}", [(r, z), (r, z + .14), (0, z + .14)], 9, bisel=0, pos=(1.6, .3, .3), tinta=FER) for z, r in ((.18, .66), (.82, .72))]; torno(v + "bw", [(.51, 1.0), (0, 1.02)], 9, bisel=0, pos=(1.6, .3, .3), tinta=tinta("liquido", "#3f7f8a", bolhas=0))
    caixa(v + "mm", (3.0, 1.2, .2), pos=(3.9, 2.3, 1.7), bisel=.04, tinta=MAD); [caixa(f"{v}mp{x}", (.25, 1.0, 1.4), pos=(3.9 + x, 2.3, .3), bisel=0, tinta=MAD) for x in (-1.2, 1.2)]; [caixa(f"{v}li{i}", (.7, .32, .22), pos=(3.0 + .42 * (i % 3) * 1.0, 2.3 + .05 * i, 1.9 + .22 * (i // 3)), rot=(0, 0, 90), afinar=(.85, .8), bisel=.03, tinta=COB if i % 2 else CHA) for i in range(5)]
    f = [loft(v + "fo", [[(x, y * a, z * a) for y, z in ((-.7, -.15), (.7, -.15), (.7, .15), (-.7, .15))] for x, a in ((-1.0, .25), (-.5, .9), (.7, 1))], bisel=.03, tinta=COU), caixa(v + "ft", (1.5, 1.5, .12), pos=(.0, 0, .2), rot=(0, -12, 0), bisel=.02, tinta=MAD)]; mover(f, rot=(0, 0, 200), pos=(-.6, 2.3, 1.9)); caixa(v + "fs", (.5, .9, 1.5), pos=(-.3, 2.3, .3), bisel=0, tinta=MAD); EMB.em(v, q, 0, HT - .35, .45, esc=.9); LAN.em(v, L["f"], 3.9, 5.0, -.5)
with variante("IronholdAndarA", -16.5) as v: L = parede(v, 8, 8, HA, (), {"f": [(-1.7, 1.5), (1.7, 1.5)], "d": [(0, 1.5)], "e": [(0, 1.5)], "t": [(0, 1.5)]}, base=False)
with variante("IronholdAndarB", -4) as v:
    L = parede(v, 12, 8, HA, (), {"f": [(-3.4, 1.5), (3.4, 1.5)], "d": [(0, 1.5)], "e": [(0, 1.5)], "t": [(-3, 1.5), (3, 1.5)]}, base=False); C = vao(2.2, 2.2, "redonda", 8); o = [vidro(v + "ov", C, VID), marco(v + "om", C, .34, .3, PED)]; engr = engre(v + "og", 1.02, 10, FER, .12); mover(engr, pos=(0, -.06, 1.1)); mover(o + [engr], pos=L["f"].p(0, 1.3))
def elmo(v, W, D, h, topo, crista):
    quatro_aguas(v, W - .2, D - .2, h, CHA, FOR, FER, b=.35, p=.78, canto=0, topo=topo, fi=4, tw=2.1, esp=.13, raio=.24, ponta=False); caixa(v + "tp", (topo[0] * 2 + .5, topo[1] * 2 + .5, .35), pos=(0, 0, h - .18), bisel=.06, tinta=FER)
    L = lados(W + .3, D + .3)
    for k, q in L.items(): B = Blocos(f"{v}ab{k}", FER, bis=.04, irr=0, tom=.3); z = -.36; B.em(q, 0, z, q.L + .2, .34, .14, tras=.2); [B.em(q, -q.L / 2 + q.L * (i + .5) / round(q.L / 1.6), z, .20, .20, .25, gira=45) for i in range(round(q.L / 1.6))]; B.fim()
with variante("IronholdTelhadoA", 9) as v:
    elmo(v, 8, 8, 4.0, (1.0, 1.0), 0); torno(v + "r", [(1.1, 3.9), (.9, 4.5), (1.15, 4.6), (1.15, 4.75), (.2, 5.5), (.12, 6.3), (0, 6.5)], 8, bisel=0, tinta=COB); [torno(f"{v}rv{i}", [(.12, 0), (.12, .5), (0, .5)], 4, bisel=0, pos=graus(i * 90 + 22, .98, 4.02), tinta=BRA, grupo="Luz") for i in range(4)]
with variante("IronholdTelhadoB", 23) as v:
    elmo(v, 12, 8, 4.0, (3.0, 1.0), 0)
    for s in (-1, 1): loft(f"{v}cr{s}", [[(s * (x + a * .12), y, z) for a, y, z in ((-1, -w, 3.9), (1, -w, 3.9), (1, -w * .6, 3.9 + h), (-1, -w * .6, 3.9 + h), (-1, w * .6, 3.9 + h), (1, w * .6, 3.9 + h), (1, w, 3.9), (-1, w, 3.9))][:4] for x, w, h in ((3.3, .5, .2), (2.6, .5, 1.0))], bisel=0, tinta=COB) if False else None
    placa(v + "cr", [(-3.4, 4.0), (-3.2, 5.1), (-2.2, 5.45), (0, 5.0), (2.2, 5.45), (3.2, 5.1), (3.4, 4.0)], .34, centro=False, bisel=.05, pos=(0, -.17, 0), tinta=COB); [torno(f"{v}vt{x}", [(.55, 3.9), (.5, 4.5), (.8, 4.6), (.1, 5.2), (0, 5.2)], 8, bisel=0, pos=(x, .65, 0), tinta=FER) for x in (-1.6, 1.6)]
    for x in (-2.6, 2.6):        # janelas de ventilacao em brasa
        o = [caixa(f"{v}lc{x}", (1.7, 2.2, 1.6), pos=(0, 1.1, 0), bisel=0, tinta=CHA), loft(f"{v}lt{x}", [[(s * 1.05, y, z) for y, z in ((2.2, 1.95), (-.3, 1.55), (-.3, 1.8), (2.2, 2.2))] for s in (-1, 1)], bisel=0, tinta=FER), vidro(f"{v}lv{x}", vao(1.1, 1.0), VID, y=-.02)]; B = Blocos(f"{v}lb{x}", FER, bis=.02, irr=0); [B.em(Lado(0, 0, 1), 0, z, 1.25, .14, .18) for z in (.12, .42, .72, 1.0)]; o.append(B.fim()); mover(o[2:3] + o[3:], pos=(0, 0, .3)); mover(o, pos=(x, -3.55, 1.0))
with variante("IronholdChamine", 33) as v:
    pilar(v + "c", 0, 0, 9.6, 1.25, .82, BLO, z=-2, bisel=0); B = Blocos(v + "b", PED, bis=.07, irr=.04, tom=1.1)
    for k in range(4):
        for i in range(11):
            z = -1.6 + i * .86; r = 1.25 - .43 * max(0, (z + 2) / 9.6) + .01
            if i in (0, 10) or rnd(v, k, i).random() < .55: B.em(Lado(k * 90, r, r * 2), rnd(v, i, k).uniform(-.25, .25) * (i not in (0, 10)), z, r * 1.3, .78, .12)
    B.fim(); [torno(f"{v}a{z}", [(r, z), (r, z + .36), (0, z + .36)], 4, bisel=0, rot=(0, 0, 45), tinta=FER) for z, r in ((2.2, 1.66), (5.6, 1.42))]; torno(v + "t", [(1.25, 7.4), (1.72, 7.7), (1.72, 8.15), (1.5, 8.3), (1.05, 8.3), (1.0, 7.9), (0, 7.9)], 4, bisel=.05, rot=(0, 0, 45), tinta=PED); torno(v + "f", [(.95, 7.95), (.6, 8.12), (0, 8.15)], 4, bisel=0, rot=(0, 0, 45), tinta=BRA, grupo="Luz"); [pilar(f"{v}p{i}", x, y, .8, .2, .16, FER, z=8.2, bisel=0) for i, (x, y) in enumerate(cantos(1.9, 1.9))]; torno(v + "g", [(1.5, 8.95), (1.5, 9.1), (0, 9.7)], 4, bisel=0, rot=(0, 0, 45), tinta=FER)
with variante("IronholdFornalha", 42) as v:          # alto-forno da fundicao
    torno(v + "c", [(4.3, 0), (4.1, 1.0), (3.6, 1.3), (3.3, 6), (2.7, 9.5), (2.2, 11.6), (2.5, 12.2), (2.5, 12.8), (1.9, 12.9), (1.7, 12.3), (0, 12.3)], 12, bisel=0, rot=(0, 0, 15), tinta=BLO); B = Blocos(v + "b", PED, bis=.09, irr=.05, tom=1.1); rz = lambda z: np.interp(z, (1.3, 6, 9.5, 11.6), (3.6, 3.3, 2.7, 2.2)) * .966
    for k in range(12):
        B.em(Lado(k * 30, 3.98, 2), 0, .5, 2.15, 1.0, .24); B.em(Lado(k * 30, 2.42, 1), 0, 12.45, 1.25, .7, .2)
        for i in range(11):
            z = 1.8 + i * .9
            if rnd(v, k, i).random() < .36 and not (k in (11, 0, 1) and z < 5.6): B.em(Lado(k * 30, rz(z), 1), 0, z, rz(z) * .48, .82, .15)
    for z in (6.2, 9.6): torno(f"{v}an{z}", [(rz(z) * 1.035 + .28, z), (rz(z) * 1.035 + .24, z + .5), (0, z + .5)], 12, bisel=0, rot=(0, 0, 15), tinta=FER); [cravos(f"{v}cv{z}{k}", Lado(k * 30, rz(z) + .30, 1), [0], z + .25, COB, .16, .14) for k in range(12)]
    C = vao(3.2, 3.4, "arco", 8); q = Lado(0, 3.55, 3.2); arco_pedras(B, q, 0, .3, C, .85, .55); [B.em(q, s * 2.0, z, .85, .9, .55) for s in (-1, 1) for z in (.75, 1.65)]; B.fim(); o = vidro(v + "bo", C, CAR); mover(o, pos=q.p(0, .3, .12)); C2 = vao(2.1, 2.3, "arco", 6); g = vidro(v + "fo", C2, BRA, grupo="Luz"); mover(g, pos=q.p(0, .5, .22)); F = Blocos(v + "gr", FER, bis=.03, irr=0); [F.em(q, x, 1.7, .16, 2.6, .12, y=.30) for x in (-.7, 0, .7)]; F.em(q, 0, 1.7, 2.3, .18, .16, y=.30); F.fim()
    # calha de metal derretido
    loft(v + "ca", [[(x, y, z + h) for x, z in ((-.75, .15), (.75, .15), (.75, .75), (.5, .75), (.4, .5), (-.4, .5), (-.5, .75), (-.75, .75))] for y, h in ((-3.7, .2), (-5.6, -.1))], bisel=.03, tinta=CAR); caixa(v + "me", (.84, 2.0, .12), pos=(0, -4.7, .58), rot=(9, 0, 0), bisel=0, tinta=BRA, grupo="Luz"); torno(v + "mt", [(1.5, 0), (1.35, .55), (1.1, .55), (1.0, .3), (0, .3)], 10, bisel=.04, pos=(0, -6.6, 0), tinta=CAR); torno(v + "mp", [(1.05, .42), (0, .46)], 10, bisel=0, pos=(0, -6.6, 0), tinta=BRA, grupo="Luz"); torno(v + "tb", [(1.75, 12.45), (.9, 12.7), (0, 12.75)], 10, bisel=0, tinta=BRA, grupo="Luz")
    for s in (-1, 1): tubo(f"{v}tu{s}", [(s * 4.6, .8, .2), (s * 4.7, .8, 5.5), (s * 4.4, .8, 7.0), (s * 2.6, .5, 7.6)], .42, n=8, lados=8, tinta=COB); [torno(f"{v}tf{s}{z}", [(.58, 0), (.58, .3), (0, .3)], 8, bisel=0, pos=(s * 4.64, .8, z), tinta=FER) for z in (.2, 3.0, 5.2)]
with variante("IronholdPlaca", 52) as v:
    tubo(v + "b", [(0, .1, 0), (0, -2.2, 0)], .12, n=2, lados=4, ponta="reta", tinta=FER); tubo(v + "c", [(0, .1, -1.0), (0, -1.3, -.05)], .08, n=2, lados=4, tinta=FER); [corrente(f"{v}k{y}", [(0, y, -.05), (0, y, -.65)], tinta=FER) if False else tubo(f"{v}k{y}", [(0, y, 0), (0, y, -.6)], .05, n=2, lados=4, tinta=FER) for y in (-.6, -1.7)]
    c = [placa(v + "t", [(-.95, .6), (.95, .6), (.95, -.5), (.45, -.95), (-.45, -.95), (-.95, -.5)], .2, centro=False, bisel=.05, pos=(0, .1, 0), tinta=CHA)]; [c.extend(EMB.poe(f"{v}{s}", pos=(0, -.08 * s, -.1), rot=(0, 0, 0 if s > 0 else 180), esc=.85)) for s in (1, -1)]; mover(c, rot=(0, 0, 90), pos=(0, -1.15, -1.15))
with variante("IronholdTelheiro", 60) as v:
    S0 = agua(8, 7.0, 1.3, .35, .3, 1.0, 0); S = lambda u, t: S0(u, t) + Vector((0, 0, 4.4)); telhas(v + "t", S, lambda t: 8.6, 2, 2.1, CHA, esp=.13, jit=.02); laje(v + "f", S, FOR, 3, 1); caixa(v + "p", (8, 3.6, .3), pos=(0, -1.8, 0), bisel=.05, tinta=PED); caixa(v + "v", (8.2, .42, .42), pos=(0, -3.2, 4.0), bisel=.05, tinta=FER)
    for x in (-3.6, 0, 3.6): pilar(f"{v}c{x}", x, -3.2, 3.8, .34, .24, FER, z=.28); [tubo(f"{v}m{x}{s}", [(x, -3.2, 3.0), (x + s * 1.0, -3.2, 4.0)], .11, n=2, lados=4, tinta=FER) for s in ((1,) if x < 0 else (-1,) if x > 0 else (-1, 1))]
    LAN.poe(v, pos=(0, -3.75, 3.9))
entrega(PASTA, luz="#ff8f3c", clarao=.6, sem_chao=("IronholdAndarA", "IronholdAndarB", "IronholdTelhadoA", "IronholdTelhadoB", "IronholdChamine", "IronholdPlaca"), colunas=4)
