-- Cria o mapa novo a partir do mapa da Etapa 01: troca o terreno esculpido, ajusta agua, luz e neblina e guarda os scripts de montagem. O mapa antigo nao e alterado.
-- uso: lune run studio/mapa.luau <pasta com SmoothGrid.bin e PhysicsGrid.bin> <mapa antigo.rbxl> <mapa novo.rbxl>      (rodar em mundo/natureza)
local fs, process, roblox = require("@lune/fs"), require("@lune/process"), require("@lune/roblox"); local Instance, Vector3, CFrame, Color3, Enum = roblox.Instance, roblox.Vector3, roblox.CFrame, roblox.Color3, roblox.Enum
local PASTA, VELHO, SAI = process.args[1], process.args[2], process.args[3]; local rgb = Color3.fromRGB
local jogo = roblox.deserializePlace(fs.readFile(VELHO)) :: any; local W, L, SS = jogo:GetService("Workspace"), jogo:GetService("Lighting"), jogo:GetService("ServerStorage"); local T = W:FindFirstChildOfClass("Terrain")
T.SmoothGrid = fs.readFile(PASTA .. "/SmoothGrid.bin"); T.PhysicsGrid = fs.readFile(PASTA .. "/PhysicsGrid.bin")
T.WaterColor = rgb(38, 116, 128); T.WaterTransparency = .38; T.WaterReflectance = .42; T.WaterWaveSize = .05; T.WaterWaveSpeed = 6
local A = L:FindFirstChildOfClass("Atmosphere"); A.Density = .33; A.Offset = .12; A.Color = rgb(196, 204, 230); A.Decay = rgb(118, 124, 170); A.Haze = 2.1; A.Glare = .2
L.Brightness = 2.9; L.ColorShift_Top = rgb(52, 40, 20); L.OutdoorAmbient = rgb(150, 154, 172); L.Ambient = rgb(128, 130, 144); local B = L:FindFirstChild("SunRays"); if B then B.Intensity = .09 end
local function NS(t) local k = {}; for _, v in t do table.insert(k, roblox.NumberSequenceKeypoint.new(v[1], v[2])) end; return roblox.NumberSequence.new(k) end
-- bruma baixa sobre os lagos: poucas particulas grandes e lentas
local RIOS = fs.readFile("studio/Rios.luau"); local F = Instance.new("Folder"); F.Name = "Bruma"; F.Parent = W.Mundo.Agua; local n = 0
for x, y, z in RIOS:match('aneis = "([^"]+)"'):gmatch("([^,;]+),([^,;]+),([^,;]+),[^,;]+") do
	n += 1; if n % 3 ~= 1 then continue end
	local p = Instance.new("Part") :: any; p.Name = "Bruma"; p.Anchored = true; p.CanCollide = false; p.CanTouch = false; p.CanQuery = false; p.CastShadow = false; p.Transparency = 1; p.Size = Vector3.new(60, 1, 60); p.CFrame = CFrame.new(tonumber(x) :: number, (tonumber(y) :: number) + 5, tonumber(z) :: number); p.Parent = F
	local e = Instance.new("ParticleEmitter") :: any; e.Name = "Nevoa"; e.Texture = "rbxassetid://134594964666930"; e.Rate = .35; e.Lifetime = roblox.NumberRange.new(14, 20); e.Speed = roblox.NumberRange.new(.3, .9); e.SpreadAngle = roblox.Vector2.new(80, 80); e.Rotation = roblox.NumberRange.new(0, 360); e.RotSpeed = roblox.NumberRange.new(-2, 2); e.Size = NS({ { 0, 42 }, { 1, 74 } }); e.Transparency = NS({ { 0, 1 }, { .3, .88 }, { .7, .88 }, { 1, 1 } }); e.Color = roblox.ColorSequence.new(rgb(214, 222, 240)); e.LightInfluence = 1; e.Parent = p
end
for _, f in { "Correntes", "Aneis", "Margens" } do local p = Instance.new("Folder"); p.Name = f; p.Parent = W.Mundo.Agua end; for _, f in { "Relevo" } do local p = Instance.new("Folder"); p.Name = f; p.Parent = W.Mundo end
local N = Instance.new("Folder"); N.Name = "MundoNatural"; N.Parent = SS
local function script_(classe, nome, arq, pai) local s = Instance.new(classe) :: any; s.Name = nome; s.Source = fs.readFile(arq); s.Parent = pai end
for nome, arq in { Montar = "studio/Montar.luau", Malhas = "studio/Malhas.luau", Rios = "studio/Rios.luau", Gramados = "studio/Gramados.luau", Plantas = "studio/Plantas.luau", PrepararNatureza = "../../modelos/biblioteca/preparar.luau" } do script_("ModuleScript", nome, arq, N) end
local SP = jogo:GetService("StarterPlayer"); local S = SP:FindFirstChildOfClass("StarterPlayerScripts"); if not S then S = Instance.new("StarterPlayerScripts"); S.Parent = SP end; script_("LocalScript", "GramadoVivo", "studio/GramadoVivo.client.luau", S); script_("LocalScript", "AguaViva", "studio/AguaViva.client.luau", S)
fs.writeFile(SAI, roblox.serializePlace(jogo))
local d = roblox.deserializePlace(fs.readFile(SAI)) :: any; local w = d:GetService("Workspace"); local t = w:FindFirstChildOfClass("Terrain"); print("terreno igual ao gerado:", t.SmoothGrid == fs.readFile(PASTA .. "/SmoothGrid.bin"), t.PhysicsGrid == fs.readFile(PASTA .. "/PhysicsGrid.bin"), "| reservas:", #d:GetService("ServerStorage").Reservas:GetChildren(), "| cachoeiras e agua:", #w.Mundo.Agua:GetChildren(), "| brumas:", #w.Mundo.Agua.Bruma:GetChildren(), "| scripts:", #d:GetService("ServerStorage").MundoNatural:GetChildren(), "| MB:", #fs.readFile(SAI) // 1e5 / 10)
