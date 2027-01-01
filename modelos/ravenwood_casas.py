"""Ravenwood, cidade dos espiritos: madeira escura, telhado curvo, janela-lua e papel aceso."""
# IDEIA     as casas foram erguidas para hospedar espiritos: a porta e redonda porque espirito nao sabe o que e quina
# SILHUETA  beirais que sobem nas pontas como asa de corvo, andares recuados com saia de telha, amuletos pendurados
# CORES     60 madeira ameixa #5a4049 e telha #6f4f7d | 30 papel lilas #e6d6f0 | 10 vermelho-caqui #b84f4a e luz #c9a8ff
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urbe import *
familia("RavenwoodCasas", 151)
MAD = tinta("madeira", "#654652", veio=1.2); ESC = tinta("madeira", "#46323c", veio=1.2); VER = tinta("pintura", "#a8484a"); TAB = tinta("madeira", "#8a6460", veio=1.1); TEL = tinta("telha", "#74527f", cor2="#56406a"); TEC_ = tinta("telha", "#5b4168"); FOR = tinta("madeira", "#3a2b36"); PED = tinta("pedra", LAV, rachaduras=.3, musgo=.4, cor2=MUSGO); PAP = tinta("vidro", "#f0d8ff", rug=.7, aceso=.45); REB = tinta("pedra", "#cdbfd6", rachaduras=.15, cor2="#9a86ad"); COR = tinta("corda", "#d6bb82"); AMU = tinta("tecido", "#f0e8f0"); OURO = tinta("ouro", "#d6a65a"); FER = tinta("metal", "#4a4452"); LIL = tinta("neon", "#c9a8ff")
def trelica(B, L, C, w, h, nx, nz, p=.10, g=.07, y=.02, redondo=True):
    for i in range(1, nx): x = -w / 2 + w * i / nx; d = h * math.sqrt(max(0, 1 - (2 * x / w) ** 2)) if redondo else h; B.em(L, x, h / 2, g, d, p, y=y)
    for i in range(1, nz): z = h * i / nz; d = w * math.sqrt(max(0, 1 - (2 * z / h - 1) ** 2)) if redondo else w; B.em(L, 0, z, d, g, p, y=y)
def f_lua(r=.95):
    def f(): C = vao(2 * r, 2 * r, "redonda", 8); marco("lm", C, .22, .26, VER); vidro("lv", C, PAP); B = Blocos("lb", ESC, bis=.02, irr=0, tom=.3); trelica(B, Lado(0, 0, 1), C, 2 * r, 2 * r, 4, 4); B.fim()
    return f
LUA, LUP = Molde(f_lua()), Molde(f_lua(.62))
def f_painel(w=1.7, h=2.5):
    def f(): C = vao(w, h); marco("am", C, .14, .18, ESC); vidro("av", C, PAP); B = Blocos("ab", ESC, bis=.02, irr=0, tom=.3); trelica(B, Lado(0, 0, 1), C, w, h, 3, 5, redondo=False); B.fim()
    return f
PAI = Molde(f_painel())
def f_porta(r=1.75):
    C = [(x, z) for x, z in vao(2 * r, 2 * r, "redonda", 12)]; C = [(x, max(z, .18)) for x, z in C]; marco("pm", C, .34, .36, VER); vidro("pv", C, PAP); B = Blocos("pb", ESC, bis=.02, irr=0, tom=.3); L = Lado(0, 0, 1); trelica(B, L, C, 2 * r, 2 * r, 6, 5); B.em(L, 0, r, .22, 2 * r - .2, .16, y=.02); B.fim(); [torno(f"po{s}", [(.16, 0), (.12, .08), (0, .1)], 8, bisel=0, rot=(90, 0, 0), pos=(s * .32, -.16, r * .95), tinta=OURO) for s in (-1, 1)]
POR = Molde(f_porta)
def f_lan(): torno("lt", [(0, 0), (.14, -.10), (.44, -.26), (.40, -.34), (0, -.34)], 8, bisel=0, tinta=ESC); torno("lb", [(0, -1.34), (.3, -1.32), (.34, -1.2), (0, -1.2)], 8, bisel=0, tinta=ESC); torno("lc", [(.28, -1.22), (.42, -1.0), (.46, -.77), (.42, -.54), (.28, -.33)], 8, bisel=0, tinta=LIL, grupo="Luz"); tubo("lp", [(0, 0, -1.3), (.02, 0, -1.9)], [.05, .09], n=2, lados=4, ponta="reta", tinta=VER)
LAN = Molde(f_lan)
def amuleto(h=.9): P = [(-.16, 0), (.16, 0), (.16, -.30), (.28, -.30), (.28, -.62), (.14, -.62), (.14, -h), (-.14, -h), (-.14, -.62), (0, -.62), (0, -.30), (-.16, -.30)]; placa("am", P[::-1], .05, centro=False, bisel=0, tinta=AMU)
AML = Molde(amuleto)
def corda_am(v, a, b, n=4, cai=.45): A, B_ = Vector(a), Vector(b); f = lambda t: A.lerp(B_, t) + Vector((0, 0, -cai * 4 * t * (1 - t))); tubo(v + "cr", [f(i / 8) for i in range(9)], .11, n=9, lados=5, tinta=COR); g = math.degrees(math.atan2(B_.y - A.y, B_.x - A.x)); [AML.poe(f"{v}{i}", pos=f((i + 1) / (n + 1)) - Vector((0, 0, .05)), rot=(0, 0, g)) for i in range(n)]
def consolo(v, W, D, z, h=.5, rec=.7):
    """Maos-francesas empilhadas que seguram o beiral."""
    K_ = Molde(lambda: [caixa(f"k{i}", (.34 + .30 * i, .40 + .25 * i, .2), pos=(0, -.10 - .11 * i, i * .22), bisel=0, tinta=VER if i % 2 else MAD) for i in range(3)])
    for q in lados(W, D).values(): n = max(2, round(q.L / 2.6)); [K_.em(f"{v}k{q.a}{i}", q, -q.L / 2 + q.L * (i + .5) / n, z) for i in range(n)]
def corpo_casa(v, W, D, z0, H, rw, portas, frente, outros, lad=True):
    """Paredes recuadas, pilares vermelhos nas quinas da planta cheia e viga no alto."""
    w, d = W - 2 * rw, D - 2 * rw; corpo(v + "c", w, d, z0, H - z0, REB); L = lados(w, d); B = Blocos(v + "b", MAD, bis=.06, irr=.02, tom=1)
    for k, q in L.items():
        B.em(q, 0, z0 + .2, q.L + .3, .4, .2); B.em(q, 0, H - .75, q.L + .3, .36, .2); m = round(q.L / 2.4); [B.em(q, -q.L / 2 + q.L * i / m + (.18 if i == 0 else -.18 if i == m else 0), (z0 + H) / 2, .34, H - z0, .16) for i in range(m + 1) if not any(abs(-q.L / 2 + q.L * i / m - x) < 1.2 for x in (portas if k == "f" else ())) and not any(abs(-q.L / 2 + q.L * i / m - x) < .95 for x, z, M in (frente if k == "f" else outros.get(k, ())))]
        for i, (x, z, M) in enumerate(frente if k == "f" else outros.get(k, ())): M.em(f"{v}j{k}{i}", q, x, z, .04)
    B.fim(); return L
def terreo(v, W, D, portas, frente, outros):
    corpo(v + "ps", W - .6, D - .6, 0, .6, PED); P = Blocos(v + "p", PED, bis=.1, irr=.06, tom=1.1); [P.fiada(q, 0, .62, .34, (1.0, 1.9)) for q in lados(W - .6, D - .6).values()]; P.fim(); caixa(v + "dk", (W + .3, D + .3, .34), pos=(0, 0, .62), bisel=.06, tinta=TAB); L = corpo_casa(v, W, D, .95, HT, .85, portas, frente, outros)
    for i, (x, y) in enumerate(cantos(W - .5, D - .5) + ([(-2.1, -D / 2 + .25), (2.1, -D / 2 + .25)] if W > 10 else [])): tubo(f"{v}q{i}", [(x, y, .9), (x, y, HT - .3)], .24, n=2, lados=8, ponta="reta", tinta=VER); torno(f"{v}qb{i}", [(.38, .94), (.34, 1.2), (0, 1.2)], 8, bisel=0, pos=(x, y, 0), tinta=ESC)
    V = Blocos(v + "v", MAD, bis=.05, irr=.01); [V.em(q, 0, HT - .2, q.L + .5, .4, .22, tras=.3) for q in lados(W - .2, D - .2).values()]; V.fim(); sobre(caixa(v + "tt", (W - .3, D - .3, .12), pos=(0, 0, HT - .14), bisel=0, tinta=FOR), .2); [POR.em(v, L["f"], p, .95, .04) for p in portas]; [degraus(v, Lado(0, D / 2 + .1, 4), p, 2.8, 2, .30, .8, PED) for p in portas]; return L
with variante("RavenwoodTerreoA", -50) as v:
    L = terreo(v, 8, 8, [-.7], [(2.2, 2.3, LUP)], {"d": [(0, 1.9, LUA)], "e": [(0, 1.9, LUA)], "t": [(-1.5, 1.6, PAI), (1.5, 1.6, PAI)]}); LAN.poe(v, pos=(3.0, -3.9, HT - .5)); corda_am(v, (-3.6, -3.95, 5.35), (2.3, -3.95, 5.35), 4)
with variante("RavenwoodTerreoB", -36) as v:
    L = terreo(v, 12, 8, [0], [(-3.6, 1.6, PAI), (3.6, 1.6, PAI)], {"d": [(0, 1.9, LUA)], "e": [(0, 1.9, LUA)], "t": [(-3, 1.9, LUA), (3, 1.9, LUA)]}); [LAN.poe(f"{v}{s}", pos=(s * 3.8, -3.9, HT - .5)) for s in (-1, 1)]; corda_am(v, (-2.1, -3.95, 5.4), (2.1, -3.95, 5.4), 3)
def saia(v, W, D, h=.95): quatro_aguas(v + "s", W - .1, D - .1, h, TEL, FOR, TEC_, b=1.0, p=1.35, canto=.55, topo=(W / 2 - .85, D / 2 - .85), fi=3, tw=1.0, esp=.15, raio=.16)
def andar(v, W, D, frente, outros):
    saia(v, W, D); L = corpo_casa(v, W, D, .5, HA, .75, (), frente, outros); V = Blocos(v + "v", VER, bis=.05, irr=.01); [V.em(q, 0, HA - .2, q.L + .2, .4, .2, tras=.3) for q in lados(W - .5, D - .5).values()]; V.fim(); consolo(v, W - 1.4, D - 1.4, HA - .95); sobre(caixa(v + "tt", (W - .6, D - .6, .12), pos=(0, 0, HA - .14), bisel=0, tinta=FOR), .2); return L
with variante("RavenwoodAndarA", -22) as v: andar(v, 8, 8, [(0, 1.75, LUA)], {"d": [(0, 1.4, PAI)], "e": [(0, 1.4, PAI)], "t": [(0, 1.75, LUA)]})
with variante("RavenwoodAndarB", -8) as v: andar(v, 12, 8, [(-3.3, 1.4, PAI), (0, 1.75, LUA), (3.3, 1.4, PAI)], {"d": [(0, 1.4, PAI)], "e": [(0, 1.4, PAI)], "t": [(-2.6, 1.75, LUA), (2.6, 1.75, LUA)]})
def cumeeira(v, x, z, e=1.0, alto=.5):
    """Espinha grossa com as pontas curvas e um corvo estilizado em cada lado."""
    P = [(-x - .95 * e, z + 1.0 * e), (-x - .35 * e, z + .38 * e), (-x * .5, z + .02), (0, z - .04), (x * .5, z + .02), (x + .35 * e, z + .38 * e), (x + .95 * e, z + 1.0 * e)]; loft(v + "cu", [[(a, y * k, b + h * k) for y, h in ((-.30, -.22), (.30, -.22), (.36, alto * .6), (0, alto), (-.36, alto * .6))] for (a, b), k in zip(P, (.35, .8, 1, 1, 1, .8, .35))], bisel=0, tinta=TEC_); torno(v + "cj", [(.10, alto + z - .1), (.34, alto + z + .2), (.38, alto + z + .5), (.16, alto + z + .85), (.05, alto + z + 1.2), (0, alto + z + 1.3)], 8, bisel=0, tinta=OURO)
def pontas(v, W, D, b, z, canto): [AML.poe(f"{v}a{i}", pos=(x, y, z), rot=(0, 0, g), esc=.95) for i, ((x, y), g) in enumerate(zip(cantos(W + 2 * b + .1, D + 2 * b + .1), (-45, 45, 45, -45)))]
with variante("RavenwoodTelhadoA", 7) as v: quatro_aguas(v, 7.6, 7.6, 4.9, TEL, FOR, TEC_, b=1.5, p=1.75, canto=1.15, topo=(1.3, 0), fi=7, tw=1.05, esp=.16, raio=.2); cumeeira(v, 1.3, 4.9); S = agua4(7.6, 7.6, 4.9, 1.5, 1.75, 1.15, (1.3, 0)); z = S(1, 0).z; pontas(v, 7.6, 7.6, 1.5, z - .1, 1.15)
with variante("RavenwoodTelhadoB", 23) as v:
    quatro_aguas(v, 11.6, 7.6, 4.9, TEL, FOR, TEC_, b=1.5, p=1.75, canto=1.15, topo=(3.5, 0), fi=7, tw=1.05, esp=.16, raio=.2); cumeeira(v, 3.5, 4.9); S = agua4(11.6, 7.6, 4.9, 1.5, 1.75, 1.15, (3.5, 0)); z = S(1, 0).z; pontas(v, 11.6, 7.6, 1.5, z - .1, 1.15)
    antes = {o.name for o in pecas()}; S2 = agua(3.0, 3.0, 1.9, .55, .0, 1.35, 0); M = Molde(lambda: (telhas("h", S2, lambda t: 3.2, 3, .85, TEL, esp=.13), laje("hf", S2, FOR, 1, 2), tabeira("ht", S2, -1, VER, .36, .18, n=3))); o = M.poe(v + "h") ; M2 = Molde(lambda: (telhas("i", S2, lambda t: 3.2, 3, .85, TEL, esp=.13), laje("if", S2, FOR, 1, 2), tabeira("it", S2, 1, VER, .36, .18, n=3))); o += M2.poe(v + "h2", rot=(0, 0, 180)); mover(o, rot=(0, 0, 90)); mover(o, pos=(0, -3.3, 1.5)); placa(v + "hg", [(-1.5, -.3), (1.5, -.3), (1.3, .2), (.6, 1.0), (0, 1.7), (-.6, 1.0), (-1.3, .2)], 2.0, centro=False, bisel=0, pos=(0, -3.5, 1.5), tinta=REB); LUP.poe(v, pos=(0, -4.52, 1.45), esc=.95)
with variante("RavenwoodPagode", 41) as v:          # Santuario dos Espiritos: torre de tres telhados
    corpo(v + "ps", 8.4, 8.4, 0, 1.0, PED); P = Blocos(v + "p", PED, bis=.1, irr=.06, tom=1.1); [P.fiada(q, .5 * i, .52, .34 - .14 * i, (1.0, 1.9)) for q in lados(8.4, 8.4).values() for i in range(2)]; P.fim(); degraus(v, Lado(0, 4.3, 4), 0, 3.4, 3, .33, .8, PED); z = 1.0
    for i, (w, h) in enumerate(((6.6, 5.2), (5.2, 3.6), (4.0, 3.2))):
        L = lados(w, w); corpo(f"{v}c{i}", w, w, z, h, REB); B = Blocos(f"{v}b{i}", MAD, bis=.06, irr=.02); [(B.em(q, 0, z + .18, w + .3, .36, .2), B.em(q, 0, z + h - .5, w + .3, .36, .2)) for q in L.values()]; B.fim(); [tubo(f"{v}q{i}{j}", [(x, y, z), (x, y, z + h)], .26 - .03 * i, n=2, lados=7, ponta="reta", tinta=VER) for j, (x, y) in enumerate(cantos(w, w))]
        if i == 0: POR.em(v, L["f"], 0, z + .1, .05, esc=.95); [LUA.em(f"{v}w{k}", L[k], 0, z + 1.5, .04, esc=1.1) for k in "det"]
        else: [(LUA if i == 1 else LUP).em(f"{v}w{i}{k}", L[k], 0, z + (1.0 if i == 1 else 1.0), .04, esc=.85 if i == 1 else 1.1) for k in "fdet"]
        z += h; antes = {o.name for o in pecas()}; fim = i == 2; w2 = (5.2, 4.0, 0)[i]; quatro_aguas(f"{v}r{i}", w, w, (1.5, 1.4, 3.4)[i], TEL, FOR, TEC_, b=1.6 - .15 * i, p=1.5 if not fim else 1.7, canto=.95, topo=(w2 / 2 - .2, w2 / 2 - .2) if not fim else (0, 0), fi=4 if not fim else 5, tw=1.05, esp=.15, raio=.18, ate=1 if not fim else .96); S = agua4(w, w, (1.5, 1.4, 3.4)[i], 1.6 - .15 * i, 1.5 if not fim else 1.7, .95, (w2 / 2 - .2, w2 / 2 - .2) if not fim else (0, 0)); pontas(f"{v}r{i}", w, w, 1.6 - .15 * i, S(1, 0).z - .1, 1); mover([o for o in pecas() if o.name not in antes], pos=(0, 0, z)); z += (1.3, 1.2, 3.3)[i]
    tubo(v + "ma", [(0, 0, z - .3), (0, 0, z + 4.2)], [.16, .07], n=3, lados=6, tinta=OURO); [torno(f"{v}an{i}", [(.62 - .09 * i, z + .4 + i * .6), (.62 - .09 * i, z + .55 + i * .6), (0, z + .6 + i * .6)], 9, bisel=0, tinta=OURO) for i in range(5)]; torno(v + "ch", [(0, z + 4.0), (.26, z + 4.4), (.2, z + 4.8), (0, z + 5.5)], 7, bisel=0, tinta=LIL, grupo="Luz"); [LAN.poe(f"{v}l{i}", pos=(x, -y * 0 - 4.5, 6.5)) for i, (x, y) in enumerate(((-2.9, 0), (2.9, 0)))]
with variante("RavenwoodPortico", 54.5) as v:
    caixa(v + "p", (6.4, 3.4, .96), pos=(0, -1.7, 0), bisel=.07, tinta=TAB); degraus(v, Lado(0, 3.4, 6), 0, 3.4, 3, .31, .7, PED); S2 = agua(4.4, 6.0, 2.4, .9, .35, 1.6, .25); M = Molde(lambda: (telhas("h", S2, lambda t: 5.1, 5, 1.0, TEL, esp=.15), laje("hf", S2, FOR, 2, 3), tabeira("ht", S2, 1, VER, .46, .22, n=4), tabeira("hu", S2, -1, VER, .46, .22, n=4))); o = M.poe(v) + M.poe(v + "b", rot=(0, 0, 180)); mover(o, rot=(0, 0, 90)); mover(o, pos=(0, -1.9, 5.3))
    for x in (-2.6, 2.6): [(tubo(f"{v}c{x}{y}", [(x, y, .9), (x, y, 5.3)], .26, n=2, lados=8, ponta="reta", tinta=VER), torno(f"{v}cb{x}{y}", [(.42, .95), (.36, 1.25), (0, 1.25)], 8, bisel=0, pos=(x, y, 0), tinta=ESC)) for y in (-3.1, -.3)]
    caixa(v + "v1", (6.8, .4, .46), pos=(0, -3.1, 4.9), bisel=.05, tinta=MAD); caixa(v + "v2", (5.6, .3, .36), pos=(0, -3.1, 4.1), bisel=.05, tinta=MAD); placa(v + "g", [(-2.5, 0), (2.5, 0), (1.2, .9), (0, 2.0), (-1.2, .9)], .3, centro=False, bisel=0, pos=(0, -3.2, 5.35), tinta=MAD); torno(v + "gm", [(.62, 0), (.62, .14), (.42, .2), (0, .2)], 12, bisel=0, rot=(90, 0, 0), pos=(0, -3.35, 6.05), tinta=OURO); corda_am(v, (-2.5, -3.45, 4.75), (2.5, -3.45, 4.75), 4, .5); [LAN.poe(f"{v}{s}", pos=(s * 2.6, -3.6, 4.9)) for s in (-1, 1)]
with variante("RavenwoodRespiro", 61.5) as v: corpo(v + "c", 1.7, 1.7, -1.2, 2.4, MAD); [PAI.em(f"{v}{k}", q, 0, .1, .03, esc=.38) for k, q in lados(1.7, 1.7).items()]; antes = {o.name for o in pecas()}; quatro_aguas(v + "r", 1.9, 1.9, 1.4, TEL, FOR, TEC_, b=.6, p=1.6, canto=.4, fi=3, tw=.8, esp=.12, raio=.10, ate=.95); torno(v + "t", [(.16, 1.2), (.24, 1.5), (0, 2.1)], 7, bisel=0, tinta=OURO); mover([o for o in pecas() if o.name not in antes], pos=(0, 0, 1.25))
with variante("RavenwoodPlaca", 66) as v:
    tubo(v + "b", [(0, .1, -.3), (0, -.7, .1), (0, -1.5, .05), (0, -2.3, .45)], [.15, .13, .11, .07], n=7, lados=6, tinta=ESC); [tubo(f"{v}f{y}", [(0, y, 0), (0, y, -.5)], .05, n=2, lados=4, tinta=COR) for y in (-.75, -1.65)]; c = [placa(v + "t", [(-.62, .8), (.62, .8), (.62, -1.3), (-.62, -1.3)], .2, centro=False, bisel=.05, tinta=TAB), placa(v + "tt", [(-.9, .7), (.9, .7), (.75, 1.05), (0, .95), (-.75, 1.05)], .34, centro=False, bisel=0, tinta=ESC)]
    for s in (1, -1): k = [torno(f"{v}m{s}", [(.44, 0), (.44, .05), (0, .06)], 12, bisel=0, rot=(90, 0, 0), pos=(0, -.10, .15), tinta=VER), placa(f"{v}r{s}", [(-.34, .05), (-.10, .28), (.14, .30), (.24, .20), (.46, .16), (.24, .10), (.12, -.05), (-.05, -.16), (-.42, -.22), (-.2, -.06)], .08, centro=False, bisel=0, pos=(0, -.18, .15), tinta=ESC), AML.poe(f"{v}{s}", pos=(0, -.14, -.42), esc=.8)[0]]; mover(k, rot=(0, 0, 0 if s > 0 else 180)); c += k
    mover(c, rot=(0, 0, 90), pos=(0, -1.2, -1.5))
with variante("RavenwoodAmuletos", 73) as v: corda_am(v, (-3.5, 0, 0), (3.5, 0, 0), 6, .8); [torno(f"{v}n{s}", [(.26, -.2), (.3, 0), (.26, .2), (0, .2)], 7, bisel=0, rot=(0, 90, 0), pos=(s * 3.5, 0, 0), tinta=COR) for s in (-1, 1)]; [tubo(f"{v}b{i}", [(x, 0, z), (x + .05, 0, z - .9)], [.06, .13], n=3, lados=5, ponta="reta", tinta=COR) for i, (x, z) in enumerate(((-1.95, -.62), (0, -.85), (1.95, -.62)))]
entrega(PASTA, luz="#c9a8ff", clarao=.3, sem_chao=("RavenwoodAndarA", "RavenwoodAndarB", "RavenwoodTelhadoA", "RavenwoodTelhadoB", "RavenwoodRespiro", "RavenwoodPlaca", "RavenwoodAmuletos"), colunas=4)
