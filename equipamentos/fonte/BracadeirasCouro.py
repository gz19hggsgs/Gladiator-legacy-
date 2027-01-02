"""Braçadeiras de Couro: três fivelas, uma delas sempre solta."""
# IDEIA     a primeira protecao de todo recruta; passa de mao em mao e cada dono deixa um entalhe
# SILHUETA  punho largo de couro com tres correias, faixa de mao desfiando, tachas nos dedos
# CORES     60 couro caramelo #96603a | 30 faixa creme | 10 bronze
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("BracadeirasCouro", "fantasia", 193); N = "BracadeirasCouro"; A, M = N + "_LeftLowerArm", N + "_LeftHand"; cx = 1.472
CO = tinta("couro", "#96603a", cor2="#6b3f26"); CE = tinta("couro", "#5b3626"); FX = tinta("tecido", "#e9dcc2"); BR = tinta("ouro", "#c9863c")
def lado():
    manga("for", "LeftLowerArm", [(2.52, .495, .535, .535, .53), (3.50, .495, .56, .555, .55)], r=.15, bisel=.02, tinta=tinta("pelo", "#d8c4a0", cor2="#fff2da"))
    manga("cou", "LeftLowerArm", [(2.58, .50, .565, .565, .56), (2.66, .503, .585, .585, .575), (3.36, .503, .62, .615, .60), (3.44, .50, .60, .595, .585)], r=.18, bisel=.03, tinta=CO)
    em_arco("plc", "LeftLowerArm", -62, 62, 2.68, 3.34, .665, .655, .645, .06, n=7, bisel=.02, tinta=CE); tubo("cst", [(cx + .675, y, z) for y, z in ((-.34, 2.74), (-.36, 3.28), (.34, 3.28), (.32, 2.74), (-.34, 2.74))], .014, n=22, lados=4, suave=False, tinta=FX, grupo=A)
    q = placa("cap", "capacete" if False else [(-.13, -.15, 1), (-.03, -.15, 1), (-.03, -.02, 1), (.03, -.02, 1), (.03, -.15, 1), (.13, -.15, 1), (.16, .04), (.09, .17), (-.09, .17), (-.16, .04)], .05, centro=False, bisel=.012, tinta=BR, grupo=A); mover(q, rot=(0, 0, 90), pos=(cx + .69, 0, 3.00)); q = placa("cr", [(-.17, .17), (-.10, .27), (.06, .29), (.19, .18), (.14, .15), (.0, .21), (-.12, .16)], .05, centro=False, suave=2, bisel=.01, tinta=tinta("couro", "#b23a34"), grupo=A); mover(q, rot=(0, 0, 90), pos=(cx + .69, 0, 3.0))
    for i, z in enumerate((2.76, 3.01, 3.26)):
        manga(f"co{i}", "LeftLowerArm", [(z - .05, .527, .60 + .012 * i, .635 + .01 * i, .625 + .01 * i), (z + .05, .527, .60 + .012 * i, .635 + .01 * i, .625 + .01 * i)], r=.18, bisel=.015, tinta=CE); mover(argola(f"fi{i}", .085, .024, lados=4, sec=5, tinta=BR, grupo=A), rot=(0, 45, 0), pos=(cx + .10, -.665 - .01 * i, z)); tubo(f"pi{i}", [(cx + .02, -.685 - .01 * i, z), (cx + .17, -.69 - .01 * i, z)], .014, n=2, lados=4, tinta=BR, grupo=A)
    # mao enfaixada com tachas
    manga("mao", "LeftHand", [(2.13, .49, .50, .52, .52), (2.18, .497, .515, .54, .535), (2.50, .497, .52, .54, .535)], r=.12, bisel=.02, tinta=FX)
    for i, (z, g) in enumerate(((2.24, 3), (2.34, -4), (2.43, 2))): q = manga(f"fx{i}", "LeftHand", [(z - .045, .522, .545, .565, .552), (z + .045, .522, .545, .565, .552)], r=.13, bisel=.012, tinta=FX if i % 2 else tinta("tecido", "#d6c5a4")); mover(q, rot=(0, g, 0), centro=(cx, 0, z))
    caixa("tch", (.16, .92, .20), (cx + .49, 0, 2.11), bisel=.03, tinta=CO, grupo=M)
    for i, y in enumerate((-.33, -.11, .11, .33)): torno(f"ta{i}", [(.075, 0), (.06, .05), (.01, .12)], 7, pos=(cx + .565, y, 2.21), rot=(0, 90, 0), tinta=BR, grupo=M)
E_, D_ = dois(lado)
# a fivela solta: so no braco direito, com a correia pendurada; no esquerdo, a faixa desfiando
faixa("sol", [(-cx - .10, -.69, 2.76), (-cx - .30, -.78, 2.70), (-cx - .40, -.82, 2.48), (-cx - .36, -.80, 2.28)], .10, .035, lado=(0, .2, 1), tinta=CE, grupo=N + "_RightLowerArm")
faixa("des", [(cx + .1, -.56, 2.26), (cx + .18, -.64, 2.12), (cx + .10, -.66, 1.92), (cx + .20, -.64, 1.74)], .11, .025, lado=(1, 0, 0), tinta=FX, grupo=M)
veste(N, "LeftLowerArm", "RightLowerArm", "LeftHand", "RightHand")
fecha(PASTA, "corpo", [(cx + .2, 0, 2.75, 2.1), (cx, 0, 2.7, 2.2, (1, -.35, .1))], textura=1024, clarao=.05, solto=[o.name for o in pecas() if "Right" in str(o.get("f_grupo"))])
