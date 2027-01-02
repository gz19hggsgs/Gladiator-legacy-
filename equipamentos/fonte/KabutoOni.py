"""Kabuto do Oni Carmesim."""
# IDEIA     a mascara foi tirada de um oni de verdade; ele concordou, desde que pudesse continuar rindo
# SILHUETA  chifres creme enormes, lua de ouro na testa, nuca em laminas que abrem como saia, meia mascara com presas
# CORES     60 laca carmesim #a8242c | 30 preto, ouro | 10 chifre creme
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *
novo("KabutoOni", "fantasia", 197); N = "KabutoOni"; H = "Head"; G = N + "_Head"; Z = 4.867
LC = tinta("pintura", "#a8242c", fio="#f08a6a"); PT = tinta("pintura", "#2a2530", fio="#7b6f92"); OU = tinta("ouro", "#e9b649"); CH = tinta("osso", "#f4e8cc", cor2="#8a5f4a"); CDA = tinta("corda", "#f0e2c0")
# tigela com nervuras, aba curta e mabisashi
cupula("tig", H, [(Z + .16, .72, .73, .72, 3.6), (Z + .34, .74, .75, .75, 3.4), (Z + .56, .66, .67, .68, 3), (Z + .72, .46, .47, .48, 2.6), (Z + .80, .18, .18, .18, 2.2)], n=18, bisel=.02, tinta=PT)
for k in range(10):
    a = math.radians(36 * k + 18); q = []
    for z, h in ((.20, .735), (.36, .755), (.57, .68), (.73, .48), (.80, .20)): x, y = (math.copysign(abs(math.cos(a)) ** .62, math.cos(a)) * h, math.copysign(abs(math.sin(a)) ** .62, math.sin(a)) * h); q.append((x, y, Z + z))
    tubo(f"su{k}", q, [.045, .045, .042, .036, .03], n=7, lados=5, tinta=LC if k % 2 else OU, grupo=G)
torno("teh", [(.22, 0), (.23, .05), (.15, .09), (.10, .17), (.02, .19)], 10, pos=(0, 0, Z + .77), tinta=OU, grupo=G)
em_arco("aba", H, -158, -22, Z + .05, Z + .24, .76, .78, .74, .06, n=10, abre=.20, bisel=.018, tinta=LC); em_arco("abb", H, -160, -20, Z + .02, Z + .07, .965, .985, .945, .07, n=10, bisel=.012, tinta=OU)
# nuca: quatro laminas lacadas abrindo, com cordao claro costurado
for i in range(4): z = Z + .14 - .20 * i; em_arco(f"sh{i}", H, -14, 194, z - .22, z, .76 + .085 * i, .74, .76 + .085 * i, .06, n=12, abre=.12, bisel=.016, tinta=LC if i % 2 == 0 else PT)
for i in range(3):
    for k, a in enumerate((8, 38, 66, 90, 114, 142, 172)): x, y = (math.copysign(abs(math.cos(math.radians(a))) ** .5, math.cos(math.radians(a))), abs(math.sin(math.radians(a))) ** .5); r = .80 + .10 * i; z = Z + .01 - .20 * i; faixa(f"co{i}{k}", [(x * (r + .010), y * (r + .010), z + .03), (x * (r + .045), y * (r + .045), z - .10)], .07, .03, lado=(-y, x, 0), bisel=.006, tinta=CDA, grupo=G)
for s in (1, -1): q = placa(f"fk{s}", [(-.16, -.16, 1), (.14, -.18, 1), (.20, .12), (.04, .22, 1), (-.14, .14)], .08, centro=False, suave=2, bisel=.02, miolo=.025, miolo_borda=.05, tinta=tinta("pintura", "#2a2530", fio="#e9b649", miolo="#a8242c"), grupo=G); mover(q, rot=(0, 0, s * 64), pos=(s * .84, -.52, Z + .10)); mover(torno(f"fm{s}", [(.06, 0), (.05, .03), (.01, .035)], 8, tinta=OU, grupo=G), rot=(90, 0, s * 64), pos=(s * .885, -.55, Z + .09))
# chifres: um inteiro com anel, outro com a ponta partida e enrolada em papel
for s in (1, -1):
    P = [(s * .48, -.42, Z + .40), (s * .86, -.56, Z + .62), (s * 1.10, -.60, Z + 1.04), (s * .98, -.56, Z + 1.48)]; P = P if s > 0 else P[:3] + [(-1.12, -.60, Z + 1.20)]
    tubo(f"ch{s}", P, [.20, .165, .11, .015] if s > 0 else [.20, .165, .125, .105], n=12, lados=8, ponta="fina" if s > 0 else "reta", aneis=8, fundo_anel=.08, tinta=CH, grupo=G); q = aro(f"ca{s}", .21, .13, .05, lados=9, tinta=OU, grupo=G); apontar(q, (s * .585, -.465, Z + .455), (s * .9, -.58, Z + .66))
for i in range(2): placa(f"sd{i}", [(0, 0, 1), (.10, 0, 1), (.10, -.14, 1), (.17, -.14, 1), (.17, -.30, 1), (.08, -.30, 1), (.08, -.17, 1), (0, -.17, 1)], .025, centro=False, bisel=.004, pos=(-1.16 + .10 * i, -.70 + .05 * i, Z + .92), rot=(0, 10 - 16 * i, 12), tinta=tinta("tecido", "#fbf6ea"), grupo=G)
tubo("sdc", [(-.96, -.58, Z + .92), (-1.10, -.72, Z + .93), (-1.24, -.60, Z + .97), (-1.10, -.48, Z + .96), (-.96, -.58, Z + .92)], .035, n=12, lados=5, tinta=CDA, grupo=G)
# lua de ouro na testa com a cara do oni embaixo
placa("lua", "lua", .07, tam=(.86, None), bisel=.02, pos=(0, -.79, Z + .70), rot=(-16, -90, 0), tinta=OU, grupo=G); torno("lub", [(.13, 0), (.12, .05), (.02, .07)], 10, pos=(0, -.735, Z + .36), rot=(80, 0, 0), tinta=OU, grupo=G); gema("lug", .075, .06, 8, pos=(0, -.80, Z + .37), tinta=gem("#ff4a4a", .3), grupo=G)
caixa("lus", (.16, .30, .16), (0, -.70, Z + .46), bisel=.03, tinta=OU, grupo=G)
# meia mascara (menpo): cobre do nariz para baixo, sobra o olhar
em_arco("men", H, -168, -12, Z - .64, Z - .12, .72, .74, .70, .07, n=12, bisel=.02, tinta=LC); organico("mea", [bola((0, -.77, Z - .10), (.14, .13, .12)), bola((-.10, -.76, Z - .15), (.09, .08, .07)), bola((.10, -.76, Z - .15), (.09, .08, .07)), capsula((-.16, -.76, Z - .30), (-.46, -.70, Z - .20), .07, .06), capsula((.16, -.76, Z - .30), (.46, -.70, Z - .20), .07, .06), capsula((-.28, -.76, Z - .56), (.28, -.76, Z - .56), .10, .10), bola((0, -.80, Z - .58), (.15, .10, .10)), tirar(capsula((-.26, -.80, Z - .40), (.26, -.80, Z - .40), .065, .065), cor="#2b0d12")], mistura=.045, triangulos=640, tinta=tinta("pintura", "#a8242c"), grupo=G)
for s in (1, -1): garra(f"ps{s}", (s * .24, -.79, Z - .48), (s * .27, -.87, Z - .20), .055, (s * .02, -.02, 0), lados=6, tinta=CH, grupo=G); garra(f"pi{s}", (s * .12, -.79, Z - .34), (s * .12, -.84, Z - .46), .035, lados=5, tinta=CH, grupo=G); mecha(f"bg{s}", [(s * .08, -.86, Z - .25), (s * .30, -.90, Z - .24), (s * .50, -.84, Z - .36), (s * .58, -.80, Z - .58)], .13, .5, n=6, tinta=tinta("pelo", "#f0e6d6", cor2="#ffffff"), grupo=G)
mecha("cav", [(0, -.80, Z - .62), (0, -.90, Z - .78), (.03, -.86, Z - 1.02)], .22, .5, n=5, tinta=tinta("pelo", "#f0e6d6", cor2="#ffffff"), grupo=G)
veste(N, H); efeito(G, "Sopro", (0, -.9, Z - .4), (0, -1, 0))
fecha(PASTA, "corpo", [(0, 0, Z + .25, 3.0), (0, 0, Z + .25, 3.0, (.9, .6, .15))], textura=1024, clarao=.05)
