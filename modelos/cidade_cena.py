"""Cena de demonstracao das cidades: monta casas pelas receitas de montagens.py a partir dos GLB e renderiza no Blender. Nao e captura do jogo.
uso: blender -b --factory-startup -P cidade_cena.py -- <cena> saida.jpg [largura] [amostras]     (depois: cena_final.py)"""
import bpy, bmesh, sys, math, os, json, random, glob
from mathutils import Vector, noise, Matrix
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); from montagens import M
arg = sys.argv[sys.argv.index("--") + 1:]; qual, sai = arg[0], arg[1]; LG, AM = int(arg[2]) if len(arg) > 2 else 1600, int(arg[3]) if len(arg) > 3 else 24
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; R = random.Random(5); OBJ, CAT = {}, json.load(open(f"{A}/biblioteca/catalogo.json"))
def lin(h): h = h.lstrip("#"); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))
def carrega(f):
    bpy.ops.import_scene.gltf(filepath=f)
    for o in list(bpy.context.selected_objects):
        if o.type == "MESH": OBJ[o.name] = (o.data, o.matrix_world.to_3x3().to_4x4()); bpy.data.objects.remove(o)
NEON = {"padrao": "#ffc978"}
def nova(n, m, luz=1.0):
    d, q = OBJ[n]; o = bpy.data.objects.new(n, d); S.collection.objects.link(o); o.matrix_world = m @ q; return o
def por(n, x=0, y=0, z=0, g=0, e=1.0, base=None):
    m = (base or Matrix()) @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(g), 4, "Z") @ Matrix.Scale(e, 4)
    if n in M: [por(*i, base=m) for i in M[n]]; return
    if n not in OBJ and n in CAT: d = CAT[n]; f = f"{A}/biblioteca/{d['categoria']}/{d['familia']}/{d['familia']}.glb"; carrega(f)
    if n in CAT and "escala" in CAT[n] and CAT[n]["escala"] != 1: m = m @ Matrix.Scale(CAT[n]["escala"], 4)
    nova(n, m)
    if n + "Luz" in OBJ:
        o = nova(n + "Luz", m); k = lin(NEON.get(n, NEON["padrao"])); mt = bpy.data.materials.get(f"luz{k}") or bpy.data.materials.new(f"luz{k}"); mt.use_nodes = True; b = mt.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (0, 0, 0, 1); b.inputs["Emission Color"].default_value = (*k, 1); b.inputs["Emission Strength"].default_value = .9
        if not o.data.get("nz"): o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(mt)
        if LUZ: c = sum((Vector(c) for c in o.bound_box), Vector()) / 8; l = bpy.data.lights.new("l", "POINT"); l.color = k; l.energy = LUZ; l.shadow_soft_size = .8; lo = bpy.data.objects.new("l", l); S.collection.objects.link(lo); lo.location = o.matrix_world @ c; lo.visible_camera = False
def mat(n, cor, rug=.95, cor2=None, esc=.15, **k):
    m = bpy.data.materials.new(n); m.use_nodes = True; T = m.node_tree; b = T.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = rug; b.inputs["Base Color"].default_value = (*lin(cor), 1)
    if cor2:
        t = T.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = esc; t.inputs["Detail"].default_value = 6; g = T.nodes.new("ShaderNodeTexCoord"); T.links.new(g.outputs["Object"], t.inputs["Vector"]); r = T.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .38, .62; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*lin(cor), 1), (*lin(cor2), 1); T.links.new(t.outputs["Fac"], r.inputs["Fac"]); T.links.new(r.outputs["Color"], b.inputs["Base Color"])
    for a, v in k.items(): b.inputs[a.replace("_", " ")].default_value = v
    return m
def malha(n, f, x0, x1, y0, y1, p, m):
    bm = bmesh.new(); nx, ny = int((x1 - x0) / p), int((y1 - y0) / p); V = [[bm.verts.new((x0 + i * p, y0 + j * p, f(x0 + i * p, y0 + j * p))) for j in range(ny + 1)] for i in range(nx + 1)]
    for i in range(nx):
        for j in range(ny): bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1])).smooth = True
    me = bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); me.materials.append(m); o = bpy.data.objects.new(n, me); S.collection.objects.link(o); return o
def sol(de, f, c, ang=.03): l = bpy.data.lights.new("s", "SUN"); l.energy, l.color, l.angle = f, c, ang; o = bpy.data.objects.new("s", l); S.collection.objects.link(o); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = Vector(de).to_track_quat("Z", "Y")
def camera(de, para, lente=35): c = bpy.data.cameras.new("c"); c.lens = lente; c.clip_end = 3000; o = bpy.data.objects.new("c", c); S.collection.objects.link(o); o.location = de; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (Vector(de) - Vector(para)).to_track_quat("Z", "Y"); S.camera = o
def ceu(cor, f): w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (*lin(cor), 1); b.inputs[1].default_value = f
ru = lambda x, y, e, a: noise.noise(Vector((x * e, y * e, 3.1))) * a
def calcada(pontos, larg, cor=("#9a9189", "#877f86", "#aaa097"), passo=3.4, z=.0, sem=1):
    """Caminho de lajes so para a foto."""
    r = random.Random(sem); ms = [mat("cal" + c, c) for c in cor]; bm = [bmesh.new() for _ in cor]
    for (x0, y0), (x1, y1) in zip(pontos, pontos[1:]):
        d = Vector((x1 - x0, y1 - y0, 0)); L = d.length; d.normalize(); l = Vector((-d.y, d.x, 0)); n = int(L / passo)
        for i in range(n):
            k = int(larg / 4)
            for j in range(k):
                c = Vector((x0, y0, 0)) + d * ((i + .5) * passo) + l * ((j + .5 - k / 2) * larg / k + (r.uniform(-.3, .3))) + d * (passo * .5 * (j % 2)); a, b = larg / k / 2 - .15, passo / 2 - .15; h = z + .22 + r.uniform(-.06, .06); q = bm[r.randrange(len(cor))]; V = [q.verts.new(c + l * (s * a * e + r.uniform(-.15, .15)) + d * (t * b * e + r.uniform(-.15, .15)) + Vector((0, 0, hh))) for hh, e in ((z - .5, 1), (h - .12, 1), (h, .88)) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                for f in ((8, 9, 10, 11),) + tuple((o + a_, o + (a_ + 1) % 4, o + 4 + (a_ + 1) % 4, o + 4 + a_) for o in (0, 4) for a_ in range(4)): q.faces.new([V[m] for m in f])
    for q, m in zip(bm, ms): bmesh.ops.recalc_face_normals(q, faces=q.faces); me = bpy.data.meshes.new("cal"); q.to_mesh(me); q.free(); me.materials.append(m); S.collection.objects.link(bpy.data.objects.new("cal", me))
def familias(*fs):
    for f in fs: g = glob.glob(f"{A}/saida/{f}/modelo.glb") or glob.glob(f"{A}/biblioteca/*/*/{f}.glb"); [carrega(x) for x in g[:1]]
def rua(c, xs, y0, y1): [por(c + "CaminhoReto", x, y, 0) for x in xs for y in range(y0, y1, 16)]
def travessa(c, y, x0, x1): [por(c + "CaminhoReto", x, y, 0, 90) for x in range(x0, x1, 16)]
def varios(txt, e=1.0):
    """Linhas 'Peca x y giro [escala]' para espalhar objetos."""
    for l in txt.strip().splitlines(): p = l.split(); por(p[0], float(p[1]), float(p[2]), 0, float(p[3]), float(p[4]) if len(p) > 4 else e)
def mata(L): [por(n, x, y, 0, R.uniform(0, 360), e) for n, x, y, e in L]
def terreno(c1, c2, x0=-300, x1=300, k=.2): return malha("chao", lambda x, y: ru(x, y, .01, 1.2) - .5 + max(0, y - 125) * k + max(0, abs(x) - 95) * k, x0, x1, -120, 420, 6, mat("g" + c1, c1, cor2=c2, esc=.05))
LUZ = 0; NEV = ("#c3d2df", .8); DIST = (120, 520)
def linha(c, fundo="#6c8050"):
    """Todas as construcoes de uma cidade lado a lado, para conferir encaixes."""
    familias(c.lower() + "_casas", c.lower() + "_urbano"); K = [k for k in M if k.startswith(c)]; n = math.ceil(len(K) / 2); malha("chao", lambda x, y: 0, -400, 400, -200, 500, 50, mat("g", fundo)); NEON["padrao"] = COR_LUZ[c]
    for i, k in enumerate(K): por(k, (i % n - (n - 1) / 2) * 43 + (14 if i >= n else 0), 56 * (i // n), 0, 24)
    sol((-.55, -.60, .62), 4.0, (1, .91, .76)); sol((.8, -.2, .5), .5, (.7, .82, 1)); ceu("#a9c3dd", .95); camera((-6, -62 - 17 * n, 50), (5, 16, 26), 26) if c == "Eldoria" else camera((-6, -62 - 17 * n, 50), (2, 16, 20), 27.5)
COR_LUZ = dict(Valdora="#ffc978", Ironhold="#ff8f3c", Silverbrook="#ffdca0", Stonehaven="#ffb04a", Eldoria="#7fe6e0", Ravenwood="#c9a8ff")
if qual.startswith("linha_"): linha(qual[6:])
else: exec(open(f"{A}/cenas_cidades/{qual}.py").read())
S.render.engine = "CYCLES"; c = S.cycles; c.device = "CPU"; c.samples = AM; c.use_denoising = True; c.max_bounces = 4; c.use_adaptive_sampling = True; c.adaptive_threshold = .04
S.render.resolution_x, S.render.resolution_y = LG, LG * 9 // 16; S.view_settings.view_transform = "Standard"; S.render.image_settings.file_format = "PNG"; S.render.filepath = sai[:-4] + "_a.png"; bpy.ops.render.render(write_still=True)
m = bpy.data.materials.new("dist"); m.use_nodes = True; T = m.node_tree; T.nodes.clear(); cd, mr, em, ou = (T.nodes.new(k) for k in ("ShaderNodeCameraData", "ShaderNodeMapRange", "ShaderNodeEmission", "ShaderNodeOutputMaterial")); mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = DIST; T.links.new(cd.outputs["View Distance"], mr.inputs["Value"]); T.links.new(mr.outputs["Result"], em.inputs["Color"]); T.links.new(em.outputs[0], ou.inputs["Surface"])
for o in S.objects:
    if o.type == "LIGHT": o.hide_render = True
S.view_layers[0].material_override = m; b = S.world.node_tree.nodes["Background"]; b.inputs[0].default_value = (1, 1, 1, 1); b.inputs[1].default_value = 1; c.samples = 4; c.use_denoising = False; c.max_bounces = 0; S.view_settings.view_transform = "Raw"; S.render.filepath = sai[:-4] + "_d.png"; bpy.ops.render.render(write_still=True); json.dump(dict(nev=NEV, brilho=bool(LUZ), ceu=True), open(sai[:-4] + "_n.json", "w")); print("cena pronta", qual, sum(len(o.data.polygons) for o in S.objects if o.type == "MESH"))
