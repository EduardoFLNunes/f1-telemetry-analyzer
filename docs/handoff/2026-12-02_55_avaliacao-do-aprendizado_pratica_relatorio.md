# Pedido 55: a prática com o engenheiro contra a linha de base 1 (03/12, noite)

- **Pedido que responde:** o pedido 55 (`docs/prompts/2026-12-02_55_avaliacao-do-aprendizado.md`). A pergunta é a do desempenho com o engenheiro ligado (ADR 0035, emenda de 03/12, 14h20, item 2), pedida pelo Eduardo no chat às 23h01: "realize uma validação com a volta com a sessão sem o engenheiro, para a gente verificar se houve ganho ou não".
- **Branch:** `etapa/avaliacao-do-aprendizado`.
- **Commits:**
  - `0e2f9f8b` Pedido 55, a prática contra a linha de base 1: o script, o JSON, o relatório e a proposta de pedido futuro da Junção.
  - o commit seguinte só põe este hash no relatório.
- **Arquivos de handoff gerados:**
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_pratica_relatorio.md` (este);
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_pratica.json` (a conta inteira, volta a volta);
  - `docs/handoff/2026-12-03_55_proposta_pedido_futuro_freada_da_juncao.md` (o pedido futuro que o Eduardo pediu às 23h01).
- **Script:** `backend/ml/scripts/pratica_55_analise.py`. Ele lê o resultado de `historico_55_ler.py` (fora do repositório) e usa as regras das voltas de `historico_55_analise.py`.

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
| mediana das limpas | 1:31,830 | 1:28,305 | 3,524 s | 1,489 a 10,523 s | **a prática mais rápida** |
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

## O que impede atribuir ao engenheiro

1. **O tempo mudou entre as fases:** garoa na linha de base 1 e tempo seco na prática, com a pista 4 °C mais quente. Só isso pode explicar segundos de diferença. As duas fases deveriam ter o mesmo preset (ADR 0035, item 3).
2. **A ordem:** a prática veio depois da linha de base, no mesmo dia. A familiaridade com a pista entra junto (emenda das 14h20, item 2).
3. **As chaves mudaram** na volta 7. Da troca em diante, nove curvas receberam instrução, e só cinco ficaram de controle.
4. **O tamanho:** 7 voltas completas e 4 limpas na prática, contra pelo menos 15 voltas que contam no ADR.
5. **Os tempos foram ouvidos no jogo.** O rádio diz o tempo de cada volta durante a prática. Ver números depois da prática não muda a prática já feita. Mas agora a retenção começa sabendo os tempos da linha de base e da prática. Isso fica registrado como limitação.

## Para a monografia (sugestão de texto)

> Na prática com o engenheiro ligado, a mediana das voltas limpas ficou 3,5 s mais rápida que na linha de base (intervalo de 95% por bootstrap de 1,5 a 10,5 s), e a melhor volta limpa caiu de 1:30,979 para 1:27,600. A medida principal, a mediana de todas as voltas completas, não teve diferença confirmada, porque as rodadas aconteceram nas duas fases. A consistência também não mudou de forma confirmada. A curva de foco do engenheiro não melhorou, enquanto curvas sem instrução melhoraram. A linha de base foi feita com garoa e a prática com pista seca, e as chaves do engenheiro mudaram no meio da prática. Por isso o ganho medido não pode ser atribuído ao engenheiro.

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
