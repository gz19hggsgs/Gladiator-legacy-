--!nocheck
-- O codigo do jogo tem de chegar na mesma pose que o motor calculou. Uso: lune run fiel.luau <pasta das provas> [Id1,Id2 | i/n]
local fs, serde, proc = require("@lune/fs"), require("@lune/serde"), require("@lune/process"); local P = require("./palco"); local CF, V = P.CF, P.V
local D = P.equipamentos(); local E, T = P.encaixe(), P.tocador(); local PECAS = D.PECAS; local ids = {}; for id in D.ITENS do table.insert(ids, id) end; table.sort(ids); local q = proc.args[2]
if q and q:match("/") then local i, n = q:match("(%d+)/(%d+)"); local r = {}; for k, id in ids do if k % tonumber(n) == tonumber(i) then table.insert(r, id) end end; ids = r elseif q then ids = q:split(",") end
local chao = CF.new(0, P.ALTO, 0); local ruins, provas, piorC, piorP = 0, 0, 0, 0
for _, id in ids do
	local A = serde.decode("json", fs.readFile(proc.args[1] .. "/" .. id .. ".json")); local item = P.item(id)
	for _, direto in { true, false } do
		local c = P.boneco(1); local m = E.usar(c, id); local t = T.novo(c, { direto = direto, origem = chao }); if item.clipe.guarda then t:arma(item, m) else t:veste(item, m) end; t.estado.sacada = true; t.peso = 1; t.porta = 1; local piores = {}
		for n, a in A do
			if not direto and n % 4 ~= 1 then continue end
			t.acao = {}; t.postura = {}; t.base = {}; t.mov = 0; local v = t:toca(a.n, { entra = 0 }); v.t = a.t; v.w = 1; local cp = v.clipe; v.ritmo = 0; if v.t >= cp.d then v.t = cp.d - 1e-4 end; t:passo(0); if not direto then P.assenta(c) end; provas += 1
			for i, nome in { "LowerTorso", "UpperTorso", "Head", "LeftUpperArm", "LeftLowerArm", "LeftHand", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "RightUpperArm", "RightLowerArm", "RightHand", "RightUpperLeg", "RightLowerLeg", "RightFoot" } do local e = (c[nome].CFrame.Position - V(a.corpo[i][1], a.corpo[i][2], a.corpo[i][3])).Magnitude; piorC = math.max(piorC, e); if e > .08 then table.insert(piores, { e, a.n, a.t, nome }) end end
			for nome, x in a.pecas do
				local p = m:FindFirstChild(nome); local escondida = p.SumidaTeste > .5; local deve = table.find(a.some, nome) ~= nil; if escondida ~= deve and not nome:match("Corda$") and a.t < cp.d - .02 then table.insert(piores, { 9, a.n, a.t, nome .. (if deve then " devia sumir" else " devia aparecer") }) end; if deve then continue end
				local w = CF.new(x[1], x[2], x[3], x[4], x[5], x[6], x[7], x[8], x[9], x[10], x[11], x[12]); local d = PECAS[nome]; local esperado = w * (CF.new(d.c[1], d.c[2], d.c[3]) * CF.Angles(0, math.pi, 0)); local k = V(d.t[1], d.t[2], d.t[3]).Magnitude / 2
				local e = math.max((p.CFrame.Position - esperado.Position).Magnitude, (p.CFrame.YVector - esperado.YVector).Magnitude * k, (p.CFrame.ZVector - esperado.ZVector).Magnitude * .5); piorP = math.max(piorP, e); if e > .2 then table.insert(piores, { e, a.n, a.t, nome }) end
			end
		end
		if #piores > 0 then ruins += #piores; table.sort(piores, function(a, b) return a[1] > b[1] end); local s = {}; for i = 1, math.min(3, #piores) do table.insert(s, string.format("%s@%.2f %s %.2f", piores[i][2], piores[i][3], piores[i][4], piores[i][1])) end; print(id, if direto then "direto" else "juntas", #piores, table.concat(s, " | ")) end
	end
end
print(string.format("%d itens, %d poses, %d fora | pior corpo %.3f, pior peca %.3f", #ids, provas, ruins, piorC, piorP)); if ruins > 0 then proc.exit(1) end
