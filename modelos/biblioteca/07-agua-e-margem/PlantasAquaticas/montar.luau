--[[ PlantasAquaticas: rode uma vez no Studio (barra de comando ou execute_luau) depois de importar. Ele acha o modelo pelo nome; se você mudou o nome, selecione antes.
Mede como cada peça chegou, vira a frente para o lado certo (-Z), corrige tamanho e posição, define os pivôs, liga o brilho e ancora.
Pode rodar de novo sem estragar nada: o modelo fica onde você pôs e virado para onde você virou. Gerado pela forja (luisgroblox).
Os comentários são em bloco de propósito: assim o script funciona mesmo se a barra de comando juntar tudo em uma linha. ]]

local AssetService = game:GetService("AssetService")
local Selection = game:GetService("Selection")

--[[ Se depois de rodar o modelo ainda olhar para o lado errado, troque nil por 90, 180 ou 270 e rode de novo. ]]
local GIRO_MANUAL: number? = nil

type Peca = {
	tamanho: Vector3, --[[ em studs ]]
	centro: Vector3, --[[ meio da peça, contado a partir da base do modelo ]]
	massa: Vector3, --[[ para que lado a peça "pesa", contado a partir do meio dela ]]
	pinta: Vector3, --[[ para que lado a pintura muda: separa a frente das costas quando a forma é igual ]]
	pivo: Vector3,
	neon: Color3?, --[[ cor acesa, escurecida de propósito: o Neon do Roblox clareia muito ]]
	forca: number?, --[[ peça com desenho aceso: força do mapa de brilho que veio no arquivo ]]
	reserva: number?, --[[ a mesma força, para quando o arquivo chega sem o mapa ]]
	gira: { CFrame }?, --[[ outras posições da peça: tampa aberta, porta aberta ]]
}

local PECAS: { [string]: Peca } = {
	["AlgaFita"] = { tamanho = Vector3.new(1.934, 5.725, 1.394), centro = Vector3.new(-2.678, 3.192, -0.156), massa = Vector3.new(0.057, -0.453, -0.075), pinta = Vector3.new(-0.0192, 0.0853, -0.0451), pivo = Vector3.new(-2.655, 0.450, -0.193) },
	["AlgaPluma"] = { tamanho = Vector3.new(2.372, 3.351, 1.878), centro = Vector3.new(-7.259, 2.013, -0.346), massa = Vector3.new(0.049, -0.409, 0.097), pinta = Vector3.new(-0.0012, 0.0122, 0.0364), pivo = Vector3.new(-7.155, 0.450, -0.193) },
	["IrisDeMargem"] = { tamanho = Vector3.new(4.982, 4.582, 1.366), centro = Vector3.new(-11.688, 2.507, -0.515), massa = Vector3.new(-0.006, -0.563, 0.329), pinta = Vector3.new(-0.0823, 0.1313, -0.0137), pivo = Vector3.new(-11.655, 0.450, -0.193) },
	["Junco"] = { tamanho = Vector3.new(2.108, 3.675, 2.250), centro = Vector3.new(1.518, 2.160, -0.303), massa = Vector3.new(0.327, -0.588, 0.108), pinta = Vector3.new(0.0168, -0.0131, -0.0287), pivo = Vector3.new(1.845, 0.450, -0.193) },
	["Ninfeia"] = { tamanho = Vector3.new(4.024, 0.585, 3.819), centro = Vector3.new(11.780, 0.672, -0.083), massa = Vector3.new(0.091, -0.153, -0.104), pinta = Vector3.new(0.1302, 0.0047, -0.0039), pivo = Vector3.new(11.845, 0.450, -0.193) },
	["PedrasDeMargem"] = { tamanho = Vector3.new(7.852, 1.785, 4.624), centro = Vector3.new(-18.485, 0.892, 0.021), massa = Vector3.new(0.280, -0.337, 0.015), pinta = Vector3.new(-0.2016, -0.0208, -0.0184), pivo = Vector3.new(-18.155, 0.450, -0.193) },
	["Taboa"] = { tamanho = Vector3.new(3.243, 6.700, 3.001), centro = Vector3.new(6.516, 3.668, 0.065), massa = Vector3.new(-0.158, -1.266, -0.240), pinta = Vector3.new(0.0208, 0.0747, -0.0086), pivo = Vector3.new(6.345, 0.450, -0.193) },
	["VitoriaRegia"] = { tamanho = Vector3.new(7.021, 0.648, 5.888), centro = Vector3.new(18.900, 0.704, 0.000), massa = Vector3.new(-0.023, -0.191, -0.079), pinta = Vector3.new(0.0104, 0.0068, -0.0135), pivo = Vector3.new(18.845, 0.450, -0.193) },
}

--[[ O importador às vezes muda o nome: Tampa vira Tampa_Node, Tampa_mesh ou Tampa.001. Vale o nome mais comprido que combina. ]]
local function pecaDe(item: Instance?): string?
	local texto = item and item.Name or ""
	local achado: string? = nil
	for nome in PECAS do
		local combina = texto:sub(1, #nome) == nome and not texto:sub(#nome + 1):match("^%a")
		if combina and (not achado or #nome > #achado) then
			achado = nome
		end
	end
	return achado
end

--[[ Liga cada malha à peça da lista: primeiro pelo nome dela, depois pelo nome do Model em volta. ]]
local function ligar(raiz: Instance)
	local achadas: { [string]: MeshPart } = {}
	local ligada: { [Instance]: boolean } = {}
	local quantas = 0
	local itens = raiz:GetDescendants()
	table.insert(itens, raiz)
	for _, peloPai in { false, true } do
		for _, item in itens do
			if item:IsA("MeshPart") and not ligada[item] then
				local nome = pecaDe(peloPai and item.Parent or item)
				if nome and not achadas[nome] then
					achadas[nome] = item
					ligada[item] = true
					quantas += 1
				end
			end
		end
	end
	return achadas, quantas, ligada, itens
end

--[[ Parte do que está selecionado e sobe enquanto o Model de fora tiver mais peças da lista: tanto faz clicar no modelo ou em uma peça. ]]
local function acharModelo(alvos: { Instance }): (Instance?, number)
	local melhor: Instance? = nil
	local mais = 0
	for _, alvo in alvos do
		local item: Instance? = alvo
		while item and item ~= workspace and (item:IsA("Model") or item:IsA("BasePart")) do
			local _, quantas = ligar(item)
			if quantas > mais then
				melhor = item
				mais = quantas
			end
			item = item.Parent
		end
	end
	--[[ Modelo de uma peça só: clicou na malha ou no Model de dentro? O modelo inteiro é o Model de fora. ]]
	while mais == 1 and melhor and pecaDe(melhor) and not melhor:GetAttribute("Montado") do
		local fora = melhor.Parent
		local blocos = 0
		for _, item in fora and fora:GetDescendants() or {} do
			if item:IsA("BasePart") then
				blocos += 1
			end
		end
		if blocos ~= 1 or fora == workspace or not fora:IsA("Model") then
			break
		end
		melhor = fora
	end
	return melhor, mais
end

--[[ O importador não deixa o modelo selecionado, então ele também é procurado pelo nome no Workspace: primeiro o que acabou de chegar. ]]
local function peloNome(): { Instance }
	local novos, prontos = {}, {}
	for _, item in workspace:GetChildren() do
		if item.Name == "modelo" or item.Name:sub(1, #"PlantasAquaticas") == "PlantasAquaticas" then
			table.insert(item:GetAttribute("Montado") and prontos or novos, 1, item)
		end
	end
	return table.move(prontos, 1, #prontos, #novos + 1, novos)
end

--[[ Para que lado a malha pesa e para que lado a pintura muda, em studs. Só funciona com malha que é sua; sem permissão devolve nil e o resto segue. ]]
local function medidas(parte: MeshPart): (Vector3?, Vector3?)
	local ok, malha = pcall(function(): EditableMesh?
		return AssetService:CreateEditableMeshAsync(parte.MeshContent)
	end)
	if not ok or not malha then
		return nil, nil
	end
	local soma, area = Vector3.zero, 0
	local junto, tom = Vector3.zero, 0
	local menor, maior = Vector3.one * math.huge, Vector3.one * -math.huge
	for _, face in malha:GetFaces() do
		local v = malha:GetFaceVertices(face)
		local a, b, c = malha:GetPosition(v[1]), malha:GetPosition(v[2]), malha:GetPosition(v[3])
		local s = (b - a):Cross(c - a).Magnitude
		local t = 0
		for _, canto in malha:GetFaceUVs(face) do
			local uv = malha:GetUV(canto)
			t += uv and (uv.X + uv.Y * 0.6) / 3 * s or 0
		end
		soma += (a + b + c) / 3 * s
		area += s
		junto += (a + b + c) / 3 * t
		tom += t
		menor, maior = menor:Min(a):Min(b):Min(c), maior:Max(a):Max(b):Max(c)
	end
	malha:Destroy()
	if area == 0 then
		return nil, nil
	end
	local escala = parte.Size / parte.MeshSize
	return (soma / area - (menor + maior) / 2) * escala, (junto - soma * (tom / area)) / area * escala
end

--[[ O que está selecionado pode ser outra coisa. Vale quem tem mais peças da lista. No empate vale a seleção, a não ser que ela já tenha
passado por aqui e exista um modelo novo esperando. ]]
local modelo, quantas = acharModelo(Selection:Get())
local achado, mais = acharModelo(peloNome())
if achado and (mais > quantas or (mais == quantas and modelo:GetAttribute("Montado") and not achado:GetAttribute("Montado"))) then
	modelo, quantas = achado, mais
end
assert(modelo, "Não achei as peças de PlantasAquaticas. Selecione o modelo que você acabou de importar e rode de novo.")
local partes, _, ligada, itens = ligar(modelo)
local todas, estranhas = 0, {}
for _ in PECAS do
	todas += 1
end
for _, item in itens do
	if item:IsA("MeshPart") and not ligada[item] then
		table.insert(estranhas, item)
	end
end
--[[ Outro modelo com uma peça de mesmo nome (Olhos, Luz): melhor parar do que estragar o que não é nosso. ]]
assert(quantas == todas or #estranhas == 0, ("%s não parece ser PlantasAquaticas: achei só %d de %d peças. Selecione o modelo certo e rode de novo."):format(modelo.Name, quantas, todas))
for _, item in estranhas do
	warn("Peça fora da lista, deixei como estava: " .. item:GetFullName())
end

--[[ Modelo novo é medido no mundo. Modelo que já passou por aqui é medido a partir de onde ele está, para não sair do lugar. ]]
local maior: MeshPart
for _, parte in partes do
	if not maior or parte.Size.Magnitude > maior.Size.Magnitude then
		maior = parte
	end
end
local antes: CFrame? = modelo:GetAttribute("Montado")
local quadro = antes and maior.CFrame * antes or CFrame.identity
local function aqui(parte: MeshPart): CFrame
	return quadro:ToObjectSpace(parte.CFrame)
end

--[[ 1. Provas: onde cada coisa está e onde deveria estar. ]]
type Prova = { chegou: Vector3, certo: Vector3, peso: number }
local provas: { Prova }, pinturas: { Prova } = {}, {}
local centroChegou, centroCerto, total = Vector3.zero, Vector3.zero, 0
local lado, ladoCerto = 0, 0
for nome, parte in partes do
	centroChegou += aqui(parte).Position
	centroCerto += PECAS[nome].centro
	total += 1
	lado = math.max(lado, parte.Size.Magnitude)
	ladoCerto = math.max(ladoCerto, PECAS[nome].tamanho.Magnitude)
end
centroChegou /= total
centroCerto /= total
local escala = ladoCerto / lado
for nome, parte in partes do
	local certo = PECAS[nome]
	table.insert(provas, { chegou = (aqui(parte).Position - centroChegou) * escala, certo = certo.centro - centroCerto, peso = 1 })
	local massa, pinta = medidas(parte)
	if massa and pinta then
		table.insert(provas, { chegou = aqui(parte):VectorToWorldSpace(massa) * escala, certo = certo.massa, peso = 4 })
		table.insert(pinturas, { chegou = aqui(parte):VectorToWorldSpace(pinta) * escala, certo = certo.pinta, peso = 1 })
	end
end

--[[ 2. O modelo pode chegar em qualquer ângulo. Desfaz esse ângulo, testa as 24 posições de um dado e fica com a que acerta a forma. Se a forma
é igual dos dois lados, vale a que acerta a pintura. Se nem ela decidir, vale a que menos mexe: o Studio já entrega a frente em -Z. ]]
local DADO: { CFrame } = {}
for _, deitado in
	{
		CFrame.identity,
		CFrame.Angles(math.pi / 2, 0, 0),
		CFrame.Angles(-math.pi / 2, 0, 0),
		CFrame.Angles(math.pi, 0, 0),
		CFrame.Angles(0, 0, math.pi / 2),
		CFrame.Angles(0, 0, -math.pi / 2),
	}
do
	for volta = 0, 3 do
		table.insert(DADO, CFrame.Angles(0, volta * math.pi / 2, 0) * deitado)
	end
end

--[[ A posição de dado mais perto deste giro: tira o resto de ângulo, inclusive de uma tampa que ficou aberta. ]]
local function reto(giro: CFrame): CFrame
	local melhor, nota = DADO[1], -math.huge
	for _, d in DADO do
		local n = d.XVector:Dot(giro.XVector) + d.YVector:Dot(giro.YVector) + d.ZVector:Dot(giro.ZVector)
		if n > nota then
			melhor, nota = d, n
		end
	end
	return melhor
end

local function longe(giro: CFrame, lista: { Prova }): number
	local e = 0
	for _, p in lista do
		local d = giro:VectorToWorldSpace(p.chegou) - p.certo
		e += d:Dot(d) * p.peso
	end
	return e
end

local function forma(giro: CFrame): number
	local e = longe(giro, provas)
	for nome, parte in partes do
		local t = reto(giro * aqui(parte).Rotation):VectorToWorldSpace(parte.Size * escala)
		local d = Vector3.new(math.abs(t.X), math.abs(t.Y), math.abs(t.Z)) - PECAS[nome].tamanho
		e += d:Dot(d) * 0.25
	end
	return e
end

type Teste = { giro: CFrame, erro: number, mexe: number }
local function ficam(testes: { Teste }, nota: (CFrame) -> number, folga: number): { Teste }
	local menor = math.huge
	for _, teste in testes do
		teste.erro = nota(teste.giro)
		menor = math.min(menor, teste.erro)
	end
	local bons = {}
	for _, teste in testes do
		if teste.erro <= menor + folga then
			table.insert(bons, teste)
		end
	end
	return bons
end

local desfaz = aqui(maior).Rotation:Inverse()
local testes: { Teste } = {}
for _, d in DADO do
	local _, mexe = (d * desfaz):ToAxisAngle()
	table.insert(testes, { giro = d * desfaz, erro = 0, mexe = math.abs(mexe) })
end
testes = ficam(testes, forma, (ladoCerto * 0.02) ^ 2)
testes = ficam(testes, function(giro)
	return longe(giro, pinturas)
end, (ladoCerto * 0.002) ^ 2)
local servem = #testes
testes = ficam(testes, function(giro)
	local _, mexe = giro:ToAxisAngle()
	return math.abs(mexe)
end, 0)
local melhor, mexeu = testes[1].giro, testes[1].mexe
if GIRO_MANUAL then
	melhor = CFrame.Angles(0, math.rad(GIRO_MANUAL), 0) * melhor
end

--[[ Desenho aceso (veio de lava, cristal, janela) brilha pelo mapa e continua pintado; cor chapada vira Neon. ]]
local function acender(parte: MeshPart, certo: Peca)
	local feito = pcall(function()
		local pele = parte:FindFirstChildOfClass("SurfaceAppearance")
		if certo.forca and pele and pele.EmissiveMaskContent.SourceType ~= Enum.ContentSourceType.None then
			pele.EmissiveStrength = certo.forca
			return
		end
		assert(certo.reserva)
		if not pele then
			pele = Instance.new("SurfaceAppearance")
			pele.ColorMapContent = parte.TextureContent
			pele.Parent = parte
		end
		pele.EmissiveMaskContent = pele.ColorMapContent
		pele.EmissiveStrength = certo.reserva
	end)
	local cor = certo.neon
	if feito or not cor then
		return
	end
	for _, filho in parte:GetChildren() do
		if filho:IsA("SurfaceAppearance") then
			filho:Destroy()
		end
	end
	parte.TextureID = ""
	parte.Material = Enum.Material.Neon
	parte.Color = cor
end

--[[ 3. Põe cada peça no lugar. ]]
local function caixa(pontos: { Vector3 }): (Vector3, Vector3)
	local menor, topo = Vector3.one * math.huge, Vector3.one * -math.huge
	for _, p in pontos do
		menor, topo = menor:Min(p), topo:Max(p)
	end
	return menor, topo
end
local cantos, cantosCerto = {}, {}
for nome, parte in partes do
	for _, x in { -0.5, 0.5 } do
		for _, y in { -0.5, 0.5 } do
			for _, z in { -0.5, 0.5 } do
				local canto = Vector3.new(x, y, z)
				table.insert(cantos, aqui(parte):PointToWorldSpace(parte.Size * canto))
				table.insert(cantosCerto, PECAS[nome].centro + PECAS[nome].tamanho * canto)
			end
		end
	end
end
local a, b = caixa(cantos)
local c, d = caixa(cantosCerto)
local base = antes and quadro or CFrame.new((a.X + b.X - c.X - d.X) / 2, a.Y - c.Y, (a.Z + b.Z - c.Z - d.Z) / 2)
for nome, certo in PECAS do
	local parte = partes[nome]
	if not parte then
		warn("Faltou a peça " .. nome .. ". Confira se 'Merge Meshes' (Mesclar malhas) ficou desligado na importação.")
		continue
	end
	local giro = reto(melhor * aqui(parte).Rotation)
	local t = giro:VectorToObjectSpace(certo.tamanho)
	parte.Name = nome
	parte.Size = Vector3.new(math.abs(t.X), math.abs(t.Y), math.abs(t.Z))
	parte.CFrame = base * CFrame.new(certo.centro) * giro
	parte.PivotOffset = parte.CFrame:ToObjectSpace(base * CFrame.new(certo.pivo))
	parte.Anchored = true
	pcall(function()
		parte.CollisionFidelity = Enum.CollisionFidelity.Hull
	end)
	if certo.neon or certo.forca then
		acender(parte, certo)
	end
	for i, volta in certo.gira or {} do
		parte:SetAttribute("Gira" .. i, volta)
		print(("%s: para girar no jogo, guarde parada = peca:GetPivot() e use peca:PivotTo(parada * peca:GetAttribute('Gira%d'))"):format(nome, i))
	end
end

if modelo.Name == "modelo" then
	modelo.Name = "PlantasAquaticas"
end
if modelo:IsA("Model") then
	modelo.WorldPivot = base
end
modelo:SetAttribute("Montado", maior.CFrame:ToObjectSpace(base))
Selection:Set({ modelo })
for _, item in peloNome() do
	local _, n = ligar(item)
	if n == todas and not item:GetAttribute("Montado") then
		warn("Ainda há outro PlantasAquaticas que não passou pelo script. Rode de novo para arrumar ele também.")
		break
	end
end
local final = d - c
local frente = "a frente já estava certa"
if servem > 1 and not GIRO_MANUAL then
	frente = "não deu para conferir a frente: se ele estiver de costas, troque GIRO_MANUAL para 180 e rode de novo"
elseif mexeu > 0.01 or GIRO_MANUAL then
	frente = "virei a frente para o lado certo"
end
print(("PlantasAquaticas pronto: %.1f x %.1f x %.1f studs; %s"):format(final.X, final.Y, final.Z, frente))
