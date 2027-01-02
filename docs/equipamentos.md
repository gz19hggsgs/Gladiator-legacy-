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

261.284 triângulos somando os 50; de 2.546 a 8.126 por equipamento.

### Espadas de uma mão

![Espadas de uma mão](capturas/equipamentos/01-espadas-de-uma-mao.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Gládio do Recruta](../equipamentos/biblioteca/01-espadas-de-uma-mao/GladioRecruta) (`GladioRecruta`) | Medieval romano | 1,4 x 3,9 x 0,7 | 3.206 | nenhum |
| [Kopesh do Sol Alado](../equipamentos/biblioteca/01-espadas-de-uma-mao/KopeshSol) (`KopeshSol`) | Mitologia egípcia | 2,2 x 4,3 x 0,6 | 4.537 | poeira de luz |

### Espadas de duas mãos

![Espadas de duas mãos](capturas/equipamentos/02-espadas-de-duas-maos.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Lâmina do Primeiro Gladiador](../equipamentos/biblioteca/02-espadas-de-duas-maos/LaminaPrimeiro) (`LaminaPrimeiro`) | Divino, mitologia grega | 2,8 x 6,6 x 0,9 | 6.025 | runas |
| [Mandíbula do Leviatã](../equipamentos/biblioteca/02-espadas-de-duas-maos/MandibulaLeviata) (`MandibulaLeviata`) | Fantasia marinha | 2,2 x 6,8 x 0,8 | 5.438 | poeira de luz |

### Katanas

![Katanas](capturas/equipamentos/03-katanas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Katana Lunar](../equipamentos/biblioteca/03-katanas/KatanaLunar) (`KatanaLunar`) | Oriental, lunar | 1,6 x 6,5 x 0,8 | 5.751 | cintilação |
| [Katana do Oni Selado](../equipamentos/biblioteca/03-katanas/KatanaOni) (`KatanaOni`) | Oriental, demoníaco | 1,9 x 6,4 x 0,9 | 6.136 | brasas, fumaça |

### Espadas duplas

![Espadas duplas](capturas/equipamentos/04-espadas-duplas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Asas da Fênix](../equipamentos/biblioteca/04-espadas-duplas/AsasFenix) (`AsasFenix`) | Mitológico, fogo | 4,0 x 4,6 x 0,4 | 6.454 | brasas |
| [Irmãs de Jade](../equipamentos/biblioteca/04-espadas-duplas/IrmasJade) (`IrmasJade`) | Oriental, chinês | 3,8 x 4,8 x 0,4 | 6.312 | nenhum |

### Machados

![Machados](capturas/equipamentos/05-machados.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Machado Crescente](../equipamentos/biblioteca/05-machados/MachadoCrescente) (`MachadoCrescente`) | Medieval, anão | 2,5 x 4,4 x 0,6 | 4.594 | poeira de luz |
| [Machado Raiz-Viva](../equipamentos/biblioteca/05-machados/MachadoRaiz) (`MachadoRaiz`) | Fantasia, floresta | 2,1 x 4,3 x 0,7 | 3.727 | pétalas |

### Machados duplos

![Machados duplos](capturas/equipamentos/06-machados-duplos.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Machadinhas dos Corvos Gêmeos](../equipamentos/biblioteca/06-machados-duplos/MachadinhasCorvo) (`MachadinhasCorvo`) | Mitologia nórdica, gótico | 4,6 x 3,3 x 0,4 | 5.204 | penas |
| [Lábris do Minotauro](../equipamentos/biblioteca/06-machados-duplos/LabrisMinotauro) (`LabrisMinotauro`) | Mitologia grega | 5,0 x 3,6 x 0,9 | 7.970 | nenhum |

### Adagas

![Adagas](capturas/equipamentos/07-adagas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Presa da Serpente](../equipamentos/biblioteca/07-adagas/PresaSerpente) (`PresaSerpente`) | Fantasia, veneno | 0,8 x 3,1 x 0,5 | 2.546 | gotas |
| [Espinho da Rosa](../equipamentos/biblioteca/07-adagas/EspinhoRosa) (`EspinhoRosa`) | Medieval nobre | 1,7 x 3,2 x 0,6 | 3.149 | pétalas |

### Foices

![Foices](capturas/equipamentos/08-foices.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Foice do Barqueiro](../equipamentos/biblioteca/08-foices/FoiceBarqueiro) (`FoiceBarqueiro`) | Mitologia grega, espectral | 3,9 x 7,0 x 0,7 | 5.225 | almas |
| [Foice Louva-a-Deus Orquídea](../equipamentos/biblioteca/08-foices/FoiceLouva) (`FoiceLouva`) | Fantasia, inseto e flor | 3,5 x 7,7 x 0,7 | 4.505 | poeira de luz |

### Lanças

![Lanças](capturas/equipamentos/09-lancas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Lança da Tempestade](../equipamentos/biblioteca/09-lancas/LancaTempestade) (`LancaTempestade`) | Mitológico, céu | 1,9 x 7,6 x 0,8 | 3.709 | raio, gotas |
| [Lança do Dragão de Bambu](../equipamentos/biblioteca/09-lancas/LancaBambu) (`LancaBambu`) | Oriental, festa do dragão | 1,4 x 7,6 x 1,0 | 5.728 | cintilação |

### Alabardas

![Alabardas](capturas/equipamentos/10-alabardas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Alabarda da Guarda Real](../equipamentos/biblioteca/10-alabardas/AlabardaReal) (`AlabardaReal`) | Medieval, Valdora | 2,6 x 7,6 x 0,6 | 4.666 | cintilação |
| [Alabarda do Sol de Obsidiana](../equipamentos/biblioteca/10-alabardas/AlabardaObsidiana) (`AlabardaObsidiana`) | Mitologia mesoamericana | 3,4 x 7,6 x 0,7 | 6.695 | poeira de luz |

### Martelos de guerra

![Martelos de guerra](capturas/equipamentos/11-martelos-de-guerra.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Martelo do Colosso](../equipamentos/biblioteca/11-martelos-de-guerra/MarteloColosso) (`MarteloColosso`) | Fantasia, golem | 2,4 x 5,2 x 1,6 | 4.826 | brasas |
| [Martelo Taiko do Trovão](../equipamentos/biblioteca/11-martelos-de-guerra/MarteloTaiko) (`MarteloTaiko`) | Oriental, deus do trovão | 2,8 x 6,0 x 1,8 | 7.684 | raio |

### Maças

![Maças](capturas/equipamentos/12-macas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Estrela-d'Alva](../equipamentos/biblioteca/12-macas/EstrelaAlva) (`EstrelaAlva`) | Medieval celestial | 1,7 x 4,3 x 1,7 | 4.906 | cintilação |
| [Clava do Ciclope](../equipamentos/biblioteca/12-macas/ClavaCiclope) (`ClavaCiclope`) | Mitologia grega, bruto | 1,7 x 4,7 x 1,5 | 4.461 | nenhum |

### Arcos

![Arcos](capturas/equipamentos/13-arcos.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Arco Espiritual](../equipamentos/biblioteca/13-arcos/ArcoEspiritual) (`ArcoEspiritual`) | Fantasia, Eldoria | 3,2 x 6,0 x 0,9 | 3.914 | folhas |
| [Arco do Milésimo Tsuru](../equipamentos/biblioteca/13-arcos/ArcoTsuru) (`ArcoTsuru`) | Oriental, origami | 4,0 x 6,4 x 0,7 | 4.621 | papéis |

### Bestas

![Bestas](capturas/equipamentos/14-bestas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Besta do Patriarca de Ironhold](../equipamentos/biblioteca/14-bestas/BestaAna) (`BestaAna`) | Anão, mecânico | 4,4 x 2,4 x 3,5 | 5.917 | fumaça |
| [Besta de Serket](../equipamentos/biblioteca/14-bestas/BestaEscorpiao) (`BestaEscorpiao`) | Mitologia egípcia | 4,2 x 3,4 x 3,4 | 6.068 | gotas |

### Cajados

![Cajados](capturas/equipamentos/15-cajados.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Cajado Astrolábio](../equipamentos/biblioteca/15-cajados/CajadoAstrolabio) (`CajadoAstrolabio`) | Fantasia, astronomia | 2,1 x 7,4 x 1,7 | 4.934 | poeira de luz, cintilação |
| [Cajado do Ninho do Dragonete](../equipamentos/biblioteca/15-cajados/CajadoDragonete) (`CajadoDragonete`) | Druida | 2,5 x 7,2 x 1,7 | 6.554 | fumaça |

### Grimórios

![Grimórios](capturas/equipamentos/16-grimorios.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Grimório Devorador](../equipamentos/biblioteca/16-grimorios/GrimorioDevorador) (`GrimorioDevorador`) | Fantasia sombria | 2,6 x 2,7 x 1,7 | 4.639 | runas |
| [Livro dos Mundos](../equipamentos/biblioteca/16-grimorios/LivroMundos) (`LivroMundos`) | Encantado, livro vivo | 3,0 x 2,2 x 2,3 | 4.160 | cintilação, poeira de luz |

### Manoplas

![Manoplas](capturas/equipamentos/17-manoplas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Punhos do Vulcão](../equipamentos/biblioteca/17-manoplas/PunhosVulcao) (`PunhosVulcao`) | Fantasia, basalto | 5,3 x 2,1 x 1,7 | 3.928 | brasas, fumaça |
| [Patas do Leão de Nemeia](../equipamentos/biblioteca/17-manoplas/PatasNemeia) (`PatasNemeia`) | Mitologia grega | 5,8 x 2,3 x 1,5 | 6.506 | nenhum |

### Garras

![Garras](capturas/equipamentos/18-garras.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Garras do Tigre Branco](../equipamentos/biblioteca/18-garras/GarrasTigre) (`GarrasTigre`) | Mitologia chinesa | 4,9 x 3,4 x 1,6 | 8.126 | nenhum |
| [Garras da Mãe Morcego](../equipamentos/biblioteca/18-garras/GarrasMorcego) (`GarrasMorcego`) | Gótico, cristal | 5,1 x 3,3 x 1,8 | 6.154 | onda de som |

### Chicotes

![Chicotes](capturas/equipamentos/19-chicotes.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Vinha Carnívora](../equipamentos/biblioteca/19-chicotes/VinhaCarnivora) (`VinhaCarnivora`) | Fantasia, planta | 2,9 x 6,5 x 1,1 | 5.515 | gotas |
| [Espinha do Wyrm](../equipamentos/biblioteca/19-chicotes/EspinhaWyrm) (`EspinhaWyrm`) | Espectral, gelo | 2,8 x 6,2 x 1,2 | 6.910 | fumaça |

### Escudos

![Escudos](capturas/equipamentos/20-escudos.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Escudo de Stonehaven](../equipamentos/biblioteca/20-escudos/EscudoStonehaven) (`EscudoStonehaven`) | Medieval nórdico | 3,5 x 4,1 x 1,5 | 4.358 | nenhum |
| [Escudo Dracônico](../equipamentos/biblioteca/20-escudos/EscudoDraconico) (`EscudoDraconico`) | Fantasia, dragão | 3,3 x 4,2 x 1,3 | 5.679 | só luz |

### Capacetes

![Capacetes](capturas/equipamentos/21-capacetes.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Elmo do Gladiador](../equipamentos/biblioteca/21-capacetes/ElmoGladiador) (`ElmoGladiador`) | Romano, murmilo | 2,0 x 2,4 x 2,6 | 3.438 | nenhum |
| [Kabuto do Oni Carmesim](../equipamentos/biblioteca/21-capacetes/KabutoOni) (`KabutoOni`) | Oriental, samurai | 2,5 x 2,5 x 2,1 | 5.530 | fumaça |

### Peitorais

![Peitorais](capturas/equipamentos/22-peitorais.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Peitoral de Bronze](../equipamentos/biblioteca/22-peitorais/PeitoralBronze) (`PeitoralBronze`) | Romano, couraça | 4,3 x 2,8 x 1,7 | 5.207 | nenhum |
| [Dou do Oni Carmesim](../equipamentos/biblioteca/22-peitorais/DouOni) (`DouOni`) | Oriental, samurai | 5,1 x 2,5 x 1,7 | 7.270 | nenhum |

### Calças

![Calças](capturas/equipamentos/23-calcas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Calças do Arenário](../equipamentos/biblioteca/23-calcas/CalcasArenario) (`CalcasArenario`) | Romano, popular | 2,5 x 1,5 x 1,5 | 2.894 | nenhum |
| [Hakama do Oni Carmesim](../equipamentos/biblioteca/23-calcas/HakamaOni) (`HakamaOni`) | Oriental, samurai | 2,5 x 1,7 x 1,6 | 4.954 | nenhum |

### Botas

![Botas](capturas/equipamentos/24-botas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Grevas de Ferro](../equipamentos/biblioteca/24-botas/GrevasFerro) (`GrevasFerro`) | Romano, touro | 2,2 x 1,9 x 1,6 | 5.068 | nenhum |
| [Suneate do Oni Carmesim](../equipamentos/biblioteca/24-botas/SuneateOni) (`SuneateOni`) | Oriental, samurai | 2,3 x 2,0 x 1,5 | 6.518 | nenhum |

### Luvas

![Luvas](capturas/equipamentos/25-luvas.jpg)

| Equipamento | Estilo | Studs (L x A x P) | Triângulos | Efeito de repouso |
|---|---|---|---|---|
| [Braçadeiras de Couro](../equipamentos/biblioteca/25-luvas/BracadeirasCouro) (`BracadeirasCouro`) | Romano, recruta | 4,4 x 1,8 x 1,5 | 3.314 | nenhum |
| [Kote do Oni Carmesim](../equipamentos/biblioteca/25-luvas/KoteOni) (`KoteOni`) | Oriental, samurai | 5,1 x 2,2 x 1,5 | 5.654 | nenhum |
