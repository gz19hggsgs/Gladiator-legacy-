--!nocheck
-- Monta animacoes/GladiatorAnimacoes.rbxm. Uso, dentro de animacoes/studio: lune run montar.luau
local fs, rbx, luau = require("@lune/fs"), require("@lune/roblox"), require("@lune/luau"); local Instance = rbx.Instance
local function roteiro(classe, nome, arq, pai) local s = Instance.new(classe); s.Name = nome; local f = fs.readFile(arq); luau.compile(f); s.Source = f; s.Parent = pai; return s end
local r = roteiro("ModuleScript", "AnimacoesInstalar", "Instalar.luau"); local c = Instance.new("Folder"); c.Name = "Comum"; c.Parent = r
for _, n in { "Leitor", "Tocador", "Controle", "EfeitosGolpe", "Indice" } do roteiro("ModuleScript", n, n .. ".luau", c) end
local d = Instance.new("Folder"); d.Name = "Dados"; d.Parent = c; local n, maior = 0, 0; for _, f in fs.readDir("Dados") do local id = f:match("^(%w+)%.luau$"); if id then maior = math.max(maior, #fs.readFile("Dados/" .. f)); roteiro("ModuleScript", id, "Dados/" .. f, d); n += 1 end end
assert(maior < 195000, "o Studio nao edita script com mais de 200 mil letras"); roteiro("ModuleScript", "Arsenal", "Arsenal.luau", r)
-- o instalador liga as copias; aqui dentro ficam desligadas
roteiro("Script", "AnimacoesServidor", "Animacoes.server.luau", r).Enabled = false; roteiro("LocalScript", "AnimacoesVivas", "Animacoes.client.luau", r).Enabled = false
fs.writeFile("../GladiatorAnimacoes.rbxm", rbx.serializeModel({ r })); local volta = rbx.deserializeModel(fs.readFile("../GladiatorAnimacoes.rbxm"))[1]; print("GladiatorAnimacoes.rbxm:", volta.Name, n, "equipamentos,", #volta:GetDescendants(), "itens dentro,", math.floor(#fs.readFile("../GladiatorAnimacoes.rbxm") / 1000) .. " KB")
