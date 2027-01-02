--!nonstrict
-- Copia, no aparelho do jogador, do que o servidor sabe sobre ele. So o servidor muda estes dados.
local Sinal = require(script.Parent.Sinal); local Catalogo = require(script.Parent.Catalogo)
local E = { dados = { itens = {}, equipado = {}, atalhos = {}, habilidades = {}, pets = {}, moedas = 0, fama = 0, vitorias = 0, derrotas = 0, sequencia = 0, melhorSequencia = 0, ajustes = {}, teclas = {} }, mudou = Sinal.novo(), pronto = false }
function E.recebe(p) for k, v in p do E.dados[k] = v end; E.pronto = true; for k in p do E.mudou:dispara(k) end end
function E.item(uid) local v = uid and E.dados.itens[uid]; if v then return Catalogo.item[v.id], v end; return nil, nil end
function E.espacoDe(uid) for e, u in E.dados.equipado do if u == uid then return e end end; return nil end
function E.ajuste(k) local v = E.dados.ajustes[k]; if v == nil then return Catalogo.ajustes[k] end; return v end
function E.tecla(acao) local v = E.dados.teclas[acao]; if v then return v end; for _, t in Catalogo.teclas do if t[1] == acao then return t[3] end end; return "" end
return E
