--!nocheck
-- Teste fora do Studio. Uso, dentro de equipamentos/studio: lune run testar.luau [quarto de volta 0 a 3]
-- Finge a importacao dos pacotes (malha virada, conjunto girado, outro tamanho, nomes com sufixo), roda o instalador de verdade e confere lugar, encaixe na mao e no corpo, juntas, efeitos, celular e limpeza.
local fs, luau, rbx, serde, proc = require("@lune/fs"), require("@lune/luau"), require("@lune/roblox"), require("@lune/serde"), require("@lune/process"); local I, V, CF, Enum = rbx.Instance, rbx.Vector3.new, rbx.CFrame, rbx.Enum
-- o Lune nao tem estes membros; aqui vao versoes minimas
local function partes(m) local r = {}; for _, d in m:GetDescendants() do if d:IsA("BasePart") then table.insert(r, d) end end; return r end
for _, c in { "Part", "MeshPart" } do rbx.implementProperty(c, "Position", function(p) return p.CFrame.Position end, function(p, v) p.CFrame = CF.new(v) * p.CFrame.Rotation end) end
rbx.implementMethod("Model", "GetPivot", function(m) local p = m.PrimaryPart or partes(m)[1]; return p.CFrame * (if p:IsA("MeshPart") then p.PivotOffset else CF.new()) end)
rbx.implementMethod("Model", "PivotTo", function(m, cf) local d = cf * m:GetPivot():Inverse(); for _, p in partes(m) do p.CFrame = d * p.CFrame end end)
rbx.implementMethod("Model", "GetBoundingBox", function(m)      -- como no Roblox: a caixa sai virada igual a peca principal
	local R = m.PrimaryPart.CFrame.Rotation; local a, b = V(1e9, 1e9, 1e9), V(-1e9, -1e9, -1e9)
	for _, p in partes(m) do for i = 0, 7 do local q = R:PointToObjectSpace(p.CFrame * V(p.Size.X * (i % 2 - .5), p.Size.Y * (i // 2 % 2 - .5), p.Size.Z * (i // 4 - .5))); a = a:Min(q); b = b:Max(q) end end
	return CF.new(R * ((a + b) / 2)) * R, b - a
end)
local erros = {}; local function erra(f, ...) if #erros < 40 then table.insert(erros, string.format(f, ...)) end end; local function confere(b, f, ...) if not b then erra(f, ...) end; return b end
local function v3(t) return V(t[1], t[2], t[3]) end; local function perto(a, b, e) return (a - b).Magnitude < (e or .01) end
local BASE = { Head = { 1.2, 1.2, 1.2 }, UpperTorso = { 1.943, 1.698, 1.004 }, LowerTorso = { 1.991, .401, 1.004 }, UpperArm = { 1.001, 1.242, 1.002 }, LowerArm = { 1.001, 1.118, 1.002 }, Hand = { .984, .316, 1.028 }, UpperLeg = { .993, 1.363, .973 }, LowerLeg = { .993, 1.301, .973 }, Foot = { 1.009, .312, 1.001 } }
local POS = { Head = { 0, 4.867 }, UpperTorso = { 0, 3.442 }, LowerTorso = { 0, 2.393 }, UpperArm = { 1.472, 3.621 }, LowerArm = { 1.472, 2.991 }, Hand = { 1.472, 2.327 }, UpperLeg = { .498, 1.721 }, LowerLeg = { .498, .859 }, Foot = { .498, .156 } }
local function personagem(k, onde, r6)
	local c = I.new("Model"); c.Name = "Pessoa"; I.new("Humanoid").Parent = c; local function p(n, t, cf) local q = I.new("Part"); q.Name = n; q.Size = t; q.CFrame = onde * cf; q.Parent = c; return q end
	if r6 then p("Head", V(1.2, 1.2, 1.2), CF.new(0, 4.5, 0)); p("Torso", V(2, 2, 1), CF.new(0, 3, 0)); for l, s in { Left = -1, Right = 1 } do p(l .. " Arm", V(1, 2, 1), CF.new(1.5 * s, 3, 0)); p(l .. " Leg", V(1, 2, 1), CF.new(.5 * s, 1, 0)) end; return c end
	for n, b in BASE do for _, q in if POS[n][1] == 0 then { { "", 0 } } else { { "Left", -1 }, { "Right", 1 } } do local x = p(q[1] .. n, V(b[1] * k, b[2] * k, b[3] * k), CF.new(POS[n][1] * q[2] * k, POS[n][2] * k, 0)); if n == "Hand" then local a = I.new("Attachment"); a.Name = q[1] .. "GripAttachment"; a.CFrame = CF.new(0, -.15 * k, 0) * CF.Angles(math.rad(-90), 0, 0); a.Parent = x end end end; return c
end
local function novoJogo()
	local J = { tags = {}, ligados = {} }; local function pasta(n) local f = I.new("Folder"); f.Name = n; return f end; J.ws, J.ss, J.rs, J.sp = pasta("Workspace"), pasta("ServerStorage"), pasta("ReplicatedStorage"), pasta("StarterPlayer"); local sps = I.new("StarterPlayerScripts"); sps.Parent = J.sp
	local CS = {}; function CS:AddTag(o, t) J.tags[o] = t; o:AddTag(t) end; function CS:HasTag(o, t) return o:HasTag(t) end; function CS:GetTagged(t) local r = {}; for _, d in J.ws:GetDescendants() do if d:HasTag(t) then table.insert(r, d) end end; return r end
	local function sinal() return { Connect = function(_, f) table.insert(J.ligados, f) end } end; function CS:GetInstanceAddedSignal() return { Connect = function(_, f) J.entrou = f end } end; function CS:GetInstanceRemovedSignal() return { Connect = function(_, f) J.saiu = f end } end
	J.UIS = { TouchEnabled = false, KeyboardEnabled = true }; J.gui = { ReducedMotionEnabled = false }; J.eu = { at = {}, GetAttribute = function(s, k) return s.at[k] end }; J.pulso = nil
	local serv = { ServerStorage = J.ss, ReplicatedStorage = J.rs, StarterPlayer = J.sp, CollectionService = CS, UserInputService = J.UIS, GuiService = J.gui, RunService = { Heartbeat = { Connect = function(_, f) J.pulso = f end } }, Players = { LocalPlayer = J.eu } }
	local amb = { game = { GetService = function(_, n) return assert(serv[n], n) end }, print = function() end, warn = function(x) table.insert(J, x) end }; for _, k in { "Instance", "Vector3", "Vector2", "CFrame", "Color3", "Enum", "NumberRange", "NumberSequence", "NumberSequenceKeypoint", "ColorSequence", "UDim2" } do amb[k] = rbx[k] end
	amb.typeof = function(x) local t = rbx and typeof(x) or type(x); return t end; amb.workspace = setmetatable({}, { __index = function(_, k) if k == "CurrentCamera" then return { CFrame = J.cam or CF.new(0, 10, 0) } end; local v = J.ws[k]; if type(v) == "function" then return function(_, ...) return v(J.ws, ...) end end; return v end, __eq = function() return false end })
	J.amb = amb; return J
end
-- o Lune nao tem o Workspace de verdade como variavel: troca "workspace" por uma pasta comum nos roteiros
local ARQ = {}; for _, a in { "Instalar", "Dados", "Efeitos", "Encaixe", "Vitrine" } do ARQ[a] = fs.readFile(a .. ".luau") end; ARQ.Vivos = fs.readFile("EquipamentosVivos.client.luau")
local function carrega(J)
	local cache = {}; local pac = rbx.deserializeModel(fs.readFile("../GladiatorEquipamentos.rbxm"))[1]; pac.Parent = J.ss; J.pac = pac; local amb = J.amb; amb.workspace = J.ws
	local function req(m) local n = if m.Name == "EquipamentosInstalar" then "Instalar" else m.Name; if cache[n] == nil then confere(m.Source == ARQ[n], "%s: o rbxm esta velho, rode montar.luau", n); local e = table.clone(amb); e.script = m; e.require = req; cache[n] = luau.load(ARQ[n], { debugName = n, environment = e, injectGlobals = true })() end; return cache[n] end; J.req = req; return req(pac)
end
local function importa(J, D, volta, so)
	local mundo = CF.new(120, 30, -45) * CF.Angles(0, math.rad(73), 0); local eixo = CF.Angles(0, volta * math.pi / 2, 0); local n, pac = 0, {}
	for nome, d in D.PECAS do
		if so and not so[d.i] then continue end; if not pac[d.k] then local m = I.new("Model"); m.Name = "Pacote" .. d.k; m.Parent = J.ws; pac[d.k] = m end
		local p = I.new("MeshPart"); p.Name = if n % 3 == 0 then nome .. "_Node" elseif n % 3 == 1 then nome .. ".001" else nome; p.Size = V(.3, .3, .3); p.CFrame = mundo * CF.new(d.k * 50, 0, 0) * CF.new(eixo * (v3(d.g) * .28)); p.Parent = pac[d.k]; n += 1; I.new("SurfaceAppearance").Parent = p
	end
	local fx = I.new("Model"); fx.Name = "EfeitosImagens"; fx.Parent = J.ws; for _, t in { "estrela", "petala", "pena", "raio", "papel", "chama", "rastro", "ponto", "fagulha", "gota", "bruma", "runa", "espirito", "anel", "folha" } do local p = I.new("MeshPart"); p.Name = "FX_" .. t; p.Size = V(1, 1, .05); p.TextureID = "rbxassetid://" .. #t .. "77"; p.Parent = fx end; return eixo
end
local cat = serde.decode("json", fs.readFile("../biblioteca/catalogo.json")); local total = 0; for _ in cat do total += 1 end
for _, volta in if proc.args[1] then { tonumber(proc.args[1]) } else { 0, 1, 2, 3 } do
	local J = novoJogo(); local f = carrega(J); local D = J.req(J.pac.Dados); local eixo = importa(J, D, volta); local intruso = I.new("MeshPart"); intruso.Name = "CarvalhoA"; intruso.Parent = J.ws
	local r = f({}); confere(r.feitos == total and #r.faltam == 0, "volta %d: %d montados, faltam %s", volta, r.feitos, table.concat(r.faltam, ",")); confere(#r.avisos == 0, "avisos: %s", table.concat(r.avisos, " | ")); confere(r.imagens == 15, "%d imagens", r.imagens)
	local raiz = J.ss.Equipamentos; local em, tr, lz = 0, 0, 0
	for id, d in D.ITENS do
		local lugar = raiz:FindFirstChild(d.c); local m = lugar and lugar:FindFirstChild(id); if not confere(m, "%s: sem modelo", id) then continue end
		confere(m:GetAttribute("Nome") == cat[id].nome and m:GetAttribute("Uso") == d.uso, "%s: atributos", id)
		for _, n in d.p do
			local p, q = m:FindFirstChild(n), D.PECAS[n]; if not confere(p, "%s: falta %s", id, n) then continue end
			-- um ponto qualquer da malha (eixo do arquivo) tem de cair no lugar certo do Roblox: frente para -Z
			local x = p.CFrame * (eixo * V(.1, .2, .3)); confere(perto(x, v3(q.c) + V(-.1, .2, -.3)), "%s: virada", n); local t = p.Size; confere(perto(if volta % 2 == 0 then t else V(t.Z, t.Y, t.X), v3(q.t)), "%s: tamanho", n); confere(perto((p.CFrame * p.PivotOffset).Position, v3(q.pv)), "%s: pivo", n)
			confere(p.Anchored and not p.CanCollide and not p.CanTouch and not p.CanQuery and p.Massless, "%s: fisica", n); if q.luz and not (q.forca or q.reserva) then confere(p.Material == Enum.Material.Neon, "%s: sem neon", n) end
			if q.pai then local j = p:FindFirstChildWhichIsA("JointInstance"); confere(j and j.Part0 and j.Part0.Name == q.pai and perto((j.Part0.CFrame * j.C0 * j.C1:Inverse()).Position, p.CFrame.Position), "%s: junta", n) end
		end
		for _, e in d.e do local a = m[e[1]]:FindFirstChild(e[2]); if confere(a, "%s: sem %s", id, e[2]) then local w = m[e[1]].CFrame * a.CFrame; confere(perto(w.Position, v3(e[3])) and perto(w.YVector, v3(e[5])) and perto(w.ZVector, v3(e[6])), "%s: encaixe %s torto", id, e[2]) end end
		for _, x in m:GetDescendants() do if x:IsA("ParticleEmitter") then em += 1; confere(x.Texture:match("77$"), "%s: particula sem imagem", id) elseif x:IsA("Trail") then tr += 1; confere(not x.Enabled and x.Attachment0 and x.Attachment1, "%s: rastro", id) elseif x:IsA("PointLight") then lz += 1 end end
		confere((m:GetAttribute("ParticulasMax") or 0) <= 24, "%s: %d particulas", id, m:GetAttribute("ParticulasMax") or 0)
	end
	-- no corpo: tres alturas R15 e um R6, virado para qualquer lado
	local E = J.req(J.rs.GladiatorEquipamentos.Encaixe)
	for _, caso in { { 1, false }, { .8, false }, { 1, true } } do
		local onde = CF.new(40, 8, -12) * CF.Angles(0, 2.1, 0); local c = personagem(caso[1], onde, caso[2]); c.Parent = J.ws; local k = caso[1]
		for id, d in D.ITENS do
			if k ~= 1 and d.uso == "segurar" then continue end      -- ScaleTo so existe no Roblox
			local ok, m = pcall(E.usar, c, id); if not confere(ok, "%s no corpo: %s", id, tostring(m)) then continue end
			for _, n in d.p do local p = m:FindFirstChild(n); confere(not p.Anchored and p.Massless, "%s: preso no ar", n) end
			for _, n in d.p do -- seguindo as juntas, toda peca tem de chegar ao corpo: a que nao chega cairia no chao
				local p = m:FindFirstChild(n); for _ = 1, 10 do if not p or p.Parent == c then break end; local j; for _, x in p:GetChildren() do if x:IsA("JointInstance") and x.Part1 == p then j = x end end; p = j and j.Part0 end; confere(p and p.Parent == c, "%s: solta do corpo", n)
			end
			if d.uso == "segurar" then
				for _, e in d.e do if e[2]:match("^Pegada") then
					local lado = e[2] == "PegadaDireita" and "Right" or "Left"; local p = m[e[1]]; if not p:FindFirstChild("Encaixe") then continue end; if p.Encaixe.Part0.Name:sub(1, #lado) ~= lado then continue end
					local w = p.CFrame * p[e[2]].CFrame; local h = p.Encaixe.Part0; confere((w.Position - h.CFrame.Position).Magnitude < 1.05, "%s: longe da mao", id); confere(perto(w.YVector, onde.LookVector, .01), "%s: nao aponta para a frente", id); confere(perto(w.ZVector, V(0, 1, 0), .01), "%s: fio nao aponta para baixo", id)
				end end
				for _, n in d.p do local q = D.PECAS[n]; if q.pai then local a, b = m[q.pai], m[n]; confere(perto(a.CFrame:PointToObjectSpace(b.CFrame.Position), raiz[d.c][id][q.pai].CFrame:PointToObjectSpace(raiz[d.c][id][n].CFrame.Position), .01), "%s: soltou de %s", n, q.pai) end end
			else
				for _, e in d.e do if e[2] == "Corpo" then
					local p, parte = m[e[1]], e[7]; local alvo = c:FindFirstChild(parte); if alvo then confere(perto((p.CFrame * p.Corpo.CFrame).Position, alvo.CFrame.Position), "%s: fora de %s", e[1], parte); confere(perto((p.CFrame * p.Corpo.CFrame).YVector, V(0, 1, 0)) and perto((p.CFrame * p.Corpo.CFrame).LookVector, onde.LookVector), "%s: virado", e[1]); local o = raiz[d.c][id][e[1]].Size; confere(perto(p.Size, o * k, .01), "%s: escala", e[1])
					else local rel = onde:PointToObjectSpace((p.CFrame * p.Corpo.CFrame).Position); local b = POS[parte] or POS[parte:gsub("^Left", ""):gsub("^Right", "")]; confere(math.abs(math.abs(rel.X) - b[1]) < .06 and math.abs(rel.Y - b[2] * (5 / 5.47)) < .42, "R6 %s: %s", e[1], tostring(rel)) end
				end end
			end
			E.usar(c, id); local q = 0; for _, x in c:GetChildren() do if x:GetAttribute("Equipamento") == id then q += 1 end end; confere(q == 1, "%s: repetiu %d", id, q); E.tirar(c, id); confere(not c:FindFirstChild(id), "%s: nao saiu", id)
		end
		c:Destroy()
	end
	-- roteiro do jogador: perto, longe, celular, particulas desligadas, menos movimento, renascer
	do      -- braco levantado a frente: a besta mira para a frente e o escudo fica em pe, de frente
		local c = personagem(1, CF.new(), false); c.Parent = J.ws; for _, l in { "Left", "Right" } do local h = c[l .. "Hand"]; h.CFrame = CF.new(1.472 * (l == "Left" and -1 or 1), 4, -1.67) * CF.Angles(math.rad(90), 0, 0) end
		for id, d in D.ITENS do for _, e in d.e do if e[2]:match("^Pronto") then
			local m = E.segurar(c, id, "pronto"); local p = m[e[1]]; local o = raiz[d.c][id][e[1]]; local R = p.CFrame * o.CFrame:Inverse(); confere(perto(R:VectorToWorldSpace(V(0, 1, 0)), V(0, 1, 0)), "%s: pronto deitado", id)
			confere(perto(R:VectorToWorldSpace(if d.cat == "Bestas" then V(-1, 0, 0) else V(0, 0, -1)), V(0, 0, -1)), "%s: pronto nao olha para a frente", id)
		end end end; c:Destroy()
	end
	do
		local amb = table.clone(J.amb); J.cam = CF.new(0, 5, 0); local ws = J.ws; amb.workspace = setmetatable({}, { __index = function(_, k) if k == "CurrentCamera" then return { CFrame = J.cam } end; return ws[k] end })
		local src = ARQ.Vivos:gsub("IsDescendantOf%(workspace%)", "IsDescendantOf(RAIZ)"); amb.RAIZ = ws; local mods = {}; for _, id in { "LancaTempestade", "CajadoAstrolabio", "MarteloColosso" } do local m = raiz:FindFirstChild(id, true):Clone(); m.Parent = ws; table.insert(mods, m) end
		local ok, e = pcall(function() luau.load(src, { debugName = "Vivos", environment = amb, injectGlobals = true })() end); confere(ok, "EquipamentosVivos: %s", tostring(e))
		if ok then
			local function emi(m) for _, x in m:GetDescendants() do if x:IsA("ParticleEmitter") then return x end end end; local L, A = mods[1], mods[2]; local raio = emi(L); local luz = L:FindFirstChild("Luz", true); for _, x in L:GetDescendants() do if x:IsA("PointLight") then luz = x end; if x:IsA("ParticleEmitter") and x.Name == "Raio" then raio = x end end
			local giro; for _, x in A:GetDescendants() do if x:IsA("Motor6D") and x:GetAttribute("Gira") then giro = x end end; confere(giro, "astrolabio sem junta que gira"); local c0 = giro and giro.C0; for _ = 1, 30 do J.pulso(1 / 30) end; confere(raio.Enabled and luz.Enabled, "perto: apagado"); confere(giro and giro.C0 ~= c0 and perto(giro.C0.Position, c0.Position), "aneis parados")
			J.cam = CF.new(500, 5, 0); for _ = 1, 15 do J.pulso(1 / 30) end; confere(not raio.Enabled and not luz.Enabled, "longe: ainda ligado"); J.cam = CF.new(0, 5, 0); J.UIS.TouchEnabled = true; J.UIS.KeyboardEnabled = false; for _ = 1, 15 do J.pulso(1 / 30) end; confere(raio.Enabled and not luz.Enabled and math.abs(raio.Rate - raio:GetAttribute("Taxa") * .5) < .01, "celular: %s", tostring(raio.Rate))
			J.gui.ReducedMotionEnabled = true; for _ = 1, 15 do J.pulso(1 / 30) end; confere(not raio.Enabled, "menos movimento: raio piscando"); J.gui.ReducedMotionEnabled = false; J.eu.at.AguaViva = false; for _ = 1, 15 do J.pulso(1 / 30) end; confere(not raio.Enabled, "particulas desligadas"); J.eu.at.AguaViva = true
			J.saiu(L); L:Destroy(); local novo = raiz:FindFirstChild("LancaTempestade", true):Clone(); novo.Parent = ws; J.entrou(novo); for _ = 1, 15 do J.pulso(1 / 30) end; confere(emi(novo).Enabled, "depois de renascer: apagado"); for _, x in { novo, A, mods[3] } do J.saiu(x); x:Destroy() end; for _ = 1, 15 do J.pulso(1 / 30) end
		end
	end
	-- de novo, com vitrine e limpeza
	local antes = #raiz:GetDescendants(); local r2 = f({ vitrine = true, limpar = true, posicao = CF.new(0, 50, 0) }); confere(r2.feitos == total and #raiz:GetDescendants() == antes, "segunda vez diferente"); confere(intruso.Parent ~= nil, "apagou o que nao era dele"); local resto = 0; for _, o in J.ws:GetChildren() do if o.Name:match("^Pacote") or o.Name == "EfeitosImagens" then resto += 1 end end; confere(resto == 0, "limpar deixou %d pacotes", resto)
	local vit = J.ws:FindFirstChild("VitrineEquipamentos"); if confere(vit, "sem vitrine") then local b = 0; for _, o in vit:GetChildren() do if o.Name:match("^Boneco_") then b += 1 end end; confere(b == 14, "%d bonecos", b);
		for id, d in D.ITENS do if d.uso == "segurar" then
			local m, o = vit:FindFirstChild(id), raiz[d.c][id]; local n = d.p[1]; if not confere(m, "vitrine sem %s", id) then continue end
			local X = m[n].CFrame * o[n].CFrame:Inverse(); confere(perto(X:VectorToWorldSpace(V(0, 0, -1)), V(0, 0, -1)) and perto(X:VectorToWorldSpace(V(0, 1, 0)), V(0, 1, 0)), "vitrine: %s de costas", id); confere(m[n].CFrame.Position.Y > 50 and m[n].CFrame.Position.Z > -3, "vitrine: %s fora do lugar", id)
		end end; for _, p in vit:GetDescendants() do if p:IsA("BasePart") and not p.Anchored then erra("vitrine: %s solta", p.Name) end end end
	confere(#J.sp:FindFirstChildOfClass("StarterPlayerScripts"):GetChildren() == 1 and #J.rs:GetChildren() == 1, "roteiros repetidos")
	-- pacote pela metade: monta o que da e avisa o resto
	local J2 = novoJogo(); local f2 = carrega(J2); importa(J2, D, volta, { KatanaLunar = true, KatanaOni = true }); local r3 = f2(); confere(r3.feitos == 2 and #r3.faltam == total - 2, "parcial: %d", r3.feitos)
	print(`volta {volta * 90}: {r.feitos} itens, {em} emissores, {lz} luzes, {tr} rastros, avisos {#r.avisos}`)
end
print(#erros == 0 and "PASSOU" or "FALHOU (" .. #erros .. ")\n" .. table.concat(erros, "\n")); if #erros > 0 then proc.exit(1) end
