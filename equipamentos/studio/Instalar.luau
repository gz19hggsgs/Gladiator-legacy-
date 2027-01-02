--!nocheck
-- Monta os equipamentos a partir dos pacotes .glb importados. Na barra de comandos do Studio:
--   require(game.ServerStorage.EquipamentosInstalar:Clone())()                     guarda tudo em ServerStorage.Equipamentos, por categoria
--   require(game.ServerStorage.EquipamentosInstalar:Clone())({ limpar = true })    e apaga do Workspace os pacotes ja usados
--   require(game.ServerStorage.EquipamentosInstalar:Clone())({ vitrine = true })   e monta Workspace.VitrineEquipamentos na frente da camera, para conferir (apague quando quiser)
-- Pode rodar de novo: so troca as copias guardadas. Nao mexe no mapa, na interface nem em nada que nao seja destes equipamentos.
local SS, RS, SP, CS = game:GetService("ServerStorage"), game:GetService("ReplicatedStorage"), game:GetService("StarterPlayer"), game:GetService("CollectionService")
local TAG = "EquipamentoVivo"
local function v3(t) return Vector3.new(t[1], t[2], t[3]) end
local function pasta(pai, nome) local p = pai:FindFirstChild(nome); if not p then p = Instance.new("Folder"); p.Name = nome; p.Parent = pai end; return p end
local function limpo(n) return (n:gsub("%.%d+$", ""):gsub("_[Nn]ode$", ""):gsub("_[Mm]esh$", "")) end
local function imagem(p)
	local function le(f) local ok, v = pcall(f); return if ok and v ~= nil then tostring(v) else "" end; local s = p:FindFirstChildOfClass("SurfaceAppearance"); local id = ""
	if s then id = le(function() return s.ColorMapContent.Uri end); if id == "" or id == "nil" then id = le(function() return s.ColorMap end) end end
	if (id == "" or id == "nil") and p:IsA("MeshPart") then id = le(function() return p.TextureID end) end; return if id == "nil" then "" else id
end
-- parte com desenho aceso usa o mapa de brilho do arquivo; cor chapada vira Neon
local function acende(p, d)
	local feito = pcall(function()
		local s = p:FindFirstChildOfClass("SurfaceAppearance"); if d.forca and s and s.EmissiveMaskContent.SourceType ~= Enum.ContentSourceType.None then s.EmissiveStrength = d.forca; return end
		assert(d.reserva and s); s.EmissiveMaskContent = s.ColorMapContent; s.EmissiveStrength = d.reserva
	end)
	if feito or not d.neon then return end
	for _, f in p:GetChildren() do if f:IsA("SurfaceAppearance") then f:Destroy() end end; pcall(function() p.TextureID = "" end); p.Material = Enum.Material.Neon; p.Color = Color3.fromHex(d.neon)
end
local function juntas(script_)
	local origem = script_:FindFirstChild("Comum"); if not origem then return end
	local r = RS:FindFirstChild("GladiatorEquipamentos"); if r then r:Destroy() end; r = Instance.new("Folder"); r.Name = "GladiatorEquipamentos"; for _, m in origem:GetChildren() do m:Clone().Parent = r end; r.Parent = RS
	local c = script_:FindFirstChild("EquipamentosVivos"); local onde = SP:FindFirstChildOfClass("StarterPlayerScripts"); if c and onde then local v = onde:FindFirstChild("EquipamentosVivos"); if v then v:Destroy() end; c = c:Clone(); pcall(function() c.Enabled = true end); c.Parent = onde end
end
return function(opcoes)
	opcoes = opcoes or {}; local D, Efeitos = require(script.Dados), require(script.Comum.Efeitos); local PECAS, ITENS = D.PECAS, D.ITENS; juntas(script)
	local raiz = pasta(SS, "Equipamentos"); local achadas, grupos, caixas, imagens = {}, {}, {}, {}
	for k, v in raiz:GetAttributes() do local n = k:match("^FX_(%l+)$"); if n then imagens[n] = v end end
	for _, p in workspace:GetDescendants() do
		if not p:IsA("MeshPart") or p:FindFirstAncestor("VitrineEquipamentos") then continue end
		local fx = p.Name:match("^FX_(%l+)") or (p.Parent and p.Parent.Name:match("^FX_(%l+)")); local topo = p; while topo.Parent and topo.Parent ~= workspace do topo = topo.Parent end
		if fx then local id = imagem(p); if id ~= "" then imagens[fx] = id; raiz:SetAttribute("FX_" .. fx, id); caixas[topo] = true end; continue end
		if CS:HasTag(topo, TAG) or topo:FindFirstChildOfClass("Humanoid") then continue end
		local n = if PECAS[p.Name] then p.Name else limpo(p.Name); if not PECAS[n] and p.Parent then n = limpo(p.Parent.Name) end
		if PECAS[n] and not achadas[n] then achadas[n] = p; caixas[topo] = true; local g = tostring(topo:GetFullName()) .. PECAS[n].k; grupos[g] = grupos[g] or {}; table.insert(grupos[g], n) end
	end
	-- o importador pode entregar a malha virada: compara a direcao entre pecas do mesmo pacote com a direcao original e descobre o quarto de volta
	local quartos, avisos = {}, {}
	for _, nomes in grupos do
		table.sort(nomes); local votos, base = { [0] = 0, 0, 0, 0 }, nomes[1]
		for _, n in nomes do
			local g = v3(PECAS[n].g) - v3(PECAS[base].g); local w = achadas[n].CFrame.Position - achadas[base].CFrame.Position
			if Vector3.new(g.X, 0, g.Z).Magnitude > .3 and w.Magnitude > .001 then local l = achadas[base].CFrame:VectorToObjectSpace(w); votos[math.round((math.atan2(l.X, l.Z) - math.atan2(g.X, g.Z)) / (math.pi / 2)) % 4] += 1 end
		end
		local melhor, mais = 0, 0; for q = 0, 3 do if votos[q] > mais then melhor, mais = q, votos[q] end end
		if mais == 0 then table.insert(avisos, nomes[1] .. ": importado sozinho, sem como conferir a frente. Prefira o pacote inteiro") end; for _, n in nomes do quartos[n] = melhor end
	end
	local feitos, faltam, efeitos = 0, {}, 0
	for id, d in ITENS do
		local falta = false; for _, n in d.p do if not achadas[n] then falta = true end end
		if falta then if not raiz:FindFirstChild(id, true) then table.insert(faltam, id) end; continue end
		local lugar = pasta(raiz, d.c); local velho = lugar:FindFirstChild(id); if velho then velho:Destroy() end
		local m = Instance.new("Model"); m.Name = id; for k, v in { Nome = d.nome, Categoria = d.cat, Uso = d.uso, Frase = d.frase, Estilo = d.estilo, Triangulos = d.tri } do m:SetAttribute(k, v) end; local P = {}
		for _, n in d.p do
			local q = PECAS[n]; local volta = quartos[n]; local p = achadas[n]:Clone(); for _, f in p:GetChildren() do if f:IsA("JointInstance") or f:IsA("WeldConstraint") or f:IsA("Attachment") then f:Destroy() end end
			p.Name = n; p.Anchored = true; p.Size = if volta % 2 == 0 then v3(q.t) else Vector3.new(q.t[3], q.t[2], q.t[1]); p.CFrame = CFrame.new(v3(q.c)) * CFrame.Angles(0, math.pi - volta * math.pi / 2, 0); p.PivotOffset = p.CFrame:Inverse() * CFrame.new(v3(q.pv))
			p.CanCollide = false; p.CanTouch = false; p.CanQuery = false; p.Massless = true; p.CastShadow = not q.luz; pcall(function() p.CollisionFidelity = Enum.CollisionFidelity.Box end); pcall(function() p.RenderFidelity = Enum.RenderFidelity.Automatic end)
			if q.neon or q.forca then acende(p, q) end; p.Parent = m; P[n] = p
		end
		m.PrimaryPart = P[d.p[1]]
		for _, e in d.e do local a = Instance.new("Attachment"); a.Name = e[2]; a.CFrame = P[e[1]].CFrame:Inverse() * CFrame.fromMatrix(v3(e[3]), v3(e[4]), v3(e[5]), v3(e[6])); if e[7] then a:SetAttribute("Parte", e[7]) end; a.Parent = P[e[1]] end
		for _, n in d.p do local q = PECAS[n]; if q.pai then local j = Instance.new(if q.luz then "Weld" else "Motor6D"); j.Name = "Junta" .. n:sub(#id + 1); local pv = CFrame.new(v3(q.pv)); j.Part0 = P[q.pai]; j.Part1 = P[n]; j.C0 = P[q.pai].CFrame:Inverse() * pv; j.C1 = P[n].CFrame:Inverse() * pv; j.Parent = P[n] end end
		local quantos, semPonto = Efeitos.aplicar(m, id, imagens); efeitos += quantos; for _, x in semPonto do table.insert(avisos, `{id}: sem o encaixe Efeito{x}`) end
		if quantos > 0 then CS:AddTag(m, TAG) end; m.Parent = lugar; feitos += 1
	end
	-- imagens que chegaram depois: liga nos equipamentos ja guardados
	for _, e in raiz:GetDescendants() do if e:IsA("ParticleEmitter") or e:IsA("Trail") then local id = imagens[e:GetAttribute("Textura") or ""]; if id and id ~= "" then e.Texture = id end end end
	if opcoes.vitrine then require(script.Vitrine)(raiz, D, opcoes.posicao) end
	if opcoes.limpar then for c in caixas do local so = true; for _, p in c:GetDescendants() do if p:IsA("BasePart") and not (PECAS[p.Name] or PECAS[limpo(p.Name)] or (p.Parent and PECAS[limpo(p.Parent.Name)]) or p.Name:match("^FX_") or (p.Parent and p.Parent.Name:match("^FX_"))) then so = false end end; if so then c:Destroy() end end end
	local nImg = 0; for _ in imagens do nImg += 1 end; table.sort(faltam); print(`Equipamentos: {feitos} montados agora em ServerStorage.Equipamentos, {efeitos} efeitos, {nImg} de 15 imagens de efeito ligadas.`); if #faltam > 0 then print("Ainda nao importados: " .. table.concat(faltam, ", ")) end; for _, a in avisos do warn(a) end
	return { feitos = feitos, faltam = faltam, avisos = avisos, efeitos = efeitos, imagens = nImg }
end
