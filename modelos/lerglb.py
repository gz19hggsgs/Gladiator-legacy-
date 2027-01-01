"""Le um GLB sem Blender: nomes, triangulos, caixa, posicao do no, texturas e defeitos."""
import json, struct, numpy as np
T = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}; K = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
def ler(c):
    b = open(c, "rb").read(); assert b[:4] == b"glTF" and struct.unpack("<I", b[8:12])[0] == len(b); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]
    def ac(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); k = K[a["type"]]; d = np.dtype(T[a["componentType"]]); s = v.get("byteStride", d.itemsize * k)
        return np.ndarray((a["count"], k), d, B, o, (s, d.itemsize)).copy()
    r = []
    for no in j["nodes"]:
        if "mesh" not in no: continue
        t = np.array(no.get("translation", [0, 0, 0])); s = np.array(no.get("scale", [1, 1, 1])); P, I, uv, nn, mat = [], [], True, True, set()
        for p in j["meshes"][no["mesh"]]["primitives"]:
            v = ac(p["attributes"]["POSITION"]) * s + t; I.append(ac(p["indices"]).ravel() + sum(map(len, P))); P.append(v); uv &= "TEXCOORD_0" in p["attributes"]; nn &= "NORMAL" in p["attributes"]; mat.add(j["materials"][p["material"]]["name"] if "material" in p else None)
        v, i = np.concatenate(P), np.concatenate(I).reshape(-1, 3); a = np.linalg.norm(np.cross(v[i[:, 1]] - v[i[:, 0]], v[i[:, 2]] - v[i[:, 0]]), axis=1)
        r.append(dict(nome=no["name"], rot=no.get("rotation"), v=v, i=i, tri=len(i), lo=v.min(0), hi=v.max(0), no=t, uv=uv, normal=nn, mat=mat, finito=bool(np.isfinite(v).all()), degenerado=int((a < 1e-9).sum())))
    return r, [m.get("mimeType") for m in j.get("images", [])], j
if __name__ == "__main__":
    import sys
    for c in sys.argv[1:]:
        r, im, j = ler(c); print(c, im, [m["name"] for m in j["materials"]])
        for q in r: print("  ", q["nome"], q["tri"], "no", q["no"].round(2), "rot", q["rot"], "lo", q["lo"].round(2), "hi", q["hi"].round(2), "uv", q["uv"], "n", q["normal"], "deg", q["degenerado"])
