# Pedido 55, Parte D e estudo da consistência: relatório

- **Responde a:** `docs/prompts/2026-12-02_55_avaliacao-do-aprendizado.md`, Parte D (itens 1 a 6), e ao estudo da consistência pedido pelo Eduardo em 03/12, 14h20 (ADR 0035, emendas de 03/12). Feito por uma sessão aberta pela coordenação do pedido 55.
- **Refeito com a decisão do Eduardo de 03/12, 14h49:** "Com as anotações". Veja a seção logo abaixo.
- **Completado pelo pedido do Eduardo no chat desta sessão, 03/12, 15h18:** a comparação com e sem o sistema no jogo, a regra do sinal explicada, a linha de base de hoje e as gravações de maio a agosto. Veja a seção "Com e sem o sistema".
- **Pasta e branch:** `C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55`, `etapa/avaliacao-do-aprendizado`.
- **Commits:**
  - `d0e900c6` Pedido 55, Parte D e consistencia: os scripts historico_55_, os numeros e as duas figuras;
  - `5e75120d` Pedido 55, Parte D e consistencia: o relatorio (a tabela, as respostas, a conferencia com a tela Evolucao e as sugestoes de texto);
  - `fbb7e538` Pedido 55, Parte D e consistencia: o comeco de outubro com as anotacoes (decisao do Eduardo, 03/12 14h49);
  - `1c37aca6` Pedido 55, Parte D e consistencia: o hash fbb7e538 no relatorio;
  - `a99ffc4b` Pedido 55, Parte D e consistencia: com e sem o sistema no jogo (pedido do Eduardo, 03/12 15h18);
  - `f7b3ad31` o hash a99ffc4b no relatorio;
  - o commit dos ajustes de 03/12, 23h34 (item 1 do pedido de ajustes): as duas figuras, "37 gravações, em 21 sessões" e as análises marcadas como exploratórias. O hash está no relatório da prática e no chat.
- **Merges:** nenhum.
- **Ajustes de 03/12, 23h34:** a figura da evolução sem o ponto e vírgula no eixo X e com a linha de 1:28,000; a de consistência com a contagem nos dois painéis; o texto com "37 gravações, em 21 sessões com voltas do piloto"; a consistência e a comparação com e sem o sistema marcadas como exploratórias.
- **Arquivos de handoff gerados:**
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_historico.json` (os números);
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_historico_relatorio.md` (este relatório);
  - `docs/monografia/imagens/fig_4_historico_evolucao.png` e `fig_4_historico_consistencia.png` (as figuras);
  - `backend/ml/scripts/historico_55_ler.py`, `historico_55_analise.py` e `historico_55_figuras.py` (os scripts).
- **Não mexi** no relatório principal do 55 nem no ADR 0035, que são da coordenação.

## Correção de 11/12: as voltas com ida aos boxes

**Os números do resto deste relatório são os de 03/12, sem a correção. Onde houver diferença, valem os desta seção. Nenhum veredito mudou.**

- **Quem pediu:** o Eduardo, em 11/12, às 22h01 ("Sim, procure").
- **O que foi procurado:** em todos os quadros das 43 gravações (as 37 deste relatório, a prática, a ABBA e a retenção), o carro que salta para a vaga dos boxes com o combustível subindo no meio da volta. A leitura foi só leitura.
- **O que apareceu:** 15 voltas contavam como completas e têm ida aos boxes que o detector (`ai_detector.pit_lap`) não marcou: 14 do histórico e a da linha de base 1.
  - Elas estão em 04/10 (3), 05/10 (3), 09/10 (1), 16/10 (1), 24/10 (2), 01/11 (3), 21/11 (1) e 03/12 (1).
  - Pela regra, a volta que passa pelo box não é completa. As 15 saem. A regra é a mesma, e a correção foi feita depois de ver os números.
- **O que não muda,** porque nenhuma das 15 é limpa nem válida no store v2:
  - as 153 voltas limpas e as medianas delas;
  - a melhor volta, a tela Evolução e as voltas abaixo de 1:28,000;
  - a figura da evolução, que sai idêntica byte a byte.
- **A conferência do script:** sem a correção, ele repete a conta de 03/12 em todos os campos.

| sessão | completas | taxa de limpas |
|---|---|---|
| 04/10 | 18 → 15 | 61% → 73% |
| 05/10 | 13 → 10 | 54% → 70% |
| 09/10 | 6 → 5 | 50% → 60% |
| 16/10 | 15 → 14 | 73% → 79% |
| 24/10 | 14 → 12 | 57% → 67% |
| 01/11 | 11 → 8 | 55% → 75% |
| 21/11 | 7 → 6 | 57% → 67% |
| 03/12 (linha de base 1) | 9 → 8 | 44% → 50% |
| **todas** | 241 → 226 | — |

| comparação da taxa de limpas | 03/12 | corrigida | veredito |
|---|---|---|---|
| engenheiro contra todas as de antes de 20/11 | 47% e 66%; −18,5 pontos (−43,5 a +6,4) | **50% (8 de 16) e 70% (141 de 202); −19,8 pontos (−45,0 a +5,2)** | não confirmado, igual |
| engenheiro contra o rádio sem o engenheiro | 47% e 59%; −12,0 (−38,8 a +14,5) | 50% e 64%; −13,9 (−40,9 a +13,0) | não confirmado, igual |
| rádio sem o engenheiro contra sem ferramenta | 59% e 68%; −9,4 (−23,4 a +4,5) | 64% e 72%; −8,5 (−22,7 a +5,5) | não confirmado, igual |
| com o sistema contra sem o sistema | 57% e 68%; −11,5 (−24,5 a +1,4) | 61% e 72%; −11,2 (−24,1 a +1,9) | não confirmado, igual |

- **As voltas na faixa e a mediana das completas** mudam pouco, com os mesmos vereditos. A conta só pelo `isAIControlled` também mantém todos.
- **A mediana das limpas** tem os mesmos valores. Os intervalos mudam no máximo 0,07 s, pelo sorteio. A vantagem com o sistema segue em 1,423 s, com intervalo de 0,4 a 2,3 s.
- **A faixa da taxa nas sessões sem o engenheiro** passa de "entre 50% e 89%" para "entre 53% e 89%".
- **Os arquivos:**
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_voltas_com_box.json`, as 15 voltas, com o segundo da volta e o combustível;
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_historico_sem_boxes.json`, a conta corrigida;
  - `docs/monografia/imagens/fig_4_historico_consistencia_sem_boxes.png`, a figura de consistência corrigida.
- **O detector não foi mexido.** Ele só olha perto da linha de chegada e perde a ida aos boxes feita por salto no meio da volta. O store v2 não foi afetado, porque as 15 voltas já eram inválidas.

## A decisão do Eduardo: o começo de outubro com as anotações

- **A decisão é do Eduardo** (03/12, 14h49, pela coordenação): "Com as anotações". Vale a versão da tela Evolução no começo de outubro.
- **O que muda:** a regra do item 2 da Parte D, só para este histórico. As voltas de 04/10 a 13/10 contam como minhas quando o store as conta como minhas pelas anotações do Eduardo:
  - a anotação de sessão (`docs/experimentos/anotacoes_de_sessao.csv`, fonte `anotacao_sessao`): as seis sessões do app instalado de 05/10 a 13/10, gravadas sem o sinal;
  - os rótulos volta a volta de 04/10 (`docs/experimentos/2026-10-04_rotulos_por_volta.csv`, fonte `anotacao`).
- **Essas voltas têm a origem pela anotação do piloto, e não pelo `isAIControlled`.** O resto continua pelo `isAIControlled`.
- **A conta antiga, só pelo sinal,** continua no JSON, no bloco `so_pelo_indicador`, e nas tabelas "sem as anotadas" abaixo, para comparar.
- **A rodada contra a volta do modelo** (a segunda decisão) fica como estava.

## Com e sem o sistema (pedido do Eduardo, 03/12, 15h18)

### O que o Eduardo pediu

- Separar as voltas feitas sem o sistema das feitas com ele.
- O sistema conta a partir de quando um ADR deu as visões funcionando dentro do jogo. Antes disso, eram construção e voltas de teste. Depois, todas as voltas entram.
- Registrar que a sessão de hoje (03/12) foi feita sem o sistema: sem o engenheiro, sem o app do jogo, só o piloto, o volante e o simulador.
- Incluir as gravações de maio em diante, que ficaram fora por não terem o carro registrado.

### A data de início do sistema: 18/10

- **O ADR 0020** (15/10) decidiu fazer o app dentro do jogo. Ele ainda não funcionava.
- **O ADR 0021** (18/10) parte do primeiro teste do rádio dentro do jogo, na sessão de 18/10 às 12h38. É o primeiro registro do sistema funcionando no jogo.
- **Depois vieram** o minimapa com o fantasma (21/10), a freada no minimapa (22/10) e o engenheiro com a marca no asfalto (20/11).
- **Antes de 18/10, nada aparecia dentro do jogo.** O coach existia só no app do Windows, fora da tela do jogo. Por isso, o começo de outubro fica "sem o sistema".
- **A melhor volta de todas** (1:26,568, 24/10) veio seis dias depois do rádio e dois a três dias depois do minimapa. O rádio já estava ligado nessa sessão (o registro `data/radio/2026-10-24_*.jsonl` existe).

### A regra do sinal

- **O sinal é o `isAIControlled`.** É um campo que o próprio jogo publica a cada instante, dizendo se quem dirige o carro é a IA do jogo ou o piloto.
- **A regra do sinal:** uma volta é do piloto quando esse campo diz "piloto" em todas as amostras da volta. Se diz "IA" em toda a volta, ela é da IA. Se muda no meio, ela é mista.
- **O backend grava esse campo desde 03/10** (ADR 0014). As gravações do app instalado de 05/10 a 13/10 não o têm. Nelas vale a anotação do Eduardo, pela decisão de 14h49.
- **Por que importa:** o Eduardo usava o Ctrl+C, a IA do jogo, em várias sessões. Sem o sinal, não se sabe quem dirigiu.

### As gravações de maio a agosto: não entraram, e o motivo

- **São 125 gravações** de 26/05 a 19/08, mais uma vazia de 11/10. Nenhuma tem o carro registrado. Também não têm o sinal, porque são anteriores a 03/10.
- **O store v2 tem 552 voltas válidas delas,** todas de origem "desconhecida" e com o equipamento anterior.
- **527 dessas 552 voltas são mais rápidas que a melhor volta do Eduardo** em todo o histórico (1:26,568). Em sete das nove datas, a mediana fica entre 1:25,0 e 1:26,3. É o ritmo da IA do jogo, cuja melhor volta gravada é 1:24,829 (ADR 0031).
- **O próprio Eduardo registrou** (ADR 0014) que usou a IA nas sessões de 14/06 a 19/06, 20/06 e 09/08, que somam 115 das 122 voltas válidas daquela época.
- **O ADR 0015 registrou** que, nessas sessões, o freio vai de 0 a 0,99 de uma vez. Isso combina com a IA ou com um controle sem pedal analógico, e não com os pedais de 01/10.
- **Por isso, elas não entram como voltas do piloto.** Entrariam como se o Eduardo, antes do sistema, fosse 3 a 5 s mais rápido do que é hoje. Na verdade, quem dirigia era a IA. O problema não é o carro: é quem dirigia e com que equipamento.
- **Se o Eduardo ainda quiser incluí-las,** a forma honesta é numa linha à parte, "maio a agosto, equipamento anterior, origem desconhecida", só como descrição e fora das comparações.

### A sessão de hoje (03/12): sem o sistema, e por que os tempos não foram mostrados

- **Ela está registrada como sem o sistema.** É a linha de base 1 do protocolo: o app do jogo fora da pasta do jogo e o backend com o engenheiro desligado. No JSON, ela tem o grupo `linha de base 1 (sem retorno)` e fica fora do grupo "com o sistema".
- **A análise dela já foi rodada.** As contagens são 11 voltas gravadas, 9 completas, 4 limpas e 5 com rodada.
- **Os tempos dela não foram mostrados por causa do ADR 0035,** que o próprio Eduardo aceitou em 02/12:
  - item 1: entre a linha de base e a prática, e entre a prática e a retenção, o Eduardo não vê os números das sessões. A conferência de cada sessão diz só quantas voltas contam e a origem;
  - item 11: nenhuma regra muda depois de ver os números.
- **O motivo da regra:** se o piloto souber o tempo da linha de base antes da prática e da retenção, ele pode tentar bater esse número. Aí a comparação mede o esforço para bater a marca, e não o efeito do sistema. É o que torna a linha de base uma medida "às cegas".
- **Os tempos estão calculados e guardados** fora do repositório, no arquivo completo do scratchpad. Eles podem ser abertos quando o Eduardo decidir. Abrir agora tira o "às cegas" da avaliação, e o relatório do 55 teria de dizer isso.

### A comparação: com o sistema (18/10 a 26/11) contra sem o sistema (04/10 a 17/10)

Mesmas regras e mesmo bootstrap das outras comparações. A sessão de hoje fica fora dos dois grupos.

> **Análise exploratória.** Esta comparação e o estudo da consistência foram definidos depois de ver dados: a consistência entrou depois de o Eduardo saber a contagem da linha de base 1 (ADR 0035, emenda de 03/12, 14h16), e a comparação com e sem o sistema foi pedida às 15h18, depois da primeira versão deste relatório. No total são **4 comparações de grupos** (engenheiro contra antes de 20/11, engenheiro contra o rádio, rádio contra sem ferramenta, com contra sem o sistema), **cada uma com 4 medidas** (taxa de limpas, voltas na faixa, mediana das completas, mediana das limpas): **16 intervalos** na conta principal. A conta só pelo sinal repete as mesmas 16 perguntas, e as 3 comparações com a linha de base 1 (mais 12 intervalos) foram calculadas e retidas. **Não houve correção para comparações múltiplas:** cada intervalo de 95% vale sozinho. Com 16 intervalos, é de esperar perto de um resultado "confirmado" só pelo acaso, mesmo sem efeito nenhum. Os resultados confirmados devem ser lidos como hipóteses, não como prova.

| medida | sem o sistema | com o sistema | diferença | intervalo de 95% | resultado |
|---|---|---|---|---|---|
| voltas completas | 146 | 86 | | | |
| taxa de limpas | 68% | 57% | −11,5 pontos | −24,5 a +1,4 | não confirmado |
| voltas na faixa | 40% | 41% | +0,3 ponto | −12,9 a +13,3 | não confirmado |
| mediana das completas | 1:32,592 | 1:32,573 | +0,019 s | −3,170 a +1,935 | não confirmado |
| mediana das limpas | 1:31,137 | 1:29,714 | **+1,423 s** | **+0,392 a +2,290** | **mais rápido com o sistema** |
| melhor volta | 1:27,014 (16/10) | 1:26,568 (24/10) | 0,446 s | | descrição |

Sem as anotadas (só pelo sinal), o "sem o sistema" tem 67 completas, e a mediana das limpas fica **2,032 s** mais rápida com o sistema (+0,535 a +2,683). A taxa de limpas e a faixa continuam não confirmadas.

**O que isso diz:**

- **Os segundos:** com o sistema, a volta limpa típica ficou de 1,4 a 2,0 s mais rápida. É uma diferença confirmada pelo bootstrap.
- **A consistência:** não melhorou de forma confirmada. A taxa de limpas até caiu, de 68% para 57%, mas o intervalo contém o zero. A faixa ficou igual.
- **A melhor volta** melhorou 0,446 s. A melhor de antes do sistema (1:27,014) é de 16/10, dois dias antes do rádio.
- **O ganho não pode ser atribuído só ao sistema.** As sessões com o sistema são todas posteriores, com mais horas de pista e mais adaptação ao volante novo. É para separar isso que existem a linha de base, a prática e a retenção do protocolo.
- **Sobre os 2 s numa corrida:** a conta vale para a volta limpa típica, não para todas as voltas. A mediana de todas as voltas completas, com as rodadas e as saídas de pista, não mudou (1:32,592 contra 1:32,573).

## As respostas, primeiro

1. **Mais voltas limpas e maior taxa:** 11/10, com **16 limpas de 18 completas (89%)**. É a sessão com mais limpas e também a de maior taxa. A origem das voltas dela vem da anotação do piloto.
   - Mais limpas, depois dela: 17/10 (2), com 14 de 19 (74%), e 04/10 e 16/10, com 11 cada.
   - Maior taxa com pelo menos 5 completas, depois dela: 05/10 (2), com 10 de 12 (83%), e 07/11, com 6 de 8 (75%).
   - Sem as anotadas, a resposta era 17/10 (2) em limpas e 07/11 em taxa.
   - São todas sessões de outubro e começo de novembro, antes do engenheiro.
2. **A taxa de limpas e as voltas na faixa não aumentaram com o engenheiro.** Contra as sessões de antes de 20/11, já com as anotadas:
   - a taxa de limpas foi de 66% (141 de 215 completas) para 47% (8 de 17). A diferença é de −18,5 pontos, com o intervalo de 95% de −43,5 a +6,4. Ele contém o zero, então **não há diferença confirmada**, e a estimativa aponta para baixo;
   - as voltas na faixa foram de 40% para 41%. A diferença é de +0,7 ponto, com o intervalo de −22,8 a +25,2. **Não há diferença confirmada.**
   - Sem as anotadas, era o mesmo resultado: −16,9 pontos (−41,2 a +8,1) e +5,9 pontos (−17,6 a +30,1).
3. **Contra as sessões só com o rádio** (18/10 a 12/11, sem o engenheiro), o resultado é o mesmo, e as anotadas não entram nessa conta:
   - a taxa de limpas foi de 59% para 47% (−12,0 pontos, de −38,8 a +14,5);
   - as voltas na faixa ficaram em 41% nos dois grupos (+0,3 ponto, de −25,0 a +26,8).
   - **Nenhuma das duas medidas separa o engenheiro do rádio.**
4. **A amostra do engenheiro é pequena:** 17 voltas completas em quatro sessões (20/11, 21/11, 22/11 e 26/11). Eram sessões de desenvolvimento do pedido 52, com o engenheiro em teste e várias rodadas. Os intervalos são largos. O resultado é **"não confirmado"**, e não "piorou".
5. **Com ou sem as anotadas, nenhuma resposta muda de sinal nem de veredito.** A única diferença confirmada continua a ser a mediana das limpas, mais rápida com o rádio do que antes dele: 1,617 s com as anotadas e 2,226 s sem elas.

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
- **O `acs.exe`:** conferido antes de cada gravação e antes de cada conta. Estava fechado o tempo todo, das 14h29 às 14h40 e na conta refeita das 14h51.
- **As anotações:** `docs\experimentos\anotacoes_de_sessao.csv` e `docs\experimentos\2026-10-04_rotulos_por_volta.csv`, lidos da pasta principal, as mesmas que o store v2 usa.

### As gravações

- **Entram 37 gravações** de Interlagos com o `rss_formula_rss_3_v6_2026`, de 04/10 a 03/12. O carro vem do `metadata.json` ou, nas gravações do app instalado de 04/10 a 13/10, da anotação de sessão (`docs/experimentos/anotacoes_de_sessao.csv`).
- **Ficam fora 126 gravações** de Interlagos, de 26/05 a 11/10, **sem o carro registrado.** Não dá para confirmar que eram este carro, e todas são anteriores ao sinal de origem (03/10), ou seja, voltas "desconhecidas". Uma delas, a de 11/10 13h56, está vazia.
- **A pista de teste** (`vhe_interlagos_teste_m1`) fica fora pelo próprio leitor.
- **As demonstrações:** nenhuma gravação lida tem `"demonstracao": true`, e a pasta `data/demonstracao` não foi lida.

### As regras

- **Minha:** a volta com a origem `humano`.
  - **De 04/10 a 13/10, onde o Eduardo anotou,** a origem vem da anotação dele, como no store (decisão de 03/12, 14h49). A anotação de sessão vale para a sessão inteira. O rótulo volta a volta de 04/10 vale quando difere do sinal.
  - **No resto,** a origem vem do `isAIControlled` em todas as amostras (o indicador, sem detector).
  - Com a IA em toda a volta, ela é "IA". Com a IA em parte da volta, é "mista". Sem sinal e sem anotação, seria "desconhecida". Com a decisão, não sobrou nenhuma.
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
| 2026-10-04 | 02h24, 03h21, 03h35, 03h36, 03h40, 03h42, 04h22 | atual | nenhuma | sem ferramenta no jogo (1 volta pela anotação) | 11 / 13 / 2 / 0 | 1:29,390 | 1:33,458 |
| 2026-10-05 | 23h51 de 04/10 (app instalado) | atual | nenhuma | sem ferramenta no jogo, origem pela anotação | 7 / 0 / 0 / 0 | 1:30,218 | 1:31,396 |
| 2026-10-05-2 | 20h33 (app instalado) | atual | nenhuma | sem ferramenta no jogo, origem pela anotação | 11 / 0 / 0 / 0 | 1:30,629 | 1:32,596 |
| 2026-10-09 | 23h56 de 08/10 (app instalado) | atual | nenhuma | sem ferramenta no jogo, origem pela anotação | 4 / 0 / 0 / 0 | 1:30,614 | 1:32,849 |
| 2026-10-10 | 09h57 (app instalado) | atual | nenhuma | sem ferramenta no jogo, origem pela anotação | 12 / 0 / 0 / 0 | 1:30,313 | 1:32,206 |
| 2026-10-11 | 14h16, 14h19 (app instalado) | atual | nenhuma | sem ferramenta no jogo, origem pela anotação | 16 / 0 / 0 / 0 | 1:27,594 | 1:29,547 |
| 2026-10-13 | 19h24 (app instalado) | atual | nenhuma | sem ferramenta no jogo, origem pela anotação | 9 / 0 / 0 / 0 | 1:29,768 | 1:30,365 |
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
- **A coluna "minha"** conta as válidas, únicas e fora do box. A melhor e a mediana usam só as que contam no store, por isso o número de voltas delas pode ser menor (05/10-2: 10 de 11; 10/10: 11 de 12; 13/10: 7 de 9, com o relógio não conferido ou suspeito).
- **As voltas da IA (Ctrl+C):** só em 04/10 (13 válidas da IA e 2 mistas, pelos rótulos volta a volta do Eduardo) e em 22/10 (a única válida é da IA). Ficam fora de tudo.
- **Em 04/10,** os rótulos volta a volta mudam a origem de três voltas válidas em relação ao sinal: uma passa a minha (e conta no store) e duas passam a mistas. Pelo sinal, eram 10 minhas e 16 da IA.
- **As sessões de 05/10 a 13/10** foram gravadas pelo app instalado, sem o sinal. Pelo sinal, todas as voltas delas seriam desconhecidas. Pela decisão do Eduardo, contam como dele pela anotação de sessão.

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
- **12 voltas minhas, das que contam, ficaram abaixo de 1:28,000,** em 7 sessões:
  - 11/10: 4 voltas (1:27,594, 1:27,666, 1:27,795 e 1:27,917), pela anotação;
  - 16/10: 2 voltas (1:27,014 e 1:27,438);
  - 17/10: 1 volta (1:27,619);
  - 21/10: 1 volta (1:26,876);
  - 24/10: 2 voltas (1:26,568 e 1:27,382);
  - 12/11: 1 volta (1:27,963);
  - 26/11: 1 volta (1:27,884), com o engenheiro.
- **A melhor e a mediana por período** (voltas minhas que contam no store):

| período | sessões | voltas | melhor | mediana |
|---|---|---|---|---|
| primeira semana de outubro (01/10 a 07/10) | 04/10, 05/10 e 05/10 (2) | 28 | 1:29,390 | 1:32,746 |
| fim de outubro (21/10 a 31/10) | 21/10 e 24/10 | 17 | 1:26,568 | 1:28,841 |
| novembro (01/11 a 30/11) | 01/11 a 26/11 (7 sessões) | 26 | 1:27,884 | 1:31,263 |

- Na primeira semana, 18 das 28 voltas têm a origem pela anotação do Eduardo (as de 05/10 e uma de 04/10).
- Sem as anotadas, a primeira semana seria só 04/10: 10 voltas, 1:29,390 e mediana 1:33,231. A melhor não muda.
- Do começo ao fim de outubro, a melhor caiu 2,822 s e a mediana 3,905 s. Em novembro, a melhor e a mediana ficaram mais altas que no fim de outubro.

## Parte D, item 4: a figura

`docs/monografia/imagens/fig_4_historico_evolucao.png`:

- **O que mostra:** a melhor volta (marcador cheio) e a mediana (marcador vazado) de cada sessão, ao longo do tempo.
- **As cores e os marcadores:** o grupo de ferramentas de cada sessão.
- **As linhas verticais:** a chegada do rádio, do minimapa, da freada no minimapa e do engenheiro com a marca no asfalto. O eixo diz que o equipamento é o de 01/10.
- **A linha tracejada:** a volta do modelo, 1:24,552.
- **As sessões com a origem pela anotação do piloto** (05/10 a 13/10) aparecem na cor do grupo "sem ferramenta", com um marcador próprio, o hexágono, e a legenda "Sem ferramenta, origem pela anotação do piloto". A sessão de 04/10 fica com o marcador comum, porque só uma das 11 voltas dela vem da anotação.
- **A linha de base 1** não aparece, porque os tempos dela estão retidos.

## O estudo da consistência

### A tabela por sessão (só as voltas `humano`)

| sessão | grupo | completas | limpas | taxa de limpas | completas com rodada | mediana das completas | melhor limpa | desvio das limpas (s) | IQR das limpas (s) | na faixa |
|---|---|---|---|---|---|---|---|---|---|---|
| 04/10 | sem ferramenta no jogo (rótulos de 04/10) | 18 | 11 | 61% | 7 | 1:35,276 | 1:29,390 | 2,397 | 2,201 | 6/18 (33%) |
| 05/10 | sem ferramenta, pela anotação | 13 | 7 | 54% | 5 | 1:32,818 | 1:30,218 | 1,205 | 1,834 | 7/13 (54%) |
| 05/10 (2) | sem ferramenta, pela anotação | 12 | 10 | 83% | 1 | 1:33,523 | 1:30,629 | 3,537 | 3,033 | 5/12 (42%) |
| 09/10 | sem ferramenta, pela anotação | 6 | 3 | 50% | 3 | 1:34,886 | 1:30,614 | 1,528 | 1,527 | 2/6 (33%) |
| 10/10 | sem ferramenta, pela anotação | 17 | 10 | 59% | 7 | 1:32,651 | 1:30,313 | 1,276 | 1,770 | 8/17 (47%) |
| 11/10 | sem ferramenta, pela anotação | 18 | **16** | **89%** | 2 | 1:29,653 | 1:27,594 | 1,263 | 2,463 | 11/18 (61%) |
| 13/10 | sem ferramenta, pela anotação | 11 | 7 | 64% | 2 | 1:31,697 | 1:29,768 | 0,980 | 1,120 | 6/11 (55%) |
| 16/10 | sem ferramenta no jogo | 15 | 11 | 73% | 4 | 1:31,794 | 1:27,014 | 3,439 | 3,764 | 4/15 (27%) |
| 17/10 | sem ferramenta no jogo | 17 | 11 | 65% | 5 | 1:33,016 | 1:27,619 | 2,238 | 3,158 | 4/17 (24%) |
| 17/10 (2) | sem ferramenta no jogo | 19 | 14 | 74% | 4 | 1:32,034 | 1:28,132 | 1,974 | 2,205 | 6/19 (32%) |
| 18/10 | rádio (uma gravação não confirmada) | 14 | 9 | 64% | 5 | 1:32,062 | 1:29,061 | 1,581 | 1,115 | 7/14 (50%) |
| 21/10 | rádio, sem engenheiro | 15 | 8 | 53% | 7 | 1:30,793 | 1:26,876 | 1,362 | 1,984 | 6/15 (40%) |
| 24/10 | rádio, sem engenheiro | 14 | 8 | 57% | 5 | 1:29,270 | 1:26,568 | 0,988 | 1,307 | 7/14 (50%) |
| 01/11 | rádio, sem engenheiro | 11 | 6 | 55% | 5 | 1:36,400 | 1:29,433 | 2,614 | 2,949 | 2/11 (18%) |
| 07/11 | rádio (uma gravação não confirmada) | 8 | 6 | 75% | 2 | 1:31,947 | 1:28,247 | 4,545 | 3,975 | 3/8 (38%) |
| 12/11 | rádio, sem engenheiro | 7 | 4 | 57% | 2 | 1:31,342 | 1:27,963 | 1,565 | 2,070 | 3/7 (43%) |
| 20/11 | engenheiro | 3 | 1 | 33% | 2 | 1:42,054 | 1:32,075 | — | — | 1/3 (33%) |
| 21/11 | engenheiro | 7 | 4 | 57% | 3 | 1:36,568 | 1:31,185 | 2,253 | 2,021 | 2/7 (29%) |
| 22/11 | engenheiro | 4 | 1 | 25% | 3 | 1:45,815 | 1:30,403 | — | — | 1/4 (25%) |
| 26/11 | engenheiro | 3 | 2 | 67% | 0 | 1:27,972 | 1:27,884 | 1,111 | 0,786 | 3/3 (100%) |
| 03/12 | linha de base 1 (sem retorno) | 9 | 4 | 44% | 5 | retido | retido | retido | retido | retido |

- **Em 04/10, pelo sinal só,** eram 16 completas, 10 limpas (62%), desvio 2,522, IQR 2,554 e 6/16 na faixa.
- **As sessões de 05/10 a 13/10** entram pela anotação. Pelo sinal só, ficariam fora desta tabela.

### As comparações (bootstrap, semente 55, 10.000 reamostragens)

> **Análise exploratória.** Esta comparação e o estudo da consistência foram definidos depois de ver dados: a consistência entrou depois de o Eduardo saber a contagem da linha de base 1 (ADR 0035, emenda de 03/12, 14h16), e a comparação com e sem o sistema foi pedida às 15h18, depois da primeira versão deste relatório. No total são **4 comparações de grupos** (engenheiro contra antes de 20/11, engenheiro contra o rádio, rádio contra sem ferramenta, com contra sem o sistema), **cada uma com 4 medidas** (taxa de limpas, voltas na faixa, mediana das completas, mediana das limpas): **16 intervalos** na conta principal. A conta só pelo sinal repete as mesmas 16 perguntas, e as 3 comparações com a linha de base 1 (mais 12 intervalos) foram calculadas e retidas. **Não houve correção para comparações múltiplas:** cada intervalo de 95% vale sozinho. Com 16 intervalos, é de esperar perto de um resultado "confirmado" só pelo acaso, mesmo sem efeito nenhum. Os resultados confirmados devem ser lidos como hipóteses, não como prova.

Diferença = grupo com o engenheiro (ou o mais novo) menos o outro. Para a mediana, a diferença é o outro menos o mais novo, positiva quando o mais novo foi mais rápido.

**Com as anotadas** (a conta principal, pela decisão do Eduardo):

| comparação | medida | antes | depois | diferença | intervalo de 95% | resultado |
|---|---|---|---|---|---|---|
| engenheiro (17 completas) contra todas as de antes de 20/11 (215) | taxa de limpas | 66% | 47% | −18,5 pontos | −43,5 a +6,4 | não confirmado |
| | voltas na faixa | 40% | 41% | +0,7 ponto | −22,8 a +25,2 | não confirmado |
| | mediana das completas | 1:32,300 | 1:36,568 | −4,268 s | −18,740 a +1,086 | não confirmado |
| | mediana das limpas | 1:30,741 | 1:31,630 | −0,889 s | −2,953 a +1,242 | não confirmado |
| engenheiro (17) contra o rádio sem o engenheiro (66) | taxa de limpas | 59% | 47% | −12,0 pontos | −38,8 a +14,5 | não confirmado |
| | voltas na faixa | 41% | 41% | +0,3 ponto | −25,0 a +26,8 | não confirmado |
| | mediana das completas | 1:31,635 | 1:36,568 | −4,933 s | −19,860 a +1,568 | não confirmado |
| | mediana das limpas | 1:29,520 | 1:31,630 | −2,110 s | −4,148 a +0,043 | não confirmado |
| rádio sem o engenheiro (66) contra sem ferramenta no jogo (146) | taxa de limpas | 68% | 59% | −9,4 pontos | −23,4 a +4,5 | não confirmado |
| | voltas na faixa | 40% | 41% | +0,5 ponto | −13,8 a +14,7 | não confirmado |
| | mediana das completas | 1:32,592 | 1:31,635 | +0,957 s | −2,319 a +2,538 | não confirmado |
| | mediana das limpas | 1:31,137 | 1:29,520 | **+1,617 s** | **+0,594 a +2,422** | **mais rápido com o rádio** |

**Sem as anotadas** (só pelo `isAIControlled`, a conta da primeira versão deste relatório):

| comparação | medida | antes | depois | diferença | intervalo de 95% | resultado |
|---|---|---|---|---|---|---|
| engenheiro (17 completas) contra todas as de antes de 20/11 (136) | taxa de limpas | 64% | 47% | −16,9 pontos | −41,2 a +8,1 | não confirmado |
| | voltas na faixa | 35% | 41% | +5,9 pontos | −17,6 a +30,1 | não confirmado |
| | mediana das completas | 1:32,640 | 1:36,568 | −3,928 s | −18,740 a +1,455 | não confirmado |
| | mediana das limpas | 1:30,402 | 1:31,630 | −1,228 s | −3,379 a +0,938 | não confirmado |
| engenheiro (17) contra o rádio sem o engenheiro (66) | todas as medidas | | | | | igual à tabela de cima |
| rádio sem o engenheiro (66) contra sem ferramenta no jogo (67) | taxa de limpas | 69% | 59% | −9,6 pontos | −26,0 a +7,0 | não confirmado |
| | voltas na faixa | 30% | 41% | +11,1 pontos | −5,5 a +27,5 | não confirmado |
| | mediana das completas | 1:33,016 | 1:31,635 | +1,381 s | −1,903 a +3,945 | não confirmado |
| | mediana das limpas | 1:31,746 | 1:29,520 | **+2,226 s** | **+0,763 a +2,861** | **mais rápido com o rádio** |

- **As anotadas não mudam nenhum veredito.** Elas entram só no grupo "sem ferramenta no jogo", que passa de 67 para 146 completas.
- **O que elas mudam:** o "antes" fica mais limpo (taxa de 64% para 66%) e mais na faixa (de 35% para 40%). A vantagem do rádio na mediana das limpas cai de 2,226 s para 1,617 s, porque 11/10 e 13/10, já rápidas, entram no "antes".
- **A única diferença confirmada** continua a ser a mediana das voltas limpas, mais rápida nas sessões com o rádio do que nas de antes dele. Ela não separa o rádio da prática: as sessões com o rádio são todas posteriores.
- **"As voltas aumentaram depois do engenheiro?"** Não. Nas sessões com o engenheiro houve menos limpas, em proporção, e a diferença não é confirmada.

### As causas misturadas

- **A prática na pista:** os grupos estão em ordem no tempo. Tudo o que é "depois" tem também mais horas de pista.
- **O equipamento:** todas as sessões com o sinal são do equipamento atual. A troca de 01/10 não entra nas comparações, mas a adaptação ao volante novo cai nas primeiras semanas, que são o grupo "sem ferramenta".
- **As versões do sistema:** as sessões do engenheiro (20/11 a 26/11) eram testes do pedido 52. O app do jogo mudou entre elas, de 0.7.0 a 0.10.0, com versões novas no mesmo dia dos testes, falas a corrigir e o foco na Descida do Lago (C04). Não é o engenheiro corrigido de 02/12.
- **As sessões curtas:** as quatro sessões do engenheiro somam 17 completas. A de 20/11 tem 3, e a de 22/11 tem 4.
- **As voltas com a IA (Ctrl+C):** ficam fora. Só pesam em 04/10.
- **A origem pela anotação:** as seis sessões de 05/10 a 13/10 só entram pela palavra do piloto, sem o sinal do jogo. Por isso as comparações aparecem com e sem elas.
- **As condições:** as sessões antigas não têm a conferência do preset (clima, temperatura). A linha de base 1 teve garoa.
- **A medida foi escolhida depois de ver dados:** a consistência entrou depois de o Eduardo saber a contagem da linha de base 1 (ADR 0035, emendas de 03/12). Por isso o estudo é exploratório, com 16 intervalos sem correção para comparações múltiplas (veja o quadro no começo de "As comparações").

## Parte D, item 6: a conferência com a tela Evolução

**O número principal bate:** a melhor volta é 1:26,568, em 24/10, a mesma da tela.

**Com as anotações, batem todas as 16 sessões da tela,** de 04/10 a 12/11: o mesmo número de voltas, a mesma melhor e a mesma mediana.

**A diferença que sobra (registrada, como pede o item 6):**

| sessão da tela | tela Evolução | aqui | causa |
|---|---|---|---|
| 20/11 em diante | não aparecem | aparecem | a tela usa o store v2 de 18/11; as sessões depois disso não estão nele |

- **Na primeira versão deste relatório,** só pelo sinal, o começo de outubro não batia: 04/10 tinha 10 voltas em vez de 11, e 05/10 a 13/10 não tinham nenhuma volta minha. A decisão do Eduardo resolveu isso.

## Sugestões de texto para a monografia

Frases curtas, sem ponto e vírgula nem dois-pontos no meio do texto.

**A evolução durante o desenvolvimento (Parte D):**

> Durante o desenvolvimento, o piloto fez 37 gravações em Interlagos com o mesmo carro, em 21 sessões com voltas do piloto. Todas usaram o volante e os pedais adotados em 1.º de outubro. Nas sessões de 5 a 13 de outubro, o jogo não gravou quem dirigia, e a origem das voltas vem da anotação do próprio piloto. A melhor volta caiu de 1:29,390, na primeira semana de outubro, para 1:26,568, em 24 de outubro. A mediana das voltas que contam caiu de 1:32,746 para 1:28,841 no mesmo período. Doze voltas ficaram abaixo de 1:28,000, em sete sessões. Em novembro, a melhor volta foi 1:27,884 e a mediana subiu para 1:31,263. A volta do modelo, de 1:24,552, ficou cerca de 2 s à frente da melhor volta do piloto.

> Essa evolução descreve o desempenho do piloto enquanto o sistema era construído. Ela não pode ser atribuída ao sistema. O piloto acumulou horas de pista no mesmo período. Ele também se adaptava ao equipamento novo. O próprio sistema mudou de versão quase toda semana. Separar esses efeitos é o papel do protocolo da seção de avaliação.

**Com e sem o sistema (pedido de 03/12, 15h18):**

> O sistema passou a funcionar dentro do jogo em 18 de outubro, com o primeiro teste do rádio. As sessões anteriores, de 4 a 17 de outubro, foram de construção e teste, sem nenhum retorno no jogo. Com o sistema, a mediana das voltas limpas ficou 1,4 s mais rápida, com intervalo de 95% de 0,4 a 2,3 s. A taxa de voltas limpas não aumentou de forma confirmada. As sessões com o sistema vieram depois, com mais prática no volante novo. Por isso, a diferença descreve o desempenho durante o uso, e não prova que o sistema causou o ganho. Esta comparação é exploratória. Ela foi definida depois de ver os dados, junto com outras três, e as 16 medidas não tiveram correção para comparações múltiplas.

**A consistência:**

> A consistência foi medida pela taxa de voltas limpas. Uma volta limpa é completa, válida e sem rodada. A taxa ficou entre 50% e 89% nas sessões de outubro e novembro sem o engenheiro. Nas quatro sessões de teste do engenheiro, ela foi de 47%. A diferença não foi confirmada, porque o intervalo de 95% vai de menos 44 a mais 6 pontos. A fração de voltas a até 1,5 s da mediana também não mudou de forma confirmada. As sessões do engenheiro eram testes curtos de uma versão ainda em ajuste. Por isso, o resultado não confirma nem descarta um efeito do engenheiro sobre a consistência. A análise da consistência é exploratória. A medida foi escolhida depois de ver os primeiros dados da avaliação, e as 16 comparações não tiveram correção para comparações múltiplas.

> A única diferença confirmada foi a mediana das voltas limpas nas sessões com o rádio. Ela ficou 1,6 s abaixo da mediana das sessões anteriores ao rádio. Sem as voltas de origem anotada, a diferença seria de 2,2 s. Essas sessões vieram depois, com mais prática. A diferença, então, não pode ser atribuída ao rádio.

## As decisões

1. **O começo de outubro:** decidido pelo Eduardo em 03/12, 14h49, "Com as anotações". Feito nesta versão.
2. **A rodada contra a volta do modelo:** fica como estava, pela coordenação. A regra vale igual em todas as sessões.

Não sobra decisão aberta neste relatório.

## O que foi enviado ao GitHub

Nada. O `git push` é recusado pelo controle de permissões desta sessão. O comando para rodar pelo terminal:

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55 push -u origin etapa/avaliacao-do-aprendizado
```

Conferido nos commits deste relatório: só scripts, um JSON de 124 KB, duas figuras PNG (168 e 158 KB) e este texto. Nada acima de 50 MB, nenhum segredo, nenhuma gravação, nada de `data\` e nenhum `.ai`.
