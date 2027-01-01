"""Cenas de demonstracao: importa os GLB da biblioteca e monta um canto da floresta, a cachoeira e a gruta. Render no Blender, nao e captura do jogo.
uso: blender -b --factory-startup -P cena.py -- floresta|cachoeira|caverna saida.jpg [largura] [amostras]"""
import bpy, bmesh, sys, math, os, json, random
from mathutils import Vector, noise
A = os.path.dirname(os.path.abspath(__file__)); arg = sys.argv[sys.argv.index("--") + 1:]; qual, sai = arg[0], arg[1]; LG, AM = int(arg[2]) if len(arg) > 2 else 1600, int(arg[3]) if len(arg) > 3 else 48
CAT = json.load(open(f"{A}/biblioteca/catalogo.json")); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; lidas = {}; R = random.Random(5)
def lin(h): h = h.lstrip("#"); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))
def familia(f, c):
    if f in lidas: return
    lidas[f] = 1; bpy.ops.import_scene.gltf(filepath=f"{A}/biblioteca/{c}/{f}/{f}.glb")
    for o in bpy.context.selected_objects:
        if o.type == "MESH": o["orig"] = 1; o.hide_render = True
def por(n, x, y, z=0, e=1.0, g=None, brilho=3.0):
    d = CAT[n]; familia(d["familia"], d["categoria"]); g = R.uniform(0, 360) if g is None else g
    for m in (n, n + "Luz"):
        o = bpy.data.objects.get(m)
        if not o: continue
        q = bpy.data.objects.new(m + "_", o.data); S.collection.objects.link(q); q.location = (x, y, z); q.rotation_mode = "XYZ"; q.rotation_euler = (0, 0, math.radians(g)); q.scale = (d["escala"] * e,) * 3
        if m.endswith("Luz"):
            k = lin("#c3a8ff" if n in ("FlorLua", "TapeteDeEstrelas", "CristalLilas") else "#7fe6e0"); mt = bpy.data.materials.get("luz" + str(k)) or bpy.data.materials.new("luz" + str(k)); mt.use_nodes = True; b = mt.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = b.inputs["Emission Color"].default_value = (*k, 1); b.inputs["Emission Strength"].default_value = brilho; q.data = o.data.copy(); q.data.materials.clear(); q.data.materials.append(mt)
            l = bpy.data.lights.new("l", "POINT"); l.color = k; l.energy = (300 if qual == 'caverna' else 90) * brilho; l.shadow_soft_size = .6; l.use_shadow = qual != 'caverna'; lo = bpy.data.objects.new("l", l); S.collection.objects.link(lo); cz = sum((Vector(c) for c in o.bound_box), Vector()) / 8; lo.location = q.matrix_basis @ Vector((cz.x, cz.y, cz.z)) + Vector((0, 0, .4))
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
def camera(de, para, lente=35): c = bpy.data.cameras.new("c"); c.lens = lente; c.clip_end = 2000; o = bpy.data.objects.new("c", c); S.collection.objects.link(o); o.location = de; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (Vector(de) - Vector(para)).to_track_quat("Z", "Y"); S.camera = o
def ceu(cor, f, nev=None):
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (*lin(cor), 1); b.inputs[1].default_value = f
    if nev: pass
ru = lambda x, y, e, a: noise.noise(Vector((x * e, y * e, 3.1))) * a
def espalhar(L, n, area, z, evita=(), semente=1):
    r = random.Random(semente); P = []; t = 0
    while len(P) < n and t < n * 40:
        t += 1; x, y = r.uniform(*area[:2]), r.uniform(*area[2:])
        if any((x - a) ** 2 + (y - b) ** 2 < c * c for a, b, c in evita) or any((x - a) ** 2 + (y - b) ** 2 < 2.2 for a, b in P): continue
        P.append((x, y)); por(r.choice(L), x, y, z(x, y), r.uniform(.8, 1.2), r.uniform(0, 360))

if qual == "floresta":
    tr = lambda x, y: ru(x, y, .025, 5) + ru(x, y, .09, .9) + max(0, y - 20) * .10 - 1.2 * math.exp(-((x - 3 - 8 * math.sin(y * .05)) / 7) ** 2)
    malha("chao", tr, -130, 130, -60, 190, 2, mat("g", "#64784a", cor2="#8a9a5c", esc=.09)); P = lambda n, x, y, e=1, g=None, a=0: por(n, x, y, tr(x, y) - a, e, g)
    P("CarvalhoA", -26, 6, 1.1, 20); P("CarvalhoD", 27, 16, 1.1, 150); P("BetulaB", 16, 42, 1, 0); P("BordoA", -9, 46, 1.1, 10); P("CarvalhoB", -44, 36, 1.1); P("BetulaA", 29, 52); P("BetulaC", 46, 40, 1, 180); P("SecaA", -33, -16, .8, 30)
    for i, (x, y) in enumerate(((-70, 80), (-52, 95), (-30, 88), (-12, 102), (8, 92), (27, 100), (48, 88), (68, 96), (88, 78), (-88, 60), (-20, 125), (36, 126), (60, 120), (0, 130), (-48, 128))): P(("PinheiroA", "PinheiroB", "PinheiroC", "PinheiroA")[i % 4], x, y, .9 + .25 * (i % 3) / 2)
    P("TroncoA", -7, -3, .9, 25, .2); P("RochaA", 16, 3, .9, 200, .3); P("RochaE", -18, 21, 1, 40, .2); P("RochaD", 37, 2, .9, 30, .4); P("TocoA", 9, 20, .9, 0, .2); P("CogumeloGigante", -17, -9, .9, 30, .2); P("CogumeloA", -4.5, -12, .8, 0, .05); P("CogumeloC", 4, -9.5, .8, 0, .05); P("CogumeloD", -11.5, -14, .8); P("ArbustoC", 11, -9, .9); P("ArbustoB", 23, -6); P("ArbustoA", -27, -8); P("ArbustoE", -37, 12); P("PlantaHarpa", 5.5, 9, .8, 15); P("PlantaLeque", -25, -18, .7, 20); P("SamambaiaA", 1, 1.5, 1); P("SamambaiaB", 17, -13, .9); P("RaizRasteira", 20, -14, .8, 200, .1)
    livre = ((-26, 6, 4), (27, 16, 5), (-7, -3, 6), (16, 3, 6), (-17, -9, 5), (37, 2, 7), (-18, 21, 6), (5, 9, 4)); espalhar(("RelvaA", "RelvaB", "RelvaE", "RelvaB", "TrevoA", "RelvaC"), 170, (-46, 50, -24, 44), tr, livre, 2); espalhar(("FlorA", "FlorB", "FlorC", "FlorD", "FlorE", "FlorF", "FlorF"), 42, (-32, 36, -22, 30), tr, livre, 3); espalhar(("SamambaiaA", "SamambaiaB", "LinguaDeVeado", "ArbustoD"), 24, (-48, 50, -14, 44), tr, livre, 4)
    sol((.75, -.35, .62), 4.2, (1, .90, .74)); sol((-.8, -.2, .5), .5, (.7, .82, 1)); ceu("#a9c3dd", .9, (55, 190)); camera((2, -58, 15), (1, 18, 12.5), 31); nev = ("#c3d2df", .85)
elif qual == "cachoeira":
    ag = lambda x, y: .5
    def tr(x, y): lago = ((x / 30) ** 2 + ((y + 6) / 26) ** 2) ** .5; b = -3.5 + 5.6 * min(1.4, max(0, (lago - .72) * 2.4)); return b + ru(x, y, .05, 1.6) + (max(0, min(1, (y - 21) / 5)) * (16 + ru(x, y, .04, 3)) if abs(x) > 3.5 or y > 27 else 0)
    malha("chao", tr, -110, 110, -70, 130, 1.5, mat("g", "#5d744a", cor2="#86985a", esc=.1)); malha("agua", lambda x, y: .5 + ru(x, y, .5, .05), -40, 40, -45, 24, 1, mat("a", "#2f7f86", .08, Alpha=.86)); AG = mat("q", "#dff0f0", .25, Alpha=.72)
    # lamina d'agua so para a cena: no jogo a queda e feita com agua e efeitos
    def queda(x0, x1, y, z1, z0, sai_):
        bm = bmesh.new(); N = 26; V = [[bm.verts.new((x0 + (x1 - x0) * i / N + (i / N - .5) * (1.8 * j / 18 - .6) + 1.1 * noise.noise(Vector((j * .33, i // 24 * 9, 7))) * (i in (0, N)), y - sai_ * math.sin(min(1, j / 7) * 1.57) - .9 * noise.noise(Vector((i * .7, j * .09, 1))), z1 - (z1 - z0) * max(0, (j - 2) / 16) ** 1.5)) for j in range(19)] for i in range(N + 1)]
        for i in range(N):
            for j in range(18): bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1])).smooth = True
        me = bpy.data.meshes.new("q"); bm.to_mesh(me); bm.free(); me.materials.append(AG); S.collection.objects.link(bpy.data.objects.new("q", me))
    ES = mat('esp', '#f1fafa', .9, Alpha=.9)
    def espuma(x, y, r):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r); [setattr(v, 'co', Vector((v.co.x * (1 + .25 * noise.noise(v.co * 1.3)) + x, v.co.y * .8 + y, v.co.z * .34 * (1 + .6 * noise.noise(v.co * 2)) + .5))) for v in bm.verts]; me = bpy.data.meshes.new('e'); bm.to_mesh(me); bm.free(); me.materials.append(ES); S.collection.objects.link(bpy.data.objects.new('e', me))
    P = lambda n, x, y, z=None, e=1, g=0: por(n, x, y, tr(x, y) if z is None else z, e, g)
    P("LabioDeQueda", 0, 19, -.5, 1.05, 0); queda(-3.9, -.4, 12.0, 16.9, .5, 3.6); queda(-1.0, 2.6, 12.3, 17.0, .5, 3.1); queda(2.2, 4.4, 12.6, 16.9, .5, 3.9); [espuma(x, y, r) for x, y, r in ((-3.4, 8.4, 2.2), (-1.0, 7.6, 2.0), (1.5, 8.2, 2.3), (3.6, 8.0, 1.9), (.2, 6.6, 1.6), (-4.8, 9.2, 1.4), (5.0, 9.0, 1.3))]; P("ParedeMolhada", -23, 21, -.8, .95, 8); P("ParedeMolhada", 23.5, 22, -.8, .8, -12); P("AnelDeRespingo", 0, 5, -.9, .8, 0); P("PedraDaQueda", -14, 12, -1, .7, 20); P("RochaA", 21, 4, .6, .9, 200); P("RochaE", -20, -6, .6, .9); P("PedrasDeMargem", -15, -20, .2, 1.1, 20); P("PedrasDeMargem", 20, -12, .3, 1.1, 130)
    P("SalgueiroB", -33, -4, None, 1, 10); P("SalgueiroA", 36, 4, None, .95, 40); P("FetoArvore", -14, 24, None, 1.1); P("FetoArvore", 15, 26, None, 1.2); P("BetulaA", -22, 32, None, 1); P("CarvalhoB", 24, 36, None, 1); P("PinheiroB", 0, 46, None, 1.1); P("PinheiroA", -11, 52, None, 1); P("PinheiroA", 13, 56, None, 1.15); P("BordoB", 41, 24, None, 1.1); P("PinheiroC", -42, 30, None, 1.1); P("PinheiroB", -33, 48, None, 1.1); P("CarvalhoA", 52, 40, None, 1)
    for n, x, y, e in (("VitoriaRegia", -10, -14, .9), ("VitoriaRegia", 9, -21, .7), ("Ninfeia", 2, -12, .9), ("Ninfeia", 13, -8, .8), ("Ninfeia", -4, -24, .9)): P(n, x, y, .56, e, R.uniform(0, 360))
    for n, x, y, e in (("Taboa", -19, -14, .9), ("Taboa", -21.5, -11, .8), ("Junco", 20, -17, 1), ("Taboa", 22, -5, .8), ("Junco", -12, -26, 1), ("IrisDeMargem", 17, -22, .9), ("IrisDeMargem", -23, -18, 1), ("IrisDeMargem", 25, -12, .9)): P(n, x, y, max(-.3, tr(x, y)), e, R.uniform(-40, 40))
    espalhar(("RelvaB", "RelvaE", "SamambaiaA", "FlorC", "FlorB", "LinguaDeVeado"), 40, (-40, 42, -6, 20), tr, ((0, 0, 24),), 6); sol((.55, -.55, .62), 4.0, (1, .93, .80)); ceu("#a9c6dc", .95, (60, 190)); camera((2, -62, 15), (0, 10, 10.5), 31); nev = ("#c8dbe2", .8)
else:
    tr = lambda x, y: ru(x, y, .07, 2.2) + .012 * (x * x) * .55 + max(0, y - 34) * .5; te = lambda x, y: 25 + ru(x + 50, y, .07, 4) - .012 * (x * x) * .7 - max(0, y - 26) * .55
    PD = mat("p", "#4c485c", cor2="#68627a", esc=.14); malha("chao", tr, -60, 60, -50, 80, 1.5, PD); malha("teto", te, -60, 60, -50, 80, 1.5, PD); P = lambda n, x, y, e=1, g=None: por(n, x, y, tr(x, y) - .2, e, g); C = lambda n, x, y, e=1, g=None: por(n, x, y, te(x, y) + .17 * CAT[n]['studs_no_jogo'][1] * e, e, g)   # base de pedra encaixada no teto
    P("ColunaDeCaverna", -19, 22, .92, 0); P("EstalagmiteA", 17, 15, 1.1); P("EstalagmiteB", -11, 9, .9); P("EstalagmiteA", -27, 8, 1); P("EstalagmiteB", 25, 27, 1.2); P("EstalagmiteA", 3, 33, 1.3); por("CristalCiano", 8, 21, tr(8, 21), 1.15, 200, 6); por("CristalLilas", -7, 27, tr(-7, 27), 1.2, 0, 6); por("CristalCiano", 29, 8, tr(29, 8), .8, 100, 5); por("CristalLilas", -21, -3, tr(-21, -3), .8, 40, 5)
    for n, x, y, e in (("EstalactiteA", -4, 14, 1.05), ("EstalactiteB", 13, 24, .9), ("CortinaDePedra", 1, 30, 1.3), ("EstalactiteA", 22, 12, .8), ("EstalactiteA", -18, 8, .8), ("RaizPendente", 9, 8, .9), ("EstalactiteB", -10, 33, 1), ("CortinaDePedra", -24, 24, 1)): C(n, x, y, e, 15)
    for n, x, y, e in (("CogumeloLume", -9, -3, 1.2), ("CogumeloLume", 16, 2, .9), ("CoralEstrela", 9, -1, 1.2), ("FlorLua", -1, 4, 1), ("SinoLumeB", -15, 3, 1.1), ("LanternaDeBrejo", 21, -2, 1.1), ("TapeteDeEstrelas", 2, -7, 1), ("TapeteDeEstrelas", -15, -9, .9)): por(n, x, y, tr(x, y) - .05, e, R.uniform(0, 360), 4)
    for x, y in ((-12, 15), (18, 6), (4, 12)): por("CordaoLume", x, y, te(x, y) + 1.15, 1.3, 20, 4)
    P("RochaF", 5, -10, 1); P("RochaE", 13, -8, .8); P("RochaF", -6, 11, 1.1); sol((.25, -.7, .6), .55, (.62, .74, 1)); ceu("#5d6ea0", .75, (30, 75)); camera((0, -30, 8), (0, 18, 10.5), 24); nev = ("#3a4c78", .55)
S.render.engine = "CYCLES"; c = S.cycles; c.device = "CPU"; c.samples = AM; c.use_denoising = True; c.max_bounces = 5; c.use_adaptive_sampling = True; S.render.threads_mode = "AUTO"
S.render.resolution_x, S.render.resolution_y = LG, LG * 9 // 16; S.view_settings.view_transform = "Standard"; S.render.image_settings.file_format = "PNG"; S.render.filepath = sai[:-4] + ".png"
S.render.filepath = sai[:-4] + "_a.png"; bpy.ops.render.render(write_still=True)
# segunda passada, barata: distancia em cinza, para a nevoa que o juntar() mistura depois
m = bpy.data.materials.new("dist"); m.use_nodes = True; T = m.node_tree; T.nodes.clear(); cd, mr, em, ou = (T.nodes.new(k) for k in ("ShaderNodeCameraData", "ShaderNodeMapRange", "ShaderNodeEmission", "ShaderNodeOutputMaterial")); mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = {"floresta": (45, 190), "cachoeira": (50, 170)}.get(qual, (32, 95)); T.links.new(cd.outputs["View Distance"], mr.inputs["Value"]); T.links.new(mr.outputs["Result"], em.inputs["Color"]); T.links.new(em.outputs[0], ou.inputs["Surface"])
for o in S.objects:
    if o.type == "LIGHT": o.hide_render = True
S.view_layers[0].material_override = m; S.world.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1); S.world.node_tree.nodes["Background"].inputs[1].default_value = 1; c.samples = 4; c.use_denoising = False; c.max_bounces = 0; S.view_settings.view_transform = "Raw"; S.render.filepath = sai[:-4] + "_d.png"; bpy.ops.render.render(write_still=True); json.dump(dict(nev=nev, brilho=qual == "caverna", ceu=qual != "caverna"), open(sai[:-4] + "_n.json", "w")); print("cena pronta", qual)
