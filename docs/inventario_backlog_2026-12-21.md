# Inventário do backlog, 21/12/2026

Fonte: `docs/backlog.md` na `main` (`fb872f10`), **67 itens**. O número é a posição do item na tabela. Substitui o inventário de 13/12, que contava 62: faltavam os 5 itens do pedido 53 (58 a 62), e por isso os números dele depois do 57 não valem mais.

"Parece feito" quer dizer que achei sinal no código ou no repositório, mas não rodei o item. "Aberto" é o que ainda pede trabalho. A V1.0 foi entregue em 15/12; tudo que está aberto é material da V2.0.

| Grupo | Itens | Quantos |
|---|---|---|
| Engenheiro, rádio e app do jogo | 41, 42, 43, 44, 45, 48, 52, 56, 57, 63, 64, 65, 66, 67 | 14 |
| App, telas e dados | 1, 3, 7, 11, 12, 14, 22, 31, 33, 34, 54 | 11 |
| Modelo 1, ML e pesquisa | 10, 15, 16, 17, 19, 24, 25, 26, 27, 28, 29, 30, 49, 50, 53, 55 | 16 |
| Biblioteca de estilos e base externa (pedido 53) | 58, 59, 60, 62 | 4 |
| Documentação e repositório | 4, 9, 37 | 3 |
| **Abertos** | | **48** |
| Parecem feitos (conferir e tirar) | 2, 5, 6, 13, 20, 35, 36, 46, 47, 51 | 10 |
| Fechados (podem sair da lista) | 8, 18, 21, 23, 32, 38, 39, 40, 61 | 9 |

## Engenheiro, rádio e app do jogo (14)

Os quatro últimos nasceram do teste de 13/12 e dependem de decisão do Eduardo antes de virar pedido.

- **41:** grade dos boxes e visuais do jogo sem confirmação visual do desenho.
- **42:** medir o FPS com o replay desligado.
- **43:** cores de perda, ganho e "melhor que a IA" no replay (amarelo, verde, roxo).
- **44:** controles no replay do app do Windows: pausa, quadro a quadro, próxima curva, velocidade de 0,5 a 2,0x.
- **45:** coach explicando a volta por texto, escrito por um modelo de linguagem, sem dizer nada que não foi medido. Exige ADR antes.
- **48:** custo de FPS de cada janela, sem medida limpa.
- **52:** a lista dos boxes não tem o estado "inválida"; o jogo tem `car.wheelsOutside`, mas ninguém grava.
- **56:** a volta ao vivo não guarda marcha nem força do freio.
- **57:** "freada leve" (depende do 56).
- **63:** desenhar a L2 no app do jogo, na pista original, com cores nossas (frear, aliviar, acelerar).
- **64:** variar o fecho das falas de erro; o "A curva pede" repete demais (`fala_do_erro`, `backend/core/engenheiro/incidente.py`).
- **65:** debriefing com referência visual, ligando a janela do replay da curva ao que o engenheiro fala.
- **66:** escolher o que analisar (uma volta, uma curva ou tudo). No "tudo": erros, grandes perdas, médias e pequenas. Falta definir os cortes em segundos.
- **67:** o lembrete some quando o piloto cumpre 3 de 3 vezes. Falta definir se são seguidas ou no total, e se ele volta quando o piloto deixar de cumprir.

## App, telas e dados (11)

- **1, 7:** geometria única no runtime (dois trechos deslocados ~11 m) e as duas projeções ao vivo da transição.
- **3:** horário do gravador 3 h adiantado (só a exibição).
- **11, 12:** duas pastas de gravações (repositório e app instalado, 90 sessões e 14 GB que o ML nunca viu) e 688 voltas válidas contra 122 no store.
- **14:** a IA de agosto fazia diferente da de hoje; não usar como referência.
- **22:** painel de evolução com o bloco "técnica".
- **31:** `/api/sessions` e a Coleta contam voltas de jeitos diferentes.
- **33:** código sem uso e métricas do painel de desempenho que dão sempre 0.
- **34:** reinício do jogo na volta 1 não muda o contador e não é detectado.
- **54:** o minimapa e a tela Volta usam o corredor antigo, o ML usa o novo (degrau de 1,64 m no fechamento do laço).

## Modelo 1, ML e pesquisa (16, quase tudo é trabalho futuro)

- **10, 27, 28, 29, 30:** a M1 não foi aprovada (skill de 0,20 contra a persistência em 0,5 s); o erro está nas curvas, pela velocidade lateral; o "não conclusivo" não funcionou; o `k_δ` de 0,304 rad tem uma batida no fim da sessão; a temperatura do pneu correlaciona com o resíduo (M2).
- **15, 16, 17, 19:** experimento controlado suspenso (5.862 voltas por condição) e as hipóteses da IA em níveis fracos, da variação natural do piloto e das variações controladas da peça D.
- **24:** o FastF1 3.4.0 não reconhece "LAP DELETED" sem tempo de volta.
- **25:** voltas antigas no treino do Modelo 1, num teste à parte.
- **26, 50:** nova busca evolutiva, só depois de uma M1 aprovada; antes dela, decidir a semente da geradora (reprovada) e o corredor (104 pontos acima de 15 m).
- **49:** a geradora reprovada no pedido 44 deixa o Modelo 1 sem linha aprendida que ganhe da mediana das voltas (1,474 m contra 1,540 m). Pede outro experimento e um ADR.
- **53:** zebra e pintura seguem na leitura par-ímpar do corredor, sem a conferência dos buracos do asfalto.
- **55:** 13 das 14 voltas da IA do treino da LSTM estão na sessão de 04/10.

## Biblioteca de estilos e base externa, do pedido 53 (4)

- **58:** o nível dos pilotos da base do Assetto Corsa Gym foi inferido pelo tempo de volta; pedir aos autores o mapa de cada código para o nível.
- **59:** o estilo pode estar misturado ao carro e ao simulador (40% das passagens minhas ficam "não conclusivas" no KNN). Gravar Eduardo e IA no Dallara F317 numa pista da base.
- **60:** 761 voltas completas nos `.ld` contra 927 na Tabela 1 do artigo; ler como os autores separam as voltas.
- **62:** a medida 9 usa o módulo do volante, porque o sinal do volante da base não foi conferido.

## Documentação e repositório (3)

- **4:** o `stash@{0}` de 19/08 ainda existe. A proposta é guardá-lo como tag `archive/stash-organizacao-3-visoes` e apagar.
- **9:** textos publicados que dizem "você" sobre voltas da IA (vídeo, apresentação, aula, documento "Dados de corrida e estilos" e ADR 0011). Era o único item aberto que mexia no que a banca lia; depois da entrega, entra na próxima rodada de documentação.
- **37:** quatro branches só no remoto, de outro histórico: `telemetria-ai`, `master`, `feat/analise-comparativa` e `recovery/restore-pre-cache-rollback`. Os `refs/pull/1` e `refs/pull/2` mantêm esse histórico público, e só o suporte do GitHub os apaga. Antes de apagar `telemetria-ai` e `master`, guardar como tag local.

## Parecem feitos (10): conferir e tirar

- **2:** alvos do `optimal.json`. O arquivo `optimal_line.py` ainda existe; conferir se o modo antigo do coach saiu.
- **5:** os dois documentos antigos já estão no git (`docs/integracao_ml_e_empacotamento.md` e `docs/phase16_dashboard_3_visoes.md`). Verificado hoje.
- **6:** `main` parada em 20/06. Resolvido: a `main` tem a V1.0 e `origin/main` e `develop` estão em `fb872f10`. Verificado hoje.
- **13, 35:** o app instalado antigo (0.5.0). A versão atual é a `0.9.0-engenheiro`, e a lista de instaladores mostra a `0.8.0` instalada; conferir se o instalador final saiu com as correções dos pedidos 18 e 40.
- **20:** freada emendada como medida (pedido 18). Há a medida em `backend/ml/comparison/evolution.py`.
- **36:** 39 branches locais já contidas. Resolvido hoje: apaguei 59 branches locais e 19 remotas contidas na `main` e removi as pastas de trabalho antigas. Restam `develop`, `etapa/engenheiro` e `etapa/modelo2-rodada-2` (pedido 42, parado, com 24 commits fora da `main`).
- **46:** nomes populares das curvas. O engenheiro usa nomes (`backend/core/engenheiro/nomes.py`).
- **47:** "Melhor da sessão" no lugar de "Melhor volta da sessão". A frase está em `backend/core/radio/texto.py`.
- **51:** placas de freada. O engenheiro já fala em placas e marcos (`marcos.py`, `ficha.py`).

## Fechados (9): podem sair da lista

- **8:** voltas da IA misturadas, resolvido para sessões novas.
- **18:** engasgo do `timestamp`, conferido sem mudança.
- **21:** unidade do `steerAngle` (fração do curso, ~0,30 rad por unidade).
- **23:** retreino da LSTM, feito e reprovado.
- **32, 38, 39, 40:** `recordings/` no `.gitignore`, voltas incompletas, numeração do rádio e o erro de laço do WebSocket.
- **61:** a C.3 do pedido 53 estava errada por arredondamento; as 2.016 passagens batem.

## Fora do backlog, vistos nas conversas recentes

Não entraram; diga quais entram.

- O app refaz o cache da pista (geometria do ML) quando a `fast_lane.ai` do jogo muda.
- A voz do resumo só sai com a janela "Rádio" aberta, e nada avisa o piloto.
- A janela do app de desenvolvimento procura `127.0.0.1:5173`, e a interface responde só em `localhost`.
- Avisos de traçado: manter, reduzir ou tirar (decisão do pedido 58).
- `ARCHITECTURE.md`, `QUICKSTART.md`, `INDEX.md`, `CHANGELOG.md` e `BRANCH_STATUS.md` descrevem as primeiras fases e não foram atualizados.
- Não há licença no repositório, que é público.
- Não há integração contínua; os testes rodam à mão.

## Estado de hoje, que não é backlog

- A pista original do jogo continua com a linha **L2** (pedido de 13/12). Voltar com `Desktop\backup-linha-interlagos-2026-12-13\restaurar.ps1`, com o jogo fechado. Até onde sei, a ABBA do engenheiro com a L2 ainda não foi dirigida.
- Os dados fora do git (gravações, `data/ml`, `data/externo`, linhas de teste) ficam só na pasta principal.
