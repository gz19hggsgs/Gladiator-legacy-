-- Simula o Studio: "importa" todas as malhas giradas e fora de escala, roda Montar e confere posicao, textura, colisao e quantidade.
-- uso (em mundo/natureza): lune run studio/testar.luau <giro em graus> [sem]      sem = esquece de importar parte dos arquivos
local fs, luau, task, process, roblox = require("@lune/fs"), require("@lune/luau"), require("@lune/task"), require("@lune/process"), require("@lune/roblox")
local GIRO, FALTA = math.rad(tonumber(process.args[1]) or 0), process.args[2] == "sem"; local Instance, Vector3, CFrame = roblox.Instance, roblox.Vector3, roblox.CFrame
local jogo = roblox.deserializePlace(fs.readFile("../../mapas/gladiator-legacy-etapa-01-natural.rbxl")) :: any; local W = jogo:GetService("Workspace"); local N = jogo:GetService("ServerStorage").MundoNatural; local trocados, avisos = {}, {}
roblox.implementMethod("Instance", "WaitForChild", function(i, n) return i:FindFirstChild(n) end)
roblox.implementMethod("BasePart", "PivotTo", function(p, cf) p.CFrame = cf * p.PivotOffset:Inverse() end)
roblox.implementMethod("Model", "ScaleTo", function(m, e) for _, p in m:GetChildren() do if p:IsA("BasePart") then p.Size *= e; p.CFrame = CFrame.new(p.CFrame.Position * e) * p.CFrame.Rotation; if p:IsA("MeshPart") then p.PivotOffset = CFrame.new(p.PivotOffset.Position * e) end end end end)
roblox.implementMethod("Model", "PivotTo", function(m, cf) local a = m.PrimaryPart; local de = (a.CFrame * a.PivotOffset):Inverse(); for _, p in m:GetChildren() do if p:IsA("BasePart") then p.CFrame = cf * de * p.CFrame end end end)
roblox.implementMethod("MaterialService", "SetBaseMaterialOverride", function(_, m, n) trocados[m.Name] = n end)
local cache = {}
local amb = { game = jogo, workspace = W, Instance = Instance, Vector3 = Vector3, CFrame = CFrame, Color3 = roblox.Color3, Enum = roblox.Enum, NumberSequence = roblox.NumberSequence, NumberSequenceKeypoint = roblox.NumberSequenceKeypoint, ColorSequence = roblox.ColorSequence, task = task, warn = function(...) table.insert(avisos, (...)) end,
	Random = { new = function() return { NextNumber = function() return math.random() end } end } }
amb.require = function(m) if cache[m] == nil then cache[m] = luau.load(m.Source, { debugName = m.Name, environment = amb })() or true end; return cache[m] end
local function importa(nome, pos, tam, pai, sa) local p = Instance.new("MeshPart") :: any; p.Name = nome; p.Size = tam * .5; p.CFrame = CFrame.Angles(0, GIRO, 0) * CFrame.new(pos * .5) + Vector3.new(300, 40, -120); if sa then local s = Instance.new("SurfaceAppearance") :: any; s.ColorMap = "rbxassetid://" .. sa; s.NormalMap = "rbxassetid://9" .. sa; s.Parent = p end; p.Parent = pai; return p end
for _, m in N:GetChildren() do local f = `studio/{m.Name}.luau`; if fs.isFile(f) then m.Source = fs.readFile(f) end end
local MAL, pai = amb.require(N.Malhas), Instance.new("Model"); pai.Name = "importado"; pai.Parent = W; local esperado, n = {}, 0
for nome, d in MAL do if not (FALTA and d[1] == "paredoes-sul-leste") then importa(nome, Vector3.new(table.unpack(d[3])), Vector3.new(table.unpack(d[4])), pai); esperado[nome] = d; n += 1 end end
for i, k in { "relva", "folhas", "musgo", "terra", "lama", "rocha", "penhasco", "estrato", "pico", "areia", "seixo", "margem", "franja", "espuma", "correnteza", "redemoinho" } do importa("Mat_" .. k, Vector3.new(i, 0, 0), Vector3.new(1, 1, .05), pai, 1000 + i) end
for nome, d in amb.require(N.Gramados) do importa(nome, Vector3.zero, Vector3.new(table.unpack(d.t)), pai, 77) end
local pecas = 0; for nome, t in fs.readFile("../../modelos/biblioteca/preparar.luau"):gmatch("\n\t(%w+) = { f = [^\n]-t = {([^}]+)}") do if not (FALTA and nome:find("^Pinheiro")) then local v = t:split(","); importa(nome, Vector3.zero, Vector3.new(tonumber(v[1]), tonumber(v[2]), tonumber(v[3])), pai, 88); pecas += 1 end end
local rodar = amb.require(N.Montar); local c = rodar(); local erros = {}; local function ruim(s) if #erros < 12 then table.insert(erros, s) end end
-- posicao e tamanho de cada malha
local pior, sem = 0, 0; local achou = {}; for _, p in W.Mundo:GetDescendants() do if p:IsA("MeshPart") and esperado[p.Name] then achou[p.Name] = p end end
for nome, d in esperado do
	local p = achou[nome]; if not p then ruim("malha perdida " .. nome); continue end; pior = math.max(pior, (p.CFrame.Position - Vector3.new(table.unpack(d[3]))).Magnitude, (p.Size - Vector3.new(table.unpack(d[4]))).Magnitude)
	if not p:FindFirstChildOfClass("SurfaceAppearance") then sem += 1 end; local v = p.CFrame.Rotation * Vector3.new(1, 0, 0); if (v - Vector3.new(1, 0, 0)).Magnitude > .01 then ruim("malha girada " .. nome) end; if p.CanCollide then ruim("malha com colisao " .. nome) end
end
if pior > .02 then ruim("posicao errada em ate " .. pior) end; if sem > 0 then ruim(sem .. " malhas sem textura") end
-- plantas: dentro do mapa e fora das reservas
local fora, dentro = 0, 0; local R = jogo:GetService("ServerStorage").Reservas:GetChildren()
for _, f in { "Vegetacao", "Rochas", "Cavernas" } do for _, q in W.Mundo[f]:GetChildren() do for _, m in q:GetChildren() do local p = if m:IsA("Model") then m.PrimaryPart else m; local v = (p.CFrame * p.PivotOffset).Position; if math.abs(v.X) > 2048 or math.abs(v.Z) > 2048 then fora += 1 end; for _, r in R do if Vector3.new(v.X - r.Value.X, 0, v.Z - r.Value.Z).Magnitude < r:GetAttribute("Raio") then dentro += 1 end end end end end
if fora + dentro > 0 then ruim(fora .. " plantas fora do mapa, " .. dentro .. " dentro de reservas") end
local mv = 0; for _, m in jogo:GetService("MaterialService"):GetChildren() do if m:IsA("MaterialVariant") and m.ColorMap ~= "" then mv += 1 end end; local tr = 0; for _ in trocados do tr += 1 end
local antes = c.plantas; local c2 = rodar(); if c2.plantas ~= antes or c2.malhas ~= c.malhas or c2.fitas ~= c.fitas then ruim("rodar de novo mudou a quantidade") end; local beams = 0; for _, i in W.Mundo.Agua.Correntes:GetDescendants() do if i:IsA("Beam") then beams += 1 end end; if beams ~= c.fitas then ruim("fitas repetidas " .. beams) end
print(("giro %s%s: malhas %d/%d (erro max %.4f) | materiais do terreno %d, ligados %d | plantas %d | fitas %d | aneis %d | avisos %d"):format(process.args[1], FALTA and " com falta" or "", c.malhas, n, pior, mv, tr, c.plantas, c.fitas, #W.Mundo.Agua.Aneis:GetChildren(), #avisos)); for _, a in avisos do print("   aviso: " .. a:sub(1, 170)) end
print(#erros == 0 and "PASSOU" or "FALHOU\n  " .. table.concat(erros, "\n  "))
