"""Renderiza um trecho real do mapa novo no Blender: terreno, malhas, agua e as pecas nas posicoes de saida/plantas.npz. Nao e captura do jogo.
uso: blender -b --factory-startup -P cena.py -- <vista|x,y,z,ax,ay,az,lente> saida.jpg [largura] [amostras] [sem-plantas]"""
import bpy, sys, math, os, json, glob, numpy as np
from mathutils import Vector, Matrix
A = os.path.dirname(os.path.abspath(__file__)); arg = sys.argv[sys.argv.index("--") + 1:]; VISTAS = json.load(open(f"{A}/vistas.json")) if os.path.exists(f"{A}/vistas.json") else {}
v = VISTAS[arg[0]] if arg[0] in VISTAS else dict(c=[float(q) for q in arg[0].split(",")]); CX, CY, CZ, AX, AY, AZ, LENTE = map(float, v["c"])
if "alt" in v: _h = np.load(f"{A}/saida/voxel.npz")["h"]; CY = float(_h[int((CZ + 2048) / 4), int((CX + 2048) / 4)]) + v["alt"]      # altura da camera contada a partir do chao
SAI = arg[1]; LG, AM = int(arg[2]) if len(arg) > 2 else 960, int(arg[3]) if len(arg) > 3 else 16; PLANTAS = "sem-plantas" not in arg; RAIO = v.get("raio", 900); PERTO = v.get("perto", 420); NEV = v.get("nevoa", "#b9c6e4"); DN = v.get("dist", 1500); AF = v.get("afasta", 0)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; BL = lambda p: np.stack([p[..., 0], -p[..., 2], p[..., 1]], -1); cam = np.array([CX, CY, CZ]); alvo = np.array([AX, AY, AZ]); dirv = (alvo - cam) * [1, 0, 1]; dirv /= np.linalg.norm(dirv); ab = math.cos(math.atan(18 / LENTE) + .16)
def lin(h): h = h.lstrip("#"); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))
def vis(x, z, folga=40.): dx, dz = x - cam[0], z - cam[2]; d = np.hypot(dx, dz); return (d < folga) | ((dx * dirv[0] + dz * dirv[2]) > ab * d - folga * .6)
class Nos:
    def __init__(s, n, alfa=False): s.m = bpy.data.materials.new(n); s.m.use_nodes = True; s.T = s.m.node_tree; s.b = s.T.nodes["Principled BSDF"]; s.b.inputs["Specular IOR Level"].default_value = .25
    def no(s, k, **p): q = s.T.nodes.new(k); [setattr(q, a, b) for a, b in p.items()]; return q
    def li(s, a, b): s.T.links.new(a, b)
IM = {}
def img(n, cor=True):
    if n not in IM: i = bpy.data.images.load(f"{A}/texturas/{n}.png"); i.colorspace_settings.name = "sRGB" if cor else "Non-Color"; IM[n] = i
    return IM[n]
def nevoa(m):
    """Neblina pela distancia, direto no material, para valer com recorte e transparencia."""
    T = m.node_tree; o = next(q for q in T.nodes if q.type == "OUTPUT_MATERIAL"); l = o.inputs["Surface"].links[0].from_socket; cd = T.nodes.new("ShaderNodeCameraData"); ma = T.nodes.new("ShaderNodeMath"); ma.operation = "DIVIDE"; ma.inputs[1].default_value = -DN; ex = T.nodes.new("ShaderNodeMath"); ex.operation = "EXPONENT"; um = T.nodes.new("ShaderNodeMath"); um.operation = "SUBTRACT"; um.inputs[0].default_value = 1; em = T.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (*lin(NEV), 1); em.inputs[1].default_value = 1.; mx = T.nodes.new("ShaderNodeMixShader"); lp = T.nodes.new("ShaderNodeLightPath"); mu = T.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; cl = T.nodes.new("ShaderNodeMath"); cl.operation = "MULTIPLY"; cl.inputs[1].default_value = .90
    for a, b in ((cd.outputs["View Distance"], ma.inputs[0]), (ma.outputs[0], ex.inputs[0]), (ex.outputs[0], um.inputs[1]), (um.outputs[0], cl.inputs[0]), (cl.outputs[0], mu.inputs[0]), (lp.outputs["Is Camera Ray"], mu.inputs[1]), (mu.outputs[0], mx.inputs[0]), (l, mx.inputs[1]), (em.outputs[0], mx.inputs[2]), (mx.outputs[0], o.inputs["Surface"])): T.links.new(a, b)
    return m
def material(n, alfa=False, fosco=.92, tom=1.):
    """Textura pelo UV da malha, como no Studio."""
    if f"m_{n}" in bpy.data.materials: return bpy.data.materials[f"m_{n}"]
    k = Nos(f"m_{n}"); t = k.no("ShaderNodeTexImage", image=img(f"{n}_cor")); k.li(t.outputs["Color"], k.b.inputs["Base Color"]); k.b.inputs["Roughness"].default_value = fosco
    if alfa: k.li(t.outputs["Alpha"], k.b.inputs["Alpha"])
    nt = k.no("ShaderNodeTexImage", image=img(f"{n}_normal", False)); nm = k.no("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = .8; k.li(nt.outputs["Color"], nm.inputs["Color"]); k.li(nm.outputs[0], k.b.inputs["Normal"]); return nevoa(k.m)
def malha(nome, V, F, mat, N=None, UV=None, liso=False):
    me = bpy.data.meshes.new(nome); me.vertices.add(len(V)); me.vertices.foreach_set("co", BL(np.asarray(V, float)).astype("f4").ravel()); me.loops.add(F.size); me.loops.foreach_set("vertex_index", F.ravel().astype("i4")); me.polygons.add(len(F)); k = F.shape[1]; me.polygons.foreach_set("loop_start", np.arange(len(F), dtype="i4") * k); me.update(calc_edges=True)
    if UV is not None: uv = UV[F.ravel()] * [1, -1] + [0, 1]; me.uv_layers.new(name="UV").data.foreach_set("uv", uv.astype("f4").ravel())
    me.polygons.foreach_set("use_smooth", np.ones(len(F), bool) if (N is not None or liso) else np.zeros(len(F), bool)); me.materials.append(mat)
    if N is not None: me.normals_split_custom_set_from_vertices(BL(N.astype(float)).tolist())
    o = bpy.data.objects.new(nome, me); S.collection.objects.link(o); return o
# 1. malhas do mapa
Z = np.load(f"{A}/saida/malhas.npz"); ALFA = dict(franja=1, espuma=1)
for q in Z["nomes"]:
    n, m = str(q).split("|"); V = Z[n + "|1"]; c = V.mean(0)
    if not n.startswith("Serra") and np.hypot(c[0] - CX, c[2] - CZ) > RAIO + 400: continue
    if not vis(c[0], c[2], 1300 if n.startswith("Serra") else 420): continue
    o = malha(n, V, Z[n + "|4"], material(m, m in ALFA), Z[n + "|2"], Z[n + "|3"])
# 2. terreno por baixo, com os mesmos materiais misturados como o Roblox faz
W = np.load(f"{A}/saida/voxel.npz"); h, ag, M = W["h"], W["agua"], W["M"]; NOM = ("relva", "folhas", "terra", "lama", "rocha", "penhasco", "areia", "musgo", "pico", "seixo"); i0, i1 = [max(0, int((c - RAIO + 2048) / 4)) for c in (CX, CZ)], [min(1023, int((c + RAIO + 2048) / 4)) for c in (CX, CZ)]; sl = np.s_[i0[1]:i1[1] + 1, i0[0]:i1[0] + 1]; hh, aa, MM = h[sl], ag[sl], M[sl]; nz, nx = hh.shape; gx, gz = np.meshgrid(np.arange(i0[0], i0[0] + nx) * 4 - 2046., np.arange(i0[1], i0[1] + nz) * 4 - 2046.)
i = (np.arange(nz - 1)[:, None] * nx + np.arange(nx - 1)).ravel(); F = np.c_[i, i + nx, i + nx + 1, i + 1]; cv = vis(gx.ravel()[F].mean(1), gz.ravel()[F].mean(1), 60); k = Nos("solo"); co = k.no("ShaderNodeNewGeometry"); ru = k.no("ShaderNodeTexNoise"); ru.inputs["Scale"].default_value = .22; ru.inputs["Detail"].default_value = 4; k.li(co.outputs["Position"], ru.inputs["Vector"]); cor = None
for m, nome in enumerate(NOM):
    if not (MM == m).any(): continue
    mp = k.no("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / (58 if nome in ("penhasco", "rocha", "pico") else 17),) * 3; k.li(co.outputs["Position"], mp.inputs["Vector"]); t = k.no("ShaderNodeTexImage", image=img(f"{nome}_cor"), projection="BOX", projection_blend=.3); k.li(mp.outputs[0], t.inputs["Vector"])
    if cor is None: cor = t.outputs["Color"]; continue
    at = k.no("ShaderNodeAttribute", attribute_name=f"w{m}"); ad = k.no("ShaderNodeMath", operation="MULTIPLY_ADD"); ad.inputs[1].default_value = .9; ad.inputs[2].default_value = -.45; k.li(ru.outputs["Fac"], ad.inputs[0]); so = k.no("ShaderNodeMath", operation="ADD"); k.li(at.outputs["Fac"], so.inputs[0]); k.li(ad.outputs[0], so.inputs[1]); mr = k.no("ShaderNodeMapRange", interpolation_type="SMOOTHSTEP"); mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = .36, .60; k.li(so.outputs[0], mr.inputs["Value"]); mx = k.no("ShaderNodeMix", data_type="RGBA"); k.li(mr.outputs[0], mx.inputs["Factor"]); k.li(cor, mx.inputs[6]); k.li(t.outputs["Color"], mx.inputs[7]); cor = mx.outputs[2]
k.li(cor, k.b.inputs["Base Color"]); k.b.inputs["Roughness"].default_value = .95; o = malha("solo", np.c_[gx.ravel(), hh.ravel(), gz.ravel()], F[cv], nevoa(k.m), liso=True)
for m in range(1, 10):
    if (MM == m).any(): o.data.attributes.new(f"w{m}", "FLOAT", "POINT").data.foreach_set("value", (MM == m).astype("f4").ravel())
# 3. agua
mask = np.isfinite(aa); wa = np.where(mask, aa, 0); cont = mask[:-1, :-1] | mask[1:, 1:] | mask[1:, :-1] | mask[:-1, 1:]; from_ = np.zeros_like(wa); w2, mk = wa.copy(), mask.copy()
for _ in range(3): s_ = sum(np.roll(np.where(mk, w2, 0), d, a) for d, a in ((1, 0), (-1, 0), (1, 1), (-1, 1))); q_ = sum(np.roll(mk.astype(float), d, a) for d, a in ((1, 0), (-1, 0), (1, 1), (-1, 1))); w2 = np.where(mk, w2, s_ / np.maximum(q_, 1)); mk = mk | (q_ > 0)
if mask.any():
    k = Nos("agua"); k.b.inputs["Base Color"].default_value = (*lin("#2b7f8c"), 1); k.b.inputs["Roughness"].default_value = .07; k.b.inputs["Alpha"].default_value = .80; k.b.inputs["Specular IOR Level"].default_value = .5; co = k.no("ShaderNodeNewGeometry"); ru = k.no("ShaderNodeTexNoise"); ru.inputs["Scale"].default_value = .16; ru.inputs["Detail"].default_value = 3; k.li(co.outputs["Position"], ru.inputs["Vector"]); bu = k.no("ShaderNodeBump"); bu.inputs["Strength"].default_value = .22; bu.inputs["Distance"].default_value = 1.2; k.li(ru.outputs["Fac"], bu.inputs["Height"]); k.li(bu.outputs[0], k.b.inputs["Normal"]); ok = mk[:-1, :-1] & mk[1:, 1:] & mk[1:, :-1] & mk[:-1, 1:]; q4 = np.stack([w2[:-1, :-1], w2[1:, 1:], w2[1:, :-1], w2[:-1, 1:]]); ok &= np.ptp(q4, 0) < 1.5; sr = np.load(f"{A}/saida/relevo.npz")["s"][1:-1:2, 1:-1:2][sl]; ok &= (sr < 7)[:-1, :-1] & (sr < 7)[1:, 1:] & (sr < 7)[1:, :-1] & (sr < 7)[:-1, 1:]; malha("agua", np.c_[gx.ravel(), w2.ravel(), gz.ravel()], F[(ok & cont).ravel() & cv], nevoa(k.m), liso=True)
    # fitas de correnteza e aneis, no lugar dos efeitos animados do jogo
    r = np.load(f"{A}/../dados/mundo.npz")["rios"]; mc = material("correnteza", True, .3); i = 0
    sys.path.insert(0, A); from correntes import correntes
    for rio, p in enumerate(correntes(15.)):
        d = np.gradient(p[:, :2], axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); la = np.clip(p[:, 3] * .62, .6, 14)[:, None]; lad = np.gradient(p[:, 2]) / np.maximum(np.hypot(*np.gradient(p[:, :2], axis=0).T), .1); ny_ = p[:, 2] + .30; a_, b_ = p[:, :2] + np.c_[-d[:, 1], d[:, 0]] * la, p[:, :2] - np.c_[-d[:, 1], d[:, 0]] * la; V = np.stack([np.c_[a_[:, 0], ny_, a_[:, 1]], np.c_[b_[:, 0], ny_, b_[:, 1]]], 1).reshape(-1, 3); u = np.r_[0, np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))] / 44; UV = np.stack([np.c_[u * 0, u], np.c_[u * 0 + 1, u]], 1).reshape(-1, 2); j = np.arange(len(p) - 1); j = j[(np.abs(np.diff(p[:, 2])) < 1.5) & (np.hypot(p[:-1, 0] - CX, p[:-1, 1] - CZ) < RAIO)] * 2
        if len(j): malha(f"corr{rio}", V, np.c_[j, j + 1, j + 3, j + 2], mc, None, UV, liso=True)
# cachoeiras: laminas curvas com a mesma imagem usada nos efeitos do mapa
IM["queda_cor"] = bpy.data.images.load(f"{A}/../../texturas/saida/queda.png"); kq = Nos("m_queda"); tq = kq.no("ShaderNodeTexImage", image=IM["queda_cor"]); kq.li(tq.outputs["Color"], kq.b.inputs["Base Color"]); kq.li(tq.outputs["Alpha"], kq.b.inputs["Alpha"]); kq.b.inputs["Roughness"].default_value = .5; nevoa(kq.m)
rc = np.load(f"{A}/../dados/mundo.npz")["rios"]; rc = rc[(rc[:, 5] == 0) & (rc[:, 2] < 268) & (rc[:, 2] > 191.9)][::5]
if math.hypot(rc[0, 0] - CX, rc[0, 1] - CZ) < RAIO * 1.3:
    d = np.gradient(rc[:, :2], axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); lo = np.c_[-d[:, 1], d[:, 0]]; u = np.r_[0, np.cumsum(np.hypot(np.hypot(*np.diff(rc[:, :2], axis=0).T), np.diff(rc[:, 2])))] / 34
    for cc, (off, la_) in enumerate(((0, 13.5), (4, 7.), (-5, 6.))): on_ = np.sin(u * 9 + cc * 2)[:, None] * 1.1; a_, b_ = rc[:, :2] + lo * (la_ + off + on_), rc[:, :2] - lo * (la_ - off - on_); y_ = rc[:, 2] + .5 + cc * .4 + .5 * np.sin(u * 14 + cc); V = np.stack([np.c_[a_[:, 0], y_, a_[:, 1]], np.c_[b_[:, 0], y_, b_[:, 1]]], 1).reshape(-1, 3); UV = np.stack([np.c_[u * 0 + cc * .3, u], np.c_[u * 0 + cc * .3 + la_ / 9, u]], 1).reshape(-1, 2); j = np.arange(len(rc) - 1) * 2; malha("corredeira", V, np.c_[j, j + 1, j + 3, j + 2], kq.m, None, UV, liso=True)
for q in json.load(open(f"{A}/../dados/mundo.json"))["quedas"]:
    if math.hypot(q["x"] - CX, q["z"] - CZ) > RAIO * 1.3: continue
    tp, bs, di = np.array([q["lx"], q["topo"] + .5, q["lz"]]), np.array([q["x"], q["base"] - 1, q["z"]]), np.array([q["dir"][0], 0, q["dir"][1]]); ld = np.array([-di[2], 0, di[0]]); al_ = tp[1] - bs[1]
    for cc, (off, av, la_) in enumerate(((0, 0, 1.15), (.18, 1.6, .75), (-.34, .9, .4))):
        P0, P3 = tp - di * 3 + ld * off * q["meia"], bs + di * (3 + al_ * .06 + av * 1.6) + ld * off * q["meia"]; P1, P2 = P0 + di * (5 + al_ * .07 + av), P3 + np.array([0, al_ * .45, 0]); tt = np.linspace(0, 1, 15)[:, None]; cu = (1 - tt) ** 3 * P0 + 3 * (1 - tt) ** 2 * tt * P1 + 3 * (1 - tt) * tt ** 2 * P2 + tt ** 3 * P3; w_ = la_ * q["meia"]; V = np.stack([cu - ld * w_, cu + ld * w_], 1).reshape(-1, 3); UV = np.stack([np.c_[tt * 0 + cc * .3, tt * al_ / 40], np.c_[tt * 0 + cc * .3 + w_ / 16, tt * al_ / 40]], 1).reshape(-1, 2); j = np.arange(14) * 2; malha("queda", V, np.c_[j, j + 1, j + 3, j + 2], kq.m, None, UV, liso=True)
# 4. vegetacao nas posicoes do jogo
CAT = json.load(open(f"{A}/../../modelos/biblioteca/catalogo.json")); OBJ = {}; LUZ = {}
def familia(f):
    bpy.ops.import_scene.gltf(filepath=f)
    for o in list(bpy.context.selected_objects):
        if o.type == "MESH": OBJ[o.name] = o.data
        bpy.data.objects.remove(o)
def por(nome, x, y, z, g, e, inc=0., esc=None):
    if nome not in OBJ: d = CAT[nome]; familia(f"{A}/../../modelos/biblioteca/{d['categoria']}/{d['familia']}/{d['familia']}.glb")
    e = e * (esc if esc else CAT[nome]["escala"]); i_ = round(inc / 1000); nx_, nz_ = i_ / 100, (inc - i_ * 1000) / 100; q = Matrix.Translation(BL(np.array([x, y, z]))) @ Vector((0, 0, 1)).rotation_difference(Vector((nx_, -nz_, math.sqrt(max(.1, 1 - nx_ * nx_ - nz_ * nz_))))).to_matrix().to_4x4() @ Matrix.Rotation(math.radians(g), 4, "Z") @ Matrix.Scale(e, 4)
    for s in ("", "Luz"):
        if nome + s in OBJ: o = bpy.data.objects.new(nome + s, OBJ[nome + s]); S.collection.objects.link(o); o.matrix_world = q
if PLANTAS:
    P = np.load(f"{A}/saida/plantas.npz"); nomes = [str(q) for q in P["nomes"]]; D = P["D"]; d = np.hypot(D[:, 1] - CX, D[:, 3] - CZ); ALT = np.array([CAT[q]["studs_no_jogo"][1] for q in nomes])[D[:, 0].astype(int)]; D = D[(d < np.clip(ALT * 46, PERTO, RAIO)) & vis(D[:, 1], D[:, 3], 30)]; [por(nomes[int(q[0])], *q[1:6], q[6]) for q in D]; print("plantas na cena:", len(D))
    exec(open(f"{A}/gramado_cena.py").read())
for m in bpy.data.materials:
    if m.use_nodes and not m.name.startswith(("m_", "solo", "agua")) and any(q.type == "OUTPUT_MATERIAL" and q.inputs["Surface"].links for q in m.node_tree.nodes): nevoa(m)
for n, c in (("Luz", "#7fe6e0"),):
    for q in [q for q in OBJ if q.endswith(n)]: mt = bpy.data.materials.new("luz"); mt.use_nodes = True; b = mt.node_tree.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value = (*lin("#c3a8ff" if q in ("FlorLuaLuz", "TapeteDeEstrelasLuz") else c), 1); b.inputs["Emission Strength"].default_value = 1.; OBJ[q].materials.clear(); OBJ[q].materials.append(mt)
# 5. luz, ceu, camera
def sol(de, f, c, ang): l = bpy.data.lights.new("s", "SUN"); l.energy, l.color, l.angle = f, c, ang; o = bpy.data.objects.new("s", l); S.collection.objects.link(o); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = Vector(de).to_track_quat("Z", "Y")
so = v.get("sol", [-.60, -.45, .60]); sol(so, v.get("forca", 4.3), (1, .90, .74), .03); sol((-so[0], -so[1], .7), .55, (.70, .78, 1), .3); w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; T = w.node_tree; bg = T.nodes["Background"]; tc, sx, rp = T.nodes.new("ShaderNodeTexCoord"), T.nodes.new("ShaderNodeSeparateXYZ"), T.nodes.new("ShaderNodeValToRGB"); T.links.new(tc.outputs["Generated"], sx.inputs[0]); T.links.new(sx.outputs["Z"], rp.inputs[0]); cr = rp.color_ramp; cr.elements[0].position, cr.elements[1].position = .0, .62; cr.elements[0].color, cr.elements[1].color = (*lin(NEV), 1), (*lin(v.get("ceu", "#5f86c4")), 1); e = cr.elements.new(.20); e.color = (*lin(v.get("meio", "#9db7e2")), 1)
mp, nu, r2, mx = T.nodes.new("ShaderNodeMapping"), T.nodes.new("ShaderNodeTexNoise"), T.nodes.new("ShaderNodeValToRGB"), T.nodes.new("ShaderNodeMix"); mp.inputs["Scale"].default_value = (1.5, 1.5, 4.6); nu.inputs["Scale"].default_value = 1.7; nu.inputs["Detail"].default_value = 7; nu.inputs["Roughness"].default_value = .52; r2.color_ramp.elements[0].position, r2.color_ramp.elements[1].position = .50, .66; mx.data_type = "RGBA"; T.links.new(tc.outputs["Generated"], mp.inputs[0]); T.links.new(mp.outputs[0], nu.inputs["Vector"]); T.links.new(nu.outputs["Fac"], r2.inputs[0]); T.links.new(r2.outputs[0], mx.inputs["Factor"]); T.links.new(rp.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*lin(v.get("nuvem", "#f3eef6")), 1); T.links.new(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = v.get("ambiente", .95)
c = bpy.data.cameras.new("c"); c.lens = LENTE; c.clip_end = 12000; o = bpy.data.objects.new("c", c); S.collection.objects.link(o); a, b = Vector(BL(cam)), Vector(BL(alvo)); o.location = a; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (a - b).to_track_quat("Z", "Y"); S.camera = o
S.render.engine = "CYCLES"; q = S.cycles; q.device = "CPU"; q.samples = AM; q.use_denoising = True; q.max_bounces = 4; q.transparent_max_bounces = 10; q.use_adaptive_sampling = True; q.adaptive_threshold = .05; S.render.use_persistent_data = False; S.render.resolution_x, S.render.resolution_y = LG, LG * 9 // 16; S.view_settings.view_transform = "Standard"; S.view_settings.look = "None"; S.render.image_settings.file_format = "JPEG"; S.render.image_settings.quality = 92; S.render.filepath = SAI; bpy.ops.render.render(write_still=True)
