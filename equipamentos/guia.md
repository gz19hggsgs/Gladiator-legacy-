# Equipamentos (Etapa 03)

50 modelos, dois por categoria, feitos no Blender com a skill roblox-modelagem-detalhada do luisgroblox. Os efeitos seguem a skill roblox-vfx-personalizado. Esta etapa é só aparência: não tem golpe, dano nem habilidade, e nada foi colocado no mapa nem na interface.

![Os 50 equipamentos](capturas/equipamentos/todos.jpg)

| Conjunto do Arenário | Conjunto do Oni Carmesim |
|---|---|
| ![Frente e costas](capturas/equipamentos/conjunto-arenario.jpg) | ![Frente e costas](capturas/equipamentos/conjunto-oni.jpg) |

As imagens são renders do Blender com os mesmos arquivos `.glb` que vão para o Studio, colocados no boneco com a mesma conta de encaixe usada no jogo. As partículas foram simuladas a partir das receitas reais. Não são capturas do Roblox: a luz de lá será outra.

## Como levar para o Roblox Studio

1. Faça uma cópia do lugar e abra no Studio. Em **Início > Importar**, escolha os 6 arquivos de [`equipamentos/pacotes`](../equipamentos/pacotes) e também [`EfeitosImagens.glb`](../equipamentos/efeitos/EfeitosImagens.glb), sem mudar as opções.
2. Clique com o botão direito em `ServerStorage` > **Inserir do arquivo** e escolha [`GladiatorEquipamentos.rbxm`](../equipamentos/GladiatorEquipamentos.rbxm).
3. Na **barra de comandos**, rode:

```lua
require(game.ServerStorage.EquipamentosInstalar:Clone())({ vitrine = true, limpar = true })
```

Os equipamentos prontos ficam em `ServerStorage.Equipamentos`, separados por categoria. `vitrine` monta uma sala de conferência na frente da câmera, com pedestais e bonecos; apague `Workspace.VitrineEquipamentos` quando terminar. `limpar` tira do mapa os pacotes que já foram usados.

Pode importar só alguns pacotes: o script monta o que encontrar e avisa o que falta. Rodar de novo só troca as cópias guardadas. Importar cria arquivos privados (malha e imagens) na sua conta Roblox.

## Como colocar em um personagem

Em um script do servidor. Para testar na barra de comandos com o jogo em Play, mude antes a visão de **Cliente** para **Servidor**, no topo do Studio:

```lua
local Encaixe = require(game.ReplicatedStorage.GladiatorEquipamentos.Encaixe)
local eu = game.Players:GetPlayers()[1].Character
Encaixe.usar(eu, "KatanaOni")          -- arma na mão certa; par, escudo e livro já sabem a deles
Encaixe.usar(eu, "KabutoOni")          -- armadura, manopla e garra: parte por parte do corpo
Encaixe.tirar(eu, "KabutoOni")         -- sem o nome, tira tudo
```

- **R15:** a armadura é dividida nas partes do corpo, então dobra junto com joelho e cotovelo, e se ajusta à altura do personagem. **R6** também funciona, com as peças presas ao braço, à perna e ao tronco inteiros.
- **Braço levantado:** besta e escudo têm um segundo encaixe. `Encaixe.segurar(eu, "BestaAna", "pronto")` deixa a besta mirando para a frente e o escudo em pé quando o braço está esticado.
- **Peças que se mexem** já vêm separadas, com junta no lugar certo: corda e flecha dos arcos, manivela da besta, anéis do astrolábio, capa do grimório e quatro gomos em cada chicote. Falta só animar.
- As calças vão até o joelho e as botas começam ali, para as duas vestirem juntas sem se atravessar.

Os nomes internos dos 13 equipamentos que já apareciam na interface são os mesmos do inventário (`GladioRecruta`, `KatanaLunar`, `ElmoGladiador` e outros), para ligar as duas partes depois.

## Efeitos de repouso

![Efeitos de perto, em fundo escuro e claro](capturas/equipamentos/efeitos.jpg)

Cada efeito conta a história da arma e fica no máximo em 24 partículas por equipamento. A aparência fica em `ReplicatedStorage.GladiatorEquipamentos.Efeitos`: `RECEITAS` diz como a partícula se comporta e `ITENS` diz onde sai, a cor e a quantidade.

- No celular, metade das partículas e nenhuma luz. Longe (90 studs), tudo desliga.
- A opção **Partículas** da tela de Ajustes também desliga estes efeitos. Quem pede menos movimento no Roblox não vê os raios piscando.
- 34 rastros de golpe já estão prontos e **desligados**. Quem fizer o combate só liga `Trail.Enabled` no começo do golpe e desliga no fim.

## O que tem em cada pasta

| Caminho | Conteúdo |
|---|---|
| `equipamentos/biblioteca/<categoria>/<Id>/` | `.glb`, `.fbx`, `texturas/`, `foto.jpg` e relatório de cada modelo |
| `equipamentos/biblioteca/catalogo.json` | nome, estilo, medidas, peças e encaixes dos 50 |
| `equipamentos/pacotes/` | os 6 arquivos para importar tudo de uma vez |
| `equipamentos/fonte/` | o código que modela cada peça; `gerar.sh --final <Id>` refaz uma |
| `equipamentos/studio/` | instalador, encaixe, efeitos, vitrine e testes |

## O que foi conferido e o que falta

Conferido aqui: todos os `.glb` foram relidos fora do Blender (malha, mapeamento, triângulos sem área, medidas, encaixes). Uma simulação fora do Studio rodou o instalador com a importação virada nas quatro direções e colocou os 50 equipamentos em personagens R15 normal, R15 menor e R6: mão certa, fio para o lado certo, nenhuma peça solta, celular, distância e limpeza.

Falta conferir no Studio de verdade: a importação, a cor com a luz do Roblox, os efeitos em movimento, o encaixe com as animações do jogo e o desempenho no celular.

## Catálogo

{TOTAL} triângulos somando os 50; de {MENOR} a {MAIOR} por equipamento.
