# Pedido 60: o roteiro do teste da L3 no jogo (para você)

**Não foi dirigido.** São cerca de 1h30: 5 blocos de 9 voltas, com a IA dirigindo (Ctrl+C). Critério: ADR 0038.

**Eu não recomendo rodar** (veja o relatório). Este roteiro é para o caso de você decidir rodar.

## Antes de começar

- **Não arquive a sessão do pedido 60 nem apague a pasta de trabalho dela** até o resultado: o `registro.csv` dos blocos fica só nela.

- **Termine a ABBA do engenheiro e feche o terminal do backend** (a porta 8000 livre). Este teste usa o **app instalado** para gravar.
- **A troca da linha é a sua autorização:** os comandos abaixo escrevem na cópia `vhe_interlagos_teste_m1`, na pasta do jogo. A pista original nunca é escrita.
- **Não aperte "Atualizar coach"** nem rode o `atualizar_coach` enquanto houver gravações da cópia sem o resultado.
- **Preset:** o "pedido 47 [teste]", sem mudança (o mesmo dos pedidos 47 e 50), pista "Interlagos [teste]".
- Rode tudo a partir desta pasta:

```powershell
cd C:\Users\Dokas\Desktop\f1-telemetry-analyzer\.claude\worktrees\funny-shannon-99fe89
```

Se essa pasta não existir mais, me peça para refazer: a L3 sai igual (`python -m ml.scripts.l3 montar`), na branch `etapa/modelo1-l3`.

## A cópia da pista

Com o jogo fechado, tente criar. Se disser "a copia ja existe", está certo; siga.

```powershell
powershell -ExecutionPolicy Bypass -File tools\pista_teste\criar_copia.ps1
```

## Os cinco blocos, nesta ordem

Antes de **cada** bloco: saia do jogo, rode o comando do bloco, confira a linha "pronto: ..." e só então abra o jogo. Em cada bloco: a volta de saída e mais 8 voltas (a primeira lançada não conta, contam as 7 seguintes); uma a mais não atrapalha. Saia do jogo ao terminar.

Bloco 1 (C0):

```powershell
powershell -ExecutionPolicy Bypass -File tools\pista_teste\trocar_linha.ps1 -Condicao C0
```

Bloco 2 (L2):

```powershell
powershell -ExecutionPolicy Bypass -File tools\pista_teste\trocar_linha.ps1 -Condicao L2
```

Bloco 3 (L3):

```powershell
powershell -ExecutionPolicy Bypass -File tools\pista_teste\trocar_linha.ps1 -Condicao L3
```

Bloco 4 (L2):

```powershell
powershell -ExecutionPolicy Bypass -File tools\pista_teste\trocar_linha.ps1 -Condicao L2
```

Bloco 5 (C0):

```powershell
powershell -ExecutionPolicy Bypass -File tools\pista_teste\trocar_linha.ps1 -Condicao C0
```

- **Não troque a ordem e não repita um `trocar_linha` sem necessidade.** Cada troca registrada depois de 12/12 às 21h11 conta como um bloco; uma a mais faz o resultado parar. Se precisar repetir, me diga qual.
- Intervalos curtos entre os blocos, sem mudar o clima.

## Depois

Diga **"terminei o teste da L3"**, com o que saiu do roteiro (um bloco reiniciado, uma rodada, o clima). Eu rodo o resultado, com o jogo fechado. Ele **lê** o `fast_lane.ai` e o `pit_lane.ai` originais na pasta do jogo, sem escrever.

```powershell
C:\Users\Dokas\Desktop\f1-telemetry-analyzer\.venv\Scripts\python.exe -m ml.scripts.l3 resultado --handoff ..\docs\handoff\2026-12-12_60_modelo1-volta-mais-rapida
```

(esse é rodado de dentro de `backend\`).

A volta de referência do app **não** muda sozinha, qualquer que seja o resultado.
