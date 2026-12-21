# 0038 — A L3, uma correção da L2 pelo que o jogo mediu, e o teste dela contra a própria L2

- **Status:** registrada (pedido 60), antes de montar a L3 e antes de qualquer conta nova nas linhas. O resultado entra no fim, sem mudar o registro
- **Data:** 2026-12-12
- **Decisor:** Eduardo (o pedido). A regra de montagem e os números do critério são propostos pelo Code; o Eduardo pode mudá-los **antes** do teste no jogo, e a mudança entra como emenda
- **Refina:** 0031 (a linha do projeto) e 0030 (o Modelo 1 por trecho). **Mantém:** a codificação do 0031, itens 4 e 8, a volta válida do 0029, item 5, e a regra de troca da referência do 0032
- **Numeração:** 0036 e 0037 estão nas branches `etapa/efeito-do-sistema` e `etapa/efeito-do-engenheiro`, ainda fora de `develop`

## Contexto

### O que o jogo já mediu

| linha | contra os C0 do mesmo teste (mediana) | melhor volta |
|---|---:|---|
| L2 (a busca, pedido 50) | −0,121 s (IC de −0,514 a −0,004) | **1:24,552** |
| L1 (a montagem, pedido 50) | +0,440 s | 1:25,188 |
| C4 e C3 (pedido 47) | +0,482 e +0,576 s | 1:25,787 e 1:25,849 |

### Onde há folga (calculado com os JSON dos pedidos 49 e 50, antes deste registro)

A L2, por trecho, contra os C0 vizinhos: ganha na C06 (−0,29 s), na C04 (−0,20), na C07 (−0,09) e na C09 (−0,08); **perde na C10 (+0,29 s)**, na C01 (+0,10), na C02 (+0,06), na C14 (+0,03) e na chegada (+0,03).

Somando, em cada trecho, a menor diferença entre as linhas já testadas (C2, C3, C4, L1 e L2), o total fica em cerca de **−0,64 s contra o C0** (−0,85 s contando zero onde todas perdem). **É um teto grosseiro, e não uma previsão:**
- ele mistura dois testes, com os C0 separados por cerca de 0,5 s sem causa confirmada;
- escolher a melhor depois de ver os tempos favorece o acaso;
- o ganho de um trecho depende de como o carro chega nele. A L1 é a prova: o teto dela era −0,46 s e no jogo ela deu +0,44 s.

**A meta de 2 s não tem caminho nos dados.** Ela pediria uma volta perto de 1:22,7; o melhor teto acima fica cerca de 0,5 s além da L2.

### O que o simulador do projeto pode e não pode

- **Não prevê quanto uma linha ganha no jogo.** O medidor escolhido no pedido 50 (M-v2) previu −1,36 s para a L1 (deu +0,44) e −2,33 s para a L2 (deu −0,12).
- **Não ordena bem por trecho:** o Spearman por microssetor fica entre 0,45 e 0,49, e a calibração por trecho zerou o peso da C04, da C07, da C08 e da C10, porque ali o simulador apontava para o lado errado. A C10 é justo onde a L2 mais perde.
- **Não representa o acerto do carro** (o envelope vem da telemetria com o acerto padrão) nem a forma como a IA planeja a frenagem.

### As opções

| opção | tempo de máquina | tempo do Eduardo no jogo | o que esperar |
|---|---|---|---|
| nova rodada da busca genética com o M-v2 | uns 3 min (a L2: 150 s, 25 mil avaliações) | cerca de 1h30 (o teste) | a busca explora o erro do medidor; a L2 ainda melhorava no medidor quando parou, mas o medidor errou o ganho dela em 2,2 s |
| recalibrar o M-cal com a L1 e a L2 e buscar | minutos | cerca de 1h30 | o M-cal erra menos a volta inteira, mas não viu a emenda da L1 (previu −0,01 s; deu +0,44) |
| **uma montagem nova (L3), pelo que o jogo mediu** | segundos | cerca de 1h30 | **a escolhida:** usa o único medidor que acertou (o jogo), com a lição da emenda da L1 |
| retreinar o M1 | não medido; a M1 v2 reprovou no pedido 46 | — | fora do prazo |
| acerto do carro | nenhum (não há como calcular) | várias sessões, e o C0 refeito com o mesmo acerto | muda a IA e o C0 juntos; não é ganho do Modelo 1; o ADR 0029 fixou o padrão. Fora deste pedido |
| mais voltas da própria L2 | nenhum | uns 20 min | a melhor volta tende a cair só por haver mais voltas. **Não é ganho do modelo** |

**Os pontos de frenagem e a velocidade mínima não são alavancas separadas:** quem freia é a IA do jogo, pelo raio da linha. O pedido 49 mostrou que ela não freia no lugar gravado no arquivo. O Modelo 1 decide só a linha.

## Decisão

### 1. A L3

A L2 com trechos trocados pelos de outra linha do projeto **já testada no jogo** (C2, C3, C4 ou L1). Nunca o `fast_lane.ai` (0031, item 1), e sem busca no simulador.

- **A diferença de cada linha X num trecho k, `d(X,k)`:**
  - C2, C3 e C4: a média das duas `diferenca_s` de `_conta.json` do pedido 49 (contra o C0 e contra o C0 final);
  - L1 e L2: a média das duas `diferenca_s` de `_resultado.json` do pedido 50 (contra o C0 de antes e o de depois).
- **A escolha** é a sequência `X_1 … X_15` que minimiza `Σ_k [d(X_k,k) − d(L2,k)] + 0,05 s × (número de emendas)`, por programação dinâmica sobre a volta fechada.
- **Uma emenda de A para B só é permitida** quando as duas linhas ficam a **1,0 m ou menos** uma da outra no ponto da emenda (o ponto e a janela do 0031, item 7: `ml.optimization.montagem.montar`). É a lição da L1: a emenda da C09 para a C10 cruzava 4,05 m.
- **No empate,** vale a sequência com menos emendas e, depois, a que mantém a L2.
- **Se a escolha for a própria L2,** não há L3 nem teste, e a regra não é afrouxada.
- **Depois:** a codificação do 0031 (6/15 m), o reparo do corredor (item 4.7) e a conferência das restrições (item 4.4). **Se as restrições falharem, a conta para e é relatada.**
- **O arquivo do jogo:** como no 0031, itens 4.2 e 8.

A tabela por trecho já tinha sido olhada quando esta regra foi escrita; as distâncias nas emendas, não. O teste no jogo é a conferência independente.

### 2. O teste no jogo

- **Cinco blocos, nesta ordem: C0, L2, L3, L2, C0.** A L3 no meio, cercada pela L2, cancela a deriva linear das condições.
- Cada bloco é uma sessão, com 9 voltas (a de saída e a primeira lançada ficam fora; contam as 7 seguintes), o preset "pedido 47 [teste]" e a IA dirigindo (0029; 0031, item 3).
- **A troca pegou:** o sha256 do registro é o da condição, e a mediana da distância das posições até a linha do bloco é menor que até a original. Entre a L2 e a L3, nos pontos em que elas ficam a 0,5 m ou mais uma da outra, as posições têm de estar mais perto da linha do bloco.
- A referência do app e o `data\radio` não mudam antes do fim do experimento do engenheiro.

### 3. O critério

**A medida principal:** a mediana das voltas válidas da L3 menos a mediana das voltas válidas dos dois blocos de L2 juntos, com o IC de 95% por bootstrap (10.000 reamostragens, `numpy.random.default_rng(60)`).

| veredito | regra |
|---|---|
| **a L3 é mais rápida que a L2** | o limite superior fica abaixo de 0 **e** a mediana da L3 é menor que a de cada bloco de L2 |
| **a L3 é mais lenta** | o limite inferior fica acima de 0 **e** a mediana da L3 é maior que a de cada bloco de L2 |
| **não confirmado** | o resto |
| **não conclusivo** | menos de 5 voltas válidas em algum bloco de L2 ou da L3 |

- **O menor ganho que este teste consegue confirmar é de uns 0,15 a 0,2 s** (7 contra 14 voltas, desvio por volta de 0,1 a 0,25 s, e deriva de até 0,2 s entre blocos). Um ganho menor deve sair "não confirmado".
- **Só relatados:** a melhor volta de cada bloco, a L3 e a L2 contra os C0, a meta do 0031 para a L3 e a diferença por trecho.
- **A volta de referência só troca** (0032) se as três coisas valerem: a L3 é mais rápida que a L2; a melhor volta da L3 é igual ou menor que a melhor de cada bloco de C0; e ela é menor que 1:24,552. A troca é uma ordem do Eduardo, depois do experimento do engenheiro.
- **Uma volta melhor da própria L2 neste teste não é ganho do modelo** e não troca a referência por este pedido.
- **Na monografia,** um ganho da L3 só entra com o veredito "mais rápida". Os outros vereditos são relatados como são.

### 4. O que se espera (escrito antes de montar)

1. A L3 troca a C10 pela C2, ou um bloco contíguo em volta dela. **Pode não sair nada:** a C10 boa da C2 depende de como a C2 chega nela, e a emenda pode passar de 1,0 m.
2. No jogo, a L3 fica entre −0,25 e +0,10 s da L2, o mais provável perto de −0,1 s.
3. A chance de o veredito ser "mais rápida" é menor que a metade.
4. Nenhum resultado chega perto de 2 s.

## Consequências

- Nada muda no app, no coach nem no engenheiro por causa deste registro.
- O `trocar_linha.ps1` e o `registro.py` precisam aceitar a L3 antes do teste.

## Antes do jogo: o que a montagem deu, e uma leitura feita depois dela

Escrito em 12/12 às 21h20, antes de qualquer sessão. **Nenhuma regra muda.**

- **A escolha:** a L2 com a C4 da C09 à C11 (as emendas a 0,07 e 0,12 m). Ganho no papel de 0,165 s.
- **O esperado 4.1 não se confirmou:** a C2 na C10 não entrou, porque a emenda passaria de 1,0 m (5,40 m na C08/C09 e 2,21 m na C09/C10).
- **Só relatado, depois da montagem: pelo teste da própria L2, o ganho quase some.** A L1 usou a C4 na C09 naquele teste e deu −0,061 s, contra −0,080 da L2: ali a troca custaria uns 0,02 s, e não ganharia os 0,045 do teste 47 (a ressalva é a emenda de 4 m da L1 logo depois). A C4 da C10 e da C11 nunca rodou naquele teste, e na C11 o ganho da C3 encolheu de −0,064 para −0,014 entre os dois testes. O mais provável é a L3 ficar entre uns −0,06 e +0,02 s da L2, ou seja, perto de zero e bem abaixo do que o teste confirma.
- **A regra tem essa fraqueza:** ela compara diferenças de dois testes. Mudá-la agora, ou não rodar, é decisão do Eduardo, antes do teste.

**Correção do Contexto (12/12, 21h30):** onde se lê que "o envelope vem da telemetria com o acerto padrão", leia-se: ele vem de gravações de junho e agosto, cujo acerto só se confere em parte. A conferência está no relatório do pedido 60.

## Resultado

A escrever depois.
