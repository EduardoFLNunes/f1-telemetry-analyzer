# Pedido 56 — Envio e merge dos pedidos 52 e 55, e a `develop` na `main`

**De:** Eduardo. **Data:** 06/12/2026.
**Tipo:** manutenção do git. Nenhum código, dado, modelo ou regra muda: só envios e merges.

**Ao mandar executar este pedido, eu aprovo:**
1. enviar ao GitHub as branches `etapa/engenheiro` (pedido 52) e `etapa/avaliacao-do-aprendizado` (pedido 55), **só por avanço simples**;
2. o merge das duas em `develop`, nessa ordem, numa pasta nova, e o envio de `develop` por avanço simples;
3. guardar a `main` local de hoje na tag local `archive/main-local-2026-06-20`, que **não é enviada**, e apontar a `main` local para a `origin/main`;
4. o merge de `develop` em `main` e o envio de `main` por avanço simples;
5. nada além disso: nenhum push forçado, nenhuma branch apagada (local ou remota), nenhum histórico reescrito no remoto e nenhuma tag enviada.

**Quando começar:** num chat novo, com as sessões dos pedidos 52 e 55 paradas (sem turno em andamento). Nenhuma outra ferramenta trabalha nas pastas enquanto este pedido roda.

**Prazo:** a defesa é entre 08 e 14/12 e a entrega em 15/12. A pasta principal e a do 55 não mudam neste pedido, então o app que eu uso na defesa continua como está.

## Contexto

1. **O remoto** é `origin` (`https://github.com/EduardoFLNunes/f1-telemetry-analyzer.git`), público desde o pedido 41.
2. **O que o Cowork viu em 06/12, pelos arquivos de `.git`** (confira, porque pode ter mudado):
   - `etapa/engenheiro`: local em `f0b0c00f` (03/12, 09h24), remota em `96b80f58` (26/11);
   - `etapa/avaliacao-do-aprendizado`: local em `1901e44a` (03/12, 23h45), remota em `724c990e` (02/12). O relatório da prática do 55 diz que nada foi enviado depois;
   - `develop`: local e remota em `3c88f9ff` (02/12), com os pedidos até o 54. Pelo reflog, nem o 52 nem o 55 entraram nela;
   - `main` local em `44f6d9d0` (20/06) e `origin/main` em `dd9ba8d0` (25/08).
3. **A `main`, pelo relatório do pedido 41:**
   - a local tem um único commit próprio, o merge vazio `44f6d9d0`, com a árvore idêntica à do pai `5fdadf60`, e está divergente da remota (1 à frente, 68 atrás);
   - a `origin/main` está inteira dentro de `develop`. Por isso o merge de `develop` sobre a `origin/main` é um avanço do remoto, sem reescrever nada.
4. **O conflito já previsto** (`docs/backlog.md`): o índice dos ADRs, `docs/decisoes/README.md`, tem a linha do 0033 na `etapa/engenheiro` e a do 0034 em `develop`. O 0035 está na branch do 55.
5. **As pastas:** pelo pedido 55, a principal está com o pedido 52, e a do 55 é `C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55`. Pode haver outras.
6. **O que nunca vai para o git:** `data/recordings`, `data/ml`, a pasta `recordings/` da raiz, os instaladores de `versoes/` e os tempos da linha de base 1, que o pedido 55 deixou fora do repositório.

## Parte A — Conferir antes (só leitura)

1. **As pastas:**
   - `git worktree list` e, em cada pasta, `git --no-optional-locks status`;
   - se houver mudanças sem commit em arquivos rastreados nas pastas do 52 ou do 55, pare e me diga quais são. Não commite, não guarde em stash e não descarte nada;
   - uma trava do git não é apagada sem me perguntar.
2. **O remoto:** `git fetch origin --prune` e confira os hashes do contexto, item 2. Se alguma remota estiver à frente da local, ou divergente, pare e relate.
3. **As relações entre as branches:**
   - `git merge-base` entre `develop`, `etapa/engenheiro` e `etapa/avaliacao-do-aprendizado`;
   - se a branch do 55 já contém commits do 52;
   - se a `origin/main` está contida em `develop` (`git merge-base --is-ancestor origin/main develop`). Se não estiver, a Parte D não roda: relate.
4. **Nos commits que ainda não estão no remoto,** das duas branches:
   - arquivos acima de 50 MB;
   - segredos, com os termos do pedido 41, Parte A, item 6. Se achar algo que pareça um segredo de verdade, pare e relate o arquivo e a linha, **sem copiar o valor**;
   - arquivos de `recordings/`, `data/recordings` ou `data/ml`, e qualquer arquivo com os tempos da linha de base 1.
5. **Os testes de hoje em `develop`,** antes de qualquer merge, para saber o que já falhava (Parte C, item 5). Rode-os na pasta nova da Parte C, logo depois de criá-la.

## Parte B — Enviar as duas branches

1. `git push origin refs/heads/etapa/engenheiro:refs/heads/etapa/engenheiro` e o mesmo para `etapa/avaliacao-do-aprendizado`. Só avanço simples. Nunca `--force` nem `--force-with-lease`.
2. Confira com `git ls-remote origin` que cada uma tem o hash da local.

## Parte C — Os merges em `develop`, numa pasta nova

1. **A pasta:** `git worktree add C:\Users\Dokas\Desktop\f1-telemetry-analyzer-56 develop`. Se `develop` já estiver aberta em outra pasta, pare e me diga.
2. **O texto deste pedido** está sem commit em `docs\prompts\` da pasta principal. Copie-o para a pasta do 56 e faça dele o primeiro commit em `develop`. A cópia da pasta principal não é mexida.
3. **Os merges, nessa ordem,** cada um com `--no-ff`:
   - `git merge --no-ff etapa/engenheiro -m "Merge do pedido 52: o engenheiro que acompanha a volta"`;
   - `git merge --no-ff etapa/avaliacao-do-aprendizado -m "Merge do pedido 55: a avaliação do aprendizado e o histórico do piloto"`.
4. **Os conflitos:**
   - em tabelas e listas de documentos (o índice dos ADRs, o `docs/backlog.md`, os índices de `docs/`): fique com as linhas dos dois lados, na ordem dos números ou das datas;
   - em qualquer outro arquivo (código, configuração, dados versionados, testes): não resolva. Pare e relate o arquivo e o que cada lado tem; eu decido;
   - se for preciso parar, `git merge --abort` volta ao estado de antes.
5. **Os testes, depois de cada merge:**
   - o backend, com o Python da pasta principal pelo caminho completo (`C:\Users\Dokas\Desktop\f1-telemetry-analyzer\.venv\Scripts\python.exe -m pytest`), rodando o código da pasta do 56;
   - o frontend, só se der para rodar sem instalar nada (a pasta nova não tem `node_modules`). Se não der, registre;
   - um teste que já falhava na Parte A, item 5, não para o pedido. Um teste que passou a falhar depois do merge para: relate, sem mudar o teste nem o código.
6. **O backlog:** depois dos merges, tire do `docs/backlog.md` a linha "O índice dos ADRs vai precisar de ajuste à mão no merge do pedido 52", num commit próprio.
7. **O envio:** `develop` por avanço simples, conferido com `git ls-remote origin`.

## Parte D — `develop` na `main`

1. **Antes:** confira de novo que a `origin/main` continua em `dd9ba8d0` e está contida em `develop`. Se não, pare.
2. **A `main` local:**
   - guarde-a na tag local `archive/main-local-2026-06-20` (`git tag archive/main-local-2026-06-20 main`). Ela não é enviada;
   - aponte a `main` local para a remota: `git branch -f main origin/main`. Se a `main` estiver aberta em alguma pasta, pare.
3. **O merge,** na pasta do 56: `git switch main` e `git merge --no-ff develop -m "Versão do TCC: entrega de 15/12/2026"`. Não deve haver conflito, porque a `origin/main` está dentro de `develop`. Se houver, `git merge --abort` e pare.
4. **Os testes,** como na Parte C, item 5.
5. **O envio:** `git push origin refs/heads/main:refs/heads/main`, só por avanço simples, conferido com `git ls-remote origin`. Se o GitHub recusar por proteção da branch, pare e me diga. Não mude a configuração do repositório.
6. **Volte a pasta do 56 para `develop`** (`git switch develop`).
7. **A branch padrão do GitHub:** diga qual é (`git remote show origin`, linha "HEAD branch"), sem mudar nada.

## Parte E — Propor, sem executar

Liste, com o motivo e o risco de cada um, para eu decidir:
- apagar as pastas do 55 e do 56 (`git worktree remove`), e o que se perde em cada uma;
- apagar as branches locais já contidas em `develop` (a lista do pedido 41 mais as de agora);
- uma tag de versão na `main`, por exemplo `v1.0.0-tcc`, para marcar a entrega.

## Regras gerais

- **Não invente resultados.** O que não for conferido é "não conferido".
- **Não instale nem atualize nada.** Se faltar uma ferramenta, pare e pergunte.
- **Não reescreva histórico no remoto, não force envio e não apague nada,** local ou remoto, além do que as Partes C e D aprovam.
- **Não contorne nenhuma trava:** nada de `--no-verify`. Se algo parar, pare também e registre o motivo.
- **Não toque na pasta do jogo nem na pasta da pista.** O `data.acd` e os arquivos do carro nunca são abertos.
- **As gravações e os dados só são lidos,** e nenhum deles vai para o git.
- **A autenticação** é a que o git já tem. Se pedir login, se o envio for recusado ou se o remoto tiver divergido, pare e me avise. Se o controle de permissões da sessão recusar um envio, deixe no relatório os comandos para eu rodar pelo terminal. Nenhum token ou senha no chat, nos arquivos ou no relatório.
- **Uma sessão de implementação por vez** (ADR 0008).
- **Documentos em português, com CRLF.**
- **Relatório** em `docs/handoff/2026-12-06_56_merge-dos-pedidos-52-e-55-e-main_relatorio.md`, na pasta do 56, sem commit (a próxima sessão commita), com:
  - as conferências da Parte A, com o resultado de cada uma;
  - cada merge: o hash, os conflitos e como foram resolvidos;
  - os testes antes e depois de cada merge: quantos passaram, falharam e foram pulados;
  - o que foi enviado: a ref, o hash local e o hash no remoto depois;
  - o que não foi feito e por quê;
  - as propostas da Parte E.
- Se algo do contexto não bater com o repositório, pare e registre no relatório.
