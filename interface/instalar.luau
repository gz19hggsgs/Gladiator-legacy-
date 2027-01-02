--!nocheck
-- Instala a interface e liga as imagens. Na barra de comandos do Studio:   require(game.ServerStorage.InterfaceInstalar:Clone())()
-- 1) Se houver um pacote (GladiatorInterface.rbxm) no lugar, move cada parte para o servico certo, trocando a versao antiga.
-- 2) Procura as placas UI_... importadas de InterfaceImagens.glb, guarda o ID de cada imagem na interface e apaga as placas.
local FOLHAS = { "molduras", "pedra", "pergaminho", "arsenal", "reliquias", "espiritos", "categorias", "mapa", "logo", "couro", "realeza", "arsenal2", "arsenal3", "arsenal4" }
local function servico(nome) if nome == "StarterPlayerScripts" then return game:GetService("StarterPlayer"):FindFirstChildOfClass("StarterPlayerScripts") end; return game:GetService(nome) end
local function imagem(p)      -- o importador guarda a imagem na malha ou em um SurfaceAppearance
	local function le(f) local ok, v = pcall(f); return if ok and v ~= nil then tostring(v) else "" end; local s = p:FindFirstChildOfClass("SurfaceAppearance"); local id = ""
	if s then id = le(function() return s.ColorMapContent.Uri end); if id == "" then id = le(function() return s.ColorMap end) end end
	if id == "" and p:IsA("MeshPart") then id = le(function() return p.TextureID end) end; return id
end
local function placas()
	local achadas = {}; for _, pai in { workspace, game:GetService("ServerStorage"), game:GetService("ReplicatedStorage") } do for _, p in pai:GetDescendants() do local n = p:IsA("BasePart") and (p.Name:match("^UI_(%l+%d*)") or (p.Parent and p.Parent.Name:match("^UI_(%l+%d*)"))); if n then local id = imagem(p); if id ~= "" then achadas[n] = { id = id, p = p } end end end end; return achadas
end
return function(opcoes)
	opcoes = opcoes or {}; local RS, SS = game:GetService("ReplicatedStorage"), game:GetService("ServerStorage"); local pacote = SS:FindFirstChild("GladiatorInterface_Pacote") or workspace:FindFirstChild("GladiatorInterface_Pacote") or RS:FindFirstChild("GladiatorInterface_Pacote")
	if pacote then
		local antes = {}; local velha = RS:FindFirstChild("GladiatorInterface"); local m = velha and velha:FindFirstChild("Imagens"); if m then antes = m:GetAttributes() end
		for _, pasta in pacote:GetChildren() do if pasta:IsA("Folder") then local destino = servico(pasta.Name); for _, o in pasta:GetChildren() do local v = destino:FindFirstChild(o.Name); if v then v:Destroy() end; o.Parent = destino end end end
		for k, v in antes do RS.GladiatorInterface.Imagens:SetAttribute(k, v) end; pacote:Destroy(); print("Interface instalada.")
	end
	local raiz = RS:FindFirstChild("GladiatorInterface"); if not raiz then warn("Não achei ReplicatedStorage.GladiatorInterface. Insira GladiatorInterface.rbxm em ServerStorage e rode de novo."); return 0 end
	local modulo, achadas, ligadas, faltam = raiz.Imagens, placas(), 0, {}
	for _, n in FOLHAS do local a = achadas[n]; if a then modulo:SetAttribute(n, a.id) end; if (modulo:GetAttribute(n) or "") ~= "" then ligadas += 1 else table.insert(faltam, n) end end
	if not opcoes.manter then for _, a in achadas do local p = a.p; local pai = p.Parent; p:Destroy(); while pai and pai ~= workspace and pai:IsA("Model") and not pai:FindFirstChildWhichIsA("BasePart", true) do local acima = pai.Parent; pai:Destroy(); pai = acima end end end
	print(`Imagens ligadas: {ligadas} de {#FOLHAS}.` .. if #faltam > 0 then " Faltam: " .. table.concat(faltam, ", ") .. ". A interface funciona mesmo assim, com o nome escrito." else " Salve o lugar."); return ligadas
end
