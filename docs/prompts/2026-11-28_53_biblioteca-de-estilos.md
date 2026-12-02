# Pedido 53 — A biblioteca de estilos: a clusterização das passagens e o KNN

**De:** Eduardo. **Data:** 28/11/2026.
**Tipo:** Modelo 2 (o estilo), dados externos, documentação e figuras da monografia. O app do Windows, o app do jogo, o rádio, o engenheiro, o Modelo 1 e o store v2 não mudam.

**Quando começar: agora, numa pasta separada** (`C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53`), porque a pasta principal está com o pedido 52. A pasta principal não é tocada, a não ser para ler os dados (Parte 0). **Este pedido não precisa de sessão minha no jogo.**

**Prazo:** o TCC é apresentado na semana que vem e o resultado deste pedido entra no capítulo 4 da monografia. Preciso do relatório até **quarta, 02/12**. Siga as partes sem parar, salvo onde este pedido manda parar. Se uma parte não couber no prazo, pare nela e entregue o que ficou pronto, marcado como parcial. **Resultado negativo também é resultado:** se nenhum grupo passar nos critérios, isso é o que vai para a monografia.

### Parte 0 — A pasta

1. **Eu crio a pasta** antes de abrir a sessão:
   ```powershell
   git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer worktree add C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 -b etapa/biblioteca-de-estilos develop
   ```
   Confira a branch `etapa/biblioteca-de-estilos`, a partir de `develop`, sem mudança sem commit.
2. **O texto deste pedido** está sem commit em `docs\prompts\` da pasta principal. Copie-o para a pasta do 53 e faça dele o primeiro commit. A cópia da pasta principal não é mexida.
3. **O Python:** use o ambiente da pasta principal pelo caminho completo (`C:\Users\Dokas\Desktop\f1-telemetry-analyzer\.venv\Scripts\python.exe`), rodando o código da pasta do 53.
4. **Os dados da pasta principal são só lidos,** pelo caminho completo: o store v2 (`data\ml\laps_grid_v2.parquet`), as gravações de fora do store que o pedido 38 leu e os rótulos de origem das voltas. Nada é escrito na pasta principal.
5. **O processador:** antes de cada conta pesada, confira se o `acs.exe` está aberto. Se estiver, espere.

## Contexto

1. **O que a monografia já diz (seção 2.8).** O desenho tem duas etapas:
   - **a clusterização, sem rótulos,** agrupa as passagens de cada tipo de curva pelas medidas da passagem, normalizadas em relação a uma volta de referência do mesmo carro. Um grupo só é aceito se tiver silhueta suficiente, se se mantiver na reamostragem por piloto e por sessão e se não coincidir com a sessão nem com o nível do piloto;
   - **o KNN, com rótulos,** usa os grupos aceitos como a biblioteca de estilos e classifica cada passagem nova. O estilo de um piloto é o perfil das suas passagens: a proporção delas em cada grupo, por tipo de curva, e a estabilidade desse perfil entre sessões.
2. **O que já existe:**
   - a assinatura de estilo no nosso dado (pedido 38, Parte F, `docs/handoff/2026-10-24_38_modelo2-erro-tecnica-e-estilo_estilo.json`);
   - as **10 medidas adimensionais** por fase da curva e as faixas de velocidade e de raio (relatório do pedido 38, "Preparação do pedido seguinte: o estilo com dados externos");
   - as regras do ADR 0023, item 3: só medidas calculáveis nos dois lados, normalização para tirar o efeito do carro, validação deixando um piloto de fora e "não conclusivo" quando nenhum vizinho fica perto.
3. **A base externa é o Assetto Corsa Gym** (Remonda et al., NeurIPS 2024, licença CC BY 4.0, no Hugging Face): 15 pilotos (1 profissional de *esports*, 4 especialistas, 5 casuais e 5 iniciantes), 927 voltas, com o Dallara F317, um GT3 e o Miata, sem Interlagos (`docs/tecnica_de_pilotagem_lista.md`, E3 e F1). **Autorizo o download desta base** (Parte B). As bases menores (F5) ficam fora deste pedido.
4. **O que a literatura avisa** (seção 2.8 da monografia):
   - nos estudos com voltas de simulador, os grupos encontrados corresponderam a níveis de desempenho, e não a estilos (Remonda, Veas e Luzhnica, 2021);
   - com grupos bem separados, 20 a 30 observações por grupo bastam; com grupos sobrepostos, aumentar a amostra pouco ajuda, e as misturas gaussianas são mais adequadas (Dalmaijer, Nord e Astle, 2022);
   - passagens do mesmo piloto e da mesma sessão não são independentes, e a validação precisa ser feita por grupos inteiros (Saeb et al., 2017).
5. **As voltas dirigidas pela IA do jogo** (inclusive a volta do modelo) entram só para serem posicionadas, nunca para formar os grupos. O formato dos pedais delas é o comando do controlador da IA, não a técnica de um piloto (ADR 0032, item 5). No relatório, a posição delas leva essa marca.

## Parte A — Registrar antes de rodar (ADR 0034)

Escreva o **ADR 0034, "A biblioteca de estilos: os grupos aceitos e o KNN"** (confira o número) e commite-o antes de rodar qualquer conta nos dados. Ele fixa:

1. **A unidade:** a passagem por uma curva, separada por tipo de curva (faixa de velocidade × faixa de raio, as do pedido 38).
2. **As medidas:** as 10 adimensionais, só as calculáveis nos dois lados, padronizadas (escore-z) dentro de cada tipo de curva, com a base inteira. O uso da aderência, a consistência e o tempo ficam fora do vetor, porque medem habilidade, e são relatados à parte.
3. **A volta de referência de cada lado:** a melhor volta válida do mesmo carro na mesma pista. No nosso lado, a volta do modelo (ADR 0032). Na base, a volta mais rápida da base naquele carro e naquela pista.
4. **Quem forma os grupos:** as passagens dos 15 pilotos da base e as minhas (origem `humano`, equipamento atual, ADRs 0014 e 0015). As da IA do jogo só são posicionadas (contexto, item 5).
5. **Os métodos, todos rodados e todos relatados:** *k-means* e mistura gaussiana (covariância completa e diagonal, escolhida pelo BIC), com *k* de 2 a 6, por tipo de curva.
6. **Os critérios de aceitação de um agrupamento** (todos precisam passar):
   - **silhueta média acima de 0,25.** Até 0,50, o relatório chama a estrutura de "fraca"; acima de 0,50, de "razoável" (Kaufman e Rousseeuw, 1990);
   - **estabilidade:** cada grupo com Jaccard médio de pelo menos 0,60 na reamostragem por piloto, com 100 reamostragens, deixando pilotos inteiros de fora (Hennig, 2007);
   - **tamanho:** cada grupo com pelo menos 20 passagens, de pelo menos 3 pilotos;
   - **não é nível:** a informação mútua normalizada entre o grupo e o nível do piloto na base (profissional, especialista, casual, iniciante) abaixo de 0,50. Acima disso, o agrupamento é registrado como "nível de desempenho", não como estilo;
   - **não é sessão nem carro:** a informação mútua normalizada entre o grupo e a sessão (nas minhas passagens) e entre o grupo e o carro (na base) abaixo de 0,50.
7. **O KNN:** distância euclidiana nas medidas padronizadas, com o *k* escolhido entre 3, 5, 7, 9 e 11 deixando um piloto de fora. Ele é aceito se a acurácia, deixando um piloto de fora, passar a da classe mais frequente em pelo menos 10 pontos percentuais, com o intervalo de 90% (reamostragem por piloto) acima dela. A passagem é "não conclusiva" quando a distância média aos *k* vizinhos passa do percentil 95 das distâncias dentro da biblioteca.
8. **Se nenhum agrupamento passar:** o resultado é "nenhum grupo de estilo aceito". Nesse caso, a minha posição e a da IA são dadas só nas medidas contínuas, como o percentil em relação aos pilotos de cada nível da base, sem rótulo de estilo.
9. **Nenhuma regra muda depois de ver os números.**

## Parte B — A base Assetto Corsa Gym

1. **Antes de baixar:** confira a licença (CC BY 4.0) e o tamanho. Baixe só o necessário: as voltas dos pilotos humanos, com a telemetria e os metadados. **Se o necessário passar de 10 GB, pare e me pergunte.**
2. **Onde fica:** `data\externo\assetto_corsa_gym\` da pasta do 53 (fora do git). Registre no relatório a origem, a data do download, a licença e o sha256 de cada arquivo.
3. **Sem pacote novo.** Se o download precisar de um pacote que não está instalado, baixe pelos endereços diretos do Hugging Face. Se não houver como, pare e me avise.
4. **A conferência da base:** o formato dos arquivos, a taxa de amostragem, os canais, os carros, as pistas, o número de voltas e de pilotos e, principalmente, **se cada volta traz o identificador do piloto e o nível dele.** Sem o identificador, a validação deixando um piloto de fora não existe: pare e me avise.

## Parte C — As passagens e as medidas

1. **As curvas da base:** a base não tem o nosso mapa de curvas. Defina as curvas de cada pista da base pela curvatura da volta de referência (Parte A, item 3), com a mesma regra para todas as pistas, e as fases pela frenagem, pela mínima e pelo acelerador, como no pedido 38. Registre a regra no relatório.
2. **As medidas:** calcule as medidas da Parte A nos dois lados. No nosso lado, as 14 curvas de Interlagos já têm as fases.
3. **A conferência do nosso lado:** as medidas recalculadas batem com as do pedido 38 (`estilo.json`), dentro da diferença de arredondamento. Se não baterem, pare e relate.
4. **A tabela de contagem:** passagens por tipo de curva, por piloto, por nível e por carro, mais as minhas e as da IA.

## Parte D — A clusterização (etapa 1)

Por tipo de curva, rode os métodos da Parte A e relate, para cada método e cada *k*:

- a silhueta média, o BIC (na mistura gaussiana), o tamanho dos grupos e o número de pilotos em cada um;
- o Jaccard de cada grupo na reamostragem por piloto;
- a informação mútua normalizada com o nível, com o carro e com a sessão;
- o que cada grupo significa nas medidas (a média do escore-z de cada medida), em uma frase técnica por grupo;
- **o veredito** pela Parte A: aceito, "nível de desempenho" ou reprovado, com o critério que reprovou.

## Parte E — A biblioteca e o KNN (etapa 2)

1. **Se algum agrupamento foi aceito:**
   - monte a biblioteca com os grupos aceitos como rótulos;
   - valide o KNN pela Parte A, item 7, e relate a acurácia, a da classe mais frequente e a matriz de confusão;
   - **o meu perfil:** a proporção das minhas passagens em cada grupo, por tipo de curva, por sessão, e a estabilidade desse perfil entre sessões;
   - **a IA do jogo:** a mesma tabela, com a marca do contexto, item 5;
   - as passagens "não conclusivas", com a fração.
2. **Se nenhum foi aceito:** relate a minha posição e a da IA nas medidas contínuas, pela Parte A, item 8.

## Parte F — As figuras e as tabelas da monografia

Salve em `docs\monografia\imagens\` da pasta do 53, em PNG de 300 dpi, com fonte serifada, textos em português, sem título dentro da figura (a legenda fica no Word):

1. `fig_4_estilo_silhueta.png`: a silhueta média por *k* e por método, um painel por tipo de curva, com a linha de 0,25;
2. `fig_4_estilo_grupos.png`: as passagens da base em duas dimensões (componentes principais), coloridas pelo grupo aceito ou pelo nível, quando nenhum for aceito, com as minhas e as da IA por cima;
3. `fig_4_estilo_perfil.png`: o meu perfil por sessão (ou os percentis, no caso do item 8 da Parte A).

Junto, um `_numeros.json` no handoff com todos os números que aparecem nas figuras e nas tabelas.

## Parte G — Documentação

- **ADR 0034,** com uma linha no índice.
- **`docs/tecnica_de_pilotagem_lista.md`:** o estado de E3, E4 e F1.
- **`docs/modelo2_tecnica_e_estilo.md`:** uma seção "A biblioteca de estilos", com o resultado.
- **`docs/backlog.md`:** não edite. Liste os itens no relatório.

## Regras gerais

- **Nenhuma regra muda depois de ver os números.** O ADR 0034 é commitado antes de qualquer conta.
- **Não invente resultados.** O que uma fonte não confirma é "não confirmado".
- **Não toque na pasta do jogo nem na pasta da pista.** O `data.acd` e os arquivos do carro nunca são abertos.
- **As gravações e os dados da pasta principal só são lidos.** Não apague, não mova e não copie nenhuma gravação.
- **Não instale nem atualize pacotes.** Se faltar o *k-means*, a mistura gaussiana ou o KNN no ambiente, pare e relate.
- **Não contorne nenhuma trava:** se algo parar, pare também e registre o motivo.
- **Branch e commits:** `etapa/biblioteca-de-estilos`, na pasta do 53; o texto deste pedido é o primeiro commit; o ADR 0034 antes das contas; commits por parte. **Sem merge em `develop`** neste pedido: a pasta principal está com o 52. O merge fica para depois do 52.
- **Cópia no GitHub:**
  - depois dos commits de cada parte, envie a branch do pedido ao `origin`;
  - só envios que não reescrevem o remoto (branch nova ou avanço simples). Nunca `--force` nem `--force-with-lease`;
  - `main`, `develop` e as tags não vão neste pedido;
  - antes do primeiro envio, confira que nada acima de 50 MB, nenhum segredo, nenhuma gravação, nada de `data\` (inclusive a base externa) e nenhum `.ai` entrou nos commits;
  - depois de cada envio, confira com `git ls-remote origin` que o hash remoto é o mesmo do local;
  - se o controle de permissões da sessão recusar o envio, deixe no relatório os comandos para eu rodar pelo terminal;
  - se pedir login, se o envio for recusado pelo GitHub ou se o remoto tiver divergido, pare e me avise. Nenhum token ou senha no chat, nos arquivos ou no relatório.
- **Nomes técnicos** nos textos, sem apelidos. **Os tempos de volta** no formato M:SS,mmm.
- **Relatório** em `docs/handoff/2026-11-28_53_biblioteca-de-estilos_relatorio.md`, na pasta do 53, com:
  - a Parte 0 e o commit do ADR 0034;
  - a base: a licença, o tamanho, o formato, os pilotos, os níveis e a conferência;
  - a regra das curvas da base e a tabela de contagem;
  - a Parte D completa, com o veredito de cada agrupamento;
  - a Parte E;
  - as figuras e o `_numeros.json`;
  - a saída dos testes e os commits;
  - o que foi enviado ao GitHub: a ref, o hash local e o hash no remoto;
  - os itens para o backlog.
- Se algo do contexto não bater com o repositório ou com a base, pare e registre no relatório.

## Continuação de 02/12 — O envio, o merge em `develop` e a reconferência do Modelo 2 no store atual

Li o relatório. Tomei duas decisões:

- **O 53 entra em `develop` agora,** sem esperar o 52. O 52 está parado na pasta principal, esperando eu escolher a voz e fazer o teste final no jogo, e o 53 não depende dele. O índice dos ADRs (0033 e 0034) fica para o merge do 52.
- **Os números do Modelo 2 que estão na monografia são reconferidos no store atual.** A conferência C.3 mostrou que o store v2 foi regravado em 15/11 e que algumas passagens mudaram. Os números da monografia vieram de contas anteriores a essa data.

Tudo continua na pasta do 53. A pasta principal está com o 52, na branch `etapa/engenheiro`, e só é lida, pelo caminho completo, como na Parte 0. As regras gerais deste pedido continuam valendo, inclusive a do `acs.exe` e a de não instalar pacotes. **Este texto atualizado** está sem commit na pasta do 53 e entra como o primeiro commit da continuação, na branch `etapa/biblioteca-de-estilos`.

**Prazo:** o TCC é apresentado na semana que vem. Preciso do relatório até **quinta, 03/12**. Se a Parte I não couber no prazo, entregue a Parte H pronta e a Parte I marcada como parcial.

### Parte H — O backlog, o envio e o merge em `develop`

1. **O backlog:** acrescente ao `docs/backlog.md` os 6 itens do fim do relatório, no formato do arquivo e citando o pedido 53. Commit na branch `etapa/biblioteca-de-estilos`.
2. **O envio da branch.** O pedido mandava enviar a branch depois de cada parte, e o relatório diz que nada foi enviado "como você pediu". Envie agora, com as regras do pedido: as conferências antes do primeiro envio e o `git ls-remote origin` depois.
   - Se a trava de permissões recusar, siga com o merge local e com a Parte I. Todos os envios desta continuação ficam, então, como comandos no relatório.
3. **O merge em `develop`, pela pasta do 53:**
   - confira com `git worktree list` que `develop` não está aberta em outra pasta;
   - faça `git fetch origin` e confira que a `develop` local é igual à `origin/develop`, ou só está à frente dela;
   - registre se a `develop` ainda está em `8f18f830` e, se não estiver, o que entrou depois;
   - na pasta do 53, troque para `develop` e faça o merge de `etapa/biblioteca-de-estilos` com commit de merge (`--no-ff`), com a mensagem "Merge do pedido 53: a biblioteca de estilos (a clusterização das passagens e o KNN)";
   - rode a suíte do backend em `develop`. Os 4 erros de ambiente do relatório (`tests/test_ml_service.py`, sem `data/cache` na worktree) são aceitos se forem os mesmos 4 testes. Qualquer outra falha ou erro, pare;
   - envie `develop` ao `origin`, só como avanço simples, e confira com `git ls-remote origin`. `main` e as tags não vão.
4. **Pare e me avise, sem resolver,** se `develop` estiver aberta em outra pasta, se o remoto tiver divergido ou se o merge tiver qualquer conflito.
5. **O que o merge do 52 vai precisar.** Sem mexer na branch `etapa/engenheiro`, deixe no relatório:
   - os arquivos que as duas branches mudaram em comum, cada uma contra a sua base;
   - a resolução do índice dos ADRs, com as linhas do 0033 e do 0034 na ordem certa.

### Parte I — A reconferência do Modelo 2 no store atual, sem jogo

6. **A branch:** `etapa/reconferencia-modelo2`, a partir de `develop` depois do merge, na pasta do 53.
7. **Antes de qualquer conta, a regra de decisão** entra como emenda no ADR 0023 (o do Modelo 2), commitada antes do código:
   - **a mesma conta:** a mesma função, os mesmos parâmetros e o mesmo conjunto de voltas da rodada que produziu cada número. Uma volta que não existe mais no store, ou que mudou de origem ou de validade, é listada, e a conta segue com as que sobraram;
   - **quando um número muda no texto:** quando o valor, arredondado com a mesma precisão impressa no anexo A, muda;
   - **as faixas** (por exemplo, "34 m a 44 m") mudam se qualquer uma das pontas mudar;
   - **os conjuntos de curvas** (por exemplo, "C04, C06, C07, C10 e C12") mudam se uma curva entrar ou sair;
   - **as afirmações de sinal** ("sinal estável na maioria das curvas") mudam se a maioria deixar de valer;
   - nenhuma regra muda depois de ver os números.
8. **Para cada item do anexo A,** encontre a origem e refaça a conta:
   - **a origem:** o pedido, o script, o arquivo de saída, o commit, a data e o store usado. Acho que os números vêm dos pedidos 38 e 42, mas confira. Se a origem não for encontrada, escreva "origem não encontrada" e não refaça por aproximação;
   - **antes de confiar na conta nova,** confira que o código de hoje, rodado nos dados guardados pela origem (se existirem), dá o número antigo. Se não der, o código mudou: pare nesse item e registre;
   - **a conta nova:** no store atual, com o código da origem.
9. **A tabela do anexo A** vai no relatório, com uma linha por item: o valor na monografia, a origem, o valor agora, a diferença e se muda no texto, sim ou não.
10. **O anexo B, os outros números da monografia que dependem do store.** Para cada um, registre a data da conta, o store usado, se a regravação de 15/11 pode tê-lo afetado e o custo de refazer.
    - **Refaça** só os que não exigem treinar modelo, como as contagens, as correlações e a conferência do tempo da grade.
    - **Não treine** a LSTM geradora nem o modelo do carro. Para eles, só o inventário, com o tempo estimado.
11. **A documentação:** não reescreva os resultados antigos.
    - Em `docs/modelo2_tecnica_e_estilo.md`, acrescente uma nota datada, "Reconferência de 02/12 no store atual", com a tabela do anexo A.
    - Se algum item do anexo B mudar, a nota vai no documento do componente dele.
12. **As saídas:** as contas em `data\ml\reconferencia_modelo2\`, na pasta do 53, fora do git. Os números vão para `docs/handoff/2026-11-28_53_biblioteca-de-estilos_reconferencia.json`.
13. **Os testes e o merge:**
    - rode a suíte do backend, com a mesma tolerância dos 4 erros de ambiente;
    - faça o merge de `etapa/reconferencia-modelo2` em `develop` e os envios, com as mesmas regras e as mesmas paradas da Parte H.
14. **O relatório:** uma seção "Continuação de 02/12" no fim do relatório do 53, com:
    - **a Parte H:** o commit do backlog, os envios (a ref, o hash local e o hash no remoto), o commit de merge, a suíte e o que o merge do 52 vai precisar;
    - **a Parte I:** o commit do ADR 0023, a tabela do anexo A, o inventário do anexo B e a lista do que muda no texto da monografia.

### Anexo A — Os números do Modelo 2 na monografia (seção 4.3)

| item | o que a monografia afirma |
|---|---|
| A1 | O piloto freia na C04 de 34 m a 44 m antes da IA. |
| A2 | O piloto deixa um trecho sem pedal no meio da C10. |
| A3 | O piloto passa com mais deriva que a IA no meio da C01. |
| A4 | A IA freia forte na C02, na C06 e na C08, onde o piloto quase nunca freia. |
| A5 | O tempo até o pico do freio, na mediana, é 0,03 s da IA e 0,48 s do piloto. |
| A6 | O piloto fica sem pedal na entrada da C04, C06, C07, C10 e C12 em 80% a 98% das passagens, contra 7% a 8% da IA. |
| A7 | As amostras de freio em valores intermediários são 5,6% da IA e 13,5% do piloto. |
| A8 | O piloto leva mais tempo do ápice ao acelerador pleno que a IA. Na forma da curva, em V ou em U, os dois são iguais. |
| A9 | Os escores-z da assinatura do piloto, de sessão para sessão, ficam entre −0,55 e +0,55. |
| A10 | O tempo do ápice ao acelerador pleno caiu de 2,1 s nas primeiras sessões para 1,2 s a 1,5 s nas últimas. |
| A11 | A regressão ridge, deixando uma sessão de fora, tem R² entre −0,29 e 0,68 por curva, com 0,68 na C09, 0,50 na C12 e negativo na C06, C07, C11 e C13. |
| A12 | Duas medidas têm sinal estável na maioria das curvas. Mais tempo sem pedal anda com um trecho mais lento, e mais uso da aderência, com um trecho mais rápido. |
| A13 | Na C01, mais tempo de freio com o volante virado anda com um trecho mais lento. |
| A14 | O conjunto para rotulagem tem 120 passagens. |

### Anexo B — Outros números da monografia que dependem do store

| item | o que a monografia afirma | seção |
|---|---|---|
| B1 | 150 voltas com origem conhecida em 15 sessões, 136 do piloto com o equipamento atual e 14 da IA. | 4.1 |
| B2 | O tempo na grade de 2 m difere do tempo do jogo em no máximo 2 ms, e as 70 fases das 14 curvas somam a volta sem diferença. | 4.1 |
| B3 | A LSTM geradora tem skill de 0,042, com 10 de 15 sessões positivas, e de −0,003 com as linhas da Fórmula 1. | 4.2 |
| B4 | O modelo do carro, na segunda versão, tem skill de 0,487 contra a persistência a 0,5 s e de 0,207 contra a física sem correção, passa em 6 de 7 critérios, e as voltas quase não passam de 6° de deriva. | 4.2 |
| B5 | A correlação entre o medidor e o cronômetro do jogo, nas 150 voltas, é de 0,36, e o medidor inverte a ordem entre a melhor volta do piloto e a da IA. | 4.2 |
| B6 | A correlação de Spearman entre o medidor e o jogo, por microssetor, é de 0,48. | 4.2 |
