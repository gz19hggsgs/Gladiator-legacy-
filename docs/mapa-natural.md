# Mapa natural: relevo, gramado, montanhas, rios e margens

O terreno liso do Roblox deu lugar a um relevo esculpido, com malhas e texturas próprias. A geografia é a mesma: cidades, arena, masmorras, rios, lagos e cachoeiras continuam no mesmo lugar e na mesma altura.

**O mapa antigo não foi alterado.** O novo é outro arquivo: `mapas/gladiator-legacy-etapa-01-natural.rbxl`.

| | |
|---|---|
| ![Cachoeira](capturas/mapa-natural/cachoeira.jpg) | ![Lago](capturas/mapa-natural/lago-brumas.jpg) |
| ![Campo](capturas/mapa-natural/campo.jpg) | ![Mata](capturas/mapa-natural/mata.jpg) |
| ![Mirante](capturas/mapa-natural/mirante.jpg) | ![Nascente](capturas/mapa-natural/nascente.jpg) |
| ![Campo norte](capturas/mapa-natural/campo-norte.jpg) | ![Lago e serra](capturas/mapa-natural/lago-pico.jpg) |

São renders do Blender com os dados reais do mapa: as mesmas malhas e as mesmas posições que vão para o jogo. **Não são capturas do Roblox.** A luz, a água e a neblina do Studio vão ser diferentes.

## O que foi feito
| Parte | Como ficou |
|---|---|
| Montanhas e encostas | paredões talhados em blocos, com patamares de relva, franja de capim na beira e neve no alto |
| Solo | 12 texturas pintadas: relva, mata, musgo, terra, lama, três pedras, neve, areia, seixo e franja de capim |
| Gramado | 6 tapetes modelados, plantados em volta do jogador por um script leve |
| Margens | barranco com raízes, seixos e areia molhada, e linha de espuma |
| Rios e lagos | correnteza animada, anéis que giram nos lagos, bruma baixa |
| Horizonte | serra nevada em volta do mapa |
| Vegetação e rochas | 19.072 peças, todas da biblioteca que você já tinha. Nenhuma foi refeita |

[Ver as texturas](capturas/mapa-natural/texturas.jpg) · [Ver os tapetes de gramado](capturas/mapa-natural/gramados.jpg)

## Montar no Roblox Studio
1. Abra `mapas/gladiator-legacy-etapa-01-natural.rbxl` e salve uma cópia.
2. Importe os arquivos abaixo (aba Início > Importar). Deixe desligada a opção de juntar malhas.
   - os 8 `.glb` de `mundo/natureza/modelos/`, incluindo `gramados/Gramados.glb`;
   - os 21 `.glb` de `modelos/biblioteca/` (um por família).
3. Abra a barra de comandos e rode:

   ```lua
   require(game.ServerStorage.MundoNatural.Montar)()
   ```

4. Leia a mensagem na Saída. Ela diz quantas peças entraram e o que faltou importar. Pode rodar de novo quando quiser.
5. Aperte Play. O gramado e a água animada só aparecem no Play.

Importar cria arquivos privados (malhas e texturas) na conta Roblox de quem importa. Nada deste pacote foi enviado até agora.

## Se algo não ficar como nas imagens
| Sintoma | O que fazer |
|---|---|
| Terreno muito claro, escuro ou com cor estranha | mude `COR_DO_TERRENO` no começo do script `Montar` e rode de novo |
| Aviso "ligue o material GL_..." | no Material Manager, escolha esse material como padrão do tipo indicado |
| Textura do terreno grande ou pequena demais | `STUDS_MACIO` e `STUDS_PEDRA`, no mesmo lugar |
| Jogo lento | `VEGETACAO = 0.5` tira metade das plantas pequenas; em `GramadoVivo`, diminua `RAIO` (no mapa da Etapa 02, `PADRAO`, ou use Ajustes > Gráficos no jogo) |

## Conferido aqui
- Montagem simulada com o modelo girado em 0, 90, 180 e 270 graus: 593 de 593 malhas no lugar, com textura e sem colisão. Rodar duas vezes não duplica nada.
- Importação incompleta: o script monta o que existe e lista o que falta.
- 17 áreas reservadas: até 1,9 stud de desnível, sem água e sem plantas dentro.
- Rios e lagos com a mesma área de água. Nenhuma planta em terra a mais de 0,5 stud do chão.
- Maior malha: 5.528 triângulos (o limite do Roblox é 20.000). Relevo inteiro: cerca de 560 mil.

## Falta conferir no Studio
- Importação, cores do terreno e transparência da franja e da espuma.
- Andar pelo mapa: a colisão é a do terreno por baixo. O pé deve afundar cerca de 0,4 stud nos patamares e 0,7 nas margens; nos piores pontos das margens, 2,6.
- Desempenho no PC e no celular. São 16,5 milhões de triângulos de vegetação no mapa inteiro, carregados por região. **Nunca foi medido.**
- Correnteza, corredeira, anéis, bruma e cachoeiras em movimento.
- Cavernas por dentro: as peças foram postas por cálculo.

## Arquivos
| Pasta | Conteúdo |
|---|---|
| `mundo/natureza/modelos/` | malhas prontas para importar |
| `mundo/natureza/texturas/` | cor, relevo e aspereza de cada material |
| `mundo/natureza/studio/` | scripts do Studio e teste simulado |
| `mundo/natureza/*.py` | geradores (`cena.py` faz as imagens, com as vistas de `vistas.json`) |
| `modelos/gramado.py` | modelagem dos tapetes de gramado |

Para refazer, em `mundo/natureza/`: `pintar.py`, `esculpir.py`, `malhas.py`, `distribuir.py`, `pacote.py`, `mapa.sh`. Depois `conferir.py`, `medir.py` e `studio/testar.luau`.
