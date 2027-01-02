"""Fotos de prova: abre os .glb da biblioteca, poe no boneco R15 com a mesma conta do studio/Encaixe.luau e fotografa.
As particulas sao SIMULADAS aqui a partir das receitas de studio/Efeitos.luau (tamanho, vida, velocidade, cor); nao e captura do Roblox.
uso: blender -b --factory-startup -P prova.py -- trabalho.json      (quem chama e fotos.py)"""
import os, sys, json, math, random
import numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, os.path.dirname(os.environ["FORJA"])]
import bpy
from mathutils import Matrix, Vector
T = json.load(open(sys.argv[sys.argv.index("--") + 1])); DADOS = json.load(open(T["dados"])); REC, EFE, ITENS, PECAS = DADOS["RECEITAS"], DADOS["ITENS"], DADOS["DADOS"]["ITENS"], DADOS["DADOS"]["PECAS"]
import forjaria as FJ
from forja.revisao import Estudio
A = Matrix(((-1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); Ai = A.inverted()      # Blender -> Roblox
def rb(M): return Ai @ M @ A
def eixos(p, X, Y, Z): return Matrix(((X[0], Y[0], Z[0], p[0]), (X[1], Y[1], Z[1], p[1]), (X[2], Y[2], Z[2], p[2]), (0, 0, 0, 1)))
GARRA = Matrix.Translation((0, -.15, 0)) @ Matrix.Rotation(math.radians(-90), 4, "X")
CORPO = {n: Vector((-c[0], c[2], c[1])) for n, (c, t) in FJ.CORPO.items()}      # ja no eixo do Roblox
def pose(nome):
    """Matriz (no Roblox) de cada parte do corpo. baixo = bracos soltos; direita/esquerda/dois = braco levantado 90 graus, como o Roblox faz com um Tool."""
    M = {n: Matrix.Translation(c) for n, c in CORPO.items()}
    def braco(l, g, abre=0):
        o = Vector(((1.472 if l == "Right" else -1.472), 4.0, 0)); G = Matrix.Translation(o) @ Matrix.Rotation(math.radians(abre), 4, "Y") @ Matrix.Rotation(math.radians(g), 4, "X") @ Matrix.Translation(-o)
        for p in ("UpperArm", "LowerArm", "Hand"): M[l + p] = G @ M[l + p]
    if nome in ("direita", "dois"): braco("Right", 90)
    if nome in ("esquerda", "dois"): braco("Left", 90)
    if nome == "heroi": braco("Right", 62, -14); braco("Left", 40, 10)
    return M
def traz(id):
    c = ITENS[id]["c"]; antes = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{T['bib']}/{c}/{id}/{id}.glb"); N = [o for o in bpy.data.objects if o not in antes]; r = {}
    for o in N:
        if o.type == "MESH": r[o.name.split(".")[0]] = o
    return r
def veste(id, objs, M, pronto=False):
    """Move as pecas para o corpo. Devolve {peca: matriz no Roblox}."""
    d = ITENS[id]; W = {}
    for e in d["e"]:
        if d["uso"] == "vestir" and e[1] == "Corpo": W[e[0]] = M[e[6]] @ eixos(*e[2:6]).inverted()
        if d["uso"] == "segurar" and e[1] in ("PegadaDireita", "PegadaEsquerda"):
            l = "Right" if "Direita" in e[1] else "Left"; q = next((x for x in d["e"] if pronto and x[0] == e[0] and x[1] == e[1].replace("Pegada", "Pronto")), e)
            if e[0] not in W: W[e[0]] = M[l + "Hand"] @ GARRA @ eixos(*q[2:6]).inverted()
    for _ in range(8):
        for n in d["p"]:
            if n not in W and PECAS[n].get("pai") in W: W[n] = W[PECAS[n]["pai"]]
    for n, o in objs.items(): o.matrix_world = rb(W[n]) @ o.matrix_world
    return W
def boneco(M, cor):
    L = FJ.manequim(cor=cor)
    for o in L:
        n = o.name.split(".")[0].replace("boneco_", ""); o.location = (0, 0, 0); o.matrix_world = rb(M[n])
    return L
def curva(k, t):
    for a, b in zip(k, k[1:]):
        if t <= b[0]: q = (t - a[0]) / max(b[0] - a[0], 1e-6); return a[1] + (b[1] - a[1]) * q
    return k[-1][1]
def cor(h): return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
def particulas(e, id, W, w, h, cheio):
    """Estado parado no tempo de cada emissor: quantas estariam vivas, onde e de que tamanho, ja em pixels."""
    d = EFE.get(id) or {}; r = []; cam = e.cam; inv = cam.matrix_world.inverted(); cd = cam.data; dg = e.c.view_layers[0].depsgraph; asp = w / h; f = cd.lens / 36 * max(w, h); rnd = random.Random(id)
    for c in d.get("camadas") or []:
        q = REC[c[1]]
        for x in ITENS[id]["e"]:
            if x[1] != "Efeito" + c[0]: continue
            B = (W[x[0]] if W else Matrix.Identity(4)) @ eixos(*x[2:6]); vida = sum(q["vida"]) / 2; n = c[4] * vida * cheio; n = int(n) + (rnd.random() < n % 1); n = max(n, 1)
            for _ in range(n):
                t = rnd.uniform(.12, .88); v = rnd.uniform(*q["vida"]); i = t * v; a, b = (math.radians(rnd.uniform(-q["abre"], q["abre"])) for _ in "ab"); D = (B.to_3x3() @ (Matrix.Rotation(a, 3, "X") @ Matrix.Rotation(b, 3, "Z") @ Vector((0, 1, 0)))).normalized() * rnd.uniform(*q["vel"]); k = q["arrasto"]; G = Vector(q["acel"])
                s = (1 - math.exp(-k * i)) / k if k else i; pos = B.translation + D * s + G * (i * i / 2 if not k else (i - s) / k); ve = D * math.exp(-k * i) + G * (i if not k else s); P = Ai @ pos; Vb = (Ai.to_3x3() @ ve); L = inv @ P
                if L.z > -.05: continue
                px = lambda L: (w / 2 + L.x / -L.z * f, h / 2 - L.y / -L.z * f); X, Y = px(L); X2, Y2 = px(inv @ (P + Vb * .05)); ang = math.degrees(math.atan2(-(Y2 - Y), X2 - X)) - 90 if q["segue"] else rnd.uniform(-q["balanca"], q["giro"] or q["balanca"]) + rnd.uniform(-q["rot"], q["rot"]) * i
                C1, C2 = cor(c[2]), cor(c[3]); r.append(dict(tex=q["tex"], x=X, y=Y, lado=curva(q["tam"], t) * f / -L.z, ang=ang, alfa=1 - curva(q["transp"], t), cor=[a + (b - a) * t for a, b in zip(C1, C2)], soma=q["brilho"], dist=-L.z - q["perto"]))
    return sorted(r, key=lambda p: -p["dist"])
def fundura(e, w, h, k=4):
    """Distancia da camera ate a malha, um ponto a cada k pixels: esconde a particula que passa por tras."""
    cam = e.cam; cd = cam.data; f = cd.lens / 36 * max(w, h); dg = e.c.view_layers[0].depsgraph; R = cam.matrix_world.to_3x3(); O = cam.location; Z = np.full((h // k, w // k), 1e6, np.float32)
    for j in range(h // k):
        for i in range(w // k):
            d = Vector((((i + .5) * k - w / 2) / f, (h / 2 - (j + .5) * k) / f, -1)); ok, pt, *_ = e.c.ray_cast(dg, O, (R @ d).normalized())
            if ok: Z[j, i] = (pt - O).length / d.length
    return Z
for F in T["fotos"]:
    """F = dict(sai, itens=[...], pose ou None, pronto, giro, w, h, zoom, cor)"""
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    for k in (bpy.data.meshes, bpy.data.materials, bpy.data.images):
        for q in list(k):
            if not q.users: k.remove(q)
    todos, Ws, M, chao = [], {}, pose(F["pose"]) if F.get("pose") else None, 0
    for id in F["itens"]:
        ob = traz(id); Ws[id] = veste(id, ob, M, F.get("pronto")) if M else None; todos += ob.values()
    bpy.context.view_layer.update()
    baixo = min((o.matrix_world @ v.co).z for o in todos for v in o.data.vertices)
    if M: todos += boneco(M, F.get("cor", (.50, .47, .52)))
    for o in todos:
        for cl in o.users_collection: cl.objects.unlink(o)
    bpy.context.view_layer.update(); e = Estudio(todos); e._sol((-.5, .9, .6), 1.6, (.72, .80, 1)); w, h = F["w"], F["h"]; im = np.asarray(e.foto(F.get("giro", (.45, -1, .22)), w, h, zoom=F.get("zoom", .9), foco=F.get("foco")), np.float32); e.c.view_layers[0].update(); P = [q for id in F["itens"] for q in particulas(e, id, Ws[id], w, h, F.get("cheio", 1))]
    e.so_brilho(True); br = np.asarray(e.foto(F.get("giro", (.45, -1, .22)), w, h, zoom=F.get("zoom", .9), foco=F.get("foco")), np.float32); e.so_brilho(False); np.savez(F["sai"], z=fundura(e, w, h) if P else np.zeros((1, 1), np.float32), im=(np.clip(im, 0, 1) * 255).astype(np.uint8), br=(np.clip(br, 0, 1) * 255).astype(np.uint8)); json.dump(dict(p=P, baixo=round(baixo, 3)), open(F["sai"] + ".json", "w"))
    for o in todos:
        if o.name in e.c.collection.objects: pass
    e.fechar(); print("[prova]", F["sai"].split("/")[-1], "ponto mais baixo", round(baixo, 2), "particulas", len(P))
