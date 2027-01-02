"""Grimório Devorador: leu tantos magos que aprendeu a mastigar."""
# IDEIA     a biblioteca de Silverbrook perdeu tres bibliotecarios; a corrente da estante ainda esta pendurada nele
# SILHUETA  livro grosso entreaberto com dentes na beira, lingua de marcador para fora, olho enorme na capa
# CORES     60 couro roxo #5a3a6e | 30 paginas creme, latao | 10 garganta acesa rosa
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("GrimorioDevorador", "fantasia", 113); N = "GrimorioDevorador"; CP = N + "Capa"; LZ = "#ff6fae"
CO = tinta("couro", "#63407c", cor2="#3c2750"); LAT = metal("#c08a45", "#ffe0a3", "#6f4522"); PAG = tinta("tecido", "#ecdcb6"); GEN = tinta("pintura", "#b2405a"); DEN = tinta("osso", "#fbf3df")
L, A = 1.55, 2.05; ab = 11                                   # a boca abre do lado direito (+X), lombada em -X
def lado(s, g):
    q = nova(lambda: metade(s, g)); mover(q, rot=(0, 0, -s * ab), pos=(-L / 2, 0, 0)); return q
def metade(s, g):
    # sistema da metade: x de 0 (lombada) a L (boca); capa em y = -s*.34
    Y = -s * .36; caixa(f"cp{s}", (L, .13, A), (L / 2, Y, 0), bisel=.035, tinta=CO, grupo=g); caixa(f"pg{s}", (L - .20, .24, A - .18), (L / 2 - .02, Y + s * .17, .09), bisel=.02, tinta=PAG, grupo=g); caixa(f"ge{s}", (L - .30, .06, A - .30), (L / 2 - .04, Y + s * .30, .15), bisel=.02, tinta=GEN, grupo=g)
    for i in range(3): caixa(f"lf{s}{i}", (.012, .20, A - .20), (L - .118, Y + s * (.10 + .05 * i) * 1.0, .10), bisel=.0, tinta=tinta("tecido", "#c9b283"), grupo=g) if i == 1 else None
    for i, z in enumerate(np.linspace(.30, A - .28, 6)): c = (.26, .34, .24, .30, .22, .32)[(i + (s > 0)) % 6]; garra(f"de{s}{i}", (L - .19, Y + s * .24, z + (.07 if s > 0 else 0)), (L - .10, Y + s * (.28 + c), z + (.07 if s > 0 else 0)), .085, (.04, 0, 0), lados=6, tinta=DEN, grupo=g)
    for i, x in enumerate((.55, .95)): garra(f"dt{s}{i}", (x, Y + s * .24, A - .12), (x, Y + s * .48, A - .03), .06, lados=5, tinta=DEN, grupo=g)
    # cantoneiras em garra e cravos
    for i, (x, z, sx, sz) in enumerate(((L, 0, -1, 1), (L, A, -1, -1))): placa(f"ct{s}{i}", [(.04 * -sx, -.04 * sz, 1), (.34 * sx, -.04 * sz, 1), (.26 * sx, .10 * sz), (.12 * sx, .12 * sz), (.10 * sx, .30 * sz), (.04 * -sx, .36 * sz, 1)][::sx * sz], .19, centro=False, bisel=.03, pos=(x, Y, z), tinta=LAT, grupo=g); mover(torno(f"cv{s}{i}", [(.05, 0), (.045, .03), (.01, .045)], 7, tinta=OURO, grupo=g), rot=(90 * s, 0, 0), pos=(x + .11 * sx, Y - s * .095, z + .07 * sz))
F_ = lado(1, CP); T_ = lado(-1, N)
# lombada redonda com nervos de latao
q = torno("lom", [(.40, 0), (.41, .04), (.41, A - .04), (.40, A)], 14, tinta=CO); mover(q, esc=(.42, 1, 1)); mover(q, pos=(-L / 2 - .0, 0, 0))
for i, z in enumerate((.26, .74, 1.30, 1.78)): q = aro(f"ne{i}", .42, .12, .05, lados=14, tinta=LAT); mover(q, esc=(.46, 1, 1)); mover(q, pos=(-L / 2, 0, z))
placa("gar", [(0, .25, 1), (.70, .25, 1), (.70, A - .25, 1), (0, A - .25, 1)], .07, centro=False, bisel=.02, pos=(-L / 2 + .25, 0, 0), tinta=acesa(LZ), grupo=N + "Luz")
# olho da capa com palpebras de couro, meio olhando para quem segura
def V(x, z, y=0): v = Matrix.Rotation(math.radians(-ab), 3, "Z") @ Vector((x, -.425 - y, z)); return (v.x - L / 2, v.y, v.z)
def na_capa(o, x, z, y=0, r=(90, 0, 0)): mover(o, rot=r); mover(o, rot=(0, 0, -ab), pos=V(x, z, y)); return o
OX, OZ = .80, 1.10
na_capa(torno("olh", [(.34, -.04), (.33, .05), (.24, .15), (.01, .21)], 16, suave=1, tinta=tinta("osso", "#f4ecd6", cor2="#d88fa0"), grupo=CP), OX, OZ)
for n_, r, y, t_, dx, dz in (("iri", .175, .165, tinta("gema", "#ffb53d", aceso=.55), .05, .02), ("pup", .0, .205, tinta("olho", "#1b0f1e"), .055, .02), ("bri", .035, .222, tinta("liso", "#ffffff"), .10, .08)):
    o = torno(n_, [(r, 0), (r * .9, .03), (.005, .04)], 14, bisel=.006, tinta=t_, grupo=CP) if r else placa(n_, [(0, .14, 1), (.045, 0), (0, -.14, 1), (-.045, 0)], .03, centro=False, suave=2, bisel=.006, tinta=t_, grupo=CP); na_capa(o, OX + dx, OZ + dz, y if r else y + .01, (90, 0, 0) if r else (0, 0, 0))
for s, h, g in ((1, .24, .10), (-1, -.27, .085)): tubo(f"pal{s}", [V(OX - .46, OZ + .04 * s, .02), V(OX - .24, OZ + h * .8, .11), V(OX, OZ + h, .17), V(OX + .25, OZ + h * .75, .11), V(OX + .46, OZ + .02 * s, .02)], [.05, g, g * 1.2, g, .05], n=10, lados=7, tinta=CO, grupo=CP)
for i, (x, c) in enumerate(((-.22, .20), (.02, .25), (.25, .19))): garra(f"ci{i}", V(OX + x, OZ + .27 - abs(x) * .25, .16), V(OX + x * 1.5, OZ + .30 + c, .22), .045, lados=5, tinta=LAT, grupo=CP)
# simbolo dos cantos e costura da testa
for i, (x, z) in enumerate(((.36, 1.74),)): na_capa(placa(f"ru{i}", "estrela", .04, tam=(.24, None), bisel=.008, tinta=LAT, grupo=CP), x, z, .01, (0, 0, 0))
# costas: cicatriz costurada e um olho pequeno fechado
def W(x, z, y=0): v = Matrix.Rotation(math.radians(ab), 3, "Z") @ Vector((x, .425 + y, z)); return (v.x - L / 2, v.y, v.z)
tubo("cic", [W(.30, 1.66, .01), W(.62, 1.30, .01), W(.80, .90, .01), W(1.22, .44, .01)], .035, n=8, lados=5, tinta=GEN)
for i, (x, z) in enumerate(((.42, 1.52), (.64, 1.27), (.78, .97), (.97, .70), (1.14, .52))): tubo(f"pt{i}", [W(x - .10, z - .07, .0), W(x, z, .05), W(x + .10, z + .07, .0)], .022, n=5, lados=5, tinta=COURO2)
tubo("fec", [W(.98, 1.50, .01), W(1.12, 1.40, .03), W(1.28, 1.50, .01)], [.03, .06, .03], n=6, lados=6, tinta=tinta("couro", "#4a2f5f"))
# lingua comprida que termina em fita de marcador
faixa("lin", [(-.20, 0, .78), (.50, .0, .74), (.98, -.02, .66), (1.22, -.05, .36), (1.18, -.04, .02), (1.32, -.02, -.26)], .30, .10, lado=(0, 1, 0), bisel=.03, tinta=tinta("pele", "#e0607c")); placa("fit", [(-.15, 0, 1), (.15, 0, 1), (.13, -.34, 1), (0, -.22, 1), (-.13, -.34, 1)], .05, centro=False, bisel=.01, pos=(1.32, -.02, -.22), rot=(0, 14, 90), tinta=tinta("tecido", "#c8323f", fio="#f2c25a"))
# cinta arrebentada e corrente da estante
faixa("cin", [(-.90, -.25, .40), (-.40, -.60, .40), (.28, -.735, .40), (.64, -.81, .38), (.76, -.92, .26)], .20, .05, lado=(0, 0, 1), tinta=COURO2, grupo=CP); na_capa(argola("fiv", .13, .035, lados=4, sec=6, tinta=OURO, grupo=CP), 1.06, .40, .08, (0, 45, 0))
corrente("cor", [(-.93, .0, 1.80), (-1.12, .04, 1.50), (-1.10, .02, 1.05), (-1.20, .0, .62)], .22, .038, tinta=FERRO)
encaixe(N, "PegadaEsquerda", (-.15, .50, .55), y=(-1, 0, 0), frente=(0, 0, -1)); efeito(N, "Boca", (.5, 0, 1.0), (1, 0, 0)); pivo(N, (-L / 2, 0, A / 2)); pivo(CP, (-L / 2, 0, A / 2)); pivo(N + "Luz", (-L / 2, 0, A / 2))
fecha(PASTA, "largo", [(.25, 0, 1.0, 2.7, (1, -.55, .25)), (.0, -.4, 1.1, 1.7, (-.1, -1, .1))], clarao=.5, neons={N + "Luz": LZ}, solto=("gar",))
