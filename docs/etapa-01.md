# Etapa 01: mundo aberto. Situação e como continuar

> **Atualização:** existe um mapa mais novo, com relevo esculpido, gramado, margens, serra ao longe e vegetação distribuída. Use o guia [mapa-natural.md](mapa-natural.md). O texto abaixo descreve o mapa anterior, que continua guardado.

Trabalho interrompido a pedido, para continuar no **Roblox Studio** do notebook. A etapa **não está concluída**: falta a vegetação.

## Abrir o mapa no notebook
1. Baixe `mapas/gladiator-legacy-etapa-01.rbxl` e abra no Roblox Studio (Arquivo > Abrir do arquivo).
2. Traga os 3 modelos: cole `modelos/inserir-no-studio.luau` na barra de comandos, com a conta dona deles. Se falhar, importe os `.glb` de `modelos/saida/` (escala 1:1; a árvore usa escala 3,4 no jogo).
3. Confira a lista "Falta conferir" antes de salvar por cima de "Aether online" (place `77708721874136`). No Roblox ele ainda é o mapa plano antigo (versão 4).

## Pronto
| Item | Situação |
|---|---|
| Relevo 4096 x 4096 | 66,18 milhões de células; sem buracos em 14.641 pontos medidos no Rustudio |
| Áreas reservadas | Arena, 6 cidades, 10 masmorras: até 2,1 studs de desnível, sem água. Marcadas em `ServerStorage.Reservas` (atributos `Raio` e `Tipo`) |
| Água | 7 rios sempre descendo, 4 lagos |
| 13 cachoeiras | montadas no arquivo; **nunca vistas funcionando** |
| 5 cavernas | escavadas; **nunca vistas por dentro** |
| Luz, atmosfera, cores do terreno | ajustadas no Rustudio; o Studio pode mostrar diferente |
| 3 modelos de amostra | árvore anciã, rocha lavanda, sino-lume. Estilo aprovado |

## Falta conferir no Studio
- Abrir o arquivo e ver o terreno inteiro. Ele foi gerado por conversão e relido por programa, mas ainda não foi aberto no Studio.
- Cachoeiras (direção, largura, espuma, névoa), cavernas por dentro, cor da água e sombras.
- Desempenho em Play, no PC e no celular.
- Linhas finas de água aparecendo na parede ao lado da cachoeira principal, perto de (-313, 190, -1423): cobrir com rocha ou limpar.

## Falta fazer
Kit de natureza (cerca de 40 modelos no estilo aprovado), distribuição da vegetação e das rochas, rochas nos penhascos, montanhas ao longe, partículas de ambiente, otimização e verificação final. O sino-lume passou do limite (417 triângulos; meta 300). Detalhes em `plano-etapa-01.md`.

## Por que paramos no celular
Mostrar um `Beam` (as fitas de água das cachoeiras) fecha o Rustudio 0.11.5 neste aparelho: aconteceu em todos os testes. Depois da queda ele troca Vulkan por OpenGL, e nesse modo só o céu aparece. No Roblox Studio, `Beam` é um recurso normal.

## Onde está cada coisa
| Pasta | Conteúdo |
|---|---|
| `mapas/` | o mapa para o Roblox Studio |
| `modelos/` | código dos modelos e `saida/` com `.glb`, `.blend`, texturas e imagens |
| `texturas/` | água, espuma e névoa |
| `mundo/gerador/`, `mundo/dados/` | gerador do relevo e dados (altura, água, tipo de solo, floresta) |
| `mundo/studio/` | conversão dos dados no `.rbxl` |
| `mundo/rustudio/`, `relevo-blocos/` | caminho antigo, pelo Rustudio |
| `docs/capturas/` | prévias e capturas reais |

Refazer o mapa: `ruido.luau`, `terreno.py` e `montar.luau`, nessa ordem (uso no topo de cada arquivo).

## Enviado à conta Roblox (privado)
| Item | ID |
|---|---|
| Árvore Anciã / Rocha Lavanda / Sino Lume | 118248858339530 / 110562950557950 / 103845815881478 |
| Imagens queda / espuma / névoa | 71119597292642 / 104212406429704 / 134594964666930 |
