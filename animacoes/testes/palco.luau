--!nocheck
-- Roblox de mentira para testar as animacoes fora do Studio: monta os 50 equipamentos com o instalador de verdade e cria bonecos R15 com juntas.
local fs, luau, rbx = require("@lune/fs"), require("@lune/luau"), require("@lune/roblox"); local I, V, CF, Enum = rbx.Instance, rbx.Vector3.new, rbx.CFrame, rbx.Enum; local P = { I = I, V = V, CF = CF, rbx = rbx }
local EQ = "../../equipamentos/studio/"; local AN = "../studio/"
local function partes(m) local r = {}; for _, d in m:GetDescendants() do if d:IsA("BasePart") then table.insert(r, d) end end; return r end
for _, c in { "Part", "MeshPart" } do rbx.implementProperty(c, "Position", function(p) return p.CFrame.Position end, function(p, v) p.CFrame = CF.new(v) * p.CFrame.Rotation end) end
-- cada Instance do Lune e um objeto novo a cada leitura: a chave e um numero guardado no proprio objeto
local conta = 0; local cofre = {}; local function numero(o) local n = o:GetAttribute("_n"); if not n then conta += 1; n = conta; o:SetAttribute("_n", n); cofre[n] = {} end; return n end
local function extra(classe, nome, padrao) rbx.implementProperty(classe, nome, function(o) local v = cofre[numero(o)] and cofre[numero(o)][nome]; if v == nil then return padrao end; return v end, function(o, v) local n = numero(o); cofre[n] = cofre[n] or {}; cofre[n][nome] = v end) end
-- o Lune conhece estas duas propriedades mas nao guarda valor nelas: no teste elas tem outro nome
extra("Motor6D", "GiroTeste", CF.new()); for _, c in { "Part", "MeshPart" } do extra(c, "SumidaTeste", 0) end; function P.troca(s) return (s:gsub("%.Transform%f[%W]", ".GiroTeste"):gsub("LocalTransparencyModifier", "SumidaTeste")) end
rbx.implementMethod("Model", "GetPivot", function(m) local p = m.PrimaryPart or partes(m)[1]; return p.CFrame * (if p:IsA("MeshPart") then p.PivotOffset else CF.new()) end)
rbx.implementMethod("Model", "PivotTo", function(m, cf) local d = cf * m:GetPivot():Inverse(); for _, p in partes(m) do p.CFrame = d * p.CFrame end end)
rbx.implementMethod("Model", "ScaleTo", function(m, k) local o = m:GetPivot().Position; for _, d in m:GetDescendants() do
	if d:IsA("BasePart") then d.Size = d.Size * k; d.CFrame = CF.new(o + (d.CFrame.Position - o) * k) * d.CFrame.Rotation; if d:IsA("MeshPart") then d.PivotOffset = CF.new(d.PivotOffset.Position * k) * d.PivotOffset.Rotation end
	elseif d:IsA("Attachment") then d.CFrame = CF.new(d.CFrame.Position * k) * d.CFrame.Rotation elseif d:IsA("JointInstance") then d.C0 = CF.new(d.C0.Position * k) * d.C0.Rotation; d.C1 = CF.new(d.C1.Position * k) * d.C1.Rotation end end end)
local OSSOS = { { "LowerTorso", "HumanoidRootPart", { 0, -1, 0 }, { 0, -.2002, 0 }, { 1.991, .401, 1.004 } }, { "UpperTorso", "LowerTorso", { 0, .2003, 0 }, { 0, -.849, 0 }, { 1.943, 1.698, 1.004 } }, { "Head", "UpperTorso", { 0, .849, 0 }, { 0, -.5758, 0 }, { 1.2, 1.2, 1.2 } } }
for l, s in { Left = -1, Right = 1 } do for _, o in { { l .. "UpperArm", "UpperTorso", { s * .9716, .5975, 0 }, { -s * .5005, .4189, 0 }, { 1.001, 1.242, 1.002 } }, { l .. "LowerArm", l .. "UpperArm", { 0, -.355, 0 }, { 0, .2748, 0 }, { 1.001, 1.118, 1.002 } }, { l .. "Hand", l .. "LowerArm", { 0, -.532, 0 }, { 0, .1316, 0 }, { .984, .316, 1.028 } }, { l .. "UpperLeg", "LowerTorso", { s * .4979, -.2002, 0 }, { 0, .4714, 0 }, { .993, 1.363, .973 } }, { l .. "LowerLeg", l .. "UpperLeg", { 0, -.449, 0 }, { 0, .413, 0 }, { .993, 1.301, .973 } }, { l .. "Foot", l .. "LowerLeg", { 0, -.5965, 0 }, { 0, .106, 0 }, { 1.009, .312, 1.001 } } } do table.insert(OSSOS, o) end end
P.ALTO = 3.1921
function P.boneco(k, onde, r6)      -- k = numero ou Vector3 (largura, altura, fundura)
	k = if type(k) == "number" then V(k, k, k) else k or V(1, 1, 1); local c = I.new("Model"); c.Name = "Pessoa"; local h = I.new("Humanoid"); h.Parent = c; local function v(t) return V(t[1] * k.X, t[2] * k.Y, t[3] * k.Z) end
	local raiz = I.new("Part"); raiz.Name = "HumanoidRootPart"; raiz.Size = V(2, 2, 1) * k; raiz.CFrame = onde or CF.new(0, P.ALTO * k.Y, 0); raiz.Transparency = 1; raiz.Parent = c; c.PrimaryPart = raiz
	if r6 then for _, x in { { "Head", 0, 1.5 }, { "Torso", 0, 0 }, { "Left Arm", -1.5, 0 }, { "Right Arm", 1.5, 0 }, { "Left Leg", -.5, -2 }, { "Right Leg", .5, -2 } } do local p = I.new("Part"); p.Name = x[1]; p.Size = V(1, 2, 1); p.CFrame = raiz.CFrame * CF.new(x[2], x[3], 0); p.Parent = c end; return c end
	for _, o in OSSOS do
		local p = I.new("Part"); p.Name = o[1]; p.Size = v(o[5]); local pai = c:FindFirstChild(o[2]); local j = I.new("Motor6D"); j.Name = o[1]; j.Part0 = pai; j.Part1 = p; j.C0 = CF.new(v(o[3])); j.C1 = CF.new(v(o[4])); p.CFrame = pai.CFrame * j.C0 * j.C1:Inverse(); j.Parent = p; p.Parent = c
		if o[1]:match("Hand$") then local a = I.new("Attachment"); a.Name = o[1]:gsub("Hand", "GripAttachment"); a.CFrame = CF.new(0, -.15 * k.Y, 0) * CF.Angles(math.rad(-90), 0, 0); a.Parent = p end
	end
	return c
end
function P.assenta(c)      -- o que a fisica do Roblox faria: cada parte segue a junta (C0 * Transform * C1)
	local feitas = { [c.HumanoidRootPart:GetFullName()] = true }; local js = {}; for _, j in c:GetDescendants() do if j:IsA("JointInstance") and j.Part0 and j.Part1 then table.insert(js, j) end end
	local pronto = {}; pronto[numero(c.HumanoidRootPart)] = true; for _ = 1, 14 do local falta = false; for i = #js, 1, -1 do local j = js[i]; if pronto[numero(j.Part0)] then local t = if j:IsA("Motor6D") then j.GiroTeste else CF.new(); j.Part1.CFrame = j.Part0.CFrame * j.C0 * t * j.C1:Inverse(); pronto[numero(j.Part1)] = true; table.remove(js, i) else falta = true end end; if not falta then break end end; return js
end
-- jogo de mentira com o instalador dos equipamentos
local serv = {}; local function pasta(n) local f = I.new("Folder"); f.Name = n; return f end; P.ws, P.ss, P.rs, P.sp = pasta("Workspace"), pasta("ServerStorage"), pasta("ReplicatedStorage"), pasta("StarterPlayer"); I.new("StarterPlayerScripts").Parent = P.sp
local CS = {}; function CS:AddTag(o, t) o:AddTag(t) end; function CS:HasTag(o, t) return o:HasTag(t) end; serv.ServerStorage, serv.ReplicatedStorage, serv.StarterPlayer, serv.CollectionService = P.ss, P.rs, P.sp, CS
P.amb = { game = { GetService = function(_, n) return assert(serv[n], n) end }, print = function() end, warn = function() end, workspace = P.ws, typeof = typeof }; for _, k in { "Instance", "Vector3", "Vector2", "CFrame", "Color3", "Enum", "NumberRange", "NumberSequence", "NumberSequenceKeypoint", "ColorSequence", "ColorSequenceKeypoint", "UDim2" } do P.amb[k] = rbx[k] end; P.amb.Random = { new = function(s) local r = s or 1; return { NextNumber = function() r = (r * 16807 + 11) % 2147483647; return r / 2147483647 end } end }; P.amb.RaycastParams = { new = function() return {} end }; P.serv = serv
local cache = {}; function P.modulo(arq, filhos, extras)      -- carrega um .luau do projeto; filhos = o que "script" enxerga
	if cache[arq] and not extras then return cache[arq] end; local amb = table.clone(P.amb); for k, v in extras or {} do amb[k] = v end; amb.script = filhos; amb.require = function(x) if type(x) == "table" and x.__arq then return P.modulo(x.__arq, x.__filhos) end; return x end; local r = luau.load(P.troca(fs.readFile(arq)), { debugName = arq:match("[^/]+$"), environment = amb, injectGlobals = true, codegenEnabled = true })(); if not extras then cache[arq] = r end; return r
end
local function v3(t) return V(t[1], t[2], t[3]) end
function P.equipamentos()      -- so o que interessa aqui: o modelo montado como o instalador monta
	local D = P.modulo(EQ .. "Dados.luau", {}); local raiz = P.ss:FindFirstChild("Equipamentos") or pasta("Equipamentos"); raiz.Parent = P.ss
	for id, d in D.ITENS do
		local m = I.new("Model"); m.Name = id; m:SetAttribute("Uso", d.uso); m:SetAttribute("Nome", d.nome); local Q = {}
		for _, n in d.p do local q = D.PECAS[n]; local p = I.new("MeshPart"); p.Name = n; p.Anchored = true; p.Size = v3(q.t); p.CFrame = CF.new(v3(q.c)) * CF.Angles(0, math.pi, 0); p.PivotOffset = p.CFrame:Inverse() * CF.new(v3(q.pv)); p.Parent = m; Q[n] = p end
		m.PrimaryPart = Q[d.p[1]]; for _, e in d.e do local a = I.new("Attachment"); a.Name = e[2]; a.CFrame = Q[e[1]].CFrame:Inverse() * CF.fromMatrix(v3(e[3]), v3(e[4]), v3(e[5]), v3(e[6])); if e[7] then a:SetAttribute("Parte", e[7]) end; a.Parent = Q[e[1]] end
		for _, n in d.p do local q = D.PECAS[n]; if q.pai then local j = I.new(if q.luz then "Weld" else "Motor6D"); j.Name = "Junta" .. n:sub(#id + 1); local pv = CF.new(v3(q.pv)); j.Part0 = Q[q.pai]; j.Part1 = Q[n]; j.C0 = Q[q.pai].CFrame:Inverse() * pv; j.C1 = Q[n].CFrame:Inverse() * pv; j.Parent = Q[n] end end; m.Parent = raiz
	end
	return D
end
function P.encaixe() return P.modulo(EQ .. "Encaixe.luau", {}) end
function P.leitor() return P.modulo(AN .. "Leitor.luau", {}) end
function P.tocador() return P.modulo(AN .. "Tocador.luau", { Parent = { Leitor = { __arq = AN .. "Leitor.luau", __filhos = {} } } }) end
function P.efeitos() return P.modulo(AN .. "EfeitosGolpe.luau", {}) end
function P.item(id) return P.leitor().abrir(P.modulo(AN .. "Dados/" .. id .. ".luau", {})) end
return P
