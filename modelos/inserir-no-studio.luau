-- Cole na barra de comandos do Roblox Studio, com a conta dona dos modelos. Traz os 3 modelos ja enviados para ServerStorage.Modelos.
-- Ainda nao testado no Studio. Se falhar, importe os .glb de modelos/saida pelo botao Importar.
local SS, IS = game:GetService("ServerStorage"), game:GetService("InsertService")
local pasta = SS:FindFirstChild("Modelos") or Instance.new("Folder"); pasta.Name = "Modelos"; pasta.Parent = SS
for nome, id in { ArvoreAncia = 118248858339530, RochaLavanda = 110562950557950, SinoLume = 103845815881478 } do
	if pasta:FindFirstChild(nome) then continue end
	local ok, r = pcall(IS.LoadAsset, IS, id)
	if not ok then warn(nome, r) continue end
	r.Name = nome; r.Parent = pasta
	for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
	print(nome, "pronto")
end
