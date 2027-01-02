--!nonstrict
-- Quatro espacos de equipamento e pocoes, nas teclas 1 a 4 ou no toque.
local Raiz = script.Parent.Parent; local Tema, Estado, Catalogo = require(Raiz.Tema), require(Raiz.Estado), require(Raiz.Catalogo); local Base, Painel, Cartao = require(Raiz.Componentes.Base), require(Raiz.Componentes.Painel), require(Raiz.Componentes.Cartao); local Hab = require(script.Parent.Habilidades); local cor = Tema.cor
local V2, U2, off = Vector2.new, UDim2.new, UDim2.fromOffset; local T = {}
function T.criar(ctx)
	local a = { fim = {}, dura = {} }; local pai = ctx.hud; local painel = Painel.hud({ Name = "PainelAtalhos", Parent = pai }); local S = {}
	for i = 1, 4 do local c = Cartao.novo({ Name = "Atalho" .. i, Selectable = false, Parent = pai }, function() a.usa(i) end); local r = Hab.relogio(Base.caixa({ Name = "Espera", Size = UDim2.fromScale(.76, .76), Position = UDim2.fromScale(.49, .48), AnchorPoint = V2(.5, .5), ZIndex = 3, Parent = c.corpo }), false, 3); local seg = Base.texto("", Tema.letra.sub, cor.branco, { Name = "Segundos", Size = Base.tudo, ZIndex = 5, sombra = 3, Parent = c.corpo }, "c"); local tc, tl = Hab.tecla(c.raiz, 6, 36); S[i] = { c = c, relogio = r, seg = seg, tc = tc, tl = tl } end
	function a.usa(i)
		local uid = Estado.dados.atalhos[i] or ""; local d = Estado.item(uid); if not d then ctx.avisa("Espaço vazio", "No Inventário, escolha um item e toque em um dos quatro espaços.", "erro"); return end
		if (a.fim[i] or 0) > ctx.tempo() then return end; local ok, msg, fim = ctx.pedir("atalho", i); if ok then if fim then for k = 1, 4 do local q = Estado.item(Estado.dados.atalhos[k]); if q and q.tipo == "consumivel" then a.fim[k] = fim; a.dura[k] = d.recarga end end; Tema.toca("pronto") else Tema.toca("equipar") end elseif msg then ctx.avisa(d.nome, msg, "erro") end
	end
	function a.arranja(L)
		painel.Visible = not L.toque; local lado = if L.toque then math.floor(60 * Estado.ajuste("tamanhoBotoes") / 100) else 92; local onde = Estado.ajuste("ladoAtalhos")
		if L.toque then
			local d = L.retrato or onde ~= "Centro"; if L.retrato and onde == "Centro" then onde = "Direita" end
			for i, s in S do s.tc.Visible = false; s.c.raiz.Size = off(lado, lado); if d then local y = if L.retrato then L.mini + 112 else L.mini + 40; local cols = if L.retrato then 1 else 2; if onde == "Direita" and not L.retrato then s.c.raiz.AnchorPoint = V2(1, 1); s.c.raiz.Position = U2(1, -(280 * Estado.ajuste("tamanhoBotoes") / 100 + 10 + ((i - 1) % 2) * (lado + 4)), 1, -((i - 1) // 2) * (lado + 4) - 4) elseif onde == "Direita" then s.c.raiz.AnchorPoint = V2(1, 0); s.c.raiz.Position = U2(1, -4 - ((i - 1) % cols) * (lado + 4), 0, y + ((i - 1) // cols) * (lado + 4)) else s.c.raiz.AnchorPoint = V2(0, 0); s.c.raiz.Position = off(6 + ((i - 1) % cols) * (lado + 4), 158 + ((i - 1) // cols) * (lado + 4)) end else s.c.raiz.AnchorPoint = V2(.5, 1); s.c.raiz.Position = U2(.5, (i - 2.5) * (lado + 5), 1, -2) end end
		else painel.AnchorPoint = V2(1, 1); painel.Position = U2(.5, -8, 1, -14); painel.Size = off(414, 124); for i, s in S do s.c.raiz.Size = off(lado, lado); s.c.raiz.AnchorPoint = V2(1, 1); s.c.raiz.Position = U2(.5, -24 - (4 - i) * 96, 1, -32); s.tc.Visible = true; s.tl.Text = ctx.dica("ata" .. i) end end
	end
	function a.quadro() local agora = ctx.tempo(); for i, s in S do local f = math.max(0, (a.fim[i] or 0) - agora); s.relogio(if f > 0 and s.c.def then f / math.max(.1, a.dura[i] or 1) else 0); local t = if s.c.def then Hab.segundos(f) else ""; if s.seg.Text ~= t then s.seg.Text = t end end end
	function a.atualiza() for i, s in S do local uid = Estado.dados.atalhos[i] or ""; local d, v = Estado.item(uid); s.c.mostra(d, { n = v and v.n, vazio = "Vazio" }); s.c.escolhe(d ~= nil and Estado.espacoDe(uid) ~= nil) end end
	a.atualiza(); return a
end
return T
