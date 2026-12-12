# 0037 — O efeito do engenheiro, sozinho: a obediência, as curvas instruídas, o questionário e a ABBA que o isola

- **Status:** aceita (pedido 59). Registrada e commitada antes de qualquer número novo (a data e a hora do commit estão no relatório, junto com a do primeiro cálculo)
- **Data:** 2026-12-12
- **Decisor:** Eduardo
- **Usa:** 0033 (o engenheiro e o registro `.engenheiro.jsonl`), 0035 (as regras das voltas, a conta por curva, a conferência), 0036 (a série, a ABBA e a retenção, e os resultados do pedido 57), 0030 (os trechos), 0032 (a volta do modelo, 1:24,552). **Mantém:** 0012 (diferença medida, nunca ganho prometido), 0035 e 0036 (nenhuma regra deles muda)

## Contexto

1. **O que o 57 mediu e o que ficou aberto.** O sistema inteiro (rádio, minimapa com o fantasma, marca no asfalto e engenheiro) foi medido contra nada: a ABBA de 10/12 confirmou (+2,36 s), a retenção de 11/12 e a série temporal não confirmaram, e as curvas instruídas pelo engenheiro não ganharam mais que as de controle. **Não se sabe o que o engenheiro, sozinho, adiciona.**
2. **Este ADR vem depois de o Eduardo conhecer os resultados do 57.** Ele sabe que o engenheiro, em conjunto, não separou as curvas instruídas das de controle. Nenhum número das Partes B e C deste pedido foi calculado antes deste commit. A contagem de casos que cada regra deixa (o tamanho dos grupos) só é feita depois do commit, junto com a conta.
3. **Os dados são observacionais.** As Partes B e C não manipulam nada. Nenhuma delas prova causa.
4. **Os dados do engenheiro:** os registros `*.engenheiro.jsonl` de `data\radio`, **só lidos**. As perdas por curva e as regras das voltas vêm da leitura das gravações do pedido 55, já feita (a pasta de trabalho do 57, copiada para a deste pedido, sem reler as gravações). Os scripts do 55 e do 57 (`historico_55_analise.py`, `pratica_55_analise.py`, `efeito_57_abba.py`) são importados, não reescritos.

## Decisão

Onde o pedido deixava lacuna, a regra está marcada com **(lacuna)**.

### 1. Nenhuma regra muda depois de ver os números

- Um caso que não cumprir uma regra abaixo fica de fora e é **contado e relatado**, com o motivo. Ele não é trocado por outro.
- Uma conta que não puder ser feita é "não estimável", com o motivo, e não é substituída por outra.
- Nenhuma conta é refeita para mudar um veredito. Se uma regra se mostrar impossível, a conta para e o Eduardo decide.
- **(lacuna) A sessão gravada depois deste commit.** O Eduardo pode gravar uma sessão nova com o engenheiro novo (o do pedido 58). Ela **não entra** nas Partes B e C. Se existir, vira uma **nota descritiva** do relatório (a mesma conta, sem veredito), marcada como "gravada depois do ADR". Isso vale também para a demonstração com a IA de 11/12 (`data\demonstracao`), que não é gravação do Eduardo e não entra em nenhuma conta.

### 2. Parte B — a obediência e o efeito, nas gravações

**Pergunta:** quando o Eduardo aplica uma instrução do engenheiro, a perda de tempo naquela curva cai?

#### 2.1 Os dados e o formato de cada versão do engenheiro

Os registros não têm o mesmo formato. O que cada um traz, conferido nos arquivos antes deste ADR (só os nomes dos campos e dos tipos, nenhum tempo):

| sessão | o que traz | a regra |
|---|---|---|
| 20/11 19-06-14 | `aviso` e `volta` com `aplicadas` (um total por volta, sem a curva) | **sem dados** para esta parte: não há "aplicada" por curva |
| 21/11 18-10-46 | `conferencia` por `aviso`, com `trecho`, `volta`, `aplicada`, `causa` | entra; o tipo vem da `causa` |
| 22/11 21-42-31 | `conferencia` com `acao`, `aplicada` (a curva em foco) | entra; o tipo vem da `acao` |
| 22/11 22-16-02 | só `foco`, `plano` e `ficha`; sem `conferencia` e sem `volta` | **sem dados** |
| 26/11 21-49-14 | `conferencia` (foco) com `acao`, `aplicada` | entra; o tipo vem da `acao` |
| 03/12 22-32-32 | `retorno` (com `aplicada`, uma linha por curva instruída e por volta) e `conferencia` (foco) | entra |
| 10/12 B1 18-30-00 e B2 19-07-20 | os mesmos do 03/12 | entra |

- **(lacuna) O registro com `aplicada`:** um `retorno` que tenha o campo `aplicada` (o `retorno` sem o campo é a fala do retorno, e não conta). Onde houver `retorno` e `conferencia` para o mesmo (sessão, volta, trecho), vale o `retorno`, e o número de pares em que os dois discordam é relatado.
- **(lacuna) `aplicada = null`** (sem medida) fica de fora e é contado.
- **O caso:** a tripla (sessão, volta do engenheiro `N`, trecho) com `aplicada` verdadeiro ou falso. Cada tripla aparece uma vez.

#### 2.2 A volta do engenheiro e a volta da gravação

- A `volta` do registro **não** é a `sequence` da gravação. **(lacuna)** A regra é **`sequence = volta − 1`**, e ela é **conferida** em cada sessão pelos eventos `volta` do próprio registro: o `tempoS` deles tem de bater com o `lap_time_s` da volta da gravação a até 0,05 s. A sessão em que algum evento `volta` não bater **perde todos os casos** (relatada), porque o deslocamento não vale nela. As voltas com `retorno` e sem evento `volta` usam a mesma regra, pelo deslocamento já conferido.
- Se a `volta` do registro voltar a 1 no meio da sessão (o backend reiniciado), a sessão fica fora e o motivo é relatado.

#### 2.3 O que é "aplicada" e o que mede a conta

- **"Aplicada"** é o campo `aplicada` do registro (a conferência do ADR 0033, item 8: freie a até 10 m do ponto dito; vire a até 5 km/h da mínima da referência; acelere a até 10 m do ponto de retomada), **sem olhar o tempo da curva**. Esta é a regra: ela não é redefinida pela perda.
- **A perda por curva** é a das gravações, contra a volta do modelo (1:24,552), no trecho do rádio (`corner_segments`), a mesma do pedido 55 (`perdas` do cache). Não é a perda do registro do engenheiro, porque a referência do registro muda (a melhor passagem da sessão) e a do cache não.
- **As voltas que valem** (a volta `N` e a anterior `N−1` da mesma sessão, `sequence` adjacente): as duas **completas e sem rodada** (as regras do ADR 0035 e 0036: minha, cobre a pista, fora dos boxes e sem curva com mais de 5 s de perda), com a origem pelas anotações e pelo `isAIControlled` (a mesma da série do 57) e com a correção da ida aos boxes do 57. A volta de saída e a de entrada nos boxes ficam fora pela regra da completa. Para a sessão de 03/12 vale a volta de entrada nos boxes que o 55 declarou (`sequence` 5).
- **A medida principal, o delta:** `Δ = perda(curva, N) − perda(curva, N−1)`, em segundos. Negativo: a curva perdeu menos na volta conferida.
- **A comparação:** `D = mediana(Δ das não aplicadas) − mediana(Δ das aplicadas)`. **Positivo:** a perda caiu mais nas aplicadas.

#### 2.4 O que a conta não resolve (dito antes)

- **É observacional.** A instrução é mais provável de ser aplicada quando é fácil, e a curva fácil perde pouco de qualquer jeito. Isso pode inflar `D`.
- **A ligação mecânica:** na própria volta `N`, "aplicar" a freada (freio perto do ponto da referência) e perder menos na curva são em parte a mesma coisa, porque frear 20 m cedo é a própria perda. `D` positivo, sozinho, não é efeito do engenheiro: é o que se espera de uma instrução que mede a coisa que ela pede.
- **O controle:** as curvas sem registro de conferência na mesma volta `N` (as que o engenheiro não instruiu naquela volta). **(lacuna)** O excesso é `Δ da curva − mediana do Δ das curvas de controle da mesma volta`, quando houver **pelo menos 3** curvas de controle (não instruídas, com perda medida) na volta. Com o escopo "inteira" (todas as curvas instruídas) não há controle, e o excesso fica "sem controle" naquela volta; vale só o `Δ`. O excesso é uma segunda medida (`D` do excesso), relatada ao lado, com a mesma regra.
- **Um piloto, um simulador, uma pista,** e as voltas de uma sessão não são independentes.

#### 2.5 O bootstrap e o critério

- **A unidade:** o **par de voltas** (sessão, `N`): todos os casos da mesma volta andam juntos. Cada reamostragem sorteia os pares, com reposição, no mesmo número que há, e recalcula `D`.
  - Não se sorteiam sessões: são poucas (no máximo 6) e o intervalo ficaria sem sentido.
- **10.000 reamostragens, semente 59, intervalo de percentis (2,5% e 97,5%).** Uma reamostragem em que uma das duas condições fica vazia é descartada e contada; com mais de 1% de descartes, o intervalo é "não estimável".
- **O mínimo:** se alguma das duas condições (aplicada, não aplicada) tiver **menos de 5 casos**, o resultado é "**não conclusivo**" e a conta não conclui nada; os números ficam só descritos.
- **O critério:** `D` com o intervalo **todo acima de zero** = "a perda caiu mais nas aplicadas" (e, pela seção 2.4, isso é uma associação, e não o efeito do engenheiro). Todo abaixo de zero = "caiu mais nas não aplicadas". Contendo o zero = "não confirmado".
- **O que cada resultado quer dizer, antes de ver os números:**
  - **acima de zero:** a obediência anda junto com a perda menor, como a medida da própria instrução prevê. Não separa o engenheiro dessa ligação mecânica e da facilidade da curva;
  - **contendo o zero:** nos dados que há, a obediência não aparece como queda da perda. Com poucos casos, isso é falta de poder, e o texto diz isso;
  - **abaixo de zero:** a perda caiu menos (ou subiu) onde o Eduardo aplicou. Seria um achado a investigar (a instrução leva a uma freada que não rende), e o texto não o explica sem outra medida;
  - **"não conclusivo":** menos de 5 casos em alguma condição.

#### 2.6 A volta seguinte e as limpas (secundárias, descritivas)

- **A volta seguinte:** `Δ' = perda(curva, N+1) − perda(curva, N)`, com `N` e `N+1` adjacentes, completas e sem rodada, agrupado pela condição aplicada/não aplicada em `N`. Mesma conta e mesmo bootstrap, **sem veredito**: só descrição, com o aviso de que a condição é a de `N`.
- **A mesma conta só com as voltas limpas** (a regra do ADR 0035, com a origem e o relógio do store) em vez das completas sem rodada: descrição.

#### 2.7 Por tipo de instrução

A mesma conta, **só descritiva** (sem veredito, com o mínimo de 5 casos por condição; abaixo disso, "não conclusivo"). O tipo é decidido por regra fixa, por versão:

| a fonte | o tipo |
|---|---|
| `retorno`: o texto traz "freie" | **frear** (o ponto de freada) |
| `retorno`: o texto traz "mantenha o pé embaixo" | **tirar o pé** (a mínima: a instrução é a de não tirar o pé) |
| `conferencia` com `acao` "freie" | **frear** |
| `conferencia` com `acao` "vire" | **vire** (a mínima ou o traçado, sem a causa) |
| `conferencia` com `acao` "acelere" | **acelerar** |
| `conferencia` de 21/11, `causa` "frenagem cedo" | **frear** |
| `conferencia` de 21/11, `causa` "mínima baixa" | **tirar o pé** |
| `conferencia` de 21/11, `causa` "traçado por dentro" ou "por fora" | **traçado** |

- **"Frear mais leve" não existe nos dados.** O engenheiro não mede a força do freio (ADR 0033, Contexto, item 4). O relatório diz que o tipo não ocorre, e não o mostra vazio.
- O tipo que não aparecer em nenhum caso é dito no relatório. Os textos fora da tabela ficam em "outro", contados.

### 3. Parte C — as curvas instruídas contra as de controle, por tipo

- **Os dados:** a ABBA (A1 e A2 contra B1 e B2) e a retenção (a de 11/12 contra A1 e contra a linha de base 1), **separadas**, com as voltas, as regras e o ganho por curva do 57 (`efeito_57_abba.py` e `efeito_57_retencao.py`, importados). O mesmo bootstrap do 57 (semente 57) **só** onde o 57 já calculou o intervalo; o resto é descrição. A semente 59 vale só para o que for novo e sortear (a seção 2).
- **O tipo de curva** vem da **volta do modelo** (`vhe_interlagos.volta_do_modelo.json`), por regra fixa escrita agora, **antes** de qualquer ganho:
  - `ΔV` = a maior velocidade do trecho do rádio da curva, até o ponto de velocidade mínima, menos a velocidade mínima do trecho (km/h);
  - **frenagem forte:** `ΔV ≥ 80`; **frenagem leve:** `30 ≤ ΔV < 80`; **de apoio:** `ΔV < 30`.
  - O corte (80 e 30) é escolhido aqui, sem olhar nenhum ganho, e não muda.
- **O tipo de instrução** é o da seção 2.7, por curva, onde a curva recebeu instrução (as da ABBA e da retenção). Uma curva com mais de um tipo no mesmo bloco entra em cada um (contada).
- **O que sai:** o ganho de cada curva, agrupado por tipo de curva e por tipo de instrução, **na ABBA e na retenção separadas**. **Com menos de 5 voltas** em algum grupo, o grupo é só descrito ("não conclusivo").
- **As curvas que o Eduardo disse que atrapalharam e a que ajudou:** a Ferradura e a Junção (atrapalharam) e o S do Senna (ajudou). A palavra do Eduardo entra como **descrição**, com o ganho medido dessas curvas ao lado, sem nenhum teste. As curvas são as do trecho do rádio (a Ferradura, a Junção e o S do Senna, pelos nomes do `nomes_das_curvas` do engenheiro; o relatório diz quais trechos são).
- **O critério:** o do 57 onde o 57 já o tinha (a diferença de ganho relativo entre instruídas e controle, intervalo todo de um lado de zero). Nada novo é declarado "confirmado" nesta parte.
- **O que cada resultado quer dizer:** um grupo com ganho maior que o de controle é associação (as curvas instruídas são as que mais perdiam, e regridem à média); um grupo sem diferença não separa o engenheiro dos outros três elementos; **não há como atribuir o ganho ao engenheiro sozinho**, só descrever em que tipo de curva o sistema inteiro rendeu ou não.

### 4. Parte D — o questionário

- **O que é:** um arquivo em `docs/handoff/` com perguntas, **por curva** (as 14) e **no geral**, que o Eduardo responde no chat:
  - a instrução ajudou, atrapalhou ou foi indiferente;
  - se ele a entendeu, se veio na hora certa e se falou demais;
  - a carga mental de 0 a 10 (a escala NASA-TLX reduzida: um item, "quanto esforço mental a instrução pediu").
- **As respostas entram como dados, com a data.** Nenhuma resposta é preenchida por mim, e **não decido pelo Eduardo**.
- **Sem critério de confirmação:** as respostas são uma medida subjetiva e são descritas (contagens e a mediana da carga, por curva e geral). Se ele responder só em parte, o que veio fica registrado como veio.
- **Pareamento:** onde houver resposta por curva, ela é cruzada com o `D` e o ganho por curva da seção 3, só como **descrição**.

### 5. Parte E — o roteiro da ABBA que isola o engenheiro (o Eduardo dirige)

- **Este ADR fixa a medida, que só vale se ele dirigir; o relatório traz o roteiro.** Eu **não conto** a ABBA: quem dirige é o Eduardo. Se ele disser "terminei", faço a conferência e as contas deste item, como o 57 fez (ADR 0036, item 3.5).
- **Os blocos:** A1, B1, B2, A2, no mesmo dia, 8 voltas limpas cada, em até 15 minutos de pista, as regras do bloco, do que conta e da conferência iguais às do ADR 0036 (item 3.1 e 3.5).
  - **A:** o rádio, o minimapa com o fantasma e a marca no asfalto, **sem** o engenheiro;
  - **B:** o sistema inteiro, com o engenheiro.
  - Com as correções do pedido 58 instaladas, o mesmo clima nos quatro blocos (anotado, e se mudar, registrado), as chaves do engenheiro fixadas antes de B1.
- **A medida principal:** a mediana das voltas limpas de A (A1 e A2 juntos) menos a de B (B1 e B2 juntos). **Positiva** quando o sistema inteiro foi mais rápido que o sistema sem o engenheiro, ou seja, quando o engenheiro **acrescentou** velocidade.
- **O bootstrap:** estratificado por bloco, **10.000 reamostragens, semente 59, percentis**, como o do 57 (a mesma conta do ADR 0036, item 3.2, com a semente trocada). As medidas secundárias são as do ADR 0036, item 3.3, com o mesmo critério.
- **O critério:** o intervalo todo acima de zero = "o engenheiro acrescenta"; todo abaixo = "o engenheiro atrapalha"; contendo o zero = "não confirmado".
- **O que cada resultado quer dizer:**
  - **acima de zero:** com o rádio, o fantasma e a marca no asfalto, o engenheiro ainda acrescentou ao Eduardo no dia da medida;
  - **contendo o zero:** o engenheiro não se separou do resto do sistema nesta amostra (um piloto, 8 voltas por bloco), o que não prova que não faça nada;
  - **abaixo de zero:** o engenheiro atrapalhou o ritmo. A carga mental do questionário (Parte D) ajuda a ler isso.
- **A variante por curva:** escopo "uma", trocando a curva instruída entre os blocos. Ela é descritiva (a perda da curva instruída contra a mesma curva no bloco sem instrução), sem veredito.

### 6. Parte F — o texto da monografia

- **O que está escrito:** o que o engenheiro, sozinho, mostrou em cada medida (B, C, D e, se houver, E), o que **não** foi medido (o engenheiro isolado, se a Parte E não for dirigida: limitação e trabalho futuro), o quadro-resumo junto com o do 57 e um parágrafo para o capítulo 5 (objetivo h).
- **O limite:** o parágrafo não passa do que os dados dizem: um piloto, um simulador, uma pista. Resultado negativo ou não conclusivo entra como veio.

### 7. As limitações, registradas antes

- Um único piloto (Kazdin, 2011), uma pista, um carro, um simulador.
- As Partes B e C são observacionais: sem sorteio de quais curvas recebem a instrução e sem a condição "sem engenheiro" no mesmo dia. **Só a Parte E separa o engenheiro**, e só se o Eduardo dirigir.
- O engenheiro mudou de versão quase toda semana (os registros têm formatos diferentes); por isso a regra de cada versão está na seção 2.1.
- A ligação mecânica entre "aplicar" e "perder menos" (seção 2.4) limita o que `D` pode dizer.
- O Eduardo conhece os resultados do 57.

## Consequências

- O objetivo h passa a ter, sobre o engenheiro: duas medidas sem dirigir (B e C), um questionário (D) e, se ele dirigir, uma ABBA que o isola (E).
- O resultado negativo ou não conclusivo também é resultado e entra como veio, com o texto da seção 6.
- Nada muda no engenheiro, no rádio, no app do jogo, nos modelos nem no store v2.
