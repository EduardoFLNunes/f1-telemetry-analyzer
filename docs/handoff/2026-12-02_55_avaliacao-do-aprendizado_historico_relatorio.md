# Pedido 55, Parte D e estudo da consistência: relatório

- **Responde a:** `docs/prompts/2026-12-02_55_avaliacao-do-aprendizado.md`, Parte D (itens 1 a 6), e ao estudo da consistência pedido pelo Eduardo em 03/12, 14h20 (ADR 0035, emendas de 03/12). Feito por uma sessão aberta pela coordenação do pedido 55.
- **Pasta e branch:** `C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55`, `etapa/avaliacao-do-aprendizado`.
- **Commits:**
  - `d0e900c6` Pedido 55, Parte D e consistencia: os scripts historico_55_, os numeros e as duas figuras;
  - o commit deste relatório (o hash está na mensagem do chat).
- **Merges:** nenhum.
- **Arquivos de handoff gerados:**
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_historico.json` (os números);
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_historico_relatorio.md` (este relatório);
  - `docs/monografia/imagens/fig_4_historico_evolucao.png` e `fig_4_historico_consistencia.png` (as figuras);
  - `backend/ml/scripts/historico_55_ler.py`, `historico_55_analise.py` e `historico_55_figuras.py` (os scripts).
- **Não mexi** no relatório principal do 55 nem no ADR 0035, que são da coordenação.

## As respostas, primeiro

1. **Mais voltas limpas:** 17/10 (2), com **14 limpas de 19 completas** (74%). Depois vêm 16/10, com 11 de 15 (73%), e 17/10, com 11 de 17 (65%). **A maior taxa** entre as sessões com pelo menos 5 completas é a de **07/11: 6 de 8 (75%)**. São todas sessões de outubro e começo de novembro, antes do engenheiro.
2. **A taxa de limpas e as voltas na faixa não aumentaram com o engenheiro.** Contra as sessões de antes de 20/11:
   - a taxa de limpas foi de 64% (87 de 136 completas) para 47% (8 de 17). A diferença é de −16,9 pontos, com o intervalo de 95% de −41,2 a +8,1. Ele contém o zero, então **não há diferença confirmada**, e a estimativa aponta para baixo;
   - as voltas na faixa foram de 35% para 41%. A diferença é de +5,9 pontos, com o intervalo de −17,6 a +30,1. **Não há diferença confirmada.**
3. **Contra as sessões só com o rádio** (18/10 a 12/11, sem o engenheiro), o resultado é o mesmo:
   - a taxa de limpas foi de 59% para 47% (−12,0 pontos, de −38,8 a +14,5);
   - as voltas na faixa ficaram em 41% nos dois grupos (+0,3 pontos, de −25,0 a +26,8).
   - **Nenhuma das duas medidas separa o engenheiro do rádio.**
4. **A amostra do engenheiro é pequena:** 17 voltas completas em quatro sessões (20/11, 21/11, 22/11 e 26/11). Eram sessões de desenvolvimento do pedido 52, com o engenheiro em teste e várias rodadas. Os intervalos são largos. O resultado é **"não confirmado"**, e não "piorou".

## Como foi feito

### Os dados

- **Lidas, só lendo e pelo caminho completo:**
  - `C:\Users\Dokas\Desktop\f1-telemetry-analyzer\data\recordings`;
  - `%APPDATA%\Automobilista Telemetria\data\recordings`;
  - `C:\Users\Dokas\Desktop\f1-telemetry-analyzer\data\radio`.
  - Também a tela Evolução pronta (`data\ml\evolucao\resumo.json`) e a lista das voltas do store v2 (`data\ml\laps_grid_v2_meta.json`), para a conferência do item 6.
- **O leitor:** `ml.data.inventory.read_session`, com o código desta pasta. O `config.repo_root()` aponta para a pasta principal só dentro do processo do script, sem mudar o código.
- **Nada foi gravado** nas pastas das gravações. O script compara a lista dos arquivos de cada pasta (nome, tamanho e data) antes e depois da leitura, e pararia se algo mudasse. Nada mudou. O resultado parcial de cada gravação ficou no scratchpad desta sessão, fora do repositório.
- **O inventário pronto** (`data\ml\lap_inventory.parquet`, de 30/09) não cobre as sessões novas. Por isso, li todas as gravações de novo, em cerca de 8 minutos.
- **O `acs.exe`:** conferido antes de cada gravação e antes da conta. Estava fechado o tempo todo, das 14h29 às 14h40.

### As gravações

- **Entram 37 gravações** de Interlagos com o `rss_formula_rss_3_v6_2026`, de 04/10 a 03/12. O carro vem do `metadata.json` ou, nas gravações do app instalado de 04/10 a 13/10, da anotação de sessão (`docs/experimentos/anotacoes_de_sessao.csv`).
- **Ficam fora 126 gravações** de Interlagos, de 26/05 a 11/10, **sem o carro registrado.** Não dá para confirmar que eram este carro, e todas são anteriores ao sinal de origem (03/10), ou seja, voltas "desconhecidas". Uma delas, a de 11/10 13h56, está vazia.
- **A pista de teste** (`vhe_interlagos_teste_m1`) fica fora pelo próprio leitor.
- **As demonstrações:** nenhuma gravação lida tem `"demonstracao": true`, e a pasta `data/demonstracao` não foi lida.

### As regras

- **Minha:** a volta com a origem `humano` pelo `isAIControlled` em todas as amostras (o indicador, sem anotação nem detector).
  - Sem o sinal, a volta é "desconhecida" e fica em coluna à parte.
  - Com a IA em toda a volta, ela é "IA". Com a IA em parte da volta, é "mista".
- **Completa:** minha, começa e termina na linha e não passa pelo box.
  - "Começa e termina na linha" quer dizer que a volta cobre a pista inteira, com no máximo 6 m sem amostra, o portão do inventário. A volta de saída começa nos boxes e fica fora por esse portão.
  - O box é o portão do store v2 (`ai_detector.pit_lap`). Ele tira a volta de entrada e qualquer passagem pelos boxes.
  - Entra com ou sem rodada, saída de pista ou carro parado. Na linha de base 1, isso dá as mesmas 9 completas da conferência da coordenação.
- **Limpa:** a volta que conta pelo item 12 do ADR 0035.
  - É completa, válida e única no store v2, com o relógio conferido, sem relógio suspeito, com o equipamento atual e sem rodada.
  - **A rodada** é a regra do rádio (`PERDA_DE_RODADA_S`, pedido 36): alguma das 14 curvas perdeu mais de 5 s.
  - **Uma diferença de método:** a referência da rodada aqui é a volta do modelo (1:24,552), e não a referência escolhida na Coleta. Assim, a regra vale igual em todas as sessões, inclusive nas de antes do rádio.
  - **A regra conferida contra o rádio:** 83 voltas têm resumo gravado. Em 67 a marca de rodada é a mesma. Nas 16 restantes, a regra daqui marca rodada e o resumo não diz rodada. São todas voltas com perda de 5,2 a 905 s numa curva (uma volta de 17 minutos, com o carro parado). Quase todas são anteriores a 22/10, quando a regra do rádio entrou. Nenhuma volta foi marcada pelo rádio e deixada passar aqui.
- **O tempo de volta** é o `lap_time_s`: a grade com o relógio zerado na linha. É a régua do store v2 e da tela Evolução.
- **Voltas na faixa:** a fração das completas a até 1,500 s da mediana das limpas da própria sessão.
- **O bootstrap:** semente 55, 10.000 reamostragens e as voltas completas sorteadas com reposição dentro de cada grupo, com o intervalo de percentis (2,5% e 97,5%). A marca "na faixa" de cada volta usa a mediana da sessão dela, fixa.
- **A sessão:** as gravações juntadas como na tela Evolução (`group_sessions`, pausa de 3 h).
  - Só as gravações com alguma volta válida dão nome à sessão, como no store.
  - Duas sessões sem volta válida ficam marcadas assim: a de 21/10 de manhã e a de 02/12.
- **Os grupos, por gravação:**
  - "sem ferramenta no jogo": antes de 18/10, 09h34;
  - "rádio, sem engenheiro": com o registro `data/radio/<sessão>.jsonl` e sem o `.engenheiro.jsonl`;
  - "engenheiro": com o `.engenheiro.jsonl`;
  - "não confirmado": as gravações do app instalado depois de 18/10, porque o registro do rádio do app instalado fica fora das pastas que este pedido lê;
  - "linha de base 1": sem retorno.

### O que fica retido (ADR 0035, item 12)

A linha de base 1 (03/12) é uma sessão do protocolo. **Nenhum tempo dela vai ao Eduardo antes da análise da prática.** No repositório, ela aparece só com as contagens que ele já conhece: 11 gravadas, 9 completas, 4 limpas e 5 com rodada. Os tempos, a faixa e a comparação com o engenheiro ficam no arquivo completo do scratchpad desta sessão, fora do repositório. Eles entram na análise da prática.

## Parte D, item 1: a tabela por sessão

As voltas válidas por origem contam as voltas válidas, únicas e fora do box. "Minha melhor" e "minha mediana" saem das voltas que contam no store, a mesma seleção da tela Evolução. A tela não aplica a regra da rodada.

| sessão | gravações | equipamento | ferramentas no jogo | grupo | válidas: minha / IA / mista / desconhecida | minha melhor | minha mediana |
|---|---|---|---|---|---|---|---|
| 2026-10-04 | 02h24, 03h21, 03h35, 03h36, 03h40, 03h42, 04h22 | atual | nenhuma | sem ferramenta no jogo | 10 / 16 / 0 / 0 | 1:29,390 | 1:33,231 |
| 2026-10-05 | 23h51 de 04/10 (app instalado) | atual | nenhuma | sem ferramenta no jogo | 0 / 0 / 0 / 7 | — | — |
| 2026-10-05-2 | 20h33 (app instalado) | atual | nenhuma | sem ferramenta no jogo | 0 / 0 / 0 / 11 | — | — |
| 2026-10-09 | 23h56 de 08/10 (app instalado) | atual | nenhuma | sem ferramenta no jogo | 0 / 0 / 0 / 4 | — | — |
| 2026-10-10 | 09h57 (app instalado) | atual | nenhuma | sem ferramenta no jogo | 0 / 0 / 0 / 12 | — | — |
| 2026-10-11 | 14h16, 14h19 (app instalado) | atual | nenhuma | sem ferramenta no jogo | 0 / 0 / 0 / 16 | — | — |
| 2026-10-13 | 19h24 (app instalado) | atual | nenhuma | sem ferramenta no jogo | 0 / 0 / 0 / 9 | — | — |
| 2026-10-16 | 23h24 de 15/10 | atual | nenhuma | sem ferramenta no jogo | 11 / 0 / 0 / 0 | 1:27,014 | 1:30,861 |
| 2026-10-17 | 01h02 | atual | nenhuma | sem ferramenta no jogo | 12 / 0 / 0 / 0 | 1:27,619 | 1:31,200 |
| 2026-10-17-2 | 16h17 (app instalado) | atual | nenhuma | sem ferramenta no jogo | 16 / 0 / 0 / 0 | 1:28,132 | 1:31,750 |
| 2026-10-18 | 12h18 (app instalado), 12h38 | atual | rádio | rádio (12h38); 12h18 não confirmado | 9 / 0 / 0 / 0 | 1:29,061 | 1:30,271 |
| 2026-10-21 | 20h30 | atual | rádio, minimapa | rádio, sem engenheiro | 9 / 0 / 0 / 0 | 1:26,876 | 1:29,520 |
| 2026-10-21 (sem volta válida) | 10h51, 11h44 | atual | rádio, minimapa | rádio, sem engenheiro | 0 / 0 / 0 / 0 | — | — |
| 2026-10-22 | 09h46 | atual | rádio, minimapa, freada no minimapa e replay | não confirmado (só a IA) | 0 / 1 / 0 / 0 | — | — |
| 2026-10-24 | 13h26, 13h43 | atual | rádio, minimapa, freada no minimapa e replay | rádio, sem engenheiro | 9 / 0 / 0 / 0 | **1:26,568** | 1:28,580 |
| 2026-11-01 | 19h47 | atual | rádio, minimapa, freada no minimapa e replay | rádio, sem engenheiro | 6 / 0 / 0 / 0 | 1:29,433 | 1:31,635 |
| 2026-11-07 | 18h46, 19h52 (app instalado) | atual | rádio, minimapa, freada no minimapa e replay | rádio (18h46); 19h52 não confirmado | 7 / 0 / 0 / 0 | 1:28,247 | 1:30,364 |
| 2026-11-12 | 22h57 | atual | rádio, minimapa, freada no minimapa e replay | rádio, sem engenheiro | 4 / 0 / 0 / 0 | 1:27,963 | 1:30,207 |
| 2026-11-20 | 19h06 | atual | as anteriores, engenheiro e marca no asfalto | engenheiro | 1 / 0 / 0 / 0 | 1:32,075 | 1:32,075 |
| 2026-11-21 | 18h10 | atual | as anteriores, engenheiro e marca no asfalto | engenheiro | 4 / 0 / 0 / 0 | 1:31,185 | 1:33,296 |
| 2026-11-22 | 21h42, 22h16 | atual | as anteriores, engenheiro e marca no asfalto | engenheiro | 2 / 0 / 0 / 0 | 1:30,403 | 1:34,487 |
| 2026-11-26 | 21h49 | atual | as anteriores, engenheiro e marca no asfalto | engenheiro | 3 / 0 / 0 / 0 | 1:27,884 | 1:28,670 |
| 2026-12-02 (sem volta válida) | 08h59, 09h02 (app instalado 0.8.0) | atual | não confirmadas | não confirmado | 0 / 0 / 0 / 0 | — | — |
| 2026-12-03 | 13h30 | atual | nenhuma: o app do jogo fora da pasta (ADR 0035) | linha de base 1 (sem retorno) | 5 / 0 / 0 / 0 | retido | retido |

- **O equipamento:** todas as 37 gravações são de 04/10 em diante, com o volante e os pedais de 01/10 (ADR 0015). Nenhuma gravação do equipamento anterior tem o carro registrado.
- **As voltas da IA (Ctrl+C):** só em 04/10 (16 válidas, 25 no total entre IA e mistas) e em 22/10 (a única válida é da IA). Ficam fora de tudo.
- **As desconhecidas** (05/10 a 13/10, app instalado sem o sinal): o Eduardo anotou que pilotou todas, e o store as conta como dele pela anotação. Aqui elas ficam à parte, pelo item 2 da Parte D. A melhor e a mediana delas, só como descrição, por sessão:
  - 05/10: 7 voltas, 1:30,218 e 1:31,396;
  - 05/10-2: 10 voltas, 1:30,629 e 1:32,596;
  - 09/10: 4 voltas, 1:30,614 e 1:32,849;
  - 10/10: 11 voltas, 1:30,313 e 1:32,206;
  - 11/10: 16 voltas, 1:27,594 e 1:29,547;
  - 13/10: 7 voltas, 1:29,768 e 1:30,365.

### As ferramentas no jogo, por data

A data é a do commit da versão do app do jogo (`tools/csp_app/radio_engenheiro/manifest.ini`), conferida com o merge em `develop` e com a primeira gravação que tem o registro da ferramenta:

| ferramenta no jogo | versão do app do jogo | commit e merge | primeira sessão com ela |
|---|---|---|---|
| **o rádio** (o cartão e a voz, com o resumo da volta pelo coach) | 0.1.0 | `1477ce0a`, 18/10 09h34; merge `4d40f8c2`, 18/10 10h00 | 18/10 12h38 (o primeiro `data/radio/*.jsonl`) |
| **o minimapa com o fantasma e a diferença** (o delta ao vivo) | 0.2.0 | `ed009592`, 19/10 00h42; merge `6e7cbee1`, 21/10 10h24 | 21/10 (o teste no jogo do pedido 35) |
| o mapa aproximado | 0.3.0 | `3fe260ee`, 21/10 11h18 | 21/10 |
| **a freada da referência no minimapa** e o replay da curva | 0.4.0 | `19282168`, 22/10 09h08; merge `3262b4a8`, 22/10 09h18 | 22/10 |
| **o engenheiro e a marca no asfalto** | 0.7.0 (o código, 15/11), ajustado de 0.8.0 a 0.10.0 entre 20/11 e 22/11 | `626db885`, 15/11; `9a40c004`, 20/11 21h15 | 20/11 19h06 (o primeiro `.engenheiro.jsonl`) |

- **O coach** existe no app do Windows desde 04/10 (os merges `be7e8901` e `7ac8f0ec`) e as telas Volta e Evolução desde 14/10. Ele chega ao jogo pelo rádio, em 18/10.
- **A versão instalada no jogo** não fica gravada na sessão. O que confirma a ferramenta em cada sessão é o registro dela na pasta principal: o `.jsonl` do rádio e o `.engenheiro.jsonl`. O app do Windows grava a própria versão no `metadata.json` (no JSON, campo `app_do_windows`).

## Parte D, item 3: os números conferidos

- **A minha melhor volta de todas é 1:26,568, em 24/10** (sessão `2026-10-24_13-43-32_vhe_interlagos`, a volta de ordem 3). Ela é limpa e bate com a tela Evolução.
- **8 voltas minhas, das que contam, ficaram abaixo de 1:28,000,** em 6 sessões:
  - 16/10: 2 voltas (1:27,014 e 1:27,438);
  - 17/10: 1 volta (1:27,619);
  - 21/10: 1 volta (1:26,876);
  - 24/10: 2 voltas (1:26,568 e 1:27,382);
  - 12/11: 1 volta (1:27,963);
  - 26/11: 1 volta (1:27,884), com o engenheiro.
- **A melhor e a mediana por período** (voltas minhas que contam no store):

| período | sessões | voltas | melhor | mediana |
|---|---|---|---|---|
| primeira semana de outubro (01/10 a 07/10) | só 04/10 tem o sinal | 10 | 1:29,390 | 1:33,231 |
| fim de outubro (21/10 a 31/10) | 21/10 e 24/10 | 17 | 1:26,568 | 1:28,841 |
| novembro (01/11 a 30/11) | 01/11 a 26/11 (7 sessões) | 26 | 1:27,884 | 1:31,263 |

- Na primeira semana, as sessões de 05/10 só têm voltas desconhecidas (melhor 1:30,218). Elas não entram na linha acima.
- Do começo ao fim de outubro, a melhor caiu 2,822 s e a mediana 4,390 s. Em novembro, a melhor e a mediana ficaram mais altas que no fim de outubro.

## Parte D, item 4: a figura

`docs/monografia/imagens/fig_4_historico_evolucao.png`:

- **O que mostra:** a melhor volta (marcador cheio) e a mediana (marcador vazado) de cada sessão, ao longo do tempo.
- **As cores e os marcadores:** o grupo de ferramentas de cada sessão.
- **As linhas verticais:** a chegada do rádio, do minimapa, da freada no minimapa e do engenheiro com a marca no asfalto. O eixo diz que o equipamento é o de 01/10.
- **A linha tracejada:** a volta do modelo, 1:24,552.
- **As sessões só com voltas desconhecidas** aparecem em cinza, como "sem o sinal de origem, fora da conta".
- **A linha de base 1** não aparece, porque os tempos dela estão retidos.

## O estudo da consistência

### A tabela por sessão (só as voltas `humano`)

| sessão | grupo | completas | limpas | taxa de limpas | completas com rodada | mediana das completas | melhor limpa | desvio das limpas (s) | IQR das limpas (s) | na faixa |
|---|---|---|---|---|---|---|---|---|---|---|
| 04/10 | sem ferramenta no jogo | 16 | 10 | 62% | 6 | 1:35,276 | 1:29,390 | 2,522 | 2,554 | 6/16 (38%) |
| 16/10 | sem ferramenta no jogo | 15 | 11 | 73% | 4 | 1:31,794 | 1:27,014 | 3,439 | 3,764 | 4/15 (27%) |
| 17/10 | sem ferramenta no jogo | 17 | 11 | 65% | 5 | 1:33,016 | 1:27,619 | 2,238 | 3,158 | 4/17 (24%) |
| 17/10 (2) | sem ferramenta no jogo | 19 | **14** | 74% | 4 | 1:32,034 | 1:28,132 | 1,974 | 2,205 | 6/19 (32%) |
| 18/10 | rádio (uma gravação não confirmada) | 14 | 9 | 64% | 5 | 1:32,062 | 1:29,061 | 1,581 | 1,115 | 7/14 (50%) |
| 21/10 | rádio, sem engenheiro | 15 | 8 | 53% | 7 | 1:30,793 | 1:26,876 | 1,362 | 1,984 | 6/15 (40%) |
| 24/10 | rádio, sem engenheiro | 14 | 8 | 57% | 5 | 1:29,270 | 1:26,568 | 0,988 | 1,307 | 7/14 (50%) |
| 01/11 | rádio, sem engenheiro | 11 | 6 | 55% | 5 | 1:36,400 | 1:29,433 | 2,614 | 2,949 | 2/11 (18%) |
| 07/11 | rádio (uma gravação não confirmada) | 8 | 6 | **75%** | 2 | 1:31,947 | 1:28,247 | 4,545 | 3,975 | 3/8 (38%) |
| 12/11 | rádio, sem engenheiro | 7 | 4 | 57% | 2 | 1:31,342 | 1:27,963 | 1,565 | 2,070 | 3/7 (43%) |
| 20/11 | engenheiro | 3 | 1 | 33% | 2 | 1:42,054 | 1:32,075 | — | — | 1/3 (33%) |
| 21/11 | engenheiro | 7 | 4 | 57% | 3 | 1:36,568 | 1:31,185 | 2,253 | 2,021 | 2/7 (29%) |
| 22/11 | engenheiro | 4 | 1 | 25% | 3 | 1:45,815 | 1:30,403 | — | — | 1/4 (25%) |
| 26/11 | engenheiro | 3 | 2 | 67% | 0 | 1:27,972 | 1:27,884 | 1,111 | 0,786 | 3/3 (100%) |
| 03/12 | linha de base 1 (sem retorno) | 9 | 4 | 44% | 5 | retido | retido | retido | retido | retido |

As sessões de 05/10 a 13/10 não têm nenhuma volta `humano` pelo sinal e ficam fora desta tabela.

### As comparações (bootstrap, semente 55, 10.000 reamostragens)

Diferença = grupo com o engenheiro (ou o mais novo) menos o outro. Para a mediana, a diferença é o outro menos o mais novo, positiva quando o mais novo foi mais rápido.

| comparação | medida | antes | depois | diferença | intervalo de 95% | resultado |
|---|---|---|---|---|---|---|
| engenheiro (17 completas) contra todas as de antes de 20/11 (136) | taxa de limpas | 64% | 47% | −16,9 pontos | −41,2 a +8,1 | não confirmado |
| | voltas na faixa | 35% | 41% | +5,9 pontos | −17,6 a +30,1 | não confirmado |
| | mediana das completas | 1:32,640 | 1:36,568 | −3,928 s | −18,740 a +1,455 | não confirmado |
| | mediana das limpas | 1:30,402 | 1:31,630 | −1,228 s | −3,379 a +0,938 | não confirmado |
| engenheiro (17) contra o rádio sem o engenheiro (66) | taxa de limpas | 59% | 47% | −12,0 pontos | −38,8 a +14,5 | não confirmado |
| | voltas na faixa | 41% | 41% | +0,3 pontos | −25,0 a +26,8 | não confirmado |
| | mediana das completas | 1:31,635 | 1:36,568 | −4,933 s | −19,860 a +1,568 | não confirmado |
| | mediana das limpas | 1:29,520 | 1:31,630 | −2,110 s | −4,148 a +0,043 | não confirmado |
| rádio sem o engenheiro (66) contra sem ferramenta no jogo (67) | taxa de limpas | 69% | 59% | −9,6 pontos | −26,0 a +7,0 | não confirmado |
| | voltas na faixa | 30% | 41% | +11,1 pontos | −5,5 a +27,5 | não confirmado |
| | mediana das completas | 1:33,016 | 1:31,635 | +1,381 s | −1,903 a +3,945 | não confirmado |
| | mediana das limpas | 1:31,746 | 1:29,520 | **+2,226 s** | **+0,763 a +2,861** | **mais rápido com o rádio** |

- **A única diferença confirmada** é a mediana das voltas limpas, 2,226 s mais rápida nas sessões com o rádio do que nas de antes dele. Ela não separa o rádio da prática: as sessões com o rádio são todas posteriores.
- **"As voltas aumentaram depois do engenheiro?"** Não. Nas sessões com o engenheiro houve menos limpas, em proporção, e a diferença não é confirmada.

### As causas misturadas

- **A prática na pista:** os grupos estão em ordem no tempo. Tudo o que é "depois" tem também mais horas de pista.
- **O equipamento:** todas as sessões com o sinal são do equipamento atual. A troca de 01/10 não entra nas comparações, mas a adaptação ao volante novo cai nas primeiras semanas, que são o grupo "sem ferramenta".
- **As versões do sistema:** as sessões do engenheiro (20/11 a 26/11) eram testes do pedido 52. O app do jogo mudou entre elas, de 0.7.0 a 0.10.0, com versões novas no mesmo dia dos testes, falas a corrigir e o foco na Descida do Lago (C04). Não é o engenheiro corrigido de 02/12.
- **As sessões curtas:** as quatro sessões do engenheiro somam 17 completas. A de 20/11 tem 3, e a de 22/11 tem 4.
- **As voltas com a IA (Ctrl+C):** ficam fora, como as sem o sinal (05/10 a 13/10). Isso tira do "antes" seis sessões de outubro.
- **As condições:** as sessões antigas não têm a conferência do preset (clima, temperatura). A linha de base 1 teve garoa.
- **A medida foi escolhida depois de ver dados:** a consistência entrou depois de o Eduardo saber a contagem da linha de base 1 (ADR 0035, emendas de 03/12).

## Parte D, item 6: a conferência com a tela Evolução

**O número principal bate:** a melhor volta é 1:26,568, em 24/10, a mesma da tela.

**Também batem, sessão a sessão** (o mesmo número de voltas, a mesma melhor e a mesma mediana): 16/10, 17/10, 17/10-2, 18/10, 21/10, 24/10, 01/11, 07/11 e 12/11.

**As diferenças e as causas (registradas, como pede o item 6):**

| sessão da tela | tela Evolução | aqui, pelo `isAIControlled` | causa |
|---|---|---|---|
| 04/10 | 11 voltas, 1:29,390, mediana 1:33,458 | 10 voltas, 1:29,390, mediana 1:33,231 | uma volta sem o sinal, que o store conta como `humano` pela anotação volta a volta de 04/10 (fonte `anotacao`) |
| 05/10, 05/10-2, 09/10, 10/10, 11/10, 13/10 | 7, 10, 4, 11, 16 e 7 voltas | nenhuma minha; as mesmas voltas como desconhecidas, com a mesma melhor e a mesma mediana da tela | gravadas pelo app instalado sem o sinal; o store as conta como `humano` pela anotação de sessão do Eduardo (fonte `anotacao_sessao`) |
| 20/11 em diante | não aparecem | aparecem | a tela usa o store v2 de 18/11; as sessões depois disso não estão nele |

- **Por isso, a tela mostra o começo de outubro com mais sessões que esta análise.** Os tempos são os mesmos. A diferença está só em quais voltas contam como minhas.
- **Precisa de decisão** (abaixo): qual das duas versões do começo de outubro vai para a monografia.

## Sugestões de texto para a monografia

Frases curtas, sem ponto e vírgula nem dois-pontos no meio do texto.

**A evolução durante o desenvolvimento (Parte D):**

> Durante o desenvolvimento, o piloto dirigiu 37 sessões gravadas em Interlagos com o mesmo carro. Todas usaram o volante e os pedais adotados em 1.º de outubro. Só entram as voltas em que o sinal do jogo confirma que o piloto dirigia. A melhor volta caiu de 1:29,390, em 4 de outubro, para 1:26,568, em 24 de outubro. A mediana das voltas que contam caiu de 1:33,231 para 1:28,841 no mesmo período. Oito voltas ficaram abaixo de 1:28,000, em seis sessões. Em novembro, a melhor volta foi 1:27,884 e a mediana subiu para 1:31,263. A volta do modelo, de 1:24,552, ficou cerca de 2 s à frente da melhor volta do piloto.

> Essa evolução descreve o desempenho do piloto enquanto o sistema era construído. Ela não pode ser atribuída ao sistema. O piloto acumulou horas de pista no mesmo período. Ele também se adaptava ao equipamento novo. O próprio sistema mudou de versão quase toda semana. Separar esses efeitos é o papel do protocolo da seção de avaliação.

**A consistência:**

> A consistência foi medida pela taxa de voltas limpas. Uma volta limpa é completa, válida e sem rodada. A taxa ficou entre 53% e 75% nas sessões de outubro e novembro sem o engenheiro. Nas quatro sessões de teste do engenheiro, ela foi de 47%. A diferença não foi confirmada, porque o intervalo de 95% vai de menos 41 a mais 8 pontos. A fração de voltas a até 1,5 s da mediana também não mudou de forma confirmada. As sessões do engenheiro eram testes curtos de uma versão ainda em ajuste. Por isso, o resultado não confirma nem descarta um efeito do engenheiro sobre a consistência.

> A única diferença confirmada foi a mediana das voltas limpas nas sessões com o rádio. Ela ficou 2,2 s abaixo da mediana das sessões anteriores ao rádio. Essas sessões vieram depois, com mais prática. A diferença, então, não pode ser atribuída ao rádio.

## O que precisa de decisão

1. **O começo de outubro na monografia:**
   - **pela regra do item 2 da Parte D** (só o sinal): a primeira semana tem só a sessão de 04/10 (1:29,390, mediana 1:33,231);
   - **pela tela Evolução** (com as anotações do Eduardo): ela tem também 05/10 a 13/10 (1:30,218 a 1:27,594 de melhor por sessão).
   - Recomendo o texto pela regra do item 2, com uma frase dizendo que as sessões de 5 a 13 de outubro ficaram fora por não terem o sinal.
2. **A rodada contra a volta do modelo:** a regra do rádio contra a volta do modelo, para valer igual em todas as sessões. Se a coordenação preferir só o resumo do rádio, as sessões de antes de 18/10 ficam sem a regra.

## O que foi enviado ao GitHub

Nada. O `git push` é recusado pelo controle de permissões desta sessão. O comando para rodar pelo terminal:

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55 push -u origin etapa/avaliacao-do-aprendizado
```

Conferido nos commits deste relatório: só scripts, um JSON de 109 KB, duas figuras PNG (131 e 157 KB) e este texto. Nada acima de 50 MB, nenhum segredo, nenhuma gravação, nada de `data\` e nenhum `.ai`.
