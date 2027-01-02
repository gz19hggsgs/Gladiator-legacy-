"""Gládio do Recruta: a espada de treino da Arena."""
# IDEIA     passou por vinte recrutas: lamina remendada com chapa de bronze, riscos de contagem no cabo e a plaqueta do dono atual
# SILHUETA  lamina curta e larga em folha, guarda de madeira em meia-lua, plaqueta pendurada de um lado
# CORES     60 aco #9aa6bd | 30 madeira, bronze | 10 pano vermelho
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("GladioRecruta", "fantasia", 3); N = "GladioRecruta"
L = lamina("lam", 2.55, .90, .24, [(0, .36, .36), (.07, .42, .42), (.34, .33, .35), (.66, .47, .47), (.80, .44, .44), (1, .02, .02)], fio=.30, sulco=.24, sulco_ate=.62, lascas=4, pos=(0, 0, 1.14), tinta=metal("#99a3b8", "#f2f6ff", "#59627a"))
# remendo de bronze sobre a trinca, com rebites dos dois lados
T = rachadura("tr", L, [(-.34, 2.05), (-.08, 2.16), (.16, 2.04), (.30, 2.20)], .07, 2, cor="#3c4054")
placa("rem", [(-.36, -.15, 1), (.20, -.19, 1), (.24, .13, 1), (-.33, .19, 1)], .275, centro=False, bisel=.03, pos=(-.02, 0, 2.10), rot=(0, 8, 0), tinta=BRONZE); verso(rebites("rr", [(-.27, -.137, 2.04), (.10, -.137, 1.98), (.13, -.137, 2.14), (-.25, -.137, 2.24)], .04, tinta=FERRO))
# guarda: madeira em meia-lua presa por chapa de bronze
placa("g", [(-.62, -.02, 1), (-.58, .16), (-.26, .20), (0, .22), (.26, .20), (.58, .16), (.62, -.02, 1), (.34, -.13), (0, -.17), (-.34, -.13)], .46, centro=False, suave=3, bisel=.06, pos=(0, 0, 1.02), tinta=MADEIRA)
placa("g2", [(-.50, 0, 1), (.50, 0, 1), (.42, .10, 1), (-.42, .10, 1)], .50, centro=False, bisel=.03, pos=(0, 0, 1.14), tinta=BRONZE); cv = [(s * x, -.245, 1.04) for s in (1, -1) for x in (.24, .44)]; verso(rebites("rg", cv, .04, tinta=OURO))
# cabo torneado, com riscos de contagem e um pano velho
torno("c", [(.17, 0), (.20, .12), (.145, .24), (.19, .37), (.145, .50), (.185, .63), (.17, .72)], 12, suave=3, pos=(0, 0, .22), tinta=MADEIRA2); aro("ca", .20, .07, .05, lados=12, pos=(0, 0, .88), tinta=BRONZE)
enrolar("pano", [.20, .20, .19], .30, .62, 3, .13, .035, lados=8, tinta=VERMELHO); faixa("ponta", [(.12, -.17, .34), (.27, -.24, .24), (.30, -.25, .02), (.38, -.22, -.14)], .12, .03, lado=(.5, .4, .3), tinta=VERMELHO)
torno("p", [(.14, 0), (.27, .07), (.31, .20), (.25, .33), (.12, .40)], 12, suave=4, pos=(0, 0, -.14), tinta=MADEIRA); aro("pa", .295, .08, .035, lados=12, pos=(0, 0, .06), tinta=BRONZE); rebites("pp", [(0, 0, -.15)], .11, normal=(0, 0, -1), lados=8, tinta=BRONZE)
for i, x in enumerate((-.42, -.36, -.30)): placa(f"risco{i}", [(-.012, -.05, 1), (.012, -.05, 1), (.012, .05, 1), (-.012, .05, 1)], .475, bisel=.004, pos=(x, 0, 1.015), rot=(0, 8, 0), tinta=tinta("madeira", "#3a2a24"))
# plaqueta do dono, pendurada na guarda
corda("fio", [(.52, -.05, .96), (.60, -.14, .78), (.60, -.14, .62)], .025, tinta=tinta("corda", "#c9a56c")); torno("plac", [(.02, 0), (.15, .0), (.15, .045), (.02, .045)], 12, pos=(.60, -.13, .48), rot=(90, 0, 14), bisel=.01, tinta=BRONZE); placa("num", "estrela", .075, tam=(.16, None), bisel=.01, pos=(.60, -.153, .48), rot=(0, 0, 14), tinta=ESCURO)
pegada(N, .55); rastro(N, (0, 0, 1.5), (0, 0, 3.66)); pivo(N, (0, 0, .55))
fecha(PASTA, "alto", [(0, 0, .75, 1.7), (0, 0, 2.2, 1.7)])
