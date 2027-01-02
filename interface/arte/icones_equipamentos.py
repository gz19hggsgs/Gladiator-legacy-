"""Icones dos 50 equipamentos, fotografados dos proprios modelos 3D (equipamentos/biblioteca/*.glb), com fundo transparente.
uso: blender -b --factory-startup -P icones_equipamentos.py -- saida parte total [Ids...]      (quem chama e gera_equipamentos.sh)"""
import os, sys, json, math
import numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); EQ = f"{AQ}/../../equipamentos"; sys.path[:0] = [f"{EQ}/fonte", EQ, os.path.dirname(os.environ["FORJA"])]
import bpy
from mathutils import Matrix, Vector
from forja.revisao import Estudio
from itens import *
SAI, K, N, *SO = sys.argv[sys.argv.index("--") + 1:]; K, N = int(K), int(N); SO = SO or list(I); os.makedirs(SAI, exist_ok=True)
# categoria: (giro no plano da foto, de onde a camera ve). Par = as duas cruzadas; mao = as duas pecas mais perto uma da outra
POSE = {1: (38, (.30, -1, .16)), 2: (42, (.30, -1, .16)), 3: (44, (.30, -1, .16)), 5: (34, (.30, -1, .16)), 7: (40, (.30, -1, .16)), 8: (30, (.24, -1, .16)), 9: (45, (.34, -1, .16)), 10: (45, (.30, -1, .16)), 11: (34, (.42, -1, .22)), 12: (36, (.42, -1, .22)), 13: (-26, (.22, -1, .12)), 14: (0, (.62, -1, .42)), 15: (44, (.34, -1, .18)), 16: (0, (.50, -1, .34)), 19: (24, (.30, -1, .14)), 20: (-8, (.42, -1, .16))}
ESPECIAL = {"GrimorioDevorador": (6, (.55, -1, .30)), "LivroMundos": (0, (.45, -1, .62)), "FoiceLouva": (26, (.24, -1, .16)), "BestaEscorpiao": (0, (.75, -1, .40)), "EspinhaWyrm": (30, (.30, -1, .14)), "VinhaCarnivora": (30, (.30, -1, .14))}
def traz(id):
    import glob
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    for k in (bpy.data.meshes, bpy.data.materials, bpy.data.images):
        for q in list(k):
            if not q.users: k.remove(q)
    bpy.ops.import_scene.gltf(filepath=glob.glob(f"{EQ}/biblioteca/*/{id}/{id}.glb")[0]); return [o for o in bpy.data.objects if o.type == "MESH"]
def centro(L): P = [o.matrix_world @ Vector(c) for o in L for c in o.bound_box]; return Vector([(min(p[i] for p in P) + max(p[i] for p in P)) / 2 for i in range(3)])
def gira(L, M):
    for o in L: o.matrix_world = M @ o.matrix_world
for id in [x for i, x in enumerate(SO) if i % N == K]:
    L = traz(id); c = I[id][0]; bpy.context.view_layer.update(); g, olhar = ESPECIAL.get(id) or POSE.get(c, (0, (.45, -1, .24))); A, B = [o for o in L if "Esquerda" in o.name], [o for o in L if "Direita" in o.name]
    if c in (4, 6) and A and B:      # par: cruza as duas
        for l, s in ((A, 1), (B, -1)): m = centro(l) - Vector((0, 0, .55 if c == 6 else 0)); gira(l, Matrix.Translation((0, .5 * s, 0)) @ Matrix.Rotation(math.radians((46 if c == 6 else 36) * s), 4, "Y") @ Matrix.Translation(-m))
        olhar = (0, -1, .14)
    elif c in (17, 18, 25):      # uma para cada lado do corpo: aproxima
        for o in L: s = 1 if centro([o]).x > 0 else -1; gira([o], Matrix.Translation((-.60 * s, 0, 0)))
        olhar = (.40, -1, .26)
    elif g: m = centro(L); gira(L, Matrix.Rotation(math.radians(g), 4, "Y") @ Matrix.Translation(-m))
    for o in L:
        for k in o.users_collection: k.objects.unlink(o)
    bpy.context.view_layer.update(); e = Estudio(L); e._sol((-.5, .9, .6), 1.5, (.80, .84, 1)); bg = next(q for q in e.w.node_tree.nodes if q.type == "BACKGROUND"); bg.inputs[1].default_value = .80
    im = np.asarray(e.foto(olhar, 640, 640, zoom=.97, lente=90), np.float32); e.so_brilho(True); br = np.asarray(e.foto(olhar, 640, 640, zoom=.97, lente=90), np.float32); im[..., :3] = 1 - (1 - np.clip(im[..., :3], 0, 1)) * (1 - np.clip(br[..., :3] * br[..., 3:], 0, 1) * .55)
    np.save(f"{SAI}/{id}.npy", (np.clip(im, 0, 1) * 255).astype(np.uint8)); e.fechar(); print("[icone]", id)
