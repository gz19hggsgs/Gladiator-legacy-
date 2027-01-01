-- Junta terreno, cores, luz, agua, cachoeiras e areas reservadas num arquivo .rbxl para o Roblox Studio.
-- uso: lune run montar.luau <pasta com SmoothGrid.bin e PhysicsGrid.bin> <mundo.json> <saida.rbxl>
local fs, serde, process, roblox = require("@lune/fs"), require("@lune/serde"), require("@lune/process"), require("@lune/roblox")
local Instance, Vector3, CFrame, Color3, Enum = roblox.Instance, roblox.Vector3, roblox.CFrame, roblox.Color3, roblox.Enum
local ColorSequence, NumberSequence, NSK, NumberRange, Vector2 = roblox.ColorSequence, roblox.NumberSequence, roblox.NumberSequenceKeypoint.new, roblox.NumberRange, roblox.Vector2
local PASTA, MUNDO, SAI = process.args[1], serde.decode("json", fs.readFile(process.args[2])), process.args[3]
local jogo = Instance.new("DataModel") :: any
local W, L, SS = jogo:GetService("Workspace"), jogo:GetService("Lighting"), jogo:GetService("ServerStorage")
local falhas = {}
local function poe(i, t) for k, v in t do local ok, e = pcall(function() i[k] = v end); if not ok then table.insert(falhas, i.ClassName .. "." .. k .. ": " .. tostring(e):sub(1, 90)) end end; return i end
local function novo(classe, nome, pai, t) local i = Instance.new(classe) :: any; i.Name = nome; poe(i, t or {}); i.Parent = pai; return i end
local rgb = Color3.fromRGB

-- terreno
local T = novo("Terrain", "Terrain", W, { Anchored = true, Locked = true, SmoothGrid = fs.readFile(PASTA .. "/SmoothGrid.bin"), PhysicsGrid = fs.readFile(PASTA .. "/PhysicsGrid.bin"),
	WaterColor = rgb(44, 98, 104), WaterReflectance = .3, WaterTransparency = .5, WaterWaveSize = .07, WaterWaveSpeed = 7, Decoration = true, GrassLength = .45 })
for m, c in { Grass = rgb(104, 128, 72), LeafyGrass = rgb(92, 108, 62), Ground = rgb(116, 96, 74), Mud = rgb(84, 74, 60), Rock = rgb(124, 120, 134), Basalt = rgb(98, 95, 110),
	Sand = rgb(186, 172, 136), Snow = rgb(74, 88, 58), Limestone = rgb(188, 186, 196), Sandstone = rgb(134, 130, 134) } do
	local ok, e = pcall(function() T:SetMaterialColor((Enum.Material :: any)[m], c) end); if not ok then table.insert(falhas, m .. " " .. tostring(e)) end
end
novo("Clouds", "Clouds", T, { Cover = .56, Density = .42, Enabled = true })
poe(W, { StreamingEnabled = true })

-- luz e atmosfera
poe(L, { ClockTime = 9.4, TimeOfDay = "09:24:00", GeographicLatitude = 32, Brightness = 2.7, ExposureCompensation = .12, Ambient = rgb(138, 139, 144), OutdoorAmbient = rgb(158, 160, 164), ColorShift_Top = rgb(44, 34, 18),
	EnvironmentDiffuseScale = 1, EnvironmentSpecularScale = .35, ShadowSoftness = .35, GlobalShadows = true, Technology = Enum.Technology.Future })
novo("Atmosphere", "Atmosphere", L, { Density = .3, Offset = .18, Color = rgb(196, 208, 214), Decay = rgb(126, 140, 164), Glare = .15, Haze = 1.5 })
novo("BloomEffect", "Bloom", L, { Intensity = .22, Size = 22, Threshold = 1.5 }); novo("SunRaysEffect", "SunRays", L, { Intensity = .07, Spread = .75 })
novo("ColorCorrectionEffect", "Cor", L, { Saturation = -.03, Contrast = .06, Brightness = .01, TintColor = rgb(255, 250, 243) })

-- areas reservadas: so marcadores, nada aparece no mapa
local R = novo("Folder", "Reservas", SS)
for nome, r in MUNDO.reservas do
	local v = novo("CFrameValue", nome, R, { Value = CFrame.new(r.x, r.y, r.z) }); v:SetAttribute("Raio", r.raio)
	v:SetAttribute("Tipo", if nome == "Arena" then "Arena" elseif nome:find("^Masmorra") then "Masmorra" else "Cidade")
end
novo("Folder", "Modelos", SS)

-- cachoeiras: tres fitas de agua (Beam), nevoa e espuma
local mundo = novo("Folder", "Mundo", W); local agua = novo("Folder", "Agua", mundo); for _, n in { "Vegetacao", "Rochas", "Cavernas" } do novo("Folder", n, mundo) end
local TEX = { queda = "rbxassetid://71119597292642", espuma = "rbxassetid://104212406429704", nevoa = "rbxassetid://134594964666930" }
local function NS(t) local k = {}; for _, v in t do table.insert(k, NSK(v[1], v[2])) end; return NumberSequence.new(k) end
for i, q in MUNDO.quedas do
	local topo, base, larg, dir = Vector3.new(q.lx, q.topo, q.lz), Vector3.new(q.x, q.base, q.z), q.meia, Vector3.new(q.dir[1], 0, q.dir[2]).Unit
	local H = topo.Y - base.Y; local m = novo("Model", string.format("Cachoeira%02d", i), agua); m:SetAttribute("Rio", q.rio)
	local cf = CFrame.lookAt(topo:Lerp(base, .5), topo:Lerp(base, .5) + dir); local lado = cf.RightVector
	local p = novo("Part", "Ancora", m, { Anchored = true, CanCollide = false, CanTouch = false, CanQuery = false, CastShadow = false, Transparency = 1, Size = Vector3.new(larg * 2, H, 4), CFrame = cf }); m.PrimaryPart = p
	local function ponto(nome, pos, tang) return novo("Attachment", nome, p, { CFrame = cf:ToObjectSpace(CFrame.fromMatrix(pos, tang, lado:Cross(tang), lado)) }) end
	for c = 1, 3 do
		local off, av = lado * ({ 0, larg * .18, -larg * .34 })[c], ({ 0, 1.6, .9 })[c]; local w = larg * ({ 2.3, 1.5, .8 })[c]
		novo("Beam", "Queda" .. c, p, { Attachment0 = ponto("Topo" .. c, topo + Vector3.new(0, .5, 0) - dir * 3 + off, dir),
			Attachment1 = ponto("Base" .. c, base + dir * (3 + H * .06 + av * 1.6) - Vector3.new(0, 1, 0) + off, Vector3.new(0, -1, 0)), FaceCamera = false, Segments = 12,
			CurveSize0 = 5 + H * .07 + av, CurveSize1 = H * .45, Width0 = w, Width1 = w * 1.18, Texture = TEX.queda, TextureMode = Enum.TextureMode.Wrap, TextureLength = ({ 46, 34, 27 })[c], TextureSpeed = ({ .85, 1.15, 1.3 })[c],
			Transparency = NS({ { 0, .55 }, { .08, ({ .05, .35, .3 })[c] }, { .85, ({ .1, .4, .35 })[c] }, { 1, .8 } }), Color = ColorSequence.new(rgb(226, 240, 240), rgb(250, 253, 253)), LightEmission = .12, LightInfluence = 1, ZOffset = c * .1, Enabled = true })
	end
	local pe = novo("Attachment", "Pe", p, { CFrame = cf:ToObjectSpace(CFrame.new(base + dir * (3 + H * .06) + Vector3.new(0, 1, 0))) })
	novo("ParticleEmitter", "Nevoa", pe, { Texture = TEX.nevoa, Rate = math.clamp(H * .12, 3, 12), Lifetime = NumberRange.new(2.4, 4.2), Speed = NumberRange.new(2, 5), SpreadAngle = Vector2.new(70, 70), Acceleration = Vector3.new(0, 1.2, 0), Drag = 1,
		Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-12, 12), Size = NS({ { 0, larg * .5 }, { 1, larg * 1.5 + H * .08 } }), Transparency = NS({ { 0, 1 }, { .2, .72 }, { 1, 1 } }), Color = ColorSequence.new(rgb(238, 245, 246)), LightInfluence = 1, Enabled = true })
	novo("ParticleEmitter", "Espuma", pe, { Texture = TEX.espuma, Rate = 5, Lifetime = NumberRange.new(2.5, 3.5), Speed = NumberRange.new(.02, .05), SpreadAngle = Vector2.new(0, 0), Orientation = Enum.ParticleOrientation.VelocityPerpendicular,
		Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-12, 12), Size = NS({ { 0, larg * .9 }, { 1, larg * 2.2 } }), Transparency = NS({ { 0, 1 }, { .15, .35 }, { 1, 1 } }), Color = ColorSequence.new(rgb(238, 245, 246)), LightInfluence = 1, Enabled = true })
end
fs.writeFile(SAI, roblox.serializePlace(jogo))

-- confere relendo o arquivo pronto
local d = roblox.deserializePlace(fs.readFile(SAI)) :: any; local w = d:GetService("Workspace"); local t = w:FindFirstChildOfClass("Terrain"); local n = {}
for _, i in d:GetDescendants() do n[i.ClassName] = (n[i.ClassName] or 0) + 1 end
print("terreno igual:", t.SmoothGrid == fs.readFile(PASTA .. "/SmoothGrid.bin"), t.PhysicsGrid == fs.readFile(PASTA .. "/PhysicsGrid.bin"))
print("relva:", t:GetMaterialColor(Enum.Material.Grass), "| agua:", t.WaterColor, "| streaming:", w.StreamingEnabled, "| hora:", d:GetService("Lighting").ClockTime)
print("reservas:", #d:GetService("ServerStorage").Reservas:GetChildren(), "| cachoeiras:", #w.Mundo.Agua:GetChildren(), "| fitas:", n.Beam, "| particulas:", n.ParticleEmitter)
local b = w.Mundo.Agua.Cachoeira01.Ancora.Queda1; print("fita ligada a:", b.Attachment0 and b.Attachment0.Name, b.Attachment1 and b.Attachment1.Name, b.Texture)
print("falhas:", #falhas); for _, f in falhas do print("  " .. f) end
