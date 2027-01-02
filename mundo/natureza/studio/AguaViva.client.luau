--!nocheck
-- Gira devagar os aneis dos lagos que estao perto da camera e faz a espuma das margens respirar.
local Run = game:GetService("RunService"); local eu = game:GetService("Players").LocalPlayer; local mundo = workspace:WaitForChild("Mundo", 20); local agua = mundo and mundo:WaitForChild("Agua", 20); if not agua then return end
local aneis, margens = agua:WaitForChild("Aneis", 20), agua:WaitForChild("Margens", 20); local t, espera = 0, 0
Run.Heartbeat:Connect(function(dt)
	if eu:GetAttribute("AguaViva") == false then return end      -- desligada na tela de Ajustes
	t += dt; espera += dt; if espera < 1 / 30 then return end
	local passo, cam = espera, workspace.CurrentCamera; espera = 0; if not cam then return end; local p = cam.CFrame.Position
	if aneis then for i, a in aneis:GetChildren() do if (a.Position - p).Magnitude < 260 then a.CFrame *= CFrame.Angles(0, 0, math.rad(if i % 2 == 0 then 5 else -3.5) * passo) end end end
	if margens then local v = .10 + .14 * (.5 + .5 * math.sin(t * .8)); for _, m in margens:GetChildren() do if m.Name:sub(1, 6) == "Espuma" and (m.Position - p).Magnitude < 700 then m.Transparency = v end end end
end)
