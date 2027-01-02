--!nonstrict
-- Estamina e corrida, controladas pelo servidor. O cliente so avisa que quer correr.
local Run, Players = game:GetService("RunService"), game:GetService("Players"); local C = { de = {}, MAX = 100, GASTA = 13, VOLTA = 20, ESPERA = .9, ANDA = 16, CORRE = 25, CANSADO = 20 }
function C.entra(p) C.de[p] = { v = C.MAX, quer = false, para = 0, cansado = false }; p.DevEnableMouseLock = false; p:SetAttribute("EstaminaMax", C.MAX); p:SetAttribute("Estamina", C.MAX); p:SetAttribute("Cansado", false) end
function C.sai(p) C.de[p] = nil end
function C.quer(p, v) local s = C.de[p]; if s and type(v) == "boolean" then s.quer = v and not s.cansado end end
function C.gasta(p, n) local s = C.de[p]; if not s or s.v < n then return false end; s.v -= n; s.para = C.ESPERA; return true end
function C.ganha(p, n) local s = C.de[p]; if s then s.v = math.min(C.MAX, s.v + n); if s.v >= C.CANSADO then s.cansado = false end end end
function C.enche(p) local s = C.de[p]; if s then s.v = C.MAX; s.cansado = false; s.quer = false end end
local ac = 0
function C.passo(dt)
	for p, s in C.de do
		local c = p.Character; local h = c and c:FindFirstChildOfClass("Humanoid"); local r = c and c:FindFirstChild("HumanoidRootPart"); local corre = false
		if h and r and h.Health > 0 and s.quer and not s.cansado then local v = r.AssemblyLinearVelocity; corre = math.sqrt(v.X * v.X + v.Z * v.Z) > 1.5 end
		if corre then s.v = math.max(0, s.v - C.GASTA * dt); s.para = C.ESPERA; if s.v <= 0 then s.cansado = true; s.quer = false end elseif s.para > 0 then s.para -= dt else s.v = math.min(C.MAX, s.v + C.VOLTA * dt); if s.cansado and s.v >= C.CANSADO then s.cansado = false end end
		if h then local alvo = if s.quer and not s.cansado then C.CORRE else C.ANDA; if h.WalkSpeed ~= alvo then h.WalkSpeed = alvo end end
	end
	ac += dt; if ac >= .1 then ac = 0; for p, s in C.de do local v = math.floor(s.v + .5); if p:GetAttribute("Estamina") ~= v then p:SetAttribute("Estamina", v) end; if p:GetAttribute("Cansado") ~= s.cansado then p:SetAttribute("Cansado", s.cansado) end end end
end
Run.Heartbeat:Connect(C.passo)
return C
