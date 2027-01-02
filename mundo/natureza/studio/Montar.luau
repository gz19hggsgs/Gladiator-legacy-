--!nocheck
--[[ Monta o mundo natural do Gladiator Legacy. Na barra de comandos do Studio, depois de importar os .glb:
	require(game.ServerStorage.MundoNatural.Montar)()
O que faz: cria os materiais do terreno, poe cada malha no lugar, liga as texturas, espalha a vegetacao e cria as fitas de agua.
Pode rodar quantas vezes quiser: usa o que ja foi importado, avisa o que falta e so troca o que ele mesmo criou. ]]
-- AJUSTES (mude aqui se algo nao ficar como nas imagens)
local COR_DO_TERRENO = Color3.new(1, 1, 1)      -- branco = a textura aparece com a cor original
local STUDS_MACIO, STUDS_PEDRA = 17, 58         -- tamanho de um ladrilho de textura no terreno
local VEGETACAO = 1                             -- 1 = tudo; 0.5 = metade das plantas pequenas (as arvores ficam)

local SS, RS, MS, CHS = game:GetService("ServerStorage"), game:GetService("ReplicatedStorage"), game:GetService("MaterialService"), game:GetService("ChangeHistoryService")
local BASE = { relva = "Grass", folhas = "LeafyGrass", terra = "Ground", lama = "Mud", rocha = "Rock", penhasco = "Basalt", areia = "Sand", musgo = "Snow", pico = "Limestone", seixo = "Sandstone" }
local PEDRA = { rocha = true, penhasco = true, pico = true }
local ALFA = { franja = true, espuma = true, correnteza = true, redemoinho = true }
local QUEDA = "rbxassetid://71119597292642"
local function pasta(pai, nome, classe) local p = pai:FindFirstChild(nome); if not p then p = Instance.new(classe or "Folder"); p.Name = nome; p.Parent = pai end; return p end
local function nova(pai, nome) local p = pai:FindFirstChild(nome); if p then p:Destroy() end; return pasta(pai, nome) end
local function v3(t) return Vector3.new(t[1], t[2], t[3]) end
local function limpo(n) return (n:gsub("%.%d+$", ""):gsub("_[Nn]ode$", ""):gsub("_[Mm]esh$", "")) end
local function tenta(i, k, v) return pcall(function() i[k] = v end) end
local function curva(...) local k = {}; for _, v in { ... } do table.insert(k, NumberSequenceKeypoint.new(v[1], v[2])) end; return NumberSequence.new(k) end
local function pontos(s) local r = {}; for a in s:gmatch("[^;]+") do local x, y, z, w = a:match("([^,]+),([^,]+),([^,]+),([^,]+)"); table.insert(r, { p = Vector3.new(tonumber(x), tonumber(y), tonumber(z)), w = tonumber(w) }) end; return r end

return function()
	local N = SS:WaitForChild("MundoNatural"); local MALHAS, RIOS, PLANTAS, GRAMADOS = require(N.Malhas), require(N.Rios), require(N.Plantas), require(N.Gramados)
	local mundo = pasta(workspace, "Mundo"); local avisos = {}; local gravacao = nil; pcall(function() gravacao = CHS:TryBeginRecording("Mundo natural") end)
	local conta = { materiais = 0, malhas = 0, plantas = 0, fitas = 0 }

	-- 1. tudo que foi importado, pelo nome; o que esta fora do Mundo e mais novo
	local achado = {}
	local function registra(p)
		if not p:IsA("MeshPart") then return end
		local n = p.Name; if not (MALHAS[n] or GRAMADOS[n] or n:sub(1, 4) == "Mat_") then n = limpo(n); if not (MALHAS[n] or GRAMADOS[n] or n:sub(1, 4) == "Mat_") then return end end
		local velho = achado[n]; if velho and velho:IsDescendantOf(mundo) and not p:IsDescendantOf(mundo) then velho:Destroy(); achado[n] = p elseif not velho then achado[n] = p end
	end
	for _, p in N:GetDescendants() do registra(p) end; for _, p in mundo:GetDescendants() do registra(p) end; for _, p in workspace:GetDescendants() do registra(p) end

	-- 2. materiais: as placas Mat_* trazem as texturas; viram SurfaceAppearance das malhas e MaterialVariant do terreno
	local guarda, pele = pasta(N, "Materiais"), {}
	for n, p in achado do
		if n:sub(1, 4) ~= "Mat_" then continue end
		local k = n:sub(5); local sa = p:FindFirstChildOfClass("SurfaceAppearance"); pele[k] = { sa = sa, tex = p.TextureID, placa = p }; p.Name = n; p.Anchored = true; p.Parent = guarda
		if sa and ALFA[k] then tenta(sa, "AlphaMode", Enum.AlphaMode.Transparency) end
		if sa or p.TextureID ~= "" then conta.materiais += 1 end
	end
	local function imagem(k) local s = pele[k]; if not s then return "" end; return if s.sa and s.sa.ColorMap ~= "" then s.sa.ColorMap else s.tex end
	for k, base in BASE do
		local s = pele[k]; if imagem(k) == "" then table.insert(avisos, "material sem textura: " .. k); continue end
		local nome = "GL_" .. k; local m = MS:FindFirstChild(nome); if m then m:Destroy() end
		m = Instance.new("MaterialVariant"); m.Name = nome; m.BaseMaterial = Enum.Material[base]; m.StudsPerTile = if PEDRA[k] then STUDS_PEDRA else STUDS_MACIO; tenta(m, "MaterialPattern", if k == "seixo" or PEDRA[k] then Enum.MaterialPattern.Regular else Enum.MaterialPattern.Organic)
		local ok = tenta(m, "ColorMap", imagem(k)); if s.sa then tenta(m, "NormalMap", s.sa.NormalMap); tenta(m, "RoughnessMap", s.sa.RoughnessMap) end
		m.Parent = MS
		if ok and pcall(function() MS:SetBaseMaterialOverride(Enum.Material[base], nome) end) then pcall(function() workspace.Terrain:SetMaterialColor(Enum.Material[base], COR_DO_TERRENO) end) else table.insert(avisos, "ligue o material " .. nome .. " no Material Manager como padrao de " .. base) end
	end

	-- 3. malhas do relevo. O importador pode girar o modelo: dois pontos conhecidos dizem quanto.
	local grupos = {}
	for n, d in MALHAS do local p = achado[n]; if p then grupos[d[1]] = grupos[d[1]] or {}; table.insert(grupos[d[1]], { p = p, c = v3(d[3]), t = v3(d[4]), m = d[2], n = n }) end end
	local relevo, margens = pasta(mundo, "Relevo"), pasta(pasta(mundo, "Agua"), "Margens"); local serra = pasta(mundo, "SerraDistante", "Model"); tenta(serra, "ModelStreamingMode", Enum.ModelStreamingMode.Persistent)
	local function chato(v) return Vector3.new(v.X, 0, v.Z) end
	for _, L in grupos do
		table.sort(L, function(a, b) return a.n < b.n end); local a, longe = L[1], L[1]; for _, q in L do if chato(q.c - a.c).Magnitude > chato(longe.c - a.c).Magnitude then longe = q end end
		local di, dk = longe.p.CFrame.Position - a.p.CFrame.Position, longe.c - a.c; local giro = CFrame.new()
		if chato(di).Magnitude > .01 then local t = math.atan2(dk.X, dk.Z) - math.atan2(di.X, di.Z); giro = CFrame.Angles(0, math.round(t / (math.pi / 2)) * math.pi / 2, 0) end
		for _, q in L do
			local p, tipo = q.p, q.n:match("^%a+"); p.Name = q.n; p.Anchored = true; p.Size = q.t; p.CFrame = CFrame.new(q.c) * giro * p.CFrame.Rotation; p.CanCollide = false; p.CanTouch = false; p.CanQuery = false; p.CastShadow = tipo == "Pedra"; p.Color = Color3.new(1, 1, 1); p.Material = Enum.Material.SmoothPlastic; p.Transparency = 0
			for _, s in p:GetChildren() do if s:IsA("SurfaceAppearance") then s:Destroy() end end
			local s = pele[q.m]; if s and s.sa then s.sa:Clone().Parent = p elseif s and s.tex ~= "" then p.TextureID = s.tex else avisos.tex = "falta importar materiais.glb: as malhas ficam sem textura" end
			if q.m == "franja" or q.m == "margem" then tenta(p, "DoubleSided", true) end
			p.Parent = if tipo == "Serra" then serra elseif tipo == "Pedra" or tipo == "Franja" then pasta(relevo, q.n:match("_(%d+_%d+)")) else margens; conta.malhas += 1
		end
	end
	local falta = {}; for n, d in MALHAS do if not achado[n] then falta[d[1]] = (falta[d[1]] or 0) + 1 end end; for a, n in falta do table.insert(avisos, ("faltam %d malhas de %s.glb"):format(n, a)) end

	-- 4. tapetes de gramado: ficam em ReplicatedStorage e o script GramadoVivo planta em volta de cada jogador
	local gr, tem = pasta(RS, "Gramados"), 0
	for n, d in GRAMADOS do
		local p = achado[n]; if not p then continue end
		local c = p:Clone(); c.Name = n; c.Size = v3(d.t); c.PivotOffset = CFrame.new(v3(d.o)); c.Anchored = true; c.CanCollide = false; c.CanTouch = false; c.CanQuery = false; c.CastShadow = false; local v = gr:FindFirstChild(n); if v then v:Destroy() end; c.Parent = gr; tem += 1
	end
	if tem > 0 then workspace.Terrain.Decoration = false else table.insert(avisos, "falta importar Gramados.glb: a relva curta do Roblox continua ligada") end

	-- 5. vegetacao, rochas e cavernas com as pecas da biblioteca (preparar.luau deixa todas em ServerStorage.Natureza)
	require(N.PrepararNatureza:Clone()); local PECA, CATEGORIA = {}, {}
	if SS:FindFirstChild("Natureza") then for _, c in SS.Natureza:GetChildren() do for _, m in c:GetChildren() do PECA[m.Name] = m; CATEGORIA[m.Name] = c.Name end end end
	local destino = { ["05-rochas"] = nova(mundo, "Rochas"), ["09-cachoeiras"] = mundo.Rochas, ["08-cavernas"] = nova(mundo, "Cavernas") }; local veg, sorte, semPeca, passo = nova(mundo, "Vegetacao"), Random.new(7141), {}, 0
	for quadra, txt in PLANTAS.quadras do
		for item in txt:gmatch("[^;]+") do
			local i, x, y, z, g, e, nx, nz = item:match("(%-?%d+),([^,]+),([^,]+),([^,]+),([^,]+),([^,]+),([^,]+),([^,]+)"); local nome = PLANTAS.nomes[tonumber(i)]; local m = PECA[nome]; if not m then semPeca[nome] = true; continue end
			if VEGETACAO < 1 and m:GetAttribute("Colisao") == "nenhuma" and sorte:NextNumber() > VEGETACAO then continue end
			e = tonumber(e) / 100; nx, nz = tonumber(nx) / 100, tonumber(nz) / 100; local eixo = Vector3.new(nz, 0, -nx); local cf = CFrame.new(tonumber(x), tonumber(y), tonumber(z)); if eixo.Magnitude > .01 then cf *= CFrame.fromAxisAngle(eixo.Unit, math.asin(math.min(1, eixo.Magnitude))) end; cf *= CFrame.Angles(0, math.rad(tonumber(g)), 0)
			local f, c = m:GetChildren(), nil
			if #f == 1 then c = f[1]:Clone(); c.Name = nome; c.Size = f[1].Size * e; c.PivotOffset = CFrame.new(f[1].PivotOffset.Position * e) else c = m:Clone(); c:ScaleTo(e) end
			c:PivotTo(cf); c.Parent = pasta(destino[CATEGORIA[nome]] or veg, quadra); conta.plantas += 1; passo += 1; if passo % 400 == 0 then task.wait() end
		end
	end
	local L = {}; for n in semPeca do table.insert(L, n) end; if #L > 0 then table.sort(L); table.insert(avisos, #L .. " modelos da biblioteca natural ainda nao importados: " .. table.concat(L, ", ")) end

	-- 6. agua viva: correnteza dos rios, corredeira do Lago da Coroa e aneis nos lagos
	local agua = nova(mundo.Agua, "Correntes")
	local function fitas(nome, P, tex, alt, op)
		local a = Instance.new("Part"); a.Name = nome; a.Anchored = true; a.Transparency = 1; a.CanCollide = false; a.CanTouch = false; a.CanQuery = false; a.CastShadow = false; a.Size = Vector3.one; a.CFrame = CFrame.new(P[1].p); a.Parent = agua; local ant = nil
		for i, q in P do
			local d = (P[math.min(i + 1, #P)].p - P[math.max(i - 1, 1)].p).Unit; local lado = d:Cross(Vector3.yAxis).Unit; local t = Instance.new("Attachment"); t.Name = "P" .. i; t.CFrame = a.CFrame:ToObjectSpace(CFrame.fromMatrix(q.p + Vector3.new(0, alt, 0) + lado * (op.desvio or 0), d, lado:Cross(d), lado)); t.Parent = a
			if ant then
				local c = (q.p - P[i - 1].p).Magnitude; local b = Instance.new("Beam"); b.Name = "Fita" .. i; b.Attachment0 = ant; b.Attachment1 = t; b.FaceCamera = false; b.Segments = 6; b.CurveSize0 = c / 3; b.CurveSize1 = c / 3; b.Width0 = P[i - 1].w * op.larg; b.Width1 = q.w * op.larg; b.Texture = tex; b.TextureMode = Enum.TextureMode.Wrap; b.TextureLength = op.comp; b.TextureSpeed = op.vel
				b.Transparency = if op.some and i == 2 then curva({ 0, 1 }, { 1, .25 }) elseif op.some and i == #P then curva({ 0, .25 }, { 1, 1 }) else op.transp; b.LightInfluence = 1; b.LightEmission = 0; b.ZOffset = op.z or 0; b.Color = ColorSequence.new(Color3.fromRGB(226, 242, 240)); b.Parent = a; conta.fitas += 1
			end
			ant = t
		end
	end
	local cor = imagem("correnteza")
	if cor ~= "" then for i, s in RIOS.correntes do fitas(("Corrente%02d"):format(i), pontos(s), cor, .30, { larg = 1.24, comp = 44, vel = .22, some = true, transp = curva({ 0, .25 }, { 1, .25 }) }) end end
	local C = pontos(RIOS.corredeira); for i, o in { { 2.3, 0, .5, .9 }, { 1.0, 4, .9, 1.3 }, { .85, -5, 1.3, 1.1 } } do fitas("Corredeira" .. i, C, QUEDA, o[3], { larg = o[1], desvio = o[2], comp = 34, vel = o[4], z = i * .1, transp = curva({ 0, .12 + .12 * i }, { 1, .12 + .12 * i }) }) end
	local aneis = nova(mundo.Agua, "Aneis"); local placa = pele.redemoinho and pele.redemoinho.placa
	if placa then for _, a in pontos(RIOS.aneis) do local p = placa:Clone(); p.Name = "Anel"; p.Size = Vector3.new(a.w, a.w, .05); p.CFrame = CFrame.new(a.p) * CFrame.Angles(-math.pi / 2, 0, 0); p.Anchored = true; p.CanCollide = false; p.CanTouch = false; p.CanQuery = false; p.CastShadow = false; p.Parent = aneis end end

	if gravacao then pcall(function() CHS:FinishRecording(gravacao, Enum.FinishRecordingOperation.Commit) end) end
	print(("Mundo natural: %d de 16 materiais, %d malhas de relevo, %d tapetes de gramado, %d plantas e rochas, %d fitas de agua."):format(conta.materiais, conta.malhas, tem, conta.plantas, conta.fitas))
	for _, a in avisos do warn("Mundo natural: " .. a) end; if next(avisos) == nil then print("Mundo natural: completo. Pode apagar do Workspace os modelos importados que sobraram vazios.") end
	return conta, avisos
end
