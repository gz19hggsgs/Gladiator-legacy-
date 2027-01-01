-- Monta EfeitosCidades.rbxm com o Lune:  lune run efeitos/montar-cidades.luau
-- Cada efeito e uma Part invisivel. Leitura: uma cor e um motivo por efeito, poucas particulas (limite em "Maximo").
local fs, roblox = require("@lune/fs"), require("@lune/roblox")
local Instance, Vector3, Vector2, Color3, NumberRange, NumberSequence, NumberSequenceKeypoint, ColorSequence, Enum = roblox.Instance, roblox.Vector3, roblox.Vector2, roblox.Color3, roblox.NumberRange, roblox.NumberSequence, roblox.NumberSequenceKeypoint, roblox.ColorSequence, roblox.Enum
local PASTA = "efeitos/"
-- bruma e anel: ids ja enviados na etapa do mapa. ponto, gota e fagulha: nativas do Roblox. runa e espirito ficam desligadas ate o PNG de efeitos/texturas ser enviado e o id entrar aqui
local TEX = { bruma = "rbxassetid://134594964666930", anel = "rbxassetid://104212406429704", ponto = "rbxasset://textures/particles/smoke_main.dds", gota = "rbxasset://textures/particles/smoke_main.dds", fagulha = "rbxasset://textures/particles/sparkles_main.dds", runa = "", espirito = "" }
local function seq(...) local t = {}; for _, p in { ... } do table.insert(t, NumberSequenceKeypoint.new(p[1], p[2], p[3] or 0)) end; return NumberSequence.new(t) end
local function cor(h) return Color3.fromHex(h) end
local raiz = Instance.new("Folder"); raiz.Name = "EfeitosCidades"

local function efeito(nome, tam, onde, emissores, luz)
	local p = Instance.new("Part"); p.Name = nome; p.Size = tam; p.Anchored = true; p.CanCollide = false; p.CanTouch = false; p.CanQuery = false; p.CastShadow = false; p.Transparency = 1; p:SetAttribute("UsarEm", onde)
	local maximo = 0
	for n, d in emissores do
		local e = Instance.new("ParticleEmitter"); e.Name = n; e.Texture = TEX[d.tex]; e:SetAttribute("Textura", d.tex); e.Enabled = TEX[d.tex] ~= ""
		e.Rate = d.taxa; e.Lifetime = NumberRange.new(d.vida[1], d.vida[2]); e.Speed = NumberRange.new(d.vel[1], d.vel[2]); e.SpreadAngle = Vector2.new(d.abre or 180, d.abre or 180)
		e.Size = d.tam; e.Transparency = d.transp; e.Color = if d.cor2 then ColorSequence.new(cor(d.cor), cor(d.cor2)) else ColorSequence.new(cor(d.cor)); e.LightEmission = d.brilho or 0; e.LightInfluence = 1 - (d.brilho or 0)
		e.Acceleration = d.acel or Vector3.new(0, 0, 0); e.Drag = d.arrasto or 0; e.Rotation = NumberRange.new(0, d.giro or 0); e.RotSpeed = NumberRange.new(-(d.rot or 0), d.rot or 0); e.EmissionDirection = d.dir or Enum.NormalId.Top
		if d.orient then e.Orientation = d.orient end; if d.caixa ~= false then e.Shape = Enum.ParticleEmitterShape.Box; e.ShapeStyle = Enum.ParticleEmitterShapeStyle.Volume end
		e.WindAffectsDrag = d.vento or false; maximo += d.taxa * d.vida[2]; e.Parent = p
	end
	if luz then local l = Instance.new("PointLight"); l.Name = "Luz"; l.Color = cor(luz.cor); l.Range = luz.alcance; l.Brightness = luz.forca; l.Shadows = false; l.Parent = p end
	p:SetAttribute("Maximo", math.ceil(maximo)); p.Parent = raiz
end
local PISCA = seq({ 0, 1 }, { .2, .15 }, { .5, .7 }, { .75, .2 }, { 1, 1 }); local SUAVE = seq({ 0, 1 }, { .25, .35 }, { .75, .45 }, { 1, 1 }); local V = Vector3.new

-- Uma ideia por lugar: chamine = fumaca mansa; forja = fagulha; Eldoria = po e runa ciano; Ravenwood = espirito lilas que sobe e some.
efeito("FumacaChamine", V(1.2, .4, 1.2), "chamines de Valdora, Silverbrook e Stonehaven", { Fumaca = { tex = "bruma", taxa = 2.2, vida = { 4, 6 }, vel = { 1.6, 2.4 }, abre = 8, tam = seq({ 0, 1.1 }, { .4, 2.6 }, { 1, 4.8 }), transp = seq({ 0, 1 }, { .1, .55 }, { .5, .72 }, { 1, 1 }), cor = "#d9d4dc", cor2 = "#b8b6c6", giro = 360, rot = 14, acel = V(.25, .25, 0), arrasto = .25, vento = true } })
efeito("FumacaDeForja", V(2, .4, 2), "chamines de Ironhold", { Fumaca = { tex = "bruma", taxa = 3, vida = { 4.5, 7 }, vel = { 2.4, 3.6 }, abre = 9, tam = seq({ 0, 1.6 }, { .4, 3.8 }, { 1, 7 }), transp = seq({ 0, 1 }, { .08, .4 }, { .5, .64 }, { 1, 1 }), cor = "#7d7480", cor2 = "#9b94a0", giro = 360, rot = 12, acel = V(.3, .2, 0), arrasto = .25, vento = true }, Brasa = { tex = "ponto", taxa = 2, vida = { 1.4, 2.4 }, vel = { 3, 5 }, abre = 14, tam = seq({ 0, .22 }, { 1, .04 }), transp = seq({ 0, 0 }, { .6, .2 }, { 1, 1 }), cor = "#ffb45e", cor2 = "#ff6a2a", brilho = 1, acel = V(.3, .6, 0), arrasto = .4, vento = true } })
efeito("FumacaLilas", V(1, .3, 1), "respiros de Ravenwood: incenso", { Incenso = { tex = "bruma", taxa = 1.5, vida = { 4, 6 }, vel = { 1, 1.5 }, abre = 5, tam = seq({ 0, .6 }, { .5, 1.8 }, { 1, 3.4 }), transp = seq({ 0, 1 }, { .12, .55 }, { .6, .74 }, { 1, 1 }), cor = "#cdb6ec", cor2 = "#9a86bd", giro = 360, rot = 30, acel = V(.1, .2, .1), arrasto = .2, vento = true } })
efeito("FagulhasDeForja", V(2.4, .6, 2.4), "fornalha, cadinho e forja aberta de Ironhold", { Fagulha = { tex = "fagulha", taxa = 7, vida = { .6, 1.3 }, vel = { 5, 9 }, abre = 32, orient = Enum.ParticleOrientation.VelocityParallel, tam = seq({ 0, .5 }, { 1, .12 }), transp = seq({ 0, 0 }, { .7, .1 }, { 1, 1 }), cor = "#fff0b8", cor2 = "#ff8a35", brilho = 1, acel = V(0, -9, 0), arrasto = .8 }, Brasa = { tex = "ponto", taxa = 5, vida = { 1.2, 2.4 }, vel = { 1.2, 2.6 }, abre = 24, tam = seq({ 0, .18 }, { .5, .22 }, { 1, .03 }), transp = seq({ 0, .2 }, { .7, .3 }, { 1, 1 }), cor = "#ffb45e", cor2 = "#ff5f26", brilho = 1, acel = V(0, 1.4, 0), arrasto = .5 } })
efeito("FogoVivo", V(1.6, .6, 1.6), "fogueira de Stonehaven e braseiros", { Brasa = { tex = "ponto", taxa = 5, vida = { 1, 2.2 }, vel = { 1.6, 3 }, abre = 18, tam = seq({ 0, .2 }, { 1, .03 }), transp = seq({ 0, .1 }, { .7, .3 }, { 1, 1 }), cor = "#ffc46b", cor2 = "#ff6a2a", brilho = 1, acel = V(.2, 1.2, 0), arrasto = .4, vento = true }, Fumaca = { tex = "bruma", taxa = 1.2, vida = { 3, 4.5 }, vel = { 1.6, 2.2 }, abre = 8, tam = seq({ 0, .8 }, { 1, 3.4 }), transp = seq({ 0, 1 }, { .2, .76 }, { .6, .84 }, { 1, 1 }), cor = "#c9c2c8", giro = 360, rot = 16, acel = V(.2, .3, 0), vento = true } })
efeito("PoArcano", V(4, 4, 4), "cristais de Eldoria", { Po = { tex = "ponto", taxa = 3, vida = { 2.5, 4 }, vel = { .1, .35 }, tam = seq({ 0, 0 }, { .5, .18 }, { 1, 0 }), transp = PISCA, cor = "#b8fbf6", cor2 = "#7fe6e0", brilho = 1, acel = V(0, .25, 0), arrasto = .5 }, Runa = { tex = "runa", taxa = .5, vida = { 3, 4.5 }, vel = { .3, .6 }, abre = 20, tam = seq({ 0, .5 }, { .5, .75 }, { 1, .9 }), transp = seq({ 0, 1 }, { .25, .35 }, { .7, .5 }, { 1, 1 }), cor = "#7fe6e0", brilho = 1, acel = V(0, .15, 0) } })
efeito("LuzDeEspirito", V(3, 1.5, 3), "lanternas, santuario e espelho d'agua de Ravenwood", { Espirito = { tex = "espirito", taxa = .5, vida = { 3.5, 5 }, vel = { .6, 1 }, abre = 25, orient = Enum.ParticleOrientation.FacingCameraWorldUp, tam = seq({ 0, .3 }, { .4, .85 }, { 1, .5 }), transp = seq({ 0, 1 }, { .25, .25 }, { .7, .4 }, { 1, 1 }), cor = "#e6d6ff", cor2 = "#b99bff", brilho = 1, acel = V(0, .25, 0), arrasto = .3 }, Brilho = { tex = "ponto", taxa = 2, vida = { 2.5, 4 }, vel = { .15, .5 }, tam = seq({ 0, 0 }, { .5, .17 }, { 1, 0 }), transp = PISCA, cor = "#c9a8ff", brilho = 1, acel = V(0, .3, 0), arrasto = .5 } })
efeito("RespingoDeFonte", V(5, .2, 5), "fontes de Valdora e Silverbrook, na linha da agua", { Gota = { tex = "gota", taxa = 9, vida = { .35, .6 }, vel = { 4, 7 }, abre = 26, orient = Enum.ParticleOrientation.VelocityParallel, tam = seq({ 0, .26 }, { 1, .08 }), transp = seq({ 0, .2 }, { .7, .4 }, { 1, 1 }), cor = "#e6f6f8", acel = V(0, -32, 0) }, Anel = { tex = "anel", taxa = 2, vida = { 1, 1.5 }, vel = { .01, .02 }, abre = 0, orient = Enum.ParticleOrientation.VelocityPerpendicular, tam = seq({ 0, .2 }, { 1, 2.2 }), transp = seq({ 0, .4 }, { 1, 1 }), cor = "#d6f2f2" } })

fs.writeFile(PASTA .. "EfeitosCidades.rbxm", roblox.serializeModel({ raiz }))
-- prova: le de novo e confere tudo
local r = roblox.deserializeModel(fs.readFile(PASTA .. "EfeitosCidades.rbxm"))[1]; local ne, nl, mx, falhas = 0, 0, 0, 0
for _, p in r:GetChildren() do
	local o = raiz:FindFirstChild(p.Name)
	for _, c in p:GetChildren() do
		local d = o:FindFirstChild(c.Name)
		if c.ClassName == "ParticleEmitter" then ne += 1; for _, k in { "Texture", "Rate", "Lifetime", "Speed", "Size", "Transparency", "Color", "LightEmission", "Acceleration", "Drag", "SpreadAngle", "Orientation", "Shape", "ShapeStyle", "Enabled" } do if c[k] ~= d[k] then falhas += 1; print("difere", p.Name, c.Name, k, c[k], d[k]) end end
		else nl += 1 end
	end
	mx = math.max(mx, p:GetAttribute("Maximo")); print(p.Name, "max", p:GetAttribute("Maximo"))
end
print(#r:GetChildren(), "efeitos", ne, "emissores", nl, "luzes; maior contagem de particulas", mx, "; falhas de releitura", falhas)
