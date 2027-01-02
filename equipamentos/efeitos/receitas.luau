-- le studio/Efeitos.luau e grava as receitas e o studio/Dados.luau em JSON, para a foto simulada (prova.py). Uso, dentro de equipamentos/efeitos: lune run receitas.luau saida.json
local fs, luau, rbx, serde, proc = require("@lune/fs"), require("@lune/luau"), require("@lune/roblox"), require("@lune/serde"), require("@lune/process")
local amb = {}; for _, k in { "Vector3", "Vector2", "Color3", "NumberRange", "NumberSequence", "NumberSequenceKeypoint", "ColorSequence", "Enum", "Instance" } do amb[k] = (rbx :: any)[k] end
local E = luau.load(fs.readFile("../studio/Efeitos.luau"), { debugName = "Efeitos", environment = amb, injectGlobals = true })()
local function s(q) local r = {}; for _, k in q.Keypoints do table.insert(r, { k.Time, k.Value, k.Envelope }) end; return r end
local R = {}; for n, q in E.RECEITAS do R[n] = { tex = q.tex, vida = q.vida, vel = q.vel, abre = q.abre, tam = s(q.tam), transp = s(q.transp), brilho = q.brilho, acel = if q.acel then { q.acel.X, q.acel.Y, q.acel.Z } else { 0, 0, 0 }, arrasto = q.arrasto or 0, giro = q.giro or 0, balanca = q.balanca or 0, rot = q.rot or 0, segue = q.segue == true, perto = q.perto or 0 } end
local D = luau.load(fs.readFile("../studio/Dados.luau"), { debugName = "Dados", injectGlobals = true })()
fs.writeFile(proc.args[1], serde.encode("json", { RECEITAS = R, ITENS = E.ITENS, DADOS = D }))
