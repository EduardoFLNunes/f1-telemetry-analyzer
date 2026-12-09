# 0036 — Os testes do efeito do sistema: série temporal, sessão ABBA e retenção

- **Status:** aceita (pedido 57). Registrada e commitada antes de qualquer conta da série temporal e antes da sessão ABBA
- **Data:** 2026-12-09
- **Decisor:** Eduardo
- **Usa:** 0014 e 0015 (a origem das voltas e o equipamento atual), 0021 (o primeiro teste do rádio no jogo, 18/10), 0030 (os trechos), 0032 (a volta do modelo, 1:24,552), 0033 (o engenheiro e o registro `.engenheiro.jsonl`) e 0035 (as regras das voltas, a conta por curva e o critério do aprendizado). **Mantém:** 0012 (diferença medida, nunca ganho prometido) e 0035 (a pergunta do aprendizado continua registrada como estava)

## Contexto

1. **Este ADR é escrito depois de o Eduardo conhecer os resultados do pedido 55.** Ele conhece estes:
   - as voltas limpas com o rádio e o minimapa com o fantasma ficaram 1,6 s mais rápidas que as de antes (a comparação "com o sistema no jogo contra sem o sistema");
   - a prática de 03/12 ficou 3,5 s mais rápida que a linha de base 1 na mediana das limpas.
   
   A crítica que a banca vai fazer é que as sessões com o sistema vieram depois, com mais horas de pista.
2. **Os três testes são novos.**
   - A sessão ABBA e a retenção usam dados que ainda não existem.
   - A série temporal usa dados que já existem, mas com uma análise nova, fixada aqui antes de ser rodada. Nenhum número dela foi calculado antes deste commit.
3. **A pergunta do aprendizado do ADR 0035 continua registrada como estava.** A decisão do Eduardo de 03/12, 23h20, de não fazer a retenção, é revista por ele em 06/12 (pedido 57).
4. **As regras das voltas são as do pedido 55, sem mudança.** O código é o de `backend/ml/scripts/historico_55_analise.py`, importado, e não reescrito:
   - **minha:** a origem `humano`, com as anotações do Eduardo onde ele anotou, pela decisão dele de 03/12, 14h49 ("Com as anotações"), e pelo `isAIControlled` no resto;
   - **completa:** minha, cobre a pista (faltam no máximo 6 m) e não passa pelo box;
   - **limpa:** completa, válida e única no store v2, com o relógio conferido e não suspeito, com o equipamento atual e sem rodada;
   - **rodada:** alguma das 14 curvas perdeu mais de 5 s (`PERDA_DE_RODADA_S`) contra a volta do modelo (1:24,552);
   - **o tempo de volta:** o `lap_time_s`, a régua do store v2 e da tela Evolução;
   - **as sessões:** as gravações juntadas como na tela Evolução (`group_sessions`, pausa de 3 h).
5. **Os dados de antes de 03/12** vêm da leitura das gravações feita pelo pedido 55 (`historico_55_ler.py`, uma leitura por gravação), copiada para a pasta de trabalho deste pedido, sem reler as gravações. As gravações novas (ABBA e retenção) são lidas com o mesmo `historico_55_ler.py`.

## Decisão

Onde o pedido deixava lacuna, a regra está marcada com **(lacuna)**.

### 1. Nenhuma regra muda depois de ver os números

- **Um bloco que não cumprir o item 3,** ou uma retenção que não cumprir o item 4, é registrado e fica como veio. Ele não é trocado por outro escolhido depois.
- **Se uma regra se mostrar impossível de cumprir,** a conta para e o Eduardo decide antes de qualquer mudança.
- **Uma conta que não puder ser feita** (por exemplo, um período sem sessões suficientes ou a matriz do modelo singular) é relatada como **"não estimável"**, com o motivo. Ela não é substituída por outra.

### 2. A série temporal interrompida (sem dirigir)

#### 2.1 Os dados

- **As voltas:** as minhas voltas limpas (Contexto, item 4) das sessões de **04/10 a 26/11**, pela data do nome da sessão da tela Evolução.
- **Ficam fora:**
  - as sessões de demonstração;
  - as de 02/12 (sem volta válida);
  - as de 03/12 (as do protocolo, com o preset fixo).

#### 2.2 O eixo da prática: as voltas acumuladas

- **A conta:** para cada volta, quantas voltas minhas vieram antes dela.
- **(lacuna) Que gravações entram na contagem:** as do pedido 55, ou seja, as 37 gravações de Interlagos com o carro `rss_formula_rss_3_v6_2026`, das duas pastas de gravações, de 04/10 em diante, sem as demonstrações. Todas são do equipamento de 01/10 (ADR 0015).
- **(lacuna) Que voltas entram:** todas as voltas gravadas com a origem `humano` pela regra do Contexto, item 4: válidas ou não, completas ou não, com ou sem rodada, inclusive a volta de saída e a de entrada nos boxes.
  - Uma volta marcada como duplicata de outra gravação (`duplicada_de`) conta uma vez só.
  - As voltas da IA, as misturadas e as desconhecidas não contam.
- **(lacuna) A ordem:** pelo início da gravação e, dentro dela, pela `sequence` da volta.
- **(lacuna) O que fica fora da contagem, e é limitação:** a prática em outras pistas, em outros carros, na pista de teste, nas demonstrações e qualquer volta que não foi gravada.
- **(lacuna) O logaritmo de zero:** o eixo é `ln(voltas acumuladas)`. Se alguma volta limpa da série tiver zero voltas antes dela, a conta usa `ln(voltas acumuladas + 1)` em **todas** as voltas, e o relatório diz isso.

#### 2.3 O modelo principal

`tempo = a + b·ln(voltas acumuladas) + c·S + erro`

- **`S`** vale 1 nas sessões a partir de 18/10 (o rádio e o minimapa com o fantasma no jogo) e 0 antes.
  - **(lacuna)** A regra é por sessão, pela data do nome da sessão: `S = 1` quando a data é 2026-10-18 ou depois. É a mesma regra do pedido 55 (`INICIO_DO_SISTEMA`).
- **`b`** é a curva de aprendizado: a lei de potência da prática (Newell e Rosenbloom, 1981).
- **`c`** é o salto no nível com o sistema.
- **A conta:** mínimos quadrados ordinários, volta a volta.

#### 2.4 O intervalo de 95%

- **O bootstrap das sessões inteiras,** reamostradas com reposição dentro de cada período, 10.000 vezes, com a semente 57.
- **(lacuna) Os períodos do modelo principal:** antes de 18/10 e de 18/10 em diante. Cada reamostragem sorteia, em cada período, o mesmo número de sessões que o período tem.
- **(lacuna) As sessões sorteadas:** as que têm pelo menos uma volta limpa na série. Cada sessão sorteada entra com todas as suas voltas limpas. Cada volta leva o seu eixo da prática, fixo, como foi contado no item 2.2.
- **(lacuna) O intervalo:** o de percentis (2,5% e 97,5%).
- **(lacuna) Uma reamostragem em que o modelo não pode ser ajustado** (a matriz singular) é descartada, e o número de descartes é relatado. Se mais de 1% das reamostragens for descartado, o intervalo é "não estimável".

#### 2.5 O critério

- **O efeito é confirmado** quando o intervalo de `c` fica todo abaixo de zero (mais rápido com o sistema).
- **(lacuna) Os outros vereditos:**
  - **"mais lento com o sistema"** quando o intervalo fica todo acima de zero;
  - **"não confirmado"** quando o intervalo contém o zero.
- **O `b` e o intervalo dele** são relatados como descrição da curva de aprendizado.

#### 2.6 As análises de sensibilidade

Elas são relatadas sem trocar o resultado principal. Cada uma usa o mesmo bootstrap (semente 57, 10.000 reamostragens, as sessões dentro de cada período) e o mesmo critério para o `c`.

1. **O eixo em dias,** em vez de voltas.
   - **(lacuna)** O eixo é `ln(dias)`, em que "dias" é o tempo desde 01/10/2026 às 00h00 (o equipamento atual) até o início da volta, em dias com a fração.
2. **Só pelo `isAIControlled`, sem as anotações.**
   - **(lacuna)** As voltas limpas são escolhidas com a origem só pelo indicador. As gravações sem o sinal (o app instalado, de 05/10 a 13/10) perdem as voltas, e o relatório diz quantas.
   - **O eixo da prática continua o do modelo principal** (item 2.2). Muda só a escolha das voltas limpas.
3. **Dois saltos:** `tempo = a + b·ln(voltas acumuladas) + c1·S1 + c2·S2 + erro`.
   - `S1` vale 1 a partir de 18/10 (o rádio e o fantasma), e `S2` vale 1 a partir de 20/11 (o engenheiro, os bipes e a marca no asfalto), as duas pela data do nome da sessão.
   - **(lacuna)** O bootstrap usa três períodos: antes de 18/10; de 18/10 a 19/11; de 20/11 em diante.
   - O critério vale para o `c1` e para o `c2`, cada um.
4. **A mediana por sessão,** em vez de volta a volta.
   - **(lacuna)** Cada sessão vira um ponto:
     - o tempo é a mediana das suas voltas limpas;
     - o eixo é `ln` da mediana das voltas acumuladas das suas voltas limpas, com a mesma regra do zero do item 2.2;
     - o `S` é o da sessão.
   - Mínimos quadrados sem peso. O bootstrap sorteia as sessões dentro de cada período.

#### 2.7 A conferência dos dados (antes do modelo)

- **(lacuna)** Por sessão, as contagens da leitura deste pedido são comparadas com as do JSON do pedido 55 (`docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_historico.json`):
  - as voltas gravadas;
  - as voltas da IA e as misturadas;
  - as completas;
  - as limpas;
  - as que contam no store.
- **Se alguma não bater,** a conta para nesse ponto, e o relatório traz a diferença e a causa.

#### 2.8 A figura

- **(lacuna)** É desenhada a partir do modelo principal, para não mostrar um salto diferente do relatado:
  - a curva `a + b·ln(voltas)`, cheia antes de 18/10 e tracejada depois (a extensão sem o sistema);
  - o nível com o sistema, `a + b·ln(voltas) + c`, de 18/10 em diante;
  - as voltas limpas como pontos;
  - a data de cada ferramenta marcada.

### 3. A sessão ABBA (dirigindo, num dia só)

#### 3.1 Os blocos

- **A ordem:** A1, B1, B2 e A2, no mesmo dia.
- **O tamanho de cada bloco:** 8 voltas válidas que contam, além da volta de saída, em até 15 minutos de pista.
  - **(lacuna)** "Que contam" é a volta limpa do Contexto, item 4, com a origem pelo `isAIControlled` (as sessões novas têm o sinal), e que não é a volta de saída nem a de entrada nos boxes (ADR 0035, item 12).
- **(lacuna) O que é um bloco:** uma gravação, na ordem de início.
  - Se um bloco ficar em mais de uma gravação (por exemplo, o jogo reiniciado no meio), o Eduardo diz quais gravações são de qual bloco **antes** da conta, e o relatório registra.
- **(lacuna) Um bloco com mais de 8 voltas limpas:** entram as 8 primeiras, na ordem.
  - As voltas completas do bloco (para as medidas com elas) são as que terminam até o fim da 8.ª volta limpa.
  - Um bloco com menos de 8 limpas entra como veio, com todas as suas voltas, e o relatório registra.
- **A (sem o sistema):** sem nenhum retorno, como no item 1 do ADR 0035:
  - o engenheiro e o rádio desligados;
  - o app do jogo fora da pasta do jogo;
  - nenhuma tela do app do Windows aberta;
  - o backend da pasta principal sozinho, com `AT_ENGENHEIRO=desligado`, gravando.
- **B (com o sistema):** o sistema completo, como na prática de 03/12:
  - o rádio;
  - o minimapa com o fantasma;
  - a marca no asfalto;
  - o engenheiro com os bipes.
  
  **(lacuna) As chaves do engenheiro** são as do `data/radio/engenheiro_config.json` lidas antes de B1, copiadas para o relatório, e não mudam até o fim de B2. A escolha das chaves é do Eduardo, antes de B1.
- **As condições, iguais nos quatro blocos:**
  - o preset da prática de 03/12: seco, `sol_04_windy`, pista a 29 °C e ar a 26 °C;
  - o mesmo carro, acerto, câmera e assistências;
  - nunca o Ctrl+C.
- **Entre os blocos:** o Eduardo sai do jogo e faz uma pausa de 5 minutos, em todas as trocas, inclusive entre B1 e B2.

#### 3.2 A medida principal

- **A diferença:** a mediana das voltas limpas sem o sistema (A1 e A2 juntos) menos a mediana das voltas limpas com o sistema (B1 e B2 juntos). Positiva quando o Eduardo ficou mais rápido com o sistema.
- **A conta:** bootstrap estratificado por bloco. Cada reamostragem sorteia, com reposição, as voltas de cada bloco, no tamanho do bloco, junta A1 com A2 e B1 com B2 e calcula as duas medianas. São 10.000 reamostragens, com a semente 57.
  - **(lacuna)** O intervalo é o de percentis (2,5% e 97,5%).
- **O critério:** o efeito é confirmado quando o intervalo de 95% fica todo acima de zero.
  - **(lacuna)** Todo abaixo de zero: "mais lento com o sistema".
  - **(lacuna)** Contendo o zero: "não confirmado".

#### 3.3 As medidas secundárias

Todas usam o mesmo bootstrap estratificado por bloco.

1. **A mesma conta com todas as voltas completas** (com ou sem rodada).
2. **A taxa de voltas limpas:**
   - **(lacuna)** a taxa é limpas dividido por completas, nas voltas do item 3.1;
   - a diferença é a taxa com o sistema menos a taxa sem o sistema, positiva quando o Eduardo ficou mais consistente com o sistema;
   - as voltas completas são sorteadas dentro de cada bloco.
3. **Cada par vizinho:**
   - **(lacuna)** A1 menos B1, e A2 menos B2, nas medianas das limpas, positivos quando B foi mais rápido;
   - o relatório diz se os dois apontam para o mesmo lado.
4. **Uma regressão das voltas limpas:** `tempo = a + d·B + e·ordem + erro`.
   - **(lacuna)** "Ordem" é quantas voltas minhas foram gravadas no dia antes da volta, em todos os blocos, válidas ou não.
   - O `d` negativo quer dizer mais rápido com o sistema.
   - O intervalo do `d` e do `e` sai do mesmo bootstrap estratificado.
5. **O tempo por curva,** nas instruídas e nas não instruídas, como na prática do pedido 55 (`pratica_55_analise.py`):
   - a perda contra a volta do modelo em cada uma das 14 curvas, no trecho do rádio (`corner_segments`);
   - o ganho relativo de cada grupo e a diferença entre os dois grupos;
   - com as voltas completas e com as limpas.
   
   **(lacuna)** "Instruída" é a curva que recebeu alguma fala ou bipe do engenheiro em B1 ou B2, pelo registro `.engenheiro.jsonl` e pela regra do pedido 55 (`instruidas_pelo_registro`). **Se todas as curvas forem instruídas** (por exemplo, com o escopo "inteira"), não há controle, e a comparação entre os grupos é relatada como **"sem controle"**.

#### 3.4 Por que ABBA

- Com uma melhora linear ao longo do dia, a posição média dos blocos A e a dos blocos B é a mesma. Então a prática do dia não favorece nenhuma das condições.
- O que o Eduardo aprender em B e levar para A2 joga contra o sistema, o que torna o teste conservador.

#### 3.5 A conferência da sessão (antes da conta)

- os quatro blocos e a ordem deles;
- o preset de cada um, pelo `race.ini` e pelo `assists.ini` (as chaves do ADR 0035, item 3);
- as chaves do engenheiro;
- se o sistema estava mesmo desligado nos blocos A e ligado nos B:
  - pelo registro do engenheiro, que não deve existir nas gravações de A e deve existir nas de B;
  - pelo registro do rádio;
  - pela declaração do Eduardo sobre o app do jogo.

O que não bater é registrado (item 1).

### 4. A retenção (dirigindo, pelo menos 24 h depois)

- **Quando:** pelo menos 24 h depois do fim da sessão ABBA.
  - **(lacuna)** A conta usa o último quadro da gravação de A2 e o início da gravação da retenção.
- **Como:**
  - sem nenhum retorno do sistema, com o mesmo arranjo dos blocos A;
  - com o mesmo preset seco;
  - 10 voltas válidas que contam, em até 25 minutos.
  - **(lacuna)** Com mais de 10 limpas, entram as 10 primeiras, na ordem, e as completas até o fim da 10.ª limpa.
- **A medida principal:** a mediana das voltas limpas de A1 menos a mediana das voltas limpas da retenção.
  - Positiva quando o Eduardo ficou mais rápido na retenção.
  - O bootstrap e o critério são os da ABBA: as voltas sorteadas dentro de A1 e dentro da retenção, semente 57, 10.000 reamostragens, percentis.
  - O efeito é confirmado com o intervalo todo acima de zero.
- **Por que A1:** tem o mesmo preset, sem o sistema, antes da prática com ele.
- **O critério do ADR 0035** (itens 8 e 9, por curva, contra a linha de base 1 de 03/12) também é calculado e relatado como foi registrado, com a ressalva de que a linha de base 1 foi com garoa.
  - **(lacuna) Os detalhes:**
    - as instruídas são as curvas que receberam alguma fala ou bipe na prática de 03/12 ou em B1 e B2;
    - o ruído sai só da linha de base 1, porque a linha de base 2 não foi feita (o ADR 0035, item 7, previa duas sessões);
    - a semente é a do ADR 0035 (55).
  - Se não houver curva não instruída, o veredito do item 9 do ADR 0035 é "não conclusivo", pelo motivo "sem controle".

### 5. As limitações, registradas antes

- **Um único piloto,** o Eduardo. A conclusão vale só para ele (Kazdin, 2011).
- **O Eduardo vê o cronômetro do jogo,** e, nos blocos B, o rádio diz o tempo da volta.
- **Os resultados da ABBA ficam prontos antes da retenção,** e o Eduardo vai conhecê-los, porque precisa deles para a defesa.
- **A freada da Junção:** o engenheiro pode medir a freada da Junção pelo primeiro toque no pedal (a proposta de pedido futuro do 55). Isso não muda neste pedido.
- **Na série temporal:**
  - o `c` é medido contra a curva de aprendizado estendida depois de 18/10, e o `ln(voltas)` cresce junto com o `S`. Se a forma da curva estiver errada, o `c` absorve o erro. O eixo em dias é a conferência da forma;
  - o `S` junta tudo o que chegou depois de 18/10: o rádio, o minimapa com o fantasma, a freada da referência no minimapa e, a partir de 20/11, o engenheiro. O sistema também mudou de versão quase toda semana;
  - a prática que não foi gravada fica fora do eixo (item 2.2).
- **Na sessão ABBA e na retenção,** as chaves do engenheiro são as escolhidas pelo Eduardo antes de B1 (item 3.1). Com o escopo "inteira", a conta por curva fica sem controle.

## Consequências

- **O "executado em parte" do objetivo h** passa a ter três respostas:
  - uma sem dirigir: a série temporal;
  - duas com dados novos: a ABBA e a retenção.
  
  Cada uma tem o critério fixado aqui.
- **O resultado negativo ou não conclusivo também é resultado** e entra como veio.
- **Nada muda no engenheiro, no rádio, no app do jogo, nos modelos nem no store v2.**
