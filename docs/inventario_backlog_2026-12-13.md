# Inventário do backlog, 13/12/2026

Fonte: `docs/backlog.md` (62 itens). O número é a posição do item na tabela. "Conferir" quer dizer que há sinal de que já foi feito, mas não verifiquei item a item.

| Grupo | Itens |
|---|---|
| Novos, do teste de 13/12 | 4 |
| Engenheiro, rádio e app do jogo | 10 |
| App, telas e dados | 11 |
| Modelo 1, ML e pesquisa | 16 |
| Documentação e repositório | 5 |
| Parecem feitos (conferir) | 8 |
| Fechados (podem sair da lista) | 8 |

## Antes da entrega (15/12)
- **9:** textos publicados (vídeo, apresentação, aula, documento, ADR 0011) que dizem "você" sobre voltas da IA. É o único item aberto que mexe no que a banca lê.

## Novos, do teste de 13/12
- **59:** variar o fecho das falas de erro ("A curva pede").
- **60:** debriefing com a comparação visual da curva na janela do replay.
- **61:** escolher uma volta, uma curva ou tudo; ordem: erros, grandes, médias e pequenas perdas.
- **62:** o lembrete some depois de cumprido 3 de 3 vezes.

## Engenheiro, rádio e app do jogo
- **41:** grade dos boxes e visuais do jogo sem confirmação visual.
- **42:** medir o FPS com o replay desligado.
- **43:** cores de perda, ganho e "melhor que a IA" no replay.
- **44:** controles no replay do app do Windows (pausa, quadro, curva, velocidade).
- **45:** coach explicando a volta por texto, com modelo de linguagem.
- **48:** custo de FPS de cada janela.
- **52:** volta inválida não aparece na lista dos boxes.
- **56:** a volta ao vivo não guarda marcha nem força do freio.
- **57:** "freada leve" (depende do 56).
- **58:** linha ideal L2 desenhada no app do jogo.

## App, telas e dados
- **1, 7:** geometria única; duas projeções ao vivo.
- **3:** horário do gravador 3 h adiantado.
- **11, 12:** duas pastas de gravações; voltas antigas fora do store.
- **14:** IA de agosto diferente da atual; não usar como referência.
- **22:** painel de evolução com o bloco "técnica".
- **31:** sessões e Coleta contam voltas de jeitos diferentes.
- **33:** código sem uso.
- **34:** reinício do jogo na volta 1 não é detectado.
- **54:** o ML e o app desenham corredores diferentes.

## Modelo 1, ML e pesquisa (quase tudo é trabalho futuro)
- **10, 27, 28, 29, 30:** M1 não aprovada, erro nas curvas, índice "não conclusivo", k_delta e temperatura (M2).
- **15:** experimento controlado suspenso.
- **16, 17, 19:** hipóteses da IA em níveis, da variação natural e das variações controladas.
- **24:** FastF1 e "LAP DELETED".
- **25, 26:** voltas antigas no treino; nova busca evolutiva.
- **49, 50, 53:** geradora reprovada; decisões antes da busca; zebra e pintura.
- **55:** poucas sessões da IA no treino.

## Documentação e repositório
- **4, 5:** stash antigo e dois documentos fora do git.
- **9:** textos com "você" (ver acima).
- **36, 37:** branches antigas, locais e remotas.

## Parecem feitos (conferir e tirar)
- **2:** alvos do `optimal.json` (merge do pedido 11).
- **6:** `main` (houve merge para a `main` no pedido 56).
- **13, 35:** app instalado antigo (houve instaladores depois).
- **20:** freada emendada como medida (pedido 18).
- **46:** nomes populares das curvas (o engenheiro já usa).
- **47:** "Melhor da sessão" (está em `texto.py`).
- **51:** placas de freada (o engenheiro já fala em placas).

## Fechados (podem sair)
- **8** (para sessões novas), **18, 21, 23** (feito e reprovado), **32, 38, 39, 40**.

## Fora do backlog, vistos nas conversas recentes
Não acrescentei; diga quais entram.
- O app refaz o cache da pista (geometria do ML) quando a `fast_lane.ai` do jogo muda.
- A voz do resumo só sai com a janela "Rádio" aberta, e nada avisa o piloto.
- A janela do app de desenvolvimento procura `127.0.0.1:5173`, e a interface responde só em `localhost`.
- Avisos de traçado: manter, reduzir ou tirar (decisão sua, do pedido 58).

## Estado de hoje, que não é backlog
- A pista original continua com a linha L2 (pedido seu, 13/12). Voltar com `Desktop\backup-linha-interlagos-2026-12-13\restaurar.ps1`.
- Backend da sessão L2 fechado; a janela do app e a interface ficaram abertas, sem dados.
