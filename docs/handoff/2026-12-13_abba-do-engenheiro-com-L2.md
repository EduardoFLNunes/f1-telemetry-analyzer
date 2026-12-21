# ABBA do engenheiro com a L2: mudança registrada ANTES da coleta

Escrito em 13/12/2026, por volta de 12h15, antes de qualquer bloco. Decisão do Eduardo no chat ("Não, ABBA com L2"), contra a recomendação do Claude de usar a linha original.

## O que muda em relação ao roteiro do pedido 59, Parte E, e ao ADR 0037
1. A pista `vhe_interlagos` está com a linha L2 na `fast_lane.ai` (sha256 4e9f125094c08a95), e o **Ctrl+I fica ligado nos quatro blocos** (A1, B1, B2, A2).
2. Os dados vão para `Desktop\f1-abba-L2\data` (e não para `data\recordings` do projeto). A pasta começa sem registro anterior do engenheiro, então não há foco herdado de outra sessão.

Ficam iguais: a ordem, o que é cada bloco (A: rádio e minimapa, engenheiro desligado; B: ligado), 8 voltas limpas em até 15 min, 5 min de pausa, as chaves (iniciante, inteira), o preset, o clima e as contas (ADR 0037, item 5).

## O que isso significa para o resultado
- A diferença A contra B mede o engenheiro **somado à linha L2 visível**, e não o engenheiro sozinho sem linha.
- Não se compara com a ABBA de 10/12.
- Antes deste registro, o Eduardo dirigiu a sessão de teste das 11h05 com a L2 na pista (`Desktop\f1-sessao-L2`); ela não entra na conta.

## Roteiro
1. Jogo fechado. Abrir o backend uma vez só:
   `powershell -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-abba-L2\iniciar.ps1`
2. No jogo (`vhe_interlagos`, gp, rss_formula_rss_3_v6_2026, acerto padrão, seco, `sol_04_windy`, pista 29 °C, ar 26 °C, `SUN_ANGLE=-16`): janelas Rádio, Minimapa e Engenheiro abertas, e **Ctrl+I**. Nunca o Ctrl+C.
3. A1 e A2: "Engenheiro desligado" na janela, antes da volta de saída. B1 e B2: ligado.
4. Depois da volta de saída, conferir a pasta nova em `Desktop\f1-abba-L2\data\recordings`. Se não aparecer, parar.
5. Sair do jogo entre os blocos, 5 min de pausa. Depois de A2, fechar o backend e deixar o engenheiro ligado.
6. Dizer "terminei a ABBA do engenheiro", com o que pede a seção "O que você me diz quando terminar" do roteiro do pedido 59.

## Depois
Restaurar a linha original (jogo e backend fechados):
`powershell -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\backup-linha-interlagos-2026-12-13\restaurar.ps1`
