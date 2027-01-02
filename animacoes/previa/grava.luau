--!nocheck
-- Roda o codigo do jogo (Tocador e EfeitosGolpe) e guarda cada quadro, para as previas mostrarem exatamente o que o Roblox vai receber.
-- uso: lune run grava.luau <pedido.json> <saida.json>     pedido = { id, fps, vestir = { ids }, escudo = id, roteiro = { { "toca", "leve1" }, { "espera", .5 }, { "estado", "velocidade", 16 }, { "fim" } } }
local fs, serde, proc = require("@lune/fs"), require("@lune/serde"), require("@lune/process"); local P = require("../testes/palco"); local CF, V = P.CF, P.V
local D = P.equipamentos(); local E, T, FX = P.encaixe(), P.tocador(), P.efeitos(); local PECAS = D.PECAS
local NOMES = T.NOMES; local function m12(cf) local x, y, z, a, b, c, d, e, f, g, h, i = cf:GetComponents(); local function r(v) return math.round(v * 1e4) / 1e4 end; return { r(a), r(b), r(c), r(d), r(e), r(f), r(g), r(h), r(i), r(x), r(y), r(z) } end
-- camera que enquadra corpo e equipamento na gravacao toda
local function enquadra(PT, giro, sobe, asp, folga)
	local g, s = math.rad(giro), math.rad(sobe); local d = V(math.sin(g) * math.cos(s), math.sin(s), -math.cos(g) * math.cos(s)); local r = V(0, 1, 0):Cross(d).Unit; local u = d:Cross(r); local k = math.tan(math.rad(16)); local X, Y, Z = {}, {}, {}; local ax, bx, ay, by = 1e9, -1e9, 1e9, -1e9
	for i, p in PT do X[i], Y[i], Z[i] = p:Dot(r), p:Dot(u), p:Dot(d); ax = math.min(ax, X[i]); bx = math.max(bx, X[i]); ay = math.min(ay, Y[i]); by = math.max(by, Y[i]) end; local a, b = (ax + bx) / 2, (ay + by) / 2; local D
	for _ = 1, 8 do D = 2; for i = 1, #X do D = math.max(D, math.abs(X[i] - a) / (k * asp) + Z[i], math.abs(Y[i] - b) / k + Z[i]) end; local x0, x1, y0, y1 = 1e9, -1e9, 1e9, -1e9; for i = 1, #X do local w = D - Z[i]; local x, y = (X[i] - a) / w, (Y[i] - b) / w; x0 = math.min(x0, x); x1 = math.max(x1, x); y0 = math.min(y0, y); y1 = math.max(y1, y) end; a += (x0 + x1) / 2 * D * .9; b += (y0 + y1) / 2 * D * .9 end
	local al = r * a + u * b; return { giro, sobe, D * folga, { al.X, al.Y, al.Z } }
end
local function grava(q)
	local pontos = {}
	local fps = q.fps or 30; local dt = 1 / 60; local pula = 60 / fps; local c = P.boneco(1); local modelos = {}; local function poe(id) local m = E.usar(c, id); modelos[id] = m; return m end
	local t = T.novo(c, { direto = true, origem = CF.new(0, P.ALTO, 0) }); local fx = FX.novo({ mundo = P.ws, treme = nil }); t.aoEvento = function(n, v) fx:evento(t, n, v) end
	for _, id in q.vestir or {} do t:veste(P.item(id), poe(id)) end; if q.id then local it = P.item(q.id); if it.clipe.guarda then t:arma(it, poe(q.id)) else t:veste(it, poe(q.id)) end end; if q.escudo then t:segundo(P.item(q.escudo), poe(q.escudo)) end
	local quadros, n, rotulo, fita = {}, 0, "", {}; local VIRA = CF.Angles(0, math.pi, 0)
	local function foto()
		local f = { corpo = {}, pecas = {}, some = {}, formas = {}, rotulo = rotulo }; for i, nome in NOMES do f.corpo[i] = m12(c[nome].CFrame) end
		for id, m in modelos do local L = {}; for _, p in m:GetChildren() do if p:IsA("BasePart") then if p.Name == "FioDaCorda" then if p.Transparency < .99 then table.insert(f.formas, { "B", p.Size.X, p.Size.Y, p.Size.Z, m12(p.CFrame), p.Color:ToHex(), 0, 0 }) end else local d = PECAS[p.Name]; L[p.Name] = m12(p.CFrame * (CF.new(d.c[1], d.c[2], d.c[3]) * VIRA):Inverse()); if p.SumidaTeste > .5 then table.insert(f.some, p.Name) end end end end; f.pecas[id] = L end
		for _, g in fx.lista do for _, p in g.pasta:GetChildren() do if p.Transparency < .985 then local forma = if p.ClassName == "WedgePart" then "W" elseif p.Shape == P.rbx.Enum.PartType.Ball then "E" elseif p.Shape == P.rbx.Enum.PartType.Cylinder then "C" else "B"; table.insert(f.formas, { forma, p.Size.X, p.Size.Y, p.Size.Z, m12(p.CFrame), p.Color:ToHex(), if p.Material == P.rbx.Enum.Material.Neon then 1 else 0, math.round(p.Transparency * 100) / 100 }) end end end
		if #quadros % 3 == 0 then for _, x in c:GetDescendants() do if x:IsA("BasePart") and x.Name ~= "FioDaCorda" and x.Name ~= "HumanoidRootPart" and x.SumidaTeste < .5 then local z = x.Size * .46; for _, k in { V(1, 1, 1), V(-1, 1, 1), V(1, -1, 1), V(1, 1, -1), V(-1, -1, 1), V(-1, 1, -1), V(1, -1, -1), V(-1, -1, -1) } do table.insert(pontos, x.CFrame * (z * k)) end end end end
		if #quadros % 2 == 0 and q.efeitos ~= false then for _, z in f.formas do local p = V(z[5][10], z[5][11], z[5][12]); if z[8] < .7 and V(p.X, 0, p.Z).Magnitude < 5.4 and p.Y < 7 then table.insert(pontos, p) end end end
		f.fitas = {}; for _, L in fita do if #L.p > 1 then local r = { cor = L.cor, p = {} }; for _, x in L.p do table.insert(r.p, x.v) end; table.insert(f.fitas, r) end end; table.insert(quadros, f)
	end
	local function passo()      -- o rastro do fio, como o Trail do jogo: liga perto do impacto e some em .22 s
		t:passo(dt); fx:passo(dt); n += 1; local a = t.a; if a then local _, x, _, v = t:tocando(); local liga = false; if v and v.clipe.item.id == a.id and not FX.semRastro(v.clipe) then for _, e in v.clipe.e do if e[1] == "Impacto" and x > e[2] - .2 and x < e[2] + .16 then liga = true end end end
			if not a.fios then a.fios = {}; for _, z in a.peca do local b, k = {}, {}; for _, y in z.parte:GetChildren() do if y:IsA("Attachment") then if y.Name == "RastroBase" then table.insert(b, y.CFrame) elseif y.Name == "RastroPonta" then table.insert(k, y.CFrame) end end end; for i = 1, math.min(#b, #k) do local cr = FX.COR[a.id]; local L = { parte = z.parte, b = b[i], k = k[i], p = {}, cor = { cr and cr[1] or "#ffffff", cr and cr[2] or "#ccccff" } }; table.insert(a.fios, L); table.insert(fita, L) end end end
			for _, L in a.fios do for _, x in L.p do x.t += dt end; while L.p[1] and L.p[1].t > .22 do table.remove(L.p, 1) end; if liga then local b, k = (L.parte.CFrame * L.b).Position, (L.parte.CFrame * L.k).Position; table.insert(L.p, { t = 0, v = { b.X, b.Y, b.Z, k.X, k.Y, k.Z } }) end end end
		if n % pula == 0 then foto() end
	end
	local function corre(s) for _ = 1, math.round(s * 60) do passo() end end
	for _, o in q.roteiro do local k = o[1]; if k == "toca" then rotulo = o[3] or rotulo; t:toca(o[2], o[4]) elseif k == "espera" then corre(o[2]) elseif k == "estado" then t.estado[o[2]] = o[3]; if o[4] then rotulo = o[4] end elseif k == "rotulo" then rotulo = o[2] elseif k == "fim" then while t:tocando() do passo() end elseif k == "ate" then while true do local nome, x = t:tocando(); if not nome or x >= o[2] then break end; passo() end elseif k == "combo" then
		for i = 1, t.a.item.combo do rotulo = `Combo {i} de {t.a.item.combo}`; t:toca("leve" .. i); local v = t.nova; local c0 = v.clipe.d; for _, e in v.clipe.e do if e[1] == "Corrente" then c0 = e[2] + .03 end end; while v.t < c0 do passo() end end; while t:tocando() do passo() end end end
	return { id = q.id, modelos = (function() local r = {}; for id in modelos do table.insert(r, id) end; return r end)(), quadros = quadros, fps = fps, v = enquadra(pontos, q.giro or -38, q.sobe or 10, q.asp or 1, q.folga or 1.08) }
end
local pd = serde.decode("json", fs.readFile(proc.args[1])); local r = {}; for _, q in pd do table.insert(r, grava(q)) end; fs.writeFile(proc.args[2], serde.encode("json", r))
local nq = 0; for _, x in r do nq += #x.quadros end; print(#r .. " gravacoes, " .. nq .. " quadros")
