# Pedido 55: relatório

- **Pedido:** `docs/prompts/2026-12-02_55_avaliacao-do-aprendizado.md` (o texto estava sem commit na pasta principal; a cópia na pasta do 55 é o primeiro commit).
- **Pasta e branch:** `C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55`, `etapa/avaliacao-do-aprendizado`, a partir de `develop` (`3c88f9ff`).
- **Commits:**
  - `4304f767` Pedido 55: o texto do pedido (a avaliação do aprendizado e o histórico do piloto);
  - `6dbb3ca0` ADR 0035: a avaliação do aprendizado, os detalhes do protocolo, antes da primeira sessão da linha de base (**02/12, 19h42**);
  - o commit deste relatório (o hash está na mensagem do chat).
- **Merges:** nenhum (o pedido não tem merge em `develop`).
- **Arquivos de handoff:** este relatório.
- **Situação:** a Parte 0, o ADR 0035 e o roteiro da Parte B estão feitos. **Parado antes da linha de base,** que o Eduardo dirige hoje. A Parte D só começa com o `acs.exe` fechado: às 19h42 ele estava aberto (a demonstração do pedido 52, desde as 19h38).

## Parte 0: a pasta

- **A pasta não existia** quando o pedido chegou (19h35). Criei-a com o comando do item 1 do pedido:
  `git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer worktree add C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55 -b etapa/avaliacao-do-aprendizado develop`
- **Conferido:** a branch `etapa/avaliacao-do-aprendizado`, a partir de `develop` (`3c88f9ff`, o merge do pedido 53), sem mudança sem commit.
- **O texto do pedido** foi copiado da pasta principal e é o primeiro commit (`4304f767`). A cópia da pasta principal não foi mexida.
- **O Python** é o da pasta principal, pelo caminho completo (`C:\Users\Dokas\Desktop\f1-telemetry-analyzer\.venv\Scripts\python.exe`). Até aqui, nenhuma conta rodou.
- **A pasta principal** só foi lida: o código do backend e do app do jogo, o relatório do 52, o `engenheiro_config.json` e a lista das gravações.

### Uma diferença com o contexto do pedido (registrada, sem parar)

O pedido diz que o protocolo "já está fixado na monografia (seção 3.10)". A monografia do repositório (`docs/monografia/fonte/texto.txt`, de 28/11) **não tem a seção 3.10** nem esse protocolo. O protocolo de validação dela é a seção 3.6 ("Protocolo de validação e teste no jogo"), sem linha de base nem retenção.

Não parei, porque as regras do protocolo estão inteiras no item 1 do contexto do pedido. O ADR 0035 usa o texto do pedido como fonte e registra a diferença (Contexto, item 2). Se houver uma versão da monografia com a seção 3.10 fora do repositório, ela precisa entrar no repositório. Assim, o texto e o ADR podem ser conferidos um contra o outro.

## Parte A: o ADR 0035

- **O número:** 0035 estava livre em todas as pastas (a principal vai até 0033, a do 53 e a `develop` até 0034, sem 0033 na `develop`).
- **O commit:** `6dbb3ca0`, às **19h42 de 02/12**, antes da primeira sessão da linha de base. O índice dos ADRs cita o 0035.
- **Os itens 1 a 11 do pedido** estão no ADR sem mudança. Onde o pedido deixava lacuna, a regra está marcada com **(lacuna)**:
  1. **como garantir "sem nenhum retorno":** o app do jogo sai da pasta do jogo e o backend roda sozinho, com `AT_ENGENHEIRO=desligado`. Fechar as janelas não basta, porque o app do jogo roda em segundo plano (`LAZY = NONE`): ele pede as mensagens do rádio, toca a voz e os bipes, desenha a marca e abre a janela do replay nos boxes;
  2. **a prática:** o app do jogo volta antes da primeira prática, a curva de foco é a que o engenheiro escolher, e as chaves do engenheiro ficam como estão na primeira prática;
  3. **o preset:** conferido pelo `race.ini` e pelo `assists.ini`, só lendo, contra a cópia da primeira sessão da linha de base. A câmera, o combustível e o pneu vão pela sua declaração;
  4. **as 10 primeiras voltas que contam,** se houver mais, e as 24 horas contadas entre as gravações;
  5. **o trecho da chegada** fica fora, porque não tem curva;
  6. **a curva instruída** é a que recebeu uma fala ou um bipe tocado no jogo, pelo `.engenheiro.jsonl`;
  7. **o ruído da soma** é o desvio padrão da soma, volta a volta;
  8. **o bootstrap:** semente 55, voltas sorteadas por fase, intervalo de percentis;
  9. **o ganho relativo:** para comparar 1 curva instruída com 13 de controle, o ganho de cada grupo é dividido pela mediana da soma na linha de base. A "familiaridade" é os dois grupos melhorarem com a diferença entre eles contendo o zero;
  10. **menos de duas sessões válidas** na linha de base, ou nenhuma na retenção, dá "não conclusivo". Uma sessão nova só entra por decisão sua antes de ver os números;
  11. **a volta que conta:** a seleção padrão do store v2 (origem `humano` pelo `isAIControlled`, relógio conferido, equipamento atual) e a regra do rádio (completa, sem rodada, sem a volta de saída nem a de entrada nos boxes).

## Parte B: o roteiro das sessões, para você

### 1. Qual app gravar: o backend da pasta principal, sozinho

- **Não o app instalado.** Ele grava em `%APPDATA%\Automobilista Telemetria\data\recordings`, e não nos dados da pasta principal. Trazer a gravação de lá seria copiar uma gravação, e o pedido proíbe isso.
- **O backend da pasta principal grava em `data\recordings` dela,** com a origem de cada quadro (o `isAIControlled`, lido da memória do jogo) e a geometria oficial. É o mesmo caminho das suas sessões de 20/11 a 26/11.
- **Sem a janela e sem o front:** só o backend, para não haver nenhuma tela do app do Windows aberta.
- **O código da pasta principal** é o do pedido 52 (`etapa/engenheiro`), parado antes do jogo. A gravação não depende do que o 52 mudou, e o `metadata.json` de cada sessão guarda o commit do código que gravou.

### 2. A linha de base, hoje (duas sessões)

1. **Encerre a demonstração do 52** (feche a janela dela: isso fecha o backend e o front) e **feche o jogo**. Feche também o app instalado, se estiver aberto. A porta 8000 precisa estar livre.
2. **Tire o app do jogo da pasta do jogo** (ele pergunta a pasta e pede um "s"):

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-telemetry-analyzer\tools\csp_app\remover.ps1
   ```

   - **Por quê:** o app do jogo roda em segundo plano. Com as janelas fechadas, ele ainda toca o rádio, os bipes e a marca no asfalto, e abre o replay nos boxes.
   - **Volta antes da prática,** com o `instalar.ps1`.
3. **Abra só o backend,** num terminal, com o engenheiro desligado. Deixe esse terminal aberto durante as duas sessões:

   ```powershell
   Set-Location C:\Users\Dokas\Desktop\f1-telemetry-analyzer; $env:AT_ENGENHEIRO = 'desligado'; .\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend
   ```

4. **No Content Manager:** a pista original (Interlagos, traçado `gp`, nunca a cópia de teste), o carro `rss_formula_rss_3_v6_2026` e o mesmo preset de sempre (acerto, combustível, pneu, temperatura, aderência fixa e horário). Use a câmera de sempre e as mesmas assistências.
5. **No jogo:**
   - saia dos boxes e dirija a volta de saída;
   - dirija **10 voltas que contam,** em até 25 minutos. Se der, faça uma ou duas a mais: entram as 10 primeiras que contam, na ordem;
   - **nunca o Ctrl+C;**
   - não abra nenhuma janela de app do jogo nem do app do Windows.
6. **Saia do jogo** e me avise: "terminei a linha de base 1". Eu confiro (item 4 abaixo).
7. **Pausa de pelo menos 15 minutos,** fora do jogo. Não abra as telas de análise.
8. **A linha de base 2:** repita os passos 4 a 6, com o mesmo backend aberto.
9. **Depois da linha de base 2,** saia do jogo e feche o terminal do backend (a janela inteira, para não confundir com o Ctrl+C do jogo).

### 3. A prática (depois da confirmação do item 5)

1. **Ponha o app do jogo de volta** (o `instalar.ps1`, com o jogo fechado). Eu confiro a VERSION, só lendo:

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-telemetry-analyzer\tools\csp_app\instalar.ps1
   ```

2. **Abra o backend com o engenheiro ligado,** num terminal novo (sem a variável da linha de base):

   ```powershell
   Set-Location C:\Users\Dokas\Desktop\f1-telemetry-analyzer; .\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend
   ```

   - **O engenheiro** fica como está no `data\radio\engenheiro_config.json`: ligado, nível amador, escopo "uma" (a curva de foco que ele escolher), bloco de 8 voltas. Eu copio as chaves para este relatório antes da primeira prática, e elas não mudam até a última.
   - **O rádio** fica ligado, como no uso normal.
3. **No jogo:** o mesmo preset e a mesma câmera. **Pelo menos 15 voltas que contam,** em até 40 minutos. Ligue a janela "Engenheiro" na barra de apps do jogo. Nunca o Ctrl+C.
4. **Saia do jogo, feche o backend e me avise.** Eu confiro.

### 4. A retenção (pelo menos 24 horas depois do fim da última prática)

- **Igual à linha de base:** o app do jogo fora (`remover.ps1`), o backend com `AT_ENGENHEIRO=desligado`, 10 voltas que contam, até 25 minutos.
- **Entre a prática e a retenção,** não abra as telas de análise.

### 5. O preset: onde conferir

- **Você:** use sempre o mesmo preset do Quick Drive no Content Manager e a mesma câmera.
- **Eu, depois de cada sessão, só lendo:** o `Documents\Assetto Corsa\cfg\race.ini` e o `assists.ini`, contra a cópia da primeira sessão da linha de base (as chaves do ADR 0035, item 3).
- **O que li às 19h40 de hoje** (da sessão da demonstração das 19h38; ainda não é a referência):
  - pista `vhe_interlagos`, traçado `gp`, carro `rss_formula_rss_3_v6_2026`, acerto padrão (`SETUP=` vazio);
  - aderência fixa: `SESSION_START=100`, `RANDOMNESS=0`, `LAP_GAIN=1`, `SESSION_TRANSFER=100`;
  - temperatura do ar 26 °C e da pista 37 °C, `SUN_ANGLE=-16`;
  - assistências: ABS 1 e controle de tração 1. A linha ideal, o câmbio automático, a embreagem automática, o controle de estabilidade, o freio automático e o *blip* estão em 0;
  - consumo de combustível e desgaste dos pneus em 1, dano 100.
- **A câmera, o combustível e o pneu** os arquivos não guardam. Diga no aviso de cada sessão se foram os mesmos.

### 6. A conferência de cada sessão (eu faço quando você avisar)

- **Só lendo:** a gravação nova em `data\recordings` da pasta principal e os dois arquivos do preset.
- **O que eu digo a você:** se gravou, quantas voltas contam, a origem delas e se o preset bate.
- **O que eu não digo:** nenhum tempo de volta nem de trecho, até a análise da Parte C.

### 7. A prática só começa depois da sua confirmação

Ela usa o engenheiro corrigido do pedido 52 (a voz, os nomes das curvas e a instrução com a ação). Antes da primeira prática, preciso da sua confirmação de que **ouviu o engenheiro falar no jogo**, por exemplo na demonstração que está rodando agora.

## A conferência da linha de base 1 (03/12, das 14h11 às 14h25)

- **O aviso:** "terminei a linha de base 1" (03/12, perto das 13h51).
- **O que estava aberto:**
  - o `acs.exe` fechado;
  - o backend da pasta principal sozinho, na porta 8000, sem a janela nem o front;
  - o app do jogo fora da pasta do jogo: a pasta `apps\lua\radio_engenheiro` não existe, conferido só lendo.
- **A gravação:** `2026-12-03_13-30-55_vhe_interlagos`, em `data\recordings` da pasta principal, das 13h30m55 às 13h51m28 (20,5 min).
  - O carro é o `rss_formula_rss_3_v6_2026`.
  - O código que gravou é o `f0b0c00f`, com mudanças locais (o 52).
  - O registro do rádio tem só os resumos que o backend gerou. Sem o app do jogo, nada foi tocado.
- **A leitura:** com o leitor do store v2 (`read_session` e a seleção padrão), pelo código da pasta do 55, só lendo. A pasta da gravação continuou com os mesmos 4 arquivos (o leitor não grava o índice). O script e a tabela volta a volta estão no scratchpad desta sessão, fora do repositório, para você não ver os tempos antes da Parte C.
- **O resultado:**
  - **11 voltas gravadas, todas com origem `humano`** pelo `isAIControlled` (nenhum quadro da IA);
  - **4 voltas contam:** válidas e únicas no store, com o relógio conferido e sem relógio suspeito. Três delas têm resumo no rádio sem rodada. A quarta não tem resumo no registro do rádio, e conta pelo store;
  - **as outras 7 não contam:** a volta de saída, a de entrada, voltas com o carro parado ou fora da pista, e uma volta com relógio suspeito.
- **Pelo ADR 0035, item 4, a sessão não cumpria o tamanho:** são 4 voltas que contam, contra as 10 pedidas. **Pela emenda de 03/12 (abaixo), ela entra.** Das 11 voltas gravadas, 9 são completas (todas menos a de saída e a de entrada nos boxes), e 4 delas são limpas.
- **O preset** (cópia em `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_preset_lb1.json`):
  - pista `vhe_interlagos` `gp`, carro `rss_formula_rss_3_v6_2026`, acerto padrão, aderência fixa (`SESSION_START=100`, `RANDOMNESS=0`), `SUN_ANGLE=-16`;
  - assistências: ABS 1 e controle de tração 1, as outras em 0, iguais às de 02/12;
  - **clima `sol_32_drizzle`** (garoa, do Sol) e **pista a 25 °C**, com o ar a 26 °C. Na sessão da demonstração de 02/12 (19h38), a pista estava a 37 °C.

### As duas decisões que eu pedi

1. **A linha de base 1 fica fora** pelo item 4? Pelo item 11, com menos de duas sessões válidas o veredito é "não conclusivo".
2. **A garoa:** pelo item 3, a referência do preset é a cópia desta primeira sessão. Se a garoa não foi de propósito, a referência precisaria ser a condição de sempre (sem chuva).

### A sua decisão (03/12, 14h16): todas as voltas e a consistência

> "Pode contabilizar […] pode passar a ignorar tudo isso. Considere também todas as voltas. […] o nosso sistema também tem que ajudar o piloto a criar consistência. Então, se em 10 voltas o piloto não conseguiu ter 6 voltas limpas, isso também tem que entrar."

Registrei a decisão no ADR 0035, seção "Emenda de 03/12", antes da próxima sessão:

- **Nenhuma sessão fica fora** pelo tamanho nem pelo preset. As diferenças são registradas como limitação. A linha de base 1 entra.
- **A conta do tempo dos trechos sai duas vezes:**
  - a principal, com todas as voltas completas (com ou sem rodada);
  - a secundária, só com as limpas, que é a conta original.
- **A consistência** é a taxa de voltas limpas sobre as voltas completas. Ela vira uma segunda linha do veredito ("mais consistente", "sem diferença" ou "menos consistente"), com o intervalo de 95% pelo mesmo bootstrap.
- **Uma limitação, registrada no ADR:** a medida da consistência entrou depois de você saber a contagem da linha de base 1 (4 limpas de 11 gravadas), sem nenhum tempo. Além disso, a consistência não tem controle por curva. Por isso, uma melhora nela não separa o engenheiro da familiaridade com a pista.
- **A garoa:** pela emenda, ela não tira a sessão. Para as fases serem comparáveis, as sessões seguintes devem repetir a condição da linha de base 1 (`sol_32_drizzle`, pista a 25 °C). Se forem diferentes, a diferença entra como limitação.

## A sua decisão de 03/12, 14h20: uma linha de base e o desempenho com o engenheiro

Registrada no ADR 0035, seção "Emenda de 03/12, 14h20", antes de qualquer sessão com o engenheiro:

- **A linha de base é a linha de base 1.** A 2 é opcional: só se for feita na mesma tarde, logo antes da prática, sem retorno.
- **Uma pergunta nova: o tempo abaixa com o engenheiro ligado?** É a linha de base contra a prática.
  - **A medida principal** é a mediana do tempo das voltas completas, com ou sem rodada. Ela junta o nível e a consistência.
  - **As medidas de apoio:**
    - a taxa de voltas limpas;
    - a dispersão das voltas limpas;
    - as voltas na faixa: a fração das voltas completas a até 1,500 s da mediana das limpas da fase, que mede "se manter em 1:26 a 1:28";
    - a melhor volta.
- **O aprendizado** continua sendo a pergunta da retenção, pelo menos 24 horas depois da prática.
- **As limitações, registradas no ADR:**
  - as medidas desta emenda entraram depois de você ver a faixa dos seus tempos na linha de base 1 (cerca de 1:30 a 1:31);
  - na prática no mesmo dia, a familiaridade e o cansaço entram junto com o engenheiro.
- **O backend do terminal** foi encerrado às 14h21, a seu pedido (a árvore `21488` e `20552`). A porta 8000 ficou livre. A aba do terminal continua aberta e pode ser fechada.

## O roteiro dos testes de hoje à tarde (03/12)

**Para as três fases:** o mesmo preset da linha de base 1, ou seja, o clima `sol_32_drizzle` (garoa), a pista a 25 °C, a mesma câmera e as mesmas assistências. Nunca o Ctrl+C.

### Bloco A (opcional): a linha de base 2, cerca de 20 minutos

1. **O app do jogo** já está fora da pasta do jogo. Não rode nada.
2. **Abra o backend sem o engenheiro,** num terminal:

   ```powershell
   Set-Location C:\Users\Dokas\Desktop\f1-telemetry-analyzer; $env:AT_ENGENHEIRO = 'desligado'; .\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend
   ```

3. **No jogo:** cerca de 10 voltas.
4. **Saia do jogo** e feche o terminal do backend (a janela inteira).

### Bloco B: a prática com o engenheiro, até 40 minutos

1. **Com o jogo fechado, ponha o app do jogo de volta** (a 0.12.0, com a correção do 52):

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-telemetry-analyzer\tools\csp_app\instalar.ps1
   ```

2. **Abra o backend com o engenheiro,** num terminal novo, sem a variável do bloco A:

   ```powershell
   Set-Location C:\Users\Dokas\Desktop\f1-telemetry-analyzer; .\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend
   ```

   O engenheiro fica como está no `engenheiro_config.json`: ligado, nível amador, escopo "uma" (a curva de foco que ele escolher), bloco de 8 voltas.
3. **No jogo:**
   - ligue a janela "Engenheiro" na barra de apps do jogo e deixe o mouse fora da barra depois;
   - **pelo menos 15 voltas;**
   - siga o que ele disser.
4. **Saia do jogo, feche o terminal do backend e me avise:** "terminei a prática".
5. **Eu confiro e calculo:**
   - a conferência: se gravou, as voltas completas e as limpas, a origem, o preset, e as falas e bipes tocados;
   - **a resposta da pergunta nova:** a linha de base contra a prática, com os intervalos.

### Bloco C: a retenção, amanhã (04/12), pelo menos 24 horas depois do fim da prática

1. **Com o jogo fechado, tire o app do jogo:**

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-telemetry-analyzer\tools\csp_app\remover.ps1
   ```

2. **Abra o backend sem o engenheiro** (o comando do bloco A).
3. **Cerca de 10 voltas,** com o mesmo preset, e me avise. A análise do aprendizado (a Parte C) sai em seguida.

## O que falta

- **A prática** (hoje à tarde) e a **retenção** (04/12), com a conferência de cada sessão.
- **A prática,** depois da sua confirmação do item 7, e a **retenção,** pelo menos 24 horas depois.
- **A Parte C,** depois da retenção (prazo: segunda, 07/12).
- **A Parte D,** que começa com o `acs.exe` fechado e para enquanto você dirige.

## O que foi enviado ao GitHub

Nada ainda. O `git push` é recusado pelo controle de permissões desta sessão. O comando fica aqui para você rodar pelo terminal:

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55 push -u origin etapa/avaliacao-do-aprendizado
```

Antes do envio, conferi os commits da branch: só três arquivos de texto (o pedido, o ADR, o índice) e este relatório. Nada acima de 50 MB, nenhum segredo, nenhuma gravação, nada de `data\` e nenhum `.ai`.
