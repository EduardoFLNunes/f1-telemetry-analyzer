# Pedido 57 — Os testes do efeito do sistema: série temporal, sessão ABBA e retenção

**De:** Eduardo. **Data:** 06/12/2026.
**Tipo:** avaliação. O engenheiro, o rádio, o app do jogo, os modelos e o store v2 **não mudam** neste pedido. Só análise, registro e roteiro.

**Quando começar:** depois que o pedido 56 terminar (com os pedidos 52 e 55 já em `develop`), num chat novo.

**Prazo:** a defesa é entre 08 e 14/12 e a entrega em 15/12. Vou dirigir a sessão ABBA **hoje (06/12) ou amanhã**, e a retenção pelo menos 24 h depois dela. Preciso de cada resultado no mesmo dia em que eu dirigir. **Resultado negativo ou não conclusivo também é resultado**, e entra como veio.

## Por que este pedido

A monografia deixou o objetivo h executado em parte. O ganho que já apareceu (as voltas limpas 1,6 s mais rápidas com o rádio e o minimapa com o fantasma, e 3,5 s mais rápidas na prática de 03/12) tem uma crítica que a banca vai fazer: **as sessões com o sistema vieram depois, com mais horas de pista**. Os três testes respondem a essa crítica de três jeitos:

1. **Série temporal interrompida (sem dirigir):** separa a curva de aprendizado da prática do salto que aparece quando o rádio e o minimapa com o fantasma entraram no jogo, em 18/10.
2. **Sessão ABBA (dirigindo, num dia só):** blocos sem e com o sistema na ordem A, B, B, A. Com essa ordem, a prática acumulada no dia não favorece nenhuma das condições.
3. **Retenção (dirigindo, pelo menos 24 h depois):** o que fica sem o sistema, contra o bloco A1 da sessão ABBA, nas mesmas condições.

## Parte 0 — A pasta

1. Crie a pasta: `git worktree add C:\Users\Dokas\Desktop\f1-telemetry-analyzer-57 -b etapa/efeito-do-sistema develop`. Confira que `develop` já tem os merges dos pedidos 52 e 55. Se não tiver, pare.
2. **O texto deste pedido** está sem commit em `docs\prompts\` da pasta principal. Copie-o para a pasta do 57 e faça dele o primeiro commit. A cópia da pasta principal não é mexida.
3. **O Python:** o ambiente da pasta principal, pelo caminho completo (`C:\Users\Dokas\Desktop\f1-telemetry-analyzer\.venv\Scripts\python.exe`), rodando o código da pasta do 57.
4. **Os dados da pasta principal são só lidos,** pelo caminho completo.
5. **O processador:** antes de cada conta pesada, confira se o `acs.exe` está aberto. Se estiver, espere.
6. **As regras do pedido 55 valem sem mudança:** o que é volta minha (com as anotações, pela minha decisão de 03/12, 14h49), completa, limpa e com rodada (`PERDA_DE_RODADA_S`, contra a volta do modelo de 1:24,552), e o agrupamento das sessões da tela Evolução. Use o código do pedido 55, sem reescrever essas regras.

## Parte A — Registrar antes de qualquer número novo (ADR 0036)

Escreva o **ADR 0036, "Os testes do efeito do sistema"** (confira o número) e commite-o **antes de rodar qualquer conta da Parte C e antes da sessão ABBA**. Ele registra:

1. **O contexto, sem esconder nada:** o ADR é escrito depois de eu conhecer os resultados do pedido 55. Os três testes são novos, com dados novos (ABBA e retenção) ou com uma análise nova, fixada antes de ser rodada (a série temporal). A pergunta do aprendizado do ADR 0035 continua registrada como estava. A minha decisão de 03/12, 23h20, de não fazer a retenção, é revista por mim em 06/12.
2. **A série temporal interrompida:**
   - **os dados:** as minhas voltas limpas das sessões de 04/10 a 26/11, com as regras do pedido 55. As sessões de demonstração e as de 03/12 (do protocolo, com preset fixo) ficam fora;
   - **o eixo da prática:** as voltas acumuladas, ou seja, quantas voltas minhas (todas as gravadas, válidas ou não, com o equipamento de 01/10) vieram antes de cada volta;
   - **o modelo principal:** `tempo = a + b·ln(voltas acumuladas) + c·S + erro`, em que `S` vale 1 nas sessões a partir de 18/10 (o rádio e o minimapa com o fantasma no jogo). O `b` é a curva de aprendizado (a lei de potência da prática, Newell; Rosenbloom, 1981) e o `c` é o salto no nível com o sistema;
   - **a conta:** mínimos quadrados, com o intervalo de 95% por bootstrap das **sessões inteiras**, reamostradas dentro de cada período, 10.000 vezes, semente 57;
   - **o critério:** o efeito é confirmado quando o intervalo de `c` fica todo abaixo de zero (mais rápido com o sistema);
   - **as análises de sensibilidade,** relatadas sem trocar o resultado principal: o eixo em dias, em vez de voltas; só pelo `isAIControlled`, sem as anotações; dois saltos, um em 18/10 (rádio e fantasma) e outro em 20/11 (engenheiro, bipes e marca no asfalto); a mediana por sessão, em vez de volta a volta.
3. **A sessão ABBA:**
   - **os blocos:** A1, B1, B2 e A2, nessa ordem, no mesmo dia, cada um com **8 voltas válidas que contam**, além da volta de saída, em até 15 minutos de pista;
   - **A (sem o sistema):** sem nenhum retorno, como no item 1 do ADR 0035: o engenheiro e o rádio desligados, as janelas do app do jogo fechadas e nenhuma tela do app do Windows aberta. A gravação fica ligada;
   - **B (com o sistema):** o sistema completo, como na prática de 03/12: o rádio, o minimapa com o fantasma, a marca no asfalto e o engenheiro com os bipes. As chaves do engenheiro (`data/radio/engenheiro_config.json`) são conferidas antes de B1 e **não mudam** até o fim de B2;
   - **as condições, iguais nos quatro blocos:** o preset da prática de 03/12 (seco, `sol_04_windy`, pista a 29 °C e ar a 26 °C), o mesmo carro, acerto, câmera e assistências. Nunca o Ctrl+C;
   - **entre os blocos:** eu saio do jogo e faço uma pausa de 5 minutos, em todas as trocas, inclusive entre B1 e B2;
   - **a medida principal:** a mediana das voltas limpas sem o sistema (A1 e A2) menos a mediana das voltas limpas com o sistema (B1 e B2). Positiva quando eu fiquei mais rápido com o sistema;
   - **a conta:** bootstrap estratificado por bloco (reamostra as voltas dentro de cada bloco), 10.000 vezes, semente 57;
   - **o critério:** o efeito é confirmado quando o intervalo de 95% fica todo acima de zero;
   - **as medidas secundárias:** a mesma conta com todas as voltas completas; a taxa de voltas limpas; cada par vizinho (A1 contra B1 e B2 contra A2), para ver se os dois apontam para o mesmo lado; uma regressão do tempo das limpas na condição e na ordem da volta; e o tempo por curva, nas instruídas e nas não instruídas, como no pedido 55;
   - **por que ABBA:** com uma melhora linear ao longo do dia, a posição média dos blocos A e dos blocos B é a mesma, então a prática do dia não favorece nenhuma das condições. O que eu aprender em B e levar para A2 joga contra o sistema, o que torna o teste conservador.
4. **A retenção:**
   - pelo menos 24 h depois do fim da sessão ABBA, sem nenhum retorno do sistema, com o mesmo preset seco, **10 voltas válidas** que contam, em até 25 minutos;
   - **a medida principal:** a mediana das voltas limpas de A1 menos a mediana das voltas limpas da retenção, com o mesmo bootstrap e o mesmo critério da ABBA. A1 é a referência certa porque tem o mesmo preset, sem o sistema, antes da prática com ele;
   - **o critério do ADR 0035** (itens 8 e 9, por curva, contra a linha de base 1 de 03/12) também é calculado e relatado como foi registrado, com a ressalva de que a linha de base 1 foi com garoa.
5. **Nenhuma regra muda depois de ver os números.** Um bloco que não cumprir o item 3 (ou uma retenção que não cumprir o item 4) é registrado e fica como veio, sem ser trocado por outro escolhido depois.
6. **As limitações, registradas antes:** um único piloto; eu vejo o cronômetro do jogo e, nos blocos B, o rádio diz o tempo da volta; os resultados da ABBA ficam prontos antes da retenção e eu vou conhecê-los, porque preciso deles para a defesa; o engenheiro pode medir a freada da Junção pelo primeiro toque no pedal (proposta de pedido futuro do 55), e isso não muda neste pedido.

## Parte B — O roteiro, para mim

Logo depois do commit do ADR 0036, ponha no relatório um roteiro curto, passo a passo:
1. **a sessão ABBA:** como desligar e ligar o sistema entre os blocos, do jeito mais rápido e seguro, como foi feito na linha de base e na prática do pedido 55 (o que eu faço com o app do jogo, o que muda no backend e como conferir, antes de cada bloco, que o sistema está mesmo desligado ou ligado). Se o jeito exigir mexer na pasta do jogo, **eu** faço, pelo roteiro; você não toca na pasta do jogo;
2. **a retenção:** o mesmo, para uma sessão sem o sistema;
3. **o que eu te digo quando terminar** cada sessão, para você começar a análise.

**Não pare aqui:** depois do roteiro, siga para a Parte C, que não precisa de mim no jogo.

## Parte C — A série temporal interrompida (sem dirigir)

1. A tabela de entrada: uma linha por volta minha das sessões do item 2 do ADR 0036, com a sessão, a data, a ordem, as voltas acumuladas, a origem, se é completa, se é limpa, o tempo e o período (sem ferramenta, rádio e fantasma, engenheiro).
2. **Confira as voltas acumuladas** contra as contagens do pedido 55 por sessão. Se não baterem, pare nesse item e registre a diferença e a causa.
3. Rode o modelo principal e as sensibilidades, exatamente como o ADR 0036 diz.
4. **A figura,** para a monografia (fundo branco, 1600 × 900): o tempo das voltas limpas contra as voltas acumuladas, com a curva de aprendizado ajustada antes de 18/10, a extensão dela depois de 18/10 e o nível com o sistema, e a data de cada ferramenta marcada.
5. **Os números da figura** num JSON, uma linha por volta e uma por sessão, para eu montar o gráfico do slide.

## Parte D — A análise da ABBA (depois que eu disser que dirigi)

1. **Confira a sessão** antes da conta: os quatro blocos, a ordem, o preset de cada um (pelo `race.ini` copiado ou pelo registro da sessão), as chaves do engenheiro e se o sistema estava mesmo desligado nos blocos A e ligado nos B (pelos registros do rádio e do engenheiro). O que não bater é registrado.
2. Rode a medida principal e as secundárias, exatamente como o ADR 0036 diz.
3. **A figura,** para a monografia: cada volta da sessão na ordem, colorida por bloco, com a mediana das limpas de cada bloco.
4. **Os números** num JSON, uma linha por volta, com o bloco, o tempo, se é limpa e o tempo de cada curva.

## Parte E — A análise da retenção (depois que eu disser que dirigi)

1. Confira a sessão como na Parte D, item 1.
2. Rode a medida principal e o critério do ADR 0035, exatamente como o ADR 0036 diz.
3. A figura e o JSON, como na Parte D.

## Parte F — O texto para a monografia e os números para os slides

1. **Um rascunho para a monografia,** para eu levar ao chat da monografia: um parágrafo de método para a seção 3.10, um parágrafo de resultado para cada teste (seção 4.7) e o texto novo do objetivo h (capítulo 5). Escreva com pontos e vírgulas no texto corrido, **sem ponto e vírgula e sem dois-pontos**, sem exagerar nem esconder o que deu negativo.
2. **Um quadro-resumo** com os três testes: a medida, o valor, o intervalo de 95%, o critério e o veredito.

## Regras gerais

- **Não invente resultados.** O que os dados não confirmam é "não confirmado".
- **Nenhuma regra muda depois de ver os números.** Se alguma regra do ADR 0036 se mostrar impossível de cumprir, pare e me pergunte antes de mudar.
- **O engenheiro, o rádio, o app do jogo, os modelos e o store v2 não mudam.**
- **Não toque na pasta do jogo nem na pasta da pista.** O `data.acd` e os arquivos do carro nunca são abertos.
- **As gravações e os dados da pasta principal só são lidos.** Não apague, não mova e não copie nenhuma gravação.
- **Não instale nem atualize pacotes.** Se faltar algo, pare e relate.
- **Não contorne nenhuma trava:** se algo parar, pare também e registre o motivo.
- **Branch e commits:** `etapa/efeito-do-sistema`, na pasta do 57. O texto deste pedido é o primeiro commit, o ADR 0036 vem antes de qualquer número novo, e há commits por parte. **Sem merge em `develop`** neste pedido.
- **Envio ao GitHub:** só da branch `etapa/efeito-do-sistema`, por avanço simples. Nunca `--force` nem `--force-with-lease`; `main`, `develop` e as tags não vão neste pedido. Se pedir login, se o envio for recusado ou se o remoto tiver divergido, pare e me avise. Se o controle de permissões da sessão recusar o envio, deixe no relatório o comando para eu rodar pelo terminal. Nenhum token ou senha no chat, nos arquivos ou no relatório.
- **Uma sessão de implementação por vez** (ADR 0008).
- **Documentos em português, com CRLF.**
- **Relatório** em `docs/handoff/2026-12-06_57_efeito-do-sistema_relatorio.md`, na pasta do 57, atualizado ao fim de cada parte, com:
  - o commit do ADR 0036 (hash e hora), antes de qualquer número;
  - o roteiro da Parte B;
  - para cada teste, as conferências, o resultado principal, as secundárias e o veredito pelo critério registrado;
  - os caminhos das figuras e dos JSONs;
  - o rascunho e o quadro da Parte F;
  - o que não foi feito e por quê.
- Se algo do contexto não bater com o repositório ou com os dados, pare e registre no relatório.
