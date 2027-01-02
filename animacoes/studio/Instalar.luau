--!nocheck
-- Instala as animacoes. Na barra de comandos do Studio, depois dos equipamentos:
--   require(game.ServerStorage.AnimacoesInstalar:Clone())()
-- Cria ReplicatedStorage.GladiatorAnimacoes, ServerScriptService.GladiatorArsenal e um LocalScript. Pode rodar de novo: troca so o que e dele. Nao publica nada e nao mexe em mapa, modelo ou interface.
local RS, SSS, SP = game:GetService("ReplicatedStorage"), game:GetService("ServerScriptService"), game:GetService("StarterPlayer")
return function()
	local function troca(pai, o) local v = pai:FindFirstChild(o.Name); if v then v:Destroy() end; o.Parent = pai end; local function copia(nome) local o = script:FindFirstChild(nome):Clone(); pcall(function() o.Enabled = true end); return o end
	local comum = script.Comum:Clone(); comum.Name = "GladiatorAnimacoes"; local rede = Instance.new("Folder"); rede.Name = "Rede"; rede.Parent = comum; local r = Instance.new("RemoteEvent"); r.Name = "Acao"; r.Parent = rede; for _, n in { "Comando", "Aviso" } do local b = Instance.new("BindableEvent"); b.Name = n; b.Parent = comum end; troca(RS, comum)
	local serv = Instance.new("Folder"); serv.Name = "GladiatorArsenal"; copia("Arsenal").Parent = serv; copia("AnimacoesServidor").Parent = serv; troca(SSS, serv); troca(SP:FindFirstChildOfClass("StarterPlayerScripts"), copia("AnimacoesVivas"))
	local n = #comum.Dados:GetChildren(); local eq = game:GetService("ServerStorage"):FindFirstChild("Equipamentos"); local faltam = {}; for _, m in comum.Dados:GetChildren() do if not (eq and eq:FindFirstChild(m.Name, true)) then table.insert(faltam, m.Name) end end
	print(`Animacoes: {n} equipamentos prontos. Aperte Play para testar.`); if not RS:FindFirstChild("GladiatorEquipamentos") then warn("Instale os equipamentos antes: require(game.ServerStorage.EquipamentosInstalar:Clone())()") elseif #faltam > 0 then warn(#faltam .. " modelos ainda nao importados: " .. table.concat(faltam, ", ")) end; return { itens = n, faltam = faltam }
end
