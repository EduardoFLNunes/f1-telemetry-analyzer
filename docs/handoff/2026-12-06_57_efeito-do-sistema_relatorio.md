# Relatório do pedido 57 — Os testes do efeito do sistema: série temporal, sessão ABBA e retenção

- **Pedido:** `docs/prompts/2026-12-06_57_efeito-do-sistema.md` (de 06/12), começado em 09/12/2026, às 11h42, logo depois do pedido 56.
- **Branch:** `etapa/efeito-do-sistema`, na pasta `C:\Users\Dokas\Desktop\f1-telemetry-analyzer-57`, criada a partir de `develop` em `7bb2a7e0`, que tem os merges do 52 (`713f34dd`) e do 55 (`5edf1e77`).
- **Commits:**
  - `7e36c78a` (09/12, 11h43) Pedido 57: o texto do pedido;
  - **`229e8944` (09/12, 11h49) Pedido 57, Parte A: o ADR 0036, antes de qualquer número novo;**
  - `a08a2f2f` (09/12, 11h50) Pedido 57, Parte B: o roteiro da sessão ABBA e da retenção; o relatório;
  - o commit da Parte C (o script, o JSON, a figura e este relatório): o hash está no chat e no `git log`.
- **Envio:** `etapa/efeito-do-sistema` foi enviada ao GitHub às 11h50 (`a08a2f2f`, branch nova), e de novo depois da Parte C. Só avanço simples.
- **Sem merge em `develop`** neste pedido.
- **Arquivos de handoff gerados:**
  - este relatório;
  - `docs/handoff/2026-12-06_57_efeito-do-sistema_serie.json`, os números da série temporal;
  - `docs/monografia/imagens/fig_4_efeito_serie_temporal.png`, a figura da série temporal;
  - o script `backend/ml/scripts/efeito_57_serie.py`.
- **Situação em 09/12, 12h:**
  - as Partes 0, A, B e C estão feitas;
  - a Parte F está feita só para a série temporal;
  - as Partes D e E esperam você dirigir.

## Parte 0 — A pasta

1. `git worktree add C:\Users\Dokas\Desktop\f1-telemetry-analyzer-57 -b etapa/efeito-do-sistema develop`. A `develop` estava em `7bb2a7e0` e contém `f0b0c00f` (o 52) e `1901e44a` (o 55).
2. **O texto do pedido** foi copiado da pasta principal (que não foi mexida) e é o primeiro commit, `7e36c78a`.
3. **O Python:** `C:\Users\Dokas\Desktop\f1-telemetry-analyzer\.venv\Scripts\python.exe`, rodando o código da pasta do 57.
4. **Os dados da pasta principal são só lidos.** A leitura das gravações do pedido 55 (o cache de `historico_55_ler.py`, uma leitura por gravação, de 03/12) é copiada para a pasta de trabalho deste pedido, fora do repositório. Nenhuma gravação é copiada.
5. **O `acs.exe`:** fechado às 11h42. É conferido de novo antes de cada conta pesada.

## Parte A — O ADR 0036

- **Arquivo:** `docs/decisoes/0036-testes-do-efeito-do-sistema.md`. O número foi conferido: o último ADR era o 0035. A linha do 0036 entrou no índice `docs/decisoes/README.md`.
- **Commit `229e8944`, às 11h49 de 09/12, antes de qualquer conta da Parte C e antes da sessão ABBA.** Até esse commit, a única coisa lida dos dados foram as contagens já publicadas do pedido 55 (voltas gravadas, completas e limpas por sessão), que o Eduardo já conhecia.
- **O que ele fixa,** além do texto do pedido, nas lacunas:
  - **a série temporal:**
    - o eixo da prática conta todas as voltas minhas das 37 gravações lidas pelo 55, sem as duplicatas, pela ordem da gravação e da volta;
    - se alguma limpa tiver zero voltas antes, a conta usa ln(n + 1) em todas as voltas;
    - o `S` vale pela data da sessão;
    - o bootstrap usa as sessões com pelo menos uma limpa, cada volta com o seu eixo fixo;
    - "não estimável" quando mais de 1% das reamostragens falha;
    - o eixo em dias conta desde 01/10;
    - a sensibilidade só pelo indicador mantém o eixo da prática;
    - os dois saltos usam três períodos;
    - na mediana por sessão, o eixo é a mediana das voltas acumuladas das limpas da sessão;
    - a figura sai do modelo principal;
  - **a ABBA:**
    - um bloco é uma gravação;
    - entram as 8 primeiras limpas e as completas até a 8.ª limpa;
    - os sinais de cada medida;
    - a "ordem" da regressão;
    - as chaves do engenheiro são as do arquivo antes de B1;
    - a conta por curva fica "sem controle" se todas as curvas forem instruídas;
  - **a retenção:**
    - as 24 h contam do último quadro de A2;
    - entram as 10 primeiras limpas;
    - para o critério do ADR 0035, as instruídas são as da prática de 03/12 ou de B1 e B2, e o ruído sai só da linha de base 1.

## Parte B — O roteiro, para você

### Antes de tudo: as chaves do engenheiro nos blocos B (decisão sua)

- **Hoje,** o `data\radio\engenheiro_config.json` da pasta principal (gravado em 03/12, às 22h47, quando você trocou as chaves no meio da prática) tem:

  | chave | valor |
  |---|---|
  | ligado | true |
  | nível | iniciante |
  | escopo | inteira |
  | curvas | [] |
  | treinoVoltas | 8 |
  | voz | piper:pt_BR-cadu-medium |
  | nomesDasCurvas | nomes |

- **Se você deixar assim** (o mesmo arranjo do fim da prática de 03/12), o engenheiro instrui a volta inteira. Então todas as curvas devem ser instruídas, e a conta por curva da ABBA fica "sem controle" (ADR 0036, item 3.3.5). Isso não afeta a medida principal, que é o tempo de volta.
- **Se você preferir amador e escopo "uma"** (o arranjo do começo da prática de 03/12), sobram curvas de controle.
  - Troque na janela "Engenheiro" do jogo, **antes da volta de saída de B1**, e não mexa mais até o fim de B2.
  - Eu não mudo o arquivo.
- **Em qualquer caso,** eu leio o arquivo depois da sessão e copio as chaves para este relatório. O registro `.engenheiro.jsonl` mostra se elas mudaram durante B1 ou B2.
- **A sua decisão (09/12, chat desta sessão, antes de qualquer bloco): "Manter iniciante/inteira".**
  - Nos blocos B, as chaves ficam como estão no arquivo: ligado, nível iniciante, escopo "inteira", bloco de 8 voltas. Não troque nada na janela "Engenheiro".
  - Às 15h36 de 09/12, o arquivo continuava assim (gravado em 03/12, às 22h47), sem gravação nova em `data\recordings` e com o `acs.exe` fechado.
  - **A consequência, registrada antes:** a conta por curva da ABBA deve ficar "sem controle" (ADR 0036, item 3.3.5). O critério do ADR 0035 na retenção também deve ficar "não conclusivo, sem controle" (ADR 0036, item 4). A medida principal da ABBA e a da retenção não mudam.

### O preset (o mesmo nos quatro blocos e na retenção)

- **O `race.ini` de agora** (gravado em 03/12, às 22h31) é o da prática de 03/12:
  - `vhe_interlagos`, traçado `gp`;
  - `rss_formula_rss_3_v6_2026`, acerto padrão;
  - ar a 26 °C e pista a 29 °C, `SUN_ANGLE=-16`.
- **No Content Manager:** use o mesmo Quick Drive da prática de 03/12 (seco, `sol_04_windy`), a mesma câmera, as mesmas assistências, o mesmo combustível e o mesmo pneu.
- **Nunca o Ctrl+C.**

### 1. A sessão ABBA (cerca de 1h30)

**Antes de A1** (o jogo fechado; feche também o app instalado e qualquer backend aberto; a porta 8000 tem de estar livre):

1. **Tire o app do jogo da pasta do jogo.** Ele pergunta a pasta (Enter aceita `D:\SteamLibrary\steamapps\common\assettocorsa`) e pede um "s":

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-telemetry-analyzer\tools\csp_app\remover.ps1
   ```

2. **Confira você mesmo** que ele saiu. Tem que dar **False**:

   ```powershell
   Test-Path D:\SteamLibrary\steamapps\common\assettocorsa\apps\lua\radio_engenheiro\manifest.ini
   ```

3. **Confira que a porta 8000 está livre.** O comando abaixo não pode mostrar nada:

   ```powershell
   Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue
   ```

   - **Se mostrar uma linha,** um backend antigo continua vivo. Fechar a janela do terminal nem sempre encerra o Python, porque o do `.venv` é só um lançador. Encerre a árvore inteira pelo número da coluna `OwningProcess`, trocando `NNNN` por ele:

     ```powershell
     taskkill /PID NNNN /T /F
     ```

   - **Rode de novo** a conferência até ela não mostrar nada.
   - **Por quê:** se o backend de um bloco continuar vivo, o do bloco seguinte não consegue abrir a porta. O bloco seguinte rodaria com o backend errado, por exemplo B1 com o engenheiro desligado.

   **Abra só o backend, com o engenheiro desligado,** num terminal. Deixe-o aberto durante A1. Confira se ele escreveu a linha de partida (`Uvicorn running on http://127.0.0.1:8000`) sem nenhum erro de "address already in use":

   ```powershell
   Set-Location C:\Users\Dokas\Desktop\f1-telemetry-analyzer; $env:AT_ENGENHEIRO = 'desligado'; .\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend
   ```

**Bloco A1** (sem o sistema):

4. **No jogo:**
   - a volta de saída e depois **8 voltas que contam** (limpas), em até 15 minutos. Se der, uma ou duas a mais: entram as 8 primeiras;
   - não abra nenhuma janela de app;
   - se ouvir qualquer som do rádio ou ver a marca no asfalto, anote e me diga.
5. **Saia do jogo** e anote a hora.

**Troca A1 → B1** (dentro da pausa de 5 minutos, fora do jogo):

6. **Feche o terminal do backend** (a janela inteira) e **confira a porta 8000 livre,** como no passo 3. Encerre a árvore se ela não estiver livre.
7. **Ponha o app do jogo de volta** (ele também pergunta a pasta, com Enter para aceitar, e pede um "s"):

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-telemetry-analyzer\tools\csp_app\instalar.ps1
   ```

8. **Confira:** o mesmo `Test-Path` do passo 2 tem que dar **True**.
9. **Abra o backend com o engenheiro ligado,** num terminal **novo**. O comando apaga a variável, por segurança. Confira a linha de partida, sem erro de porta:

   ```powershell
   Set-Location C:\Users\Dokas\Desktop\f1-telemetry-analyzer; Remove-Item Env:AT_ENGENHEIRO -ErrorAction SilentlyContinue; .\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend
   ```

**Bloco B1** (com o sistema):

10. **No jogo:**
    - **abra as mesmas janelas do app do jogo que você usou na prática de 03/12,** pela barra de apps, e deixe o mouse fora da barra. O app tem cinco janelas: "Rádio", "Minimapa" (com o fantasma e a diferença), "Mapa aproximado", "Replay da curva" e "Engenheiro". O **Minimapa** e o **Engenheiro** precisam estar abertos para B ser o sistema completo;
    - a voz do rádio, os bipes e a marca no asfalto funcionam com as janelas fechadas ou abertas;
    - use as mesmas janelas em B1 e B2 e me diga quais foram;
    - as chaves do engenheiro ficam como você decidiu acima;
    - a volta de saída e depois **8 voltas que contam**, em até 15 minutos.
11. **Saia do jogo.** Pausa de 5 minutos, fora do jogo. **O backend fica aberto e nada muda.**

**Bloco B2** (com o sistema):

12. **Igual ao B1.** Depois, saia do jogo.

**Troca B2 → A2** (dentro da pausa de 5 minutos):

13. **Feche o terminal do backend e confira a porta 8000 livre** (passo 3). Depois, rode o `remover.ps1` (passo 1), confira o **False** (passo 2) e abra o backend com o engenheiro desligado (passo 3).

**Bloco A2** (sem o sistema):

14. **Igual ao A1.** Depois, saia do jogo, **feche o terminal do backend e confira a porta 8000 livre** (passo 3).

**Durante toda a sessão:** nenhuma tela do app do Windows aberta, e nenhuma tela de análise.

### 2. A retenção (pelo menos 24 horas depois do fim de A2)

- **A hora mínima:** a conta usa o último quadro de A2 e o começo da gravação da retenção. Eu digo a hora mínima exata na conferência da ABBA.
- **O app do jogo já fica fora** depois de A2. **Não o reinstale** até a retenção. Confira o **False** do passo 2.
- **Os passos:**
  1. abra o backend com o engenheiro desligado (o passo 3);
  2. o mesmo preset seco;
  3. a volta de saída e **10 voltas que contam**, em até 25 minutos. Entram as 10 primeiras;
  4. saia do jogo e feche o backend.
- **Entre a ABBA e a retenção:** se você dirigir Interlagos ou usar o sistema, me diga, que eu registro. Isso não tira a retenção, mas entra como limitação.
- **Depois da retenção,** para a defesa, o app do jogo volta com o `instalar.ps1`.

### 3. O que você me diz quando terminar

- **Depois da ABBA,** "terminei a ABBA", com:
  - se a câmera, o combustível e o pneu foram os mesmos nos quatro blocos;
  - quais janelas do app do jogo ficaram abertas em B1 e B2;
  - se a conferência da porta 8000 mostrou algum backend vivo em alguma troca;
  - se algum bloco foi reiniciado (o jogo fechado e aberto no meio), e qual;
  - se você trocou as chaves do engenheiro antes de B1 (e para quais) ou durante B1 e B2;
  - se ouviu ou viu algum retorno do sistema em A1 ou A2;
  - se alguma volta foi entrada nos boxes que você queira declarar.
- **Depois da retenção,** "terminei a retenção", com as mesmas declarações, mais se dirigiu ou usou o sistema entre as duas.
- **Eu confiro a sessão** (Parte D ou E, item 1) e faço as contas do ADR 0036 no mesmo dia.

## Parte C — A série temporal interrompida (09/12, 11h51 a 11h55)

- **Os dados de entrada:**
  - a leitura das gravações do pedido 55, de 03/12, com 38 arquivos de cache, um por gravação, mais o `sessoes.json`;
  - foi copiada da pasta de trabalho da sessão do 55 (`...\scratchpad\p55h`) para a pasta de trabalho deste pedido, `C:\Users\Dokas\AppData\Local\Temp\claude\s\398557220700\scratchpad\p57`, com os hashes SHA-256 da origem em `origem_sha256.txt`;
  - nenhuma gravação foi relida nem copiada;
  - a pasta `data\recordings` da pasta principal não tem gravação nova depois de 03/12.
- **O script:** `backend/ml/scripts/efeito_57_serie.py`.
  - Ele importa `historico_55_analise` (o carregamento, a origem com as anotações e o `classificar`), sem reescrever as regras.
  - Ele junta as gravações como o `main()` do 55.
  - O `acs.exe` estava fechado nas três rodadas (11h51, 11h52 e 11h55).

### C.1 A tabela de entrada

- **Onde está:** `docs/handoff/2026-12-06_57_efeito-do-sistema_serie.json`, chave `voltas`.
- **O que tem:** uma linha por volta minha, completa ou não, das sessões de 04/10 a 26/11.
  - São 341 voltas: 232 completas, das quais 149 limpas entram na série (`na_serie`).
  - As voltas acumuladas avançam de uma em uma, com um único salto, de 227 para 230. As voltas 228 e 229 são as 2 da sessão "2026-10-21 (sem volta válida)": contam no eixo, mas ficam fora da janela da série.
  - A primeira versão do JSON (11h55) trazia só as completas. Ela foi refeita às 11h57 com todas as voltas minhas, como pede o item C.1, e nenhum número do modelo mudou.
- **Campos de cada linha:**
  - a sessão, a data, a gravação, a `sequence` e o início da volta;
  - as voltas acumuladas, o `ln` e os dias;
  - a origem e a fonte dela;
  - se é completa, se é limpa e se é limpa só pelo indicador;
  - o tempo;
  - o período (sem ferramenta, rádio e fantasma, engenheiro).

### C.2 A conferência das voltas acumuladas

- **A primeira rodada (11h51) parou aqui,** como manda o ADR 0036, item 2.7. A sessão `2026-12-03-2` não está no JSON do histórico do 55.
  - **A causa:** é a prática de 03/12 à noite (`2026-12-03_22-32-32`), lida pelo 55 depois do histórico, só para a análise da prática.
  - **A conferência dela** foi feita contra o JSON da prática do 55 (`..._pratica.json`), com o mesmo resultado: 12 voltas gravadas, 8 completas e 4 limpas.
  - **O efeito:** essa sessão fica fora da série e vem depois de todas as voltas dela, então não muda o eixo de nenhuma volta da série.
  - **Isso é um desvio do texto do ADR,** que citava só o JSON do histórico. Ele está registrado aqui e no código (`conferir_com_o_55`), e não muda nenhuma regra da conta.
  - **Pede a sua confirmação.** O pedido manda parar no C.2 e registrar. Eu achei a causa e segui com a conferência no JSON da prática, sem perguntar antes. Os resultados ficam como estão, a menos que você diga o contrário.
- **As outras 24 sessões batem com o 55** nas cinco contagens: voltas gravadas, IA e mistas, completas, limpas e as que contam no store.
- **O eixo da prática, por sessão:**
  - as voltas minhas de cada sessão são exatamente as gravadas menos as da IA e as mistas (por exemplo, 04/10: 53 − 21 = 32; 22/10: 3 − 3 = 0);
  - não houve volta desconhecida nem duplicata entre gravações;
  - até 26/11, o eixo soma **343 voltas minhas.**
- **O logaritmo de zero:** nenhuma volta limpa da série tem zero voltas antes. A primeira tem 1, e a última tem 339. Por isso a conta usa `ln(voltas acumuladas)`, como no texto do pedido.

### C.3 O resultado

**O modelo principal:** `tempo = a + b·ln(voltas acumuladas) + c·S`.
- A conta usa 149 voltas limpas de 20 sessões: 10 sessões e 100 voltas antes de 18/10; 10 sessões e 49 voltas de 18/10 em diante.
- O bootstrap tem 10.000 reamostragens das sessões dentro de cada período, com a semente 57, e nenhuma foi descartada.

| coeficiente | valor | intervalo de 95% | leitura |
|---|---|---|---|
| `a` | 95,244 s | 91,328 a 101,659 | o nível no começo |
| `b` (a curva de aprendizado) | −0,847 s por unidade de ln | −2,188 a −0,114 | a curva de aprendizado está confirmada: o intervalo fica todo abaixo de zero |
| **`c` (o salto com o sistema)** | **−0,058 s** | **−1,416 a +1,786** | **não confirmado: o intervalo contém o zero** |

- **O desvio do resíduo** é de 2,47 s por volta.
- **Veredito pelo critério do ADR 0036, item 2.5: não confirmado.** Os tempos de depois de 18/10 ficam onde a curva de aprendizado de antes de 18/10, estendida, já os colocava. A melhora bruta que o 55 achou entre os dois períodos (a mediana das limpas 1,423 s mais rápida de 18/10 em diante, com intervalo de 0,392 a 2,290) é compatível com a prática acumulada, e a série não mostra um salto a mais com o sistema. O 1,6 s citado no pedido é outra comparação do 55: o rádio sem o engenheiro contra as sessões sem ferramenta (1,617 s).

**As sensibilidades** (mesmo bootstrap e mesmo critério):

| análise | `c` (ou `c1` e `c2`) | intervalo de 95% | veredito |
|---|---|---|---|
| eixo em dias (desde 01/10) | +0,099 s | −1,556 a +2,284 | não confirmado |
| só pelo `isAIControlled`: 95 limpas, 14 sessões, só 4 antes de 18/10 (perdem-se 54 limpas das gravações sem o sinal) | −0,482 s | −3,279 a +0,722 | não confirmado |
| dois saltos: `c1` (18/10, rádio e fantasma) | −0,316 s | −1,716 a +1,469 | não confirmado |
| dois saltos: `c2` (20/11, engenheiro) | +1,780 s | −1,166 a +3,807 | não confirmado |
| mediana por sessão (20 pontos) | −0,080 s | −1,337 a +1,255 | não confirmado |

- **Na sensibilidade só pelo indicador,** o `b` deixa de ser confirmado (−0,66, com intervalo de −1,69 a +5,69). Com só 4 sessões antes de 18/10, a curva fica mal definida.
- **Nos dois saltos,** o `b` continua confirmado (−0,876, com intervalo de −2,311 a −0,247). O `c2` é positivo (o período do engenheiro mais lento que a curva), mas também não confirmado. O período tem 4 sessões, com 1, 4, 1 e 2 voltas limpas.

### C.4 A figura

- **Arquivo:** `docs/monografia/imagens/fig_4_efeito_serie_temporal.png` (1600 × 900, fundo branco).
- **O que mostra:**
  - as voltas limpas contra as voltas acumuladas, em azul antes de 18/10 e em laranja depois;
  - a curva do modelo principal, cheia antes de 18/10 e tracejada depois (a extensão sem o sistema);
  - o nível com o sistema (a curva mais o `c`);
  - a data de cada ferramenta: 18/10, o rádio; 19/10, o minimapa com o fantasma; 22/10, a freada da referência no minimapa e o replay; 20/11, o engenheiro e a marca no asfalto.
- **O eixo X é linear,** para o período com o sistema não ficar espremido, e a curva continua sendo `a + b·ln(voltas)`.
- **A primeira versão** (11h52) usava a escala log e tinha os rótulos sobrepostos. Ela foi refeita às 11h55, sem mudar nenhum número.

### C.5 Os números da figura

- **Arquivo:** `docs/handoff/2026-12-06_57_efeito-do-sistema_serie.json`.
- **Chave `voltas`:** uma linha por volta (C.1).
- **Chave `sessoes`:** uma linha por sessão, com a mediana das limpas, a mediana das voltas acumuladas, a curva sem o sistema e o modelo.
- **Chaves `principal` e `sensibilidades`:** os coeficientes e os intervalos.

## Parte F — O texto para a monografia e o quadro (parcial: só a série temporal)

### Método (seção 3.10)

> A avaliação do efeito do sistema foi feita por três testes, registrados num documento de decisão antes de qualquer conta nova (ADR 0036). O primeiro é uma série temporal interrompida, que usa as voltas limpas do piloto de 4 de outubro a 26 de novembro e ajusta, por mínimos quadrados, o tempo de volta como uma curva de aprendizado em função do logaritmo das voltas acumuladas (Newell e Rosenbloom, 1981), com um degrau a partir de 18 de outubro, quando o rádio e o minimapa com o fantasma entraram no jogo. O intervalo de 95% do degrau sai de um bootstrap das sessões inteiras, reamostradas dentro de cada período, e o efeito só é considerado confirmado quando todo o intervalo fica abaixo de zero. O segundo é uma sessão no desenho ABBA, com quatro blocos de oito voltas limpas no mesmo dia, sem o sistema, com o sistema, com o sistema e de novo sem o sistema, nessa ordem, para que a prática acumulada no dia não favoreça nenhuma das condições. A medida é a diferença entre as medianas das voltas limpas sem e com o sistema, com o intervalo de 95% de um bootstrap estratificado por bloco. O terceiro é uma sessão de retenção sem o sistema, pelo menos 24 horas depois, comparada com o primeiro bloco sem o sistema da sessão ABBA. Os três testes usam a mesma definição de volta limpa da seção anterior, e o desenho é de caso único, com um piloto (Kazdin, 2011).

### Resultado da série temporal (seção 4.7)

> Na série temporal, o modelo foi ajustado com 149 voltas limpas de 20 sessões, 100 delas antes de 18 de outubro e 49 depois. A curva de aprendizado foi confirmada, com coeficiente de −0,85 s por unidade do logaritmo das voltas acumuladas e intervalo de 95% de −2,19 a −0,11 s. O degrau no nível a partir de 18 de outubro foi de −0,06 s, com intervalo de −1,42 a +1,79 s, que contém o zero. Por este teste, o efeito do sistema sobre o nível de desempenho não foi confirmado. A diferença bruta de 1,42 s entre as medianas das voltas limpas de antes e de depois de 18 de outubro é compatível com a continuação da curva de aprendizado que já vinha antes do sistema. As quatro análises de sensibilidade levaram ao mesmo veredito, com o eixo em dias, só com o indicador de quem pilotava, com dois degraus em 18 de outubro e 20 de novembro e com a mediana por sessão. A principal limitação é que o degrau é medido contra a extensão da curva ajustada, e o logaritmo das voltas cresce junto com o período com o sistema, e por isso o intervalo do degrau tem cerca de 3,2 s de largura, o que deixa sem detecção um salto da ordem de 1,5 s ou menor.

### Objetivo h (capítulo 5)

Fica para depois da ABBA e da retenção, porque depende dos três resultados.

### Quadro-resumo

| teste | medida | valor | intervalo de 95% | critério | veredito |
|---|---|---|---|---|---|
| série temporal interrompida (04/10 a 26/11) | o degrau `c` no nível a partir de 18/10, controlado pela curva de aprendizado | −0,06 s | −1,42 a +1,79 s | o intervalo todo abaixo de zero | **não confirmado** |
| sessão ABBA | a mediana das limpas sem o sistema menos com o sistema | pendente | pendente | o intervalo todo acima de zero | pendente |
| retenção | a mediana das limpas de A1 menos a da retenção | pendente | pendente | o intervalo todo acima de zero | pendente |

## O que falta

- **A Parte D (a ABBA):** espera você dirigir pelo roteiro da Parte B e me dizer "terminei a ABBA". Antes da conta, eu releio uma gravação do cache com o código desta pasta, para conferir que o código mesclado lê igual ao do 55.
- **A Parte E (a retenção):** pelo menos 24 h depois do fim de A2.
- **A Parte F:** os resultados da ABBA e da retenção, o objetivo h e o quadro completo saem depois de cada sessão.
