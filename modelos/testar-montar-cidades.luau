-- Teste fora do Studio:  lune run modelos/testar-montar-cidades.luau [quartos de volta: 0, 1, 2 ou 3]
-- Finge a importacao (malha virada, conjunto girado, tamanho em metros, nomes com sufixo) e confere posicao, frente, tamanho, colisao, luz, efeito e montagens.
local fs, luau, roblox, serde, process = require("@lune/fs"), require("@lune/luau"), require("@lune/roblox"), require("@lune/serde"), require("@lune/process")
local cat = serde.decode("json", fs.readFile("modelos/cidades/catalogo.json")); local src = fs.readFile("modelos/cidades/montar-cidades.luau")
local dados = luau.load((src:match("local PECAS = (%b{})"):gsub("^", "return ")), { debugName = "dados" })()
local V, CF = roblox.Vector3.new, roblox.CFrame; local erros, soma = {}, { 0, 0, 0 }
local function erra(...) if #erros < 40 then table.insert(erros, string.format(...)) end end
for _, volta in if process.args[1] then { tonumber(process.args[1]) } else { 0, 2 } do
	local ws, ss = roblox.Instance.new("Folder"), roblox.Instance.new("Folder"); local n, mundo = 0, CF.new(120, 30, -45) * CF.Angles(0, math.rad(73), 0) * CF.Angles(0, 0, 0)
	local eixo = CF.Angles(0, volta * math.pi / 2, 0) -- eixo do .glb para o eixo da malha
	for nome, d in dados do
		local p = roblox.Instance.new("MeshPart"); p.Name = if n % 3 == 0 then nome .. "_Node" elseif n % 3 == 1 then nome .. ".001" else nome; p.Size = V(.3, .3, .3); p.CFrame = mundo * CF.new(eixo * (V(d.m[1], d.m[2], d.m[3]) * .28)); p.Parent = ws; n += 1; roblox.Instance.new("SurfaceAppearance").Parent = p
	end
	local ef = roblox.deserializeModel(fs.readFile("efeitos/EfeitosCidades.rbxm"))[1]; ef.Parent = ss
	local amb = { game = { GetService = function(_, x) assert(x == "ServerStorage", x) return ss end }, workspace = ws }; for _, k in { "Instance", "Vector3", "CFrame", "Color3", "Enum" } do amb[k] = roblox[k] end
	local antes = #ws:GetDescendants(); local f = luau.load(src, { debugName = "montar-cidades", environment = amb, injectGlobals = true }); local r, r2 = f(), f()
	if r.pecas ~= r2.pecas or r.casas ~= r2.casas then erra("segunda vez diferente") end; if antes ~= #ws:GetDescendants() then erra("mexeu no importado") end
	local np, nc, luzes, efs = 0, 0, 0, 0
	for nome, d in cat.pecas do
		np += 1; local q = dados[nome]; local m = ss.Cidades:FindFirstChild(d.cidade) and ss.Cidades[d.cidade].Pecas:FindFirstChild(nome); if not m then erra("%s: sem modelo", nome) continue end
		local p = m:FindFirstChild(nome); local e = V(q.t[1], q.t[2], q.t[3]); if (p.Size - e).Magnitude > .01 and volta % 2 == 0 then erra("%s: tamanho", nome) end
		-- o ponto da frente do .glb (+Z) tem de cair em -Z no Roblox; o pivo, na origem
		local function ponto(gx, gy, gz) return p.CFrame * (eixo * (V(gx, gy, gz) + V(q.o[1], q.o[2], q.o[3]))) end
		if ponto(0, 0, 0).Magnitude > .01 then erra("%s: pivo %s", nome, tostring(ponto(0, 0, 0))) end
		if (ponto(1, 2, 3) - V(-1, 2, -3)).Magnitude > .01 then erra("%s: frente errada %s", nome, tostring(ponto(1, 2, 3))) end
		if (p.CFrame * p.PivotOffset).Position.Magnitude > .01 then erra("%s: PivotOffset", nome) end
		if not p.Anchored then erra("%s: solta", nome) end; if p.CanCollide ~= (d.colisao ~= "nenhuma" and d.colisao ~= "poste") then erra("%s: colisao", nome) end; if d.colisao == "poste" and not m:FindFirstChild("Colisao") then erra("%s: sem coluna", nome) end
		if d.brilho then
			luzes += 1; local l = m:FindFirstChild(nome .. "Luz"); local ql = dados[nome .. "Luz"]
			if not l or l.Material ~= roblox.Enum.Material.Neon or l:FindFirstChildOfClass("SurfaceAppearance") then erra("%s: luz", nome) else
				local a = l.CFrame * (eixo * V(0, 0, 0)); local certo = V(ql.m[1] - q.m[1] - q.o[1], ql.m[2] - q.m[2] - q.o[2], ql.m[3] - q.m[3] - q.o[3]); if (a - V(-certo.X, certo.Y, -certo.Z)).Magnitude > .01 then erra("%s: luz fora do lugar", nome) end
			end
		end
		if d.efeito then efs += 1; local x = m:FindFirstChild(d.efeito); if not x or x.CFrame.Position.Y > q.t[2] + 2.5 then erra("%s: efeito %s", nome, d.efeito) end end
	end
	for nome, d in cat.montagens do
		nc += 1; local cid; for _, c in ss.Cidades:GetChildren() do local k = c:FindFirstChild("Casas"); if k and k:FindFirstChild(nome) then cid = k[nome] end end
		if not cid then erra("%s: nao montada", nome) continue end; if #cid:GetChildren() ~= #d.pecas then erra("%s: %d de %d pecas", nome, #cid:GetChildren(), #d.pecas) end
		for i, x in d.pecas do local c = cid:GetChildren()[i]; local pv = c[x[1]].CFrame * c[x[1]].PivotOffset; if (pv.Position - V(-x[2], x[4], x[3])).Magnitude > .02 then erra("%s: %s fora do lugar", nome, x[1]) end end
	end
	soma = { np, nc, luzes, efs }; print(`volta {volta * 90}: {r.pecas} pecas, {r.casas} construcoes, {luzes} com brilho, {efs} com efeito, avisos {r.avisos}`)
end
print(#erros == 0 and "PASSOU" or "FALHOU\n" .. table.concat(erros, "\n"))
