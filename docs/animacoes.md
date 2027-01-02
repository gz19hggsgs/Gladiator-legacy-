# Animações dos equipamentos (Etapa 04)

767 animações para os 50 equipamentos, feitas com as skills roblox-animacao-rig e roblox-vfx-personalizado do luisgroblox. Cada categoria tem movimento próprio, e cada arma tem o seu: peso, alcance, ritmo e combo mudam de uma para a outra. Nada aqui dá dano: o combate é outra etapa.

![Espadas, katanas, duplas, machados, adagas, foices, lanças e alabardas](capturas/animacoes/golpes-1.jpg)

![Martelos, maças, arcos, bestas, cajados, grimórios, manoplas, garras, chicotes e escudos](capturas/animacoes/golpes-2.jpg)

Os vídeos ficam em [`docs/capturas/animacoes`](capturas/animacoes). Comece por [`1-destaques.mp4`](capturas/animacoes/1-destaques.mp4).

As imagens e os vídeos saem do **mesmo código Luau que roda no jogo**, com os modelos originais, em um visualizador fora do Roblox. Não são capturas do Studio: a luz e o material de lá serão outros.

## Como levar para o Roblox Studio

Os equipamentos da Etapa 03 precisam estar instalados antes ([guia](equipamentos.md)).

1. Clique com o botão direito em `ServerStorage` > **Inserir do arquivo** e escolha [`GladiatorAnimacoes.rbxm`](../animacoes/GladiatorAnimacoes.rbxm).
2. Na **barra de comandos**, rode:

```lua
require(game.ServerStorage.AnimacoesInstalar:Clone())()
```

3. Aperte **Play**. Para pegar uma arma sem usar a interface, mude a visão de **Cliente** para **Servidor** e rode:

```lua
local Arsenal = require(game.ServerScriptService.GladiatorArsenal.Arsenal)
Arsenal.equipar(game.Players:GetPlayers()[1].Character, "MarteloColosso")
```

Nenhuma animação é publicada na sua conta: as poses vêm dentro do arquivo e são tocadas por script. Por isso não aparecem no editor de animação do Studio.

## Controles

| Ação | PC | Controle | Celular |
|---|---|---|---|
| Golpe leve; repetir faz o combo | clique | R2 | Atacar |
| Golpe pesado | segurar o clique | segurar R2 | segurar Atacar |
| Arco e besta: mirar e disparar | segurar e soltar | segurar e soltar R2 | segurar e soltar Atacar |
| Defender; bater durante a defesa vira contra-ataque | segurar X | segurar L2 | segurar Defender |
| Sacar e guardar | T | R3 | Arma |
| Inspecionar | B | | |
| Recarregar | V | | |

## O que cada categoria faz

| Categoria | Jeito de mover | Combo |
|---|---|---|
| Espadas | cortes curtos e rápidos, outra mão livre ou com escudo | 3 e 4 golpes |
| Espadas grandes | corpo inteiro leva a lâmina, golpes de cima | 3 e 4 golpes |
| Katanas | saque rápido, cortes precisos, base baixa | 4 e 5 golpes |
| Lâminas duplas | as duas mãos alternam e cruzam juntas | 4 e 5 golpes |
| Machados | golpe pesado de ombro, puxada no retorno | 3 e 4 golpes |
| Machados duplos | giros largos com as duas mãos | 3 e 4 golpes |
| Adagas | estocadas rápidas, passos curtos, pegada invertida | 5 golpes |
| Foices | arcos amplos que varrem a frente | 3 e 5 golpes |
| Lanças | estocadas longas e giro do cabo | 4 e 5 golpes |
| Alabardas | varredura longa e queda de cima | 3 e 4 golpes |
| Martelos | sobe devagar, desce com tudo, racha o chão | 3 e 4 golpes |
| Maças | pancadas de uma mão com balanço | 3 e 4 golpes |
| Arcos | corda puxada em V até o peito, mira livre | 3 e 4 golpes |
| Bestas | apoio no ombro, coice e recarga com manivela | 3 golpes |
| Cajados | giros e conjuração com a ponta acesa | 3 e 4 golpes |
| Grimórios | livro abre e flutua, círculo dourado, fecha no fim | 3 e 4 golpes |
| Manoplas | boxe pesado: jab, cruzado, gancho, soco no chão | 3 e 4 golpes |
| Garras | arranhões rápidos e saltos | 4 e 5 golpes |
| Chicotes | o corpo do chicote ondula gomo a gomo e estala | 3 e 4 golpes |
| Escudos | empurrão, batida de borda e proteção | 3 e 4 golpes |

Todas têm também: sacar, guardar, repouso, guarda, andar, correr, saltar, cair, pousar, golpe pesado, defesa, bloqueio, contra-ataque e inspeção. Arcos e bestas têm mirar, disparar e recarregar. As 10 peças de armadura têm vestir, tirar, inspecionar e exibir.

## Como funciona

- **Passagem de uma animação para outra:** o tempo da mistura depende da distância entre as duas poses, e cada junta continua girando para o mesmo lado. O combo emenda na hora certa de cada golpe.
- **Mãos no cabo:** a segunda mão é levada até o cabo a cada quadro, então funciona em personagem alto, baixo ou largo.
- **Arma guardada:** nas costas ou na cintura, com as animações normais do Roblox. Manoplas e garras somem quando guardadas.
- **Espada e escudo juntos:** seis armas de uma mão aceitam escudo no outro braço.
- **Outros jogadores** veem tudo: o servidor confere o nome da animação, limita a quantidade de pedidos e avisa os demais. Quem entra no meio já vê a arma certa.
- **Efeitos:** rachadura, poeira, flecha, círculo dourado do grimório e 13 magias, montados com peças simples, sem imagem para importar. No celular saem mais leves. Com "reduzir movimento" ligado, a tela não treme.
- **Corpo R6:** a arma aparece na mão, mas o personagem fica com as animações normais do Roblox. Use R15.

## Ligar o combate depois

Cada golpe avisa o instante do impacto. `Arsenal.toca(personagem, "bloqueio")` mostra a reação de quem defendeu. O dano deve ser calculado no servidor; as animações só desenham.

## O que foi testado e o que falta

| Conferido aqui | Resultado |
|---|---|
| Pose do código do jogo comparada com a calculada, em 8.585 poses | 0 fora do limite (pior diferença 0,18 stud, na ponta de uma arma girando) |
| Partida simulada: equipar, combo, pesado, defesa, mira, recarga, renascer, outro jogador, pedidos falsos, celular, corpos de outros tamanhos | 272 conferências, 0 falhas |
| Os 50 equipamentos em todas as animações, um por um | nenhum erro, nenhum efeito sobrando |

O simulador imita o Roblox, mas não é ele. Falta conferir no Studio: a aparência com a luz do jogo, o toque em um celular de verdade e o desempenho com muitos jogadores.

## Pastas

| Caminho | Conteúdo |
|---|---|
| `animacoes/fonte/` | coreografia e cálculo das poses (Python) |
| `animacoes/studio/` | código do jogo; `Dados/` tem as poses de cada equipamento |
| `animacoes/previa/` | gera as folhas e os vídeos |
| `animacoes/testes/` | `tudo.sh` roda a bateria inteira |
