"""Retratos: fotografa cada variacao sozinha sobre um chao de diorama e monta a folha variacoes.jpg da familia."""
import os, math
import bpy, bmesh
import numpy as np
from forja.nucleo import C
from forja.revisao import Estudio

def _linear(h): h = h.lstrip("#"); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))

def _chao(e, objs, cor, agua):
    lo, hi = e.lo, e.hi; z0 = [v for o in objs for v in (o.matrix_world @ q.co for q in o.data.vertices) if v.z < lo.z + (hi.z - lo.z) * .18 + .3]
    x0, x1, y0, y1 = min(v.x for v in z0), max(v.x for v in z0), min(v.y for v in z0), max(v.y for v in z0); c = ((x0 + x1) / 2, (y0 + y1) / 2); r = max(x1 - x0, y1 - y0) * .5 + (hi - lo).length * .07
    bm = bmesh.new(); n = 40; ry = max((y1 - y0) * .5 + (hi - lo).length * .09, r * .55); V = []
    for k, (q, z) in enumerate(((1, -.002 * r), (1.02, -.05 * r), (.90, -.16 * r), (.5, -.26 * r))): V.append([bm.verts.new((c[0] + math.cos(a) * r * q * (1 + .035 * math.sin(3 * a + 1) + .02 * math.sin(7 * a)), c[1] + math.sin(a) * ry * q * (1 + .035 * math.sin(3 * a + 1)), z)) for a in (i * math.tau / n for i in range(n))])
    f = bm.faces.new(V[0]); f.material_index = 0
    for a, b in zip(V, V[1:]):
        for i in range(n): bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n])).material_index = 1 if a is not V[0] else 0
    bm.faces.new(V[-1]).material_index = 1; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("chao"); bm.to_mesh(me); bm.free()
    for q in (cor, "#6b5a50" if not agua else cor):
        m = bpy.data.materials.new("chao"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*_linear(q), 1); b.inputs["Roughness"].default_value = .25 if agua else .95; me.materials.append(m)
    o = bpy.data.objects.new("chao", me); e.c.collection.objects.link(o); e.pts = np.concatenate([e.pts, np.array([q.co[:] for q in me.vertices], e.pts.dtype)]); return o

def retratos(pasta, lado=420, chao="#74875a", agua=(), sem_chao=(), colunas=None, escuro=False, giro=(.62, -1, .40), capas=False):
    import subprocess, tempfile, json
    gr = {}
    for o in C.finais: n = o.name.split(".")[0]; n = n[:-3] if n.endswith("Luz") else n; gr.setdefault(n, []).append(o)
    dados, dirt = [], tempfile.mkdtemp()
    for i, (n, objs) in enumerate(gr.items()):
        e = Estudio(objs); d = e.hi - e.lo; tri = sum(len(p.vertices) - 2 for o in objs for p in o.data.polygons); c = None
        bg = next(q for q in e.w.node_tree.nodes if q.type == "BACKGROUND")
        if escuro: bg.inputs[1].default_value = .34; e._sol((-.8, .85, .5), 1.1, (.52, .74, 1))
        if n not in sem_chao: c = _chao(e, objs, "#3d7f86" if n in agua else chao, n in agua)
        im = e.foto(giro, lado, lado, zoom=.90); np.save(f"{dirt}/{i}.npy", (np.clip(im, 0, 1) * 255).astype(np.uint8))
        if any(o.get("neon") is not None for o in objs) or C.imagens.get("emissao"):
            e.so_brilho(True); np.save(f"{dirt}/{i}b.npy", (np.clip(e.foto(giro, lado, lado, zoom=.90), 0, 1) * 255).astype(np.uint8)); e.so_brilho(False)
        if c: me = c.data; bpy.data.objects.remove(c, do_unlink=True); bpy.data.meshes.remove(me)
        e.fechar(); dados.append((n, f"{d.x:.1f} x {d.y:.1f} x {d.z:.1f}", tri))
    json.dump(dict(dados=dados, lado=lado, colunas=colunas, escuro=escuro, titulo=C.nome, sai=os.path.join(pasta, "variacoes.jpg"), capas=os.path.join(pasta, "capas") if capas else None), open(f"{dirt}/d.json", "w"))
    subprocess.run(["/opt/ferramentas/geo/bin/python", os.path.join(os.path.dirname(os.path.abspath(__file__)), "folha.py"), dirt], check=True, env={k: v for k, v in os.environ.items() if not k.startswith("PYTHON")})
