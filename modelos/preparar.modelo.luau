--[[ Biblioteca natural do Gladiator Legacy: rode na barra de comandos DEPOIS de importar os .glb (um ou varios, em qualquer ordem).
Acha cada malha pelo nome, poe no tamanho do jogo, ancora, acerta o pivo no chao (ou no teto), acende o que brilha, cria colisao simples de tronco
e guarda um Model por peca em ServerStorage.Natureza.<categoria>. O que foi importado no Workspace nao e apagado. Pode rodar de novo: so troca a copia guardada. ]]
local PECAS = {
--DADOS--
}
local SS = game:GetService("ServerStorage")
local function pasta(pai, nome) local p = pai:FindFirstChild(nome) if not p then p = Instance.new("Folder") p.Name = nome p.Parent = pai end return p end
local function v3(t) return Vector3.new(t[1], t[2], t[3]) end
local function limpo(n) return (n:gsub("%.%d+$", ""):gsub("_[Nn]ode$", ""):gsub("_[Mm]esh$", "")) end
local raiz, achadas, feitas = pasta(SS, "Natureza"), {}, 0
for _, p in workspace:GetDescendants() do
	if p:IsA("MeshPart") then local n = if PECAS[p.Name] then p.Name else limpo(p.Name); if not PECAS[n] and p.Parent then n = limpo(p.Parent.Name) end; if PECAS[n] and not achadas[n] then achadas[n] = p end end
end
for nome, d in PECAS do
	local origem = achadas[nome]
	if d.neon or not origem then continue end
	local cat = pasta(raiz, d.c); local velho = cat:FindFirstChild(nome); if velho then velho:Destroy() end
	local m = Instance.new("Model"); m.Name = nome; m:SetAttribute("Familia", d.f); m:SetAttribute("Colisao", d.k)
	for _, n in { nome, nome .. "Luz" } do
		local q, o = PECAS[n], achadas[n]; if not q or not o then continue end
		local p = o:Clone(); p.Name = n; p.Size = v3(q.t) * q.e; p.Anchored = true; p.PivotOffset = CFrame.new(v3(q.o) * q.e); p.CFrame = CFrame.new(-v3(q.o) * q.e)
		p.CanCollide = q.k == "solida"; p.CanTouch = false; p.CanQuery = q.k ~= "nenhuma"; p.CastShadow = not q.neon and q.t[2] * q.e > 2.5
		if q.neon then for _, s in p:GetChildren() do if s:IsA("SurfaceAppearance") then s:Destroy() end end; p.Material = Enum.Material.Neon; local c = Color3.fromHex(q.neon); p.Color = Color3.new(c.R * .62, c.G * .62, c.B * .62) end
		p.Parent = m; if n == nome then m.PrimaryPart = p end
		if q.col then
			local r, h = q.col[3] * q.e, q.col[4] * q.e; local c = Instance.new("Part"); c.Name = "Colisao"; c.Shape = Enum.PartType.Cylinder; c.Size = Vector3.new(h, r * 2, r * 2); c.Transparency = 1; c.Anchored = true; c.CanTouch = false; c.CastShadow = false
			c.CFrame = CFrame.new((q.col[1] - q.o[1]) * q.e, h / 2, (q.col[2] - q.o[3]) * q.e) * CFrame.Angles(0, 0, math.rad(90)); c.Parent = m
		end
	end
	m.Parent = cat; feitas += 1
end
local faltam = {}; for n, d in PECAS do if not d.neon and not achadas[n] then table.insert(faltam, n) end end
print(("Natureza: %d pecas prontas em ServerStorage.Natureza; %d ainda nao importadas."):format(feitas, #faltam)); if #faltam > 0 then table.sort(faltam); print("Faltam: " .. table.concat(faltam, ", ")) end
return feitas
