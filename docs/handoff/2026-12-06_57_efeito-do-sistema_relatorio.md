# Relatório do pedido 57 — Os testes do efeito do sistema: série temporal, sessão ABBA e retenção

- **Pedido:** `docs/prompts/2026-12-06_57_efeito-do-sistema.md` (de 06/12), começado em 09/12/2026, às 11h42, logo depois do pedido 56.
- **Branch:** `etapa/efeito-do-sistema`, na pasta `C:\Users\Dokas\Desktop\f1-telemetry-analyzer-57`, criada a partir de `develop` em `7bb2a7e0`, que tem os merges do 52 (`713f34dd`) e do 55 (`5edf1e77`).
- **Commits:**
  - `7e36c78a` (09/12, 11h43) Pedido 57: o texto do pedido;
  - **`229e8944` (09/12, 11h49) Pedido 57, Parte A: o ADR 0036, antes de qualquer número novo;**
  - os seguintes, com este relatório, estão no chat e no `git log`.
- **Sem merge em `develop`** neste pedido.
- **Arquivos de handoff gerados:** este relatório. Os da Parte C vão para a lista quando existirem.
- **Situação:** atualizada ao fim de cada parte (ver "O que falta", no fim).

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

3. **Abra só o backend, com o engenheiro desligado,** num terminal. Deixe-o aberto durante A1:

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

6. **Feche o terminal do backend** (a janela inteira).
7. **Ponha o app do jogo de volta:**

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-telemetry-analyzer\tools\csp_app\instalar.ps1
   ```

8. **Confira:** o mesmo `Test-Path` do passo 2 tem que dar **True**.
9. **Abra o backend com o engenheiro ligado,** num terminal **novo** (o comando apaga a variável, por segurança):

   ```powershell
   Set-Location C:\Users\Dokas\Desktop\f1-telemetry-analyzer; Remove-Item Env:AT_ENGENHEIRO -ErrorAction SilentlyContinue; .\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend
   ```

**Bloco B1** (com o sistema):

10. **No jogo:**
    - ligue a janela "Engenheiro" na barra de apps e deixe o mouse fora da barra;
    - o rádio, o minimapa com o fantasma e a marca no asfalto ficam como na prática de 03/12;
    - as chaves do engenheiro ficam como você decidiu acima;
    - a volta de saída e depois **8 voltas que contam**, em até 15 minutos.
11. **Saia do jogo.** Pausa de 5 minutos, fora do jogo. **O backend fica aberto e nada muda.**

**Bloco B2** (com o sistema):

12. **Igual ao B1.** Depois, saia do jogo.

**Troca B2 → A2** (dentro da pausa de 5 minutos):

13. **Feche o terminal do backend,** rode o `remover.ps1` (passo 1), confira o **False** (passo 2) e abra o backend com o engenheiro desligado (passo 3).

**Bloco A2** (sem o sistema):

14. **Igual ao A1.** Depois, saia do jogo e **feche o terminal do backend.**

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
  - se algum bloco foi reiniciado (o jogo fechado e aberto no meio), e qual;
  - se você trocou as chaves do engenheiro antes de B1 (e para quais) ou durante B1 e B2;
  - se ouviu ou viu algum retorno do sistema em A1 ou A2;
  - se alguma volta foi entrada nos boxes que você queira declarar.
- **Depois da retenção,** "terminei a retenção", com as mesmas declarações, mais se dirigiu ou usou o sistema entre as duas.
- **Eu confiro a sessão** (Parte D ou E, item 1) e faço as contas do ADR 0036 no mesmo dia.

## O que falta

- **A Parte C** (a série temporal): em andamento, logo depois deste commit.
- **As Partes D e E:** esperam você dirigir a ABBA e a retenção.
- **A Parte F:** o rascunho da série temporal sai com a Parte C; os da ABBA e da retenção saem depois de cada uma.
