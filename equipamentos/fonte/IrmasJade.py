"""Irmãs de Jade: par de sabres de anel, uma carpa clara e uma escura."""
# IDEIA     duas carpas que nadavam em circulo no templo; separadas, viraram sabres gemeos de jade clara e jade escura
# SILHUETA  sabre largo com ponta cortada, tres argolas de ouro tilintando nas costas, carpa enrolada guardando os dedos
# CORES     60 jade #4f9c80 / #e4efe2 | 30 aco claro, ouro | 10 seda vermelha
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("IrmasJade", "fantasia", 17); N = "IrmasJade"; Z = 1.12
JADE = tinta("gema", "#3f8f74", aceso=0); CLARA = tinta("gema", "#dcebd8", aceso=0); SEDA = tinta("tecido", "#c8372f"); EA, ED = tinta("escama", "#3f8f74", tamanho=.10, cor2="#a9e2c4"), tinta("escama", "#e2ebdc", tamanho=.10, cor2="#ffffff")
def sabre():
    placa("lam", [(.20, 0, 1), (.25, .7), (.40, 1.5), (.46, 2.0), (.38, 2.40), (.16, 2.72, 1), (-.08, 2.38), (-.18, 2.0, 1), (-.10, 1.2), (-.14, .5), (-.16, 0, 1)], .18, centro=False, suave=3, bisel=.03, fio=.20, fio_onde=lambda x, z: 1 if x > .12 else 0, pos=(0, 0, Z), tinta=metal("#a9b8c0", "#ffffff", "#5f7480"))
    placa("nuvem", [(-.03, .18, 1), (.06, .18, 1), (.10, .55), (.20, .62), (.20, .78), (.10, .84), (.12, 1.15), (.23, 1.22), (.24, 1.40), (.13, 1.46), (.16, 1.75, 1), (.04, 1.50), (.0, 1.0), (-.04, .6)], .21, centro=False, suave=2, bisel=.012, pos=(0, 0, Z), tinta=JADE)
    for i, (x, z) in enumerate(((-.10, .62), (-.07, 1.14), (-.11, 1.66))): argola(f"an{i}", .125, .032, pos=(x - .10, 0, Z + z), rot=(0, 0, 62), lados=12, sec=6, tinta=OURO)
    # carpa: corpo em C que protege os dedos, cabeca em cima mordendo a lamina
    P = [(.10, 0, Z + .10), (.36, 0, Z + .02), (.60, 0, Z - .22), (.64, 0, Z - .52), (.46, 0, Z - .80)]; tubo("carpa", P, [.16, .17, .145, .10, .05], n=16, lados=9, achatar=.85, tinta=EA); organico("cabc", [bola((.02, 0, Z + .10), (.20, .17, .16)), bola((-.16, 0, Z + .12), (.09, .12, .08))], mistura=.05, triangulos=240, tinta=JADE)
    for s in (1, -1): gema(f"ol{s}", .045, .04, 6, pos=(-.02, -s * .15, Z + .15), rot=(0, 0, 0 if s > 0 else 180), tinta=gem("#ffcf4a", .5)); garra(f"bg{s}", (-.16, -s * .09, Z + .10), (-.42, -s * .16, Z - .06), .028, (-.02, 0, .06), lados=5, tinta=OURO)
    for i, (a, c) in enumerate(((118, .42), (150, .50), (182, .40))): placa(f"cd{i}", [(-.05, 0, 1), (.05, 0, 1), (.11, c * .7), (0, c, 1), (-.10, c * .65)], .06 + .02 * i, centro=False, suave=2, bisel=.015, pos=(.48, 0, Z - .76), rot=(0, a - 20, 0), tinta=tinta("petala", "#3f8f74", cor2="#c9f2dc"))
    placa("bar", [(0, 0, 1), (.10, .26), (.30, .34, 1), (.34, .10), (.24, -.06, 1)], .07, centro=False, suave=2, bisel=.015, pos=(.42, 0, Z + .02), rot=(0, 30, 0), tinta=tinta("petala", "#3f8f74", cor2="#c9f2dc"))
    torno("cb", [(.13, .18), (.16, .55), (.135, .98)], 10, suave=2, tinta=tinta("madeira", "#4a2f2c")); enrolar("sd", [.145, .172, .15], .26, .92, 6, .075, .035, lados=8, tinta=SEDA); aro("v1", .15, .08, .04, lados=10, pos=(0, 0, .96), tinta=OURO)
    torno("pm", [(.06, 0), (.17, .05), (.19, .14), (.13, .24)], 10, suave=2, pos=(0, 0, 0), tinta=OURO); argola("pa", .075, .024, pos=(0, 0, -.05), lados=10, sec=5, tinta=OURO)
    corda("cr", [(0, 0, -.10), (-.06, -.04, -.26), (-.04, -.06, -.40)], .03, tinta=tinta("corda", "#d8483c")); argola("no", .065, .03, pos=(-.04, -.06, -.46), lados=8, sec=5, tinta=JADE); torno("bo", [(.02, 0), (.06, -.04), (.10, -.44), (.03, -.48)][::-1], 9, pos=(-.04, -.06, -.52), tinta=tinta("pelo", "#c8372f", cor2="#ff8a6a"))
E_, D_ = dupla(N, sabre, 1.0)
for o in D_:                                                      # a irma da mao direita e clara
    if o.name.startswith(("carpa",)): repintar(o, ED)
    elif o.name.startswith(("nuvem", "cabc", "no")): repintar(o, CLARA)
    elif o.name.startswith(("cd", "bar")): repintar(o, tinta("petala", "#e9dccb", cor2="#ff9a7a"))
pares(N, 1.0, .58, (.2, 0, Z + .7), (.2, 0, Z + 2.65), (("Jade", (.15, 0, Z + 1.0)),))
fecha(PASTA, "largo", [(1.2, 0, Z - .1, 1.9), (-1.2, 0, Z - .1, 1.9, (-.4, -1, .2))], solto=[o.name for o in D_])
