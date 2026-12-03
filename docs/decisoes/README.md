# Registro de decisões (ADR)

Formato de Michael Nygard: **Título, Status, Contexto, Decisão, Consequências.** Uma decisão por arquivo, numerada. Uma decisão nunca é apagada. Quando muda, um novo ADR a substitui e o antigo recebe o status "substituída por NNNN".

| nº | decisão | status |
|---|---|---|
| [0001](0001-processo-de-desenvolvimento.md) | Processo de desenvolvimento com vários agentes | aceita; itens 2 e 3 substituídos por 0008 |
| [0002](0002-geometria-unica.md) | Uma única geometria oficial da pista | aceita; implementação em andamento, começando pelo coach (0013); emendada por 0025 |
| [0003](0003-convencao-sinal-lateral.md) | Convenção de sinal do deslocamento lateral | aceita; implementada |
| [0004](0004-simulador-nao-estima-ganho-local.md) | O simulador não estima ganho de tempo local | aceita; o caminho para um modelo físico novo está no 0017 |
| [0005](0005-estimador-empirico-e-predicao-seletiva.md) | Estimador empírico de ganho e predição seletiva | aceita; Fase 2b |
| [0006](0006-protocolo-de-validacao.md) | Protocolo de validação dos estimadores | aceita |
| [0007](0007-versionamento-de-dados.md) | Versionamento de dados sem DVC, por enquanto | aceita; atualização de 17/11 (pedido 54): as sessões aceitas com margem no store v2 (até 2,0 ms); atualização de 18/11: a linha do jogo em 1,601 m a partir de 31/10 (o CSP 0.3.1, causa provável, não confirmada) |
| [0008](0008-uma-sessao-de-implementacao.md) | Uma única sessão de implementação por vez | aceita |
| [0009](0009-alvos-do-coach-e-tracado-otimizado.md) | O traçado otimizado não vira alvo do coach enquanto for mais lento que voltas reais | aceita |
| [0010](0010-fase-2b-ajustada-pelos-artigos.md) | Fase 2b ajustada pela leitura dos artigos | aceita; complementa 0005 |
| [0011](0011-resultado-fase-2b-e-experimento-controlado.md) | Dados observacionais não medem o efeito das instruções de controle; próximo passo é o experimento controlado | aceita |
| [0012](0012-coach-diferenca-medida-nao-ganho-prometido.md) | O coach mostra diferença medida contra uma volta real, não "ganho possível" pela soma dos melhores trechos | aceita; refina 0004; referência padrão refinada por 0016 |
| [0013](0013-coach-primeiro-na-geometria-oficial.md) | O coach é o primeiro a usar a geometria oficial, e o modelo dele sai da posição no mundo | aceita; implementa parte do 0002 |
| [0014](0014-origem-das-voltas-humano-ou-ia.md) | Toda volta tem origem: humano, IA ou desconhecida | aceita |
| [0015](0015-equipamento-atual-do-piloto.md) | O modelo do piloto usa só voltas com o equipamento atual | aceita; complementa 0014 |
| [0016](0016-coach-na-fase-de-aprendizado.md) | Na fase de aprendizado, a referência padrão do coach é a volta da IA | aceita; refina 0012; enquadrada por 0018 |
| [0017](0017-modelo-fisico-do-carro.md) | Modelo físico do carro: carro e piloto separados, construído por etapas junto do que já roda | aceita |
| [0018](0018-dois-modelos-e-fontes-de-treino.md) | Dois modelos, previsão e correção; a volta da IA é uma fonte de treino, não o alvo | aceita; item 3 refinado por 0019 |
| [0019](0019-f1-tracado-de-referencia-2023-25.md) | A F1 entra no Modelo 1 como um traçado de referência único da época 2023–25 | aceita; refina 0018 |
| [0020](0020-realidade-aumentada-app-lua-do-csp.md) | Realidade aumentada no Assetto Corsa: um app Lua do CSP, numa pasta própria do jogo | aceita (pedido 31); item 4 refinado por 0021 |
| [0021](0021-radio-que-analisa-as-voltas-e-minimapa.md) | O rádio analisa as voltas e diz onde e por que o piloto perde tempo; o app do jogo ganha um minimapa | aceita (pedido 35); refina 0020 |
| [0022](0022-validacao-da-m1-modelo-do-carro.md) | Validação da M1: como o modelo do carro para a frente é aprovado, e com que relógio | aceita (pedido 37); complementa 0006 e 0017 |
| [0023](0023-modelo-2-quatro-pecas-ia-e-piloto.md) | Modelo 2: as quatro peças para achar o erro, a técnica e o estilo, nas voltas da IA e do piloto | aceita (pedido 38); refina 0018; emenda de 02/12 (pedido 53): a regra da reconferência dos números da monografia no store atual |
| [0024](0024-m1-geometria-medida-pela-telemetria.md) | M1: a geometria do carro medida pela telemetria do jogo | aceita (pedido 39); refina 0022 e a seção 1.4 da M1 |
| [0025](0025-corredor-pela-borda-da-superficie.md) | O corredor do Modelo 1 vai pela borda da superfície, com um `corridor_id` à parte | aceita (pedido 44); emenda 0002 |
| [0026](0026-retreino-da-lstm-geradora.md) | Retreino da LSTM geradora: a régua e os critérios | aceita (pedido 44); adapta 0006; refina 0018 e 0019; resultado: reprovado, sem a F1 |
| [0027](0027-o-que-o-radio-diz-e-por-que.md) | O que o rádio diz, em que ordem e por quê | aceita (pedido 45); complementa 0012, 0020 e 0021; decisões do Eduardo de 12/11: o resumo em 8,0 s e toda diferença diz contra quem |
| [0028](0028-m1-v2.md) | M1 v2: o pneu com sensibilidade à carga e pico, as quatro rodas, e o resultado final do Modelo 1 | aceita (pedido 46); refina 0017 e 0022; mantém 0009; resultado: v2 reprovada (0,487 contra 0,50), linhas geradas abaixo da IA no medidor |
| [0029](0029-linha-gerada-dirigida-pela-ia-do-jogo.md) | A linha gerada dirigida pela IA do jogo: a cópia da pista com a linha trocada e o cronômetro como medidor | aceita (pedido 47); refina 0028; mantém 0009 e 0025; resultado: C3 e C4 "não conclusivo (deriva)" (+0,58 e +0,48 s contra a IA; a codificação custa +2,1 s no jogo) |
| [0030](0030-modelo1-por-trecho.md) | O Modelo 1 por trecho: onde a linha gerada ganha e perde no jogo, e a referência de cada trecho | aceita (pedido 49); refina 0029; mantém 0009; resultado: candidatas a validar no jogo na C06 e na C09 (C3 e C4) e na C13 (C4); a referência de todos os trechos continua a linha da IA |
| [0031](0031-linha-do-projeto.md) | A linha do projeto: uma linha dos algoritmos do TCC com a meta da volta mais rápida da IA, a codificação nova e o medidor calibrado | aceita (pedido 50); refina 0029 e 0030; usa 0028, item 10; emenda 13 (o raio do C0 pela curvatura de 12 m, 10%); resultado: a L2 (a busca) atingiu a meta (1:24,552 contra 1:24,766 e 1:24,670 dos C0 vizinhos) e virou a referência por trecho; a L1 (a montagem) não (+0,44 s) |
| [0032](0032-referencia-do-app-e-a-volta-do-modelo.md) | A referência do app é a volta do modelo: "Volta de referência" (a volta do Modelo 1, a padrão) e "Sua melhor volta"; a volta da IA do jogo sai do app | aceita (pedido 51); substitui a `volta_ia` como referência (0009 e 0016); usa 0029 e 0031 |
| [0034](0034-biblioteca-de-estilos.md) | A biblioteca de estilos: a clusterização das passagens por tipo de curva (*k-means* e mistura gaussiana, *k* de 2 a 6), os critérios de aceitação (silhueta, Jaccard por piloto, tamanho, não é nível, sessão nem carro) e o KNN validado deixando um piloto de fora | aceita (pedido 53); refina 0023, item 3; usa 0014, 0015 e 0032; emenda de 28/11 (o nível pelo tempo, os A_* como um piloto); resultado: grupos aceitos só em 2 de 5 tipos de curva (lenta com raio de 50 a 150 m e rápida, ambos com estrutura fraca), nenhum "nível de desempenho", KNN aceito nos dois; nas outras curvas, nenhum grupo de estilo |
| [0035](0035-avaliacao-do-aprendizado.md) | A avaliação do aprendizado: os detalhes do protocolo (sem nenhum retorno do sistema na linha de base e na retenção, com o app do jogo fora da pasta; a prática no escopo de uma curva; o preset conferido pelo `race.ini` e o `assists.ini`; as 10 voltas que contam; os 14 trechos contra a volta do modelo; o bootstrap com semente 55; o ganho relativo para comparar instruídas e controle) | aceita (pedido 55); usa 0014, 0015, 0030, 0032 e 0033; emenda de 03/12: todas as voltas completas (a conta principal) e a consistência (a taxa de voltas limpas); emenda de 03/12, 14h20: uma linha de base (a 2 opcional) e o desempenho com o engenheiro ligado (a mediana das voltas completas, as voltas na faixa) |
