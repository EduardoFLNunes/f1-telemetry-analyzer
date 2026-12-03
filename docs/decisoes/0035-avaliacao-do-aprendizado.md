# 0035 — A avaliação do aprendizado: os detalhes do protocolo

- **Status:** aceita (pedido 55). Registrada e commitada antes da primeira sessão da linha de base
- **Data:** 2026-12-02
- **Decisor:** Eduardo
- **Usa:** 0014 e 0015 (a origem das voltas pelo `isAIControlled` e o equipamento atual), 0030 (os 15 trechos e o tempo do trecho), 0032 (a volta do modelo como referência), 0033 (o engenheiro, o escopo de uma curva e o registro `.engenheiro.jsonl`). **Mantém:** 0004 (o simulador não estima ganho) e 0012 (diferença medida, nunca ganho prometido)

## Contexto

1. **O protocolo** está no pedido 55, item 1 do contexto, e nenhuma regra dele muda:
   - **linha de base:** duas sessões sem o engenheiro, para medir o tempo e o ruído de cada trecho;
   - **prática:** sessões com o engenheiro ligado, uma curva de foco por vez;
   - **retenção:** uma sessão sem o engenheiro, pelo menos 24 horas depois da última prática;
   - **a medida principal:** o tempo nos trechos das curvas instruídas, contra a volta do modelo;
   - **o critério:** a mediana na retenção fica abaixo da mediana da linha de base por mais que o ruído do trecho, com o intervalo de 95% por bootstrap das voltas acima de zero;
   - **o controle:** os trechos não instruídos.
2. **O pedido cita a seção 3.10 da monografia.** A monografia do repositório (`docs/monografia/fonte/texto.txt`, de 28/11) não tem a seção 3.10 nem esse protocolo: o protocolo de validação dela é a seção 3.6 e não fala de retenção. Por isso, a fonte das regras deste ADR é o texto do pedido 55, e não a monografia. A diferença está registrada no relatório.
3. **O desenho é de caso único** (Kazdin, 2011), com um piloto, o Eduardo. A conclusão vale só para ele.
4. **O app do jogo roda em segundo plano.** O `manifest.ini` do app do jogo tem `LAZY = NONE`: o script começa com o jogo e pede as mensagens do rádio, toca a voz e os bipes, desenha a marca no asfalto e abre a janela do replay nos boxes, com as janelas fechadas ou abertas. Fechar as janelas não desliga o retorno.
5. **A gravação não depende do app do jogo.** O backend lê a memória compartilhada do jogo e grava o `isAIControlled` da física (`core/assetto_adapter.py`). Com o app do jogo fora da pasta do jogo, a gravação continua igual.

## Decisão

Onde o pedido deixava lacuna, a regra está marcada com **(lacuna)**.

### 1. "Sem o engenheiro" quer dizer sem nenhum retorno do sistema

- **Na linha de base e na retenção:**
  - o engenheiro e o rádio desligados;
  - as janelas do app do jogo fechadas;
  - nenhuma tela do app do Windows aberta durante a sessão;
  - a gravação ligada.
- **(lacuna) Como isso é garantido,** pelo item 4 do contexto:
  - **o app do jogo sai da pasta do jogo** antes da sessão (`tools\csp_app\remover.ps1`, rodado pelo Eduardo). Sem ele, não há voz, bipe, marca nem janela;
  - **o backend roda sozinho,** sem a janela do app do Windows e sem o front, com `AT_ENGENHEIRO=desligado`;
  - **o backend é o da pasta principal,** para a gravação ir para `data/recordings` dela (item 3).
- **Entre as sessões da linha de base, e entre a prática e a retenção,** o Eduardo não abre as telas de análise. A conferência de cada sessão é feita pelo Claude e diz só o número de voltas que contam e a origem (item 12).

### 2. A prática

- **O engenheiro** é o da correção urgente do pedido 52 (a voz, os nomes das curvas e a instrução com a ação), no **escopo de uma curva, a de foco**. As outras curvas ficam sem instrução e servem de controle.
- **O rádio** fica ligado, como no uso normal.
- **(lacuna) O app do jogo** volta para a pasta do jogo antes da primeira prática (`tools\csp_app\instalar.ps1`, rodado pelo Eduardo), na versão que tiver a correção do 52 (hoje, a 0.12.0).
- **(lacuna) A curva de foco** é escolhida pelo próprio engenheiro, pela regra do ADR 0033 para o escopo "uma". O Eduardo não escolhe a curva.
- **(lacuna) As chaves do engenheiro** são as do `data/radio/engenheiro_config.json` na primeira prática, copiadas para o relatório antes dela, e não mudam até a última prática. Hoje: ligado, nível amador, escopo "uma", bloco de 8 voltas.
- **A prática só começa** depois de o Eduardo confirmar que o engenheiro corrigido do 52 fala no jogo.

### 3. As condições, iguais em todas as sessões

- **Fixas:**
  - a pista original (`vhe_interlagos`, traçado `gp`), nunca a cópia de teste;
  - o mesmo carro (`rss_formula_rss_3_v6_2026`);
  - o mesmo preset: o acerto, o combustível, o pneu, a temperatura, a aderência da pista fixa e o horário;
  - a mesma câmera e as mesmas assistências;
  - o equipamento atual (o volante e os pedais de 01/10, ADR 0015).
- **Nunca o Ctrl+C:** a IA não dirige nenhuma volta.
- **(lacuna) A conferência do preset:**
  - **a referência** é a cópia do `Documents\Assetto Corsa\cfg\race.ini` e do `assists.ini` lida logo depois da primeira sessão da linha de base, só lendo;
  - **depois de cada sessão,** os mesmos dois arquivos são lidos de novo e comparados com a referência nestas chaves: `TRACK`, `CONFIG_TRACK`, `MODEL`, `SETUP`, a seção `[DYNAMIC_TRACK]`, a seção `[TEMPERATURE]`, o `SUN_ANGLE`, a seção `[WEATHER]` e todas as chaves do `assists.ini`;
  - **o que os arquivos não guardam** (a câmera, o combustível e o pneu) entra pela declaração do Eduardo, no cartão da sessão;
  - **uma diferença** em qualquer chave tira a sessão da análise (item 11).

### 4. O tamanho das sessões

- **Linha de base e retenção:** 10 voltas que contam (item 12), além da volta de saída, em até 25 minutos.
- **Prática:** pelo menos 15 voltas que contam, em até 40 minutos.
- **As duas sessões da linha de base** podem ser no mesmo dia, com uma pausa de pelo menos 15 minutos, saindo do jogo.
- **(lacuna) Se uma sessão da linha de base ou da retenção tiver mais de 10 voltas que contam,** entram as 10 primeiras, na ordem em que foram feitas. Nenhuma volta é escolhida depois.
- **(lacuna) A retenção** começa pelo menos 24 horas depois do fim da última prática. A conta usa o fim da gravação da prática e o começo da gravação da retenção (o `startedAt` e o último quadro).

### 5. Os trechos

- **Os trechos das 14 curvas do projeto,** C01 a C14, com os limites do ADR 0030, os mesmos do engenheiro (ADR 0033, item 1).
- **(lacuna) O trecho da chegada** (o 15.º do ADR 0030) não tem curva e fica fora da conta, tanto das instruídas quanto do controle.
- **O tempo de cada trecho,** volta a volta, é o relógio da volta interpolado no fim menos no começo do trecho (ADR 0030). A medida é a diferença contra a volta do modelo (`data/reference_models/vhe_interlagos.volta_do_modelo.json`, 1:24,552): o tempo do trecho na volta menos o tempo do mesmo trecho na volta do modelo.

### 6. As curvas instruídas

- **Uma curva é instruída** quando recebeu pelo menos uma fala ou um bipe do engenheiro em alguma sessão da prática.
- **(lacuna) De onde sai:** do registro `<sessão>.engenheiro.jsonl` da prática, só o que foi entregue no jogo (a fala tocada ou o bipe tocado). O que foi planejado e não tocou não conta. Se o registro não disser se tocou, vale o log do app do jogo no CSP ("tocou").
- **As outras curvas** são o controle.

### 7. O ruído do trecho

- **O ruído** é o desvio padrão amostral do tempo do trecho nas voltas que contam das duas sessões da linha de base, juntas (20 voltas).
- **(lacuna) O ruído da soma** é o desvio padrão amostral da soma dos trechos do grupo, volta a volta, nas mesmas 20 voltas.

### 8. A conta do critério

Para cada curva instruída e para a soma delas:

- **a diferença** é a mediana da linha de base menos a mediana da retenção, positiva quando o Eduardo ficou mais rápido;
- **o intervalo de 95%** sai do bootstrap das voltas, com 10.000 reamostragens e semente fixa:
  - **(lacuna) a semente** é 55;
  - **(lacuna) a reamostragem** sorteia, com reposição, as voltas da linha de base (20) e as da retenção (10), cada fase separada. Cada volta leva todos os seus trechos juntos;
  - **(lacuna) o intervalo** é o de percentis (2,5% e 97,5%);
- **passa** quando a diferença é maior que o ruído e o intervalo fica todo acima de zero.

### 9. O controle e o veredito

- **O controle:** a mesma conta nos trechos não instruídos, curva a curva e na soma.
- **(lacuna) Como comparar os dois grupos.** A soma de 13 curvas é naturalmente maior que a de 1. Por isso, o ganho de cada grupo, para o veredito, é o **ganho relativo**: a diferença da soma dividida pela mediana da soma na linha de base. A diferença entre os dois ganhos relativos e o intervalo dela saem do mesmo bootstrap, com as mesmas voltas sorteadas para os dois grupos.
- **Os vereditos:**
  - **efeito do engenheiro:** só quando a soma das instruídas passa no critério do item 8 e o ganho relativo delas é maior que o das não instruídas, com o intervalo de 95% da diferença entre os dois acima de zero;
  - **familiaridade (lacuna na definição):** quando as instruídas e as não instruídas melhoram por igual: o intervalo do ganho relativo de cada grupo fica todo acima de zero e o intervalo da diferença entre os dois contém o zero;
  - **não conclusivo:** qualquer outro caso, inclusive nenhuma melhora. O relatório diz qual parte faltou.

### 10. O tempo de volta

- **O tempo de volta** (a melhor e a mediana por fase) é relatado como descrição, fora do critério.

### 11. Nenhuma regra muda depois de ver os números

- **Uma sessão que não cumprir o item 3 ou o 4** é registrada e fica fora. Ela não é trocada por outra escolhida depois.
- **(lacuna) Se a linha de base ficar com menos de duas sessões válidas,** ou a retenção com nenhuma, o veredito é "não conclusivo", com o motivo. Uma sessão nova só entra se o Eduardo decidir isso antes de ver qualquer número da análise.

### 12. A volta que conta e a conferência de cada sessão

- **(lacuna) Uma volta conta** quando passa nas duas regras:
  - **no store v2:** válida e única no inventário, com origem `humano` pelo indicador do jogo (`isAIControlled`), relógio conferido, sem relógio suspeito e com o equipamento atual (a seleção padrão do `ml`, ADRs 0014 e 0015);
  - **no rádio:** completa pela regra do coach, sem rodada e sem a IA, e não é a volta de saída nem a de entrada nos boxes (ADR 0027 e ADR 0033, item 1).
- **Uma volta sem o sinal** de quem pilotava é "desconhecida" e nunca conta.
- **(lacuna) A conferência de cada sessão,** feita pelo Claude logo depois do aviso do Eduardo, só lendo a gravação e os dois arquivos do item 3:
  - se a gravação existe em `data/recordings` da pasta principal;
  - quantas voltas contam e a origem delas;
  - se o preset bate com a referência;
  - nenhum tempo de volta nem de trecho é dito ao Eduardo antes da análise da Parte C.

## Emenda de 03/12: todas as voltas e a consistência

**A decisão do Eduardo** (03/12, 14h16, depois da conferência da linha de base 1): "Pode contabilizar […] Considere também todas as voltas […] o nosso sistema também tem que ajudar o piloto a criar consistência. Então, se em 10 voltas o piloto não conseguiu ter 6 voltas limpas, isso também tem que entrar."

**O que ele sabia quando decidiu:** só a contagem da linha de base 1 (11 voltas gravadas, 4 limpas). Nenhum tempo de volta nem de trecho. A medida da consistência foi acrescentada **depois** de ele saber essa contagem. Isso fica registrado como limitação, e o relatório e a monografia dizem isso.

Onde a decisão deixava lacuna, a regra está marcada com **(lacuna)**.

1. **Nenhuma sessão fica fora** pelo tamanho (item 4) nem pelo preset (item 3). O tamanho e as diferenças de preset são registrados e descritos como limitação. A linha de base 1 (`2026-12-03_13-30-55`) entra.
2. **(lacuna) "Todas as voltas"** quer dizer todas as **voltas completas**: as que começam e terminam ao cruzar a linha, de origem `humano`, com ou sem rodada, saída de pista ou carro parado. A volta de saída e a de entrada nos boxes não são completas e ficam fora. A volta com a IA, ou desconhecida, continua fora (ADR 0014).
3. **A conta do tempo dos trechos** (itens 5 a 9) é feita duas vezes, e o relatório traz as duas:
   - **(lacuna) a principal,** com todas as voltas completas. O ruído do trecho e o da soma saem das voltas completas da linha de base;
   - **(lacuna) a secundária,** só com as voltas limpas, que é a conta original do item 12.
   - O trecho sem medida numa volta (por exemplo, a gravação cortada) fica fora só naquela volta.
4. **(lacuna) A consistência** é a taxa de voltas limpas: as voltas limpas (as que contam pelo item 12) divididas pelas voltas completas, em cada fase.
   - **A diferença** é a taxa da retenção menos a da linha de base, positiva quando o Eduardo ficou mais consistente.
   - **O intervalo de 95%** sai do mesmo bootstrap do item 8 (semente 55, as voltas completas sorteadas por fase, 10.000 reamostragens, percentis).
   - **Passa** quando o intervalo fica todo acima de zero.
   - A taxa de cada sessão da prática é relatada como descrição.
5. **(lacuna) O veredito** ganha uma segunda linha, independente da primeira:
   - **tempo nos trechos:** efeito do engenheiro, familiaridade ou não conclusivo, como no item 9, pela conta principal;
   - **consistência:** "mais consistente" quando a diferença passa no item 4 desta emenda; "sem diferença" quando o intervalo contém o zero; "menos consistente" quando fica todo abaixo de zero.
   - A consistência não tem controle por curva. Por isso, uma melhora nela não separa o engenheiro da familiaridade, e o texto diz isso.
6. **O tamanho das sessões** continua como orientação: cerca de 10 voltas na linha de base e na retenção, e pelo menos 15 na prática.

## Emenda de 03/12, 14h20: uma linha de base, o desempenho com o engenheiro e a consistência do tempo

**A decisão do Eduardo** (03/12, 14h20): "Não vejo sentido em seguir com essa base 2, a não ser que a gente consiga seguir ela junto com o segundo teste, que é com o engenheiro. […] por mais que ele não tenha tido um ganho do 1.24, mas ele se mantém 1.27, 1.26, 1.28, é um ganho. Hoje a gente viu que sem o engenheiro ficou rodando ali ao redor de 1.30, 1.31. Então, eu vou fazer o teste com o engenheiro e vou verificar se esse tempo abaixa."

**O que ele sabia quando decidiu:** a contagem da linha de base 1 e a faixa dos tempos dela, que ele viu no jogo (cerca de 1:30 a 1:31). As medidas desta emenda foram fixadas depois disso e antes de qualquer sessão com o engenheiro. Isso fica registrado como limitação.

1. **A linha de base** é a linha de base 1. **(lacuna) A linha de base 2 é opcional:** se for feita, é na mesma tarde, logo antes da prática, com o mesmo arranjo sem retorno (o app do jogo fora da pasta e o backend com `AT_ENGENHEIRO=desligado`). Se for feita, ela entra na linha de base. Se não for, a linha de base tem uma sessão só, e o relatório diz isso.
2. **Uma segunda pergunta: o desempenho com o engenheiro ligado** (a linha de base contra a prática). Ela mede o efeito do sistema enquanto ele está ligado, e não o aprendizado. O aprendizado continua sendo a pergunta da retenção (itens 8 e 9).
   - **(lacuna) A medida principal** é a mediana do tempo das voltas completas (com ou sem rodada) em cada fase. Ela junta o nível e a consistência: uma volta com rodada puxa a mediana para cima.
   - **A diferença** é a mediana da linha de base menos a da prática, positiva quando a prática foi mais rápida. O intervalo de 95% sai do bootstrap do item 8 (semente 55, voltas sorteadas por fase, 10.000 reamostragens, percentis). **Passa** quando o intervalo fica todo acima de zero.
   - **(lacuna) As medidas de apoio,** cada uma com o seu intervalo pelo mesmo bootstrap:
     - a taxa de voltas limpas (a emenda anterior, item 4);
     - a dispersão das voltas limpas: o desvio padrão e a amplitude interquartil dos tempos;
     - **as voltas na faixa:** a fração das voltas completas que fica a até 1,500 s da mediana das voltas limpas da própria fase. É a medida de "ele se mantém num tempo parecido";
     - a melhor volta limpa de cada fase, como descrição.
   - **A curva de foco e o controle** (itens 6 e 9) valem também aqui: a mesma conta por trecho, na prática contra a linha de base, separa a curva instruída das outras.
   - **(lacuna) O que impede atribuir ao engenheiro:** a prática vem depois da linha de base, então a familiaridade com a pista no mesmo dia, o cansaço e a mudança da pista ao longo da tarde entram junto. O texto diz isso.
3. **A retenção** continua: uma sessão sem o engenheiro, pelo menos 24 horas depois da última prática. Se ela não for feita até o prazo do pedido, a pergunta do aprendizado fica "não executada", e o relatório traz só a pergunta do item 2.

## Consequências

- **A conclusão vale para um piloto,** com o equipamento e o carro de hoje.
- **O app do jogo sai e volta** a cada mudança de fase. Cada troca é uma instalação feita pelo Eduardo e conferida pelo Claude (a VERSION no `manifest.ini`, só lendo).
- **O resultado negativo ou não conclusivo também é resultado.** Ele substitui o "não foi executado" da monografia.
