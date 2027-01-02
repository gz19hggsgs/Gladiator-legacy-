"""Prepara os dados do simulador: resumo da API oficial do Roblox e larguras das letras.
uso: python preparar.py <API-Dump.json ou -> <DenkOne.ttf> <Balthazar.ttf> <Merriweather.ttf>      "-" mantem o resumo da API"""
import json, sys, os, struct
A = os.path.dirname(os.path.abspath(__file__))
def api():
    d = json.load(open(sys.argv[1])); C = {c["Name"]: c for c in d["Classes"]}; OUT = {}
    QUER = """Instance Folder ModuleScript LocalScript Script RemoteEvent RemoteFunction BindableEvent ScreenGui BillboardGui Frame TextLabel TextButton TextBox ImageLabel ImageButton ScrollingFrame ViewportFrame CanvasGroup UICorner UIStroke UIPadding UIListLayout UIGridLayout UIAspectRatioConstraint
    UISizeConstraint UITextSizeConstraint UIScale UIGradient UIDragDetector UIFlexItem Camera WorldModel Model Part MeshPart BasePart Attachment ProximityPrompt Humanoid Terrain Player PlayerGui PlayerScripts Sound SoundGroup Tween InputObject Animator Animation AnimationTrack Highlight PointLight SpawnLocation
    DataModel Workspace Players ReplicatedStorage ServerStorage ServerScriptService StarterGui StarterPlayer StarterPlayerScripts StarterPack Lighting SoundService TweenService UserInputService ContextActionService RunService GuiService TextService TextChatService ChatWindowConfiguration ProximityPromptService DataStoreService DataStore GlobalDataStore OrderedDataStore DataStorePages Pages
    SurfaceAppearance HttpService UserService ContentProvider Debris CollectionService Teams Atmosphere BloomEffect BlurEffect SunRaysEffect ColorCorrectionEffect DepthOfFieldEffect PostEffect ParticleEmitter Beam Trail Accessory Shirt Pants HumanoidDescription StarterCharacterScripts UserGameSettings
    Motor6D Weld WedgePart AnimationConstraint SpecialMesh JointInstance BindableFunction Keyframe KeyframeSequence Pose KeyframeMarker""".split()
    fila = list(QUER)
    while fila:
        n = fila.pop()
        if n in OUT or n not in C: continue
        c = C[n]; M = {}
        for m in c["Members"]:
            t = set(x for x in (m.get("Tags") or []) if isinstance(x, str)); k = m["MemberType"]; s = m.get("Security"); rd, wr = (s["Read"], s["Write"]) if isinstance(s, dict) else (s, s); v = m.get("ValueType") or m.get("ReturnType") or {}; v = v if isinstance(v, dict) else {}
            M[m["Name"]] = dict(k=k[0], t=v.get("Name", ""), c=v.get("Category", ""), ro=int("ReadOnly" in t or wr not in ("None", None)), no=int(rd not in ("None", None)), v=int("Deprecated" in t), y=int("Yields" in t))
        OUT[n] = dict(s=c["Superclass"], m=M, ab=int("NotCreatable" in (c.get("Tags") or []))); fila.append(c["Superclass"])
    json.dump(OUT, open(f"{A}/api.json", "w"), separators=(",", ":"), sort_keys=True); print(len(OUT), "classes")
# larguras da fonte: cmap + hmtx
def letras(arq):
    b = open(arq, "rb").read(); T = {b[12 + 16 * i:16 + 16 * i].decode(): struct.unpack(">II", b[20 + 16 * i:28 + 16 * i]) for i in range(struct.unpack(">H", b[4:6])[0])}
    upm = struct.unpack(">H", b[T["head"][0] + 18:T["head"][0] + 20])[0]; h = T["hhea"][0]; asc, desc, gap = struct.unpack(">hhh", b[h + 4:h + 10]); nh = struct.unpack(">H", b[h + 34:h + 36])[0]; hm = T["hmtx"][0]; adv = lambda g: struct.unpack(">H", b[hm + 4 * min(g, nh - 1):hm + 4 * min(g, nh - 1) + 2])[0]
    cm = T["cmap"][0]; MP = {}
    for i in range(struct.unpack(">H", b[cm + 2:cm + 4])[0]):
        o = cm + struct.unpack(">I", b[cm + 8 + 8 * i:cm + 12 + 8 * i])[0]
        if struct.unpack(">H", b[o:o + 2])[0] == 4:
            n = struct.unpack(">H", b[o + 6:o + 8])[0] // 2; E = struct.unpack(f">{n}H", b[o + 14:o + 14 + 2 * n]); S = struct.unpack(f">{n}H", b[o + 16 + 2 * n:o + 16 + 4 * n]); D = struct.unpack(f">{n}h", b[o + 16 + 4 * n:o + 16 + 6 * n]); rp = o + 16 + 6 * n; R = struct.unpack(f">{n}H", b[rp:rp + 2 * n])
            for k in range(n):
                for ch in range(S[k], min(E[k], 0x2100) + 1):
                    g = (ch + D[k]) % 65536 if R[k] == 0 else struct.unpack(">H", b[rp + 2 * k + R[k] + 2 * (ch - S[k]):][:2])[0]
                    if g: MP[ch] = adv(g)
    return dict(altura=(asc - desc) / upm, sobe=asc / upm, l={str(k): round(v / upm, 4) for k, v in MP.items()})
if sys.argv[1] != "-": api()
F = [letras(a) for a in sys.argv[2:]]; F[0]["outras"] = {os.path.basename(a).split("-")[0].split(".")[0]: f for a, f in zip(sys.argv[3:], F[1:])}; json.dump(F[0], open(f"{A}/letras.json", "w"), separators=(",", ":"))
for a, f in zip(sys.argv[2:], F): print(os.path.basename(a), "altura", f["altura"], "letras", len(f["l"]))
