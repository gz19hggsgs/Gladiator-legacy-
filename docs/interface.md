# Interface do jogo (Etapa 02)

Todas as telas do Gladiator Legacy, para PC, tablet, celular e controle. Visual de pedra lavanda, bronze e pergaminho, com ilustrações próprias no lugar de emojis.

![HUD no PC](capturas/interface/pc-combate.jpg)

| | |
|---|---|
| ![Inventário](capturas/interface/pc-inventario.jpg) | ![Equipamento](capturas/interface/pc-equipamento.jpg) |
| ![Pets](capturas/interface/pc-pets.jpg) | ![Arena](capturas/interface/pc-ranking.jpg) |
| ![Mapa](capturas/interface/pc-mapa.jpg) | ![Ajustes](capturas/interface/pc-ajustes.jpg) |
| ![Tela inicial](capturas/interface/pc-inicio.jpg) | ![Patente nova](capturas/interface/pc-patente.jpg) |

**Celular deitado**

![Celular deitado](capturas/interface/celular-deitado.jpg)

**Celular em pé**

![Celular em pé](capturas/interface/celular-em-pe.jpg)

**Estas imagens não são capturas do Roblox.** O código do jogo rodou de verdade em um simulador, e um conversor pintou o resultado por cima de um render do mapa. O boneco de blocos e os nomes "Jogador101" só existem nas imagens de teste. No jogo aparece o avatar de quem está jogando.

## Abrir no Roblox Studio
1. Abra `mapas/gladiator-legacy-etapa-02.rbxl` e salve uma cópia. É o mapa natural da Etapa 01 com a interface dentro. Os mapas anteriores não mudaram.
2. Importe `interface/InterfaceImagens.glb` (aba Início > Importar).
3. Abra a barra de comandos e rode:

   ```lua
   require(game.ServerStorage.InterfaceInstalar:Clone())()
   ```

4. A Saída deve dizer **"Imagens ligadas: 9 de 9"**. Salve o lugar e aperte Play.
5. Para ver as plantas e montanhas, siga também [mapa-natural.md](mapa-natural.md), nesse mesmo arquivo.

Importar cria arquivos privados na conta Roblox de quem importa. Nada foi enviado até agora.

**Já montou o mapa em outro arquivo?** Insira `interface/GladiatorInterface.rbxm` em ServerStorage e rode:

```lua
require(game.ServerStorage.GladiatorInterface_Pacote.Instalar:Clone())()
```

Isso coloca cada parte no lugar e troca a versão antiga, se houver. Depois importe as imagens e rode a linha do passo 3.

**Se as imagens não ligarem:** envie os 9 arquivos de `interface/imagens/` pelo Asset Manager e cole os IDs em `ReplicatedStorage > GladiatorInterface > Imagens`. Enquanto falta imagem, [a interface funciona com o nome escrito](capturas/interface/pc-semimagem.jpg).

## O que funciona e o que é demonstração
| Parte | Situação |
|---|---|
| Equipar, favoritar, bloquear, atalhos, chamar e guardar pet | funciona, com validação no servidor |
| Ajustes e teclas | funcionam e ficam salvos |
| Estamina e corrida | funcionam, controladas pelo servidor |
| Poções | curam e dão estamina de verdade, com 8 s de recarga |
| Minimapa e mapa | posição real do jogador e das cidades |
| Fama, patente e ranking | prontos, mas **vazios até existir a partida PvP** |
| 32 itens, 6 pets e 2.450 moedas | **demonstração.** Todo jogador recebe ao entrar e nada disso é salvo |
| Habilidades | **só a recarga e o gasto de estamina.** Ainda não há golpe nem dano |
| Atributos dos itens e efeitos dos pets | **só aparecem na tela.** Ainda não mudam o combate |
| Roupa e arma no personagem | **não mudam.** Os modelos ainda não existem |
| Música, ambiente e efeitos | os volumes existem, mas **só há sons de interface** |

Para tirar a demonstração, mude `DEMONSTRACAO = false` no começo de `Catalogo`.

## Controles
| Ação | PC | Controle |
|---|---|---|
| Inventário, Equipamento, Pets | I, C, P | Select abre o Menu |
| Arena, Mapa, Ajustes | L, M, O | Select abre o Menu |
| Habilidades 1 a 4 | Q, R, F, G | Y, B, LB, RB |
| Acesso rápido 1 a 4 | 1, 2, 3, 4 | direcional: cima, direita, baixo, esquerda |
| Correr | Shift | apertar o analógico esquerdo |
| Fechar | a mesma tecla ou o botão Fechar | B |

As teclas do PC podem ser trocadas em Ajustes > Controles. No celular, a mesma tela muda o tamanho dos botões e o lado do acesso rápido.

## Conferir no notebook
- [ ] As 9 imagens ligam e aparecem sem borda preta.
- [ ] A câmera da tela inicial mostra o mapa carregado, sem buracos.
- [ ] As telas abrem, fecham e cabem em PC, celular deitado e em pé (aba Testar > Dispositivo).
- [ ] No celular de verdade: os dedos alcançam tudo e nada fica sob o recorte da tela.
- [ ] O personagem aparece e gira na tela de Equipamento.
- [ ] Os sons da interface tocam.
- [ ] Publicando em um lugar de teste e ligando "Enable Studio Access to API Services": os ajustes voltam ao entrar de novo. Sem isso, o jogo avisa "Modo sem salvamento".
- [ ] Desempenho no celular. **Nunca foi medido.**

Para testar a Arena antes de existir PvP, aperte Play, mude para a visão do servidor e rode na barra de comandos (também aceita `"derrota"` e `"dano"`):

```lua
game.ServerScriptService.GladiatorServidor.Testar:Fire("vitoria")
```

Esse atalho só existe dentro do Studio. Com o acesso às APIs ligado, as vitórias de teste entram no ranking desse lugar.

## Para as próximas etapas
| Quero | Como |
|---|---|
| Registrar o resultado de uma partida | no servidor: `require(GladiatorServidor.Arena).registrar(jogador, venceu)` |
| Mostrar um aviso | no servidor: `Rede.Aviso:FireClient(jogador, { titulo = "...", texto = "...", tipo = "info" })`. Tipos: `info`, `certo`, `erro`, `fama` |
| Criar um ponto de interação | um `ProximityPrompt` com `Style = Custom`. Com o atributo `Abre = "Arena"`, abre aquela tela |
| Mudar itens, pets, patentes ou recargas | `interface/comum/Catalogo.luau` |
| Mudar cores, letra ou sons | `interface/comum/Tema.luau` |

Uma vitória dá 25 de fama, mais 5 por vitória seguida, até 50. Uma derrota tira 10. Esses números são meus e ficam no começo de `Arena.luau`.

## Imagens
| Arquivo | Conteúdo | Tamanho |
|---|---|---|
| `molduras` | painéis, botões, faixas, 8 molduras de raridade, marcos do mapa | 1024 |
| `pedra`, `pergaminho` | texturas de fundo | 512 |
| `arsenal` | armas, escudos, armaduras e acessórios | 1024 |
| `reliquias` | artefatos, perks, poderes, materiais, receitas e poções | 1024 |
| `espiritos` | 8 pets e 8 patentes | 1024 |
| `categorias` | 12 categorias, moeda e fama | 1024 |
| `mapa` | mapa do mundo, feito com o relevo e os rios reais | 1024 |
| `logo` | logotipo | 1024 x 816 |

Ícones modelados no Blender, com os fontes em `interface/arte/`. IDs do Roblox: ainda não existem, porque nada foi enviado. A letra é a DenkOne, que já vem com o Roblox; foi a mais legível das [três comparadas](capturas/interface/comparacao-letras.png).

## Conferido aqui
**3.063 conferências automáticas, nenhuma falha.** O simulador usa a lista oficial de classes e propriedades do Roblox (versão 0.741).

- Todas as telas abertas e fechadas duas vezes em 8 aparelhos, também com a letra 30% maior e sem nenhuma imagem: nenhum texto cortado, nenhum botão fora da tela e nenhum alvo de toque menor que 44 px.
- Botões do celular: nada se encosta em 70 combinações de aparelho, lado e tamanho.
- Cada botão das telas apertado no PC, no celular deitado e em pé.
- Contraste medido na imagem de 90 telas: mínimo de 4,5 no texto normal e 3 no texto grande.
- Servidor: recusa item que o jogador não tem, espaço errado, item bloqueado, dados malformados e excesso de pedidos. O jogador não consegue pedir fama.
- Morrer e renascer, trocar teclas, arrastar item, girar a tela, falta de conexão e falha no salvamento.
- Mapa da Etapa 02: terreno e objetos iguais aos da Etapa 01.

**Nada disso rodou dentro do Roblox ainda.**

## Refazer
```bash
cd interface
lune run montar.luau                      # gera o .rbxm e o mapa da Etapa 02
testes/tudo.sh                            # todos os testes
FONTE_JOGO=DenkOne-Regular.ttf testes/capturas.sh   # imagens deste guia
python arte/pacote_ui.py                  # InterfaceImagens.glb
```
