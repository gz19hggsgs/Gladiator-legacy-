"""Arco do Milésimo Tsuru: dobradura que aprendeu a voar."""
# IDEIA     alguem dobrou mil tsurus pedindo para voltar para casa; o ultimo saiu do tamanho de um arco
# SILHUETA  asas de papel dobrado em cima e embaixo, pescoco e cauda apontando para a frente, fio de tsurus pendurado
# CORES     60 papel creme #f5ead6 | 30 vermelho com ouro, laca preta | 10 azul-noite nos pequenos (sem luz)
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("ArcoTsuru", "fantasia", 97); N = "ArcoTsuru"; Z = 2.7
CRE = tinta("pintura", "#f6ecd8", fio="#d9a441"); CR2 = tinta("pintura", "#e6d5b8", fio="#d9a441"); VM = tinta("pintura", "#c5302f", fio="#f2c25a"); VM2 = tinta("pintura", "#9c2230", fio="#f2c25a"); LACA = tinta("pintura", "#2b2431"); OU = tinta("ouro", "#e9b649")
P = [(-1.22, -2.55), (-1.30, -2.28), (-.72, -1.65), (.02, -.75), (.12, 0), (.02, .75), (-.72, 1.65), (-1.30, 2.28), (-1.22, 2.55)]
tubo("arc", [(x, 0, Z + z) for x, z in P], [.045, .08, .12, .145, .14, .145, .12, .08, .045], n=26, lados=8, ponta="reta", tinta=LACA)
for s in (1, -1):
    for i, (x, z, r, a) in enumerate(((-.02, .62, .165, 20), (-1.27, 2.10, .115, 12))): aro(f"ar{s}{i}", r, .10, .04, lados=8, pos=(x, 0, Z + s * z), rot=(0, -s * a, 0), tinta=OU)
# asa dobrada: cunha de oito faces com vinco no meio, papel vermelho por baixo saindo na beira
def asa(s, k):
    V = lambda x, y, z: (x, y, Z + s * z); Rf, Rb, T, L = (.46, 0, .52), (-.16, 0, .62), (-1.02 * k, 0, 2.92 * k), (.92, 0, 1.55 * k); M = (.86, 0, 2.12 * k)
    for l in (-1, 1):
        F_ = (.14, l * .24, 1.50 * k); G = (-.28, l * .10, 2.28 * k)
        for i, (q, c) in enumerate((((Rf, L, F_), CRE), ((L, M, F_), VM), ((M, G, F_), CRE), ((M, T, G), VM2), ((T, Rb, G), CR2), ((Rb, F_, G), CRE), ((Rb, Rf, F_), CR2))): papel(f"as{s}{l}{i}", [V(*p) for p in q], .05, tinta=c)
    papel(f"bx{s}", [V(.56, 0, .66), V(1.22, 0, 1.28 * k), V(1.10, 0, 1.92 * k), V(.70, 0, 1.3 * k)], .05, tinta=VM)
asa(1, 1); asa(-1, .93)
# pescoco com cabeca dobrada para baixo e cauda em ponta
for l in (-1, 1):
    papel(f"pe{l}", [(.30, l * .03, Z + .46), (.34, l * .13, Z + .66), (1.52, l * .035, Z + 1.06), (1.50, 0, Z + .94)], .05, tinta=CRE if l < 0 else CR2); papel(f"pf{l}", [(.34, l * .13, Z + .66), (.36, 0, Z + .84), (1.55, 0, Z + 1.16), (1.52, l * .035, Z + 1.06)], .05, tinta=CRE); papel(f"cb{l}", [(1.47, 0, Z + 1.18), (1.44, l * .055, Z + 1.02), (1.98, 0, Z + .72)], .05, tinta=VM)
    papel(f"cu{l}", [(.30, l * .03, Z - .46), (.34, l * .14, Z - .64), (1.58, 0, Z - 1.02)], .05, tinta=CRE); papel(f"cv{l}", [(.34, l * .14, Z - .64), (.36, 0, Z - .84), (1.58, 0, Z - 1.02)], .05, tinta=CR2)
# ondas de ouro carimbadas no papel vermelho e carimbo do dobrador
for s in (1, -1):
    for i, (x, z, r) in enumerate(((.90, 1.36, .11), (.93, 1.62, .085))): verso(mover(torno(f"on{s}{i}", [(r, 0), (r, .016), (r * .72, .016), (r * .72, 0)], 12, oco=True, bisel=.003, tinta=OU), rot=(90, 0, 0), pos=(x, -.022, Z + s * z * (1 if s > 0 else .93))))
# punho de seda preta com cordao cruzado vermelho
enrolar("pu", .145, Z - .44, Z + .44, 7, .13, .035, lados=8, tinta=tinta("tecido", "#3a3145"), pos=(.10, 0, 0)); trancado("px", .185, Z - .40, Z + .40, 2, .05, .03, lados=8, tinta=VM, pos=(.10, 0, 0))
# senbazuru: fio com tsurus pequenos na ponta de baixo
X0, Z0 = -1.26, Z - 2.36; L_ = [(X0, 0, Z0), (X0 - .34, -.05, Z0 - .18), (X0 - .42, -.02, Z0 - .62), (X0 - .38, 0, Z0 - 1.04)]; tubo("fio", L_, .014, n=10, lados=4, tinta=tinta("corda", "#d8483c"))
for i, (t, c) in enumerate(((.34, "#31508f"), (.66, "#f0b43c"), (1, "#c5302f"))):
    p = Vector(trilho(L_, t)[0]); T_ = tinta("pintura", c, fio="#fff3d6"); q = [papel(f"mi{i}a", [(-.03, 0, .02), (.07, -.03, .0), (.02, -.24, .12)], .022, .004, tinta=T_), papel(f"mi{i}b", [(-.03, 0, .02), (.07, .03, .0), (.02, .24, .12)], .022, .004, tinta=T_), papel(f"mi{i}c", [(-.02, 0, .03), (-.02, 0, -.06), (.26, 0, .12)], .03, .004, tinta=T_), papel(f"mi{i}d", [(.0, 0, .03), (.0, 0, -.06), (-.24, 0, .11)], .03, .004, tinta=T_)]; mover(q, esc=1.25); mover(q, rot=(0, 0, 40 * i), pos=p[:])
# corda e flecha
tubo("cor", [(-1.24, 0, Z - 2.46), (-1.24, 0, Z + .5), (-1.24, 0, Z + 2.46)], .024, n=3, lados=5, ponta="reta", tinta=tinta("corda", "#f3e9d6"), grupo=N + "Corda")
F_ = N + "Flecha"; Y = -.24; A = Z + .30; tubo("fh", [(-1.24, Y, A), (1.62, Y, A)], .033, n=2, lados=6, ponta="reta", tinta=LACA, grupo=F_); placa("fp", [(0, .06, 1), (.16, .15, 1), (.56, 0, 1), (.16, -.15, 1), (0, -.06, 1)], .07, centro=False, bisel=.02, pos=(1.55, Y, A), tinta=metal("#c9d1e2", "#ffffff"), grupo=F_)
for k in range(3): q = placa(f"fn{k}", [(0, .02, 1), (.40, .02, 1), (.28, .16, 1), (-.10, .16, 1)], .025, centro=False, bisel=.006, tinta=VM if k else CRE, grupo=F_); mover(q, rot=(120 * k, 0, 0), pos=(-1.16, Y, A))
pegada(N, Z, "Esquerda", x=.11); encaixe(N, "Flecha", (-1.24, Y, A), (1, 0, 0), (0, 0, -1)); efeito(N, "Papel", (.3, 0, Z + 1.4)); pivo(N, (.11, 0, Z)); pivo(N + "Corda", (-1.24, 0, A)); pivo(F_, (-1.24, Y, A))
fecha(PASTA, "alto", [(.35, 0, Z + .8, 2.9), (-.5, 0, Z - 2.2, 2.6)], clarao=0, solto=("cor", "fh", "fp", "fn0", "fn1", "fn2"))
