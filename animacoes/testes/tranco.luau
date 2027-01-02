--!nocheck
-- Procura trancos dentro das animacoes: mudanca de velocidade grande demais de um quadro (1/60 s) para o outro. uso: lune run tranco.luau [limite] [Id]
local proc = require("@lune/process"); local P = require("./palco"); local CF = P.CF; local D = P.equipamentos(); local E, T = P.encaixe(), P.tocador(); local lim = tonumber(proc.args[1]) or .7; local R = {}; local ids = {}; for id in D.ITENS do if not proc.args[2] or id == proc.args[2] then table.insert(ids, id) end end
for _, id in ids do
	local it = P.item(id); if not it.clipe.guarda then continue end; local c = P.boneco(1); local t = T.novo(c, { direto = true }); t:arma(it, E.usar(c, id))
	for _, k in it.lista do t.acao = {}; t.base = {}; local v = t:toca(k.n, { entra = 0 }); v.ritmo = 0; local a, b; for q = 0, math.floor(k.d * 60 + .5) do v.t = math.min(q / 60, k.d - 1e-4); v.w = 1; t:passo(0); local z = {}; for _, n in { "UpperTorso", "Head", "LeftHand", "RightHand", "LeftFoot", "RightFoot" } do z[n] = c[n].CFrame.Position end; if b then for n, p in z do table.insert(R, { ((p - a[n]) - (a[n] - b[n])).Magnitude, id, k.n, n, (q - 1) / 60 }) end end; b, a = a, z end end
end
table.sort(R, function(x, y) return x[1] > y[1] end); local n, vistos = 0, {}; for _, r in R do if r[1] > lim then local ch = r[2] .. r[3] .. r[4]; if not vistos[ch] then vistos[ch] = true; n += 1; if n <= 45 then print(string.format("%.2f %s %s %s @%.2f", table.unpack(r))) end end end end; print(#ids .. " itens, " .. n .. " trancos acima de " .. lim)
