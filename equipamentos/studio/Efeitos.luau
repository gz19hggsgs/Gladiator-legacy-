--!nocheck
-- Efeitos de repouso dos equipamentos: leves, um motivo por arma. Nada aqui da dano nem depende de combate.
-- RECEITA = como a particula se comporta. ITEM = onde ela sai (nome do encaixe Efeito<Ponto>), com que cor e quantas por segundo.
-- Cada camada tem uma funcao: a principal conta a historia da arma; a luz so existe onde o modelo ja tem uma parte acesa.
local V, V2, N, K, S = Vector3.new, Vector2.new, NumberRange.new, NumberSequenceKeypoint.new, NumberSequence.new
local function seq(...) local t = {}; for _, p in { ... } do table.insert(t, K(p[1], p[2], p[3] or 0)) end; return S(t) end
local E = {}
-- perto = studs que a particula e desenhada a frente do lugar dela, para nao sumir dentro da malha
-- orient e giro: particula de desenho (petala, pena, papel) gira; gota e fagulha seguem a velocidade
E.RECEITAS = {
	Brasa = { perto = .2, tex = "fagulha", vida = { .9, 1.7 }, vel = { .8, 1.7 }, abre = 28, tam = seq({ 0, .18 }, { .3, .36 }, { 1, .04 }), transp = seq({ 0, .1 }, { .7, .25 }, { 1, 1 }), brilho = 1, acel = V(0, 1.6, 0), arrasto = .8, segue = true },
	Poeira = { perto = .35, tex = "ponto", vida = { 1.6, 2.8 }, vel = { .35, .9 }, abre = 180, tam = seq({ 0, .05 }, { .4, .25 }, { 1, 0 }), transp = seq({ 0, 1 }, { .25, .2 }, { .75, .35 }, { 1, 1 }), brilho = .9, acel = V(0, .22, 0), arrasto = .6 },
	Estrela = { perto = .6, tex = "estrela", vida = { .7, 1.1 }, vel = { 0, .02 }, abre = 180, tam = seq({ 0, 0 }, { .5, .88, .21 }, { 1, 0 }), transp = seq({ 0, .2 }, { .5, 0 }, { 1, .6 }), brilho = 1, rot = 25, preso = true },
	Alma = { tex = "espirito", vida = { 2, 3 }, vel = { .25, .5 }, abre = 22, tam = seq({ 0, .14 }, { .3, .65 }, { 1, .32 }), transp = seq({ 0, 1 }, { .25, .35 }, { .7, .5 }, { 1, 1 }), brilho = .7, acel = V(0, .25, 0), arrasto = .4, balanca = 14 },
	Petala = { perto = .35, tex = "petala", vida = { 2.2, 3.4 }, vel = { .5, 1.1 }, abre = 180, tam = seq({ 0, .32 }, { 1, .26 }), transp = seq({ 0, 1 }, { .12, 0 }, { .8, .05 }, { 1, 1 }), brilho = 0, acel = V(.12, -.75, .05), arrasto = 1.2, giro = 360, rot = 95 },
	Pena = { perto = .35, tex = "pena", vida = { 2.6, 3.8 }, vel = { .45, .9 }, abre = 180, tam = seq({ 0, .45 }, { 1, .38 }), transp = seq({ 0, 1 }, { .1, .05 }, { .8, .1 }, { 1, 1 }), brilho = 0, acel = V(0, -.55, 0), arrasto = 1.5, giro = 360, rot = 60, balanca = 20 },
	Papel = { perto = .35, tex = "papel", vida = { 2.2, 3.2 }, vel = { .5, 1.1 }, abre = 180, tam = seq({ 0, 0 }, { .15, .32 }, { 1, .25 }), transp = seq({ 0, .1 }, { .8, .1 }, { 1, 1 }), brilho = 0, acel = V(0, .18, 0), arrasto = .9, giro = 360, rot = 130 },
	Folha = { perto = .3, tex = "folha", vida = { 2, 3 }, vel = { .5, 1 }, abre = 180, tam = seq({ 0, .08 }, { .3, .32 }, { 1, .11 }), transp = seq({ 0, 1 }, { .15, .1 }, { .8, .2 }, { 1, 1 }), brilho = .35, acel = V(0, .28, 0), arrasto = .9, giro = 360, rot = 80 },
	Raio = { perto = .5, tex = "raio", vida = { .08, .16 }, vel = { 0, .05 }, abre = 180, tam = seq({ 0, 1.05, .3 }, { 1, .83 }), transp = seq({ 0, 0 }, { .5, .35 }, { 1, 1 }), brilho = 1, giro = 360, preso = true, pisca = true },
	Gota = { perto = .1, tex = "gota", vida = { .7, .8 }, vel = { 0, .01 }, abre = 0, tam = seq({ 0, .03 }, { .3, .26 }, { 1, .22 }), transp = seq({ 0, .05 }, { .9, .1 }, { 1, 1 }), brilho = .35, acel = V(0, -9, 0), segue = true },
	Bruma = { tex = "bruma", vida = { 1.8, 2.8 }, vel = { .15, .45 }, abre = 16, tam = seq({ 0, .18 }, { 1, 1.27 }), transp = seq({ 0, 1 }, { .25, .72 }, { 1, 1 }), brilho = .1, acel = V(0, .12, 0), arrasto = .5, giro = 360, rot = 14 },
	Runa = { tex = "runa", vida = { 1.5, 2.2 }, vel = { .15, .35 }, abre = 40, tam = seq({ 0, .07 }, { .3, .45 }, { 1, .22 }), transp = seq({ 0, 1 }, { .25, .1 }, { .7, .2 }, { 1, 1 }), brilho = .9, acel = V(0, .3, 0), arrasto = .4 },
	Anel = { perto = .4, tex = "anel", vida = { .8, 1 }, vel = { .01, .02 }, abre = 0, tam = seq({ 0, .07 }, { 1, 1.62 }), transp = seq({ 0, .35 }, { .6, .6 }, { 1, 1 }), brilho = .6, preso = true },
}
-- camadas = { { ponto, receita, cor, cor2, por segundo } }; luz = { ponto, cor, alcance, forca }; rastro = { cor do fio, cor do fim }; gira = graus por segundo da peca solta
E.ITENS = {
	KopeshSol = { camadas = { { "Sol", "Poeira", "#ffdc7a", "#ffb03a", 4.2 } }, rastro = { "#ffe08a", "#e07a2c" } },
	LaminaPrimeiro = { camadas = { { "Veia", "Runa", "#8ff4ff", "#6fd0ff", 1.9 } }, luz = { "Veia", "#6fe9f5", 9, .7 }, rastro = { "#b8fbff", "#4aa8e0" } },
	MandibulaLeviata = { camadas = { { "Isca", "Poeira", "#9dffe8", "#3fb8a8", 4.2 } }, luz = { "Isca", "#7dffe0", 9, .8 }, rastro = { "#c9fff2", "#2e8f8f" } },
	KatanaLunar = { camadas = { { "Luar", "Estrela", "#e4f6ff", "#b9c8ff", 1.2 } }, luz = { "Luar", "#c9eeff", 7, .5 }, rastro = { "#f0fbff", "#9aa8ff" } },
	KatanaOni = { camadas = { { "Brasa", "Brasa", "#ffb050", "#ff4a2c", 5.1 }, { "Boca", "Bruma", "#4a2a38", "#241826", 1.2 } }, luz = { "Brasa", "#ff7a3c", 7, .6 }, rastro = { "#ffc070", "#c02a2a" } },
	AsasFenix = { camadas = { { "Brasas", "Brasa", "#ffd070", "#ff6a2c", 4.1 } }, rastro = { "#ffe29a", "#ff5a2c" } },
	IrmasJade = { rastro = { "#d8ffe6", "#3fa878" } },
	GladioRecruta = { rastro = { "#f2f6ff", "#9aa6c0" } },
	MachadoCrescente = { camadas = { { "Fresta", "Poeira", "#dff4ff", "#9fc8ff", 3.4 } }, luz = { "Fresta", "#bfe9ff", 7, .55 }, rastro = { "#eefaff", "#7fa6e0" } },
	MachadoRaiz = { camadas = { { "Broto", "Petala", "#d9b8ff", "#b38ae8", 1.1 } }, luz = { "Runa", "#9dffa0", 7, .5 }, rastro = { "#d4ffd0", "#5aa868" } },
	MachadinhasCorvo = { camadas = { { "Pena", "Pena", "#5d5478", "#3a3450", .9 } }, rastro = { "#d5ccff", "#5a4a90" } },
	LabrisMinotauro = { rastro = { "#ffe3b0", "#b06a34" } },
	PresaSerpente = { camadas = { { "Veneno", "Gota", "#c8ff5a", "#8ae04a", 1 } }, luz = { "Veneno", "#b6ff4a", 5, .45 }, rastro = { "#e2ff9a", "#5aa03a" } },
	EspinhoRosa = { camadas = { { "Petalas", "Petala", "#e0506a", "#b3203c", 1.5 } }, rastro = { "#ffe0e6", "#c03a58" } },
	FoiceBarqueiro = { camadas = { { "Alma", "Alma", "#a9ffe4", "#5fd0c0", 1.4 } }, luz = { "Alma", "#8fffe0", 9, .8 }, rastro = { "#ccfff0", "#3a8f88" } },
	FoiceLouva = { camadas = { { "Polen", "Poeira", "#ffd6ec", "#ff9ecb", 3.4 } }, rastro = { "#ffe6f4", "#d86aa8" } },
	LancaTempestade = { camadas = { { "Raio", "Raio", "#dff6ff", "#7fd6ff", 1.9 }, { "Nuvem", "Gota", "#bfeaff", "#8fd0ff", 1.4 } }, luz = { "Raio", "#8fe0ff", 8, .6 }, rastro = { "#eafaff", "#4a90e0" } },
	LancaBambu = { camadas = { { "Perola", "Estrela", "#fff2c0", "#ffd27a", 1 } }, rastro = { "#fff0c0", "#d84a3a" } },
	AlabardaReal = { camadas = { { "Rubi", "Estrela", "#ffc0cc", "#ff7a94", .8 } }, rastro = { "#f2f6ff", "#4a6ac0" } },
	AlabardaObsidiana = { camadas = { { "Sol", "Poeira", "#ffd58a", "#ff9a3c", 3.4 } }, rastro = { "#e0ccff", "#5a3aa0" } },
	MarteloColosso = { camadas = { { "Brasa", "Brasa", "#ffc060", "#ff5a2c", 6 } }, luz = { "Brasa", "#ff8a3c", 9, .7 }, rastro = { "#ffd6a0", "#7a6a90" } },
	MarteloTaiko = { camadas = { { "Raio", "Raio", "#fff6c0", "#ffe06a", 1.7 } }, luz = { "Raio", "#ffe58a", 8, .6 }, rastro = { "#fff3b8", "#d0503a" } },
	EstrelaAlva = { camadas = { { "Estrela", "Estrela", "#fff6d0", "#ffe08a", 1.7 } }, luz = { "Estrela", "#fff0b8", 11, .9 }, rastro = { "#fffbe0", "#8a90d8" } },
	ClavaCiclope = { rastro = { "#eadcc0", "#8a6a4a" } },
	ArcoEspiritual = { camadas = { { "Cristal", "Folha", "#d9c0ff", "#9fd8c8", 2 } }, luz = { "Corda", "#d3b8ff", 8, .5 } },
	ArcoTsuru = { camadas = { { "Papel", "Papel", "#fff6e8", "#e0483c", 1.4 } } },
	BestaAna = { camadas = { { "Boca", "Bruma", "#8a8296", "#565064", 1 } }, luz = { "Boca", "#ff9a4a", 5, .4 } },
	BestaEscorpiao = { camadas = { { "Ferrao", "Gota", "#ffc86a", "#e08a2c", .8 } }, luz = { "Ferrao", "#ffb45a", 5, .45 } },
	CajadoAstrolabio = { camadas = { { "Estrela", "Poeira", "#fff3c0", "#a9c8ff", 3.4 }, { "Estrela", "Estrela", "#fff8dc", "#ffe08a", .8 } }, luz = { "Estrela", "#ffe9a8", 12, .9 }, gira = { Aneis = 14 } },
	CajadoDragonete = { camadas = { { "Ovo", "Bruma", "#f2ece0", "#c8d8d0", .7 } }, luz = { "Ovo", "#7dffc8", 9, .7 } },
	GrimorioDevorador = { camadas = { { "Boca", "Runa", "#ff9ac8", "#b07aff", 1.9 } }, luz = { "Boca", "#ff6fae", 7, .6 } },
	LivroMundos = { camadas = { { "Lua", "Estrela", "#fff3b0", "#ffe07a", 1.4 }, { "Pagina", "Poeira", "#fff4d8", "#9fd8e0", 2.5 } }, luz = { "Lua", "#ffeaa0", 8, .6 } },
	PunhosVulcao = { camadas = { { "Cratera", "Brasa", "#ffb850", "#ff4a24", 4.1 }, { "Cratera", "Bruma", "#6a6078", "#3c3648", .7 } }, luz = { "Cratera", "#ff8a3c", 7, .6 } },
	GarrasMorcego = { camadas = { { "Garra", "Anel", "#c9a8ff", "#8a5ae0", .6 } }, rastro = { "#e6d4ff", "#7a4ad0" } },
	GarrasTigre = { rastro = { "#ffffff", "#8fd8b8" } },
	PatasNemeia = { rastro = { "#fff0c8", "#d08a3a" } },
	VinhaCarnivora = { camadas = { { "Nectar", "Gota", "#ffc8e6", "#ff8ac0", .7 } }, luz = { "Nectar", "#ff9ad0", 6, .45 } },
	EspinhaWyrm = { camadas = { { "Alma", "Bruma", "#c8f6ff", "#7fd0f0", 1.2 } }, luz = { "Alma", "#6fe0ff", 7, .6 } },
	EscudoDraconico = { luz = { "Olho", "#ffd75a", 6, .45 } },
	KabutoOni = { camadas = { { "Sopro", "Bruma", "#f0e8ee", "#b8a8b8", .8 } } },
}
-- cria os emissores dentro dos encaixes de um modelo pronto. devolve quantas camadas criou e os pontos que nao achou
function E.aplicar(modelo, id, imagens)
	local d = E.ITENS[id]; if not d then return 0, {} end; imagens = imagens or {}
	local function pontos(nome) local r = {}; for _, a in modelo:GetDescendants() do if a:IsA("Attachment") and a.Name == "Efeito" .. nome then table.insert(r, a) end end; return r end
	local feitas, faltam, maximo = 0, {}, 0
	for i, c in d.camadas or {} do
		local q = E.RECEITAS[c[2]]; local onde = pontos(c[1]); if #onde == 0 then table.insert(faltam, c[1]) end
		for _, a in onde do
			local e = Instance.new("ParticleEmitter"); e.Name = c[2]; e:SetAttribute("Textura", q.tex); e:SetAttribute("Taxa", c[5]); e:SetAttribute("Pisca", q.pisca == true); local id_ = imagens[q.tex]; if id_ and id_ ~= "" then e.Texture = id_ end
			e.Color = ColorSequence.new(Color3.fromHex(c[3]), Color3.fromHex(c[4])); e.Rate = c[5]; e.Lifetime = N(q.vida[1], q.vida[2]); e.Speed = N(q.vel[1], q.vel[2]); e.SpreadAngle = V2(q.abre, q.abre); e.Size = q.tam; e.Transparency = q.transp; e.LightEmission = q.brilho; e.LightInfluence = 1 - q.brilho
			e.Acceleration = q.acel or V(0, 0, 0); e.Drag = q.arrasto or 0; e.Rotation = N(-(q.balanca or 0), q.giro or q.balanca or 0); e.RotSpeed = N(-(q.rot or 0), q.rot or 0); e.LockedToPart = q.preso == true; e.ZOffset = q.perto or 0; e.EmissionDirection = Enum.NormalId.Top
			if q.segue then e.Orientation = Enum.ParticleOrientation.VelocityParallel end; e.Parent = a; feitas += 1; maximo += c[5] * q.vida[2]
		end
	end
	if d.luz then local onde = pontos(d.luz[1]); if #onde == 0 then table.insert(faltam, d.luz[1]) end; for _, a in onde do local l = Instance.new("PointLight"); l.Name = "Luz"; l.Color = Color3.fromHex(d.luz[2]); l.Range = d.luz[3]; l.Brightness = d.luz[4]; l.Shadows = false; l.Parent = a; feitas += 1 end end
	if d.rastro then                       -- pronto e desligado: quem for fazer o combate liga no comeco do golpe e desliga no fim
		for _, b in modelo:GetDescendants() do if b:IsA("Attachment") and b.Name == "RastroBase" then local p = b.Parent:FindFirstChild("RastroPonta") or modelo:FindFirstChild("RastroPonta", true); if p then local t = Instance.new("Trail"); t.Name = "Rastro"; t:SetAttribute("Textura", "rastro"); t.Attachment0 = p; t.Attachment1 = b; t.Enabled = false; t.Lifetime = .22; t.MinLength = .05; t.LightEmission = .55; t.LightInfluence = .45; t.FaceCamera = false
			t.Color = ColorSequence.new(Color3.fromHex(d.rastro[1]), Color3.fromHex(d.rastro[2])); t.Transparency = seq({ 0, .15 }, { .5, .5 }, { 1, 1 }); t.WidthScale = seq({ 0, 1 }, { 1, .35 }); t.TextureMode = Enum.TextureMode.Stretch; if imagens.rastro and imagens.rastro ~= "" then t.Texture = imagens.rastro end; t.Parent = b.Parent; feitas += 1 end end end
	end
	for g, v in d.gira or {} do for _, j in modelo:GetDescendants() do if j:IsA("Motor6D") and j.Name:sub(-#g) == g then j:SetAttribute("Gira", v) end end end
	modelo:SetAttribute("ParticulasMax", math.ceil(maximo)); return feitas, faltam
end
return E
