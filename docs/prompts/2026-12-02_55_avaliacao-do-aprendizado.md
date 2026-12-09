# Pedido 55 — A avaliação do aprendizado e o histórico do piloto

**De:** Eduardo. **Data:** 02/12/2026.
**Tipo:** avaliação (o protocolo da seção 3.10 da monografia), análise dos meus dados e figuras da monografia. O engenheiro, o rádio, os modelos e o store v2 não mudam neste pedido.

**Quando começar: agora, numa pasta separada** (`C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55`), porque a pasta principal está com a correção urgente do pedido 52 e a pasta do 53 está com a continuação dele. A pasta principal só é lida.

**Prazo:** o TCC é apresentado na semana que vem e entregue em 15/12. Vou dirigir a linha de base **hoje, 02/12**. A prática depende da correção urgente do 52, e a retenção vem pelo menos 24 h depois da prática. Preciso da análise completa até **segunda, 07/12**. **Resultado negativo ou não conclusivo também é resultado:** ele substitui o "não foi executado" da monografia.

## Contexto

1. **O protocolo já está fixado na monografia** (seção 3.10), e nenhuma regra dele muda:
   - **linha de base:** duas sessões sem o engenheiro, para medir o tempo e o ruído de cada trecho;
   - **prática:** sessões com o engenheiro ligado, uma curva de foco por vez;
   - **retenção:** uma sessão sem o engenheiro, pelo menos 24 horas depois da última prática;
   - **a medida principal:** o tempo nos trechos das curvas instruídas, contra a volta do modelo;
   - **o critério:** a mediana na retenção fica abaixo da mediana da linha de base por mais que o ruído do trecho, com o intervalo de 95% por bootstrap das voltas acima de zero;
   - **o controle:** os trechos não instruídos, para separar o efeito do engenheiro do ganho geral de familiaridade com a pista.
2. **O desenho é de caso único** (Kazdin, 2011), com um piloto, eu. A conclusão vale só para mim.
3. **O histórico:** muitas sessões de outubro ficaram fora do store, por causa da origem desconhecida das voltas (a IA e eu na mesma sessão) ou do equipamento anterior. Com isso, a minha evolução no período em que as ferramentas do sistema já existiam dentro do jogo sumiu da monografia. A tela Evolução mostra o meu melhor tempo caindo de cerca de 1:29 a 1:30, no começo de outubro, para cerca de 1:26,5, em 24/10. Quero esse histórico completo e conferido, para entrar na monografia como a evolução do meu desempenho durante o desenvolvimento.

## Parte 0 — A pasta

1. **Eu crio a pasta** antes de abrir a sessão:
   ```powershell
   git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer worktree add C:\Users\Dokas\Desktop\f1-telemetry-analyzer-55 -b etapa/avaliacao-do-aprendizado develop
   ```
   Confira a branch `etapa/avaliacao-do-aprendizado`, a partir de `develop`, sem mudança sem commit.
2. **O texto deste pedido** está sem commit em `docs\prompts\` da pasta principal. Copie-o para a pasta do 55 e faça dele o primeiro commit. A cópia da pasta principal não é mexida.
3. **O Python:** o ambiente da pasta principal, pelo caminho completo (`C:\Users\Dokas\Desktop\f1-telemetry-analyzer\.venv\Scripts\python.exe`), rodando o código da pasta do 55.
4. **Os dados da pasta principal são só lidos,** pelo caminho completo. Nada é escrito na pasta principal.
5. **O processador:** antes de cada conta pesada, confira se o `acs.exe` está aberto. Se estiver, espere.

## Parte A — Registrar antes de qualquer sessão (ADR 0035)

Escreva o **ADR 0035, "A avaliação do aprendizado: os detalhes do protocolo"** (confira o número) e commite-o **antes da primeira sessão da linha de base**. Ele fixa o que a seção 3.10 deixou em aberto:

1. **"Sem o engenheiro" quer dizer sem nenhum retorno do sistema** na linha de base e na retenção: o engenheiro e o rádio desligados, as janelas do app do jogo fechadas e nenhuma tela do app do Windows aberta durante a sessão. A gravação fica ligada. Entre as sessões da linha de base, e entre a prática e a retenção, eu não abro as telas de análise.
2. **A prática** usa o engenheiro com a correção urgente do 52 (a voz, os nomes das curvas e a instrução com a ação), no **escopo de uma curva, a de foco**, para que as outras curvas fiquem sem instrução e sirvam de controle. O rádio fica ligado, como no uso normal.
3. **As condições, iguais em todas as sessões:** a pista original, o mesmo carro, o mesmo preset (acerto, combustível, pneu, temperatura, aderência da pista fixa e horário), a mesma câmera e as mesmas assistências. Nunca o Ctrl+C.
4. **O tamanho das sessões:**
   - linha de base e retenção: 10 voltas válidas que contam, além da volta de saída, em até 25 minutos;
   - prática: pelo menos 15 voltas válidas, em até 40 minutos;
   - as duas sessões da linha de base podem ser no mesmo dia, com uma pausa de pelo menos 15 minutos, saindo do jogo.
5. **Os trechos:** os das 14 curvas do projeto, os mesmos do engenheiro. O tempo de cada trecho é medido contra a volta do modelo, volta a volta.
6. **As curvas instruídas** são as que receberam pelo menos uma fala ou um bipe do engenheiro na prática. As outras são o controle.
7. **O ruído do trecho** é o desvio padrão do tempo do trecho nas voltas da linha de base.
8. **A conta do critério,** para cada curva instruída e para a soma delas:
   - a diferença é a mediana da linha de base menos a mediana da retenção (positiva quando eu fiquei mais rápido);
   - o intervalo de 95% sai do bootstrap das voltas, com 10.000 reamostragens e semente fixa;
   - passa quando a diferença é maior que o ruído e o intervalo fica todo acima de zero.
9. **O controle:** a mesma conta nos trechos não instruídos.
   - **Efeito do engenheiro:** só quando a soma das instruídas passa no critério e o ganho delas é maior que o das não instruídas, com o intervalo de 95% da diferença entre os dois ganhos acima de zero.
   - **Familiaridade:** quando as instruídas e as não instruídas melhoram por igual.
   - **Não conclusivo:** qualquer outro caso.
10. **O tempo de volta** (a melhor e a mediana por fase) é relatado como descrição, fora do critério.
11. **Nenhuma regra muda depois de ver os números.** Uma sessão que não cumprir o item 3 ou 4 é registrada e fica fora, sem ser trocada por outra escolhida depois.

## Parte B — O roteiro das sessões, para mim

Logo depois do commit do ADR, e antes de qualquer conta pesada, ponha no relatório um roteiro curto, passo a passo, para cada fase. **Pare aí** até eu dirigir.

1. **Qual app gravar:** a pasta principal está com o 52 mudando o código. Diga se eu gravo pelo app instalado ou de outro jeito, e por quê. A gravação precisa ir para os dados da pasta principal, com a origem das voltas e a geometria oficial.
2. **Como desligar o retorno** na linha de base e na retenção (o engenheiro, o rádio e as janelas do app do jogo) e como ligar na prática (o engenheiro no escopo de uma curva).
3. **O preset:** onde conferir que é o mesmo das sessões anteriores.
4. **Como conferir, depois de cada sessão,** que ela gravou, quantas voltas válidas tem e que a origem é minha, sem eu abrir as telas de análise. Faça você essa conferência quando eu avisar que terminei, só com o número de voltas válidas e a origem.
5. **A prática só começa** depois de eu confirmar que o engenheiro corrigido do 52 fala no jogo.

## Parte C — A análise (depois da retenção)

1. **A conta do ADR 0035,** com as curvas instruídas, o controle, a soma e o veredito.
2. **As figuras,** em PNG de 300 dpi, Times New Roman, em português, vírgula decimal e sem título dentro da figura, em `docs/monografia/imagens/`:
   - o tempo de cada trecho na linha de base e na retenção, com o intervalo de 95%, separando as instruídas do controle;
   - o tempo de volta por fase (linha de base, prática e retenção), volta a volta.
3. **Os números** em `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_numeros.json`.
4. **Sugestões de texto** para a seção 4.x da monografia e para a conclusão h, no estilo da monografia: frases curtas, com pontos e vírgulas, sem ponto e vírgula nem dois-pontos no meio do texto.

## Parte D — O histórico do piloto (sem jogo, pode começar já, com o `acs.exe` fechado)

1. **Todas as gravações de Interlagos com este carro,** inclusive as que ficaram fora do store, com uma linha por sessão:
   - a data;
   - o equipamento (antes ou depois do volante e dos pedais novos, de 01/10);
   - as ferramentas do sistema que já existiam dentro do jogo naquela data (o coach, o rádio, o minimapa com o fantasma, o delta, a marca de frenagem, o engenheiro), pela data do merge e da versão instalada do app do jogo no histórico do git e nos relatórios;
   - as voltas válidas por origem (minha, da IA, mista ou desconhecida);
   - a minha melhor volta e a mediana.
2. **A origem:** só entra como minha a volta com a origem confirmada pelo `isAIControlled` (ADR 0014). Uma volta sem o sinal gravado é "desconhecida" e fica numa coluna à parte, nunca somada às minhas. As sessões de demonstração ficam fora.
3. **Os números que quero na monografia, conferidos:**
   - a minha melhor volta de todas, com a data e a sessão (a tela Evolução sugere cerca de 1:26,5, em 24/10);
   - quantas voltas minhas, válidas, ficaram abaixo de 1:28,000, em quais sessões;
   - a melhor e a mediana da primeira semana de outubro contra as do fim de outubro e de novembro.
4. **A figura:** a melhor volta e a mediana por sessão, ao longo do tempo, com o equipamento e a chegada de cada ferramenta marcados no eixo do tempo, e a volta do modelo (1:24,552) como linha de referência.
5. **O texto sugerido** descreve a evolução como o desempenho do piloto durante o desenvolvimento. Ele diz também o que impede atribuí-la ao sistema: a prática na pista, a troca do equipamento e as mudanças do próprio sistema. A atribuição é o papel do protocolo das Partes A a C.
6. **Se algum número não bater** com a tela Evolução, pare nesse item e registre a diferença e a causa.

## Regras gerais

- **Não invente resultados.** O que os dados não confirmam é "não confirmado".
- **Não toque na pasta do jogo nem na pasta da pista.** O `data.acd` e os arquivos do carro nunca são abertos.
- **As gravações e os dados da pasta principal só são lidos.** Não apague, não mova e não copie nenhuma gravação.
- **Não instale nem atualize pacotes.** Se faltar algo, pare e relate.
- **Não contorne nenhuma trava:** se algo parar, pare também e registre o motivo.
- **Branch e commits:** `etapa/avaliacao-do-aprendizado`, na pasta do 55. O texto deste pedido é o primeiro commit, o ADR 0035 vem antes de qualquer sessão, e há commits por parte. **Sem merge em `develop`** neste pedido.
- **Cópia no GitHub:**
  - depois dos commits de cada parte, envie a branch do pedido ao `origin`;
  - só envios que não reescrevem o remoto (branch nova ou avanço simples). Nunca `--force` nem `--force-with-lease`;
  - `main`, `develop` e as tags não vão neste pedido;
  - antes do primeiro envio, confira que nada acima de 50 MB, nenhum segredo, nenhuma gravação, nada de `data\` e nenhum `.ai` entrou nos commits;
  - depois de cada envio, confira com `git ls-remote origin` que o hash remoto é o mesmo do local;
  - se o controle de permissões da sessão recusar o envio, deixe no relatório os comandos para eu rodar pelo terminal;
  - se pedir login, se o envio for recusado pelo GitHub ou se o remoto tiver divergido, pare e me avise. Nenhum token ou senha no chat, nos arquivos ou no relatório.
- **Nomes técnicos** nos textos, sem apelidos. As curvas pelos nomes oficiais, quando a tabela do 52 estiver pronta. **Os tempos de volta** no formato M:SS,mmm.
- **Relatório** em `docs/handoff/2026-12-02_55_avaliacao-do-aprendizado_relatorio.md`, na pasta do 55, com:
  - a Parte 0 e o commit do ADR 0035, com a hora, antes da primeira sessão;
  - o roteiro da Parte B e a conferência de cada sessão;
  - a Parte C completa, com o veredito;
  - a Parte D, com a tabela, os números e a figura;
  - a saída dos testes e os commits;
  - o que foi enviado ao GitHub: a ref, o hash local e o hash no remoto.
- Se algo do contexto não bater com o repositório ou com os dados, pare e registre no relatório.
