--!nocheck
-- Calcula posicao e tamanho de cada elemento como o Roblox: UDim2, ancora, escala, margem, lista, grade, proporcao, limites, rolagem e texto que se ajusta.
local fs, serde, rbx = require("@lune/fs"), require("@lune/serde"), require("@lune/roblox"); local S = require("./simulador"); local D, Enum = S.D, rbx.Enum
local F = serde.decode("json", fs.readFile("letras.json")); local L = {}; L.fonte = F; local FORA = {}; L.fora = FORA
local function fonte(o) local f = D[o].p.FontFace; return f and F.outras[f.Family:match("(%w+)%.json$")] or F end      -- DenkOne quando nao for uma das outras
local function larg(txt, tam, F) F = F or L.fonte; local w = 0; for _, c in utf8.codes(txt) do local a = F.l[tostring(c)]; if not a then FORA[utf8.char(c)] = true; a = .5 end; w += a end; return w * tam / F.altura end
L.larg = larg
local function linhas(txt, tam, max, quebra, F)
	local r, cabe = {}, true
	for _, par in txt:split("\n") do
		if not quebra then table.insert(r, par); if larg(par, tam, F) > max + .5 then cabe = false end; continue end
		local at = ""; for _, p in par:split(" ") do local t = if at == "" then p else at .. " " .. p; if larg(t, tam, F) <= max + .5 then at = t else if at ~= "" then table.insert(r, at) end; at = p; if larg(p, tam, F) > max + .5 then cabe = false end end end; table.insert(r, at)
	end
	return r, cabe
end
local function filhos(o) local m, g = {}, {}; for i, f in D[o].f do local c = D[f].c; if S.METODO.IsA(f, "GuiObject") then table.insert(g, f) elseif S.METODO.IsA(f, "UIBase") or c:sub(1, 2) == "UI" then m[c] = f end end; return m, g end
local function px(u, t, e) return u.Scale * t + u.Offset * e end
local function vale(o, k) local v = D[o].p[k]; if v ~= nil then return v end; return o[k] end
local function tamanho(o, m, pw, ph, e)
	local s, meu = vale(o, "Size"), e * (if m.UIScale then vale(m.UIScale, "Scale") else 1); local esc = meu / e; local w, h = (s.X.Scale * pw + s.X.Offset * e) * esc, (s.Y.Scale * ph + s.Y.Offset * e) * esc; local sc = vale(o, "SizeConstraint"); if sc == Enum.SizeConstraint.RelativeXX then h = (s.Y.Scale * pw + s.Y.Offset * e) * esc elseif sc == Enum.SizeConstraint.RelativeYY then w = (s.X.Scale * ph + s.X.Offset * e) * esc end
	return w, h, meu
end
local function limita(m, w, h, e)
	local c = m.UISizeConstraint; if c then local a, b = vale(c, "MinSize"), vale(c, "MaxSize"); w = math.clamp(w, a.X * e, math.max(a.X * e, b.X * e)); h = math.clamp(h, a.Y * e, math.max(a.Y * e, b.Y * e)) end
	c = m.UIAspectRatioConstraint; if c then local r = vale(c, "AspectRatio"); if vale(c, "AspectType") == Enum.AspectType.ScaleWithParentSize then if vale(c, "DominantAxis") == Enum.DominantAxis.Width then h = w / r else w = h * r end else if w / r <= h then h = w / r else w = h * r end end end; return w, h
end
local poe
local function autoTexto(o, d, w, h, e, m)      -- AutomaticSize
	local a = vale(o, "AutomaticSize"); if a == Enum.AutomaticSize.None then return w, h end; local X, Y = a == Enum.AutomaticSize.X or a == Enum.AutomaticSize.XY, a == Enum.AutomaticSize.Y or a == Enum.AutomaticSize.XY; local pad = m.UIPadding; local pe = pad and (px(vale(pad, "PaddingLeft"), 0, e) + px(vale(pad, "PaddingRight"), 0, e)) or 0; local pa = pad and (px(vale(pad, "PaddingTop"), 0, e) + px(vale(pad, "PaddingBottom"), 0, e)) or 0
	if S.METODO.IsA(o, "TextLabel") or S.METODO.IsA(o, "TextButton") then local t = vale(o, "TextSize") * e; local tx = vale(o, "Text"); local li = linhas(tx, t, if X then 1e9 else w - pe, vale(o, "TextWrapped"), fonte(o)); local mw = 0; for _, l in li do mw = math.max(mw, larg(l, t, fonte(o))) end; if X then w = math.max(w, mw + pe) end; if Y then h = math.max(h, #li * t + pa) end
	else local _, g = filhos(o); local q = D[o].cont; if q then if X then w = math.max(w, q[1] + pe) end; if Y then h = math.max(h, q[2] + pa) end end end
	return w, h
end
function poe(o, x, y, w, h, e, clip, rot)
	local d = D[o]; d.r = { x = x, y = y, w = w, h = h, e = e, clip = clip }; local m, g = filhos(o); d.m = m; local cx, cy, cw, ch = x, y, w, h
	local rola = d.c == "ScrollingFrame"; local cl = clip
	if (rola or (S.METODO.IsA(o, "GuiObject") and vale(o, "ClipsDescendants"))) then cl = { math.max(clip[1], x), math.max(clip[2], y), math.min(clip[3], x + w), math.min(clip[4], y + h) } end
	local pad = m.UIPadding; local function dentro() if pad then local a, b = px(vale(pad, "PaddingLeft"), cw, e), px(vale(pad, "PaddingTop"), ch, e); cx += a; cy += b; cw -= a + px(vale(pad, "PaddingRight"), cw, e); ch -= b + px(vale(pad, "PaddingBottom"), ch, e) end end
	if rola then local cs = vale(o, "CanvasSize"); local b = vale(o, "ScrollBarThickness"); local ww = w; if vale(o, "VerticalScrollBarInset") == Enum.ScrollBarInset.Always then ww = w - b end; d.jan = { ww, h }; local cwx, cwy = px(cs.X, ww, e), px(cs.Y, h, e); d.canv = { math.max(cwx, 0), math.max(cwy, 0) }; local p = vale(o, "CanvasPosition"); cw, ch = math.max(ww, cwx), math.max(h, cwy); d.desl = { math.clamp(p.X, 0, math.max(0, cw - ww)), math.clamp(p.Y, 0, math.max(0, ch - h)) }; cx, cy = x - d.desl[1], y - d.desl[2] end
	dentro(); d.cont = nil; local li, gr = m.UIListLayout, m.UIGridLayout; local vis = {}; for _, f in g do if vale(f, "Visible") then table.insert(vis, f) else D[f].r = D[f].r or { x = 0, y = 0, w = 0, h = 0, e = e, clip = cl } end end; local escondidos = {}; for _, f in g do if not vale(f, "Visible") then table.insert(escondidos, f) end end
	local function ordena(l) local q = vale(l, "SortOrder"); local pos = {}; for i, f in vis do pos[f] = i end; table.sort(vis, function(a, b) local u, v; if q == Enum.SortOrder.LayoutOrder then u, v = vale(a, "LayoutOrder"), vale(b, "LayoutOrder") else u, v = D[a].p.Name, D[b].p.Name end; if u == v then return pos[a] < pos[b] end; return u < v end) end
	local function mede(f, pw, ph) local fm = filhos(f); local fw, fh, fe = tamanho(f, fm, pw, ph, e); fw, fh = limita(fm, fw, fh, e); if vale(f, "AutomaticSize") ~= Enum.AutomaticSize.None then if not (S.METODO.IsA(f, "TextLabel")) then poe(f, 0, 0, fw, fh, fe, cl, 0) end; fw, fh = autoTexto(f, D[f], fw, fh, fe, fm); fw, fh = limita(fm, fw, fh, e) end; return fw, fh, fe end
	if li then
		ordena(li); local hor = vale(li, "FillDirection") == Enum.FillDirection.Horizontal; local sp = px(vale(li, "Padding"), if hor then cw else ch, e); local T, tot, larga = {}, 0, 0; local ha, va = vale(li, "HorizontalAlignment"), vale(li, "VerticalAlignment")
		for i, f in vis do local fw, fh, fe = mede(f, cw, ch); T[i] = { fw, fh, fe }; tot += (if hor then fw else fh) + (if i > 1 then sp else 0); larga = math.max(larga, if hor then fh else fw) end; d.cont = if hor then { tot, larga } else { larga, tot }
		local function al(a, t, c, ini, mei) return if a == ini then 0 elseif a == mei then (t - c) / 2 else t - c end; local H, V = Enum.HorizontalAlignment, Enum.VerticalAlignment; local p = if hor then al(ha, cw, tot, H.Left, H.Center) else al(va, ch, tot, V.Top, V.Center)
		for i, f in vis do local t = T[i]; if hor then poe(f, cx + p, cy + al(va, ch, t[2], V.Top, V.Center), t[1], t[2], t[3], cl, 0); p += t[1] + sp else poe(f, cx + al(ha, cw, t[1], H.Left, H.Center), cy + p, t[1], t[2], t[3], cl, 0); p += t[2] + sp end end
	elseif gr then
		ordena(gr); local cz, cp = vale(gr, "CellSize"), vale(gr, "CellPadding"); local zw, zh = px(cz.X, cw, e), px(cz.Y, ch, e); local gx, gy = px(cp.X, cw, e), px(cp.Y, ch, e); local ga = {}; for _, q in D[gr].f do ga[D[q].c] = q end; if next(ga) then zw, zh = limita(ga, zw, zh, e) end; local col = math.max(1, math.floor((cw + gx + .01) / (zw + gx))); local mx = vale(gr, "FillDirectionMaxCells"); if mx > 0 then col = math.min(col, mx) end
		local n = #vis; local lin = math.ceil(n / col); local tw = math.min(n, col) * (zw + gx) - gx; local th = lin * (zh + gy) - gy; d.cont = { math.max(0, tw), math.max(0, th) }; local ha, va = vale(gr, "HorizontalAlignment"), vale(gr, "VerticalAlignment"); local ox = if ha == Enum.HorizontalAlignment.Center then (cw - tw) / 2 elseif ha == Enum.HorizontalAlignment.Right then cw - tw else 0; local oy = if va == Enum.VerticalAlignment.Center then (ch - th) / 2 elseif va == Enum.VerticalAlignment.Bottom then ch - th else 0; d.col = col
		for i, f in vis do local c, l = (i - 1) % col, (i - 1) // col; poe(f, cx + ox + c * (zw + gx), cy + oy + l * (zh + gy), zw, zh, e, cl, 0) end
	else for _, f in vis do local fw, fh, fe = mede(f, cw, ch); local p, a = vale(f, "Position"), vale(f, "AnchorPoint"); poe(f, cx + px(p.X, cw, e) - a.X * fw, cy + px(p.Y, ch, e) - a.Y * fh, fw, fh, fe, cl, 0) end end
	if rola and d.cont and vale(o, "AutomaticCanvasSize") ~= Enum.AutomaticSize.None then local pv = pad and (px(vale(pad, "PaddingTop"), 0, e) + px(vale(pad, "PaddingBottom"), 0, e)) or 0; local ph = pad and (px(vale(pad, "PaddingLeft"), 0, e) + px(vale(pad, "PaddingRight"), 0, e)) or 0; local a = vale(o, "AutomaticCanvasSize"); if a ~= Enum.AutomaticSize.X then d.canv[2] = math.max(d.canv[2], d.cont[2] + pv) end; if a ~= Enum.AutomaticSize.Y then d.canv[1] = math.max(d.canv[1], d.cont[1] + ph) end; local p = vale(o, "CanvasPosition"); local nx, ny = math.clamp(p.X, 0, math.max(0, d.canv[1] - d.jan[1])), math.clamp(p.Y, 0, math.max(0, d.canv[2] - h)); local dx, dy = d.desl[1] - nx, d.desl[2] - ny; if dx ~= 0 or dy ~= 0 then d.desl = { nx, ny }; local function mexe(q) for _, f in D[q].f do local r = D[f].r; if r then r.x += dx; r.y += dy; mexe(f) end end end; mexe(o) end end
	if D[o].p.Text ~= nil and (S.METODO.IsA(o, "TextLabel") or S.METODO.IsA(o, "TextButton") or S.METODO.IsA(o, "TextBox")) then
		local tx = vale(o, "Text"); if d.c == "TextBox" and tx == "" then tx = vale(o, "PlaceholderText"); d.vazio = true else d.vazio = false end; local mx = vale(o, "MaxVisibleGraphemes"); local qb = vale(o, "TextWrapped"); local t, l, ok
		if vale(o, "TextScaled") then local c = m.UITextSizeConstraint; local hi, lo = math.min(if c then vale(c, "MaxTextSize") * e else 100, 100), (if c then vale(c, "MinTextSize") else 1) * e; t = hi; while true do l, ok = linhas(tx, t, cw, true, fonte(o)); if (ok and #l * t <= ch + .5) or t <= lo then break end; t = math.max(lo, t - 1) end; d.aperta = { t, hi }; ok = ok and #l * t <= ch + 1 else t = vale(o, "TextSize") * e * (S.textoMaior or 1); l, ok = linhas(tx, t, cw, qb, fonte(o)); ok = ok and #l * t <= ch + 2 end
		d.txt = { l = l, t = t, ok = ok, x = cx, y = cy, w = cw, h = ch }
	end
end
function L.calcula()
	if not S.sujo then return end; S.sujo = false; local vw, vh = S.tela[1], S.tela[2]; local b = S.borda
	local function raiz(g) local c = D[g].c; if c == "ScreenGui" then local i = vale(g, "ScreenInsets"); local x, y, w, h = 0, 0, vw, vh; if i == Enum.ScreenInsets.CoreUISafeInsets then x, y, w, h = b[1], b[2], vw - b[1] - b[3], vh - b[2] - b[4] elseif i == Enum.ScreenInsets.DeviceSafeInsets then x, y, w, h = b[1], 0, vw - b[1] - b[3], vh - b[4] end; poe(g, x, y, w, h, 1, { 0, 0, vw, vh }, 0) elseif c == "BillboardGui" then local s = vale(g, "Size"); local p = S.lugar and S.lugar(g) or { vw / 2, vh / 2 }; poe(g, p[1] - s.X.Offset / 2, p[2] - s.Y.Offset / 2, s.X.Offset, s.Y.Offset, 1, { 0, 0, vw, vh }, 0) end end
	for _, p in D[S.servico("Players")].f do if D[p].c == "Player" then for _, g in D[p.PlayerGui].f do if vale(g, "Enabled") then raiz(g) end end end end
end
-- avisa quem espera mudanca de tamanho, como o motor faz a cada quadro
function S.medidas() L.calcula(); for o, a in S.vigia do local d = D[o]; if d.morto or not d.r then continue end; for _, n in { "AbsoluteSize", "AbsolutePosition" } do local s = d.s["@" .. n]; if s and #s.l > 0 then local v = o[n]; if a[n] ~= v then a[n] = v; s:_dispara() end end end end end
S.lido.AbsoluteSize = function(o, d) L.calcula(); local r = d.r; return if r then rbx.Vector2.new(r.w, r.h) else rbx.Vector2.zero end
S.lido.AbsolutePosition = function(o, d) L.calcula(); local r = d.r; return if r then rbx.Vector2.new(r.x, r.y - S.borda[2]) else rbx.Vector2.zero end
S.lido.AbsoluteCanvasSize = function(o, d) L.calcula(); return if d.canv then rbx.Vector2.new(d.canv[1], d.canv[2]) else rbx.Vector2.zero end
S.lido.AbsoluteWindowSize = function(o, d) L.calcula(); return if d.jan then rbx.Vector2.new(d.jan[1], d.jan[2]) else rbx.Vector2.zero end
S.lido.AbsoluteContentSize = function(o, d) L.calcula(); local c = d.pai and D[d.pai].cont; return if c then rbx.Vector2.new(c[1], c[2]) else rbx.Vector2.zero end
S.lido.TextBounds = function(o, d) L.calcula(); local t = d.txt; if not t then return rbx.Vector2.zero end; local w = 0; for _, l in t.l do w = math.max(w, larg(l, t.t, fonte(o))) end; return rbx.Vector2.new(w, #t.l * t.t) end
S.lido.TextFits = function(o, d) L.calcula(); return not d.txt or d.txt.ok end

-- ---------------------------------------------------------------- lista de desenho para o navegador
local function cor(c) return { math.round(c.R * 255), math.round(c.G * 255), math.round(c.B * 255) } end
function L.desenha(nomeImagem)
	S.sujo = true; L.calcula(); local out = {}; local gs = {}; for _, p in D[S.servico("Players")].f do if D[p].c == "Player" then for _, g in D[p.PlayerGui].f do if vale(g, "Enabled") then table.insert(gs, g) end end end end
	table.sort(gs, function(a, b) local u = if D[a].c == "ScreenGui" then vale(a, "DisplayOrder") else -1; local v = if D[b].c == "ScreenGui" then vale(b, "DisplayOrder") else -1; return if u == v then D[a].n < D[b].n else u < v end)
	local function seq(s) local r = {}; for _, k in s.Keypoints do table.insert(r, if typeof(k.Value) == "Color3" then { k.Time, cor(k.Value) } else { k.Time, k.Value }) end; return r end
	local function no(o, alfa)
		local d = D[o]; if S.METODO.IsA(o, "GuiObject") then
			if not vale(o, "Visible") then return end; local r, m = d.r, d.m; if not r or not m then return end; if d.c == "CanvasGroup" then alfa *= 1 - vale(o, "GroupTransparency") end; local n = { c = d.c, n = d.p.Name, r = { r.x, r.y, r.w, r.h }, k = r.clip, e = r.e }; local rot = vale(o, "Rotation"); if rot ~= 0 then n.rot = rot end
			local bt = vale(o, "BackgroundTransparency"); if bt < 1 then n.bg = cor(vale(o, "BackgroundColor3")); n.ba = (1 - bt) * alfa end
			if m.UICorner then local q = vale(m.UICorner, "CornerRadius"); n.raio = math.min(q.Scale * math.min(r.w, r.h) + q.Offset * r.e, math.min(r.w, r.h) / 2) end
			if m.UIGradient and vale(m.UIGradient, "Enabled") then n.grad = { c = seq(vale(m.UIGradient, "Color")), a = seq(vale(m.UIGradient, "Transparency")), rot = vale(m.UIGradient, "Rotation"), ox = vale(m.UIGradient, "Offset").X, oy = vale(m.UIGradient, "Offset").Y } end
			for _, s in d.f do if D[s].c == "UIStroke" and vale(s, "Enabled") then local q = { cor(vale(s, "Color")), (1 - vale(s, "Transparency")) * alfa, vale(s, "Thickness") }; if vale(s, "ApplyStrokeMode") == Enum.ApplyStrokeMode.Border or d.p.Text == nil then n.borda = q else n.tborda = q end end end
			if S.METODO.IsA(o, "ImageLabel") or S.METODO.IsA(o, "ImageButton") then local im = vale(o, "Image"); if im ~= "" then n.img = nomeImagem(im); local a, b = vale(o, "ImageRectOffset"), vale(o, "ImageRectSize"); n.rec = { a.X, a.Y, b.X, b.Y }; n.tom = cor(vale(o, "ImageColor3")); n.ia = (1 - vale(o, "ImageTransparency")) * alfa; local st = vale(o, "ScaleType"); n.tipo = st.Name; if st == Enum.ScaleType.Slice then local s = vale(o, "SliceCenter"); n.corte = { s.Min.X, s.Min.Y, s.Max.X, s.Max.Y }; n.ce = vale(o, "SliceScale") * r.e elseif st == Enum.ScaleType.Tile then local t = vale(o, "TileSize"); n.lad = { px(t.X, r.w, r.e), px(t.Y, r.h, r.e) } end end end
			if d.c == "ViewportFrame" then n.visor = (1 - vale(o, "ImageTransparency")) * alfa end
			if d.txt and d.p.Text ~= nil and (d.p.Text ~= "" or d.vazio) then local t = d.txt; n.txt = { l = t.l, t = t.t, x = t.x, y = t.y, w = t.w, h = t.h, c = cor(if d.vazio then vale(o, "PlaceholderColor3") else vale(o, "TextColor3")), a = (1 - vale(o, "TextTransparency")) * alfa, ax = vale(o, "TextXAlignment").Name, ay = vale(o, "TextYAlignment").Name, em = t.t / fonte(o).altura, f = (d.p.FontFace and d.p.FontFace.Family:match("(%w+)%.json$")) or "DenkOne", ok = t.ok, cortado = vale(o, "TextTruncate") ~= Enum.TextTruncate.None } end
			if d.c == "ScrollingFrame" and d.canv and d.canv[2] > r.h + 1 and vale(o, "ScrollBarThickness") > 0 and vale(o, "ScrollBarImageTransparency") < 1 then n.rola = { d.desl[2], d.canv[2], vale(o, "ScrollBarThickness"), cor(vale(o, "ScrollBarImageColor3")), 1 - vale(o, "ScrollBarImageTransparency") } end
			if n.bg or n.img or n.txt or n.borda or n.rola or n.visor then table.insert(out, n) end
		end
		local fs_ = {}; for i, f in d.f do if S.METODO.IsA(f, "GuiObject") then table.insert(fs_, { f, vale(f, "ZIndex"), i }) end end; table.sort(fs_, function(a, b) return if a[2] == b[2] then a[3] < b[3] else a[2] < b[2] end); for _, f in fs_ do no(f[1], alfa) end
	end
	for _, g in gs do no(g, 1) end; return out
end
return L
