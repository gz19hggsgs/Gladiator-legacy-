"""Livro dos Mundos: cada pagina e um lugar."""
# IDEIA     atlas de Valdora em que o mapa levanta de dentro do papel; a lua da pagina e a mesma lua la de fora
# SILHUETA  livro aberto com serra nevada, torre, mar com barquinho e uma lua acesa pendurada em cima
# CORES     60 capa azul-petroleo e paginas creme | 30 montanha lavanda, ouro | 10 lua amarela
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("LivroMundos", "fantasia", 127); N = "LivroMundos"; LU = "#ffe58a"
CAP = tinta("couro", "#245c68", cor2="#173d47"); PAG = tinta("tecido", "#f0e2bf"); LAT = tinta("ouro", "#e6ad45"); MON = tinta("pintura", "#8a86b8"); MO2 = tinta("pintura", "#6f6b9f"); NEV = tinta("pintura", "#f6f7ff"); MAR = tinta("pintura", "#3f9fb5"); VER = tinta("pintura", "#6fa357"); VE2 = tinta("pintura", "#4f8450"); PAP = tinta("pintura", "#e9c98e"); TEL = tinta("pintura", "#c04f3c")
arco = lambda u: .16 * math.sin(math.pi * min(1, u * 1.15 + .02)) * (1 - u * .55) + .05
for s in (1, -1):
    placa(f"cp{s}", [(0, -.98, 1), (1.42, -.98, 1), (1.46, -.90), (1.46, .90), (1.42, .98, 1), (0, .98, 1)] if s > 0 else [(0, .98, 1), (-1.42, .98, 1), (-1.46, .90), (-1.46, -.90), (-1.42, -.98, 1), (0, -.98, 1)], .09, centro=False, bisel=.02, pos=(0, 0, .02), rot=(90, -s * 7, 0), tinta=CAP)
    for j, (e, dz) in enumerate(((1.0, 0), (.955, .075))): chapa(f"pg{s}{j}", lambda u, v, s=s, e=e, dz=dz: (s * (.02 + 1.32 * e * u), (-.89 + 1.78 * v) * e, .11 + dz + arco(u) + .15 * u), 9, 2, .07, tinta=PAG)
    for i, (x, y) in enumerate(((1.43, -.94), (1.43, .94))): placa(f"ct{s}{i}", [(-.22, -.05, 1), (.05, -.05, 1), (.05, .22, 1), (-.02, .20, 1), (-.20, .02, 1)], .14, centro=False, bisel=.02, pos=(s * (x - .0), y, .20), rot=(90, 0, 0) if i == 0 else (-90, 0, 0), tinta=LAT) if s > 0 else espelhar(next(o for o in pecas() if o.name == f"ct1{i}"), "x")
for s in (1, -1):                       # miolo de folhas entre a capa e a pagina
    U = [k / 7 for k in range(8)]; C_ = [(.02 + 1.27 * u, .05 + .156 * u, 1) for u in U] + [(.02 + 1.27 * u, .10 + arco(u) + .15 * u, 1) for u in U[::-1]]; placa(f"mi{s}", C_ if s > 0 else [(-x, z, 1) for x, z, _ in C_][::-1], 1.70, centro=False, bisel=.008, tinta=tinta("tecido", "#d9c193"))
torno("lom", [(.13, -.955), (.13, .955)], 9, pos=(0, 0, .03), rot=(90, 0, 0), tinta=CAP)
for i, y in enumerate((-.72, 0, .72)): mover(aro(f"ln{i}", .145, .11, .035, lados=9, tinta=LAT), rot=(90, 0, 0), pos=(0, y, .03))
T = lambda x: .24 + arco(abs(x) / 1.32) + .15 * abs(x) / 1.32      # altura da pagina
# pagina direita: serra de papel em tres planos com neve, mata e torre
def morro(n, pts, y, c, neve=None, dy=.0):
    papel(n, [(x, y + dy * z, T(x if 0 < abs(x) < 1.2 else 1.0) - .05 + z) for x, z in pts], .05, tinta=c)
    if neve: [papel(f"{n}n{k}", [(x, y + k * .035 + dy * z, T(1.0) - .05 + z) for x, z in neve], .05, tinta=NEV) for k in (-1, 1)]
morro("m1", [(.10, 0), (1.26, 0), (1.10, .42), (.94, .62), (.70, 1.14), (.52, .80), (.40, .86), (.22, .40)], .48, MON, [(.70, 1.14), (.85, .82), (.76, .88), (.70, .76), (.62, .86), (.57, .82), (.52, .80)][::-1], .10)
morro("m2", [(.22, 0), (1.28, 0), (1.20, .30), (1.02, .74), (.84, .44), (.60, .58), (.40, .26)], .24, MO2, [(1.02, .74), (1.12, .50), (1.04, .54), (.99, .48), (.92, .55)][::-1], .08)
morro("m3", [(.12, 0), (1.26, 0), (1.14, .17), (.86, .24), (.55, .15), (.30, .22)], -.02, VER)
for i, (x, y, h) in enumerate(((1.10, -.16, .34), (.98, -.30, .26), (.30, -.10, .30), (.18, -.26, .22), (1.18, -.36, .22))): z = T(x) - .02; torno(f"av{i}", [(h * .36, .05), (h * .18, h * .5), (h * .26, h * .48), (.005, h * 1.15)], 6, pos=(x, y, z), facetado=True, tinta=VE2 if i % 2 else VER); torno(f"tr{i}", [(.02, -.03), (.02, .08)], 5, pos=(x, y, z), tinta=MADEIRA2)
X, Y = .62, -.30; z0 = T(X) - .04                       # torre de Stonehaven
caixa("to1", (.30, .28, .62), (X, Y, z0), bisel=.02, afinar=(.88, .88), tinta=PAP); caixa("to2", (.36, .34, .10), (X, Y, z0 + .60), bisel=.02, tinta=PAP); [caixa(f"am{i}", (.09, .09, .10), (X + a * .125, Y + b * .115, z0 + .69), bisel=.01, tinta=PAP) for i, (a, b) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1)))]; torno("toc", [(.19, 0), (.015, .40)], 7, pos=(X, Y, z0 + .69), facetado=True, tinta=TEL); tubo("mas", [(X, Y, z0 + 1.02), (X, Y, z0 + 1.30)], .014, n=2, lados=4, ponta="reta", tinta=LAT); placa("ban", [(0, 0, 1), (.22, -.06, 1), (0, -.13, 1)], .03, centro=False, bisel=.004, pos=(X + .01, Y, z0 + 1.29), tinta=TEL)
placa("pto", [(-.055, 0, 1), (.055, 0, 1), (.055, .11), (0, .17), (-.055, .11)], .05, centro=False, bisel=.006, pos=(X, Y - .135, z0 + .03), tinta=MADEIRA2); placa("jan", [(-.03, 0, 1), (.03, 0, 1), (.03, .07), (0, .11), (-.03, .07)], .05, centro=False, bisel=.004, pos=(X, Y - .125, z0 + .36), tinta=acesa(LU), grupo=N + "Luz"); caixa("mu1", (.34, .08, .22), (X + .28, Y + .02, z0), bisel=.015, tinta=PAP)
# pagina esquerda: mar em ondas de papel, barquinho, farol e uma cauda de baleia
for i, (y, h) in enumerate(((.52, .26), (.22, .20), (-.10, .16), (-.42, .12))): O = [(-1.24 + .145 * k, (h if k % 2 else h * .55)) for k in range(8)]; papel(f"on{i}", [(-1.24, y, T(1.0) - .05)] + [(x + .03 * i, y, T(1.0) - .05 + z) for x, z in O] + [(-.14, y, T(1.0) - .12)], .05, tinta=MAR if i % 2 else tinta("pintura", "#5fc0c9"))
placa("cas", [(-.20, .10, 1), (.22, .12, 1), (.12, -.04, 1), (-.12, -.04, 1)], .14, centro=False, bisel=.02, pos=(-.62, .17, T(.6) + .08), rot=(0, 6, 0), tinta=MADEIRA); tubo("mst", [(-.62, .17, T(.6) + .06), (-.58, .14, T(.6) + .74)], .016, n=2, lados=4, ponta="reta", tinta=MADEIRA2); papel("vl1", [(-.57, .13, T(.6) + .72), (-.34, .11, T(.6) + .36), (-.60, .15, T(.6) + .34)], .03, tinta=NEV); papel("vl2", [(-.60, .14, T(.6) + .66), (-.80, .15, T(.6) + .36), (-.61, .16, T(.6) + .34)], .03, tinta=TEL)
placa("bal", [(-.03, -.10, 1), (.03, -.10, 1), (.045, .08), (.20, .18, 1), (.05, .17), (0, .12, 1), (-.05, .17), (-.20, .18, 1), (-.045, .08)], .06, centro=False, suave=2, bisel=.012, pos=(-1.02, -.28, T(1.0) + .05), rot=(0, -10, 20), tinta=tinta("pintura", "#35577f"))
# lua pendurada num arame de ouro que sai da lombada, com nuvens e estrelas de papel
A_ = [(0, .60, .18), (-.10, .62, .9), (-.34, .48, 1.46), (-.58, .30, 1.60)]; tubo("ara", A_, .022, n=12, lados=5, tinta=LAT); tubo("fil", [(-.58, .30, 1.60), (-.58, .30, 1.46)], .012, n=2, lados=4, ponta="reta", tinta=LAT); placa("lua", "lua", .10, tam=(.42, None), bisel=.025, pos=(-.58, .30, 1.27), rot=(0, -12, 0), tinta=acesa(LU), grupo=N + "Luz")
for i, (x, y, z, e) in enumerate(((-.22, .50, 1.20, 1), (.16, .58, 1.34, .8))): organico(f"nv{i}", [bola((x, y, z), (.12 * e, .05, .09 * e)), bola((x + .13 * e, y, z - .02), (.10 * e, .045, .065 * e)), bola((x - .12 * e, y, z - .02), (.09 * e, .045, .06 * e))], mistura=.03, triangulos=110, tinta=NEV)
tubo("fi2", [(-.05, .62, .80), (.10, .60, 1.12), (.16, .58, 1.28)], .016, n=6, lados=4, tinta=LAT); [placa(f"est{i}", "estrela", .04, tam=(e, None), bisel=.008, pos=(x, y, z), tinta=LAT) for i, (x, y, z, e) in enumerate(((-.335, .48, 1.47, .15), (-.085, .62, .88, .12)))]
# fitas de marcador e fecho com rosa dos ventos embaixo
for i, (x, c, l) in enumerate(((.05, TEL, .62), (-.06, tinta("tecido", "#3f5fa8"), .46))): faixa(f"ft{i}", [(x, -.86, .14), (x * 1.5, -1.02, .10), (x * 2.5, -1.08, -.16), (x * 2, -1.04, -.16 - l * .5)], .10, .025, lado=(1, 0, 0), tinta=c)
for s in (1, -1): mover(torno(f"rv{s}", [(.34, 0), (.33, .03), (.28, .04)], 16, bisel=.01, tinta=LAT), rot=(180, 0, 0)); mover(next(o for o in pecas() if o.name == f"rv{s}"), rot=(0, -s * 7, 0), pos=(s * .76, 0, .05)); q = placa(f"rw{s}", [(0, .27, 1), (.06, .06, 1), (.27, 0, 1), (.06, -.06, 1), (0, -.27, 1), (-.06, -.06, 1), (-.27, 0, 1), (-.06, .06, 1)], .05, centro=False, bisel=.01, tinta=CAP); mover(q, rot=(90, -s * 7, 0), pos=(s * .76, 0, .015))
encaixe(N, "PegadaEsquerda", (0, -.10, -.10), y=(0, 1, 0), frente=(0, 0, -1)); efeito(N, "Lua", (-.58, .30, 1.27)); efeito(N, "Pagina", (0, 0, .4)); pivo(N, (0, 0, 0)); pivo(N + "Luz", (-.58, .30, 1.27))
fecha(PASTA, "largo", [(.55, -.1, .75, 2.0, (.35, -1, .45)), (-.5, 0, .8, 2.0, (-.35, -1, .5))], clarao=.4, neons={N + "Luz": LU})
