"""Eldoria, cidade dos encantamentos: torres esguias, arcos ogivais e cristal suspenso."""
# IDEIA     as torres cresceram em volta dos cristais, como arvore em volta de pedra; por isso nenhuma ponta e reta
# SILHUETA  agulhas de cobre verde-agua que entortam no alto, cristais flutuando, arcobotantes
# CORES     60 marfim-lavanda #ddd4e4 | 30 verde-agua #2f8d90 e violeta #6a5a90 | 10 ouro e ciano #7fe6e0
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urbe import *
familia("EldoriaCasas", 141)
MAR = tinta("pedra", "#dcd2e2", rachaduras=.14, cor2="#b5a6cc"); PED = tinta("pedra", "#a59bb6", rachaduras=.25, cor2="#7d719b"); VIO = tinta("pedra", "#7a6a9e", rachaduras=.15, cor2="#5b4d80"); TEL = tinta("telha", "#2f8f92", cor2="#3f6f98"); FOR = tinta("madeira", "#4b4161"); OURO = tinta("ouro", "#dcb060"); PRT = tinta("madeira", "#6a558a", veio=1.0); VID = tinta("vidro", "#a8f0e6", rug=.4, aceso=.5); CRI = tinta("neon", "#7fe6e0"); PIS = tinta("pedra", "#b7adc6", rachaduras=.25)
def og(w, h, g, p, t=MAR, vid=VID, fundo=None, nome="o"):
    C = vao(w, h, "ogiva", 8); r = [vidro(nome + "v", C, vid), marco(nome + "m", C, g, p, t)]; return C, r
def f_jan(w=1.1, h=2.5):
    def f():
        og(w, h, .20, .24, MAR); B = Blocos("jb", OURO, bis=.02, irr=0, tom=.2); L = Lado(0, 0, w); B.em(L, 0, h * .42, .09, h * .84, .11, y=.03); B.em(L, 0, h * .55, w, .09, .11, y=.03); B.em(L, 0, h * .24, w, .09, .11, y=.03); B.fim(); caixa("jp", (w + .7, .44, .2), pos=(0, -.1, -.22), bisel=.03, tinta=VIO); torno("jo", [(.13, 0), (.1, .1), (0, .12)], 6, bisel=0, rot=(90, 0, 0), pos=(0, -.2, h + .22), tinta=OURO)
    return f
JAN, JANP = Molde(f_jan()), Molde(f_jan(.8, 1.5))
def f_porta(w=2.1, h=4.1):
    def f():
        C = vao(w, h, "ogiva", 8); marco("pm", C, .30, .32, VIO, fecha=False); marco("pn", [(x * .97, z) for x, z in C], .07, .40, OURO, fecha=False, dentro=-.3, chanfro=.02); vidro("pf", C, FOR); folha_tabuas("pt", C, 6, .13, PRT, y=.05); [ferragem(f"pd{z}", w * .6, z, .07, OURO, h=.15, y=.17, lado=s) for z in (.7, 2.2) for s in (1,)]; argola("pa", .18, .05, pos=(w * .2, -.28, 1.5), lados=8, sec=5, tinta=OURO); N = Blocos("pr", CRI, bis=.02, irr=0, tom=0); glifo(N, Lado(0, .19, 1), 0, 2.55, 2, .62, .11, .05); N.fim("Luz")
    return f
POR = Molde(f_porta())
def f_lan(): tubo("lb", [(0, .5, -.1), (0, -.05, .25), (0, -.35, .1), (0, -.35, -.2)], .05, n=6, lados=5, tinta=OURO); cristal("lc", .95, .22, lados=6, ponta=.4, pos=(0, -.35, -1.25), bisel=0, tinta=CRI, grupo="Luz"); [argola(f"la{i}", .36, .035, pos=(0, -.35, -.78), rot=r, lados=10, sec=4, tinta=OURO) for i, r in enumerate(((0, 0, 0), (70, 0, 30)))]
LAN = Molde(f_lan)
def pinaculo(h=3.0, r=.42): torno("pi", [(r * 1.5, 0), (r * 1.5, .2), (r, .35), (r, h * .42), (r * 1.45, h * .46), (r * 1.45, h * .52), (r * .8, h * .60), (r * .25, h * .9), (0, h)], 4, bisel=0, rot=(0, 0, 45), tinta=MAR); torno("pb", [(.05, h * .94), (.15, h), (0, h + .22)], 6, bisel=0, tinta=OURO)
PIN = Molde(pinaculo)
def contra(h=5.0): loft("cf", [[(x * w, y, z) for x, y in ((-1, .1), (1, .1), (1, -d), (-1, -d))] for z, d, w in ((0, 1.25, .46), (h * .42, .95, .42), (h * .46, .70, .36), (h * .86, .50, .34), (h, .05, .30))], bisel=0, tinta=MAR); [caixa(f"cc{i}", (w, d, .18), pos=(0, -d / 2 + .1, z), bisel=0, tinta=VIO) for i, (z, d, w) in enumerate(((h * .42, 1.2, 1.0), (.0, 1.5, 1.12)))]
CON = Molde(contra)
def cilindro(v, r, H, jan, porta=None, n=12, base=True, contras=()):
    """Corpo redondo de torre: cabe na planta A."""
    torno(v + "c", [(r, 0), (r, H - .1), (0, H - .1)], n, bisel=0, rot=(0, 0, 180 / n), tinta=MAR)["f_peso_uv"] = .6; ap = r * math.cos(math.pi / n); B = Blocos(v + "b", PED, bis=.08, irr=.03, tom=1.0); w = 2 * r * math.sin(math.pi / n); R = rnd(v)
    for k in range(n):
        L = Lado(k * 360 / n, ap, w); livre = porta is not None and k in (0,)
        if base and not livre and not (porta is not None and k in (1, n - 1)): [B.em(L, 0, .42 + .8 * i, w * 1.06 + .1, .78, .26 - .1 * i) for i in range(2)]
        B.em(L, 0, H - .2, w * 1.1, .36, .28) if False else None
        if R.random() < .5 and not livre and k * 360 / n not in [a for a, _ in jan]: B.em(L, R.uniform(-.1, .1), R.uniform(2.4, H - 1.2), w * .62, .6, .07)
    B.fim(); torno(v + "f", [(r + .05, H - .55), (r + .34, H - .35), (r + .34, H), (r * .5, H), (0, H)], n, bisel=0, rot=(0, 0, 180 / n), tinta=VIO); torno(v + "fo", [(r + .14, H - .75), (r + .14, H - .5), (r - .2, H - .5)], n, bisel=0, rot=(0, 0, 180 / n), tinta=OURO)
    for i, (a, z) in enumerate(jan): JAN.em(f"{v}j{i}", Lado(a, ap, 1), 0, z)
    for i, a in enumerate(contras): CON.em(f"{v}k{i}", Lado(a, ap - .02, 1), 0, 0, esc=(1, 1, H * .9 / 5))
    if porta is not None: q = Lado(0, ap, 1); POR.em(v, q, 0, .42); degraus(v, q, 0, 2.7, 2, .21, .8, PIS); [LAN.em(f"{v}{s}", Lado(s * 30, ap, 1), s * .15, 4.4, .55) for s in (-1, 1)]
    return ap
def retos(v, W, D, H, jan, portas=(), base=True):
    w, d = W - .4, D - .4; corpo(v + "c", w, d, 0, H, MAR); L = lados(w, d); B = Blocos(v + "b", PED, bis=.08, irr=.03, tom=1.0); V = Blocos(v + "v", VIO, bis=.05, irr=.01, tom=.6); O = Blocos(v + "o", OURO, bis=.03, irr=0, tom=.3); R = rnd(v)
    for k, q in L.items():
        pu = [(p - 1.5, p + 1.5) for p in portas] if k == "f" else []
        if base: [B.fiada(q, i * .8, .8, .28 - .1 * i, (1.3, 2.1), pula=pu) for i in range(2)]
        V.em(q, 0, H - .2, q.L + .75, .4, .36); O.em(q, 0, H - .5, q.L + .4, .16, .2); [B.em(q, R.uniform(-q.L * .42, q.L * .42), R.uniform(2.4, H - 1.2), 1.1, .6, .06) for _ in range(3)]
        for i, (x, z) in enumerate(jan.get(k, ())): JAN.em(f"{v}j{k}{i}", q, x, z)
    B.fim(); V.fim(); O.fim(); [CON.poe(f"{v}{i}", pos=(x * .97, y * .97, 0), rot=(0, 0, g), esc=(1.1, 1.0, H * .92 / 5)) for i, ((x, y), g) in enumerate(zip(cantos(w, d), (-45, -135, 45, 135)))]
    for p in portas: POR.em(v, L["f"], p, .42); degraus(v, L["f"], p, 2.7, 2, .21, .8, PIS)
    return L
with variante("EldoriaTerreoA", -54) as v: cilindro(v, 3.95, HT, [(60, 2.2), (120, 2.2), (180, 2.2), (240, 2.2), (300, 2.2)], 0, contras=(90, 150, 210, 270))
with variante("EldoriaTerreoB", -40) as v: L = retos(v, 12, 8, HT, {"f": [(-3.9, 2.2), (3.9, 2.2)], "d": [(-1.6, 2.2), (1.6, 2.2)], "e": [(-1.6, 2.2), (1.6, 2.2)], "t": [(-3, 2.2), (0, 2.2), (3, 2.2)]}, [0]); [LAN.em(f"{v}{s}", L["f"], s * 2.1, 4.5, .55) for s in (-1, 1)]
with variante("EldoriaAndarA", -26.5) as v: cilindro(v, 3.8, HA, [(0, 1.2), (60, 1.2), (120, 1.2), (180, 1.2), (240, 1.2), (300, 1.2)], None, base=False); N = Blocos(v + "n", CRI, bis=.02, irr=0, tom=0); [glifo(N, Lado(a, 3.68, 1), 0, 2.1, i, .75, .12, .06) for i, a in enumerate((30, 90, 150, 210, 270, 330))]; N.fim("Luz")
def rosacea(r=1.25): torno("ra", [(r * 1.18, 0), (r * 1.18, .22), (r * .94, .28), (r * .94, .06), (0, .06)], 16, bisel=0, rot=(90, 0, 0), tinta=VIO); torno("rv", [(r * .95, .07), (0, .08)], 16, bisel=0, rot=(90, 0, 0), tinta=VID); [tubo(f"rt{i}", [(math.cos(a) * r * .28, -.12, math.sin(a) * r * .28), (math.cos(a) * r * .94, -.12, math.sin(a) * r * .94)], .055, n=2, lados=4, tinta=OURO) for i, a in enumerate([k * math.pi / 4 for k in range(8)])]; torno("rc", [(r * .30, .08), (r * .26, .2), (0, .26)], 8, bisel=0, rot=(90, 0, 0), tinta=CRI, grupo="Luz"); argola("rr", r * .30, .05, pos=(0, -.16, 0), rot=(90, 0, 0), lados=10, sec=4, tinta=OURO)
ROS = Molde(rosacea)
with variante("EldoriaAndarB", -13) as v: L = retos(v, 12, 8, HA, {"f": [(-3.9, 1.3), (3.9, 1.3)], "d": [(-1.6, 1.3), (1.6, 1.3)], "e": [(-1.6, 1.3), (1.6, 1.3)], "t": [(-3, 1.3), (0, 1.3), (3, 1.3)]}, base=False); ROS.em(v, L["f"], 0, 2.35, .02, esc=1.1)
def coroa_cristal(v, p, e=1.0, s=1): torno(v + "ct", [(.34, 0), (.22, .25), (.42, .6), (.2, .75), (0, .75)], 7, bisel=0, pos=p, tinta=OURO); mover([cristal(v + "cc", 2.1, .42, lados=6, ponta=.42, bisel=0, tinta=CRI, grupo="Luz")], esc=e, pos=(p[0], p[1], p[2] + 1.15 * e)); [tubo(f"{v}cg{i}", [(p[0], p[1], p[2] + .5), (p[0] + math.cos(a) * .75 * e, p[1] + math.sin(a) * .75 * e, p[2] + 1.0 * e), (p[0] + math.cos(a) * .70 * e, p[1] + math.sin(a) * .7 * e, p[2] + 1.9 * e), (p[0] + math.cos(a) * .35 * e, p[1] + math.sin(a) * .35 * e, p[2] + 2.5 * e)], [.11, .09, .07, .03], n=7, lados=5, tinta=OURO) for i, a in enumerate((.5, 2.6, 4.7))]
def lucarna(): caixa("lc", (1.5, 1.8, 1.9), pos=(0, .9, 0), bisel=0, tinta=MAR); JANP.poe("lj", pos=(0, -.01, .15)); S = agua(1.9, 1.5, 1.5, .28, .18, 1.1, 0); o = [x for a in (0, 180) for x in Molde(lambda: (telhas("lt", S, lambda t: 2.3, 2, .8, TEL, esp=.12), laje("lf", S, FOR, 1, 1))).poe(f"l{a}", rot=(0, 0, a))]; mover(o, rot=(0, 0, 90), pos=(0, .75, 1.85)); placa("lg", [(-.75, 0), (.75, 0), (0, 1.3)], .16, centro=False, bisel=0, pos=(0, 0, 1.85), tinta=MAR)
LUC = Molde(lucarna)
with variante("EldoriaTelhadoA", 0) as v:
    chapeu(v, 3.95, 11.0, TEL, FOR, p=1.75, b=.75, torto=(1.5, .3), fi=11, tw=1.15, bico=.45, esp=.15, ate=.97); coroa_cristal(v, (1.42, .28, 10.5)); [LUC.poe(f"{v}{a}", pos=gr(a, 4.05, .25), rot=(0, 0, a), esc=1.1) for a in (0, 120, 240)]; torno(v + "a", [(4.15, -.12), (4.15, .1), (0, .1)], 12, bisel=0, rot=(0, 0, 15), tinta=OURO)
with variante("EldoriaTelhadoB", 14) as v:
    quatro_aguas(v, 11.8, 7.8, 6.6, TEL, FOR, OURO, b=.75, p=1.55, canto=.45, topo=(3.3, .0), fi=8, tw=1.15, bico=.45, esp=.15, raio=.16); K = Molde(lambda: (placa("kr", [(-.42, 0), (.42, 0), (.30, .35), (.12, .5), (0, 1.0), (-.12, .5), (-.30, .35)], .12, centro=False, bisel=0, tinta=OURO))); [K.poe(f"{v}{i}", pos=(-2.9 + i * .97, 0, 6.5), esc=.95) for i in range(7)]; [coroa_cristal(f"{v}{s}", (s * 3.4, 0, 6.3), .85) for s in (-1, 1)]; [LUC.poe(f"{v}{x}", pos=(x, -3.55, .35), esc=1.1) for x in (-2.6, 2.6)]; ROSP = ROS.poe(v, pos=(0, -3.9, 1.6), esc=.0001) if False else None
with variante("EldoriaTorre", 27) as v:          # Torre Arcana
    r = lambda z: float(np.interp(z, (0, 2, 16, 18.5), (3.9, 3.3, 2.55, 3.7))); torno(v + "c", [(4.3, 0), (4.2, .8), (3.9, 1.0), (3.3, 2.4), (2.55, 16), (3.5, 18.2), (3.7, 18.4), (3.7, 19.0), (0, 19.0)], 12, bisel=0, rot=(0, 0, 15), tinta=MAR)["f_peso_uv"] = .6; B = Blocos(v + "b", PED, bis=.08, irr=.03, tom=1); R = rnd(v); [B.em(Lado(k * 30, r(z) * .966, 1), 0, z, r(z) * .42, .7, .09) for k in range(12) for z in [2.9 + 1.1 * i for i in range(12)] if R.random() < .24 and not (k in (11, 0, 1) and z < 6)]; B.fim(); POR.em(v, Lado(0, 3.55, 1), 0, .9, .1); degraus(v, Lado(0, 4.1, 1), 0, 2.8, 3, .3, .75, PIS)
    N = Blocos(v + "n", CRI, bis=.02, irr=0, tom=0); [glifo(N, Lado(i * 30 + 60, r(4.6 + i * .95) * .966 + .02, 1), 0, 4.6 + i * .95, i, .8, .13, .06) for i in range(12)]; N.fim("Luz"); P = [Vector(gr(i * 15 + 50, r(4.2 + i * .475) + .12, 4.2 + i * .475)) for i in range(25)]; loft(v + "fx", [[tuple(p + Vector((p.x, p.y, 0)).normalized() * a + Vector((0, 0, b))) for a, b in ((-.1, -.14), (.16, -.14), (.16, .14), (-.1, .14))] for p in P], bisel=0, tinta=VIO); [JANP.em(f"{v}j{a}{z}", Lado(a, r(z + .8) * .966, 1), 0, z) for a, z in ((0, 8.0), (180, 6.0), (0, 13), (180, 12), (90, 15.0 - 1.5), (270, 9))]
    for k in range(6): a = k * 60 + 30; tubo(f"{v}p{k}", [gr(a, 3.2, 19.0), gr(a, 3.2, 23.4)], .2, n=2, lados=7, ponta="reta", tinta=MAR); torno(f"{v}pc{k}", [(.32, 0), (.22, .3), (0, .3)], 6, bisel=0, pos=gr(a, 3.2, 19.0), tinta=OURO); C = [(x, z + 22.0) for x, z in vao(2.55, 1.9, "ogiva", 8)]; Pq = [(1.6, 23.9), (-1.6, 23.9), (-1.6, 22.0), (-1.27, 22.0)] + [q for q in C[::-1]][1:-1] + [(1.27, 22.0), (1.6, 22.0)]; o = placa(f"{v}ar{k}", Pq, .3, centro=False, bisel=0, tinta=MAR); mover(o, rot=(0, 0, k * 60), pos=Lado(k * 60, 2.78, 1).p(0, 0)); caixa(f"{v}gc{k}", (3.1, .2, .2), pos=Lado(k * 60, 2.78, 1).p(0, 20.2), rot=(0, 0, k * 60), bisel=0, tinta=OURO)
    torno(v + "an", [(3.55, 23.8), (3.75, 24.2), (0, 24.2)], 12, bisel=0, rot=(0, 0, 15), tinta=VIO); chapeu(v, 3.35, 10.5, TEL, FOR, z=24.2, p=1.7, b=.65, torto=(-1.2, .4), fi=10, tw=1.15, bico=.45, esp=.15, ate=.97); coroa_cristal(v, (-1.14, .38, 34.2), 1.1); cristal(v + "co", 2.6, .6, lados=7, ponta=.45, pos=(0, 0, 20.0), bisel=0, tinta=CRI, grupo="Luz"); [argola(f"{v}rg{i}", 1.5 + .35 * i, .08, pos=(0, 0, 21.3), rot=q, lados=18, sec=4, tinta=OURO) for i, q in enumerate(((18, 10, 0), (-30, 40, 0)))]
with variante("EldoriaPinaculo", 37) as v: PIN.poe(v, esc=(1.6, 1.6, 2.0)); coroa_cristal(v, (0, 0, 5.9), .9); torno(v + "bs", [(1.5, 0), (1.5, .4), (1.2, .55), (1.1, 1.3), (0, 1.3)], 4, bisel=.05, rot=(0, 0, 45), tinta=PED); torno(v + "bo", [(1.24, 1.0), (1.24, 1.2), (0, 1.2)], 4, bisel=0, rot=(0, 0, 45), tinta=OURO)
with variante("EldoriaArcobotante", 43.5) as v:          # liga duas casas ou apoia uma parede alta
    A = [(-3.0, 9.0), (-2.6, 10.1), (3.0, 4.6), (3.0, 3.5)]; P = [(3.0, 0), (3.0, 6.0), (-3.0, 9.6), (-3.0, 8.2)] + [(-3.0 + 4.6 * math.sin(a) * 1.0, 8.2 - 4.6 * (1 - math.cos(a)) * 1.0 - 0 * a) for a in [math.pi / 2 * i / 6 for i in range(1, 7)]] + [(1.6, 0)]; placa(v + "a", P, .8, centro=False, bisel=0, tinta=MAR); loft(v + "t", [[(x, y * .55, z + b) for y, b in ((-1, -.05), (1, -.05), (1, .22), (-1, .22))] for x, z in ((3.15, 5.95), (-3.05, 9.65))], bisel=0, tinta=VIO); PIN.poe(v, pos=(2.3, 0, 6.3), esc=(1.3, 1.3, 1.35)); caixa(v + "b", (1.9, 1.3, .9), pos=(2.3, 0, 0), bisel=.07, tinta=PED); torno(v + "r", [(.62, -.48), (.62, .48), (.45, .48), (.45, -.48)], 10, bisel=0, rot=(90, 0, 0), pos=(1.95, 0, 5.1), tinta=OURO) if False else argola(v + "r", .55, .12, pos=(1.9, -.46, 4.9), lados=12, sec=4, tinta=OURO); C = cristal(v + "c", 1.3, .24, lados=6, ponta=.4, pos=(1.9, -.5, 4.25), bisel=0, tinta=CRI, grupo="Luz")
with variante("EldoriaSacada", 51.5) as v:
    o = torno(v + "p", [(.35, -1.9), (.6, -1.5), (1.0, -.9), (2.1, -.2), (2.2, .1), (0, .1)], 12, bisel=0, rot=(0, 0, 15), tinta=MAR); torno(v + "o", [(2.28, -.1), (2.28, .12), (0, .12)], 12, bisel=0, rot=(0, 0, 15), tinta=VIO); torno(v + "b", [(.2, -2.3), (.38, -1.9), (0, -1.8)], 7, bisel=0, tinta=OURO)
    for k in range(-3, 4): a = k * 30; C = vao(.72, 1.0, "ogiva", 6); mover(marco(f"{v}g{k}", C, .09, .1, MAR, fecha=False, dentro=.1, chanfro=.03), rot=(0, 0, a), pos=Lado(a, 2.0, 1).p(0, .12)); tubo(f"{v}t{k}", [gr(a - 15.5, 2.08, 1.28), gr(a + 15.5, 2.08, 1.28)], .10, n=2, lados=5, ponta="reta", tinta=OURO)
    JAN.poe(v, pos=(0, .0, .12), esc=(1.25, .6, 1.3)) if False else None; [LAN.poe(f"{v}{a}", pos=gr(a, 2.35, .6), rot=(0, 0, a), esc=.7) for a in (-75, 75)]
with variante("EldoriaPlaca", 57.5) as v:
    tubo(v + "b", [(0, .1, -.9), (0, -.6, -.3), (0, -1.2, .25), (0, -1.9, .15), (0, -2.2, -.25), (0, -1.9, -.5)], [.1, .09, .08, .07, .05, .04], n=12, lados=5, tinta=OURO); tubo(v + "f", [(0, -1.25, .2), (0, -1.25, -.55)], .035, n=2, lados=4, tinta=OURO); P = [(math.cos(a) * 1.05, math.sin(a) * 1.05) for a in [math.radians(40 + i * 28) for i in range(11)]] + [(math.cos(a) * .80 + .28, math.sin(a) * .80) for a in [math.radians(310 - i * 26) for i in range(1, 10)]]; c = [placa(v + "l", P, .2, centro=False, bisel=0, tinta=OURO), cristal(v + "c", 1.15, .24, lados=6, ponta=.4, pos=(.3, 0, -.58), bisel=0, tinta=CRI, grupo="Luz"), argola(v + "a", 1.16, .05, lados=18, sec=4, tinta=VIO)]; mover(c, rot=(0, 0, 90), pos=(0, -1.25, -1.65))
entrega(PASTA, luz="#7fe6e0", clarao=.16, sem_chao=("EldoriaAndarA", "EldoriaAndarB", "EldoriaTelhadoA", "EldoriaTelhadoB", "EldoriaSacada", "EldoriaPlaca"), colunas=4)
