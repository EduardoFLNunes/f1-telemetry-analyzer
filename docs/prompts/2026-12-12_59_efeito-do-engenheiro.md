# Pedido 59 — O efeito do engenheiro, sozinho

Escrito em 12/12/2026, a pedido do Eduardo, depois do pedido 57. Quando começar: já, num chat novo.

## O que este pedido responde

O pedido 57 mediu o sistema inteiro (rádio, minimapa com fantasma, marca no asfalto e engenheiro) contra nada. O resultado:

- **ABBA de 10/12:** com o sistema, +2,36 s na mediana das voltas limpas (intervalo de 95% de +0,78 a +2,71 s), **confirmado**.
- **Retenção de 11/12 (sem o sistema):** +1,70 s contra o A1, de −0,50 a +5,27 s, **não confirmada**.
- **Série temporal (04/10 a 26/11):** o degrau com o sistema de −0,06 s, de −1,42 a +1,79 s, **não confirmado**. A curva de aprendizado foi confirmada.
- **Por curva (ABBA):** as curvas instruídas pelo engenheiro não ganharam mais que as de controle. As de controle ganharam proporcionalmente mais.

Falta saber **o que o engenheiro, sozinho, adiciona**. A ABBA não separa o engenheiro dos outros três elementos. Este pedido junta as medidas que respondem isso, das que não pedem jogo às que pedem, e deixa pronto o roteiro da que o Eduardo dirige.

O relatório do 57 está em `docs/handoff/2026-12-06_57_efeito-do-sistema_relatorio.md`, na branch `etapa/efeito-do-sistema` (já no GitHub, até o commit `e273a068`). Os scripts de leitura e de bootstrap do 57 e do 55 devem ser reaproveitados, não reescritos.

## Parte 0 — A pasta

- Confirme que `etapa/efeito-do-sistema` está no GitHub e igual à local (`git ls-remote`).
- Crie a pasta nova a partir dela: `git worktree add C:\Users\Dokas\Desktop\f1-telemetry-analyzer-59 -b etapa/efeito-do-engenheiro etapa/efeito-do-sistema`.
- Use o `.venv` da pasta principal. A pasta principal só é lida. Não toque nas pastas -47, -48, -53, -55 e -57, nem na pasta do jogo e na da pista.
- `develop` já tem a correção do engenheiro do pedido 58 (merge `155bca88`), mas não tem a branch do 57. Não faça merge em `develop` neste pedido.

## Parte A — O ADR 0037 (antes de qualquer número)

Registre, antes de calcular qualquer coisa nova, num ADR (confira o número livre; deve ser 0037):

- as perguntas, as definições e as medidas das Partes B a D;
- como a "instrução aplicada" é decidida (a regra do registro `.engenheiro.jsonl`, sem olhar o tempo);
- a regra de volta limpa, de rodada e a origem (as do ADR 0035 e 0036, com a correção de ida aos boxes do 57);
- o bootstrap (10.000 reamostragens, semente 59, intervalos de percentis) e o critério (o intervalo todo de um lado de zero);
- o que cada resultado quer dizer, inclusive o negativo e o não conclusivo, antes de ver os números.

Commite o ADR antes das contas, e diga no relatório o horário dos dois.

## Parte B — A obediência e o efeito, nas gravações (sem dirigir)

Pergunta: **quando o Eduardo aplica uma instrução do engenheiro, a perda de tempo naquela curva cai?**

- **Os dados:** as sessões com o engenheiro (os registros `*.engenheiro.jsonl` em `data\recordings`: as de 20 a 26/11, a de 03/12 e B1 e B2 de 10/12). Confira o formato de cada versão do engenheiro antes de usar os campos; o do 0.12.1 e o do 58 não são iguais.
- **A conta, por curva e por volta:** cada instrução tem "aplicada" ou "não aplicada" (o campo `aplicada` do evento `retorno`, ou o que o ADR definir). Compare a perda de tempo na mesma curva na volta seguinte, aplicada contra não aplicada.
- **Descreva** o tamanho das duas condições. Se uma tiver menos de 5 casos, diga "não conclusivo" e não conclua.
- **Cuidado:** é observacional. A instrução é mais provável de ser aplicada quando é fácil, e isso pode inflar o efeito. Diga isso no texto. Se possível, compare também as voltas seguintes de curvas que **não** foram instruídas na mesma volta, como controle.
- **Para cada tipo de instrução** (frear mais cedo, frear mais leve, tirar o pé, traçado), a mesma conta, só descritiva.

## Parte C — As curvas instruídas contra as de controle, por tipo (sem dirigir)

A ABBA já tem 9 curvas instruídas e 5 de controle. O resultado foi que as de controle ganharam mais. Refine:

- por tipo de curva (frenagem forte, frenagem leve, de apoio) e por tipo de instrução;
- na ABBA e na retenção separadas;
- as curvas que o Eduardo disse que atrapalharam (Ferradura e Junção) e a que ajudou (S do Senna), como descrição.

Resultado só descritivo se algum grupo tiver menos de 5 voltas.

## Parte D — O questionário (sem dirigir)

Escreva um questionário curto para o Eduardo responder, **por curva** (as 14) e no geral:

- a instrução ajudou, atrapalhou ou foi indiferente;
- se ele a entendeu, se veio na hora certa e se falou demais;
- a carga mental de 0 a 10 (escala NASA-TLX reduzida).

Entregue as perguntas em `docs/handoff/` num formato que ele possa preencher no chat. As respostas entram como dados, com a data. Não decida pelo Eduardo: ele responde.

## Parte E — O roteiro da sessão que isola o engenheiro (ele dirige)

Escreva o roteiro, no mesmo formato da Parte B do relatório do 57, de uma sessão **ABBA do engenheiro**: o bloco A tem o rádio, o minimapa com o fantasma e a marca no asfalto, **sem** o engenheiro; o bloco B tem o sistema inteiro. Quatro blocos (A, B, B, A), 8 voltas limpas cada, em até 15 minutos, no mesmo dia, com as correções do 58 instaladas.

- Use as lições do 57: conferir a porta 8000 livre, `Test-Path` do app em cada troca, a gravação nova depois da volta de saída (parar se não houver), a mesma configuração de clima do Content Manager nos quatro blocos (anote-a, e diga ao Eduardo para **não deixar o clima mudar** entre os blocos, ou registrar se mudar), o computador sem testes pesados rodando e o `acs.exe` aberto.
- Diga como ligar o rádio e o fantasma sem o engenheiro (a chave `ligado=false` do `engenheiro_config.json`, com o app instalado, em vez de `AT_ENGENHEIRO=desligado`; confira no código como o backend trata cada caso e diga qual é o certo).
- Ofereça a variante **por curva**: escopo "uma", trocando a curva instruída entre os blocos.
- **Não conte a ABBA.** Quem dirige é o Eduardo. Se ele disser "terminei", faça a conferência e as contas do ADR 0037, como o 57 fez.

## Parte F — O texto para a monografia

- O que o engenheiro, sozinho, mostrou em cada medida (B, C, D e, se houver, E).
- O que **não** foi medido (o engenheiro isolado, se a Parte E não for dirigida), como limitação e trabalho futuro.
- O quadro-resumo junto com o do 57 (série temporal, ABBA, retenção, as medidas do engenheiro).
- Um parágrafo para o capítulo 5 (objetivo h) que **não passe** do que os dados dizem: um piloto, um simulador, uma pista.

## Travas

- **Resultado é resultado:** se nada for confirmado, o relatório diz isso e a monografia entra com o negativo. Nenhuma conta é refeita para mudar um veredito.
- **O jogo:** antes de cada conta pesada, confira se o `acs.exe` está aberto; se estiver, espere.
- **Nada é gravado em `data\recordings`,** nada é apagado, movido ou copiado para o git. As gravações são só lidas.
- **O que nunca vai para o git:** `data/recordings`, `data/ml`, a pasta `recordings/` da raiz, os instaladores de `versoes/`.
- **Envio ao GitHub:** só da branch `etapa/efeito-do-engenheiro`, por avanço simples, **se o Eduardo pedir**. Nunca `--force`, nem tags, nem `main`, nem `develop`.
- **Não instale nem atualize pacotes.** Use o advisor antes de escrever o ADR 0037 e antes de dar o pedido por terminado.
- Uma sessão de implementação por vez (ADR 0008). Antes de cada commit, confirme a pasta e a branch.
- Responda em português. Relatório em `docs/handoff/2026-12-12_59_efeito-do-engenheiro_relatorio.md`, como manda o `CLAUDE.md`, com o pedido, a branch, os commits e os arquivos gerados no começo.

## Prazo

A defesa vai de 08 a 14/12 e a entrega é em 15/12. A ordem de prioridade é A, B, C, D, F e depois E (só o roteiro). Se o tempo apertar, entregue A a D e F com o que há, e diga o que ficou de fora.
