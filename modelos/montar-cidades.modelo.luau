--[[ Cidades do Gladiator Legacy: rode na barra de comandos do Studio DEPOIS de importar os .glb (um ou varios, em qualquer ordem).
Guarda em ServerStorage.Cidades.<Cidade>: a pasta Pecas (um Model por peca, pivo no chao, frente para -Z) e a pasta Casas (construcoes ja montadas).
Nao coloca nada no mapa e nao apaga o que foi importado. Pode rodar de novo: so troca as copias guardadas.
Se ServerStorage.EfeitosCidades existir (efeitos/EfeitosCidades.rbxm), chamine, forja e fonte ja saem com o efeito. ]]
local PECAS = {
--DADOS--
}
local CASAS = { -- peca, x, y, z, giro (studs; x direita, y fundo, z altura, frente para -y)
--MONTAGENS--
}
local SS = game:GetService("ServerStorage")
local function pasta(pai, nome) local p = pai:FindFirstChild(nome) if not p then p = Instance.new("Folder") p.Name = nome p.Parent = pai end return p end
local function v3(t) return Vector3.new(t[1], t[2], t[3]) end
local function vira(t) return Vector3.new(-t[1], t[2], -t[3]) end -- do eixo do .glb (frente +Z) para o do Roblox (frente -Z)
local function limpo(n) return (n:gsub("%.%d+$", ""):gsub("_[Nn]ode$", ""):gsub("_[Mm]esh$", "")) end
local raiz, achadas, porFamilia = pasta(SS, "Cidades"), {}, {}
for _, p in workspace:GetDescendants() do
	if p:IsA("MeshPart") then
		local n = if PECAS[p.Name] then p.Name else limpo(p.Name)
		if not PECAS[n] and p.Parent then n = limpo(p.Parent.Name) end
		if PECAS[n] and not achadas[n] then achadas[n] = p; local f = PECAS[n].f; porFamilia[f] = porFamilia[f] or {}; table.insert(porFamilia[f], n) end
	end
end
-- O Studio pode entregar a malha virada. Descobre o quarto de volta comparando a direcao entre duas pecas do mesmo arquivo com a direcao original.
local quartos, avisos = {}, {}
for f, nomes in porFamilia do
	local a, b, longe = nil, nil, 0
	for _, n in nomes do local d = (v3(PECAS[n].m) - v3(PECAS[nomes[1]].m)).Magnitude; if d > longe then a, b, longe = nomes[1], n, d end end
	quartos[f] = 2
	if a and (achadas[b].CFrame.Position - achadas[a].CFrame.Position).Magnitude > .01 then
		local l = achadas[a].CFrame:VectorToObjectSpace(achadas[b].CFrame.Position - achadas[a].CFrame.Position); local g = v3(PECAS[b].m) - v3(PECAS[a].m)
		quartos[f] = math.round((math.atan2(l.X, l.Z) - math.atan2(g.X, g.Z)) / (math.pi / 2)) % 4
	else table.insert(avisos, f .. ": importe o arquivo inteiro para eu conferir a frente") end
end
local efeitos, semColisao, feitas = SS:FindFirstChild("EfeitosCidades"), 0, 0
local function invisivel(nome, tam, cf, m) local c = Instance.new("Part"); c.Name = nome; c.Size = tam; c.CFrame = cf; c.Transparency = 1; c.Anchored = true; c.CanTouch = false; c.CastShadow = false; c.Parent = m; return c end
local prontas = {}
for nome, d in PECAS do
	local origem = achadas[nome]
	if d.neon or not origem then continue end
	local lugar = pasta(pasta(raiz, d.c), "Pecas"); local velho = lugar:FindFirstChild(nome); if velho then velho:Destroy() end
	local m = Instance.new("Model"); m.Name = nome; m:SetAttribute("Familia", d.f); m:SetAttribute("Colisao", d.k)
	for _, n in { nome, nome .. "Luz" } do
		local q, o = PECAS[n], achadas[n]; if not q or not o then continue end
		local volta = quartos[q.f]; local p = o:Clone(); p.Name = n; p.Anchored = true
		p.Size = if volta % 2 == 0 then v3(q.t) else Vector3.new(q.t[3], q.t[2], q.t[1])
		-- o = pivo visto do centro da caixa; a luz usa o pivo da peca principal
		local centro = if n == nome then -v3(d.o) else v3(q.m) - v3(d.m) - v3(d.o)
		local giro = CFrame.Angles(0, math.pi - volta * math.pi / 2, 0)
		p.CFrame = CFrame.new(vira({ centro.X, centro.Y, centro.Z })) * giro; p.PivotOffset = p.CFrame:Inverse()
		p.CanCollide = q.k == "caixa" or q.k == "casco" or q.k == "precisa"; p.CanTouch = false; p.CanQuery = not q.neon; p.CastShadow = not q.neon and q.t[2] > 2
		if p.CanCollide then
			local certo = pcall(function() p.CollisionFidelity = if q.k == "caixa" then Enum.CollisionFidelity.Box elseif q.k == "casco" then Enum.CollisionFidelity.Hull else Enum.CollisionFidelity.PreciseConvexDecomposition end)
			if not certo then semColisao += 1 end
		end
		if q.neon then
			for _, s in p:GetChildren() do if s:IsA("SurfaceAppearance") then s:Destroy() end end
			p.Material = Enum.Material.Neon; local c = Color3.fromHex(q.neon); p.Color = Color3.new(c.R * .62, c.G * .62, c.B * .62)
			if d.luz then local a = Instance.new("Attachment"); a.Name = "Foco"; a.CFrame = p.CFrame:Inverse() * CFrame.new(vira(d.luz)); a.Parent = p; local l = Instance.new("PointLight"); l.Color = c; l.Range = 18; l.Brightness = .9; l.Shadows = false; l.Parent = a end
		end
		p.Parent = m; if n == nome then m.PrimaryPart = p end
	end
	if d.k == "poste" then local h = math.min(d.t[2], 9); invisivel("Colisao", Vector3.new(1.4, h, 1.4), CFrame.new(0, h / 2, 0), m) end
	if d.ef then
		m:SetAttribute("Efeito", d.ef[1]); local e = efeitos and efeitos:FindFirstChild(d.ef[1])
		if e then local c = e:Clone(); c.CFrame = CFrame.new(vira(d.ef[2])); c.Parent = m end
	end
	m.Parent = lugar; prontas[nome] = m; feitas += 1
end
local montadas, incompletas = 0, {}
for nome, lista in CASAS do
	local falta = false; for _, i in lista do if not prontas[i[1]] then falta = true end end
	if falta then table.insert(incompletas, nome) continue end
	local lugar = pasta(pasta(raiz, PECAS[lista[1][1]].c), "Casas"); local velho = lugar:FindFirstChild(nome); if velho then velho:Destroy() end
	local m = Instance.new("Model"); m.Name = nome; m.ModelStreamingMode = Enum.ModelStreamingMode.Atomic
	for _, i in lista do
		local c = prontas[i[1]]:Clone(); local lugarDaPeca = CFrame.new(-i[2], i[4], i[3]) * CFrame.Angles(0, math.rad(i[5]), 0)
		for _, p in c:GetDescendants() do if p:IsA("BasePart") then p.CFrame = lugarDaPeca * p.CFrame end end
		if not m.PrimaryPart then m.PrimaryPart = c.PrimaryPart end; c.Parent = m
	end
	m.Parent = lugar; montadas += 1
end
print(("Cidades: %d pecas e %d construcoes prontas em ServerStorage.Cidades."):format(feitas, montadas))
if semColisao > 0 then print(semColisao .. " pecas ficaram com a colisao que o Studio criou: o script nao teve permissao para trocar.") end
if #incompletas > 0 then table.sort(incompletas); print("Construcoes sem todas as pecas importadas: " .. table.concat(incompletas, ", ")) end
for _, a in avisos do print("Aviso: " .. a) end
return { pecas = feitas, casas = montadas, incompletas = #incompletas, avisos = #avisos }
