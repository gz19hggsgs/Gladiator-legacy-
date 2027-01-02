--!nocheck
-- Regras de quem esta jogando: toque = golpe leve (em sequencia vira combo), segurar = golpe pesado, arco e besta = segurar mira e soltar dispara.
-- So decide qual animacao toca e avisa o servidor. Nao calcula dano.
local K = {}; K.__index = K; local SEGURA, FILA, COMBO, CALMA = .22, .5, .65, 6; local PENTE = 3      -- virotes antes de recarregar a besta
function K.novo(t, op) return setmetatable({ t = t, op = op, i = 0, fim = -9, agora = 0, alerta = 0, tiros = PENTE }, K) end
local function marca(c, nome) for _, e in c.e do if e[1] == nome then return e[2] end end; return nil end
function K:item() return self.t.a and self.t.a.item end
function K:longe() local it = self:item(); return it ~= nil and it.clipe.mirar ~= nil end
function K:pode()      -- ja da para emendar outro movimento?
	local n, x, d, v = self.t:tocando(); if not n or n == "inspecionar" then return true end; if n == "guardar" then return false end; if n == "equipar" or n == "recarregar" or n == "mirar_entra" then return x >= d * .86 end; return x >= (marca(v.clipe, "Corrente") or d * .75)
end
function K:faz(nome, op) local v = self.t:toca(nome, op); if not v then return nil end; self.alerta = CALMA; self.op.manda("acao", nome); if marca(v.clipe, "Disparo") then self.tiros -= 1 end; return v end
function K:estado(k, v) local e = self.t.estado; if e[k] == v then return end; e[k] = v; self.op.manda("estado", k, v) end
function K:sacar(so) local e = self.t.estado; if not self:item() then return false, "Equipe uma arma primeiro." end; if not self:pode() then return false end; if e.sacada then if so then return true end; self:defender(false); self:largaMira(); self.fila = nil; self:faz("guardar", { segura = true, entra = .14 }) else e.sacada = true; self:faz("equipar", { entra = 0 }); self.tiros = PENTE end; self.i = 0; return true end
function K:pede(q) self.fila = q; self.filaT = FILA; self:emenda() end
function K:emenda()
	local q = self.fila; if not q or not self:item() or not self:pode() then return end; local e = self.t.estado; if not e.sacada then return end; local it = self:item(); self.fila = nil
	if it.cat == 14 and self.tiros <= 0 and q ~= "contra" then self:largaMira(); self.tiros = PENTE; self:faz("recarregar"); if q ~= "dispara" then self.fila = q; self.filaT = 2.4 end; return end
	if q == "leve" then if e.defesa and it.clipe.contra then self.i = 0; self:faz("contra", { entra = .06 }); return end; self.i = if self.agora - self.fim < COMBO and self.i < it.combo then self.i + 1 else 1; self:faz("leve" .. self.i) elseif q == "dispara" then self:faz("disparar", { entra = .05 }); self.solta = true else self.i = 0; self:faz(q) end
end
function K:aperta() if not self:item() then return false, "Equipe uma arma primeiro." end; self.seg = 0; self.longo = false; if not self.t.estado.sacada then self:sacar(true); self.seg = nil end; return true end
function K:larga() local s = self.seg; self.seg = nil; if self.t.estado.mira then self:pede("dispara") elseif s and not self.longo then self:pede("leve") end end
function K:largaMira() self.solta = nil; if self.t.estado.mira then self:estado("mira", false) end end
function K:defender(v) if v then if not self:item() then return false, "Equipe uma arma primeiro." end; if not self.t.estado.sacada then self:sacar(true) end; self:largaMira(); self.alerta = CALMA end; self:estado("defesa", v == true); return true end
function K:inspecionar() if not self:item() then return false, "Equipe uma arma primeiro." end; if not self:pode() then return false end; if not self.t.estado.sacada then return self:sacar(true) end; self:defender(false); self:largaMira(); self:faz("inspecionar", { entra = .18, sai = .25 }); self.alerta = 0; return true end
function K:recarregar() if not self:longe() then return false, "Esta arma não usa munição." end; if not self:pode() or not self.t.estado.sacada then return false end; self:largaMira(); self.tiros = PENTE; self:faz("recarregar"); return true end
function K:zera() self.seg, self.fila, self.solta = nil, nil, nil; self.i = 0; self.tiros = PENTE; local e = self.t.estado; if e.defesa then self:estado("defesa", false) end; if e.mira then self:estado("mira", false) end end
function K:passo(dt)
	self.agora += dt; local e = self.t.estado; local n, _, _, v = self.t:tocando(); if n and (n:sub(1, 4) == "leve") then self.fim = self.agora end
	if self.seg then self.seg += dt; if self.seg >= SEGURA and not self.longo then self.longo = true; if self:longe() and not e.defesa then if self:pode() then if self.tiros <= 0 and self:item().cat == 14 then self:pede("pesado") else self:estado("mira", true); self:faz("mirar_entra", { entra = .12 }) end else self.longo = false end else self:pede("pesado") end end end
	if self.fila then self.filaT -= dt; if self.filaT <= 0 then self.fila = nil else self:emenda() end end
	if self.solta and (n ~= "disparar" or self:pode()) then self:largaMira() end
	if e.sacada and self.t.acao[1] then local g = self.t.acao[#self.t.acao]; if g.clipe.n == "guardar" and g.fim then e.sacada = false end end
	self.alerta = math.max(0, self.alerta - dt); self:estado("alerta", self.alerta > 0 or e.defesa or e.mira)
end
return K
