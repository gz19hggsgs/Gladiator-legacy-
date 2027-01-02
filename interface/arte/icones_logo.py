"""Logotipo: letras de bronze entalhadas sobre placa de pedra, com elmo de arena e louros."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estojo import *
novo("Logo", "fantasia", 31); FONTE = os.environ.get("FONTE_LOGO", "/tmp/claude-0/s/438595172566/scratchpad/fontes/DenkOne-Regular.ttf")
with icone("Logo", 0, (.10, -1, .05)) as p:
    import bpy, bmesh
    from mathutils import Matrix
    from forja.nucleo import fechar
    fonte = bpy.data.fonts.load(FONTE)
    def letra(nome, c, alt, cor):
        """Letra 3D de bronze com a mesma fonte da interface."""
        cu = bpy.data.curves.new(nome, "FONT"); cu.font = fonte; cu.body, cu.size, cu.align_x = c, alt * 1.4, "CENTER"; cu.extrude, cu.bevel_depth, cu.bevel_resolution, cu.offset, cu.resolution_u = .14, .075, 0, .02, 4
        o = bpy.data.objects.new(nome + "_t", cu); C.colecao.objects.link(o); v = C.cena.view_layers[0]; v.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(v.depsgraph)); bm = bmesh.new(); bm.from_mesh(me); bpy.data.objects.remove(o)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if len(e.link_faces) == 1], sides=0); bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, "X")); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
        return fechar(bm, nome, cor, None, (0, 0, 0), (0, 0, 0), bordas={f: 1.0 for f in bm.faces if .25 < abs(f.normal.y) < .95})
    def palavra(nome, s, alt, z, abre, arco, cor):
        L = [letra(f"{nome}{i}", c, alt, cor) for i, c in enumerate(s)]; q = [(min(v.co.x for v in o.data.vertices), max(v.co.x for v in o.data.vertices)) for o in L]; larg = sum(b - a for a, b in q) + abre * (len(L) - 1); x = -larg / 2
        for o, (a, b) in zip(L, q): m = x + (b - a) / 2; u = m / (larg / 2); mover(o, pos=(m - (a + b) / 2, 0, z - u * u * arco)); x += b - a + abre
        return larg
    a = palavra(p + "G", "GLADIATOR", 2.3, .25, .10, .34, tinta("ouro", "#eda83c")); b = palavra(p + "L", "LEGACY", 1.25, -1.50, .20, 0, tinta("metal", "#e6e4ee", fio="#ffffff", miolo="#8f93b0")); print("LARG", a, b)
    # placa de pedra por tras de cada palavra
    placa(p + "pg", [(-a / 2 - .62, .35, 1), (-a / 2 - .30, .92, 1), (-a / 4, 1.20), (0, 1.30), (a / 4, 1.20), (a / 2 + .30, .92, 1), (a / 2 + .62, .35, 1), (a / 2 + .36, -1.15, 1), (a / 2 - .4, -1.45, 1), (0, -1.25), (-a / 2 + .4, -1.45, 1), (-a / 2 - .36, -1.15, 1)], .5, centro=False, suave=4, bisel=.16, pos=(0, .42, 1.15), tinta=tinta("pedra", "#4c4568", rachaduras=.5))
    placa(p + "pl", [(-b / 2 - 1.1, 0, 1), (-b / 2 - .35, .95, 1), (b / 2 + .35, .95, 1), (b / 2 + 1.1, 0, 1), (b / 2 + .35, -.98, 1), (-b / 2 - .35, -.98, 1)], .46, centro=False, bisel=.12, pos=(0, .36, -1.05), tinta=tinta("pintura", "#7c2e33")); placa(p + "pl2", [(-b / 2 - 1.45, 0, 1), (-b / 2 - .5, 1.17, 1), (b / 2 + .5, 1.17, 1), (b / 2 + 1.45, 0, 1), (b / 2 + .5, -1.2, 1), (-b / 2 - .5, -1.2, 1)], .36, centro=False, bisel=.10, pos=(0, .46, -1.05), tinta=BRONZE)
    for s in (1, -1):
        gema(p + f"g{s}", .24, .2, 8, pos=(s * (b / 2 + .62), .05, -1.05), tinta=gem(CIANO, .7))
        mover([lamina(p + f"e{s}", 4.9, 1.15, .30, "heroi", fio=.34, sulco=.28, pos=(0, 0, .2), tinta=ACO), caixa(p + f"eg{s}", (1.9, .5, .34), (0, 0, 0), bisel=.09, tinta=OURO)], rot=(0, s * 50, 0), pos=(s * 1.15, .95 + .1 * s, 1.35))
        R = 2.05; tubo(p + f"lt{s}", [(s * math.sin(math.radians(a)) * R, .55, math.cos(math.radians(a)) * R + 3.55) for a in range(150, 22, -14)], .09, n=14, lados=6, tinta=OURO)
        for i in range(7):
            a = math.radians(138 - 110 * i / 6)
            for k in (1, -1): q = placa(p + f"lf{s}{i}{k}", [(0, 0, 1), (.25, .40), (.04, .88, 1), (-.21, .42)], .14, centro=False, suave=3, bisel=.04, tinta=OURO); mover(q, rot=(0, s * (math.degrees(a) - 90 + 40 * k), 0), pos=(s * math.sin(a) * R, .5 - .06 * k, math.cos(a) * R + 3.55))
    # elmo de frente: calota, aba da testa, guarda das bochechas e crista
    L = [torno(p + "h", [(1.02, -.95), (1.16, -.2), (1.14, .55), (.86, 1.15), (.42, 1.45), (.03, 1.55)], 26, suave=6, tinta=BRONZE)]; escavar(L[0], [(-.80, .30, 1), (.80, .30, 1), (.74, -.16), (.24, -.22, 1), (.20, -1.2, 1), (-.20, -1.2, 1), (-.24, -.22, 1), (-.74, -.16)], (0, 0), fundo=.35, buraco="#1a1220")
    for s in (1, -1): L += [placa(p + f"bo{s}", [(s * .26, -.28, 1), (s * .98, -.20), (s * 1.02, -.85), (s * .62, -1.62, 1), (s * .30, -1.35)], .26, centro=False, suave=3, bisel=.08, pos=(0, -1.0, 0), tinta=BRONZE), placa(p + f"so{s}", [(0, .20, 1), (s * .9, .62), (s * 1.22, .60, 1), (s * .95, .28), (s * .14, -.10, 1)], .24, centro=False, suave=3, bisel=.06, pos=(0, -1.12, .12), tinta=OURO)]
    L += [faixa(p + "fx", [(0, -1.20, .45), (0, -1.02, .98), (0, -.5, 1.42), (0, .3, 1.52)], .30, .14, tinta=OURO), gema(p + "j", .2, .16, 8, pos=(0, -1.28, .62), tinta=gem("#e0503c", .5)), placa(p + "cr", [(-.95, 1.05, 1), (-1.55, 1.15), (-1.45, 1.95), (-.75, 2.65), (.3, 2.85), (1.3, 2.3), (1.7, 1.2), (1.6, .2, 1), (1.05, .9), (.3, 1.5), (-.4, 1.45)], .74, centro=False, suave=4, bisel=.16, rot=(0, 0, 90), tinta=tinta("pelo", "#c4362f", cor2="#f0825a", eixo="z"))]
    mover(L, esc=1.02, pos=(0, .15, 3.75))
revela(PASTA)
