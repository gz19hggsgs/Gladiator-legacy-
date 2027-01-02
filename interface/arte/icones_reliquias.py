"""Folha 2: artefatos, perks, habilidades, minerios, materiais, receita e pocoes."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estojo import *
novo("IconesReliquias", "fantasia", 9)
VIDRO = tinta("vidro", "#bfe6ee")

with icone("CoracaoDraconico", 0, (.35, -1, .15)) as p:    # coracao de escama preso em garras, com brasa por dentro
    c = organico(p + "c", [bola((-.62, 0, .62), (.86, .62, .80)), bola((.62, 0, .55), (.80, .60, .76)), capsula((0, 0, .2), (.06, 0, -1.25), .92, .12)], mistura=.25, triangulos=1300, tinta=tinta("escama", "#9c2f35", tamanho=.34, cor2="#f07a4a"))
    rachadura(p + "x", c, [(-.35, .85), (-.05, .35), (-.25, -.05), (.1, -.6)], .24, 4, cor="#3a0f18", brilho="#ffb13d", grupo_brilho="luz")
    for i, (x, z, cx, s) in enumerate(((-.75, 1.05, -.55, 1.1), (-.1, 1.0, .1, 1.35), (.6, 1.05, .6, 1.0))): tubo(p + f"v{i}", [(x, 0, z), (x + cx * .3, 0, z + s * .5), (x + cx, 0, z + s)], [.26, .20, .15], n=8, lados=9, ponta="reta", tinta=tinta("pele", "#7c2530"))
    for s in (1, -1): chifre(p + f"g{s}", (s * 1.45, -.15, -.35), 1.0, .24, (-s * .5, -.25), 0, tinta=OURO); tubo(p + f"h{s}", [(s * 1.5, 0, .7), (s * 1.62, -.1, .1), (s * 1.30, -.2, -.7), (s * .6, -.3, -1.35), (0, -.25, -1.6)], [.10, .15, .16, .15, .12], n=14, lados=8, tinta=OURO)
    gema(p + "j", .24, .2, 8, pos=(0, -.45, -1.5), tinta=gem(BRASA, .6))
with icone("AmpulhetaEter", 14, (.42, -1, .22)) as p:      # areia que cai para cima
    for z in (-1.75, 1.45): torno(p + f"b{z}", [(1.05, 0), (1.12, .12), (.95, .3)], 8, pos=(0, 0, z), facetado=True, tinta=OURO)
    for i, a in enumerate((30, 120, 210, 300)): q = graus(a, .90); tubo(p + f"c{i}", [(q.x, q.y, -1.5), (q.x * 1.05, q.y * 1.05, 0), (q.x, q.y, 1.5)], [.11, .08, .11], n=6, lados=8, tinta=BRONZE)
    torno(p + "v1", [(.66, 0), (.74, .5), (.55, 1.0), (.14, 1.44)], 16, suave=5, pos=(0, 0, -1.46), tinta=tinta("cristal", "#8fdcf0", aceso=.35)); torno(p + "v2", [(.14, 0), (.55, .44), (.74, .94), (.66, 1.44)], 16, suave=5, pos=(0, 0, .02), tinta=VIDRO); aro(p + "a", .24, .2, .1, lados=12, pos=(0, 0, 0), tinta=OURO)
    for s in (1, -1): chifre(p + f"t{s}", (0, 0, s * 1.7), .05, .1, (0, 0), 0, tinta=OURO)
    gema(p + "g", .28, .2, 8, pos=(0, -.98, 1.62), tinta=gem(CIANO)); gema(p + "g2", .28, .2, 8, pos=(0, -.98, -1.6), tinta=gem(CIANO)); espiralada = espiral([(0, 0, -1.3), (0, 0, 1.3)], .98, 1.4); tubo(p + "e", espiralada, .05, n=30, lados=6, tinta=acesa(CIANO), grupo="luz")
with icone("PlumaCelestial", 32, (.25, -1, .12)) as p:     # pena de ouro branco que termina em luz
    placa(p + "p", [(0, -2.2, 1), (.25, -1.3), (.72, -.7), (.62, -.5, 1), (.92, .15), (.78, .35, 1), (.86, 1.1), (.45, 1.95), (.05, 2.6, 1), (-.4, 1.8), (-.72, .95), (-.58, .7, 1), (-.84, .1), (-.66, -.2, 1), (-.62, -.8), (-.22, -1.35)], .14, centro=False, suave=3, bisel=.05, fio=.14, tinta=tinta("pena", "#efe6d0", cor2="#ffffff"))
    tubo(p + "r", [(0, 0, -3.1), (.02, -.05, -1), (.04, -.07, 1), (.05, -.02, 2.3)], [.12, .11, .08, .03], n=12, lados=8, tinta=OURO)
    for i, (z, l) in enumerate(((-.9, .5), (-.35, .62), (.2, .66), (.75, .62), (1.25, .5))): 
        for s in (1, -1): tubo(p + f"v{i}{s}", [(.02, -.08, z), (s * l * .6, -.09, z + .22), (s * l, -.07, z + .5)], [.05, .035, .015], n=5, lados=5, tinta=tinta("ouro", "#e8c25a"))
    aro(p + "a", .19, .30, .08, lados=12, pos=(0, 0, -2.15), tinta=OURO); gema(p + "j", .22, .18, 8, (1, 1.4), pos=(0, -.18, -1.72), tinta=gem(CIANO, .7)); cristal(p + "k", .7, .18, 6, pos=(0, 0, -2.95), rot=(0, 180, 0), tinta=tinta("cristal", CIANO, aceso=.7))
def tabuinha(p, cor, giro=0):                              # perk: placa de pedra com simbolo aceso
    b = pedra(p + "b", (2.7, .75, 3.1), (0, 0, -1.55), cortes=12, quadrada=.82, bisel=.12, tinta=tinta("pedra", "#8b86a3", rachaduras=.5, musgo=.25)); aro(p + "a", 1.02, .26, .16, lados=28, pos=(0, -.33, .05), rot=(90, 0, 0), tinta=BRONZE)
    for a in range(0, 360, 90): rebites(p + f"r{a}", [(math.cos(math.radians(a + 45)) * 1.02, -.52, .05 + math.sin(math.radians(a + 45)) * 1.02)], .11, tinta=OURO)
    return b
with icone("PerkDuelista", 0, (.20, -1, .08)) as p:        # duas laminas de frente uma para a outra
    tabuinha(p, BRASA)
    for s in (1, -1): placa(p + f"e{s}", [(-.10, -.62, 1), (.10, -.62, 1), (.13, .45, 1), (0, .72, 1), (-.13, .45, 1)], .18, centro=False, bisel=.03, pos=(0, -.50, .05), rot=(0, s * 34, 0), tinta=acesa("#ffb04a"), grupo="luz"); placa(p + f"g{s}", [(-.30, -.38, 1), (.30, -.38, 1), (.30, -.25, 1), (-.30, -.25, 1)], .24, centro=False, bisel=.03, pos=(0, -.52, .05), rot=(0, s * 34, 0), tinta=acesa("#ffd98a"), grupo="luz")
with icone("PerkResistencia", 0, (.20, -1, .08)) as p:     # coracao atras de um escudo partido
    tabuinha(p, VERDE); placa(p + "s", "escudo", .18, tam=(1.15, None), bisel=.03, pos=(0, -.50, .03), tinta=acesa("#7fe0a8"), grupo="luz"); placa(p + "c", "coracao", .24, tam=(.62, None), bisel=.03, pos=(0, -.55, .10), tinta=tinta("olho", "#1f3a33"))

with icone("CorteFlamejante", 0, (.18, -1, .06)) as p:     # arco de fogo que a espada deixa no ar
    placa(p + "a", [(-2.3, -1.3, 1), (-1.9, .5), (-.6, 1.9), (1.2, 2.2), (2.5, 1.3, 1), (1.2, 1.35), (.1, .95), (-.8, .05), (-1.35, -1.0)], .30, centro=False, suave=6, bisel=.10, tinta=tinta("fogo", "#ff7a1a"), grupo="luz"); placa(p + "b", [(-1.95, -1.0, 1), (-1.45, .5), (-.3, 1.55), (1.2, 1.85), (2.0, 1.4, 1), (1.0, 1.5), (-.05, 1.15), (-.95, .25), (-1.5, -.75)], .44, centro=False, suave=6, bisel=.05, tinta=acesa("#ffe08a"), grupo="luz")
    for i, (x, z, a, c) in enumerate(((-1.95, .6, .9, -.35), (-1.2, 1.55, 1.1, -.3), (-.1, 2.0, 1.15, -.15), (1.0, 2.15, .9, .1), (-2.15, -.4, .7, -.4))): chifre(p + f"c{i}", (x, .02, z - .1), a, .26, (c, 0), 0, tinta=tinta("fogo", "#ff5a1a"), grupo="luz")
    L = [lamina(p + "l", 3.0, .72, .26, "larga", fio=.3, sulco=.24, pos=(0, 0, 1.0), tinta=tinta("metal", "#8a92a8", fio="#ffe2b0", miolo="#5a4a50")), caixa(p + "g", (1.3, .46, .26), (0, 0, .8), bisel=.07, tinta=BRONZE), torno(p + "h", [(.17, 0), (.2, .4), (.17, .85)], 10, tinta=COURO), torno(p + "p", [(.1, 0), (.28, .16), (.1, .36)], 10, pos=(0, 0, -.3), tinta=BRONZE)]; mover(L, rot=(0, 48, 0), pos=(-1.35, -.35, -1.75))
with icone("PrisaoGlacial", 0, (.35, -1, .25)) as p:       # cristais de gelo fecham em volta de um elmo
    for i, (x, y, h, r, a) in enumerate(((0, .5, 3.5, .52, 0), (-.85, .25, 2.9, .44, -14), (.88, .2, 2.7, .44, 15), (-1.5, -.25, 1.9, .36, -26), (1.5, -.3, 1.75, .36, 28), (-.62, -.85, 1.45, .32, -10), (.7, -.9, 1.3, .32, 14), (0, -1.15, 1.0, .28, 0))): cristal(p + f"c{i}", h, r, 6, ponta=.34, pos=(x, y, 0), rot=(0, a, 0), tinta=tinta("gelo", "#7cc8f4", geada=.5, aceso=.25))
    pedra(p + "b", (3.6, 2.9, .7), (0, -.1, -.45), cortes=18, quadrada=.3, tinta=tinta("neve", "#dff1fb"))
    for i, (x, z) in enumerate(((-1.75, 2.6), (1.7, 2.75), (1.25, 3.5), (-1.05, 3.55))): placa(p + f"f{i}", "estrela", .08, tam=(.42, None), bisel=.01, pos=(x, -.5, z), rot=(0, 15 * i, 0), tinta=acesa("#dff6ff"), grupo="luz")
with icone("InvestidaEletrica", 0, (.25, -1, .10)) as p:   # raio que avanca deixando rastro
    L = [placa(p + "r", "raio", .50, tam=(2.5, None), bisel=.12, tinta=tinta("gema", "#ffd23d", aceso=.6)), placa(p + "r2", "raio", .36, tam=(3.0, None), bisel=.08, pos=(0, .14, 0), tinta=tinta("metal", "#37538f", fio="#8fc4ff"))]; mover(L, rot=(0, 26, 0), pos=(.45, 0, 0))
    for i, (z, x0, x1, l) in enumerate(((1.15, -2.3, -.1, .30), (.35, -2.9, -.5, .36), (-.5, -2.5, -.75, .32), (-1.3, -1.9, -.75, .24))): placa(p + f"t{i}", [(x0, 0, 1), (x1, l / 2, 1), (x1 + .15, 0, 1), (x1, -l / 2, 1)], .16, centro=False, bisel=.03, pos=(0, .1, z), tinta=acesa("#8fd0ff" if i % 2 else "#d4efff"), grupo="luz")
    for i, (x, z, e) in enumerate(((1.95, 1.6, .55), (2.0, -.9, .45), (-.2, -2.1, .4))): placa(p + f"k{i}", "raio", .12, tam=(e, None), bisel=.02, pos=(x, -.2, z), rot=(0, 40 * i - 20, 0), tinta=acesa("#bfe4ff"), grupo="luz")
with icone("BarreiraCelestial", 0, (.22, -1, .08)) as p:   # escudo de luz em placas, com asas
    for s in (1, -1):
        for i, (c, a, z) in enumerate(((2.3, 38, -.2), (2.05, 62, -.35), (1.7, 88, -.5), (1.3, 112, -.6))): placa(p + f"a{s}{i}", [(-.24, 0, 1), (.24, 0, 1), (.32, c * .6), (.05, c, 1), (-.22, c * .7)], .16, centro=False, suave=3, bisel=.05, pos=(s * .7, .22 + .05 * i, z), rot=(0, s * a, 0), tinta=tinta("pena", "#f6ecd2", cor2="#ffffff"))
    placa(p + "b", "escudo", .30, tam=(2.5, None), bisel=.08, suave=3, tinta=OURO); placa(p + "m", "escudo", .46, tam=(2.0, None), bisel=.08, suave=3, tinta=tinta("cristal", "#6fd8ea", aceso=.45, fraturas=.4)); placa(p + "s", [(0, .95, 1), (.17, .25, 1), (.72, .12, 1), (.17, -.05, 1), (0, -.95, 1), (-.17, -.05, 1), (-.72, .12, 1), (-.17, .25, 1)], .60, centro=False, bisel=.04, pos=(0, 0, .1), tinta=acesa("#fff3c4"), grupo="luz")

with icone("MinerioFerro", 0, (.45, -1, .38)) as p:        # pedra com veios de ferro a mostra
    pedra(p + "b", (2.6, 2.0, 1.75), (0, 0, 0), cortes=20, quadrada=.2, tinta=tinta("pedra", "#6c6678")); pedra(p + "b2", (1.3, 1.2, .95), (1.25, -.75, 0), cortes=14, tinta=tinta("pedra", "#7a7488"))
    for i, (x, y, z, e) in enumerate(((-.55, -.85, .75, .8), (.35, -.72, 1.25, .72), (-.95, -.2, 1.35, .6), (1.3, -1.28, .5, .5), (.1, -.95, .35, .5))): pedra(p + f"m{i}", (e, e * .8, e * .8), (x, y, z), cortes=8, quadrada=.4, bisel=.05, rot=(20 * i, 30 * i, 15), base=False, tinta=tinta("metal", "#c98a66", fio="#ffe2c8"))
with icone("CristalArcano", 0, (.35, -1, .25)) as p:
    for i, (x, y, h, r, a) in enumerate(((0, 0, 3.2, .56, 4), (-.8, .1, 2.2, .42, -20), (.85, .1, 2.0, .42, 24), (-.45, -.65, 1.3, .32, -12), (.5, -.7, 1.15, .30, 14), (1.35, -.2, 1.1, .26, 40), (-1.35, -.2, 1.15, .26, -42))): cristal(p + f"c{i}", h, r, 6, pos=(x, y, 0), rot=(0, a, 0), tinta=tinta("cristal", "#9a6cf0" if i % 3 else "#b58cff", aceso=.45))
    pedra(p + "b", (2.9, 2.2, .75), (0, -.05, -.4), cortes=18, quadrada=.2, tinta=tinta("pedra", "#6c6678"))
with icone("CogumeloCobre", 0, (.3, -1, .16)) as p:        # o cogumelo cobre da floresta
    for i, (x, y, h, r, a) in enumerate(((0, 0, 1.9, 1.25, -4), (1.35, -.35, 1.05, .78, 14), (-1.15, -.45, .75, .60, -14))):
        L = [torno(p + f"t{i}", [(.30 * r + .08, 0), (.22 * r + .05, h * .5), (.20 * r + .08, h)], 12, suave=3, tinta=tinta("osso", "#eadfd0")), torno(p + f"c{i}", [(r * .25, -.05), (r * .95, -.16), (r, .05), (r * .78, r * .48), (r * .35, r * .74), (.03, r * .80)], 18, suave=5, pos=(0, 0, h), tinta=tinta("pele", "#c8653c", pintas=("#f6d9a8", .45, .34), onde="tudo"))]; mover(L, rot=(0, a, 0), pos=(x, y, 0))
    tufo(p + "g", 11, .8, .2, .9, (0, -.2, -.02), tinta=tinta("folha", "#6d9a58")); torno(p + "s", [(1.9, -.25), (2.0, 0), (1.6, .12), (.02, .16)], 14, tinta=tinta("terra", "#6b5a50"))
with icone("FolhaAncestral", 10, (.25, -1, .12)) as p:     # tres folhas grossas da arvore-mae
    for i, (x, y, z, e, a, c) in enumerate(((.95, .32, -.15, .80, 30, "#33705f"), (-.95, .30, -.05, .78, -32, "#33705f"), (0, 0, 0, 1.05, 0, "#4b9a7e"))):
        C_ = [(0, 1.75, 1), (.62, 1.2), (.98, .3), (.86, -.7), (0, -1.45, 1), (-.86, -.7), (-.98, .3), (-.62, 1.2)]; q = [placa(p + f"e{i}", C_, .36, centro=False, suave=4, bisel=.13, tinta=tinta("pele", c, listras=("#7fd0a6", .5, "z"))), placa(p + f"v{i}", [(0, 1.55, 1), (.22, .2), (0, -1.25, 1), (-.22, .2)], .58, centro=False, suave=3, bisel=.10, tinta=tinta("pele", "#8fdcb0"))]
        q += [placa(p + f"r{i}{k}{s}", [(s * .30, zz, 1), (s * w, zz + .26, 1), (s * w * .96, zz + .12, 1), (s * .30, zz - .14, 1)], .44, centro=False, bisel=.03, tinta=tinta("pele", "#68b892")) for s in (1, -1) for k, (zz, w) in enumerate(((.55, .74), (.0, .86), (-.55, .76)))]; mover(q, rot=(0, a, 0), esc=e, pos=(x, y, z))
with icone("ReceitaMithril", -14, (.3, -1, .16)) as p:     # pergaminho aberto com o desenho de uma lamina
    chapa(p + "f", lambda u, v: ((u - .5) * 2.5 + .06 * math.sin(v * 9), -.18 * math.sin(math.pi * v) + .03 * math.sin(u * 12), 1.55 - 3.1 * v), 14, 12, .08, tinta=tinta("tecido", "#ecd9ac", fio="#b98f58"))
    for z, s in ((1.62, 1), (-1.62, -1)): tubo(p + f"r{s}", [(-1.4, 0, z), (1.4, 0, z)], .27, n=3, lados=12, tinta=tinta("tecido", "#dcc08a")); [torno(p + f"c{s}{k}", [(.10, 0), (.32, .1), (.24, .3), (.32, .42), (.08, .58)], 10, pos=(k * 1.38, 0, z), rot=(0, k * 90, 0), tinta=MADEIRA2) for k in (1, -1)]
    L = [lamina(p + "l", 1.5, .42, .12, "heroi", fio=.3, sulco=.2, pos=(0, 0, .1), tinta=tinta("metal", "#6fa9c4", fio="#dff7ff")), caixa(p + "g", (.8, .14, .14), (0, 0, 0), bisel=.03, tinta=tinta("metal", "#55708f")), caixa(p + "h", (.15, .13, .5), (0, 0, -.48), bisel=.03, tinta=COURO2)]; mover(L, rot=(0, 24, 0), pos=(-.15, -.30, -.25))
    torno(p + "s", [(.05, .14), (.30, .12), (.36, .0)][::-1], 14, pos=(.78, -.22, -1.05), rot=(90, 0, 0), tinta=tinta("plastico", "#b8342f")); [faixa(p + f"t{k}", [(x, -.24, .95 - .25 * k), (x + c, -.26, .95 - .25 * k)], .07, .03, lado=(0, 0, 1), tinta=tinta("olho", "#7a5a3c")) for k, (x, c) in enumerate(((-.9, .7), (-.9, .5)))]
def frasco(p, cor, tampa, forma):
    torno(p + "v", forma, 20, suave=6, tinta=tinta("liquido", cor, bolhas=.6, aceso=.35)); z = forma[-1][1]; torno(p + "g", [(.34, 0), (.33, .5), (.46, .62), (.46, .8)], 14, pos=(0, 0, z - .08), tinta=VIDRO); torno(p + "r", [(.32, 0), (.40, .35), (.34, .55)], 10, pos=(0, 0, z + .66), tinta=tampa); aro(p + "a", .38, .20, .10, lados=14, pos=(0, 0, z + .18), tinta=BRONZE); return z
with icone("PocaoVida", 12, (.3, -1, .18)) as p:           # frasco redondo, liquido vermelho, coracao de bronze
    z = frasco(p, "#e0463f", tinta("madeira", "#b98a5a"), [(.55, -1.25), (1.1, -.95), (1.32, -.15), (1.0, .65), (.42, 1.0)]); cinta_ = aro(p + "c", 1.31, .18, .08, lados=24, pos=(0, 0, -.2), tinta=BRONZE); placa(p + "h", "coracao", .22, tam=(.85, None), bisel=.07, pos=(0, -1.36, -.18), tinta=OURO)
    corda(p + "k", [(.3, -.25, z + .2), (.75, -.5, z - .1), (.85, -.6, z - .7)], .06, tinta=tinta("corda", "#d9b98a"))
with icone("PocaoFolego", -12, (.3, -1, .18)) as p:        # frasco alto e facetado, verde, com folha
    z = frasco(p, "#5fbf5a", tinta("madeira", "#b98a5a"), [(.75, -1.5), (.98, -1.3), (.90, .2), (.70, .75), (.42, 1.05)]); aro(p + "c", .97, .2, .08, lados=20, pos=(0, 0, -1.0), tinta=BRONZE); placa(p + "h", "raio", .2, tam=(.62, None), bisel=.05, pos=(0, -1.02, -.25), tinta=OURO)
    for s in (1, -1): folha(p + f"f{s}", 1.0, .5, .06, pos=(s * .15, -.3, z + .2), rot=(10, 0, s * 50), tinta=tinta("folha", "#7cb85f"))
revela(PASTA)
