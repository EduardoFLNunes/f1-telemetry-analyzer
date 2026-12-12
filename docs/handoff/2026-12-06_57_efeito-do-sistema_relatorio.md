# Relatório do pedido 57 — Os testes do efeito do sistema: série temporal, sessão ABBA e retenção

- **Pedido:** `docs/prompts/2026-12-06_57_efeito-do-sistema.md` (de 06/12), começado em 09/12/2026, às 11h42, logo depois do pedido 56.
- **Branch:** `etapa/efeito-do-sistema`, na pasta `C:\Users\Dokas\Desktop\f1-telemetry-analyzer-57`, criada a partir de `develop` em `7bb2a7e0`, que tem os merges do 52 (`713f34dd`) e do 55 (`5edf1e77`).
- **Commits:**
  - `7e36c78a` (09/12, 11h43) Pedido 57: o texto do pedido;
  - **`229e8944` (09/12, 11h49) Pedido 57, Parte A: o ADR 0036, antes de qualquer número novo;**
  - `a08a2f2f` (09/12, 11h50) Pedido 57, Parte B: o roteiro da sessão ABBA e da retenção; o relatório;
  - `a4bab36b` (09/12, 11h55) Pedido 57, Parte C: a série temporal interrompida; o script, o JSON, a figura e o relatório;
  - `dd86bb06` e `ffa5fd6e` (09/12, 11h58) o roteiro com a porta 8000 e o JSON da série com todas as voltas minhas (nenhum número muda);
  - `14c7f1fe` (09/12, 15h37) a sua decisão sobre as chaves do engenheiro nos blocos B;
  - **`27a67c1e` (10/12, 19h52) Pedido 57, Parte D: a conferência da sessão ABBA e o tratamento do A2 não gravado, antes de qualquer conta;**
  - `4fb6693a` e `ed418e44` (10/12, 20h06 e 20h08) as primeiras contas da ABBA, sem o A2, depois substituídas;
  - `53e61b89` e `1047102d` (10/12, 20h11) o desvio do novo A2, registrado antes das contas com ele;
  - **`2ee782af` (10/12, 20h27) a conferência do novo A2, antes das contas com os quatro blocos;**
  - `7b0844ce` (10/12, 20h29) as contas da ABBA com os quatro blocos;
  - `f7ff5fdf`, `7c626942`, `ce5b0935` e `31b298f6` (10/12, 20h31 a 20h36) os ajustes da revisão e as respostas da coordenação e do Eduardo;
  - **`38ee2623` (11/12, 21h36) Pedido 57, Parte E: a conferência da retenção, antes das contas;**
  - `ea2b551b` (11/12, 21h38) as contas da Parte E e a Parte F completa;
  - `b741695e` e `aeb65b38` (11/12, 21h41) a redação do objetivo h e as declarações da retenção;
  - `29f9697a` (11/12, 21h49) a ida aos boxes na volta 8 (item E.4);
  - `3d7bb715` (11/12, 21h51) as voltas de compensação e o pytest;
  - `6cbc38d0` (11/12, 22h00) a conta da prática do pedido 55 corrigida;
  - o commit do histórico do pedido 55 corrigido: o hash está no chat e no `git log`.
- **Envio:** `etapa/efeito-do-sistema` foi enviada ao GitHub às 11h50 de 09/12 (`a08a2f2f`, branch nova) e de novo depois de cada parte, até `1047102d` (10/12, 20h11). Sempre por avanço simples.
  - **Quem pediu:** os envios seguiram o texto do pedido 57, item "Envio ao GitHub" ("só da branch `etapa/efeito-do-sistema`, por avanço simples"). Nenhum desses envios teve um pedido seu no chat.
  - **A partir de 20h26 de 10/12,** a coordenação avisou que entende que o pedido 57 não aprova envio ao remoto. Às 20h32, ela reconheceu a linha do pedido e pediu que os commits continuem só na pasta local até o seu pedido. Por isso, os commits a partir de `2ee782af` ficam só na pasta local até você pedir. O comando está em "O que falta".
- **Sem merge em `develop`** neste pedido.
- **Arquivos de handoff gerados:**
  - este relatório;
  - `docs/handoff/2026-12-06_57_efeito-do-sistema_serie.json`, os números da série temporal;
  - `docs/monografia/imagens/fig_4_efeito_serie_temporal.png`, a figura da série temporal;
  - o script `backend/ml/scripts/efeito_57_serie.py`;
  - `docs/handoff/2026-12-06_57_efeito-do-sistema_abba.json`, os números da ABBA, com uma linha por volta;
  - `docs/monografia/imagens/fig_4_efeito_abba.png`, a figura da ABBA;
  - o script `backend/ml/scripts/efeito_57_abba.py`;
  - `docs/handoff/2026-12-06_57_efeito-do-sistema_retencao.json`, os números da retenção;
  - `docs/monografia/imagens/fig_4_efeito_retencao.png`, a figura da retenção;
  - o script `backend/ml/scripts/efeito_57_retencao.py`;
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_pratica_sem_boxes.json`, a conta do pedido 55 corrigida;
  - `docs/monografia/imagens/fig_4_pratica_sem_e_com_o_sistema_sem_boxes.png` e `docs/monografia/imagens/fig_4_pratica_por_curva_sem_boxes.png`, as figuras do pedido 55 corrigidas;
  - `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_voltas_com_box.json`, `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_historico_sem_boxes.json` e `docs/monografia/imagens/fig_4_historico_consistencia_sem_boxes.png`, o histórico do pedido 55 corrigido.
- **Situação em 11/12, às 22h05: as Partes 0, A, B, C, D, E e F estão feitas.**
  - **Série temporal:** o salto com o sistema **não foi confirmado** (−0,06 s, de −1,42 a +1,79).
  - **ABBA:** o ganho com o sistema ligado **foi confirmado** pelo critério (+2,36 s, de +0,78 a +2,71), com os desvios dos itens D.1, D.4 e D.5.
  - **Retenção:** a permanência do ganho sem o sistema **não foi confirmada** (+1,70 s, de −0,50 a +5,27). O critério do ADR 0035 deu "familiaridade" (item E.3). A ida aos boxes na volta 8, declarada às 21h46, foi corrigida e não mudou nenhum veredito (item E.4).
  - Faltam as suas declarações da ABBA e, se você pedir, o envio.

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
  - **(substituído em 10/12: a hora mínima é 11/12, às 20h26.)** O último quadro da gravação do novo A2 (`2026-12-10_20-06-03`) foi às 20h25:18 de 10/12 (item D.5). Os textos anteriores ficam abaixo, como registro.
  - (20h15 de 10/12) A hora mínima passa a ser 24 h depois do último quadro da gravação do novo A2 (item D.4).
  - **(acrescentado em 10/12, na Parte D) A hora mínima é 11/12, às 19h41.** O A2 não foi gravado (Parte D, item D.1), então não há último quadro. Uso o fim mais tardio que existe: o fim da rodada do jogo do A2, às 19h40:14 de 10/12 (o `log.txt` e o `race_out.json` do jogo). O último quadro de B2 é anterior, às 19h22:46.
- **(acrescentado em 10/12) Confira que está gravando.** Depois da volta de saída, antes das voltas que contam, confira se apareceu uma pasta nova em `C:\Users\Dokas\Desktop\f1-telemetry-analyzer\data\recordings`, com a data e a hora da retenção. Se não aparecer, pare e me chame. Foi essa a falha do A2.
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

## Parte D — A sessão ABBA (10/12)

- **A sessão foi em 10/12, entre 18h13 e 19h40.** O aviso "terminei a ABBA" chegou pela sessão de coordenação às 19h40 de 10/12.
- **A conferência e o tratamento do A2 ausente** (itens D.1 e D.2) foram escritos e commitados **antes de qualquer conta** da ABBA. Até esse commit, eu tinha visto só a classificação das voltas (os tempos volta a volta, as limpas e as completas). Não tinha calculado nenhuma mediana, diferença ou intervalo.
- Todas as horas são locais (as dos nomes das gravações).

### D.1 A conferência da sessão (ADR 0036, item 3.5)

**Os blocos e a ordem**

| bloco | gravação | do primeiro ao último quadro | voltas gravadas | completas | limpas | registro do engenheiro |
|---|---|---|---|---|---|---|
| A1 | `2026-12-10_18-13-16_vhe_interlagos` | 18h13:14 a 18h26:56 (13,7 min) | 9 | 7 | 7 | não existe |
| B1 | `2026-12-10_18-30-00_vhe_interlagos` | 18h29:59 a 18h56:55 (26,9 min) | 13 | 10 | 5 | existe |
| B2 | `2026-12-10_19-07-20_vhe_interlagos` | 19h07:19 a 19h22:46 (15,4 min) | 10 | 8 | 6 | existe |
| A2 | **nenhuma** | o jogo rodou de 19h23:54 a 19h40:14 | — | — | — | — |

- **O A2 não foi gravado.**
  - O jogo foi aberto de novo depois de B2: o `race.ini` e o `assists.ini` foram gravados às 19h23:54, e o `log.txt` e o `race_out.json` às 19h40:14.
  - Nesse intervalo, nenhuma pasta `data\recordings` ganhou gravação: nem a principal, nem a das outras pastas do repositório, nem a do app instalado. Nada dentro de `data\` mudou depois de 19h23.
  - O `race_out.json` é o registro do próprio jogo dessa rodada: 9 voltas (a volta 0 é a de saída). O jogo marca 5 como válidas: 1:28,344, 1:27,792, 1:27,423, 1:28,085 e 1:30,177. As voltas 3, 5 e 6 têm corte.
  - Esse arquivo fica só registrado aqui. Ele não tem o `isAIControlled`, as perdas por curva nem a conferência da rodada e do relógio. Por isso, ele não entra em nenhuma medida (ADR 0036, item 1: um bloco que falha "fica como veio" e "não é trocado por outro escolhido depois").
  - Perguntei à coordenação se o backend estava aberto no A2, em que pasta e com que comando. **Se aparecer uma gravação do A2, refaço as contas.**
- **Os outros desvios do item 3.1:**
  - **Nenhum bloco chegou a 8 limpas:** A1 teve 7, B1 5 e B2 6. Cada bloco entra como veio, com todas as suas voltas completas: A1 7, B1 10 e B2 8.
  - **O tempo de pista:**
    - B1 ficou com 26,9 min, acima dos 15. Ele inclui uma parada nos boxes: o carro parou na pista perto de 18h40:49, foi para os boxes às 18h41:19 e saiu às 18h44:27.
    - B2 ficou com 15,4 min, pouco acima.
  - **As pausas entre os blocos:**
    - A1→B1: cerca de 3 min (18h26:56 a 18h29:59);
    - B1→B2: cerca de 10 min (18h56:55 a 19h07:19);
    - B2→A2: cerca de 1 min (19h22:46 a 19h23:54, a abertura do jogo).
    - Duas ficam abaixo dos 5 min do item 3.1.
  - **B1 e B2 foram gravados pelo mesmo backend.** A gravação de B1 foi fechada às 19h07:20, e a de B2 começou no mesmo segundo. As de A1 e B2 não têm a hora de fim no `metadata.json`, o que acontece quando o backend é fechado com o terminal.
  - **As 13 voltas gravadas em B1 batem com as 13 que o Eduardo declarou.**
  - **A volta de B1 depois da parada:**
    - a `sequence` 5 contém a ida aos boxes e a saída, e já fica fora (boxes);
    - a `sequence` 6 (1:28,203, limpa) começa às 18h46:02, já em volta lançada, e conta.

**O preset**

- Os arquivos do jogo são sobrescritos a cada abertura. Só sobraram o `race.ini` e o `assists.ini` da abertura das 19h23:54, a do A2, que não tem gravação.
- **O `race.ini` dessa abertura:**
  - `vhe_interlagos`, traçado `gp`, `rss_formula_rss_3_v6_2026`, acerto padrão;
  - `WEATHER.NAME=4_mid_clear`, `AMBIENT=26`, `ROAD=37`, `SUN_ANGLE=-16`.
- **A diferença registrada:**
  - a prática de 03/12 foi com `sol_04_windy` e `ROAD=29` (relatório da prática do pedido 55);
  - o ADR 0036 e o roteiro pediam esse preset.
  - Registro a diferença sem explicar.
- **O `assists.ini` dessa abertura:** ABS 1, controle de tração 1, as outras ajudas desligadas, dano 100, consumo e desgaste 1.
- **A telemetria de cada bloco** (o ar e a pista, uma amostra a cada 300 quadros):
  - nas três gravações, o ar ficou em 30,0 °C e a pista em 44,4 °C, na mediana;
  - na prática de 03/12, foram 29,7 °C e 44,4 °C;
  - na linha de base 1 de 03/12, com garoa, foram 19,0 °C e 24,6 °C.
  - Pela telemetria, os três blocos gravados tiveram as mesmas temperaturas da prática de 03/12.
- **(acrescentado às 20h15) Os resumos do Content Manager de cada sessão** (`AppData\Local\AcTools Content Manager\Progress\Sessions`, gravados no fim de cada sessão) mostram que **o clima mudou a cada bloco:**

  | sessão | resumo | clima | pista | ar |
  |---|---|---|---|---|
  | A1 | `261210-182706` | `sol_11_mist` | 24 °C | 26 °C |
  | B1 | `261210-185702` | `2_light_fog` | 21 °C | 26 °C |
  | B2 | `261210-192251` | `3_clear` | 37 °C | 26 °C |
  | A2 perdido | `261210-194018` | `4_mid_clear` | 37 °C | 26 °C |

  - Todos trazem `__CM_WEATHER_CONTROLLER=pureCtrl` e `__CM_WEATHER_TYPE=15`.
  - Não há resumo do Content Manager da prática de 03/12 à noite. O `sol_04_windy` com 29 °C vem do `race.ini` lido pelo pedido 55.
  - **Isso é um desvio do item 3.1 (o mesmo preset nos quatro blocos).** A telemetria (o ar a 30,0 °C, a pista a 44,4 °C, a aderência da superfície 1,0, nas três gravações) não acompanha esses valores. Registro as duas coisas sem explicar a diferença.

**As chaves do engenheiro**

- O `data\radio\engenheiro_config.json` continua o de 03/12, às 22h47: ligado, iniciante, escopo "inteira", 8 voltas, voz `piper:pt_BR-cadu-medium`.
- Nos registros de B1 e B2, não há nenhuma entrada `config`, e todos os planos são iniciante/"inteira". **As chaves não mudaram.**

**O sistema desligado em A e ligado em B**

- **O registro do engenheiro** (`.engenheiro.jsonl`):
  - não existe em A1;
  - existe em B1, com 146 entradas (57 lembretes, 46 com voz) e B2 com 129 (41 lembretes, 37 com voz).
- **O registro do rádio** (`.jsonl`):
  - **existe em A1,** com 13 entradas: 7 resumos, 4 do coach e 2 análises, nenhuma do engenheiro;
  - a linha de base 1 de 03/12, também sem retorno, tem o mesmo tipo de registro: 10 entradas, 7 resumos e 3 do coach;
  - o registro mostra que o backend produziu as entradas, não que alguma tocou no jogo;
  - B1 tem 21 entradas (8 do engenheiro), e B2 tem 23 (16 do engenheiro).
- **O app do jogo:**
  - na abertura do A2, o `log.txt` do jogo não cita `radio_engenheiro` nenhuma vez, e a pasta `apps\lua` não tem o app, como o roteiro pede;
  - para A1, os arquivos do jogo já foram sobrescritos;
  - a declaração do Eduardo sobre o app ainda não chegou.

**As curvas instruídas** (a regra do pedido 55, `instruidas_pelo_registro`, nos registros de B1 e B2)

- **9 das 14 curvas foram instruídas:**
  - com fala: C01, C04, C06, C12 e C14;
  - só com bipe planejado: C02, C07, C08 e C10.
- **5 curvas ficaram sem nenhuma fala ou bipe:** C03, C05, C09, C11 e C13.
- **Há controle.** A previsão que fiz na Parte B e no ADR 0036, item 5 ("com o escopo inteira, a conta por curva fica sem controle"), estava errada. Pela regra do ADR, a comparação do item 3.3.5 é feita.

**O que o Eduardo declarou** (repassado pela coordenação às 19h40 de 10/12)

- Fez 13 voltas em B1 e não sabe quantas contaram.
- Toda instrução de frenagem do rádio era "freie forte". Toda vez que freou forte, o carro rodou: na Ferradura (C06), quando o rádio pedia para frear depois da placa de 50, e na Junção (C12).
- Quase desligou o engenheiro, que estava atrapalhando nesses dois pontos.
- O engenheiro ajudou muito no S do Senna (C01).
- O engenheiro não explicou por que ele rodou.
- **(19h42) A câmera, o combustível e o pneu:** "Sim, os mesmos" nos quatro blocos.
- **(19h50) Sobre o A2:** "não rodei o backend". O A2 das 19h23 não foi gravado.
- **Ainda não vieram:**
  - as janelas abertas em B1 e B2;
  - a porta 8000 nas trocas;
  - o bloco reiniciado;
  - o retorno em A1 ou A2;
  - a entrada nos boxes.
- **A curva de maior perda nas voltas com rodada** (só descrição, não é medida):
  - em B1: C12 (Junção) duas vezes, C07, C10 duas vezes (uma delas na volta dos boxes) e C05;
  - em B2: C06 (Ferradura) e C05;
  - em A1: nenhuma rodada nas voltas completas.

### D.2 Como o A2 ausente entra nas contas (decidido antes das contas)

- **A regra:** o ADR 0036, item 1, aplicado ao pé da letra. O A2 fica registrado como não gravado. As contas usam o que existe: **"sem o sistema" é só A1, e "com o sistema" é B1 mais B2.** O bootstrap continua estratificado por bloco (A1, B1, B2), com 10.000 reamostragens, a semente 57 e os percentis.
- **O que se perde:** o desenho ABBA existe para equilibrar a prática do dia (item 3.4).
  - Sem A2, todas as voltas sem o sistema são as primeiras do dia, e todas as com o sistema vêm depois.
  - A prática do próprio dia favorece B.
  - **Por isso, qualquer que seja o intervalo, a diferença não pode ser lida como o efeito do sistema.** O critério do item 3.2 é calculado e relatado, mas o veredito fica **"não interpretável (ABBA incompleta, sem A2)"**.
  - O objetivo h não diz "confirmado" com base nesta conta.
- **As medidas secundárias:**
  - todas as completas e a taxa de limpas: calculadas como no item 3.3, com a mesma ressalva;
  - os pares vizinhos: só A1 − B1; A2 − B2 fica **"não calculável"**;
  - a regressão: `d` e `e` são calculados e relatados com o aviso.
    - Sem A2, B e "ordem" quase coincidem: as limpas de A1 têm ordem de 1 a 7, e as de B, de 12 a 30.
    - O `d` só se separa do `e` pela variação dentro dos blocos.
  - por curva: as instruídas (9) contra o controle (5), A1 contra B1 mais B2, com a mesma ressalva.
- **A retenção não depende do A2:** a medida principal é A1 contra a retenção.
- **(fixado em 10/12, antes da retenção) As curvas do critério do ADR 0035 na retenção** (ADR 0036, item 4):
  - as instruídas são as da prática de 03/12 (`2026-12-03_22-32-32`) somadas às de B1 e B2, pela mesma regra (`instruidas_pelo_registro`);
  - os três registros dão as mesmas 9 curvas: C01, C02, C04, C06, C07, C08, C10, C12 e C14;
  - **o controle são as 5 curvas sem instrução: C03, C05, C09, C11 e C13.** O critério é calculado com controle, e a previsão "sem controle" da Parte B também não vale para a retenção.

### D.3 As primeiras contas, sem o A2 (10/12, depois do commit `27a67c1e`)

> **Aviso (20h15):** estas contas foram feitas às 20h06, antes de chegarem a esta sessão a decisão de refazer o A2 e o pedido de não calcular a medida principal (item D.4). Elas ficam como registro. **Foram substituídas pelas contas com os quatro blocos (item D.6).** O JSON e a figura destas primeiras contas estão no commit `4fb6693a`. Os arquivos atuais são os do D.6.

- **O comando:**
  ```
  python -I backend/ml/scripts/efeito_57_abba.py <pasta de trabalho p57> docs/handoff/2026-12-06_57_efeito-do-sistema_abba.json docs/monografia/imagens/fig_4_efeito_abba.png A1=2026-12-10_18-13-16_vhe_interlagos B1=2026-12-10_18-30-00_vhe_interlagos B2=2026-12-10_19-07-20_vhe_interlagos
  ```
- **A leitura das gravações:**
  - as três gravações novas foram lidas com o `historico_55_ler.py` desta pasta, na pasta de trabalho do pedido (`p57`). As gravações da pasta principal só foram lidas;
  - antes, tirei do cache a leitura de 26/11 (`2026-11-26_21-49-14`), copiada do 55, e o mesmo leitor a refez. **As duas leituras são iguais byte a byte.** O código mesclado lê como o do 55;
  - nenhuma volta foi declarada como entrada nos boxes. As voltas que passaram pelos boxes já ficam fora pela regra da completa.

**Por bloco**

| bloco | completas | limpas | completas com rodada | mediana das limpas | melhor limpa | mediana das completas | taxa de limpas |
|---|---|---|---|---|---|---|---|
| A1 | 7 | 7 | 0 | 1:30,562 | 1:27,838 | 1:30,562 | 1,00 |
| B1 | 10 | 5 | 5 | 1:28,203 | 1:27,884 | 1:35,332 | 0,50 |
| B2 | 8 | 6 | 2 | 1:28,029 | 1:27,422 | 1:28,422 | 0,75 |

**A medida principal (item 3.2)**

- **Sem o sistema (só A1, 7 limpas):** 1:30,562. **Com o sistema (B1 e B2, 11 limpas):** 1:28,074.
- **A diferença é de +2,488 s, com intervalo de 95% de +0,054 a +5,435 s.**
- **Pelo critério do item 3.2, o intervalo fica todo acima de zero.** Mas, pelo item D.2, decidido antes da conta, **o veredito é "não interpretável (ABBA incompleta, sem A2)"**.
  - Sem A2, as 7 voltas sem o sistema são as primeiras do dia, e as 11 com o sistema vêm todas depois.
  - A1 mostra a prática do próprio dia: a primeira e a terceira limpas foram de 1:33,5 e 1:33,9, e as duas últimas de 1:28,5 e 1:27,8.
  - A regressão, logo abaixo, separa as duas coisas, e ela não confirma o efeito.

**As medidas secundárias (item 3.3), todas com a mesma ressalva**

1. **Todas as completas:** 1:30,562 (7) sem o sistema e 1:28,939 (18) com ele. A diferença é de +1,623 s, com intervalo de −12,739 a +5,060 s: **não confirmado**. O intervalo é largo por causa das 7 rodadas de B.
2. **A taxa de voltas limpas:** 1,00 sem o sistema e 0,61 com ele. A diferença é de −0,389, com intervalo de −0,611 a −0,167: **menos consistente com o sistema**.
   - **A mesma ressalva do D.2 vale aqui.** Sem o A2, a queda também não se separa da ordem do dia: o ritmo subiu ao longo do dia, e volta mais rápida roda mais. O cansaço também entra.
   - A queda coincide com o que o Eduardo declarou: as rodadas ao frear forte, como o rádio pedia, na Ferradura e na Junção.
3. **Os pares vizinhos:**
   - A1 − B1: +2,358 s, com intervalo de +0,054 a +5,435 s;
   - A2 − B2: **não calculável** (sem gravação). "Os dois apontam para o mesmo lado?" também não é calculável.
   - O intervalo do par é igual ao da medida principal até o milésimo, e conferi que isso não é erro. As 10.000 medianas são diferentes nas duas contas (só 38% coincidem), mas os percentis caem nos mesmos valores. É que A1 tem só 7 voltas, e a mediana sorteada de A1 é sempre uma delas e domina a variação.
4. **A regressão das limpas** (`tempo = a + d·B + e·ordem`, 18 voltas):
   - **`d` = −1,073 s, com intervalo de −3,404 a +1,543 s: contém o zero.** Descontada a ordem, a diferença entre com e sem o sistema não é confirmada;
   - `e` = −0,076 s por volta, com intervalo de −0,190 a −0,005 s: a prática do dia, de cerca de 0,08 s por volta gravada;
   - a correlação entre B e a ordem é de 0,887, e nenhuma reamostragem falhou.
5. **Por curva** (a perda contra a volta do modelo, A1 menos B1 e B2; as 9 instruídas contra as 5 sem instrução):

   | voltas | grupo | soma sem o sistema | soma com o sistema | ganho | intervalo do ganho | ganho relativo | intervalo |
   |---|---|---|---|---|---|---|---|
   | limpas (7 e 11) | instruídas (9) | 4,413 s | 2,803 s | +1,610 s | +0,015 a +4,101 | 36,5% | 0,5% a 59,2% |
   | limpas | controle (5) | 1,597 s | 0,668 s | +0,929 s | +0,053 a +1,188 | 58,2% | 6,3% a 65,8% |
   | completas (7 e 18) | instruídas | 4,413 s | 3,489 s | +0,924 s | −9,862 a +3,798 | 20,9% | −227% a 55,5% |
   | completas | controle | 1,597 s | 1,063 s | +0,534 s | −0,476 a +1,023 | 33,5% | −54,5% a 59,4% |

   - **As instruídas menos o controle, no ganho relativo:**
     - nas limpas, −0,217, com intervalo de −0,333 a +0,129;
     - nas completas, −0,125, com intervalo de −2,211 a +0,188.
     - **Não confirmado nos dois.**
   - Nas limpas, os dois grupos ganharam, e as curvas sem instrução ganharam proporcionalmente mais. É o padrão que o ADR 0035 chama de familiaridade, e não de efeito do engenheiro.
   - A tabela das 14 curvas está no JSON (`por_curva`).

**A figura:** `docs/monografia/imagens/fig_4_efeito_abba.png`, 1600 × 900, fundo branco.
- Mostra o tempo de cada volta pela ordem no dia, com as limpas cheias, as completas que não são limpas vazias e a mediana das limpas de cada bloco.
- O espaço do A2 fica marcado como não gravado.

### D.4 O novo A2 (decisão do Eduardo, 10/12, 20h01)

- **A ordem das mensagens.** A coordenação mandou três mensagens: às 19h42 (as declarações), às 19h50 ("não rodei o backend"; segurar a medida principal) e às 20h01 ("Refazer o A2 agora").
  - As três só foram entregues a esta sessão às 20h09.
  - Antes disso, o tratamento do A2 ausente foi commitado às 19h52 (`27a67c1e`), e as contas foram feitas e enviadas às 20h06 (`4fb6693a`) e às 20h08 (`ed418e44`).
  - Avisei a coordenação às 20h10.
- **O desvio, registrado antes das contas com o novo A2:**
  - o A2 das 19h23 às 19h40 foi perdido por falta do backend: 9 voltas, 5 válidas pelo jogo, sem telemetria;
  - o novo A2 vem depois. Ele tem o tempo sem a pausa de 5 minutos e o treino a mais sem o sistema (o A2 perdido), o que favorece o lado A;
  - a retenção passa a contar do último quadro da gravação do novo A2;
  - o clima do novo A2 é conferido pela gravação e pelo resumo do Content Manager, depois de dirigido. A coordenação pediu ao Eduardo que repita o mesmo Quick Drive da B2.
- **Quando o Eduardo disser "terminei o A2":**
  - o novo A2 é uma gravação, que entra como o bloco A2 pelas regras do ADR 0036, item 3.1;
  - a conferência, e depois as contas do item 3, com os quatro blocos;
  - o D.3 fica como as primeiras contas.

### D.5 A conferência do novo A2 (10/12, escrita antes das contas com os quatro blocos)

- **O aviso** "terminei o A2" chegou pela coordenação às 20h25. Ela conferiu, só lendo: o `acs.exe` fechado, o app do jogo fora da pasta do jogo e a gravação `2026-12-10_20-06-03_vhe_interlagos`.
- **A gravação:**
  - vai de 20h06:03 a 20h25:18 (19,3 min de pista, acima dos 15 do item 3.1);
  - o `player.jsonl` parou de receber escrita às 20h25:19. Às 20h26, o backend ainda ocupava a porta 8000 (processo 33316), e a coordenação pediu ao Eduardo que o feche. A leitura foi feita às 20h26, com o arquivo já parado;
  - foi lida com o mesmo `historico_55_ler.py`, em 10 s;
  - **(conferido às 20h30)** o `player.jsonl` continuava com o mesmo tamanho (289.733.557 bytes) e a mesma hora (20h25:19), e a porta 8000 já estava livre. A gravação estava completa quando foi lida.
- **As voltas:**

  | `sequence` | início | tempo | situação |
  |---|---|---|---|
  | 0 | 20h06:03 | 1:49,806 | saída dos boxes |
  | 1 | 20h07:52 | 1:37,272 | passou pelos boxes, fora |
  | 2 | 20h11:06 | 1:30,825 | limpa |
  | 3 | 20h12:37 | 1:29,852 | limpa |
  | 4 | 20h14:07 | 1:30,407 | limpa |
  | 5 | 20h15:37 | 2:30,563 | completa com rodada (inválida) |
  | 6 | 20h18:08 | 1:45,671 | passou pelos boxes, fora |
  | 7 | 20h19:56 | 1:29,241 | limpa |
  | 8 | 20h21:25 | 1:28,698 | limpa |
  | 9 | 20h22:54 | 2:10,988 | completa com rodada (inválida) |
  | 10 | 20h25:05 | — | incompleta, fim da gravação |

  - **5 limpas e 7 completas.** Menos de 8 limpas: o bloco entra como veio (item 3.1).
- **O sistema desligado:**
  - não há registro do engenheiro (`.engenheiro.jsonl`);
  - o registro do rádio tem 9 entradas (7 resumos, 1 do coach e 1 análise), o mesmo tipo de A1;
  - o `log.txt` do jogo (20h25:20) não cita `radio_engenheiro`, e a pasta `apps\lua` não tem o app.
- **O clima:**
  - o `race.ini` desta abertura (20h05:28) traz `sol_46_hurricane`, pista a 20 °C e ar a 26 °C, com `pureCtrl`;
  - não há resumo do Content Manager desta sessão;
  - a telemetria dá o mesmo dos outros blocos: o ar a 30,0 °C, a pista a 44,4 °C na mediana e a aderência da superfície 1,0;
  - **o clima pelo `race.ini` é outro desvio do item 3.1,** somado aos do item D.1. Registro sem explicar;
  - **(conferido às 20h30) o vento e a chuva:**
    - o `race.ini` do novo A2 e os quatro resumos do Content Manager (A1, B1, B2 e o A2 perdido) têm o vento parado (`SPEED_KMH_MIN=0`, `SPEED_KMH_MAX=0`, direção 175°);
    - nenhum deles tem chave de chuva, umidade ou poças;
    - às 20h30, ainda não havia resumo do Content Manager do novo A2.
- **As pausas:**
  - o último quadro de B2 foi às 19h22:46. O A2 perdido rodou das 19h23:54 às 19h40:14, e o jogo abriu de novo às 20h05:28;
  - o novo A2 vem cerca de 43 min depois de B2, com cerca de 16 min de pista sem o sistema e sem gravação no meio (item D.4).
- **A máquina carregada no começo do A2** (limitação):
  - a coordenação registra que a suíte completa de testes do pedido 58 rodava quando o `acs.exe` abriu, às 20h05, e só foi encerrada perto das 20h10;
  - **a suíte desta sessão também rodou nesse intervalo:** de 19h56 a 20h09 (o pytest da Parte D);
  - então a volta de saída (`sequence` 0) e a `sequence` 1 correram com duas suítes de testes rodando. A primeira limpa (`sequence` 2) começa às 20h11:06, depois das duas.
- **A ordem no dia:** as voltas do novo A2 vêm depois das 32 voltas gravadas de A1, B1 e B2. As 9 voltas do A2 perdido não foram gravadas e não entram na ordem.

### D.6 O resultado com os quatro blocos (10/12, depois do commit `2ee782af`)

- **O comando:** o mesmo do D.3, com `A2=2026-12-10_20-06-03_vhe_interlagos` no fim. Os números estão no JSON (`docs/handoff/2026-12-06_57_efeito-do-sistema_abba.json`, substituído), e a figura foi refeita.
- **As regras são as do ADR 0036, item 3,** sem nenhuma mudança. O tratamento do D.2 era para o A2 ausente e deixou de valer com o A2 gravado.

**Por bloco**

| bloco | completas | limpas | completas com rodada | mediana das limpas | melhor limpa | mediana das completas | taxa de limpas |
|---|---|---|---|---|---|---|---|
| A1 | 7 | 7 | 0 | 1:30,562 | 1:27,838 | 1:30,562 | 1,00 |
| B1 | 10 | 5 | 5 | 1:28,203 | 1:27,884 | 1:35,332 | 0,50 |
| B2 | 8 | 6 | 2 | 1:28,029 | 1:27,422 | 1:28,422 | 0,75 |
| A2 | 7 | 5 | 2 | 1:29,852 | 1:28,698 | 1:30,407 | 0,71 |

**A medida principal (item 3.2)**

- **Sem o sistema (A1 e A2, 12 limpas):** 1:30,433. **Com o sistema (B1 e B2, 11 limpas):** 1:28,074.
- **A diferença é de +2,359 s, com intervalo de 95% de +0,776 a +2,713 s.**
- **O intervalo fica todo acima de zero: pelo critério do item 3.2, o efeito é confirmado.**
- Os desvios ficam registrados e não mudam a regra (item 1):
  - nenhum bloco chegou a 8 limpas;
  - B1, B2 e A2 passaram dos 15 min;
  - as pausas foram desiguais;
  - o clima registrado pelo Content Manager e pelo `race.ini` mudou a cada bloco. A telemetria, porém, dá a mesma temperatura nos quatro;
  - o A2 veio depois de um A2 perdido, com cerca de 16 min a mais de prática sem o sistema. Isso favorece o lado A;
  - o começo do A2 correu com a máquina carregada pelas suítes de testes.

**As medidas secundárias (item 3.3)**

1. **Todas as completas:** 1:30,510 (14) sem o sistema e 1:28,939 (18) com ele. A diferença é de +1,571 s, com intervalo de −12,199 a +3,841 s: **não confirmado**. O intervalo é largo por causa das rodadas.
2. **A taxa de voltas limpas:** 0,86 sem o sistema e 0,61 com ele. A diferença é de −0,246, com intervalo de −0,508 a +0,032: **não confirmado**, mas inclinado para menos voltas limpas com o sistema. Isso coincide com as rodadas que o Eduardo declarou ao frear forte, como o rádio pedia, na Ferradura e na Junção.
3. **Os pares vizinhos:**
   - A1 − B1: +2,358 s, com intervalo de +0,054 a +5,435 s;
   - A2 − B2: +1,823 s, com intervalo de +0,320 a +2,841 s;
   - **os dois apontam para o mesmo lado** (B mais rápido).
4. **A regressão das limpas** (`tempo = a + d·B + e·ordem`, 23 voltas):
   - **`d` = −1,872 s, com intervalo de −2,760 a −0,979 s: mais rápido com o sistema, descontada a ordem;**
   - `e` = −0,036 s por volta, com intervalo de −0,077 a +0,013 s;
   - a correlação entre B e a ordem é de 0,165, e nenhuma reamostragem falhou;
   - a ordem segue a regra do ADR e conta só as voltas gravadas. As 9 voltas do A2 perdido ficam fora dela, então o A2 aparece na ordem mais cedo do que de fato veio.
5. **Por curva** (a perda contra a volta do modelo, A1 e A2 menos B1 e B2; as 9 instruídas contra as 5 sem instrução):

   | voltas | grupo | soma sem o sistema | soma com o sistema | ganho | intervalo do ganho | ganho relativo | intervalo |
   |---|---|---|---|---|---|---|---|
   | limpas (12 e 11) | instruídas (9) | 4,183 s | 2,803 s | +1,380 s | +0,331 a +2,095 | 33,0% | 10,0% a 42,8% |
   | limpas | controle (5) | 1,467 s | 0,668 s | +0,799 s | +0,114 a +1,126 | 54,5% | 10,9% a 64,1% |
   | completas (14 e 18) | instruídas | 4,376 s | 3,489 s | +0,887 s | −10,056 a +2,888 | 20,3% | −221% a 46,7% |
   | completas | controle | 1,636 s | 1,063 s | +0,573 s | −0,326 a +1,047 | 35,0% | −27,2% a 59,2% |

   - **As instruídas menos o controle, no ganho relativo:**
     - nas limpas, −0,215, com intervalo de −0,378 a +0,155;
     - nas completas, −0,148, com intervalo de −2,145 a +0,198.
     - **Não confirmado nos dois.**
   - Nas limpas, os dois grupos de curvas ficaram mais rápidos com o sistema, e as sem instrução ganharam proporcionalmente mais. O ganho não se concentra nas curvas que o engenheiro instruiu.

**A figura:** `docs/monografia/imagens/fig_4_efeito_abba.png`, refeita com os quatro blocos e com uma nota no lugar do A2 perdido.

**Uma limitação a mais: os números provisórios circularam enquanto o novo A2 era dirigido.**
- Eles saíram desta sessão por dois caminhos:
  - o envio ao GitHub às 20h06 (`4fb6693a`), quando a gravação do novo A2 começava (20h06:03);
  - a minha mensagem final do turno anterior, com a tabela das primeiras contas, repassada à coordenação por volta de 20h10, no meio do novo A2.
- Não sei se algum desses números chegou ao Eduardo antes das 20h25. Perguntei à coordenação, que decide se isso entra na monografia.
- **A resposta da coordenação (20h32):**
  - nenhum número das primeiras contas passou por ela até o Eduardo. Ela não abriu a parte da ABBA do relatório nem o JSON, e as notas que recebeu não traziam números;
  - ela só avisou ao Eduardo que as contas sem o A2 existiam e que não devia abri-las antes do bloco;
  - se ele abriu o relatório ou o GitHub por conta própria, ainda não se sabia. A coordenação perguntou.
- **A declaração do Eduardo (10/12, 20h34, repassada pela coordenação):** à pergunta se abriu o relatório ou o GitHub antes do novo A2, ele respondeu "não, não abri".

## Parte E — A retenção (11/12)

- **O aviso** "terminei a retenção" chegou pela coordenação às 21h32 de 11/12, e às 21h33 o de que o jogo e o backend foram fechados.
- **Os itens E.1 e E.2 foram escritos e commitados antes de qualquer conta da retenção.** Até esse commit, eu tinha visto só a classificação das voltas, com os tempos volta a volta. Não tinha calculado nenhuma mediana, diferença ou intervalo.

### E.1 A conferência da sessão

- **A gravação:** `2026-12-11_21-10-25_vhe_interlagos`, de 21h10:25 a 21h32:42 (22,3 min, dentro dos 25).
  - Às 21h33, o `acs.exe` estava fechado e a porta 8000 livre. O `player.jsonl` parou às 21h32:43.
  - Foi lida com o mesmo `historico_55_ler.py`.
- **As 24 horas:** o último quadro de A2 foi às 20h25:18 de 10/12. A retenção começou 24 h e 45 min depois. **Cumprido.**
- **As voltas:** 14 gravadas, todas minhas pelo `isAIControlled`, 11 completas e **9 limpas**. A primeira conferência contou 12 completas, com a volta dos boxes (item E.4).

  | `sequence` | início | tempo | situação |
  |---|---|---|---|
  | 0 | 21h10:25 | 2:20,061 | saída dos boxes |
  | 1 | 21h12:45 | 1:29,059 | limpa |
  | 2 | 21h14:14 | 1:30,226 | limpa |
  | 3 | 21h15:44 | 1:28,955 | limpa |
  | 4 | 21h17:13 | 1:28,860 | limpa |
  | 5 | 21h18:42 | 1:28,188 | limpa |
  | 6 | 21h20:10 | 1:29,008 | limpa |
  | 7 | 21h21:39 | 2:45,802 | rodada e ida aos boxes: **fora** (item E.4) |
  | 8 | 21h24:26 | 1:27,941 | limpa |
  | 9 | 21h25:54 | 1:43,679 | completa com rodada |
  | 10 | 21h27:38 | 1:56,046 | completa com rodada |
  | 11 | 21h29:34 | 1:27,991 | limpa |
  | 12 | 21h31:02 | 1:27,162 | limpa |
  | 13 | 21h32:29 | — | incompleta, fim da gravação |

  - **O desvio:** faltou 1 limpa para as 10 do ADR 0036, item 4.
- **O sistema desligado:**
  - não há registro do engenheiro (`.engenheiro.jsonl`);
  - a pasta `apps\lua` do jogo não tem o app às 21h33, e a coordenação conferiu o mesmo;
  - o registro do rádio tem 14 entradas (10 resumos, 2 análises, 1 do coach e 1 de curva). Elas são emitidas pelo backend pela posição do carro, com ou sem o app. Não mostram que algo tocou;
  - a pasta `apps\lua` do jogo tem a data de 10/12, às 19h23:43, a do `remover.ps1` do A2. Nada entrou nem saiu dela desde então, então o app não voltou entre a ABBA e a retenção;
  - o `race.ini` (21h32:54) e o `log.txt` (21h32:56) do jogo foram reescritos depois do fim da sessão. Por isso, eles não servem de prova.
- **A versão do backend** é a mesma dos quatro blocos da ABBA e da retenção: `0.9.0-engenheiro`, commit `f0b0c00f`. A versão do pedido 58 não rodou.
- **O clima e o preset:**
  - o resumo do Content Manager (`261211-213249`) traz `7_heavy_clouds`, pista a 23 °C, ar a 26 °C, vento parado, `pureCtrl`, o mesmo carro e o mesmo traçado;
  - A1 teve `sol_11_mist` e pista a 24 °C. O nome do clima é outro desvio, como na ABBA;
  - a telemetria dá o ar a 30,0 °C, a pista a 44,4 °C na mediana e a aderência 1,0, iguais às de A1;
  - o `assists.ini` (21h09:44) é igual ao da ABBA.
- **Entre a ABBA e a retenção:**
  - não há gravação nova em `data\recordings` nem resumo do Content Manager. Isso não basta como prova, porque o novo A2 também não tem esse resumo;
  - o backend da retenção subiu às 20h55 de 11/12, pela `instancia` do registro do rádio. Na mesma hora, ele atualizou o arquivo de verificação do novo A2 em `data\verificacoes`;
  - o Eduardo declarou que não dirigiu nesse intervalo (abaixo).
- **O que o Eduardo declarou** (11/12, repassado pela coordenação; chegou a esta sessão às 21h41, depois das contas):
  - (21h34) "dirigi 10 voltas, sem usar o sistema". A gravação tem 14 voltas, 11 completas e 9 limpas. A conta usa a gravação, pela regra do ADR;
  - (21h35) "não dirigi, esperei as 24h entre o ABBA e a retenção". Então não houve direção nem uso do sistema entre o fim de A2 e a retenção;
  - (21h36) na retenção, "não ouvi nem vi nenhum retorno do sistema".
  - (21h46, direto nesta sessão) "Camera o combustivel e pneu foram o mesmo até a volta 8 quando o carro precisou voltar aos boxes por conta da batida, isso acabou por trocar combustivle e pneu". É a `sequence` 7, e a gravação confirma (item E.4).

### E.2 As contas, fixadas antes dos números

- **A principal** (ADR 0036, item 4): a mediana das limpas de A1 (7) menos a da retenção.
  - A retenção tem menos de 10 limpas e **entra como veio** (item 1), com as 9. Nenhuma volta é acrescentada nem tirada.
  - O bootstrap sorteia as voltas dentro de A1 e dentro da retenção, com a semente 57, 10.000 reamostragens e percentis. O efeito é confirmado com o intervalo todo acima de zero.
- **O critério do ADR 0035** (itens 8 e 9 e a emenda de 03/12), contra a linha de base 1 (`2026-12-03_13-30-55`, com garoa):
  - é calculado com a função do pedido 55 (`pratica_55_analise.comparar_fases`), com a semente 55 e o ruído só da linha de base 1;
  - a conta principal usa todas as completas, e a secundária só as limpas;
  - as instruídas são as 9 curvas, e o controle são as 5 fixadas em 10/12 (item D.2);
  - a segunda linha do veredito é a consistência (a taxa de limpas).

### E.3 O resultado (11/12, depois do commit `38ee2623`)

- **A ordem:** o commit da conferência é das 21h36:23, e o JSON das contas foi gerado às 21h36:31 (`gerado_em`).
- **O comando:**
  ```
  python -I backend/ml/scripts/efeito_57_retencao.py <pasta de trabalho p57> docs/handoff/2026-12-06_57_efeito-do-sistema_retencao.json docs/monografia/imagens/fig_4_efeito_retencao.png A1=2026-12-10_18-13-16_vhe_interlagos RET=2026-12-11_21-10-25_vhe_interlagos LB1=2026-12-03_13-30-55_vhe_interlagos INSTR=2026-12-03_22-32-32_vhe_interlagos,2026-12-10_18-30-00_vhe_interlagos,2026-12-10_19-07-20_vhe_interlagos BOX=2026-12-11_21-10-25_vhe_interlagos:7,2026-12-03_13-30-55_vhe_interlagos:8
  ```
- **Sem a correção dos boxes, a linha de base 1 bate com a do pedido 55:** 9 completas, 4 limpas, mediana das completas de 99,091 s e soma das instruídas de 11,263 s.

**A medida principal (ADR 0036, item 4)**

- **A1 (7 limpas):** 1:30,562. **Retenção (9 limpas):** 1:28,860.
- **A diferença é de +1,702 s, com intervalo de 95% de −0,504 a +5,268 s. Contém o zero: não confirmado.**
- O intervalo é largo porque A1 tem só 7 limpas, de 1:27,838 a 1:33,880.
- "Não confirmado" não quer dizer que o ganho sumiu. Quer dizer que estes dados não bastam para afirmar que ele ficou.

**O critério do ADR 0035, contra a linha de base 1 de 03/12 (com garoa)**

Estes números já estão com a correção dos boxes (item E.4), feita depois de ver as primeiras contas. Ela não mudou nenhum veredito.

| conta | grupo | soma na linha de base | soma na retenção | diferença | intervalo | ruído da soma | ganho relativo | intervalo |
|---|---|---|---|---|---|---|---|---|
| principal: completas (8 e 11) | instruídas (9) | 11,140 s | 3,145 s | +7,995 s | +1,871 a +19,129 | 9,648 s | 71,8% | 33,5% a 84,9% |
| principal | controle (5) | 2,376 s | 0,786 s | +1,590 s | +0,075 a +2,578 | 12,242 s | 66,9% | 5,2% a 79,1% |
| secundária: limpas (4 e 9) | instruídas | 5,511 s | 3,057 s | +2,454 s | +1,695 a +7,961 | 2,811 s | 44,5% | 31,9% a 72,3% |
| secundária | controle | 1,890 s | 0,741 s | +1,149 s | −0,047 a +2,518 | 1,047 s | 60,8% | −3,6% a 78,4% |

- **O item 8 (a soma das instruídas) não passa** em nenhuma das duas contas: a diferença é menor que o ruído da soma.
- **As instruídas menos o controle, no ganho relativo:**
  - nas completas, +0,049, com intervalo de −0,242 a +0,574;
  - nas limpas, −0,163, com intervalo de −0,297 a +0,376.
- **O veredito do tempo nos trechos, pela conta principal, é "familiaridade":** os dois grupos melhoraram, e a diferença entre eles contém o zero.
- **Pela conta secundária, é "não conclusivo":** o intervalo do ganho do controle contém o zero, e a soma das instruídas não passa no ruído.
- **O veredito da consistência é "sem diferença":** a taxa de limpas foi de 0,50 para 0,82, diferença de +0,318, com intervalo de −0,114 a +0,750.
- **Curva a curva,** passam no item 8:
  - nas completas, a C01 (+0,614 s) e a C06 (+0,281 s), instruídas;
  - nas limpas, a C01 (+0,681 s) e a C10 (+0,278 s), instruídas, e a C13 (+0,132 s), do controle.
- **O tempo de volta, como descrição** (ADR 0035, item 10):
  - a mediana das completas foi de 98,960 s na linha de base e 88,955 s na retenção;
  - a das limpas, de 91,830 s e 88,860 s;
  - a melhor limpa, de 90,979 s e 87,162 s.

**As limitações**

- A linha de base 1 foi com garoa e tem só 8 completas e 4 limpas. O ganho contra ela junta o tempo seco, a prática e o sistema.
- Entre A1 e a retenção, o Eduardo dirigiu com o sistema (B1 e B2) e sem ele (o A2 perdido e o A2 refeito). Mesmo um resultado confirmado não separaria as duas práticas.
- Faltou 1 limpa para as 10 previstas, e o nome do clima mudou entre A1 e a retenção (item E.1).
- **O combustível e o pneu mudaram no meio da retenção** (item E.4). As 6 primeiras limpas são do primeiro jogo, e as 3 últimas (`sequence` 8, 11 e 12), do jogo novo, com o tanque de volta a 30 L. Nenhuma regra do ADR 0036 tira essas voltas, e elas ficam.
  - Só como descrição, feita depois dos números: a mediana das 6 primeiras é 88,982 s, e a das 3 últimas, 87,941 s.

### E.4 A ida aos boxes na volta 8 (11/12, depois das primeiras contas)

- **O que aconteceu:** às 21h46, o Eduardo declarou que o carro voltou aos boxes na volta 8 por causa da batida, com troca de combustível e pneu.
- **A gravação confirma:** na `sequence` 7, aos 64,2 s da volta, o carro salta 477 m até a vaga dos boxes. O combustível vai de 14,6 para 30,0 L, e o pneu volta novo, a 30 °C.
- **O erro:** o detector de box (`ai_detector.pit_lap`) não marcou a volta, e ela entrou como completa nas primeiras contas.
- **A regra já existia:** a volta de entrada nos boxes não é completa (ADR 0035, emenda de 03/12, item 2). O pedido 55 tirou pela mesma razão a `sequence` 5 da prática, que o detector também não marcou. A regra não mudou. Mudou a aplicação dela, e isso foi **depois de ver os números**.
- **A mesma procura nas outras sessões das contas,** pelo salto até os boxes com o combustível de volta a 30 L:
  - A1 e B2 não têm ida aos boxes;
  - em B1 (`sequence` 5) e em A2 (1 e 6), as voltas com ida aos boxes já estavam fora. **As contas da ABBA não mudam;**
  - **na linha de base 1, a `sequence` 8 (3:44,363) tem duas idas aos boxes e contava como completa,** aqui e no pedido 55. Ela sai também, para a regra valer igual nas duas sessões. O Eduardo não declarou essa, quem mostra é a gravação.
- **As voltas de compensação:** às 21h51, o Eduardo declarou "fiz mais voltas para compesar essa que foi aos boxes". Não há gravação nova depois das 21h32:43, então são as voltas 9 a 13 (`sequence` 8 a 12), da mesma sessão. Elas já estavam nas contas: 3 limpas (8, 11 e 12) e 2 com rodada (9 e 10). O total continua em 9 limpas.
- **O efeito:** a medida principal da retenção não muda, porque nenhuma das duas voltas era limpa. A conta secundária também não. No critério do ADR 0035 com as completas:

  | conta | completas (linha de base e retenção) | instruídas menos controle | intervalo | veredito | taxa de limpas | consistência |
  |---|---|---|---|---|---|---|
  | sem a correção (a primeira) | 9 e 12 | +0,113 | −0,257 a +0,638 | familiaridade | 0,44 e 0,75 | sem diferença |
  | só a retenção corrigida | 9 e 11 | +0,040 | −0,252 a +0,593 | familiaridade | 0,44 e 0,82 | sem diferença |
  | **as duas corrigidas (a que vale)** | 8 e 11 | +0,049 | −0,242 a +0,574 | familiaridade | 0,50 e 0,82 | sem diferença |

- **O pedido 55 foi refeito sem a `sequence` 8,** a pedido do Eduardo (11/12, 21h57). Nenhum veredito mudou. A tabela está em `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_pratica_relatorio.md`, seção "Correção de 11/12".
- **O histórico do pedido 55 também foi conferido,** a pedido do Eduardo (11/12, 22h01): 43 gravações, todos os quadros. Havia mais 14 voltas completas com ida aos boxes, nenhuma limpa. Nenhum veredito mudou. A tabela está em `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_historico_relatorio.md`, seção "Correção de 11/12".
- **A série temporal (Parte C) não muda.** Ela usa só as voltas limpas, e o eixo conta todas as voltas gravadas. Muda só a contagem descritiva das completas, de 232 para 218.
- **A ABBA e a retenção** foram varridas de novo do mesmo jeito, e não apareceu nenhuma outra volta.

**A figura:** `docs/monografia/imagens/fig_4_efeito_retencao.png`, 1600 × 900, fundo branco. **Os números:** `docs/handoff/2026-12-06_57_efeito-do-sistema_retencao.json`, com uma linha por volta e as perdas por curva. Nas chaves do critério do ADR 0035, "pratica" quer dizer a retenção, porque a função é a do pedido 55.

## Parte F — O texto para a monografia e o quadro

### Método (seção 3.10)

> A avaliação do efeito do sistema foi feita por três testes, registrados num documento de decisão antes de qualquer conta nova (ADR 0036). O primeiro é uma série temporal interrompida, que usa as voltas limpas do piloto de 4 de outubro a 26 de novembro e ajusta, por mínimos quadrados, o tempo de volta como uma curva de aprendizado em função do logaritmo das voltas acumuladas (Newell e Rosenbloom, 1981), com um degrau a partir de 18 de outubro, quando o rádio e o minimapa com o fantasma entraram no jogo. O intervalo de 95% do degrau sai de um bootstrap das sessões inteiras, reamostradas dentro de cada período, e o efeito só é considerado confirmado quando todo o intervalo fica abaixo de zero. O segundo é uma sessão no desenho ABBA, com quatro blocos de oito voltas limpas no mesmo dia, sem o sistema, com o sistema, com o sistema e de novo sem o sistema, nessa ordem, para que a prática acumulada no dia não favoreça nenhuma das condições. A medida é a diferença entre as medianas das voltas limpas sem e com o sistema, com o intervalo de 95% de um bootstrap estratificado por bloco. O terceiro é uma sessão de retenção sem o sistema, pelo menos 24 horas depois, comparada com o primeiro bloco sem o sistema da sessão ABBA. Na retenção também é calculado o critério por curva fixado antes da linha de base de 3 de dezembro (ADR 0035), que compara o ganho das curvas que receberam instrução do engenheiro com o das que não receberam. Os três testes usam a mesma definição de volta limpa da seção anterior, e o desenho é de caso único, com um piloto (Kazdin, 2011).

### Resultado da série temporal (seção 4.7)

> Na série temporal, o modelo foi ajustado com 149 voltas limpas de 20 sessões, 100 delas antes de 18 de outubro e 49 depois. A curva de aprendizado foi confirmada, com coeficiente de −0,85 s por unidade do logaritmo das voltas acumuladas e intervalo de 95% de −2,19 a −0,11 s. O degrau no nível a partir de 18 de outubro foi de −0,06 s, com intervalo de −1,42 a +1,79 s, que contém o zero. Por este teste, o efeito do sistema sobre o nível de desempenho não foi confirmado. A diferença bruta de 1,42 s entre as medianas das voltas limpas de antes e de depois de 18 de outubro é compatível com a continuação da curva de aprendizado que já vinha antes do sistema. As quatro análises de sensibilidade levaram ao mesmo veredito, com o eixo em dias, só com o indicador de quem pilotava, com dois degraus em 18 de outubro e 20 de novembro e com a mediana por sessão. A principal limitação é que o degrau é medido contra a extensão da curva ajustada, e o logaritmo das voltas cresce junto com o período com o sistema, e por isso o intervalo do degrau tem cerca de 3,2 s de largura, o que deixa sem detecção um salto da ordem de 1,5 s ou menor.

### Resultado da sessão ABBA (seção 4.7)

> A sessão ABBA foi feita em 10 de dezembro, com o engenheiro no nível iniciante e no escopo da volta inteira, que instruiu nove das catorze curvas. A primeira tentativa do último bloco sem o sistema foi dirigida sem que o programa gravasse e por isso foi repetida logo depois, cerca de 43 minutos após o fim do segundo bloco com o sistema, o que deu ao piloto mais prática sem o sistema antes do bloco que entrou na conta e joga contra o sistema. Nenhum bloco chegou às oito voltas limpas previstas, com sete e cinco voltas limpas nos dois blocos sem o sistema e cinco e seis nos dois blocos com o sistema. A mediana das voltas limpas foi de 90,43 s sem o sistema e de 88,07 s com o sistema, uma diferença de 2,36 s com intervalo de 95% de 0,78 a 2,71 s, todo acima de zero, e por este critério o efeito foi confirmado. Os dois pares de blocos vizinhos apontaram para o mesmo lado, com 2,36 s entre o primeiro bloco sem e o primeiro com o sistema e 1,82 s entre o segundo com e o segundo sem. Na regressão do tempo das voltas limpas pela condição e pela ordem da volta no dia, o coeficiente do sistema foi de −1,87 s, com intervalo de −2,76 a −0,98 s. A fração de voltas limpas foi de 0,86 sem o sistema e de 0,61 com o sistema, uma diferença com intervalo de −0,51 a +0,03, que contém o zero, e o piloto relatou que rodou ao frear forte como o rádio pedia na Ferradura e na Junção. Por curva, tanto as curvas instruídas quanto as sem instrução ficaram mais rápidas com o sistema, e as sem instrução ganharam proporcionalmente mais, de modo que o ganho não se concentrou nas curvas instruídas pelo engenheiro. As condições não foram idênticas entre os blocos, porque o clima registrado pelo jogo mudou de um bloco para outro, embora a temperatura lida na telemetria tenha sido a mesma, três blocos passaram do tempo previsto e o início do último bloco correu com o computador ocupado por testes de software. Com essas limitações, a sessão ABBA indica que o piloto foi mais rápido com o sistema ligado do que sem ele no mesmo dia, sem que esse ganho apareça concentrado nas curvas que receberam instrução.

### Resultado da retenção (seção 4.7)

> A retenção foi feita em 11 de dezembro, 24 horas e 45 minutos depois do fim da sessão ABBA e sem o sistema. Das onze voltas completas, nove foram limpas, uma a menos do que as dez previstas, e as nove entraram na conta. Na oitava volta o carro bateu e voltou aos boxes, com troca de combustível e de pneus, e por isso essa volta ficou fora e três das nove voltas limpas foram feitas com pneus novos. A mediana das voltas limpas foi de 90,56 s no primeiro bloco sem o sistema da sessão ABBA e de 88,86 s na retenção, uma diferença de 1,70 s a favor da retenção. O intervalo de 95% vai de −0,50 a +5,27 s e contém o zero, e por este critério a permanência do ganho sem o sistema não foi confirmada. O intervalo é largo porque o primeiro bloco teve só sete voltas limpas, entre 87,84 e 93,88 s. O critério por curva registrado antes, no ADR 0035, compara a retenção com a linha de base de 3 de dezembro. Nele, as nove curvas instruídas tiveram ganho relativo de 72% e as cinco sem instrução, de 67%, e a diferença entre os dois grupos não foi confirmada, com intervalo de −24 a +57 pontos percentuais. Pela regra registrada, esse resultado é familiaridade com a pista e não efeito do engenheiro. Só com as voltas limpas, o mesmo critério ficou não conclusivo. A taxa de voltas limpas foi de 0,50 na linha de base e de 0,82 na retenção, também sem diferença confirmada. A linha de base foi dirigida com garoa e teve só oito voltas completas, o que limita essa comparação.

### Objetivo h (capítulo 5)

- **A redação atual** está na versão da monografia de 05/12, que fica fora do repositório (só li). O objetivo é "avaliar o efeito do sistema no aprendizado do piloto". No capítulo 5, o item h diz que a avaliação "foi executada em parte".
- As seções 3.10 e 4.7 existem nessa versão com esses números.
- O objetivo fala de **aprendizado**. Dos três testes, a retenção é a que mede o aprendizado. A ABBA mede o desempenho com o sistema ligado.

O item h da lista, para substituir o atual:

> h) a avaliação foi executada com três testes, com os critérios registrados antes das contas, e o efeito no aprendizado não foi confirmado. Com o sistema ligado, o piloto foi 2,36 s mais rápido nas voltas limpas do que sem ele no mesmo dia, com o intervalo de 95% todo acima de zero. No dia seguinte e sem o sistema, a diferença de 1,70 s para o primeiro bloco não foi confirmada. A série temporal também não confirmou um salto de nível com a chegada do sistema.

Um parágrafo de apoio, se couber na discussão:

> Os dados sustentam um ganho de tempo enquanto o sistema está ligado e não sustentam a afirmação de que o piloto aprendeu com ele. Não confirmar também não prova que o aprendizado não existe, porque os intervalos são largos e as sessões têm poucas voltas limpas. O ganho com o sistema ligado não pode ser atribuído ao engenheiro em particular, porque o teste ligou e desligou o sistema inteiro e não foi confirmada diferença entre as curvas com e sem instrução. A proporção de voltas limpas não melhorou com o sistema ligado, e o piloto relatou rodadas ao seguir a instrução de frear forte em duas curvas. A conclusão vale para um único piloto, um carro e uma pista, com os desvios de condição registrados em cada sessão.

### O que muda no texto que já está na monografia (versão de 05/12)

**Dois parágrafos da seção 4.7, pela correção da linha de base (item E.4).** Entram também as duas figuras novas, no lugar das Figuras 4.10 e 4.11.

> A medida principal, fixada antes, não teve diferença confirmada. A mediana de todas as voltas completas caiu de 1:38,960 para 1:30,241, mas o intervalo de 95% da queda foi de −10,2 a 26,1 s, porque houve rodadas nas duas sessões, em quatro de oito voltas na linha de base e em três de sete na prática. Nas voltas limpas, uma medida secundária, a mediana caiu de 1:31,830 para 1:28,305, ou 3,5 s, com intervalo de 95% de 1,5 a 10,5 s e p = 0,029 num teste de permutação exata. As quatro voltas limpas da prática foram mais rápidas que as quatro da linha de base, e a mediana de 1:28,305 foi a melhor das 19 sessões do histórico com pelo menos três voltas limpas. Com quatro voltas limpas em cada sessão, porém, esse intervalo é instável. A taxa de voltas limpas, de 50% para 57%, e a dispersão das voltas também não mudaram de forma confirmada.

- No parágrafo da análise por curva, mudam dois números: a Junção ficou **0,204 s** mais lenta (era 0,105 s), e as cinco curvas sem instrução somam **1,0 s** de ganho (era 1,1 s).

**Uma frase da seção da evolução do piloto, pela correção do histórico:**

> As quatro sessões de teste do engenheiro, de 20 a 26 de novembro, tiveram 50% de voltas limpas, contra 70% nas sessões anteriores, uma diferença também não confirmada.

- No texto atual, são 47% e 66%. A Figura 4.9 não muda.

**Os trechos que dizem que a retenção não foi feita,** que agora contradizem os resultados:

- o resumo e o abstract, na última frase;
- a subseção "A avaliação do aprendizado";
- a discussão, no terceiro ponto;
- o item h e o parágrafo das limitações, nas considerações finais;
- o trabalho futuro a), que propõe fazer a retenção.

### Quadro-resumo

| teste | medida | valor | intervalo de 95% | critério | veredito |
|---|---|---|---|---|---|
| série temporal interrompida (04/10 a 26/11) | o degrau `c` no nível a partir de 18/10, controlado pela curva de aprendizado | −0,06 s | −1,42 a +1,79 s | o intervalo todo abaixo de zero | **não confirmado** |
| sessão ABBA (10/12, os quatro blocos, com o A2 refeito) | a mediana das limpas sem o sistema (A1 e A2) menos com o sistema (B1 e B2) | +2,36 s | +0,78 a +2,71 s | o intervalo todo acima de zero | **confirmado** (com os desvios dos itens D.1, D.4 e D.5). Descontada a ordem, o `d` é −1,87 s (−2,76 a −0,98) |
| sessão ABBA, a taxa de limpas | as limpas sobre as completas, com o sistema menos sem | −0,25 | −0,51 a +0,03 | (secundária) | não confirmado |
| retenção (11/12) | a mediana das limpas de A1 menos a da retenção | +1,70 s | −0,50 a +5,27 s | o intervalo todo acima de zero | **não confirmado** |
| retenção, o critério do ADR 0035 (contra a linha de base 1, com garoa) | o ganho relativo das curvas instruídas menos o do controle, nas completas | +0,05 | −0,24 a +0,57 | a soma das instruídas maior que o ruído e o intervalo todo acima de zero | **familiaridade** (nas limpas, não conclusivo) |
| retenção, a taxa de limpas (contra a linha de base 1) | a taxa da retenção menos a da linha de base | +0,32 | −0,11 a +0,75 | o intervalo todo acima de zero | sem diferença |

## O que falta

- **(feito) O pytest da Parte E** (11/12, a suíte inteira, a partir de `backend/`, com o jogo fechado): `1126 passed, 42 skipped, 39 warnings, 4 errors in 637.65s`.
  - Os 4 erros são os de `tests/test_ml_service.py::ServiceContractTest`, por `FileNotFoundError` da geometria da pista: a pasta `-57` não tem `data/cache/tracks`. São os mesmos dos relatórios dos pedidos 53 e 56, e na Parte D esses 4 testes ficaram de fora pelo `-k`.
- **(feito) O pytest da Parte D** (10/12, 19h56 a 20h09, `-k "not ServiceContractTest"` e `-x`, a partir de `backend/`): `1126 passed, 42 skipped, 4 deselected, 39 warnings in 751.91s`.

- **As suas declarações da ABBA que ainda faltam** (a câmera, o combustível e o pneu já vieram):
  - as janelas abertas em B1 e B2;
  - a porta 8000 nas trocas;
  - o bloco reiniciado;
  - o retorno em A1 ou A2.
  - Elas só entram no registro. As idas aos boxes saem da gravação (item E.4) e já estão fora das contas.
- **O envio** dos commits locais a partir de `2ee782af`, só se você pedir:
  ```powershell
  git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-57 push origin refs/heads/etapa/efeito-do-sistema:refs/heads/etapa/efeito-do-sistema
  ```
- **O merge em `develop`** não faz parte deste pedido.
