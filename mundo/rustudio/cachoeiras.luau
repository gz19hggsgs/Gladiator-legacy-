--!nocheck
-- Cachoeiras sem script em tempo de jogo: fitas (Beam) com textura que corre, espuma e nevoa com poucas particulas.
-- quedas: lista de { x topo, y topo, z topo, x base, y base, z base, meia largura, dir x, dir z }
local quedas, TEX = ...
local C3, NS, NSK = Color3.fromRGB, NumberSequence.new, NumberSequenceKeypoint.new
local raiz = workspace.Mundo.Agua
for i, q in quedas do
	local topo, base, W, dir = Vector3.new(q[1], q[2], q[3]), Vector3.new(q[4], q[5], q[6]), q[7], Vector3.new(q[8], 0, q[9]).Unit
	local H = topo.Y - base.Y
	local m = Instance.new("Model"); m.Name = `Cachoeira{string.format("%02d", i)}`
	local p = Instance.new("Part"); p.Name = "Ancora"; p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, false, false
	p.Transparency = 1; p.Size = Vector3.new(W * 2, H, 4); p.CFrame = CFrame.lookAt(topo:Lerp(base, .5), topo:Lerp(base, .5) + dir); p.Parent = m; m.PrimaryPart = p
	local lado = p.CFrame.RightVector
	local function ponto(nome, pos, tang) -- a fita sai na direcao X do ponto e a largura segue o eixo Z
		local a = Instance.new("Attachment"); a.Name = nome; a.Parent = p; a.WorldCFrame = CFrame.fromMatrix(pos, tang, lado:Cross(tang) * -1, lado); return a
	end
	for c = 1, 3 do -- tres camadas: corpo, veu da frente e fio lateral
		local off = lado * ({ 0, W * .18, -W * .34 })[c]; local av = ({ 0, 1.6, .9 })[c]
		local a0 = ponto("Topo" .. c, topo + Vector3.new(0, .5, 0) - dir * 3 + off, dir)
		local a1 = ponto("Base" .. c, base + dir * (3 + H * .10 + av * 1.6) - Vector3.new(0, 1, 0) + off, Vector3.new(0, -1, 0))
		local b = Instance.new("Beam"); b.Name = "Queda" .. c; b.Attachment0, b.Attachment1 = a0, a1; b.FaceCamera = false; b.Segments = 12
		b.CurveSize0, b.CurveSize1 = 5 + H * .10 + av, H * .45; local w = W * ({ 2.3, 1.5, .8 })[c]; b.Width0, b.Width1 = w, w * 1.18
		b.Texture = TEX.queda; b.TextureMode = Enum.TextureMode.Wrap; b.TextureLength = ({ 46, 34, 27 })[c]; b.TextureSpeed = ({ .85, 1.15, 1.3 })[c]
		b.Transparency = NS({ NSK(0, .55), NSK(.08, ({ .05, .35, .3 })[c]), NSK(.85, ({ .1, .4, .35 })[c]), NSK(1, .8) })
		b.Color = ColorSequence.new(C3(226, 240, 240), C3(250, 253, 253)); b.LightEmission, b.LightInfluence = .12, 1; b.ZOffset = c * .1; b.Parent = p
	end
	local pe = Instance.new("Attachment"); pe.Name = "Pe"; pe.Parent = p; pe.WorldPosition = base + dir * (3 + H * .10) + Vector3.new(0, 1, 0)
	local n = Instance.new("ParticleEmitter"); n.Name = "Nevoa"; n.Texture = TEX.nevoa; n.Rate = math.clamp(H * .12, 3, 12); n.Lifetime = NumberRange.new(2.4, 4.2)
	n.Speed = NumberRange.new(2, 5); n.SpreadAngle = Vector2.new(70, 70); n.Acceleration = Vector3.new(0, 1.2, 0); n.Drag = 1; n.Rotation = NumberRange.new(0, 360); n.RotSpeed = NumberRange.new(-12, 12)
	n.Size = NS({ NSK(0, W * .5), NSK(1, W * 1.5 + H * .08) }); n.Transparency = NS({ NSK(0, 1), NSK(.2, .72), NSK(1, 1) }); n.Color = ColorSequence.new(C3(238, 245, 246)); n.LightInfluence = 1; n.Parent = pe
	local e = n:Clone(); e.Name = "Espuma"; e.Texture = TEX.espuma; e.Orientation = Enum.ParticleOrientation.VelocityPerpendicular; e.Rate = 5; e.Speed = NumberRange.new(.02, .05); e.SpreadAngle = Vector2.zero
	e.Acceleration = Vector3.zero; e.Size = NS({ NSK(0, W * .9), NSK(1, W * 2.2) }); e.Transparency = NS({ NSK(0, 1), NSK(.15, .35), NSK(1, 1) }); e.Lifetime = NumberRange.new(2.5, 3.5); e.Parent = pe
	m.Parent = raiz
end
return #quedas
