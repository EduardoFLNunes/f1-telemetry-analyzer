# 0034 — A biblioteca de estilos: os grupos aceitos e o KNN

- **Status:** aceita (pedido 53). Registrada e commitada antes de qualquer conta nos dados (nas nossas voltas e na base externa)
- **Data:** 2026-11-28
- **Decisor:** Eduardo
- **Refina:** 0023, item 3 (o estilo com dados externos e o KNN). **Usa:** 0014 e 0015 (a origem das voltas e o equipamento atual), 0032 (a volta do modelo como referência e o item 5, os pedais da IA). **Mantém:** 0004 (o simulador não estima ganho) e 0012 (diferença medida, nunca ganho prometido)

## Contexto

1. **A seção 2.8 da monografia** descreve o estilo em duas etapas. A primeira é a clusterização, sem rótulos, das passagens de cada tipo de curva. A segunda é o KNN, com rótulos, que usa os grupos aceitos como biblioteca. O estilo de um piloto é o perfil das suas passagens nesses grupos.
2. **O pedido 38** (Parte F e "Preparação do pedido seguinte") deixou:
   - as 10 medidas adimensionais por fase da curva;
   - as faixas de velocidade e de raio;
   - a assinatura de estilo no nosso dado (`docs/handoff/2026-10-24_38_modelo2-erro-tecnica-e-estilo_estilo.json`).
3. **A base externa é o Assetto Corsa Gym** (Remonda et al., NeurIPS 2024, CC BY 4.0). Ela tem 15 pilotos humanos (1 profissional de *esports*, 4 especialistas, 5 casuais e 5 iniciantes), 927 voltas, com o Dallara F317, o BMW Z4 GT3 e o Mazda Miata, sem Interlagos.
4. **A literatura avisa** três coisas:
   - os grupos de voltas de simulador costumam ser níveis de desempenho, e não estilos (Remonda, Veas e Luzhnica, 2021);
   - com grupos sobrepostos, a mistura gaussiana é mais adequada que o *k-means* (Dalmaijer, Nord e Astle, 2022);
   - passagens do mesmo piloto não são independentes, então a validação é feita por piloto inteiro (Saeb et al., 2017).
5. **As voltas da IA do jogo,** inclusive a volta do modelo, têm nos pedais o comando do controlador da IA, e não a técnica de um piloto (ADR 0032, item 5).

## Decisão

### 1. A unidade e o tipo de curva

- **A unidade é a passagem** de uma volta por uma curva.
- **O tipo de curva** é a faixa de velocidade × a faixa de raio, com até 9 tipos:
  - **a faixa de velocidade** vem da mínima da volta de referência na curva: lenta abaixo de 120 km/h, média de 120 a 180 km/h e rápida acima de 180 km/h;
  - **a faixa de raio** vem do menor raio da curva: abaixo de 50 m, de 50 a 150 m e acima de 150 m.
- **Um tipo só é agrupado** se tiver pelo menos 40 passagens que formam grupos, de pelo menos 3 pilotos. Abaixo disso, ele é relatado como "amostra insuficiente".

### 2. As curvas, a grade e as fases

- **A grade:** cada volta é levada a uma grade de 2 m pela distância ao longo da pista.
  - **No nosso lado,** é a projeção na geometria oficial (`geometry_id` `0ed16f0dd2225990`), como no store v2.
  - **Na base,** é a posição ao longo do traçado que o jogo grava (a posição normalizada × o comprimento). Se ela não existir, uso a distância percorrida desde a linha de chegada.
- **As curvas do nosso lado** são as 14 de Interlagos, com as fases do pedido 38 (`fases.json`).
- **As curvas da base** saem da curvatura da trajetória da volta de referência, com a mesma regra para todas as pistas:
  - a trajetória (x, y do mundo) é reamostrada por comprimento de arco a cada 2 m;
  - a curvatura é calculada com o filtro de Savitzky–Golay de janela de 12 m (o `CURVATURE_SMOOTHING_M` da geometria oficial);
  - é a regra do `detect_corners` de Interlagos: curva onde \|curvatura\| > 1/200 m⁻¹, com trechos de menos de 25 m descartados e trechos do mesmo sentido separados por até 30 m juntados;
  - o ápice é o ponto de maior \|curvatura\|, e o menor raio é 1/(maior \|curvatura\|).
- **O começo da frenagem (b)** em cada curva da base segue o pedido 38: o percentil 10 do começo da frenagem das passagens daquele carro naquela pista, menos 10 m, limitado ao fim da curva anterior.
- **A janela da passagem** vai do ápice da curva anterior até 100 m depois do fim da curva, como no pedido 38.

### 3. As 10 medidas

Os marcos são os mesmos do pedido 38:

- **a** e **e** são o começo e o fim da curva;
- **i_vmin** é a menor velocidade entre a e e;
- **t_curva** = t(e) − t(a);
- **a frenagem** é o trecho contínuo de freio ≥ 0,05, com pico ≥ 0,15, que contém o pico do freio antes do ápice. Trechos separados por até 10 m são juntados;
- **a retomada (t_pu)** é o primeiro acelerador ≥ 0,10 depois da frenagem e da entrada do volante, até 50 m depois de e;
- **o acelerador pleno (t_pleno)** é o primeiro acelerador ≥ 0,95 depois da retomada.

| # | medida | definição |
|---|---|---|
| 1 | posição da mínima | (i_vmin − a)/(e − a), na distância |
| 2 | mínima ÷ entrada | v_min ÷ v no começo da frenagem (ou em b, sem frenagem) |
| 3 | fração perto da mínima | tempo com v ≤ 1,03·v_min entre a e e ÷ t_curva |
| 4 | retomada relativa | (t_pu − t_vmin) ÷ t_curva |
| 5 | do ápice ao pleno | (t_pleno − t_vmin) ÷ t_curva |
| 6 | aceitação do acelerador | \|a_y\| em t_pleno ÷ maior \|a_y\| entre a e e |
| 7 | tempo até o pico do freio | (t_pico − t_início) ÷ duração da frenagem, só com frenagem de 0,6 s ou mais |
| 8 | fim da soltura | (t_fim da frenagem − t_vmin) ÷ duração da frenagem |
| 9 | sobreposição de freio e volante | tempo com freio ≥ 0,05 e volante ≥ 15% do pico, entre a e i_vmin ÷ (t_vmin − t(a)) |
| 10 | fração sem pedal | tempo com os dois pedais < 0,05 (trechos de 0,1 s ou mais, acima de 18 km/h), entre a e e ÷ t_curva |

- **Só entram as medidas calculáveis nos dois lados.** A lista sai da conferência dos canais na Parte B (se o canal existe), e não dos valores. Uma medida que não puder ser calculada num dos lados sai dos dois.
- **Fora do vetor, relatados à parte,** porque medem habilidade:
  - o uso relativo da aderência (o p95 de √(a_x² + a_y²) entre b e e ÷ o mesmo da referência);
  - a consistência (o desvio de cada medida entre as passagens do piloto na mesma curva);
  - o tempo (o tempo da volta ÷ o da referência).

### 4. A referência e a normalização

- **A volta de referência de cada lado** é a melhor volta válida do mesmo carro na mesma pista:
  - **no nosso lado,** é a volta do modelo (ADR 0032, `data/reference_models/vhe_interlagos.volta_do_modelo.json`, 1:24,552). O arquivo não tem o volante nem a aceleração lateral. Esses dois canais vêm da gravação original da volta, só lida. Se ela não puder ser lida, as medidas 6 e 9 saem dos dois lados;
  - **na base,** é a volta humana válida mais rápida daquele carro naquela pista.
- **A volta válida na base:**
  - tem a marca de válida da própria base, quando a base marca;
  - cobre pelo menos 98% da grade, sem buraco maior que 20 m;
  - leva no máximo 1,20 × o tempo da referência daquele carro e daquela pista;
  - voltas de saída e de entrada no box ficam fora.
- **A normalização em relação à referência:** cada medida entra como a diferença Δ = x − x_ref, em que x_ref é a mesma medida na volta de referência na mesma curva. Se x_ref não existir naquela curva, a medida fica indefinida nas passagens dela.
- **A padronização:** o escore-z de cada Δ é calculado dentro de cada tipo de curva, com a média e o desvio (ddof = 0) de todas as passagens que formam os grupos (a base inteira e as minhas). As passagens da IA usam esses mesmos parâmetros.
- **O vetor de cada tipo** tem as medidas definidas em pelo menos 80% das passagens que formam os grupos daquele tipo. As passagens sem alguma dessas medidas ficam fora do agrupamento e do KNN, e são contadas.
- **A ressalva da volta do modelo:** os pedais dela entram só como o zero da escala (x_ref), nunca como técnica julgada (ADR 0032, item 5).

### 5. Quem forma os grupos

- **Formam os grupos:**
  - as passagens dos pilotos humanos da base;
  - as minhas, de origem `humano` com o equipamento atual (ADRs 0014 e 0015): as voltas do store v2 pelo filtro da evolução e as gravações de fora do store que o pedido 38 leu.
- **A unidade "piloto"** é o identificador do piloto na base. Eu conto como um piloto.
- **As passagens da IA do jogo** (origem `ia`) e a volta do modelo só são posicionadas, com a marca "pedais do controlador da IA (ADR 0032, item 5)".

### 6. O nível do piloto na base

- **O nível** (profissional, especialista, casual, iniciante) vem da documentação da base, piloto por piloto.
- **Se a base não der o nível de cada piloto,** paro e pergunto ao Eduardo antes de qualquer conta. O critério "não é nível" (item 8) e o item 10 dependem dele.

### 7. Os métodos

Todos são rodados e todos são relatados, por tipo de curva, com *k* de 2 a 6:

- **o *k-means*,** com `n_init` = 20 e semente 53;
- **a mistura gaussiana,** com covariância completa e diagonal, `n_init` = 5 e semente 53:
  - em cada *k*, a covariância candidata é a de menor BIC;
  - as duas são relatadas.
- **Os rótulos da mistura** são o componente mais provável de cada passagem.
- **A silhueta** é a média, com a distância euclidiana no espaço dos escores-z. Acima de 10.000 passagens, ela é calculada numa amostra fixa de 10.000 (semente 53).

### 8. Os critérios de aceitação de um agrupamento

Para cada tipo de curva, cada método e cada *k*, todos os critérios precisam passar:

1. **A silhueta média** passa de 0,25. Entre 0,25 e 0,50, a estrutura é chamada de "fraca"; acima de 0,50, de "razoável" (Kaufman e Rousseeuw, 1990).
2. **A estabilidade** (Hennig, 2007), pelo Jaccard médio de cada grupo de pelo menos 0,60:
   - são 100 reamostragens, cada uma com 80% dos pilotos sorteados sem reposição (os outros ficam de fora inteiros);
   - em cada reamostragem, o mesmo método e o mesmo *k* são ajustados de novo nas passagens que ficaram;
   - o Jaccard de um grupo é o maior Jaccard entre ele (restrito às passagens que ficaram) e algum grupo novo.
3. **O tamanho:** cada grupo tem pelo menos 20 passagens, de pelo menos 3 pilotos.
4. **Não é nível:** a informação mútua normalizada (média aritmética) entre o grupo e o nível do piloto, nas passagens da base, fica abaixo de 0,50.
5. **Não é sessão nem carro:** a informação mútua normalizada fica abaixo de 0,50 entre o grupo e a sessão (nas minhas passagens) e entre o grupo e o carro (nas da base).

**O veredito:**

- **reprovado:** quando 1, 2, 3 ou 5 falha, com os critérios que falharam;
- **"nível de desempenho":** quando 1, 2, 3 e 5 passam e só o 4 falha;
- **aceito:** quando todos passam.

Se mais de um agrupamento for aceito no mesmo tipo de curva, a biblioteca usa o de maior silhueta. No empate, fica o de menor *k* e depois o *k-means*.

### 9. O KNN

- **A biblioteca:** as passagens dos agrupamentos aceitos, com o grupo como rótulo, um KNN por tipo de curva.
- **O KNN:** a distância euclidiana nos escores-z.
- **A escolha do *k*:** entre 3, 5, 7, 9 e 11, deixando um piloto de fora:
  - para cada piloto deixado de fora, o *k* é escolhido de novo, deixando um piloto de fora entre os outros;
  - assim, a acurácia relatada não usa o piloto de fora para escolher o *k*.
- **A linha de base:** a classe mais frequente nas passagens de treino de cada rodada.
- **A aceitação** precisa das duas condições:
  - a acurácia, deixando um piloto de fora, passa a da linha de base em pelo menos 10 pontos percentuais;
  - o limite inferior do intervalo de 90% da acurácia fica acima da acurácia da linha de base. O intervalo vem de 1.000 reamostragens dos pilotos, com reposição, sobre as predições deixando um piloto de fora.
- **"Não conclusiva":** a passagem cuja distância média aos *k* vizinhos passa do percentil 95 dessa mesma distância dentro da biblioteca (cada passagem da biblioteca contra as outras, sem ela mesma).
- **O meu perfil:**
  - é a proporção das minhas passagens em cada grupo, por tipo de curva e por sessão;
  - entram só as sessões com pelo menos 10 passagens do tipo;
  - a estabilidade é 1 − a média, entre as sessões, da distância de variação total entre o perfil da sessão e o perfil de todas as minhas passagens.
- **A IA do jogo:** a mesma tabela, com a marca do item 5.

### 10. Se nenhum agrupamento for aceito

- **O resultado** é "nenhum grupo de estilo aceito".
- **A minha posição e a da IA** são dadas só nas medidas contínuas. Por tipo de curva e por medida do vetor, relato:
  - a mediana do escore-z;
  - o percentil dessa mediana entre as passagens dos pilotos de cada nível da base (`percentileofscore`, `kind="mean"`);
  - tudo isso para todas as minhas passagens e para cada sessão.

### 11. Nenhuma regra muda depois de ver os números

- **As limitações que aparecerem** são registradas na seção do resultado, com a data, sem mudar as regras.
- **Uma regra só muda** por uma decisão do Eduardo anterior às contas. Se isso acontecer, a mudança é registrada neste ADR como emenda, com a data e o motivo.

### 12. Emenda de 28/11/2026, 22:23: o nível pelo tempo e os códigos `A_*` (antes de qualquer conta)

**Por quê:** a conferência da Parte B mostrou dois problemas:

- a base não liga nenhum código de piloto a um nível. Nem o cartão do conjunto, nem o `paths.yml`, nem o artigo, inclusive o apêndice, trazem esse mapa. O artigo dá só as contagens 1/4/5/5;
- a base tem 16 códigos de pasta, e o artigo fala em 15 pilotos.

Pelo item 6, parei e perguntei. **O Eduardo decidiu (28/11, 22:23):** "Nível pelo tempo, A_* um". Nenhuma medida de estilo tinha sido calculada até aqui.

1. **Os códigos `A_12_123`, `A_12_312` e `A_21_231` são um piloto só,** chamado "A". A base fica com 14 pilotos, e eu sou o 15º piloto que forma grupos.
2. **O nível de cada piloto da base é inferido pelo tempo:**
   - para cada carro e cada pista em que o piloto tem voltas válidas (item 4), r = a melhor volta válida dele ÷ a volta de referência da base naquele carro e naquela pista;
   - o tempo relativo do piloto é a mediana de r entre os carros e as pistas;
   - os pilotos são ordenados do menor para o maior tempo relativo. O 1º é "profissional", do 2º ao 5º são "especialista", do 6º ao 10º são "casual" e do 11º ao 14º são "iniciante". No empate, vale a menor média de r e depois a ordem alfabética do código;
   - **o nível leva sempre a marca** "inferido pelo tempo de volta, não confirmado pela base".
3. **Consequências da emenda:**
   - **o critério 8.4 ("não é nível")** passa a medir a coincidência do grupo com o desempenho (o tempo). É o teste que a literatura pede (contexto, item 4);
   - **os percentis do item 10** são calculados por nível inferido.
4. **Esclarecimentos que saem das regras já fixadas, sem regra nova:**
   - as voltas da base sem o `.ld` (duas pastas do Miata em Barcelona) não têm os pedais e ficam fora;
   - o `Lap Invalidated` da base não liga em nenhuma volta, então a validade fica com a cobertura, o limite de 1,20 × a referência e o box (item 4).
5. **Esclarecimento de 28/11, 22:50 (dado duplicado, sem regra nova de estilo):**
   - **o que aconteceu:** o mesmo `.ld` (o mesmo sha256) aparece em duas pastas de pilotos diferentes: `20240425_AR` e `20240426_M`, no GT3 em Barcelona, `stint_1`. Vi isso porque AR e M empataram exatamente no tempo relativo, na primeira leitura do nível. Nenhuma medida de estilo tinha sido calculada;
   - **a decisão:** como não se sabe de quem é a volta, o arquivo fica fora nas duas pastas. Mantê-lo poria as mesmas passagens em dois "pilotos" e quebraria a validação deixando um piloto de fora;
   - **a consequência:** AR e M ficam sem volta válida e saem da base. O nível segue o item 2 pela posição: com 12 pilotos, o 11º e o 12º são "iniciante".

## Resultado (pedido 53, 28/11/2026; corrigido em 02/12)

**Correção de 02/12:**

- **A conclusão da C.3 de 28/11 estava errada.** O store v2 não mudou as passagens do pedido 38.
- **A causa real:** o código lia as fases do `fases.json` do pedido 38, gravadas com 5 casas. Os limites e o ápice das curvas caem sobre pontos da grade, e um valor arredondado um pouco abaixo deslocava a janela da passagem em um ponto, em cerca de 12% das passagens.
- **Com as fases exatas** (`biblioteca.fases_exatas`), as 2.016 passagens das 144 voltas do pedido 38 batem exatamente no store atual, e todas as medianas do `estilo.json` também.
- **As passagens do nosso lado e as contas das Partes D a F foram refeitas.** Os vereditos dos agrupamentos são os mesmos (os dois aceitos continuam aceitos, e nenhum reprovado passou). Mudam alguns números, listados abaixo, e a numeração dos grupos da C14.
- **A versão de 28/11** fica no histórico do git (`ce0e3abb`).

**Os dados:**

- **A base:** 749 voltas completas dos `.ld`, das quais 557 são válidas (item 4), com 12 pilotos e 5.008 passagens no vetor.
- **O nosso lado:** 147 voltas minhas (1.387 passagens no vetor) e 14 da IA do jogo, mais a volta do modelo.
- **Os tipos de curva:** seis, e cinco deles foram agrupados. O `media|r<50` (só a C04, só eu) ficou com "amostra insuficiente".
- **A conferência com o pedido 38 (C.3), corrigida em 02/12:** com as fases exatas, as 2.016 passagens e todas as medianas do `estilo.json` batem no store atual.

**Os vereditos (item 8):**

| tipo de curva | passagens (minhas) | pilotos | aceitos | escolhido | silhueta | estrutura |
|---|---:|---:|---|---|---:|---|
| lenta, raio de 50 a 150 m | 675 (0) | 12 | *k-means*, *k* = 3 | *k-means*, *k* = 3 | 0,264 | fraca |
| lenta, raio abaixo de 50 m | 2.092 (466) | 13 | nenhum (silhueta ≤ 0,17) | — | — | — |
| média, raio de 50 a 150 m | 2.911 (646) | 13 | nenhum (silhueta ≤ 0,26; no *k* = 6, um grupo de um piloto só) | — | — | — |
| média, raio acima de 150 m | 88 (0) | 9 | nenhum (tamanho) | — | — | — |
| rápida, raio de 50 a 150 m | 498 (144) | 13 | *k-means*, *k* de 2 a 6 | *k-means*, *k* = 3 | 0,412 | fraca |

- **Nenhum agrupamento foi chamado de "nível de desempenho".** A maior informação mútua normalizada com o nível inferido foi 0,19.
- **A mistura gaussiana não passou em nenhum tipo:** a silhueta dela fica entre −0,10 e 0,50.

**O KNN (item 9):** foi aceito nos dois tipos com grupo aceito.

| tipo | acurácia | classe mais frequente | intervalo de 90% |
|---|---:|---:|---|
| lenta, raio de 50 a 150 m | 0,898 | 0,673 | [0,846; 0,940] |
| rápida, raio de 50 a 150 m | 0,958 | 0,733 | [0,931; 0,991] |

**O meu perfil e o da IA:** só existem na C14, a única curva do nosso lado num tipo com grupo aceito.

- **Eu:**
  - 39,6% das minhas passagens ficam "não conclusivas";
  - das conclusivas, 94,3% vão para o grupo principal (365 passagens, a retomada e o pleno perto da média) e 5,7% para o grupo da retomada antecipada;
  - só uma sessão tem 10 passagens conclusivas ou mais, então a estabilidade não pode ser medida entre sessões.
- **A IA do jogo:** as 14 passagens vão para o grupo da retomada antecipada, que tem a retomada e o acelerador pleno muito antes da mínima. Marca: pedais do controlador da IA.
- **A volta do modelo** vai para o grupo principal.

**As limitações registradas depois dos números (sem mudar as regras):**

- **O grupo da retomada antecipada, na C14, é 77% de passagens minhas** (58 de 75).
  - Ele passa no critério 8.5, porque o carro só é testado nas passagens da base, e a base, nesse tipo, só tem o F317.
  - A informação mútua entre o grupo e o lado (nosso contra base) é 0,158.
- **A base fica desequilibrada pelo limite de 1,20 × a referência:** o piloto A tem 50% das passagens da base no tipo lenta de raio abaixo de 50 m, e os iniciantes, 2%.
- **O nível é inferido pelo tempo** (emenda, item 12), e não confirmado pela base.

## Consequências

- **O resultado vai para o capítulo 4 da monografia.** Um resultado negativo ("nenhum grupo de estilo aceito" ou "nível de desempenho") é um resultado e é relatado como tal.
- **A base externa fica em `data/externo/assetto_corsa_gym/`,** fora do git, com a origem, a data, a licença e o sha256 de cada arquivo no relatório.
- **O app do Windows, o app do jogo, o rádio, o engenheiro, o Modelo 1 e o store v2 não mudam** por causa desta decisão.
- **A assinatura de estilo do pedido 38** continua como estava. Esta decisão acrescenta a biblioteca e não substitui a assinatura.
