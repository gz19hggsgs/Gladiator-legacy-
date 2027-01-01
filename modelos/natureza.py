"""Pecas comuns do kit de natureza: folhagem em telha e paletas do bioma."""
import random
import bmesh
from forja import *

# tres tons por familia: fundo escuro, meio, topo claro (cor da folha, cor da ponta)
SALVIA = [("#55755c", "#7a9772"), ("#6b8a63", "#9cb283"), ("#86a173", "#c4d09c")]
COBRE = [("#8a5239", "#b3764c"), ("#a8673f", "#cf9160"), ("#c08052", "#e6bb88")]


def folhagem(nome, copa, comp=1.4, larg=.9, tons=SALVIA, dist=.62, erguer=20, baixo=-.55, semente=1):
    """Cobre a copa com folhas de 6 triangulos, em telha, apontando para fora e para baixo. dist = espaco entre elas."""
    rng = random.Random(f"{nome}{semente}"); me, mw = copa.data, copa.matrix_world
    me.calc_loop_triangles(); tris = [[mw @ me.vertices[i].co for i in t.vertices] for t in me.loop_triangles]
    area = [((b - a).cross(c - a)).length / 2 for a, b, c in tris]; meio = sum(((a + b + c) / 3 * s for (a, b, c), s in zip(tris, area)), Vector()) / sum(area)
    bms = [bmesh.new() for _ in tons]; alts = [{} for _ in tons]; usados = []
    for (a, b, c) in rng.choices(tris, area, k=int(sum(area) / dist ** 2 * 5)):
        u, v = rng.random(), rng.random()
        if u + v > 1: u, v = 1 - u, 1 - v
        p = a + (b - a) * u + (c - a) * v; n = (b - a).cross(c - a).normalized()
        if n.dot(p - meio) < 0: n = -n
        if n.z < baixo or any((p - q).length_squared < dist * dist for q in usados): continue
        usados.append(p)
        fora = Vector((p.x - meio.x, p.y - meio.y, 0)).normalized() + Vector((rng.uniform(-.75, .75), rng.uniform(-.75, .75), -.55))
        d = fora - n * fora.dot(n)
        if d.length < .05: continue
        d.normalize(); e = rng.uniform(.72, 1.28); l = d.cross(n).normalized(); g = math.radians(erguer + rng.uniform(-9, 14))
        d = d * math.cos(g) + n * math.sin(g); nn = l.cross(d).normalized(); L, W = comp * e, larg * e * rng.uniform(.85, 1.1) / 2
        k = min(2, max(0, int((n.z * .5 + .5) * 2.1 + rng.uniform(-.55, .75)))); bm = bms[k]; o = p - n * .10 - d * L * .18
        co = [o, o + d * L * .46 - l * W - nn * .06, o + d * L * .46 + l * W - nn * .06, o + d * L - nn * L * .20, o + d * L * .42 + nn * W * .34]
        B, E_, R, T, M = [bm.verts.new(x) for x in co]
        for f in ((B, R, M), (R, T, M), (T, E_, M), (E_, B, M), (B, E_, T), (B, T, R)): bm.faces.new(f)
        for x, t in zip(co, (0, .45, .45, 1, .4)): alts[k][tuple(round(w, 3) for w in x)] = t
    for k, bm in enumerate(bms):
        if not bm.faces: bm.free(); continue
        fechar(bm, f"{nome}_{k}", tinta=tinta("pele", tons[k][0], cor2=tons[k][1]), alt=lambda c, A=alts[k]: A.get(tuple(round(w, 3) for w in c), .5), facetas=True, peso_uv=.55)
    return len(usados)


def nuvem(nome, centro, tam, tons=SALVIA, lobulos=6, triangulos=170, giro=0, **k):
    """Copa em lobulos irregulares, ja coberta de folhas."""
    (x, y, z), (a, b, h) = centro, tam; ms = [bola(centro, (a * .60, b * .60, h * .92))]
    for i in range(lobulos):
        g = math.radians(i * 360 / lobulos + giro + sorteio(-14, 14)); e, q = sorteio(.36, .52), sorteio(.54, .70)
        ms.append(bola((x + math.cos(g) * a * q, y + math.sin(g) * b * q, z - h * sorteio(.18, .50)), (a * e, b * e, h * sorteio(.50, .68))))
    ms.append(bola((x + a * sorteio(-.2, .2), y + b * .1, z + h * .55), (a * .40, b * .42, h * .62)))
    cp = organico(nome, ms, mistura=.07, triangulos=triangulos, tinta=tinta("pele", tons[0][0]))
    return cp, folhagem(f"fo_{nome}", cp, tons=tons, **k)
