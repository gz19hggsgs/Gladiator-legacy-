-- Monta EfeitosNatureza.rbxm com o Lune:  lune run efeitos/montar.luau
-- Cada efeito e uma Part invisivel. Leitura: uma cor e um motivo por efeito, poucas particulas (limite em "Maximo").
local fs, roblox = require("@lune/fs"), require("@lune/roblox")
local Instance, Vector3, Vector2, Color3, NumberRange, NumberSequence, NumberSequenceKeypoint, ColorSequence, Enum = roblox.Instance, roblox.Vector3, roblox.Vector2, roblox.Color3, roblox.NumberRange, roblox.NumberSequence, roblox.NumberSequenceKeypoint, roblox.ColorSequence, roblox.Enum
local PASTA = "efeitos/"
-- ids ja enviados na etapa do mapa; as outras texturas usam uma nativa do Roblox ate o PNG de efeitos/texturas ser enviado
local TEX = { bruma = "rbxassetid://134594964666930", anel = "rbxassetid://104212406429704", ponto = "rbxasset://textures/particles/smoke_main.dds", gota = "rbxasset://textures/particles/smoke_main.dds", folha = "", semente = "" }
local function seq(...) local t = {}; for _, p in { ... } do table.insert(t, NumberSequenceKeypoint.new(p[1], p[2], p[3] or 0)) end; return NumberSequence.new(t) end
local function cor(h) return Color3.fromHex(h) end
local raiz = Instance.new("Folder"); raiz.Name = "EfeitosNatureza"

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

efeito("EsporosCiano", V(3, 2, 3), "SinoLumeB, LanternaDeBrejo, CogumeloLume, CoralEstrela", { Esporos = { tex = "ponto", taxa = 2.5, vida = { 3, 5 }, vel = { .15, .5 }, tam = seq({ 0, .06 }, { .4, .22 }, { 1, .05 }), transp = SUAVE, cor = "#7fe6e0", cor2 = "#4fb7b8", brilho = 1, acel = V(0, .18, 0), arrasto = .6 } }, { cor = "#7fe6e0", alcance = 9, forca = .55 })
efeito("PolenLilas", V(4, 1.5, 4), "FlorLua, TapeteDeEstrelas, CristalLilas", { Polen = { tex = "ponto", taxa = 2, vida = { 3, 5.5 }, vel = { .1, .4 }, tam = seq({ 0, .05 }, { .5, .20 }, { 1, .04 }), transp = SUAVE, cor = "#c3a8ff", cor2 = "#8d79c9", brilho = 1, acel = V(0, .22, 0), arrasto = .6 } }, { cor = "#c3a8ff", alcance = 8, forca = .5 })
efeito("LuzDaLunaria", V(8, 5, 8), "LunariaA e LunariaB, na altura das vagens", { Pingos = { tex = "ponto", taxa = 3, vida = { 3, 4.5 }, vel = { .05, .2 }, tam = seq({ 0, .18 }, { .7, .14 }, { 1, 0 }), transp = seq({ 0, 1 }, { .15, .2 }, { 1, 1 }), cor = "#9ff0ea", brilho = 1, acel = V(0, -.55, 0), arrasto = .4 } }, { cor = "#7fe6e0", alcance = 18, forca = .7 })
efeito("Vagalumes", V(26, 8, 26), "clareiras, margem do lago, Salgueiros; ligar ao anoitecer", { Vagalume = { tex = "ponto", taxa = 2.5, vida = { 4, 7 }, vel = { .6, 1.6 }, tam = seq({ 0, .18 }, { 1, .18 }), transp = PISCA, cor = "#e9f29a", cor2 = "#b9dc7a", brilho = 1, arrasto = .2, acel = V(0, .05, 0) } })
efeito("FolhasDeCobre", V(14, 3, 14), "dentro da copa dos Bordos", { Folhas = { tex = "folha", taxa = 1.2, vida = { 6, 9 }, vel = { .2, .8 }, tam = seq({ 0, .5 }, { 1, .42 }), transp = seq({ 0, 1 }, { .08, 0 }, { .85, 0 }, { 1, 1 }), cor = "#cf9160", cor2 = "#a8673f", giro = 360, rot = 70, acel = V(.25, -1.3, 0), arrasto = .9, vento = true } })
efeito("FolhasDeSalvia", V(16, 3, 16), "copa dos Carvalhos e das Betulas", { Folhas = { tex = "folha", taxa = .7, vida = { 6, 9 }, vel = { .2, .8 }, tam = seq({ 0, .45 }, { 1, .38 }), transp = seq({ 0, 1 }, { .08, 0 }, { .85, 0 }, { 1, 1 }), cor = "#9cb283", cor2 = "#7a9772", giro = 360, rot = 60, acel = V(.25, -1.2, 0), arrasto = .9, vento = true } })
efeito("SementesAoVento", V(24, 3, 24), "RelvaC, RelvaD e campos de flor", { Sementes = { tex = "semente", taxa = 1.5, vida = { 6, 10 }, vel = { .4, 1.2 }, tam = seq({ 0, .3 }, { 1, .34 }), transp = seq({ 0, 1 }, { .15, .25 }, { .8, .3 }, { 1, 1 }), cor = "#f6eedb", giro = 360, rot = 20, acel = V(.35, .12, .1), arrasto = .5, vento = true } })
efeito("BrumaDeMargem", V(40, 1, 40), "beira do lago e vale umido, rente a agua", { Bruma = { tex = "bruma", taxa = 1.2, vida = { 9, 14 }, vel = { .2, .6 }, abre = 90, tam = seq({ 0, 8 }, { 1, 15 }), transp = seq({ 0, 1 }, { .3, .86 }, { .7, .88 }, { 1, 1 }), cor = "#dfe9ea", giro = 360, rot = 3 } })
efeito("GoteiraDeCaverna", V(2.5, .2, 2.5), "ponta das estalactites; a queda cobre uns 18 studs", { Gota = { tex = "gota", taxa = .7, vida = { .95, 1 }, vel = { 0, .01 }, abre = 0, dir = Enum.NormalId.Bottom, orient = Enum.ParticleOrientation.VelocityParallel, tam = seq({ 0, 0 }, { .25, .22 }, { 1, .22 }), transp = seq({ 0, .2 }, { .97, .2 }, { 1, 1 }), cor = "#bfe6ea", acel = V(0, -38, 0) } })
efeito("AnelDeGoteira", V(2.5, .2, 2.5), "chao ou poca logo abaixo da goteira", { Anel = { tex = "anel", taxa = .7, vida = { .8, 1.1 }, vel = { .01, .02 }, abre = 0, orient = Enum.ParticleOrientation.VelocityPerpendicular, tam = seq({ 0, .1 }, { 1, 1.7 }), transp = seq({ 0, .35 }, { 1, 1 }), cor = "#d6f2f2" } })
efeito("PoeiraDeCristal", V(6, 5, 6), "CristalCiano, paredes de cristal", { Poeira = { tex = "ponto", taxa = 2, vida = { 2.5, 4 }, vel = { .05, .2 }, tam = seq({ 0, 0 }, { .5, .13 }, { 1, 0 }), transp = PISCA, cor = "#b8fbf6", brilho = 1 } }, { cor = "#66d3d0", alcance = 12, forca = .7 })
efeito("NevoaDeQueda", V(12, 1, 5), "pe da cachoeira, sobre o AnelDeRespingo", { Nevoa = { tex = "bruma", taxa = 6, vida = { 2.2, 3.8 }, vel = { 2, 5 }, abre = 55, tam = seq({ 0, 3 }, { 1, 9 }), transp = seq({ 0, 1 }, { .2, .72 }, { 1, 1 }), cor = "#eef5f6", acel = V(0, 1.1, 0), arrasto = 1, giro = 360, rot = 12 }, Respingo = { tex = "gota", taxa = 14, vida = { .45, .8 }, vel = { 7, 13 }, abre = 48, orient = Enum.ParticleOrientation.VelocityParallel, tam = seq({ 0, .32 }, { 1, .10 }), transp = seq({ 0, .25 }, { .7, .4 }, { 1, 1 }), cor = "#e6f6f8", acel = V(0, -42, 0) }, Espuma = { tex = "anel", taxa = 4, vida = { 1.8, 2.8 }, vel = { .02, .05 }, abre = 0, orient = Enum.ParticleOrientation.VelocityPerpendicular, tam = seq({ 0, 2 }, { 1, 8 }), transp = seq({ 0, 1 }, { .15, .45 }, { 1, 1 }), cor = "#f2fafa" } })

fs.writeFile(PASTA .. "EfeitosNatureza.rbxm", roblox.serializeModel({ raiz }))
-- prova: le de novo e confere tudo
local r = roblox.deserializeModel(fs.readFile(PASTA .. "EfeitosNatureza.rbxm"))[1]; local ne, nl, mx, falhas = 0, 0, 0, 0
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
