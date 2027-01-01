"""Valdora: muralha, portao, ponte, fonte e mobiliario de rua."""
# IDEIA     a muralha e mais posto de boas-vindas do que defesa: telhadinhos de cobre, bandeiras, lampioes acesos para quem chega tarde da estrada
# CORES     pedra lavanda do bioma, madeira quente, cobre e salvia
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urbe import *
familia("ValdoraUrbano", 102)
BLO = tinta("tijolo", "#8f8a9c", tamanho=.95, cor2="#6d6878"); PED = tinta("pedra", "#99939f", musgo=.25, cor2=MUSGO, rachaduras=.3); PIS = tinta("pedra", "#a39b98", rachaduras=.25); VIG = tinta("madeira", "#6b4939", veio=1.3); TAB = tinta("madeira", "#8f6547", veio=1.1); TEL = tinta("telha", "#b4623f", musgo=.10, cor2="#7d8a4e"); FOR = tinta("madeira", "#5a4036"); FER = tinta("metal", "#45434f"); TEC = tinta("tecido", "#3f7c78"); CRE = tinta("tecido", "#eadfc4"); SAL = tinta("tecido", "#6f9068"); OURO = tinta("ouro", "#d9a24c"); AGUA = tinta("liquido", "#3f9aa0", bolhas=0)
LAN = Molde(lambda: lanterna("lt", h=1.1, r=.30))
def estrela(nome, r, tinta_, esp=.10):
    P = []
    for i in range(16): a = math.pi / 2 + i * math.pi / 8; q = r * ((1, .30, .62, .30)[i % 4]); P.append((math.cos(a) * q, math.sin(a) * q))
    return placa(nome, P, esp, centro=False, bisel=0, tinta=tinta_)
EST = Molde(lambda: estrela("rosa", .62, OURO))       # rosa dos ventos: simbolo de Valdora
def band(): pano("bd", 1.7, 3.6, TEC, ponta=.28, onda=.07, nu=4, nv=4); o = estrela("be", .55, OURO, .06); mover(o, pos=(0, -.10, -1.5)); caixa("bv", (2.1, .14, .14), pos=(0, 0, -.05), bisel=0, tinta=VIG)
BAN = Molde(band)

with variante("ValdoraMuralha", -44) as v:
    L = paredao(v, 12, 2.6, 0, 7.4, BLO, PED, falha=.62); B = Blocos(v + "x", PED, bis=.08, irr=.04); T = Blocos(v + "m", VIG, bis=.05)
    for k in "ft": B.fiada(L[k], 7.1, .5, .42, (1.5, 2.4)); q = Lado(L[k].a, 1.72, 12); ameias(B, q, 7.6, 4, 1.7, 1.25, 0, tras=0); [caixa(f"{v}am{k}{i}", (1.7, .62, 1.3), pos=q.p(-4.5 + 3 * i, 7.55, -.31), rot=(0, 0, q.a), bisel=.06, tinta=PED) for i in range(4)]; [T.em(L[k], x, 6.75, .34, .36, .8) for x in (-5, -3, -1, 1, 3, 5)]
    B.fim(); T.fim(); caixa(v + "ps", (12, 3.5, .3), pos=(0, 0, 7.35), bisel=0, tinta=TAB); hera(v + "h", L["f"], [(-4.2, 1, 1), (-4.6, 2.4, .9), (-3.9, 3.8, .8), (-4.4, 5.2, .6)], 34, comp=.8)
with variante("ValdoraMuralhaTorre", -32) as v:
    torno(v + "c", [(3.5, 0), (3.15, 1.2), (3.0, 9.6), (3.5, 10.3), (3.5, 10.7), (0, 10.7)], 12, bisel=0, rot=(0, 0, 15), tinta=BLO); B = Blocos(v + "b", PED, bis=.08, irr=.04, tom=1.1)
    for k in range(12):
        q = Lado(k * 30, 2.98, 1.62); w = Lado(k * 30, 3.12, 1.7); B.em(Lado(k * 30, 3.40, 1.8), 0, .5, 1.75, .95, .16)
        for i in range(9):
            if rnd(v, k, i).random() < .36: B.em(q, 0, 1.6 + i * .9, 1.45, .84, .14)
        B.em(Lado(k * 30, 3.42, 1.8), 0, 10.45, 1.75, .5, .22)
    for k in range(6): caixa(f"{v}am{k}", (1.5, .6, 1.2), pos=Lado(k * 60, 3.25, 1).p(0, 10.65), rot=(0, 0, k * 60), bisel=.06, tinta=PED); tubo(f"{v}pl{k}", [graus(k * 60, 2.75, 10.6), graus(k * 60, 2.75, 13.4)], .17, n=2, lados=6, ponta="reta", tinta=VIG)
    B.fim(); chapeu(v, 3.35, 4.6, TEL, FOR, z=13.3, p=1.35, b=.75, fi=5, tw=1.25, bico=0, torto=(.3, 0)); tubo(v + "ma", [(.3, 0, 17.6), (.3, 0, 20.2)], .07, n=2, lados=5, tinta=FER); pano(v + "bn", 2.2, 1.1, TEC, pos=(1.45, 0, 20.1), onda=.2); torno(v + "pn", [(.3, 17.3), (.16, 18.0), (0, 18.2)], 7, bisel=0, pos=(.3, 0, 0), tinta=OURO)
    for a in (0, 90, 180, 270): q = Lado(a, 3.0, 2); C = vao(.5, 1.7); o = [vidro(f"{v}s{a}", C, tinta("pedra", "#35313e")), marco(f"{v}sm{a}", C, .16, .22, PED)]; mover(o, rot=(0, 0, a), pos=q.p(0, 6.2, .02))
with variante("ValdoraPortao", -17.5) as v:
    C = passagem(v + "ar", 8, 4.2, 9.2, 5.2, 7.2, "arco", BLO, n=10); B = Blocos(v + "b", PED, bis=.08, irr=.05, tom=1.1); q = Lado(0, 2.1, 8)
    for a in (0, 180): q = Lado(a, 2.1, 8); arco_pedras(B, q, 0, 0, C, .95, .30); [B.fiada(q, z, .5, .34, (1.3, 2.2)) for z in (8.95,)]; [B.em(q, s * 3.0, i * .78 + .4, .8 if i % 2 else 1.05, .74, .24) for s in (-1, 1) for i in range(6)]
    for s in (-1, 1):       # duas torres gemeas
        x = s * 5.9; torno(f"{v}t{s}", [(2.75, 0), (2.45, 1.0), (2.35, 11.6), (2.8, 12.2), (0, 12.2)], 10, bisel=0, pos=(x, 0, 0), rot=(0, 0, 18), tinta=BLO)
        for k in range(10):
            B.em(Lado(k * 36, 2.62, 1, (x, 0)), 0, .42, 1.6, .8, .14); B.em(Lado(k * 36, 2.68, 1, (x, 0)), 0, 11.95, 1.65, .5, .22)
            for i in range(11):
                if rnd(v, s, k, i).random() < .28: B.em(Lado(k * 36, 2.36, 1, (x, 0)), 0, 1.4 + i * .92, 1.3, .84, .13)
        chapeu(f"{v}{s}", 2.75, 5.6, TEL, FOR, c=(x, 0), z=12.3, p=1.45, b=.75, fi=6, tw=1.2, bico=0, torto=(s * .35, 0)); torno(f"{v}pn{s}", [(.3, 17.4), (.15, 18.2), (.22, 18.45), (0, 18.9)], 7, bisel=0, pos=(x + s * .35, 0, 0), tinta=OURO); BAN.poe(f"{v}{s}", pos=(x, -2.65, 9.6))
        C2 = vao(.9, 1.7, "arco", 6); o = [vidro(f"{v}j{s}", C2, tinta("vidro", "#ffd48a", rug=.5, aceso=.6)), marco(f"{v}jm{s}", C2, .18, .24, PED)]; mover(o, pos=(x, -2.38, 10.0 - 3.9 - 1.9)); LAN.poe(f"{v}l{s}", pos=(s * 3.2, -2.85, 6.6)); tubo(f"{v}lb{s}", [(s * 3.2, -2.1, 6.3), (s * 3.2, -2.5, 6.75), (s * 3.2, -2.85, 6.6)], .07, n=4, lados=5, tinta=FER)
    # passarela coberta sobre o arco
    corpo(v + "ps", 7.6, 3.6, 9.2, 2.4, tinta("pedra", "#ead6b4", rachaduras=.2)); E = Blocos(v + "e", VIG, bis=.05)
    for a in (0, 180): q = Lado(a, 1.8, 7.6); enxaimel(E, q, 9.25, 11.6, [-1.3, 1.3]); [E.viga(q, (s * 3.2, 9.7), (s * 1.6, 11.2), .3, .11) for s in (-1, 1)]; C3 = vao(1.3, 1.0); o = [vidro(f"{v}w{a}", C3, tinta("vidro", "#ffd48a", rug=.5, aceso=.6)), marco(f"{v}wm{a}", C3, .14, .2, VIG)]; mover(o, rot=(0, 0, a), pos=q.p(0, 9.95))
    E.fim(); B.fim(); S0 = agua(7.0, 3.6, 2.6, .7, .2, 1.2, .1); M = Molde(lambda: (telhas("tp", S0, lambda t: 7.4, 4, 1.2, TEL), laje("tf", S0, FOR, 2, 2))); [M.poe(f"{v}tp{a}", pos=(0, 0, 11.6), rot=(0, 0, a)) for a in (0, 180)]; EST.poe(v, pos=(0, -2.5, 8.55), esc=1.25)
with variante("ValdoraPortaoFolha", -6.5) as v:          # pivo na dobradica; duas folhas fecham o arco
    C = vao(5.2, 7.2, "arco", 10); H = [(x + 2.6, z) for x, z in C if x <= .001][::-1]; n = 4; B = Blocos(v + "t", TAB, bis=.05, irr=.01); q = Lado(0, .12, 1); q2 = Lado(180, .12, 1)
    for i in range(n): x = 2.56 * (i + .5) / n; h = altura_em([(a + 2.6, b) for a, b in C], x - .25) - .12; B.em(q, x, h / 2, 2.56 / n - .03, h, .13, tras=.12); B.em(q2, -x, h / 2, 2.56 / n - .03, h, .13, tras=.12)
    B.fim(); F = Blocos(v + "f", FER, bis=.04, irr=.01, tom=.4)
    for z in (1.0, 3.0, 5.0): F.em(q, 1.2, z, 2.3, .34, .22); F.em(q2, -1.2, z, 2.3, .34, .22); [F.em(q, x, z, .22, .22, .30, gira=45) for x in (.4, 1.2, 2.0)]
    F.fim()
with variante("ValdoraPoste", -1) as v:
    torno(v + "b", [(.62, 0), (.62, .25), (.45, .35), (.40, .85), (0, .9)], 6, bisel=.04, tinta=PED); tubo(v + "p", [(0, 0, .6), (.03, 0, 3), (-.02, 0, 5.9), (0, 0, 7.0)], [.19, .16, .14, .11], n=5, lados=6, ponta="reta", tinta=VIG); tubo(v + "r", [(-.1, 0, 6.2), (.5, 0, 6.75), (1.25, 0, 6.6), (1.5, 0, 6.25)], [.10, .09, .07, .05], n=6, lados=5, tinta=FER); LAN.poe(v, pos=(1.5, 0, 6.3), esc=1.15)
    for z in (1.1, 5.7): torno(f"{v}a{z}", [(.24, z), (.24, z + .2), (0, z + .2)], 6, bisel=0, tinta=FER)
    torno(v + "pt", [(.17, 6.95), (.12, 7.2), (0, 7.5)], 6, bisel=0, tinta=OURO); o = pano(v + "bn", .95, 1.9, SAL, ponta=-.25, onda=.05, nu=2, nv=3); mover(o, pos=(-.75, 0, 5.75)); tubo(v + "br", [(-.02, 0, 5.75), (-1.35, 0, 5.75)], .05, n=2, lados=4, tinta=FER)
with variante("ValdoraCerca", 5) as v:
    R = rnd(v)
    for x in (-2, 2): caixa(f"{v}p{x}", (.36, .36, 2.1), pos=(x, 0, -.15), rot=(R.uniform(-2, 2), R.uniform(-2, 2), 0), afinar=.85, bisel=.05, tinta=VIG); torno(f"{v}t{x}", [(.28, 1.88), (.22, 2.05), (0, 2.25)], 4, bisel=0, rot=(0, 0, 45), pos=(x, 0, 0), tinta=TEL)
    for i in range(6): x = -1.55 + i * .62; h = 1.55 + R.uniform(-.1, .1); placa(f"{v}r{i}", [(-.2, .12), (-.2, h - .2), (0, h), (.2, h - .2), (.2, .12)], .12, centro=False, bisel=0, pos=(x, -.06, 0), rot=(0, R.uniform(-2, 2), 0), tinta=TAB)
    [caixa(f"{v}t{z}", (4, .14, .2), pos=(0, .07, z), bisel=0, tinta=VIG) for z in (.45, 1.15)]
with variante("ValdoraBanco", 11) as v:
    for x in (-1.25, 1.25): placa(f"{v}l{x}", [(-.5, 0), (-.42, .8), (.38, .8), (.55, 1.95), (.75, 1.95), (.62, .7), (.68, 0), (.42, 0), (.3, .5), (-.25, .5), (-.28, 0)], .24, centro=False, bisel=.03, rot=(0, 0, 90), pos=(x, 0, 0), tinta=VIG)
    [caixa(f"{v}a{i}", (3.1, .30, .12), pos=(0, -.33 + i * .33, .8), rot=(0, 0, (-.6, .4, -.3)[i]), bisel=.03, tinta=TAB) for i in range(3)]; [caixa(f"{v}e{i}", (3.1, .12, .34), pos=(0, .50 + i * .07, 1.15 + i * .42), rot=(-9, 0, 0), bisel=.03, tinta=TAB) for i in range(2)]
with variante("ValdoraFonte", 18.5) as v:
    def anel(n, r0, r1, h, t, k=8): return torno(n, [(r0, 0), (r0, h * .8), (r0 + .15, h), (r1, h), (r1, .1)], k, bisel=.05, oco=True, rot=(0, 0, 180 / k), tinta=t)
    torno(v + "d", [(4.2, 0), (4.1, .32), (0, .34)], 8, bisel=.05, rot=(0, 0, 22.5), tinta=PIS); o = anel(v + "b", 3.3, 2.75, 1.25, PED); mover(o, pos=(0, 0, .3)); torno(v + "a", [(2.8, 1.15), (0, 1.17)], 8, bisel=0, rot=(0, 0, 22.5), tinta=AGUA); B = Blocos(v + "bl", PED, bis=.07, tom=1.2); [B.fiada(Lado(k * 45, 3.05, 2.5), .35, .8, .16, (.7, 1.2)) for k in range(8)]; B.fim()
    torno(v + "c", [(.95, .9), (.75, 1.5), (.48, 1.8), (.42, 3.0), (.65, 3.3), (1.5, 3.65), (1.62, 3.95), (1.42, 3.95), (0, 3.7)], 10, bisel=.03, tinta=PED); torno(v + "a2", [(1.44, 3.86), (0, 3.9)], 10, bisel=0, tinta=AGUA); torno(v + "c2", [(.35, 3.6), (.26, 4.6), (.45, 4.8), (.40, 5.0), (0, 5.05)], 8, bisel=.02, tinta=PED)
    # globo de bronze com a rosa dos ventos: de onde parte toda viagem
    organico(v + "gl", [bola((0, 0, 5.85), .78)], triangulos=150, tinta=tinta("metal", "#4f8a82")); [argola(f"{v}an{i}", 1.05, .07, pos=(0, 0, 5.85), rot=r, lados=16, sec=4, tinta=OURO) for i, r in enumerate(((0, 23, 0), (90, 0, 0), (0, 23, 90)))]; EST.poe(v, pos=(0, 0, 7.55), esc=1.1); J = tinta("vidro", "#bfeaea", rug=.1)
    for i in range(4): a = i * 90 + 45; tubo(f"{v}j{i}", [graus(a, 1.45, 3.85), graus(a, 1.8, 3.9), graus(a, 2.05, 3.0), graus(a, 2.15, 1.15)], [.09, .12, .13, .16], n=5, lados=5, tinta=J)
with variante("ValdoraPonte", 33) as v:
    # arco de pedra que vence 24 studs; o tabuleiro comeca e termina em z = 0
    n = 10; f = lambda x: 1.7 * math.cos(x / 6.4 * math.pi / 2) ** 1.2 if abs(x) < 6.4 else 0; X = [-6.6 + 13.2 * i / n for i in range(n + 1)]; P = [(x, f(x)) for x in X] + [(6.6, -2.2)] + [(4.4 * math.cos(a), -2.2 + 2.9 * math.sin(a)) for a in (math.pi * i / 10 for i in range(11))] + [(-6.6, -2.2)]; o = placa(v + "c", P, 4.6, centro=False, bisel=0, tinta=BLO); o["f_peso_uv"] = .7
    B = Blocos(v + "b", PED, bis=.08, irr=.04, tom=1.1); S = Blocos(v + "s", PIS, bis=.06, irr=.04, tom=1.1)
    for a in (0, 180):
        q = Lado(a, 2.3, 13); C = [(4.4 * math.cos(t), -2.2 + 2.9 * math.sin(t)) for t in (math.pi * i / 10 for i in range(11))]; arco_pedras(B, q, 0, 0, [(4.4, -3)] + C + [(-4.4, -3)], .8, .25)
        for i in range(n): x0, x1 = X[i], X[i + 1]; B.viga(q, (x0, f(x0) + .1), (x1, f(x1) + .1), .55, .30)
    for i in range(n * 2):
        x0, x1 = -6.6 + 13.2 * i / (n * 2), -6.6 + 13.2 * (i + 1) / (n * 2); d = Vector((x1 - x0, 0, f(x1) - f(x0))); u = d.normalized(); m = Vector(((x0 + x1) / 2, 0, (f(x0) + f(x1)) / 2)); k = 3; y = -1.95
        for j in range(k): w = 3.9 / k; S.poe(m + Vector((0, y + w * (j + .5) + (.2 if i % 2 else -.2) * (j == 1), 0)), (0, 1, 0), u, u.cross(Vector((0, 1, 0))) * (1 if u.cross(Vector((0, 1, 0))).z > 0 else -1), w - .05, d.length - .05, .10)
    B.fim(); S.fim()
    for y in (-2.2, 2.2):
        for i in range(n): x0, x1 = X[i], X[i + 1]; loft(f"{v}g{y}{i}", [[(x, y + a * .26, f(x) + b) for a, b in ((-1, .2), (1, .2), (1, 1.25), (-1, 1.25))] for x in (x0, x1)], bisel=0, tinta=BLO) if False else None
        loft(f"{v}gc{y}", [[(x, y + a * .26, f(x) + b) for a, b in ((-1, .1), (1, .1), (1, 1.15), (-1, 1.15))] for x in X], bisel=0, tinta=BLO); loft(f"{v}gt{y}", [[(x, y + a * .38, f(x) + b) for a, b in ((-1, 1.12), (1, 1.12), (.9, 1.4), (-.9, 1.4))] for x in X], bisel=0, tinta=PIS)
        for x in (-6.5, 6.5): caixa(f"{v}pi{x}{y}", (.95, .95, 2.3), pos=(x, y, -.6), bisel=.07, tinta=PED); torno(f"{v}pt{x}{y}", [(.72, 1.65), (.66, 1.85), (.2, 2.2), (0, 2.25)], 4, bisel=0, rot=(0, 0, 45), pos=(x, y, 0), tinta=PIS)
    for x, y in ((-6.5, -2.2), (6.5, 2.2)): tubo(f"{v}lp{x}", [(x, y, 2.1), (x, y, 3.7), (x, y * .88, 3.9), (x, y * .8, 3.65)], .07, n=6, lados=5, tinta=FER); LAN.poe(f"{v}{x}", pos=(x, y * .8, 3.7), esc=.9)
with variante("ValdoraBarraca", 46) as v:
    for x in (-2.2, 2.2):
        for y in (-1.5, 1.5): caixa(f"{v}p{x}{y}", (.26, .26, 4.26 if y < 0 else 5.2), pos=(x, y, 0), bisel=.03, tinta=VIG)
    f = lambda u, t: ((u - .5) * 1.0, -2.1 + 4.2 * t, 4.35 + 1.15 * math.sin(t * 2.2) * .95 + .05 * math.cos((u - .5) * math.pi) - (.35 if t < .01 else 0)); A, Bm = (Molde(lambda t=t: chapa("to", f, nu=2, nv=5, esp=.07, tinta=t)) for t in (SAL, CRE)); [(A if i % 2 == 0 else Bm).poe(f"{v}{i}", pos=((i - 2.5) * .98, 0, 0)) for i in range(6)]
    caixote(v + "b", 4.7, 1.5, 1.7, tabuas=3, fundo=False, tinta=TAB, pos=(0, -1.2, 0)); caixa(v + "tp", (5.1, 1.9, .16), pos=(0, -1.25, 1.7), bisel=.03, tinta=VIG); R = rnd(v)
    for k, (x, c, r) in enumerate(((-1.7, "#b5493a", .17), (-.55, "#d39a45", .16), (.6, "#7f9a4f", .18), (1.75, "#8a6aa8", .14))): caixa(f"{v}cx{k}", (1.0, 1.2, .34), pos=(x, -1.35, 1.84), rot=(14, 0, R.uniform(-4, 4)), bisel=.03, tinta=TAB); F = Blocos(f"{v}f{k}", tinta("pele", c), bis=.09, irr=.02, tom=1); [F.poe((x - .3 + .3 * (i % 3), -1.75 + .33 * (i // 3), 2.10 + .08 * (i // 3)), (1, 0, 0), (0, 1, .2), (0, -.2, 1), r * 2, r * 2, r * 1.2) for i in range(9)]; F.fim()
    LAN.poe(v, pos=(1.75, -1.75, 4.35), esc=.85); pano(v + "bn", 1.5, 1.2, TEC, pos=(0, -1.98, 1.72), ponta=.2, onda=.03, nu=3, nv=3)
with variante("ValdoraEstandarte", 52) as v:
    torno(v + "b", [(.8, 0), (.7, .4), (.35, .6), (.3, 1.2), (0, 1.25)], 8, bisel=.04, tinta=PED); tubo(v + "m", [(0, 0, .8), (0, 0, 9.4)], [.17, .11], n=3, lados=6, tinta=VIG); tubo(v + "t", [(-1.5, 0, 8.4), (1.5, 0, 8.4)], .09, n=2, lados=5, tinta=VIG); o = BAN.poe(v, pos=(0, -.15, 8.35), esc=(1.45, 1, 1.45)); EST.poe(v, pos=(0, 0, 9.9), esc=.8); [torno(f"{v}k{s}", [(.14, -.14), (.14, .14), (0, .14)], 6, bisel=0, rot=(0, 90, 0), pos=(s * 1.5, 0, 8.4), tinta=OURO) for s in (-1, 1)]
entrega(PASTA, sem_chao=("ValdoraPonte",), colunas=4)
