--!nocheck
--!native
-- Le os arquivos de animacao (pasta Dados): abre o pacote so quando alguem usa o equipamento e devolve a pose em qualquer instante.
local L = { itens = {} }
local VALOR = table.create(256, 0); for i, c in string.split("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", "") do VALOR[string.byte(c) + 1] = i - 1 end
local RAIZ2 = math.sqrt(.5) * 2 / 32767; local MEIO = math.sqrt(.5)
local function base64(s)
	local n = #s; local sobra = (if string.sub(s, -2) == "==" then 2 elseif string.sub(s, -1) == "=" then 1 else 0); local b = buffer.create(n // 4 * 3 + 2); local o = 0
	for i = 1, n, 4 do local a, c, d, e = string.byte(s, i, i + 3); local v = VALOR[a + 1] * 262144 + VALOR[c + 1] * 4096 + VALOR[d + 1] * 64 + VALOR[e + 1]; buffer.writeu8(b, o, v // 65536); buffer.writeu8(b, o + 1, v // 256 % 256); buffer.writeu8(b, o + 2, v % 256); o += 3 end
	return b, n // 4 * 3 - sobra
end
L.base64 = base64
local function giro(b, o)
	local a, c, d = buffer.readu16(b, o), buffer.readu16(b, o + 2), buffer.readu16(b, o + 4); local i = a // 32768 + c // 32768 * 2; local x, y, z = a % 32768 * RAIZ2 - MEIO, c % 32768 * RAIZ2 - MEIO, d * RAIZ2 - MEIO; local w = math.sqrt(math.max(0, 1 - x * x - y * y - z * z))
	if i == 0 then return CFrame.new(0, 0, 0, w, x, y, z) elseif i == 1 then return CFrame.new(0, 0, 0, x, w, y, z) elseif i == 2 then return CFrame.new(0, 0, 0, x, y, w, z) end; return CFrame.new(0, 0, 0, x, y, z, w)
end
-- item: { id, cat, uso, peso, combo, mao, fio, pecas, clipe = { nome = clipe } }
function L.abrir(modulo)
	local id = if typeof(modulo) == "Instance" then modulo.Name else modulo.id; local v = L.itens[id]; if v then return v end
	local m = if typeof(modulo) == "Instance" then require(modulo) else modulo; local it = { id = m.id, cat = m.cat, uso = m.uso, peso = m.peso, combo = m.combo, uma = m.uma, mao = m.mao, fio = m.fio, pecas = m.pecas, lista = m.clipes, clipe = {} }
	for _, c in m.clipes do it.clipe[c.n] = c; c.item = it; c.trilhas = nil end; it.texto = m.b; L.itens[id] = it; return it
end
function L.trilhas(c)
	if c.trilhas then return c.trilhas end; local it = c.item; if not it.dados then it.dados = base64(it.texto); it.texto = nil end
	local b, o, T = it.dados, c.b, {}; local n = buffer.readu8(b, o); o += 1
	for _ = 1, n do
		local id, tipo, k = buffer.readu8(b, o), buffer.readu8(b, o + 1), buffer.readu16(b, o + 2); o += 4; local t, v = table.create(k), table.create(k); for i = 1, k do t[i] = buffer.readu16(b, o) / 1000; o += 2 end
		if tipo == 1 then for i = 1, k do v[i] = giro(b, o); o += 6 end
		elseif tipo == 2 then for i = 1, k do v[i] = Vector3.new(buffer.readi16(b, o) / 1024, buffer.readi16(b, o + 2) / 1024, buffer.readi16(b, o + 4) / 1024); o += 6 end
		else for i = 1, k do v[i] = buffer.readi16(b, o) / 8192; o += 2 end end
		T[id] = { t = t, v = v, n = k, tipo = tipo }
	end
	c.trilhas = T; return T
end
function L.ler(tr, t)
	local n, tt, v = tr.n, tr.t, tr.v; if n == 1 or t <= tt[1] then return v[1] elseif t >= tt[n] then return v[n] end
	local a, b = 1, n; while b - a > 1 do local m = (a + b) // 2; if tt[m] <= t then a = m else b = m end end
	local u = (t - tt[a]) / (tt[b] - tt[a]); if tr.tipo == 3 then return v[a] + (v[b] - v[a]) * u end; return v[a]:Lerp(v[b], u)
end
return L
