"""Sino-lume: planta de sombra com brilho ciano discreto."""
# IDEIA     uma familia de sinos que se curva para ouvir o chao: a mae cobre os filhotes com a folha
# SILHUETA  tres arcos de alturas bem diferentes saindo do mesmo pe, todos pendendo para o mesmo lado
# CORES     60 verde-azulado #3f6f66 | 30 sino lavanda #7b78a8 | 10 ciano #7fe6e0
# MEDIDAS   4.2 de altura; grupos: SinoLume, Luz
from forja import *
novo("SinoLume", "fantasia", 3)
TALO, SINO = tinta("folha", "#3f6f66"), tinta("pele", "#6a6696", manchas=[mancha((0, 0, -.90), (1, 1, .12), "#8ab4c6")])
for i, (pts, r, e) in enumerate([([(0, 0, -.1), (-.25, .05, 2.3), (.35, -.1, 3.9), (1.25, -.3, 3.7)], .12, 1.0), ([(-.1, -.1, -.1), (-.6, -.5, 1.5), (-.25, -1.0, 2.45), (.35, -1.25, 2.3)], .09, .72), ([(.1, .1, -.1), (.3, .5, .9), (.8, .7, 1.5), (1.25, .7, 1.35)], .075, .52)]):
    tubo(f"talo{i}", pts, [r, r * .8, r * .55], n=8, lados=3, tinta=TALO)
    p = Vector(pts[-1])
    mover([torno(f"sino{i}", [(.08, .06), (.34, -.16), (.42, -.55), (.66, -.86)], 6, bisel=0, tinta=SINO), torno(f"luz{i}", [(0, -.45), (.27, -.92), (0, -1.34)], 5, bisel=0, tinta=tinta("neon", "#7fe6e0"), grupo="Luz")], rot=(-8, 16, 0), esc=e, pos=p)
for i, (g, c) in enumerate([(-100, 1.9), (-15, 1.5), (60, 1.3), (150, 1.8), (215, 1.4)]):
    folha(f"f{i}", c, .62, .04, dobra=.2, cair=.5, n=3, rot=(-38, 0, g), pos=(0, 0, .02), tinta=tinta("folha", "#4b8074", cor2="#86b8a2"))
neon("Luz", "#7fe6e0")
finalizar(PASTA, textura=512, fbx=False, solto_ok=("luz0", "luz1", "luz2"))
