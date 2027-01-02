--!nocheck
-- Monta equipamentos/GladiatorEquipamentos.rbxm. Uso, dentro de equipamentos/studio: lune run montar.luau
local fs, rbx, luau = require("@lune/fs"), require("@lune/roblox"), require("@lune/luau"); local Instance = rbx.Instance
local function roteiro(classe, nome, arq, pai) local s = Instance.new(classe); s.Name = nome; local f = fs.readFile(arq); luau.compile(f); s.Source = f; s.Parent = pai; return s end
local r = roteiro("ModuleScript", "EquipamentosInstalar", "Instalar.luau"); roteiro("ModuleScript", "Dados", "Dados.luau", r); roteiro("ModuleScript", "Vitrine", "Vitrine.luau", r)
local c = Instance.new("Folder"); c.Name = "Comum"; c.Parent = r; roteiro("ModuleScript", "Efeitos", "Efeitos.luau", c); roteiro("ModuleScript", "Encaixe", "Encaixe.luau", c)
local v = roteiro("LocalScript", "EquipamentosVivos", "EquipamentosVivos.client.luau", r); v.Enabled = false      -- o instalador liga a copia que vai para StarterPlayerScripts
fs.writeFile("../GladiatorEquipamentos.rbxm", rbx.serializeModel({ r })); local volta = rbx.deserializeModel(fs.readFile("../GladiatorEquipamentos.rbxm"))[1]; print("GladiatorEquipamentos.rbxm:", volta.Name, #volta:GetDescendants(), "itens dentro")
