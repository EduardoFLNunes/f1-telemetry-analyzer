# Pedido 55: a prática com o engenheiro contra a linha de base 1 (03/12, noite)

- **Pedido que responde:** o pedido 55 (`docs/prompts/2026-12-02_55_avaliacao-do-aprendizado.md`). A pergunta é a do desempenho com o engenheiro ligado (ADR 0035, emenda de 03/12, 14h20, item 2), pedida pelo Eduardo no chat às 23h01: "realize uma validação com a volta com a sessão sem o engenheiro, para a gente verificar se houve ganho ou não".
- **Branch:** `etapa/avaliacao-do-aprendizado`.
- **Commits:**
  - `0e2f9f8b` Pedido 55, a prática contra a linha de base 1: o script, o JSON, o relatório e a proposta de pedido futuro da Junção.
  - `fd286a8b` o hash no relatório;
  - `c57757c8` a retenção no seco (decisão de 23h09, depois sem efeito);
  - `e2c77fd2` a retenção não será feita (decisão de 23h20);
  - `b97c1672` a validação dos ganhos (seção "A validação dos ganhos" e `backend/ml/scripts/pratica_55_validacao.py`);
  - `bd284c57` o ganho com o app para a monografia (a figura `fig_4_pratica_sem_e_com_o_sistema.png`, o script dela e a seção "Para a monografia");
  - o commit dos ajustes de 03/12, 23h34: o texto abre pela medida principal, o intervalo das limpas marcado como instável (4 voltas por fase), a limitação do retorno da Junção pelo primeiro toque no pedal, a figura `fig_4_pratica_por_curva.png` e os ajustes do histórico (item 1). O hash está no chat.
- **Arquivos de handoff gerados:**
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_pratica_relatorio.md` (este);
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_pratica.json` (a conta inteira, volta a volta);
  - `docs/handoff/2026-12-03_55_proposta_pedido_futuro_freada_da_juncao.md` (o pedido futuro que o Eduardo pediu às 23h01).
- **Script:** `backend/ml/scripts/pratica_55_analise.py`. Ele lê o resultado de `historico_55_ler.py` (fora do repositório) e usa as regras das voltas de `historico_55_analise.py`.

## Correção de 11/12: a linha de base 1 sem a volta que passou pelos boxes

**Os números do resto deste relatório são os de 03/12, sem a correção. Os que valem agora são os desta seção. Nenhum veredito mudou.**

- **Quem pediu:** o Eduardo, em 11/12, às 21h57 ("refaça a conta do pedido 55 sem essa volta").
- **O motivo:** a `sequence` 8 da linha de base 1 (3:44,363) tem duas idas aos boxes, aos 54,0 e aos 80,6 s da volta, com o combustível de volta a 30 L. O detector de box não a marcou. Pela emenda de 03/12, item 2, ela não é uma volta completa. A falha apareceu no pedido 57 (item E.4 do relatório dele).
- **A correção foi feita depois de ver os números.** A regra é a mesma, e é a que já tinha tirado a `sequence` 5 da prática.
- **A prática não muda.** Procurei a mesma coisa nela: as únicas idas aos boxes estão nas `sequence` 5 e 6, que já estavam fora.
- **A conferência do script:** sem a correção, ele repete a conta de 03/12 campo a campo.

| medida (linha de base menos prática) | 03/12 (9 e 7 completas) | corrigida (8 e 7 completas) | veredito |
|---|---|---|---|
| **mediana das completas (principal)** | 1:39,091 e 1:30,241; 8,850 s (−8,072 a 38,586) | 1:38,960 e 1:30,241; **8,719 s (−10,193 a 26,102)** | não passa, igual |
| permutação exata das completas | p = 0,112 (11.440 divisões) | p = 0,162 (6.435 divisões) | não confirmado, igual |
| mediana das limpas | 1:31,830 e 1:28,305; 3,524 s (1,489 a 10,523) | **não muda** | a prática mais rápida |
| permutação exata das limpas | p = 0,029 | **não muda** | confirmado |
| taxa de limpas | 44% e 57%; +12,7 pontos (−38,1 a +63,5) | 50% e 57%; +7,1 pontos (−44,6 a +58,9) | sem diferença, igual |
| voltas na faixa de 1,5 s | 33% e 43%; +9,5 pontos (−38,1 a +60,3) | 38% e 43%; +5,4 pontos (−46,4 a +58,9) | sem diferença, igual |
| ganho relativo das instruídas | 67,6% (−33,1 a 89,5) | 67,2% (−50,9 a 85,4) | — |
| ganho relativo do controle | 44,8% (−89,7 a 78,9) | 42,8% (−140,9 a 73,4) | — |
| instruídas menos controle | +22,7 pontos (−53,2 a +167,4) | +24,4 pontos (−65,7 a +199,7) | não conclusivo, igual |
| soma do controle | 1,105 s (−2,051 a 7,361) | 1,016 s (−2,537 a 2,153) | — |
| a Junção (C12, a curva de foco) | −0,105 s (−1,285 a 0,391) | **−0,204 s (−1,289 a 0,295)** | não passa, igual |
| a Junção contra as outras 13 | −82,8 pontos (−350,2 a −25,1) | −102,2 pontos (−390,1 a −28,7) | não conclusivo, igual |

- **Curva a curva,** passam as mesmas duas: a C01 (0,629 s) e a C06 (0,398 s).
- **O desvio e a amplitude interquartil das limpas** continuam sem diferença. Os intervalos mudam menos de 0,05 s, pelo sorteio.
- **Antes e depois da troca das chaves,** todos os vereditos são os mesmos.
- **Os arquivos:**
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_pratica_sem_boxes.json`, a conta corrigida (a de 03/12 fica no arquivo antigo);
  - `docs/monografia/imagens/fig_4_pratica_sem_e_com_o_sistema_sem_boxes.png` e `docs/monografia/imagens/fig_4_pratica_por_curva_sem_boxes.png`, as duas figuras corrigidas, com os mesmos tamanho e estilo.
- **O comando:** o de 03/12 com mais um argumento, a `sequence` fora na linha de base:
  ```
  python -I backend/ml/scripts/pratica_55_analise.py <pasta de trabalho> docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_pratica_sem_boxes.json 2026-12-03_13-30-55_vhe_interlagos 2026-12-03_22-32-32_vhe_interlagos 5 8
  ```
- **O que não conferi:** as outras sessões do histórico do 55 (04/10 a 26/11). O mesmo detector foi usado nelas. Se houver volta assim, ela pode mudar a taxa de limpas e as outras medidas com voltas completas. As medianas das voltas limpas não mudam por isso, se essas voltas tiverem rodada, como as três achadas até aqui.

## Resposta curta

- **Nas voltas limpas, a prática foi mais rápida, e isso está confirmado.** A mediana caiu de 1:31,830 para 1:28,305, ou seja, 3,52 s (intervalo de 95% de 1,49 a 10,52 s). A melhor limpa caiu de 1:30,979 para 1:27,600.
- **A medida principal não passou.** A emenda das 14h20 manda usar a mediana de todas as voltas completas, com as rodadas. Ela caiu de 1:39,091 para 1:30,241, ou seja, 8,85 s, mas o intervalo vai de −8,07 a 38,59 s. As rodadas espalham demais as duas fases.
- **A consistência não mudou de forma confirmada.** A taxa de limpas foi de 44% para 57%, as voltas na faixa de 33% para 43% e o desvio das limpas de 3,72 s para 1,21 s. Os três intervalos contêm o zero.
- **A curva de foco, a Junção (C12), não melhorou.** Ela ficou 0,105 s pior. O ganho veio de outras curvas, inclusive das que não receberam instrução nenhuma. O veredito por curva é "não conclusivo". No desenho original, só com a curva de foco como instruída, a Junção ganhou menos que o resto, com o intervalo da diferença todo abaixo de zero.
- **O ganho não pode ser atribuído ao engenheiro.** A linha de base 1 foi com garoa (`sol_32_drizzle`, pista a 25 °C). A prática foi com tempo seco (`sol_04_windy`, pista a 29 °C). Também entram a familiaridade com a pista no mesmo dia e a troca das chaves do engenheiro no meio da prática.

## A conferência da sessão

- **A gravação:** `data/recordings/2026-12-03_22-32-32_vhe_interlagos`, na pasta principal, de 22h32 a 23h04. Tem 12 voltas gravadas, todas com origem `humano` pelo `isAIControlled`. Nenhuma volta teve a IA.
- **O app do jogo:** a 0.12.1, instalado às 22h24 com o `instalar.ps1` (cópia idêntica à do repositório).
- **O backend:** o da pasta principal, com o engenheiro ligado ("Radio do engenheiro ligado" no log). Encerrei às 23h05, depois de o jogo fechar.
- **O preset:** o `race.ini` foi lido às 23h, só lendo, contra a cópia da linha de base 1 (`2026-12-02_55_avaliacao-do-aprendizado_preset_lb1.json`):

  | chave | linha de base 1 | prática |
  |---|---|---|
  | `WEATHER.NAME` | `sol_32_drizzle` (garoa) | `sol_04_windy` (seco, com vento) |
  | `TEMPERATURE.ROAD` | 25 | 29 |

  As outras chaves batem: `TRACK`, `CONFIG_TRACK`, `MODEL`, `SETUP`, `[DYNAMIC_TRACK]`, `AMBIENT` (26) e `SUN_ANGLE`. Pela emenda de 03/12, item 1, a sessão não fica fora pelo preset. A diferença entra como limitação. A câmera, o combustível e o pneu o Eduardo não declarou.
- **As chaves do engenheiro mudaram no meio da prática.** Às 22h47m40s–47s, o registro `.engenheiro.jsonl` mostra a troca de amador/"uma" para iniciante/"inteira". O Eduardo contou no chat que, da volta 7 em diante, passou a usar o bipe na volta inteira. Isso foge do ADR 0035, item 2: as chaves deveriam ficar fixas até a última prática, com uma curva de foco e as outras como controle. As contas saem também separadas, antes e depois da troca.
- **A volta 6 do rádio (sequência 5 da gravação, 3:34,919) fica fora.** O Eduardo avisou às 22h44, durante a prática e antes de ver qualquer número, que voltou aos boxes nela. É a volta de entrada nos boxes, que o item 12 já tira. O detector do box não a marcou: marcou só a seguinte, de saída.
- **A numeração:** a volta N do rádio é a sequência N−1 da gravação. Isso foi conferido pelos resumos do rádio: "Volta 2: 1:30,239" é a sequência 1, de 1:30,241.
- **O tamanho:** a prática teve 7 voltas completas que entram e 4 limpas. O ADR pede pelo menos 15 que contam. Isso entra como limitação.

### As voltas, uma a uma

| fase | seq. | tempo | completa | limpa | nota |
|---|---|---|---|---|---|
| linha de base 1 | 1 | 1:31,057 | sim | sim | |
| | 2 | 1:39,091 | sim | não | rodada |
| | 3 | 2:17,637 | sim | não | rodada |
| | 4 | 1:38,828 | sim | sim | |
| | 5 | 1:48,735 | sim | não | rodada |
| | 6 | 1:32,602 | sim | sim | |
| | 7 | 1:59,055 | sim | não | rodada |
| | 8 | 3:44,363 | sim | não | rodada |
| | 9 | 1:30,979 | sim | sim | |
| prática ("uma") | 1 | 1:30,241 | sim | sim | volta 2 do rádio |
| | 2 | 1:45,908 | sim | não | rodada |
| | 3 | 1:39,051 | sim | não | rodada |
| | 4 | 1:27,793 | sim | sim | |
| | 5 | 3:34,919 | fora | — | entrada nos boxes, avisada pelo Eduardo |
| | 6 | — | não | — | saída dos boxes; as chaves mudaram nesta volta |
| prática ("inteira") | 7 | 1:27,600 | sim | sim | volta 8 do rádio |
| | 8 | 1:58,875 | sim | não | rodada |
| | 9 | 1:28,818 | sim | sim | |
| | 10 e 11 | — | não | — | passagem pelo box e a volta final |

A volta de saída (seq. 0) de cada fase e a última volta da linha de base (seq. 10, cortada) não são completas.

## A conta

As regras das voltas são as de `historico_55_analise.py`: completa, limpa e rodada (5 s numa curva contra a volta do modelo). O bootstrap usa a semente 55 e 10.000 reamostragens, com as voltas sorteadas por fase e o intervalo de percentis. Linha de base menos prática: o número fica positivo quando a prática foi melhor.

| medida | linha de base 1 | prática | diferença | intervalo de 95% | resultado |
|---|---|---|---|---|---|
| **mediana das completas (principal)** | 1:39,091 | 1:30,241 | 8,850 s | −8,072 a 38,586 s | não passa |
| mediana das limpas (secundária) | 1:31,830 | 1:28,305 | 3,524 s | 1,489 a 10,523 s | **a prática mais rápida**, com só 4 voltas por fase (intervalo instável) |
| taxa de limpas | 44% (4/9) | 57% (4/7) | +12,7 pontos | −38,1 a +63,5 | sem diferença |
| voltas na faixa de 1,5 s | 33% | 43% | +9,5 pontos | −38,1 a +60,3 | sem diferença |
| desvio padrão das limpas | 3,717 s | 1,210 s | 2,507 s | −1,210 a 3,918 s | sem diferença |
| amplitude interquartil das limpas | 3,121 s | 1,428 s | 1,692 s | −1,708 a 7,190 s | sem diferença |
| melhor limpa (só descrição) | 1:30,979 | 1:27,600 | 3,379 s | — | — |

**Antes e depois da troca das chaves** (a mesma linha de base contra parte da prática):

| medida | antes ("uma", 4 completas) | depois ("inteira", 3 completas) |
|---|---|---|
| mediana das completas | 1:34,646; 4,446 s (−7,994 a 38,586) | 1:28,818; 10,274 s (−26,273 a 31,455) |
| mediana das limpas | 1:29,017; 2,813 s (0,777 a 9,811), mais rápida | 1:28,209; 3,621 s (2,201 a 10,619), mais rápida |
| taxa de limpas | 50%, sem diferença | 67%, sem diferença |

Com 3 e 4 voltas, esses números só descrevem. Eles não separam o efeito da troca.

### Por curva (a perda contra a volta do modelo, mediana)

- **As instruídas pelo item 6:** as curvas que receberam uma fala tocada ou um bipe tocado na prática. A fonte é o `.engenheiro.jsonl` para a voz e o log do CSP para os bipes, com 15 bipes tocados em cada curva e 33 na C12. São C01, C02, C04, C06, C07, C08, C10, C12 e C14.
- **O controle:** C03, C05, C09, C11 e C13.

| curva | instruída | linha de base | prática | diferença | ruído | intervalo de 95% | passa |
|---|---|---|---|---|---|---|---|
| C01 S do Senna | sim | 1,077 | 0,468 | 0,609 | 0,293 | 0,237 a 0,837 | **sim** |
| C02 | sim | 0,163 | 0,061 | 0,102 | 0,276 | −0,239 a 0,229 | não |
| C03 | não | 0,348 | 0,288 | 0,059 | 0,355 | −0,403 a 0,330 | não |
| C04 Descida do Lago | sim | 0,845 | 0,640 | 0,204 | 0,746 | −0,080 a 0,915 | não |
| C05 | não | 0,672 | 0,146 | 0,526 | 5,382 | 0,022 a 6,107 | não |
| C06 Ferradura | sim | 0,670 | 0,164 | 0,506 | 0,420 | 0,166 a 0,752 | **sim** |
| C07 | sim | 1,330 | 0,363 | 0,968 | 26,720 | −0,040 a 17,256 | não |
| C08 | sim | 0,680 | 0,338 | 0,342 | 1,085 | 0,062 a 1,049 | não |
| C09 | não | 0,262 | 0,125 | 0,137 | 0,309 | −0,056 a 0,482 | não |
| C10 | sim | 0,785 | 0,196 | 0,589 | 15,011 | 0,080 a 26,429 | não |
| C11 Mergulho | não | 0,659 | 0,298 | 0,360 | 0,471 | −1,616 a 0,844 | não |
| **C12 Junção (foco)** | sim | 0,683 | 0,787 | **−0,105** | 0,518 | −1,285 a 0,391 | não |
| C13 | não | 0,143 | 0,169 | −0,026 | 6,312 | −0,272 a 0,392 | não |
| C14 | sim | 0,284 | 0,134 | 0,150 | 0,889 | −0,019 a 0,611 | não |

Em segundos. O ruído é o desvio padrão da linha de base. Ele fica grande nas curvas em que houve rodada.

- **Pelo item 9, com as instruídas do item 6:**
  - o ganho relativo das instruídas é de 67,6% (−33,1% a 89,5%) e o do controle é de 44,8% (−89,7% a 78,9%);
  - a diferença entre os dois é de +22,7 pontos (−53,2 a +167,4);
  - **veredito: não conclusivo.**
- **No desenho original** (só a C12 instruída, as 13 outras como controle):
  - o ganho relativo da C12 é de −15,3% e o do controle é de +67,5%;
  - a diferença entre os dois é de −82,8 pontos (−350,2 a −25,1). O intervalo fica todo abaixo de zero;
  - pela regra do item 9, o veredito é "não conclusivo". Mas o sinal diz que **a curva de foco melhorou menos que as outras**. O ganho da prática não veio da instrução da curva de foco.

## A validação dos ganhos (pedido do Eduardo, 03/12, 23h21: "avalie as duas sessões realizadas hoje e valide os ganhos")

Três conferências, só com as voltas destas duas sessões e com o histórico do 55 (`historico_completo.json`, fora do repositório).

### 1. Um teste diferente do bootstrap: a permutação exata

Juntei as voltas das duas sessões e testei todas as formas de dividi-las em dois grupos do mesmo tamanho. O p mostra que fração dessas divisões dá uma diferença de mediana igual ou maior que a medida. Ele não depende de sorteio.

| voltas | linha de base 1 | prática | diferença da mediana | p unilateral exato |
|---|---|---|---|---|
| limpas (4 e 4) | 1:30,979; 1:31,057; 1:32,602; 1:38,828 | 1:27,600; 1:27,793; 1:28,818; 1:30,241 | 3,524 s | **0,029** (70 divisões) |
| completas (9 e 7) | as 4 limpas e mais 5 com rodada | as 4 limpas e mais 3 com rodada | 8,850 s | 0,112 (11.440 divisões) |

- **As 4 limpas da prática foram todas mais rápidas que as 4 limpas da linha de base.** O ganho na volta limpa se confirma pelos dois métodos.
- **Com todas as voltas, o ganho não se confirma** pelos dois métodos. As rodadas aconteceram nas duas sessões: 5 de 9 na linha de base e 3 de 7 na prática.

### 2. As duas sessões no histórico

A mediana das voltas limpas das sessões com 3 limpas ou mais, de 04/10 a 03/12, em 19 sessões:

- **A prática (1:28,305) é a melhor mediana de limpas de todas as sessões.** As seguintes são 24/10 (1:28,580) e 21/10 (1:29,030). A melhor volta dela (1:27,600) não é a melhor de todas, que é 1:26,568, de 24/10.
- **A linha de base 1 (1:31,830) fica no 13.º lugar,** no meio das sessões sem ferramenta no jogo de outubro (de 1:29,547 a 1:33,458). Ela está perto do seu nível de antes do sistema (mediana de 1:31,137, no estudo com e sem o sistema). Com garoa, não ficou fora da sua faixa de sempre.
- **Contra o histórico com o sistema** (mediana das limpas de 1:29,714, de 18/10 a 26/11), a prática ficou 1,4 s mais rápida. É o mesmo tamanho do ganho do sistema no histórico (1,4 s).

### 3. O efeito do tempo seco, pelas curvas de controle

- **As curvas sem instrução também ficaram mais rápidas.** São C03, C05, C09, C11 e C13. A soma delas caiu 1,105 s (−2,051 a 7,361 s), com um ganho relativo de 45%.
- **O ganho espalhado pela pista inteira** combina com uma causa que vale para todas as curvas, como o tempo seco e a familiaridade. Não combina com a instrução de uma curva.
- **A curva de foco, a Junção, foi a única que piorou** entre as curvas que mais perdiam na linha de base.

### O resultado da validação

| pergunta | resposta |
|---|---|
| A prática foi mais rápida nas voltas limpas? | **Sim, confirmado** pelo bootstrap (1,5 a 10,5 s) e pela permutação exata (p = 0,029). |
| E contando todas as voltas, com as rodadas? | **Não confirmado** (bootstrap e permutação). |
| Ficou mais consistente? | **Não confirmado** (taxa de limpas, faixa e desvio). |
| O ganho é grande para você? | **Sim:** é a melhor mediana de limpas das 19 sessões do histórico. |
| O ganho veio do engenheiro? | **Não dá para dizer.** A curva de foco não melhorou, as curvas de controle melhoraram, e o tempo mudou de garoa para seco entre as sessões. |

## Para a monografia: o ganho de tempo com o app (pedido do Eduardo, 03/12, 23h28)

**O pedido:** "a primeira sessão foi gravada sem o engenheiro e o app, praticamente apenas o jogo, e a segunda sessão foi com o engenheiro e o app. O foco é mostrar o ganho de tempo que o piloto teve com o uso do app para colocar na monografia."

**Como as duas sessões entram:**
- **sem o app:** a linha de base 1. O app do jogo estava fora da pasta do jogo e o backend rodou só para gravar (`AT_ENGENHEIRO=desligado`). Não houve voz, bipe, marca, minimapa nem janela. Foi só o jogo;
- **com o app:** a prática. O app do jogo 0.12.1 e o backend estavam com o engenheiro ligado. Houve rádio, minimapa, marca no asfalto e engenheiro. Nas voltas 2 a 6 do rádio, ele deu bipes e falas na Junção. Da volta 7 em diante, deu bipes em oito curvas e falas em cinco.

**A figura por curva (ajuste de 23h34):** `docs/monografia/imagens/fig_4_pratica_por_curva.png` (script `backend/ml/scripts/pratica_55_figura_por_curva.py`). Para cada curva, a mediana da perda na prática menos a da linha de base, com negativo = ganho, e o intervalo de 95%. As instruídas ficam em verde, as de controle em azul, e a Junção, a curva de foco, aparece destacada. Os intervalos que passam da escala terminam numa seta, com o valor escrito.

**A figura:** `docs/monografia/imagens/fig_4_pratica_sem_e_com_o_sistema.png` (script `backend/ml/scripts/pratica_55_figura.py`). Cada volta completa é um ponto: cheio quando a volta é limpa, vazado quando teve rodada. A linha de cada sessão é a mediana das voltas limpas.

**Os números para o texto:**

| | sem o app | com o app | ganho |
|---|---|---|---|
| mediana das voltas limpas | 1:31,830 | 1:28,305 | **3,524 s (3,8%)**, confirmado |
| melhor volta limpa | 1:30,979 | 1:27,600 | 3,379 s (3,7%) |
| distância da mediana das limpas para a volta de referência (1:24,552) | 7,28 s | 3,75 s | **caiu 48%** |
| voltas limpas / completas | 4 de 9 (44%) | 4 de 7 (57%) | não confirmado |

**Sugestão de texto (seção de resultados):**

> Para medir o efeito do aplicativo no tempo de volta, o piloto fez duas sessões em Interlagos no mesmo dia, com o mesmo carro, o mesmo acerto e o mesmo equipamento. Na primeira, sem o aplicativo, o jogo rodou sozinho: o retorno do sistema foi desligado e só a telemetria foi gravada. Na segunda, com o aplicativo, o piloto teve o rádio, o minimapa, a marca de frenagem no asfalto e o engenheiro virtual.
>
> A medida principal, definida antes das sessões, foi a mediana do tempo de todas as voltas completas, inclusive as com rodada. Ela caiu de 1:39,091 sem o aplicativo para 1:30,241 com ele, mas a diferença não foi confirmada. O intervalo de 95% por bootstrap foi de −8,1 a 38,6 s, e o teste de permutação exata deu p = 0,112. As rodadas aconteceram nas duas sessões, cinco em nove voltas sem o aplicativo e três em sete com ele, e espalharam demais os tempos. A taxa de voltas limpas também não mudou de forma confirmada (de 44% para 57%).
>
> Numa medida secundária, a mediana das voltas limpas, o aplicativo coincidiu com um ganho. Ela caiu de 1:31,830 para 1:28,305, ou seja, 3,5 s (3,8%), com intervalo de 95% de 1,5 a 10,5 s. O teste de permutação exata deu p = 0,029, porque as quatro voltas limpas com o aplicativo foram mais rápidas que as quatro sem ele. Esse intervalo vem de apenas quatro voltas por sessão e por isso é instável: uma volta a mais ou a menos pode mudá-lo bastante. A melhor volta limpa caiu de 1:30,979 para 1:27,600. A distância da mediana das voltas limpas para a volta de referência (1:24,552) caiu de 7,3 s para 3,8 s. A mediana de 1:28,305 foi a melhor das 19 sessões registradas desde outubro. A sessão sem o aplicativo ficou na faixa das sessões anteriores ao sistema (Figura X).
>
> O histórico do piloto aponta na mesma direção. Nas 24 sessões de outubro e novembro, as voltas limpas com o sistema no jogo foram 1,4 s mais rápidas que as de antes dele, com intervalo de 95% de 0,4 a 2,3 s. Essa comparação é exploratória.

**Sugestão de texto (limitações), para o texto não prometer mais do que a medida mostra (ADR 0012):**

> A comparação tem limites. As duas sessões tiveram condições de pista diferentes: garoa na primeira e pista seca na segunda. A sessão com o aplicativo veio depois da outra, no mesmo dia. As configurações do engenheiro mudaram no meio da sessão. Foram poucas voltas: nove completas sem o aplicativo e sete com ele. A curva em que o engenheiro concentrou a instrução, a Junção, não melhorou. As curvas sem instrução melhoraram junto com as demais. O retorno do engenheiro na Junção pode ter medido a freada pelo primeiro toque no pedal, e não pela frenagem forte. Nesse caso, ele pediu ao piloto uma correção maior do que a necessária. Por isso, o ganho medido é o do piloto com o aplicativo ligado, e não pode ser atribuído só a uma ferramenta dele. O teste de retenção, sem o aplicativo um dia depois, não foi feito. O estudo não mede quanto do ganho o piloto mantém sem o sistema.

## O que impede atribuir ao engenheiro

1. **O tempo mudou entre as fases:** garoa na linha de base 1 e tempo seco na prática, com a pista 4 °C mais quente. Só isso pode explicar segundos de diferença. As duas fases deveriam ter o mesmo preset (ADR 0035, item 3).
2. **A ordem:** a prática veio depois da linha de base, no mesmo dia. A familiaridade com a pista entra junto (emenda das 14h20, item 2).
3. **As chaves mudaram** na volta 7. Da troca em diante, nove curvas receberam instrução, e só cinco ficaram de controle.
4. **O tamanho:** 7 voltas completas e 4 limpas na prática, contra pelo menos 15 voltas que contam no ADR.
5. **O retorno da curva de foco pode ter medido a freada pelo primeiro toque no pedal.** Na Junção, o engenheiro conta a freada quando o freio passa de 0,15. O Eduardo encostava no pedal 10 a 33 m antes da frenagem forte. Os avisos "freou X m antes do ponto" podem ter pedido uma correção maior do que a necessária, o que ajuda a explicar a Junção sem ganho. Veja `docs/handoff/2026-12-03_55_proposta_pedido_futuro_freada_da_juncao.md`.
6. **Os tempos foram ouvidos no jogo.** O rádio diz o tempo de cada volta durante a prática. Ver números depois da prática não muda a prática já feita. Mas agora a retenção começa sabendo os tempos da linha de base e da prática. Isso fica registrado como limitação.

## Para a monografia (sugestão de texto)

> Na prática com o engenheiro ligado, a medida principal, a mediana de todas as voltas completas, não teve diferença confirmada (de 1:39,091 para 1:30,241, intervalo de 95% de −8,1 a 38,6 s), porque as rodadas aconteceram nas duas fases. A consistência também não mudou de forma confirmada. Numa medida secundária, a mediana das voltas limpas ficou 3,5 s mais rápida (intervalo de 1,5 a 10,5 s), e a melhor volta limpa caiu de 1:30,979 para 1:27,600. Esse intervalo vem de quatro voltas por fase e por isso é instável. A curva de foco do engenheiro não melhorou, enquanto curvas sem instrução melhoraram. O retorno na curva de foco pode ter medido a freada pelo primeiro toque no pedal. A linha de base foi feita com garoa e a prática com pista seca, e as chaves do engenheiro mudaram no meio da prática. Por isso o ganho medido não pode ser atribuído ao engenheiro.

## O que falta

- **A retenção não será feita.** É a decisão do Eduardo, no chat, em 03/12 às 23h20: "pule esse teste de 24h". Pela emenda de 03/12, 14h20, item 3:
  - **a pergunta do aprendizado** (retenção contra linha de base, itens 8 e 9) fica **"não executada"**;
  - **o relatório do 55 traz só a pergunta do desempenho com o engenheiro ligado,** que é este relatório;
  - **a monografia diz** que o efeito medido é o do sistema ligado, e não o aprendizado que fica depois. A decisão do preset da retenção (23h09, logo abaixo) ficou sem efeito.
- **(Sem efeito: a retenção não será feita.) O preset da retenção: seco, como a prática.** É a decisão do Eduardo, no chat, em 03/12 às 23h09 ("Seco, como a prática"), tomada depois de ele ver os números desta análise.
  - **Na retenção:** `sol_04_windy`, pista a 29 °C, ar a 26 °C. O resto fica igual à linha de base 1 e à prática.
  - **A conferência da retenção** compara o `race.ini` com a prática (`sol_04_windy`, `ROAD=29`), e não com a cópia da linha de base 1.
  - **A consequência:** a retenção fica comparável com a prática. Contra a linha de base 1, que foi com garoa, a diferença de tempo entra junto na pergunta do aprendizado (itens 8 e 9). O relatório da Parte C tem de dizer isso. Uma linha de base nova no seco não entra, pelo item 11, porque os números já foram vistos.
- **As chaves do engenheiro** estão hoje em iniciante/"inteira" no `data/radio/engenheiro_config.json`. A retenção é sem o engenheiro, então isso não a afeta. Para uma prática nova, a decisão é do Eduardo.
- **O pedido futuro da Junção:** `docs/handoff/2026-12-03_55_proposta_pedido_futuro_freada_da_juncao.md`.

## Envio

Nada foi enviado ao remoto. Para enviar:

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55 push -u origin etapa/avaliacao-do-aprendizado
```
