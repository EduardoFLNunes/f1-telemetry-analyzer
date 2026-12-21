# Pedido 59, Parte E — O roteiro da ABBA que isola o engenheiro (para você)

**Não foi dirigido.** Quem dirige é o Eduardo; eu não conto nada desta sessão. Quando você disser "terminei a ABBA do engenheiro", eu faço a conferência e as contas do ADR 0037, item 5 (a mediana das limpas de A menos a de B, 8 limpas por bloco, bootstrap estratificado por bloco, 10.000 reamostragens, semente 59, percentis).

## O que é diferente da ABBA do 57 (leia antes)

| | ABBA do 57 | esta ABBA |
|---|---|---|
| bloco A | nada: sem rádio, sem app, sem engenheiro | **rádio e minimapa com o fantasma, sem o engenheiro** |
| bloco B | o sistema inteiro | o sistema inteiro (igual) |
| o que a diferença mede | o sistema inteiro contra nada | **o que o engenheiro acrescenta ao resto** |

### Duas coisas que eu li no código e que mudam o pedido (confira comigo antes de dirigir)

1. **A marca no asfalto é do engenheiro.** O pedido diz que o bloco A teria "o rádio, o minimapa com o fantasma e a marca no asfalto, sem o engenheiro". No app do jogo (`radio_engenheiro.lua`, a função da marca, ~linha 2880), a marca é desenhada pelo `foco.marca`, que vem do plano do engenheiro. Com o engenheiro desligado, o foco some e a janela mostra "Engenheiro desligado". **Então, em A, não haverá marca no asfalto, nem bipes, nem as falas de aviso e de retorno.** Isso não é um defeito do roteiro: a marca, os bipes e as falas fazem parte do que o engenheiro acrescenta. A diferença A contra B mede o engenheiro **com a marca e os bipes dele**. Se você quiser separar a marca dos bipes e da voz, é outro desenho (mais blocos), que eu não escrevi.
2. **`ligado=false` não é igual a `AT_ENGENHEIRO=desligado`.**
   - **`AT_ENGENHEIRO=desligado`** (variável do backend): o backend nem cria o engenheiro. Não existe registro `.engenheiro.jsonl`. O rádio volta ao do pedido 51. Exige reiniciar o backend a cada troca.
   - **`ligado=false`** (a chave `engenheiro_config.json`, ou o botão "ligado/desligado" da janela "Engenheiro", ou `POST /api/radio/engenheiro/config`): o engenheiro continua criado e **continua escrevendo o registro** (os eventos `volta`, `foco` e a linha `config`), mas **não fala, não mede retorno, não dá bipe, não tem ficha e não tem marca**. A análise das 3 voltas volta para a fila do rádio (`servico.py`, linha ~914). A janela fica "Engenheiro desligado".
   - **O certo para esta ABBA é `ligado=false`,** com o app instalado. Motivos: o app do jogo e o minimapa com o fantasma ficam como em B (nada a tirar da pasta do jogo); a troca A↔B é um clique, sem reiniciar o backend; e o registro prova o estado (a linha `config` com `ligado: false`).
   - **A conferência muda:** no 57, o registro do engenheiro não devia existir em A. **Aqui ele existe em A**, e a prova é: nenhuma linha `lembrete`, `retorno`, `plano` com bipes nem `conferencia` no registro de A, e a linha `config` com `ligado: false` no começo.
   - **Cuidado:** a chave `ligado` é gravada no `engenheiro_config.json`. Ela fica no último valor que você deixar. **Termine a sessão com `ligado` verdadeiro** (ou me diga como deixou).

## As chaves e o preset

- **As chaves do engenheiro nos blocos B,** lidas agora de `data\radio\engenheiro_config.json` (gravado em 03/12, 22h47): ligado, nível **iniciante**, escopo **inteira**, `treinoVoltas` 8, voz `piper:pt_BR-cadu-medium`, `nomesDasCurvas` "nomes". Eu **não mudo o arquivo**. Decida antes de B1 se mantém. Se mantiver "inteira", a conta por curva fica **sem controle** (como no 57).
- **A variante por curva** (escopo "uma", trocando a curva instruída entre os blocos): troque na janela "Engenheiro", **antes da volta de saída de cada bloco B**, o escopo para "uma" e a curva. Use, por exemplo, a **Descida do Lago (C04) em B1** e a **Junção (C12) em B2**, e me diga as curvas. Essa variante é descritiva (a perda da curva instruída contra a mesma curva em A) e **só vale se você me avisar as escolhas antes**. **Se você quiser a medida principal pura, deixe "inteira" nos dois B** (não misture as duas).
- **O preset (o mesmo nos quatro blocos):** o da prática de 03/12: `vhe_interlagos`, traçado `gp`, `rss_formula_rss_3_v6_2026`, acerto padrão, seco, `sol_04_windy`, pista a 29 °C e ar a 26 °C, `SUN_ANGLE=-16`. Mesma câmera, assistências, combustível e pneu. Nunca o Ctrl+C.
- **O clima (lição do 57):** anote, no Content Manager, **o clima exato** que você escolheu (a predefinição e a temperatura) e **não deixe o clima mudar entre os blocos** (o 57 teve o clima do jogo mudando de um bloco para o outro). Se mudar, **me diga qual bloco e quando**.
- **Antes de começar:** o computador sem testes pesados rodando (nada de pytest, treino ou leitura de gravações) e o `acs.exe` **só** o do jogo. Eu não rodo contas pesadas enquanto o `acs.exe` estiver aberto.

## O roteiro (cerca de 1h30, em até 15 minutos de pista por bloco)

**Antes de A1** (jogo fechado; porta 8000 livre):

1. Confira a porta 8000:

   ```powershell
   Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue | Select-Object LocalPort, State, OwningProcess
   ```

   Não deve mostrar nada. Se mostrar, o backend anterior continua vivo: feche a janela dele (ou encerre a árvore com `taskkill /PID <número> /T /F`, só do processo que você reconhecer) e rode de novo.

2. Confira que o app do jogo está instalado (**True**):

   ```powershell
   Test-Path D:\SteamLibrary\steamapps\common\assettocorsa\apps\lua\radio_engenheiro\manifest.ini
   ```

   Se der **False**, rode o `instalar.ps1` (ele pergunta a pasta; Enter aceita; pede um "s"):

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-telemetry-analyzer\tools\csp_app\instalar.ps1
   ```

3. **O app do jogo do pedido 58 tem de estar instalado** (as correções do 58): o `instalar.ps1` copia o app da pasta principal, que tem a correção. Rode-o de novo se não tiver certeza, e depois o `Test-Path` do passo 2.
4. Abra **o backend uma vez só**, com o engenheiro **ligado** (sem a variável), e deixe-o aberto durante os quatro blocos. Confira a linha de partida (`Uvicorn running on http://127.0.0.1:8000`) sem erro de "address already in use":

   ```powershell
   Set-Location C:\Users\Dokas\Desktop\f1-telemetry-analyzer; Remove-Item Env:AT_ENGENHEIRO -ErrorAction SilentlyContinue; .\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend
   ```

   (Atenção: é o mesmo comando do roteiro do 57. Subir o backend com a raiz no repositório regrava `data\cache\tracks`, a fonte da geometria do ML; para isolar, use a variável `AT_BACKEND_RUNTIME_ROOT` apontando para uma pasta de trabalho, mas aí confira antes que o app do jogo ainda acha o backend.)

**Antes de cada bloco:** a ordem é **A1, B1, B2, A2**.

5. No jogo, abra as janelas do app que você usa (**Rádio, Minimapa com o fantasma e Engenheiro**; use as mesmas nos quatro blocos e me diga quais).
6. **Bloco A (A1 e A2):** na janela "Engenheiro", clique no botão **ligado/desligado** até aparecer **"Engenheiro desligado"**, **antes da volta de saída**. (Se o botão falhar, pelo PowerShell, com o backend aberto: `Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/radio/engenheiro/config -ContentType 'application/json' -Body '{"ligado":false}'`.)
7. **Bloco B (B1 e B2):** a mesma janela mostrando o engenheiro **ligado** (clique de novo, ou `-Body '{"ligado":true}'`), com as chaves que você decidiu. **Não mexa mais nelas até o fim de B2.**
8. **Confira que está gravando:** depois da volta de saída, antes das voltas que contam, confira se apareceu uma pasta nova em `C:\Users\Dokas\Desktop\f1-telemetry-analyzer\data\recordings`, com a data e a hora de agora. **Se não aparecer, pare e me chame** (foi a falha do A2 do 57).
9. A volta de saída e depois **8 voltas que contam** (limpas), em até 15 minutos. Se der, uma ou duas a mais: entram as 8 primeiras. Se rodar ou entrar nos boxes, me diga qual volta.
10. **Saia do jogo** e anote a hora. **Pausa de 5 minutos, fora do jogo, em todas as trocas** (inclusive B1 → B2). O backend fica aberto e nada mais muda, a não ser o botão do passo 6 ou 7.
11. Depois de **A2**, saia do jogo, **feche o terminal do backend** e confira a porta 8000 livre (passo 1). **Deixe o `ligado` como estava no fim e me diga.**

**Durante toda a sessão:** nenhuma tela do app do Windows aberta e nenhuma tela de análise.

## O que você me diz quando terminar ("terminei a ABBA do engenheiro")

- as horas de cada bloco e se algum foi reiniciado (o jogo fechado e aberto no meio) e qual;
- o clima do jogo nos quatro blocos e se mudou;
- a câmera, o combustível e o pneu, iguais ou não;
- as janelas do app abertas em B1 e B2 (e se foram as mesmas em A1 e A2);
- as chaves do engenheiro nos blocos B (se mudou alguma) e, se fez a variante por curva, as curvas de cada B;
- se ouviu ou viu algum retorno do engenheiro (fala, bipe ou marca) em A1 ou A2;
- se alguma volta foi entrada nos boxes ou rodada que você queira declarar;
- se a porta 8000 mostrou algum backend vivo.

## O que eu faço depois (ADR 0037, item 5)

1. **A conferência:** os quatro blocos e a ordem; o preset de cada um (`race.ini`, `assists.ini`); as chaves; o registro do engenheiro (A: sem `lembrete`/`retorno`/`plano`/`conferencia`, com `config ligado: false`; B: com eles); o app do jogo instalado nos quatro blocos.
2. **As contas:** a mediana das limpas de A (A1 e A2) menos a de B (B1 e B2); o bootstrap estratificado por bloco (semente 59, 10.000, percentis); as secundárias do ADR 0036, item 3.3 (completas, taxa de limpas, os pares vizinhos, a regressão com a ordem, a perda por curva). Intervalo todo acima de zero = "o engenheiro acrescenta"; todo abaixo = "o engenheiro atrapalha"; contendo o zero = "não confirmado".
3. **O que eu não faço:** não mudo regra, não troco bloco e não refaço conta para mudar veredito.
