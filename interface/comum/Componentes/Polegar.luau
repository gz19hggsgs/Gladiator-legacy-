--!nonstrict
-- Onde ficam os botoes de toque: habilidades em arco no pulo, acesso rapido e Correr. Nunca encostam um no outro, no pulo, no analogico ou no resto do HUD.
local Estado = require(script.Parent.Parent.Estado); local P = {}
local CW, CH = 112, 58      -- botao Correr
local function bate(a, b)   -- circulo { x, y, raio } ou retangulo { x, y, w, h }
	if a[4] and b[4] then return a[1] < b[1] + b[3] and b[1] < a[1] + a[3] and a[2] < b[2] + b[4] and b[2] < a[2] + a[4] end
	if not a[4] and not b[4] then return (a[1] - b[1]) ^ 2 + (a[2] - b[2]) ^ 2 < (a[3] + b[3]) ^ 2 end
	local c, r = if a[4] then b else a, if a[4] then a else b; local dx, dy = c[1] - math.clamp(c[1], r[1], r[1] + r[3]), c[2] - math.clamp(c[2], r[2], r[2] + r[4]); return dx * dx + dy * dy < c[3] * c[3]
end
local function tenta(L, k, onde)
	local W, H, e, ret = L.w, L.h, L.e, L.retrato; local peq = math.min(L.telaW, L.telaH) <= 500; local min = 45 / e; local lado, la = math.max(min, math.floor(68 * k)), math.max(min, math.floor(60 * k))
	local px, py, pr = W - (if peq then 60 else 110) / e, H - (if peq then 55 else 150) / e, (if peq then 35 else 60) / e; local ax, ar = (if peq then 80 else 130) / e, (if peq then 64 else 92) / e      -- pulo e analogico do proprio Roblox
	local o = { ax and { ax, H - ax, ar }, { px, py, pr }, { 4, 2, if ret then 250 else 286, 84 }, { 6, 88, 122, 42 }, { 132, 88, 68, 68 }, { W - L.mini - 2, 2, L.mini, L.mini + 32 }, if ret then { W - 116, L.mini + 44, 112, 58 } else { W - L.mini - 124, 4, 112, 58 } }
	local function livre(r) if r[1] < 2 or r[2] < 0 or r[1] + (if r[4] then r[3] else 0) > W - 2 or r[2] + (r[4] or 0) > H then return false end; for _, q in o do if bate(r, q) then return false end end; return true end
	local R = math.max(pr + lado * .5 + 10, lado * 1.72); local hab = {}
	for i, g in { 184, 149, 114, 79 } do local a = math.rad(g); local c = { px + math.cos(a) * R, py - math.sin(a) * R, lado / 2 }; if c[1] + lado / 2 > W - 2 or not livre(c) then return nil end; hab[i] = c end; for _, c in hab do table.insert(o, { c[1], c[2], c[3] + 3 }) end
	local esq, dir = ax + ar + 8, px - R - lado / 2 - 10; local V = 5; local ata
	local function grade(x, y, cols) local p = {}; for i = 0, 3 do local r = { x + (i % cols) * (la + V), y + (i // cols) * (la + V), la, la }; if not livre(r) then return nil end; p[i + 1] = r end; return p end
	if ret then
		local cima = L.mini + 110; if onde == "Esquerda" then ata = grade(6, 162, 1) or grade(6, 162, 2) else ata = grade(W - la - 4, cima, 1) or grade(W - la * 2 - V - 4, cima, 2) end
	else
		local b = H - la - 3; local b2 = b - la - V; local fila, bloco = la * 4 + V * 3, la * 2 + V
		if onde == "Esquerda" then ata = grade(esq, b2, 2) elseif onde == "Direita" then ata = grade(dir - bloco, b2, 2) else local fim = dir - CW - 10; if fim - esq >= fila then ata = grade(math.clamp(W / 2 - fila / 2, esq, fim - fila), b, 4) else ata = grade(math.clamp(W / 2 - bloco / 2, esq, math.max(esq, fim - bloco)), b2, 2) end end
	end
	if not ata then return nil end; for _, r in ata do table.insert(o, { r[1] - 3, r[2] - 3, r[3] + 6, r[4] + 6 }) end
	local cor; if ret then local x = W - CW - (if onde == "Esquerda" then 4 else la + 12); for y = H - CH - 2, H * .4, -3 do if livre({ x, y, CW, CH }) then cor = { x, y }; break end end else for x = W - CW - 4, esq, -3 do if livre({ x, H - CH - 3, CW, CH }) then cor = { x, H - CH - 3 }; break end end end
	return cor and { lado = lado, la = la, hab = hab, ata = ata, correr = cor }
end
function P.de(L)
	if L.polegar then return L.polegar end; local k, onde = Estado.ajuste("tamanhoBotoes") / 100, Estado.ajuste("ladoAtalhos"); local r; for q = k, .6, -.03 do r = tenta(L, q, onde); if r then break end end
	for _, l in { "Centro", "Esquerda", "Direita" } do if r then break end; for q = k, .6, -.03 do r = tenta(L, q, l); if r then break end end end; L.polegar = r or { lado = 58, la = 58, hab = { { 0, 0 }, { 0, 0 }, { 0, 0 }, { 0, 0 } }, ata = { { 0, 0 }, { 0, 0 }, { 0, 0 }, { 0, 0 } }, correr = { 0, 0 }, falhou = true }; return L.polegar
end
return P
