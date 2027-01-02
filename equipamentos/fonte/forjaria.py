"""Base dos equipamentos do Gladiator Legacy: tintas, corpo R15 de referencia, encaixes e fechamento de cada peca.
Um arquivo .py por equipamento. Frente = -Y, cima = +Z, 1 unidade = 1 stud. Arma em pe, fio do corte para +X.
Armadura modelada no lugar, em volta do corpo R15 (a direita do personagem fica em -X)."""
import json, math, os, sys
import bmesh, bpy, numpy as np
from mathutils import Matrix, Vector
from forja import *
from forja import imagem as F
from forja.nucleo import C, caixa_de
from forja.revisao import Estudio, _degrade, _sobre
AQ = os.path.dirname(os.path.abspath(__file__)); RASC = os.environ.get("FORJA_RASCUNHO") == "1"

# ---- tintas do mundo, as mesmas da interface
def metal(c, fio=None, miolo=None, **k): return tinta("metal", c, **({"fio": fio} if fio else {}), **({"miolo": miolo} if miolo else {}), **k)
BRONZE = metal("#b57f48", "#f3cf96", "#6e4426"); OURO = tinta("ouro", "#f0b43c"); FERRO = metal("#6f7488", "#dfe6f6", "#4b4f63"); ACO = metal("#9aa6bd", "#f4f8ff", "#5d6580"); ESCURO = metal("#4c4860", "#bdb6d6")
COURO = tinta("couro", "#8a5433"); COURO2 = tinta("couro", "#5f3b2b"); MADEIRA = tinta("madeira", "#8b6243"); MADEIRA2 = tinta("madeira", "#5f4539"); OSSO = tinta("osso", "#eadcc0"); LAVANDA = tinta("pedra", "#8b86a3", rachaduras=.3)
VERMELHO = tinta("tecido", "#b8433a"); PERGA = tinta("tecido", "#ecd9b0")
CIANO, LILAS, BRASA, DOURADA, GELO, VERDE = "#67e6e6", "#b58cff", "#ff7a2e", "#ffcf4a", "#8fd8ff", "#7fe08a"
def acesa(c): return tinta("neon", c)
def gem(c, a=.55): return tinta("gema", c, aceso=a)
def graus(a, r=1, z=0): a = math.radians(a); return Vector((math.cos(a) * r, math.sin(a) * r, z))

# ---- corpo R15 padrao, medido no Studio: centro (x, y, z) e tamanho (largura, fundo, altura)
CORPO = {"Head": ((0, 0, 4.867), (1.2, 1.2, 1.2)), "UpperTorso": ((0, 0, 3.442), (1.943, 1.004, 1.698)), "LowerTorso": ((0, 0, 2.393), (1.991, 1.004, .401)),
         "RightUpperArm": ((-1.472, 0, 3.621), (1.001, 1.002, 1.242)), "RightLowerArm": ((-1.472, 0, 2.991), (1.001, 1.002, 1.118)), "RightHand": ((-1.472, 0, 2.327), (.984, 1.028, .316)),
         "RightUpperLeg": ((-.498, 0, 1.721), (.993, .973, 1.363)), "RightLowerLeg": ((-.498, 0, .859), (.993, .973, 1.301)), "RightFoot": ((-.498, 0, .156), (1.009, 1.001, .312))}
for n, (c, t) in list(CORPO.items()):
    if n.startswith("Right"): CORPO["Left" + n[5:]] = ((-c[0], c[1], c[2]), t)
LADOS = (("Right", -1), ("Left", 1))

# ---- encaixes: nascem aqui no eixo do Blender e vao para o JSON ja no eixo do Roblox (x trocado, y = altura, z = fundo)
ENC = []
def _rbx(v): return Vector((-v[0], v[2], v[1]))
def encaixe(peca, nome, ponto, y=(0, 0, 1), frente=(1, 0, 0)):
    """y = direcao que vira o +Y do encaixe; frente = direcao que vira o -Z dele. Na mao, +Y aponta para a frente do personagem e -Z para o chao."""
    Y = _rbx(y).normalized(); Z = -_rbx(frente).normalized(); Z = (Z - Y * Z.dot(Y)).normalized(); X = Y.cross(Z); ENC.append((peca, nome, Vector(ponto), (X, Y, Z)))
def pegada(peca, z, mao="Direita", x=0, y=0): encaixe(peca, "Pegada" + mao, (x, y, z)); 
def rastro(peca, base, ponta): encaixe(peca, "RastroBase", base); encaixe(peca, "RastroPonta", ponta)
def efeito(peca, nome, ponto, y=(0, 0, 1)): encaixe(peca, "Efeito" + nome, ponto, y, (1, 0, 0) if abs(Vector(y).normalized().x) < .9 else (0, 0, 1))

def manequim(partes=None, cor=(.50, .47, .52), cena=None, pose=None):
    """Corpo de blocos arredondados, so para as fotos."""
    r = []
    for n, (c, t) in CORPO.items():
        if partes and n not in partes: continue
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
        for v in bm.verts: v.co = Vector((v.co.x * t[0], v.co.y * t[1], v.co.z * t[2]))
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.24 if n == "Head" else min(.07, t[2] * .2), segments=3 if n == "Head" else 2, affect="EDGES", profile=.5); me = bpy.data.meshes.new("boneco"); bm.to_mesh(me); bm.free()
        for p in me.polygons: p.use_smooth = n == "Head"
        m = bpy.data.materials.get("boneco") or bpy.data.materials.new("boneco"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*cor, 1); b.inputs["Roughness"].default_value = .85; me.materials.append(m)
        o = bpy.data.objects.new("boneco_" + n, me); o.location = c
        if cena: cena.link(o)
        r.append(o)
    return r

def _folha(pasta, modo, perto, info):
    """Folha de critica rapida: frente, costas e dois detalhes."""
    e = Estudio(C.finais); extra = []
    if modo == "corpo": extra = manequim(cena=e.c.collection); e.pts = np.concatenate([e.pts, np.array([c for o in extra for c in ((o.location + q.co)[:] for q in o.data.vertices)], e.pts.dtype)]); e.lo = Vector(e.pts.min(0)); e.hi = Vector(e.pts.max(0))
    f = (.95, .93, .97); d = lambda w, h: _degrade(h, w, (.74, .74, .80), (.50, .51, .58)); k = [q for q in perto][:3]
    if modo == "largo": P = np.zeros((900, 900, 3), np.float32); L = [((.45, -1, .30), 0, 0, 900, 540), ((-.5, 1, .35), 0, 540, 360, 360)] + [(q, 360 + 270 * i, 540, 270, 360) for i, q in enumerate(k[:2])]
    else: P = np.zeros((900, 900, 3), np.float32); w = 290; L = [((.42, -1, .16), 0, 0, w, 900), ((-.55, 1, .2), w, 0, w - 40, 900)] + [(q, 2 * w - 40, 450 * i, 900 - 2 * w + 40, 450) for i, q in enumerate(k[:2])]
    if modo == "corpo": L[0] = ((.55, -1, .14), 0, 0, 320, 900); L[1] = ((-.6, 1, .2), 320, 0, 260, 900); L = L[:2] + [(q, 580, 450 * i, 320, 450) for i, q in enumerate(k[:2])]
    for q, x, y, w, h in L:
        im = e.foto(q, w, h) if len(q) == 3 else e.foto(q[4] if len(q) > 4 else (.45, -1, .25), w, h, foco=q[:3], orto=True, larg_orto=q[3]); P[y:y + h, x:x + w] = _sobre(im, d(w, h))
    F.escrever(P, 8, 6, f"{C.nome} {info}", (1, 1, 1), 1, (.05, .05, .07)); F.salvar(P, os.path.join(pasta, "critica.jpg"), 90)
    for o in extra: me = o.data; bpy.data.objects.remove(o, do_unlink=True); bpy.data.meshes.remove(me)
    e.fechar()

def fecha(pasta, modo="alto", perto=(), textura=512, solto=(), clarao=.5, neons=None, **dados):
    """Assa, confere, fotografa, exporta e grava ficha.json com medidas, partes do corpo e encaixes."""
    from forja.saida import _brilho, _massa, _para_roblox
    for g, c in (neons or {}).items(): neon(g, c)
    os.makedirs(pasta, exist_ok=True)
    if RASC: assar(pasta, 512, pbr=False, clarao=clarao); erros, avisos, d = validar(solto)
    else:
        from forja.saida import exportar; from forja.validacao import salvar_relatorio
        assar(pasta, textura, pbr=True, clarao=clarao); erros, avisos, d = validar(solto); exportar(pasta); salvar_relatorio(os.path.join(pasta, "relatorio.json"), d)
        lo, hi = caixa_de(C.finais); base = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z)); R = lambda v: [round(q, 4) for q in v]; P = {}
        for o in C.finais:
            a, b = caixa_de(o); t = b - a; massa, pinta = _massa(o); tri = sum(len(p.vertices) - 2 for p in o.data.polygons); br = _brilho(o)
            P[o.name] = dict(tamanho=R((t.x, t.z, t.y)), centro=R(_para_roblox((a + b) / 2 - base)), massa=R(_para_roblox(massa)), pinta=R(_para_roblox(pinta)), pivo=R(_para_roblox(o.location - base)), tri=tri, brilho=br)
        corpo = {k: R(_rbx(Vector(c) - base)) for k, (c, _) in CORPO.items()} if modo == "corpo" else None
        json.dump(dict(nome=C.nome, pecas=P, encaixes=[dict(peca=p, nome=n, pos=R(_rbx(v - base)), eixos=[R(q) for q in M]) for p, n, v, M in ENC], corpo=corpo, tamanho=R((hi.x - lo.x, hi.z - lo.z, hi.y - lo.y)), modo=modo, **dados), open(os.path.join(pasta, "ficha.json"), "w"), ensure_ascii=False, indent=1)
    _folha(pasta, modo, perto, f"{d['triangulos']} tri, {d['tamanho_studs'][0]} x {d['tamanho_studs'][1]} x {d['tamanho_studs'][2]}"); print(f"[forja] {C.nome}: {d['triangulos']} tri, {d['pecas']} pecas, {d['tintas']} tintas, {len(C.finais)} malhas, {d['tamanho_studs']}")
    if d["triangulos"] > 5000: print("[forja] pesam:", ", ".join(f"{n} {t}" for n, (t, k) in sorted(C.peso.items(), key=lambda q: -q[1][0])[:7]))
    for x in erros: print("[forja] ERRO:", x)
    for x in avisos: print("[forja] AVISO:", x)

# ---- atalhos de forma
_torno = torno
def torno(nome, perfil, lados=20, *a, suave=0, **k):
    """Igual ao da forja, mas suave = divisoes por trecho do perfil (la e o total de aneis: com 2, o pomo vira um cone)."""
    return _torno(nome, perfil, lados, *a, suave=suave * (len(perfil) - 1) + 1 if suave else 0, **k)
def garra(nome, de, para, r, arco=(0, 0, 0), n=5, lados=6, fim=.015, **k):
    """Dente, garra, espinho ou gancho: nasce em `de`, termina fino em `para`, com a barriga empurrada por `arco`."""
    a, b = Vector(de), Vector(para); return tubo(nome, [a[:], ((a + b) / 2 + Vector(arco))[:], b[:]], [r, r * .74, fim], n=n, lados=lados, ponta="fina", **k)
def verso(*L):
    """Repete as pecas do outro lado (espelho na espessura da arma)."""
    r = []
    for o in L:
        for q in (o if isinstance(o, (list, tuple)) else [o]): r.append(espelhar(q, "y"))
    return r
def nova(f, *a, **k):
    """Pecas criadas por f, em lista, para mover juntas."""
    antes = {o.name for o in pecas()}; f(*a, **k); return [o for o in pecas() if o.name not in antes]
def dupla(N, f, dx=.9, z=None, **k):
    """Par de armas: f() desenha a da mao esquerda (fio para +X); a da direita e o espelho. Devolve (esquerda, direita) para dar diferencas a cada uma."""
    E = nova(f); D = []
    for o in E:
        luz = "luz" in str(o.get("f_grupo") or "").lower(); o["f_grupo"] = N + "Esquerda" + ("Luz" if luz else ""); D.append(espelhar(o, "x", grupo=N + "Direita" + ("Luz" if luz else "")))
    mover(E, pos=(dx, 0, 0)); mover(D, pos=(-dx, 0, 0))
    return E, D
def pares(N, dx, z, base, ponta, efeitos=()):
    """Encaixes dos dois lados de um par."""
    for m, s in (("Esquerda", 1), ("Direita", -1)):
        p = N + m; encaixe(p, "Pegada" + m, (s * dx, 0, z), frente=(s, 0, 0)); rastro(p, (s * (dx + base[0]), base[1], base[2]), (s * (dx + ponta[0]), ponta[1], ponta[2])); pivo(p, (s * dx, 0, z))
        for n, q in efeitos: efeito(p, n, (s * (dx + q[0]), q[1], q[2]))
        if any(str(o.get("f_grupo")) == p + "Luz" for o in pecas()): pivo(p + "Luz", (s * dx, 0, z))
CAB = "import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from forjaria import *"
def trancado(nome, raio, z0, z1, voltas, larg, esp=.045, **k):
    """Cordao cruzado do cabo de katana: duas tiras em sentidos contrarios."""
    a = enrolar(nome, raio, z0, z1, voltas, larg, esp, **k); return [a, espelhar(a, "x")]
def meio(o, z, y=0):
    """Meio e meia largura de uma lamina em X na altura z: serve para por desenho no centro de lamina curva."""
    a, _ = superficie(o, (9, y, z), (-9, y, z)); b, _ = superficie(o, (-9, y, z), (9, y, z)); return (a[0] + b[0]) / 2, (a[0] - b[0]) / 2
def trinca(nome, o, pts, grossura=.07, ramos=2, cor="#1d1420", brilho=None, luz=None, **k):
    """Rachadura nos dois lados. pts = [(desvio do meio em fracao da meia largura, z)]."""
    for v in ("frente", "tras"):
        q = []
        for f, z in pts: c, w = meio(o, z); q.append(((c + f * w) * (1 if v == "frente" else -1), z))
        rachadura(nome + v, o, q, grossura, ramos, cor=cor, brilho=brilho, lado=v, grupo_brilho=luz, **k)
