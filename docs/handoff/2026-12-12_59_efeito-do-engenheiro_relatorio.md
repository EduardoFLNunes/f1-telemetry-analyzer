# Relatório do pedido 59 — O efeito do engenheiro, sozinho

- **Pedido que ele responde:** `docs/prompts/2026-12-12_59_efeito-do-engenheiro.md`.
- **Pasta e branch:** `C:\Users\Dokas\Desktop\f1-telemetry-analyzer-59`, branch `etapa/efeito-do-engenheiro` (criada de `etapa/efeito-do-sistema`, `e273a068`, que estava no GitHub e igual à local, conferida por `git ls-remote`). A pasta principal ficou só de leitura, na `etapa/engenheiro`. A branch foi enviada ao GitHub a pedido do Eduardo (12/12, 21h; ver "O envio ao GitHub").
- **Commits:**
  - `a2d4ab89` (12/12, 00h56): o texto do pedido;
  - `86898de4` (12/12, **01h00:53**): o ADR 0037, **antes de qualquer conta**;
  - `124de47b` (12/12, 01h05:51): os scripts, os dois JSON das contas, o questionário e o roteiro. **A primeira conta** (a da obediência) rodou às **01h01:55**, depois do commit do ADR;
  - `6bbff5b4` (12/12, 01h07): "Pedido 59: o relatorio (Partes B a F e o que ficou de fora)";
  - `4f2cc0d9` (12/12, 01h10): "Pedido 59: a correcao do controle (o escopo inteira nao tem controle, ADR 0037 item 2.4), a frase das curvas por tipo e o JSON regerado";
  - o commit seguinte só põe este relatório na versão final (a lista de commits e a linha do advisor); o hash dele é o do topo de `git log` da branch.
- **Arquivos gerados (todos em `docs/handoff/` e `docs/decisoes/`, mais os dois scripts):**
  - `docs/decisoes/0037-efeito-do-engenheiro.md` (e a linha no `README.md` dos ADRs);
  - `backend/ml/scripts/efeito_59_obediencia.py` e `efeito_59_curvas.py` (importam `historico_55_analise.py` e `historico_55_ler.py`; nada reescrito);
  - `docs/handoff/2026-12-12_59_efeito-do-engenheiro_obediencia.json` e `..._curvas.json`;
  - `docs/handoff/2026-12-12_59_efeito-do-engenheiro_questionario.md` (Parte D);
  - `docs/handoff/2026-12-12_59_efeito-do-engenheiro_roteiro_abba_do_engenheiro.md` (Parte E);
  - este relatório.

**Em uma frase:** o engenheiro, sozinho, **não apareceu nos dados que existem**. A obediência (Parte B) deu "não confirmado", com apenas 13 casos utilizáveis em 73; as curvas instruídas (Parte C) não ganharam mais que as de controle, e a medida que separaria o engenheiro (a ABBA da Parte E) **não foi dirigida**, então o engenheiro isolado **não foi medido**.

## Parte 0 e Parte A

- A branch estava igual no GitHub e na pasta `-57` (`e273a068`). A pasta nova foi criada com `git worktree add ... -b etapa/efeito-do-engenheiro etapa/efeito-do-sistema`. O texto do pedido (que estava sem commit na principal) foi copiado como o primeiro commit.
- Usei o `.venv` da pasta principal. Nenhum pacote instalado ou atualizado. `acs.exe` fechado antes de cada conta (conferido por `tasklist`). Nada gravado em `data\recordings`. Não toquei nas pastas -47, -48, -53, -55 e -57, na pasta do jogo e na da pista.
- **O ADR 0037** (número livre, 0037) fixa, antes de qualquer número: as perguntas e as medidas das Partes B a E; o formato de cada versão do engenheiro; a regra da volta (`sequence = volta − 1`, conferida pelo `tempoS`); o delta como medida (a queda da perda na curva da volta conferida contra a anterior); o bootstrap por par de voltas (10.000, semente 59, percentis); o critério (intervalo todo de um lado de zero); o mínimo de 5 casos por condição; a regra do tipo de curva (`ΔV ≥ 80` forte, `30 a 80` leve, `< 30` apoio); o que cada resultado quer dizer; e que **sessão gravada depois do ADR não entra nas contas**.
- **O que mudou por ter lido o código** (e não estava no pedido): ver a Parte E. A marca no asfalto é do engenheiro.
- **O advisor** foi chamado depois de ler o pedido e antes do ADR (ele apontou o deslocamento das voltas, o que "aplicada" mede, o formato por versão, os tipos, o corte dos tipos de curva, a unidade do bootstrap e a sessão de hoje; todos os pontos entraram no ADR). A chamada final, com o relatório já gravado e commitado, apontou os dois erros corrigidos acima (o controle em "inteira" e a frase das curvas) e três itens de arrumação (a lista de commits, esta linha e a nota da pasta compartilhada), todos tratados.

## Parte B — A obediência e o efeito (sem dirigir)

**Dados e formato.** Os registros `*.engenheiro.jsonl` são de 8 sessões e têm formatos diferentes (conferidos nos arquivos antes do ADR):

| sessão | o que traz | o que entrou |
|---|---|---|
| 20/11 19-06-14 | `aviso`, `volta` com `aplicadas` (total, sem a curva) | sem dados (sem "aplicada" por curva) |
| 21/11 18-10-46 | `conferencia` por `aviso` | **10 casos, todos perdidos:** o deslocamento da volta não bateu (diferença de até 261 s entre o `tempoS` e a volta da gravação, uma diferença de numeração das voltas dessa versão do engenheiro); pela regra do ADR a sessão perde todos os casos, e mantive a exclusão |
| 22/11 21-42-31 | `conferencia` (foco) | 1 caso |
| 22/11 22-16-02 | só `foco`, `plano` e `ficha` | sem dados |
| 26/11 21-49-14 | `conferencia` (foco) | 3 casos |
| 03/12 22-32-32 | `retorno` + `conferencia` | 13 casos (+ 4 com `aplicada` nula, fora) |
| 10/12 B1 | `retorno` + `conferencia` | 30 casos (+ 7 nulos) |
| 10/12 B2 | `retorno` + `conferencia` | 26 casos (+ 4 nulos) |

- **O deslocamento `sequence = volta − 1`** bateu em todas as sessões a partir de 22/11, com diferença máxima de 0,002 s entre o `tempoS` do registro e o `lap_time_s` da gravação. `retorno` e `conferencia` do mesmo (sessão, volta, curva) **nunca discordaram**.
- **73 casos com `aplicada`** (33 aplicados, 40 não aplicados; 51 de "frear" e 22 de "tirar o pé"). "Frear mais leve" e "traçado" **não ocorrem** nos dados de 22/11 em diante (o engenheiro não mede a força do freio, ADR 0033); "traçado" só existia em 21/11, cuja sessão foi perdida.
- **Só 13 dos 73 casos têm o delta** (a volta `N` e a `N−1` completas e sem rodada, adjacentes): em 31 a volta `N−1` não vale, em 23 a `N` não vale e em 6 nenhuma das duas. É um resultado do desenho da sessão (as sessões com o engenheiro têm voltas de entrada nos boxes, rodadas e voltas lentas intercaladas) e **não foi mudado depois de ver os números**.

**A medida principal** (`D` = mediana do delta nas não aplicadas menos a nas aplicadas; positivo = a perda caiu mais nas aplicadas):

| | aplicadas | não aplicadas | mediana do delta (aplic. / não aplic.) | `D` | intervalo de 95% | veredito |
|---|---|---|---|---|---|---|
| delta, completas sem rodada | 6 | 7 | −0,021 s / +0,111 s | +0,132 s | −0,258 a +0,263 s | **não confirmado** |
| excesso sobre o controle | 0 | 2 | — | — | — | **não conclusivo (sem controle)** |
| só limpas (descritivo) | 6 | 6 | −0,021 s / +0,079 s | +0,100 s | −0,436 a +0,263 s | sem veredito (descritivo) |
| volta seguinte, `Δ'` (descritivo) | 8 | 5 | +0,027 s / +0,080 s | +0,053 s | −0,291 a +0,263 s | sem veredito (descritivo) |

- **O excesso sobre o controle ficou sem controle (correção do advisor, antes de fechar).** O ADR 0037 (item 2.4) diz que, com o escopo "inteira", todas as curvas são instruídas e não há controle. O primeiro rodar tomou como controle as curvas sem caso na volta, **inclusive nas voltas com o escopo "inteira"** (B1 e B2 de 10/12, que tinham 11 dos 13 casos), contra o item 2.4. Corrigi o script para seguir o ADR (o escopo em vigor vem do último `escopo` do registro: `plano` ou `config`) e rodei de novo. Só as sessões de 22/11 e 26/11 (escopo "uma") têm controle, com 2 casos, os dois não aplicados: **não conclusivo**. **A medida principal e o veredito dela não mudaram** (mesmos 13 casos, `D` +0,132 s, −0,258 a +0,263 s).
- **Seis pares de voltas** (a unidade do bootstrap); 18 de 10.000 reamostragens ficaram sem uma das condições e foram descartadas (0,18%, abaixo do 1% do ADR).
- **Por tipo de instrução** (descritivo): "frear" com 2 aplicadas e 7 não aplicadas e "tirar o pé" com 4 aplicadas e 0 não aplicadas: **não conclusivo** nos dois (menos de 5 casos em alguma condição).
- **Por sessão:** a de 10/12 B2 tem 5 aplicadas e 4 não aplicadas (mediana −0,061 s e +0,079 s); as outras ficam com menos de 5; a de 03/12 não tem nenhum caso utilizável. Nenhuma sessão sozinha é conclusiva.
- **O limite superior de +0,263 s é o mesmo nas medidas** (principal, só limpas e volta seguinte). Conferi: em 13,4% das reamostragens do delta principal `D` vale exatamente 0,263 (só 90 valores distintos em 10.000), porque com 6 pares de voltas o conjunto de sorteios possíveis é pequeno e um mesmo par domina; não é erro. As medidas descritivas compartilham os mesmos pares e os mesmos deltas, por isso repetem o limite. O veredito não depende disso (o intervalo contém o zero de qualquer forma).
- **A leitura** (como o ADR 0037, item 2.5, definiu antes): o intervalo contém o zero, com 13 casos e 6 pares de voltas. Isso é **falta de poder**, e não prova que a obediência não faça diferença. O sinal aponta para o lado da queda maior nas aplicadas (+0,13 s na mediana), que é o que a medida da própria instrução prevê.
- **O que isso não é (dito no ADR, repito):** é observacional. A instrução é mais fácil de seguir em curvas fáceis, e na própria volta `N` "aplicar" a freada e "perder menos" são em parte a mesma coisa. Mesmo um intervalo acima de zero não seria o efeito do engenheiro.
- **A etiqueta do JSON:** num primeiro rodar, as duas medidas descritivas saíram com a palavra "não confirmado" no campo `veredito`; corrigi a etiqueta para "descritivo (sem veredito)", como o ADR manda, e rodei de novo. **Os números não mudaram** (mesma semente, mesmos casos). Fica registrado.

## Parte C — As curvas instruídas contra as de controle, por tipo (sem dirigir)

**O tipo de curva pela volta do modelo** (`ΔV` em km/h, a regra do ADR, escrita antes de qualquer ganho): forte (≥ 80): C01 (170), C04 (137), C07 (100), C12 (109); leve (30 a 80): C06 (61), C09 (48), C10 (50); de apoio (< 30): C02, C03, C05, C08 (27), C11, C13, C14.

**O ganho por curva** (mediana da perda sem o sistema menos com ele na ABBA; mediana da perda em A1 menos na retenção; positivo = menos perda depois; as voltas completas contadas; ABBA 14 sem e 18 com o sistema; retenção 7 em A1 e 11 na retenção):

| curva | tipo (`ΔV`) | instruída | ABBA sem | ABBA com | ganho | A1 | retenção | ganho |
|---|---|---|---|---|---|---|---|---|
| C01 | forte (170) | sim | 0,703 | 0,376 | +0,327 | 0,765 | 0,483 | +0,283 |
| C02 | apoio (0) | sim | 0,150 | −0,012 | +0,163 | 0,213 | 0,040 | +0,173 |
| C03 | apoio (0) | não | 0,333 | 0,327 | +0,006 | 0,341 | 0,221 | +0,120 |
| C04 | forte (137) | sim | 0,652 | 0,586 | +0,066 | 0,784 | 0,551 | +0,233 |
| C05 | apoio (0) | não | 0,096 | 0,103 | −0,007 | 0,097 | 0,106 | −0,009 |
| C06 | leve (61) | sim | 0,281 | 0,357 | −0,076 | 0,408 | 0,281 | +0,127 |
| C07 | forte (100) | sim | 0,401 | 0,441 | −0,040 | 0,461 | 0,355 | +0,106 |
| C08 | apoio (27) | sim | 0,341 | 0,385 | −0,045 | 0,257 | 0,356 | −0,099 |
| C09 | leve (48) | não | 0,170 | 0,109 | +0,061 | 0,270 | 0,162 | +0,108 |
| C10 | leve (50) | sim | 0,289 | 0,268 | +0,021 | 0,412 | 0,195 | +0,216 |
| C11 | apoio (0) | não | 0,430 | 0,281 | +0,149 | 0,587 | 0,357 | +0,230 |
| C12 | forte (109) | sim | 0,951 | 0,684 | +0,267 | 0,925 | 0,599 | +0,326 |
| C13 | apoio (0) | não | 0,149 | 0,120 | +0,029 | 0,124 | 0,051 | +0,073 |
| C14 | apoio (0) | sim | 0,156 | 0,218 | −0,062 | 0,118 | 0,088 | +0,031 |

**Por tipo de curva** (mediana do ganho das curvas de cada grupo; descritivo):

| tipo | ABBA instruídas | ABBA controle | retenção instruídas | retenção controle |
|---|---|---|---|---|
| frenagem forte (C01, C04, C07, C12) | +0,167 s (4 curvas) | **sem curva de controle** | +0,258 s (4) | **sem controle** |
| frenagem leve | −0,027 s (C06, C10) | +0,061 s (C09, 1 curva) | +0,171 s (2) | +0,108 s (1) |
| de apoio | −0,045 s (C02, C08, C14) | +0,018 s (C03, C05, C11, C13) | +0,031 s (3) | +0,097 s (4) |

- **Todas as curvas de frenagem forte foram instruídas** (nenhuma de controle), então o tipo que mais rendeu (S do Senna, Junção, Descida do Lago) **não tem controle**. Isso é do desenho (escopo "inteira"): não dá para dizer se as curvas fortes melhoram por serem instruídas ou por serem as que mais perdiam e por isso as que mais têm a ganhar (regressão à média). Nos dois tipos que têm controle (leve e apoio), em três das quatro comparações o ganho das instruídas ficou **abaixo** do das de controle (ABBA leve −0,027 contra +0,061; ABBA apoio −0,045 contra +0,018; retenção apoio +0,031 contra +0,097) e em uma ficou **acima** (retenção leve, +0,171 contra +0,108 s, em que o controle é uma só curva, a C09). Cada grupo tem de 1 a 4 curvas: **tudo descritivo**, nenhum intervalo novo, nada declarado confirmado.
- **Por tipo de instrução** (só as curvas com `retorno` conferido, o que cobre 4 curvas: C04, C06, C12 "frear" e C14 "tirar o pé"): "frear" +0,066 s (3 curvas) na ABBA e +0,233 s na retenção; "tirar o pé" (C14) −0,062 s e +0,031 s. Um grupo de 1 a 3 curvas é descrição, não resultado.
- **As curvas que você declarou:** Ferradura (C06, leve, instruída; "atrapalhou"): ganho −0,076 s na ABBA (a perda subiu de 0,281 para 0,357 s) e +0,127 s na retenção. Junção (C12, forte, instruída; "atrapalhou"): +0,267 s na ABBA e +0,326 s na retenção (a mediana da perda **caiu**, ao contrário do que você disse; não sei explicar só com estes dados, e uma hipótese, que não testei, é que as rodadas que você relatou ao frear forte são poucas voltas e a mediana não as mostra; as voltas com rodada já saem das limpas). S do Senna (C01, forte, instruída; "ajudou"): +0,327 s e +0,283 s, o maior ganho da pista. Nenhum teste: só a sua declaração ao lado do ganho medido.
- **Para ler junto com o 57:** o intervalo da diferença de ganhos relativos, instruídas menos controle, continua o do 57: −0,15 (−2,15 a +0,20, não confirmado na ABBA).

## Parte D — O questionário

`docs/handoff/2026-12-12_59_efeito-do-engenheiro_questionario.md`: um bloco para o geral (ajudou, atrapalhou ou foi indiferente; entendeu; hora certa; falou demais; carga mental de 0 a 10 com e sem o engenheiro) e uma linha por curva (as 14), para você copiar, preencher e mandar no chat, em partes se quiser. As respostas entram com a data. **Nenhuma resposta foi preenchida por mim.** Sem critério de confirmação: contagens e mediana da carga, e o cruzamento com o ganho por curva, só como descrição. Depende de você.

## Parte E — O roteiro da ABBA do engenheiro (você dirige; não foi dirigida)

`docs/handoff/2026-12-12_59_efeito-do-engenheiro_roteiro_abba_do_engenheiro.md`, no formato da Parte B do 57. Duas coisas que li no código e que **divergem do pedido** (confira antes de dirigir):

1. **A marca no asfalto é do engenheiro** (`radio_engenheiro.lua`: a marca vem de `foco.marca`, que vem do plano do engenheiro). Com o engenheiro desligado não há marca, nem bipes, nem falas de aviso e de retorno. **O bloco A terá o rádio e o minimapa com o fantasma, mas não terá a marca.** A diferença A contra B mede o engenheiro **com a marca e os bipes dele**.
2. **Qual chave:** o certo é **`ligado=false`** (o botão da janela "Engenheiro" do jogo, ou `POST /api/radio/engenheiro/config`), com o app instalado nos quatro blocos. Com `ligado=false` o engenheiro continua criado e **continua escrevendo o registro** (`volta`, `foco`, `config`), mas não fala, não mede retorno, não dá bipe e não tem marca; a análise das 3 voltas volta para a fila do rádio. `AT_ENGENHEIRO=desligado` não cria o engenheiro (nenhum registro), exige reiniciar o backend a cada troca e deixaria o app na pasta do jogo com o engenheiro "inexistente". **A conferência da sessão muda:** em A o registro existe, mas **sem** `lembrete`, `retorno`, `plano` nem `conferencia`, e com `config ligado: false`. Termine a sessão com `ligado` verdadeiro, ou me diga como deixou.

O roteiro tem ainda: a porta 8000, o `Test-Path` do app, o backend aberto uma vez só, a gravação nova depois da volta de saída (parar se não houver), o clima anotado e fixo nos quatro blocos, o computador sem testes pesados e o `acs.exe` aberto, a variante por curva (escopo "uma"; só vale se você me avisar as curvas antes) e o que você me diz ao terminar. **Eu não conto a ABBA.** Quando você disser "terminei a ABBA do engenheiro", faço a conferência e as contas do ADR 0037, item 5.

## Parte F — O texto para a monografia

**Método (seção 3.10, um parágrafo a acrescentar):**

> Para separar o que o engenheiro acrescentou ao sistema, foram registradas, antes de qualquer conta (ADR 0037), três medidas: a queda da perda de tempo em cada curva instruída na volta em que a instrução foi conferida contra a volta anterior, comparando as curvas em que a instrução foi aplicada com as em que não foi (a conferência é a do próprio engenheiro, sem olhar o tempo da curva); o ganho por curva da sessão ABBA e da retenção, agrupado por tipo de curva (frenagem forte, leve e de apoio, pela queda de velocidade na volta do modelo) e por tipo de instrução; e um questionário por curva respondido pelo piloto. O intervalo de 95% veio de 10.000 reamostragens, com semente 59, sorteando pares de voltas, e o critério foi o intervalo inteiro de um lado do zero. As medidas são observacionais, e a que isolaria o engenheiro (a sessão ABBA com e sem o engenheiro, mantendo o rádio e o fantasma) foi planejada e não executada.

**Resultado (seção 4.7, o que o engenheiro, sozinho, mostrou):**

> A obediência às instruções do engenheiro não mostrou efeito confirmado. Dos 73 casos registrados com a instrução aplicada ou não, só 13 puderam ser medidos, porque exigem a volta da instrução e a anterior completas e sem rodada, e nessa amostra a perda caiu 0,13 s a mais nas curvas em que a instrução foi aplicada, com intervalo de 95% de −0,26 a +0,26 s, que contém o zero (6 e 7 casos nas duas condições, seis pares de voltas). Por tipo de instrução, nenhum grupo chegou a cinco casos nas duas condições. Por tipo de curva, nos dois tipos que têm controle (frenagem leve e de apoio), o ganho das curvas instruídas ficou abaixo do das de controle em três das quatro comparações (sessão ABBA e retenção) e acima em uma, em que o controle era uma única curva; são grupos de uma a quatro curvas, só descritivos. As curvas de frenagem forte, que mais ganharam, foram todas instruídas e não têm controle. A relação é observacional: as instruções são mais fáceis de seguir nas curvas fáceis, e aplicar uma instrução de freada e perder menos na curva são em parte a mesma medida.

**O que não foi medido (limitação e trabalho futuro):**

> O efeito do engenheiro isolado, ou seja, a comparação entre o sistema com e sem o engenheiro no mesmo dia, não foi medido, porque exige uma sessão que só o piloto pode dirigir e que não foi feita neste trabalho; o roteiro dela está registrado. O questionário de percepção e carga mental por curva foi escrito e depende da resposta do piloto. Nos dados que existem, a marca no asfalto, os bipes e a voz do engenheiro formam um conjunto que não se separa, e "frear mais leve" e "traçado" não aparecem nos registros do engenheiro de 22/11 em diante.

**Quadro-resumo, junto com o do 57:**

| teste | medida | valor | intervalo de 95% | critério | veredito |
|---|---|---|---|---|---|
| série temporal (04/10 a 26/11) | o degrau `c` com o sistema (57) | −0,06 s | −1,42 a +1,79 s | tudo abaixo de zero | não confirmado |
| ABBA do sistema inteiro (10/12) (57) | mediana das limpas sem menos com o sistema | +2,36 s | +0,78 a +2,71 s | tudo acima de zero | **confirmado** |
| retenção (11/12) (57) | A1 menos retenção | +1,70 s | −0,50 a +5,27 s | tudo acima de zero | não confirmado |
| curvas instruídas contra controle, ABBA (57) | diferença dos ganhos relativos | −0,15 | −2,15 a +0,20 | tudo acima de zero | não confirmado |
| **obediência (59)** | `D`: queda da perda, não aplicadas menos aplicadas | +0,13 s | −0,26 a +0,26 s | tudo acima de zero | **não confirmado** (13 casos) |
| obediência, excesso sobre o controle (59) | idem, menos o controle da mesma volta | — | — | idem | não conclusivo (sem controle: o escopo "inteira" instrui todas) |
| curvas por tipo (59) | ganho das instruídas contra o controle | descritivo: 3 de 4 comparações abaixo do controle, 1 acima | — | (nenhum) | descritivo; frenagem forte sem controle |
| questionário (59) | percepção e carga mental por curva | — | — | (nenhum) | aguarda as respostas do Eduardo |
| ABBA do engenheiro isolado (59) | A menos B, com o rádio e o fantasma em A | — | — | tudo acima de zero | **não executada** |

**Parágrafo para o capítulo 5 (objetivo h, sem passar do que os dados dizem):**

> Para um único piloto, em um simulador e em uma pista, os dados não permitem atribuir ao engenheiro, sozinho, uma parte do ganho de tempo do sistema: a obediência às instruções não mostrou efeito confirmado nas 13 curvas-voltas mensuráveis, o ganho das curvas instruídas não superou sistematicamente o das de controle nos tipos de curva em que há controle (três comparações de quatro abaixo, uma acima, com grupos de uma a quatro curvas) e a medida que isolaria o engenheiro, a sessão com e sem ele no mesmo dia, ficou como trabalho futuro. O ganho de 2,36 s com o sistema ligado continua sem atribuição a um de seus elementos.

## O que não foi feito

- **A sessão de hoje.** Nenhuma gravação nova existe em `data\recordings` (a última é a de 11/12, 21h10) e a demonstração com a IA de 11/12 em `data\demonstracao` não entrou em nenhuma conta, como o ADR 0037 diz. Se você gravar uma sessão com o engenheiro novo, ela vira só nota descritiva.
- **A ABBA do engenheiro** (Parte E): o roteiro está pronto, a sessão não foi dirigida.
- **O questionário** (Parte D) espera as respostas do Eduardo.
- **Testes:** não rodei pytest (nenhum código de produção mudou; só dois scripts de análise novos). Os scripts rodaram sobre as gravações já lidas, com o `acs.exe` fechado, e as contas são reproduzíveis com os comandos abaixo.

## O envio ao GitHub (12/12, 21h, pedido pelo Eduardo)

- `git push origin etapa/efeito-do-engenheiro`: branch nova no remoto, sem `--force`, sem tags, sem `main` nem `develop`. Depois do envio, o `git ls-remote` mostrou `81f50855`, igual à local.
- O commit que acrescenta esta seção ("Pedido 59: o envio ao GitHub pedido pelo Eduardo; o relatorio") foi enviado em seguida, pelo mesmo comando.
- Nenhum pull request foi aberto e nenhuma gravação está nos commits.

## Como reproduzir

```powershell
python -I backend/ml/scripts/efeito_59_obediencia.py <pasta de trabalho p59> docs/handoff/2026-12-12_59_efeito-do-engenheiro_obediencia.json
python -I backend/ml/scripts/efeito_59_curvas.py <pasta de trabalho p59> docs/handoff/2026-12-06_57_efeito-do-sistema_abba.json docs/handoff/2026-12-06_57_efeito-do-sistema_retencao.json docs/handoff/2026-12-12_59_efeito-do-engenheiro_curvas.json
```

A pasta de trabalho é uma cópia do cache de leitura do pedido 57 (`cache/` e `sessoes.json`), fora do repositório, em `C:\Users\Dokas\AppData\Local\Temp\claude\1d4076c8408a1252\8609974e-cec5-4b3a-8c60-6617683309e7\scratchpad\p59`.
