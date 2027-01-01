"""Stonehaven, cidade dos guerreiros: saloes nordicos de tronco, telhado ingreme e cabecas de dragao."""
# IDEIA     os saloes foram feitos com os cascos dos navios que trouxeram o povo: a cumeeira sobe nas pontas como proa
# SILHUETA  telhado quase ate o chao, cumeeira em proa, tabuas cruzadas com cabeca de dragao, escudos na parede
# CORES     60 tronco #8a6447 e telha de madeira #6f5d55 | 30 pedra lavanda e relva | 10 vermelho #a2483a e dourado
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urbe import *
familia("StonehavenCasas", 131)
TOR = tinta("madeira", "#8a6244", veio=1.2); ESC = tinta("madeira", "#5c4134", veio=1.2); TAB = tinta("madeira", "#a37a55", veio=1.1); TEL = tinta("madeira", "#86664c", veio=1.5, musgo=.16, cor2="#748a4e"); FOR = tinta("madeira", "#4a382f"); PED = tinta("pedra", LAV, rachaduras=.35, musgo=.2, cor2=MUSGO); OURO = tinta("ouro", "#d6a04a"); FER = tinta("metal", "#4a4a55"); VER = tinta("pintura", "#a8463a"); AZL = tinta("pintura", "#3f6f80"); CRE = tinta("pintura", "#e6d6b4"); VID = tinta("vidro", "#ffc878", rug=.5, aceso=.6)
ESA, ESB = Molde(lambda: escudo("ea", .92, VER, CRE, FER, OURO)), Molde(lambda: escudo("eb", .92, AZL, CRE, FER, OURO, gomos=3))
def dragao(t=ESC, e=.34):
    """Cabeca de dragao de proa, olhando para +x; base em (0,0)."""
    P = [(-.45, 0), (.25, 0), (.42, .7), (.35, 1.35), (.62, 1.72), (1.25, 1.70), (1.55, 1.52), (1.62, 1.72), (1.42, 2.02), (1.05, 2.26), (.62, 2.42), (.30, 2.75), (.25, 2.42), (-.02, 2.50), (-.05, 2.16), (-.32, 2.12), (-.28, 1.75), (-.52, 1.60), (-.42, 1.2), (-.62, .9), (-.45, .6)]
    placa("dg", P, e, centro=False, bisel=.04, pos=(0, e / 2, 0), tinta=t); [torno(f"do{s}", [(.13, 0), (.10, .08), (0, .1)], 6, bisel=0, rot=(90 * s, 0, 0), pos=(.72, -s * e / 2, 2.08), tinta=OURO) for s in (1, -1)]; [caixa(f"dc{i}", (.95, e + .1, .2), pos=(-.08, 0, z), rot=(0, 8, 0), bisel=0, tinta=OURO) for i, z in enumerate((.35, .95))]
DRA = Molde(dragao)
def f_jan(w=1.3, h=1.4):
    def f():
        C = vao(w, h); vidro("jv", C, VID); B = Blocos("jb", ESC, bis=.06, irr=.015); L = Lado(0, 0, w); [B.em(L, s * (w / 2 + .14), h / 2, .32, h + .1, .36, tras=.1) for s in (-1, 1)]; B.em(L, 0, h + .18, w + 1.0, .38, .44, tras=.1); B.em(L, 0, -.16, w + .8, .32, .42, tras=.1); B.em(L, 0, h / 2, .13, h, .16); B.em(L, 0, h / 2, w, .13, .16); B.fim(); G = Blocos("jg", OURO, bis=.05, irr=0, tom=.2); [G.em(L, s * (w / 2 + .26), h + .18, .22, .22, .5, gira=45) for s in (-1, 1)]; G.fim()
    return f
JAN = Molde(f_jan())
def f_porta(w=2.3, h=3.6):
    def f():
        C = vao(w, h); vidro("pf", C, FOR); folha_tabuas("pt", C, 4, .16, TAB, y=.05); L = Lado(0, 0, w); [ferragem(f"pd{z}", w * .9, z, .08, FER, h=.28, y=.2) for z in (.7, 2.85)]; argola("pa", .24, .06, pos=(w * .25, -.34, 1.65), lados=8, sec=5, tinta=OURO)
        for s in (-1, 1): pilar(f"pp{s}", s * (w / 2 + .38), -.28, h + .5, .36, .29, ESC, bisel=.05); [torno(f"pg{s}{z}", [(.52, z), (.52, z + .2), (0, z + .2)], 4, bisel=0, rot=(0, 0, 45), pos=(s * (w / 2 + .38), -.28, 0), tinta=OURO) for z in (.5, h - .1)]
        loft("pl", [[(x, y, z + a) for y, a in ((.1, -.28), (-.7, -.28), (-.7, .3), (.1, .3))] for x, z in ((-w / 2 - 1.0, h + .95), (-w / 2, h + .62), (0, h + .58), (w / 2, h + .62), (w / 2 + 1.0, h + .95))], bisel=0, tinta=ESC)
    return f
POR = Molde(f_porta())
def tocha(): tubo("tb", [(0, .05, 0), (0, -.55, .35)], .07, n=2, lados=5, tinta=FER); torno("tc", [(.10, -.35), (.30, .25), (.34, .3), (.2, .3), (0, .2)], 7, bisel=0, pos=(0, -.6, .2), tinta=FER); chamas("tf", .32, .85, n=3, pos=(0, -.6, .42))
TOC = Molde(tocha)
def troncos(v, W, D, z0, n, r, pula={}):
    """Parede de troncos cruzados nas quinas. pula[lado] = (x0, x1, z ate onde)."""
    M = {L: Molde(lambda L=L: tubo("tr", [(-L / 2 - .55, 0, 0), (0, 0, .03), (L / 2 + .55, 0, 0)], [r * 1.02, r * .96, r], n=2, lados=7, ponta="reta", tinta=TOR)) for L in {W, D}}
    for k, q in lados(W, D).items():
        for i in range(n): z = z0 + r + i * r * 1.86 + (r * .93 if k in "de" else 0) - (r * .45 if k in "de" else 0); M[q.L].em(f"{v}{k}{i}", q, 0, z, -r * .55, gira=0 if i % 2 else 180)
def terreo(v, W, D, portas, jan):
    L = lados(W, D); corpo(v + "c", W - .5, D - .5, 0, HT, ESC); B = Blocos(v + "b", PED, bis=.1, irr=.06, tom=1.1); [B.fiada(q, 0, 1.15, .42, (1.2, 2.2), x0=-q.L / 2 - .3, x1=q.L / 2 + .3, pula=[(p - 1.5, p + 1.5) for p in portas] if k == "f" else ()) for k, q in L.items()]; B.fim(); troncos(v, W - .2, D - .2, 1.1, 5, .5)
    for k, l in jan.items(): [JAN.em(f"{v}{k}{i}", L[k], x, z, .15) for i, (x, z) in enumerate(l)]
    for p in portas: o = POR.em(v, L["f"], p, .42, .20); degraus(v, L["f"], p, 3.2, 2, .21, .9, PED, y=.2)
    return L
with variante("StonehavenTerreoA", -52) as v: L = terreo(v, 8, 8, [-1.4], {"f": [(2.2, 2.6)], "d": [(0, 2.6)], "e": [(0, 2.6)], "t": [(0, 2.6)]}); TOC.em(v, L["f"], .75, 3.9, .25); ESA.em(v, L["d"], 2.6, 3.4, .3); ESB.em(v, L["e"], -2.6, 3.4, .3)
with variante("StonehavenTerreoB", -37.5) as v: L = terreo(v, 12, 8, [0], {"f": [(-3.9, 2.6), (3.9, 2.6)], "d": [(0, 2.6)], "e": [(0, 2.6)], "t": [(-3, 2.6), (3, 2.6)]}); [TOC.em(f"{v}{s}", L["f"], s * 2.25, 3.7, .25) for s in (-1, 1)]; [E.em(f"{v}{s}", L["f"], s * 5.35, 4.0, .3, esc=.8) for s, E in ((-1, ESA), (1, ESB))]
def andar(v, W, D, jan, esc_):
    L = lados(W, D); corpo(v + "c", W, D, 0, HA, FOR); B = Blocos(v + "b", TAB, bis=.06, irr=.02, tom=1.2); E = Blocos(v + "e", ESC, bis=.07, irr=.02); G = Blocos(v + "g", OURO, bis=.05, irr=0, tom=.2)
    for k, q in L.items():
        n = round(q.L / .8); liv = [(x - .95, x + .95) for x, _ in jan.get(k, ())]; [B.em(q, -q.L / 2 + q.L * (i + .5) / n, HA / 2, q.L / n - .04, HA - .2, .14) for i in range(n) if not any(a < -q.L / 2 + q.L * (i + .5) / n < b for a, b in liv)]; [B.em(q, x, z, 1.8, h, .12) for x, _ in jan.get(k, ()) for z, h in ((.65, 1.1), (4.05, 1.0))]; E.em(q, 0, .28, q.L + .9, .56, .36); E.em(q, 0, HA - .28, q.L + .9, .5, .34); m = round(q.L / 1.35); [G.em(q, -q.L / 2 + q.L * (i + .5) / m, .28, .24, .24, .44, gira=45) for i in range(m)]
        for i, (x, z) in enumerate(jan.get(k, ())): JAN.em(f"{v}{k}{i}", q, x, z, .05)
    B.fim(); E.fim(); G.fim(); P = Molde(lambda: (pilar("q", 0, 0, HA + .1, .46, .40, ESC, z=-.1, bisel=.05), *[torno(f"qa{z}", [(.68, z), (.68, z + .22), (0, z + .22)], 4, bisel=0, rot=(0, 0, 45), tinta=OURO) for z in (1.4, 3.6)])); [P.poe(f"{v}{i}", pos=(x, y, 0)) for i, (x, y) in enumerate(cantos(W - .1, D - .1))]; [(ESA if i % 2 else ESB).em(f"{v}e{i}", L[k], x, z, .2) for i, (k, x, z) in enumerate(esc_)]; return L
with variante("StonehavenAndarA", -23.5) as v: andar(v, 8, 8, {"f": [(-2.1, 1.5), (2.1, 1.5)], "d": [(0, 1.5)], "e": [(0, 1.5)], "t": [(0, 1.5)]}, [("f", 0, 2.5)])
with variante("StonehavenAndarB", -10) as v: andar(v, 12, 8, {"f": [(-4.0, 1.5), (0, 1.5), (4.0, 1.5)], "d": [(0, 1.5)], "e": [(0, 1.5)], "t": [(-3, 1.5), (3, 1.5)]}, [("f", -2.0, 2.5), ("f", 2.0, 2.5)])
def telhado(v, W, D, h, fi):
    S = duas_aguas(v, W, D, h, TEL, FOR, ESC, b=1.15, bl=.95, p=1.16, sela=1.0, fi=fi, tw=1.0, bico=.35, esp=.16, alto=.62, passa=1.5, parede=TAB, tcapa=ESC, tom=1.2)
    for s in (1, -1):
        p = S(s, 1); DRA.poe(f"{v}{s}", pos=(p.x + s * .1, 0, p.z - .2), rot=(0, 0, 0 if s > 0 else 180), esc=1.05); q = Lado(90 if s > 0 else 270, W / 2 - .02, D); E = Blocos(f"{v}g{s}", ESC, bis=.06); E.em(q, 0, .22, D + .2, .5, .24); E.em(q, 0, h * .52, D * .42, .42, .2); E.em(q, 0, h * .72, .42, h * .4, .18); [E.viga(q, (k * D * .36, .5), (k * .5, h * .5), .36, .14) for k in (-1, 1)]; E.fim(); (ESA if s > 0 else ESB).em(f"{v}x{s}", q, 0, h * .52, .2, esc=1.15)
    M = Maco(v + "gr", [SALVIA[0], SALVIA[1], SALVIA[2]] if isinstance(SALVIA, (list, tuple)) else SALVIA); R = rnd(v)      # relva que nasceu na cumeeira e no beiral
    for i in range(44): u = R.uniform(-.85, .85); t = R.choice((.97, .97, .05, .3)); s = R.choice((-1, 1)); p = S(u, t); p = Vector((p.x, p.y * s, p.z)); M.folha(i, p, Vector((R.uniform(-.5, .5), -s * R.uniform(.1, .5), 1)), Vector((R.uniform(-1, 1), -s, 0)), R.uniform(.8, 1.35), .34)
    M.fim(.5); return S
with variante("StonehavenTelhadoA", 5) as v: telhado(v, 8, 8, 7.4, 8)
with variante("StonehavenTelhadoB", 22) as v: telhado(v, 12, 8, 7.4, 8)
with variante("StonehavenPortico", 36) as v:          # entrada do salao
    caixa(v + "p", (6.4, 4.0, .4), pos=(0, -2.0, 0), bisel=.07, tinta=TAB); degraus(v, Lado(0, 4.0, 6), 0, 3.6, 2, .2, .8, PED); S0 = agua(5.2, 6.0, 4.0, .7, .5, 1.12, .45); M = Molde(lambda: (telhas("te", S0, lambda t: 6.2, 5, .95, TEL, bico=.35, esp=.15), laje("fo", S0, FOR, 3, 3), tabeira("ta", S0, 1, ESC, .5, passa=1.1))); o = M.poe(v) + M.poe(v + "b", rot=(0, 0, 180)); mover(o, rot=(0, 0, -90), pos=(0, -2.1, 5.0))
    for x in (-2.6, 2.6):
        for y in (-3.6, -.4): pilar(f"{v}c{x}{y}", x, y, 4.8, .42, .34, ESC, z=.35, bisel=.05); [torno(f"{v}a{x}{y}{z}", [(.6, z), (.6, z + .24), (0, z + .24)], 4, bisel=0, rot=(0, 0, 45), pos=(x, y, 0), tinta=OURO) for z in (1.0, 4.2)]
        caixa(f"{v}l{x}", (.46, 4.2, .46), pos=(x, -2.1, 4.9), bisel=.05, tinta=ESC)
    caixa(v + "f", (6.2, .5, .56), pos=(0, -3.6, 4.9), bisel=.06, tinta=ESC); E = Blocos(v + "e", TAB, bis=.05); q = Lado(0, 3.55, 6); S = lambda x: 4.0 * (1 - abs(x) / 3.0) ** 1.1; [E.em(q, x, 5.4 + max(.2, S(x) - .5) / 2, .62, max(.2, S(x) - .5), .12, tras=.12) for x in (-1.95, -1.3, -.65, 0, .65, 1.3, 1.95)]; E.fim(); DRA.poe(v, pos=(0, -4.95, 8.9), rot=(0, 0, -90), esc=.85); ESA.em(v, Lado(0, 3.7, 1), 0, 6.4, 0, esc=1.15); [TOC.em(f"{v}{s}", Lado(0, 3.95, 1), s * 2.6, 3.0, 0) for s in (-1, 1)]; [ESB.em(f"{v}b{s}", Lado(0, 3.9, 1), s * 1.75, 5.15, 0, esc=.6) for s in (-1, 1)]
with variante("StonehavenTorre", 46.5) as v:          # vigia
    B = Blocos(v + "b", PED, bis=.1, irr=.06, tom=1.1); corpo(v + "c", 5.0, 5.0, 0, 3.4, PED); [B.fiada(q, i * .85, .85, .36 - .05 * i, (1.2, 2.0), pula=[(-1.5, 1.5)] if k == "f" else ()) for k, q in lados(5, 5).items() for i in range(4)]; B.fim(); POR.em(v, Lado(0, 2.5, 5), 0, 0, .1, esc=.9); corpo(v + "c2", 4.3, 4.3, 3.4, 8.4, FOR); T = Blocos(v + "t", TAB, bis=.06, irr=.02, tom=1.2); E = Blocos(v + "e", ESC, bis=.07, irr=.02)
    for k, q in lados(4.3, 4.3).items(): [T.em(q, -1.72 + i * .86, 7.6, .82, 8.3, .13) for i in range(5)]; [E.em(q, 0, z, 5.0, .5, .34) for z in (3.7, 7.6, 11.6)]; (ESA if k in "ft" else ESB).em(f"{v}{k}", q, 0, 9.6, .2, esc=1.15); C = vao(.8, 1.1); mover([vidro(f"{v}s{k}", C, VID), marco(f"{v}sm{k}", C, .2, .26, ESC)], rot=(0, 0, q.a), pos=q.p(0, 5.0, .12)); E.em(Lado(q.a, 3.2, 6), 0, 13.6, 6.6, .36, .16, tras=.16); [T.em(Lado(q.a, 3.2, 6), x, 12.9, .9, 1.2, .1, tras=.1) for x in (-2.3, -1.15, 0, 1.15, 2.3)]
    T.fim(); E.fim(); [pilar(f"{v}q{i}", x, y, 13.2, .42, .34, ESC, z=3.3, bisel=.05) for i, (x, y) in enumerate(cantos(4.5, 4.5))]; caixa(v + "pi", (6.6, 6.6, .36), pos=(0, 0, 11.9), bisel=.05, tinta=TAB); [mover(placa(f"{v}m{i}{s}", [(0, 0), (0, -1.5), (1.0, 0)], .3, centro=False, bisel=0, tinta=ESC), rot=(0, 0, i * 90 - 90), pos=Lado(i * 90, 2.25, 1).p(s * 1.9, 11.9)) for i in range(4) for s in (-1, 1)]
    antes = {o.name for o in pecas()}; S = duas_aguas(v + "r", 5.4, 5.4, 5.0, TEL, FOR, ESC, b=.9, bl=.7, p=1.15, sela=.6, fi=5, tw=1.0, bico=.35, alto=.5, passa=1.1, empenas=False, tcapa=ESC); [DRA.poe(f"{v}{s}", pos=(s * 3.4, 0, S(1, 1).z - .15), rot=(0, 0, 0 if s > 0 else 180), esc=.8) for s in (1, -1)]; mover([o for o in pecas() if o.name not in antes], pos=(0, 0, 16.5)); torno(v + "fc", [(.3, 12.2), (.5, 12.7), (.75, 13.0), (.5, 13.0), (0, 12.8)], 8, bisel=0, tinta=FER); chamas(v + "ff", .55, 1.3, n=4, pos=(0, 0, 12.95))
with variante("StonehavenChamine", 55) as v:
    R = rnd(v); pilar(v + "c", 0, 0, 6.8, 1.15, .78, PED, z=-2, bisel=0); B = Blocos(v + "b", PED, bis=.12, irr=.09, tom=1.3); [B.em(Lado(k * 90, 1.17 - .37 * (i * .74) / 6.8, 2), R.uniform(-.12, .12) + (.52 if j else -.52) * (1 - i * .03), -1.65 + i * .74, .92 - i * .03, .68, .15) for k in range(4) for i in range(9) for j in range(2)]; B.fim(); torno(v + "t", [(1.3, 4.6), (1.45, 4.9), (1.2, 5.15), (.75, 5.15), (.7, 4.86), (0, 4.86)], 4, bisel=.05, rot=(0, 0, 45), tinta=PED); [caixa(f"{v}p{i}", (.24, .24, .7), pos=(x, y, 5.1), bisel=0, tinta=ESC) for i, (x, y) in enumerate(cantos(1.2, 1.2))]; [mover(caixa(f"{v}l{s}", (2.2, 1.35, .16), bisel=.03, tinta=TEL), rot=(s * 32, 0, 0), pos=(0, s * -.5, 5.85)) for s in (-1, 1)]
with variante("StonehavenPlaca", 62) as v:
    tubo(v + "b", [(0, .1, 0), (0, -1.6, .05), (0, -2.5, .35)], [.18, .15, .1], n=4, lados=6, ponta="reta", tinta=ESC); o = DRA.poe(v, rot=(0, 0, -90), esc=.42); mover(o, rot=(45, 0, 0), pos=(0, -2.3, .05)); [tubo(f"{v}c{y}", [(0, y, 0), (0, y, -.7)], .05, n=2, lados=4, tinta=FER) for y in (-.7, -1.7)]; c = ESA.poe(v, pos=(0, -.06, 0), esc=1.15) + ESB.poe(v, pos=(0, .06, 0), rot=(0, 0, 180), esc=1.15); mover(c, rot=(0, 0, 90), pos=(0, -1.2, -1.6))
with variante("StonehavenEscudos", 68) as v: [E.poe(f"{v}{i}", pos=(x, -y, z), rot=(0, g, 0), esc=e) for i, (E, x, y, z, g, e) in enumerate(((ESB, -.95, 0, .1, 12, .85), (ESB, .95, 0, .1, -14, .85), (ESA, 0, .16, .35, 0, 1.1)))]
entrega(PASTA, luz="#ffb04a", sem_chao=("StonehavenAndarA", "StonehavenAndarB", "StonehavenTelhadoA", "StonehavenTelhadoB", "StonehavenChamine", "StonehavenPlaca", "StonehavenEscudos"), colunas=4)
