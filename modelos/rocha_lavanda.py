"""Rochedo das terras altas: peca repetida, le bem de qualquer lado."""
# IDEIA     laje que escorregou: placas empilhadas que tombaram para o mesmo lado, como livros numa estante
# SILHUETA  cunha inclinada com um bico para a direita
# CORES     60 lavanda #8b869b | 30 musgo #6b8446 | 10 ferrugem #a5765a
# MEDIDAS   9 x 7 x 6; pivo no chao
from forja import *
novo("RochaLavanda", "fantasia", 5)
P = tinta("pedra", "#8b869b", musgo=.5, cor2="#6b8446", rachaduras=.45)
Q = tinta("pedra", "#9a94a6", musgo=.35, cor2="#76904e", rachaduras=.3)
pedra("base", (7.4, 5.6, 2.9), pos=(-.2, .2, -.4), rot=(3, -6, 6), cortes=15, quadrada=.35, tinta=P)
pedra("laje", (5.9, 4.5, 2.5), pos=(.5, .1, 1.5), rot=(-5, -20, -8), cortes=14, quadrada=.4, tinta=Q)
pedra("bico", (3.5, 2.9, 2.2), pos=(1.7, -.3, 3.1), rot=(6, -27, 14), cortes=14, quadrada=.3, tinta=P)
pedra("filha", (2.6, 2.2, 1.6), pos=(-3.7, -1.9, -.3), rot=(0, 9, 40), cortes=12, tinta=Q)
pedra("filha2", (1.6, 1.4, 1.0), pos=(3.6, -2.4, -.2), rot=(0, 0, 15), cortes=10, tinta=P)
finalizar(PASTA, textura=512, fbx=False, solto_ok=("filha2",))
