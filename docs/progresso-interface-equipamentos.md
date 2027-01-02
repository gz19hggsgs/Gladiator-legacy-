# Interface dos equipamentos: onde parou

Etapa 1 (animações) está pronta. A Etapa 2 (interface) está pela metade e a tela nova ainda não existe no jogo.

## Pronto
- Ícones dos 50 equipamentos, feitos dos modelos 3D: `interface/imagens/arsenal.png` até `arsenal4.png`.
- Arte roxa e dourada da referência: `realeza.png` e `couro.png`, com recortes em `comum/Recortes.luau`. Pedestal e elmo ficam em `arsenal4.png`.
- Catálogo dos 50 (nome, descrição, raridade, tipo, atributos): `comum/Equipamentos.luau`, gerado por `arte/gera_catalogo.py`. Números ilustrativos.
- Servidor: `servidor/Corpo.luau` põe no corpo o que está em uso; `Pedidos.luau` guarda sozinho o que não cabe junto (arma de duas mãos com escudo, garras com braçadeiras) e devolve um aviso mesmo quando deu certo.
- Simulador de testes lê três letras (DenkOne, Balthazar, Merriweather).
- `comum/Componentes/Realeza.luau`: botões, abas, molduras, casas da lista, placa de raridade e linha de atributo. Escrito, ainda **sem uso e sem teste**.

## Falta
1. `Componentes/Vitrine.luau`: personagem no pedestal, que veste o item e toca os movimentos (`GladiatorAnimacoes.Tocador` com `direto = true`, `Encaixe.usar`, `EfeitosGolpe`), e vitrine do item que gira. Acessórios do jogador precisam seguir o corpo quadro a quadro. Câmera: 9 graus para baixo, a 12,3 studs do pedestal (raio 3,14), igual ao desenho do pedestal.
2. `Telas/Arsenal.luau`, tela cheia "EQUIPAMENTOS": lista 3 por 4 à esquerda (abas Armas, Escudos, Armaduras, Acessórios; "Tipo" e "Filtros" abrem por cima da lista), personagem no centro com "Girar" e os movimentos, detalhes à direita com "Equipar" e "Comparar". No celular em pé: personagem em cima, lista ou detalhes embaixo.
3. `cliente/Inicio.client.luau`: camada que usa a faixa do topo, tecla C abre a tela nova, a antiga vira "Meu conjunto", atributos `TelaAberta`, `Tecla_*` e `MenosMovimento`, avisos de `GladiatorAnimacoes.Aviso`.
4. `Telas/Equipamento.luau` ("Meu conjunto"): falta o espaço `botas`; o manto passa para a coluna da arma e o pet para o canto do palco.
5. Mostrar o aviso que vem junto com "deu certo" (Inventário, Meu conjunto, Acesso rápido) e abrir o item em 3D a partir do Inventário.
6. Botões de toque "Atacar", "Defender" e "Arma" (`Polegar.luau`, evento `GladiatorAnimacoes.Comando`).
7. Testes de tudo, remontar `InterfaceImagens.glb` e `GladiatorInterface.rbxm`, guia, imagens e entrega.

Letra da tela nova: Balthazar nos textos e Merriweather nos números (o "1" da Balthazar parece um "I").
