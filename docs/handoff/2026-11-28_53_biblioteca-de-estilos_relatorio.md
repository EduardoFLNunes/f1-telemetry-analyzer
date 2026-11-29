# Relatório do pedido 53: a biblioteca de estilos (parado na Parte B)

- **Pedido:** `docs/prompts/2026-11-28_53_biblioteca-de-estilos.md`.
- **Situação (28/11, 22:20):** **parado no fim da Parte B, antes de qualquer conta de estilo, por uma decisão sua.** A base não diz o nível de cada piloto, e os códigos de piloto (16) não batem com os 15 pilotos do artigo. O ADR 0034 (item 6) e o pedido ("se algo do contexto não bater com a base, pare") mandam parar aqui. As Partes 0, A e B estão feitas; as Partes C a G, não.
- **Pasta e branch:** `C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53`, `etapa/biblioteca-de-estilos`, a partir de `develop` em `8f18f830`. **Sem merge** (o pedido manda esperar o 52).
- **Commits:**
  - `69d72b55` Pedido 53: o texto do pedido (a biblioteca de estilos: a clusterizacao das passagens e o KNN)
  - `248626fd` Pedido 53, Parte A: o ADR 0034 (a biblioteca de estilos: os grupos aceitos e o KNN), registrado antes de qualquer conta; a base externa fora do git
  - `7bcefe33` Pedido 53, Parte B: a base Assetto Corsa Gym baixada e conferida (8,59 GB, CC BY 4.0); parado sem o nivel dos pilotos; o relatorio
  - o commit que preenche este hash no relatório (o último da branch)
- **Arquivos de handoff** (`docs/handoff/`, prefixo `2026-11-28_53_biblioteca-de-estilos_`):
  - `relatorio.md` (este);
  - `base.json`: a origem, a licença, a revisão, as datas do download, o tamanho e o sha256 de cada um dos 656 arquivos baixados, mais a conferência da Parte B.

## Resumo

1. **O ADR 0034 foi commitado antes de qualquer conta** (`248626fd`). Até ali, só a lista de arquivos do Hugging Face tinha sido lida, nada dos dados.
2. **A base foi baixada:**
   - 8,59 GB, abaixo do limite de 10 GB;
   - só as voltas humanas: 656 arquivos, todos com o tamanho igual ao do Hugging Face.
3. **A conferência encontrou quatro coisas:**
   - **o nível de cada piloto não existe na base,** nem no artigo. Só existem as contagens (1 profissional, 4 especialistas, 5 casuais e 5 iniciantes);
   - **o identificador do piloto** é só o código no nome da pasta, e são 16 códigos para os 15 pilotos do artigo;
   - **os `.pkl` não têm o acelerador nem o freio.** Os pedais estão só nos `.ld` (MoTeC), que também baixei;
   - **as voltas completas nos `.ld` são 761,** contra as 927 da Tabela 1 do artigo.
4. **Preciso de duas decisões suas** (seção "O que precisa da sua decisão"): de onde vem o nível e como contar os três códigos `A_*`.

## Parte 0: a pasta

- **A branch e a base:** conferi `etapa/biblioteca-de-estilos` a partir de `develop` (`8f18f830`), sem mudança sem commit.
- **O texto do pedido:** copiado da pasta principal e commitado como o primeiro commit (`69d72b55`). A cópia da pasta principal não foi mexida.
- **O Python:** o `.venv` da pasta principal, pelo caminho completo, rodando o código da pasta do 53. Estão instalados o scikit-learn 1.6.1 (*k-means*, mistura gaussiana e KNN), o numpy 1.26.3, o pandas 2.1.4, o scipy 1.11.4, o matplotlib 3.9.4 e o huggingface_hub 0.36.2. Não instalei nada.
- **A pasta principal:** não foi tocada. Nesta parada, nenhum dado dela foi lido além do arquivo da volta do modelo (só os metadados: o tempo, a origem e os canais que ele tem).
- **O `acs.exe`:** estava fechado na única conta pesada até aqui (a conferência dos `.ld`).

## Parte A: o ADR 0034

- **Commit:** `248626fd`, com a linha no índice (`docs/decisoes/README.md`) e `data/externo/` no `.gitignore`.
- **O número:** o 0033 existe na pasta principal (pedido 52, na `etapa/engenheiro`), então o próximo é o 0034. **Cuidado no merge:** nesta branch, o índice não tem a linha do 0033, porque ela ainda não está em `develop`. O merge do 52 e o do 53 mexem na mesma tabela e podem precisar de uma resolução à mão.
- **O que o ADR fixa além do pedido:**
  - **o tipo de curva:** um tipo só é agrupado com pelo menos 40 passagens de pelo menos 3 pilotos;
  - **as curvas da base:** a regra do `detect_corners` de Interlagos (\|curvatura\| > 1/200 m⁻¹, trechos mínimos de 25 m, junção até 30 m), aplicada na trajetória da volta de referência com o filtro de 12 m;
  - **as 10 medidas,** com os marcos do pedido 38, entram como diferença para a mesma medida na volta de referência (Δ = x − x_ref) e depois em escore-z por tipo de curva;
  - **o vetor de cada tipo:** as medidas definidas em pelo menos 80% das passagens;
  - **a volta válida da base:** cobertura de 98%, no máximo 1,20 × a referência e fora do box;
  - **a mistura gaussiana:** a covariância de menor BIC em cada *k*, e as duas relatadas;
  - **o Jaccard:** 100 reamostragens, cada uma com 80% dos pilotos;
  - **o desempate entre agrupamentos aceitos:** a maior silhueta;
  - **o KNN:** o *k* escolhido de novo dentro de cada rodada, deixando um piloto de fora, e o intervalo por 1.000 reamostragens dos pilotos;
  - **a estabilidade do perfil:** pela distância de variação total;
  - **o nível da base** vem da documentação. Se ela não der o nível, paro e pergunto (item 6). **Foi o que aconteceu.**
- **Uma ressalva registrada:** no nosso lado, a referência é a volta do modelo (ADR 0032), cujos pedais são do controlador da IA. Eles entram só como o zero da escala, e não como técnica julgada.

## Parte B: a base Assetto Corsa Gym

### A origem, a licença e o tamanho

| item | valor |
|---|---|
| origem | `huggingface.co/datasets/dasgringuen/assettoCorsaGym`, revisão `ad1df12c49cce10f159ba31967744750bb9edd8b` (13/11/2024) |
| licença | **CC BY 4.0**, no cartão do conjunto e no README. A citação é Remonda et al., NeurIPS 2024 (arXiv 2407.16680) |
| tamanho do repositório inteiro | 146,96 GB (a maior parte são as políticas SAC) |
| baixado | **656 arquivos, 8,59 GB:** 6,46 GB de `.pkl` e `.csv`, 2,12 GB de `.ld` e `.ldx` e o README |
| data | 28/11/2026, das 22:01 às 22:12 |
| onde | `data\externo\assetto_corsa_gym\` da pasta do 53, fora do git (`.gitignore`) |
| sha256 | um por arquivo, em `base.json` (`arquivos`). Os tamanhos batem com os do Hugging Face em todos os arquivos |
| como | `hf_hub_download` do `huggingface_hub` já instalado, pelos endereços diretos e com a revisão fixada. O aviso do `hf_xet` (não instalado) só diz que o download foi por HTTP comum |

**O que ficou fora:**

- as pastas das políticas (SAC, ACAI, ensemble, MPC);
- a pasta `indi`, que repete a `indianapolis_sp/20240619_AyR` e não está na Tabela 1;
- os traçados de `AssettoCorsaConfigs`.

**Por que os `.ld` entraram:** os `.pkl` não têm os pedais. Com os `.ld`, o necessário continua abaixo dos 10 GB.

### O formato e os canais

- **`.pkl`:**
  - é um pickle do Python (protocolo 4): um dicionário com `states` (uma lista de amostras, cada uma com 183 chaves) e `static_info`;
  - **abrir um pickle pode executar código.** Por isso, ele só é lido pelo `ler_pkl` (`backend/ml/modelo2/base_externa.py`), que aceita só as classes do numpy que o arquivo usa e recusa as outras. Antes disso, conferi os opcodes sem executar nada: só aparecem `numpy.core.multiarray._reconstruct`, `numpy.ndarray`, `numpy.dtype` e `numpy.core.multiarray.scalar`;
  - **não tem o acelerador nem o freio,** só o `brakeStatus` (0 ou 1). Tem a velocidade, o volante, as acelerações, a posição normalizada no traçado, as coordenadas do mundo, o tempo da volta e as marcas de volta inválida, de box e de rodas fora.
- **`.ld` + `.ldx`:**
  - é o formato MoTeC i2 gravado pelo ACTI, com 169 canais, todos a 100 Hz no arquivo;
  - é lido pelo `canais_ld`, escrito aqui, sem pacote;
  - **todas as 106 pastas com `.ld` têm os canais que o ADR 0034 usa:** `Throttle Pos` e `Brake Pos` (%), `Steering Angle` (graus), `Ground Speed` (km/h), `CG Accel Lateral` e `Longitudinal` (G), `Car Pos Norm` (0 a 1), `Car Coord X/Y` (m), `Lap Time`, `Last Lap Time`, `Session Lap Count`, `Lap Invalidated`, `In Pit`, `Num Tires Off Track` e `Gear`.
- **A taxa original de amostragem** (o canal `Raw Data Sample Rate`) muda de pasta para pasta: 47,6, 83,3, 111,1, 166,7 e 333,3 Hz na mediana. O arquivo é reamostrado a 100 Hz pelo ACTI. O cartão do conjunto fala em 50 Hz, e o artigo em 25 Hz para a interface de controle. **O que vale para as voltas humanas é o canal dos `.ld`.**
- **Duas pastas não têm `.ld`** e ficam sem pedais: `ks_barcelona/ks_mazda_miata/20240215_154341_HC` (só o `.pkl`) e `.../20240218_000000_AR` (`.pkl` e `.csv` brutos).

### Os carros, as pistas e as voltas

Uma volta completa vai de uma troca do `Session Lap Count` até a seguinte, dentro de um `.ld`. O tempo é o `Last Lap Time` gravado na troca.

| carro | pista | voltas completas (`.ld`) | Tabela 1 do artigo | códigos de piloto | melhor tempo |
|---|---|---:|---:|---:|---|
| Dallara F317 | Barcelona | 168 | 247 | 14 | 1:37,517 |
| Dallara F317 | Red Bull Ring | 132 | 142 | 15 | 1:23,528 |
| Dallara F317 | Monza | 98 | 117 | 12 | 1:44,312 |
| Dallara F317 | Indianápolis | 3 | 4 | 1 | 0:59,669 |
| BMW Z4 GT3 | Barcelona | 140 | 181 | 16 | 1:48,375 |
| BMW Z4 GT3 | Red Bull Ring | 99 | 102 | 12 | 1:31,160 |
| BMW Z4 GT3 | Monza | 82 | 85 | 11 | 1:50,872 |
| Mazda Miata | Barcelona | 22 | 27 | 4 | 2:38,277 |
| Mazda Miata | Red Bull Ring | 9 | 12 | 3 | 2:17,310 |
| Mazda Miata | Monza | 8 | 10 | 2 | 2:50,227 |
| **total** | | **761** | **927** | **16** | |

- **A diferença de 166 voltas não está confirmada.** A minha contagem tira a primeira e a última volta de cada arquivo, que são parciais. É provável que o artigo conte essas voltas, mas o artigo não diz como contou.
- **O `Lap Invalidated` nunca liga** (0 em todas as 761 voltas) e o `In Pit` também não. Então a "marca de válida da própria base" do ADR 0034 (item 4) não discrimina nada, e a validade fica com a cobertura, o limite de 1,20 × a referência e as rodas fora.
- **O `laps_info.csv`** só existe em 62 das 108 pastas.

### O identificador e o nível do piloto (a trava)

- **O identificador:**
  - só existe no nome da pasta (`<data>_<código>`), sem nenhum campo de piloto dentro dos arquivos;
  - os nomes dentro dos nomes de arquivo são da conta que gravou (5 nomes para 16 códigos), e não do piloto. Não os repito aqui;
  - o README diz que os pilotos foram identificados "só pelo driver_id", e esse identificador é o código da pasta.
- **Os 16 códigos:** AB, AR, A_12_123, A_12_312, A_21_231, HC, IN, KW, M, NH, NiM, OP, RRK, ST, WL e XX.
  - O artigo fala em 15 pilotos.
  - Os três códigos `A_*` têm o mesmo prefixo e uma ordem de carros e pistas no sufixo, como num desenho contrabalançado. Podem ser um piloto só (o que daria 14) ou três pilotos (16). **Não confirmado.**
- **O nível de cada piloto não existe:**
  - procurei no cartão do conjunto, no `data/paths.yml` e no `data/README.md` do repositório dos autores e no texto completo do artigo, inclusive o apêndice;
  - **nenhum liga um código a um nível.** O artigo dá só as contagens e, na seção 5.2, agrupa "especialistas (com o profissional)" e "iniciantes (com os intermediários)".
- **Sem o nível,** dois pontos do ADR 0034 não podem ser calculados como estão:
  - o critério "não é nível" (item 8.4);
  - o resultado de reserva, os percentis por nível (item 10).

## O que precisa da sua decisão

As duas decisões viram uma emenda do ADR 0034, com a data, **antes** de qualquer conta (item 11).

**1. De onde vem o nível do piloto da base:**

- **(a) O nível pelo tempo (a minha recomendação).**
  - **Como:** ordeno os pilotos pelo tempo relativo, isto é, a mediana, entre os carros e as pistas, da melhor volta do piloto ÷ a melhor volta da base no mesmo carro e na mesma pista. Depois atribuo os níveis pelas contagens do artigo, do mais rápido para o mais lento: 1 profissional, 4 especialistas, 5 casuais e o resto iniciantes. O nível leva a marca "inferido pelo tempo, não confirmado pela base".
  - **Vantagem:** é exatamente o que a literatura manda testar (um grupo que coincide com o nível de desempenho não é estilo), e o resto do ADR fica como está.
  - **Limite:** o nível vira uma medida de tempo, e não a categoria que os autores deram.
- **(b) Pedir o mapa aos autores** (o contato está no README da base). Não cabe no prazo de quarta. Fica como item de backlog, para refazer depois.
- **(c) Tirar o nível.** O critério 8.4 sai, e o item 10 passa a ser o percentil entre todos os pilotos da base. Isso enfraquece o teste principal que a literatura pede.

**2. Como contar os códigos `A_12_123`, `A_12_312` e `A_21_231`:**

- **(a) Um piloto só (a minha recomendação),** com 14 pilotos ao todo. É o mais conservador para a validação deixando um piloto de fora: se forem três pessoas, só se perdem duas rodadas; se forem uma só e eu as separar, a mesma pessoa fica no treino e no teste.
- **(b) Três pilotos,** com 16 ao todo.

Com 1(a) e 2(a), são 14 pilotos: 1 profissional, 4 especialistas, 5 casuais e 4 iniciantes.

**Tempo:** as Partes C a G cabem até quarta (02/12) se a resposta vier até domingo (30/11).

## O que falta

- **Parte C:** as passagens e as medidas nos dois lados, a conferência contra o `estilo.json` e a tabela de contagem.
- **Parte D:** a clusterização, com o veredito de cada agrupamento.
- **Parte E:** a biblioteca e o KNN, ou as posições contínuas.
- **Parte F:** as três figuras e o `_numeros.json`.
- **Parte G:** a documentação (o resultado no ADR 0034, a lista viva e a seção "A biblioteca de estilos").

## Coisas que não batiam com o contexto

1. **O nível por piloto e os 15 pilotos** (contexto, item 3): ver acima.
2. **As 927 voltas:** encontrei 761 voltas completas nos `.ld` (ver acima).
3. **"Com a telemetria":** a telemetria dos `.pkl` não tem os pedais. Resolvi baixando os `.ld`, dentro do limite.
4. **A taxa de amostragem:** 50 Hz no cartão do conjunto, 25 Hz no artigo e de 47,6 a 333,3 Hz no canal dos `.ld`.
5. **A volta do modelo** (a nossa referência) não tem o volante nem a aceleração lateral no arquivo. O ADR 0034 já prevê a leitura da gravação original, só leitura (item 4).
6. **O ADR 0033** ainda não está em `develop` (ver a Parte A).

## Testes

- **Novo:** `backend/tests/test_base_externa.py`, com 3 testes (o pickle recusa uma classe fora do numpy, o leitor do `.ld` num arquivo sintético e o filtro das pastas humanas). Resultado: **3 passed in 0,22 s**.
- **A suíte inteira não foi rodada.** Nenhum arquivo existente do backend mudou: o código novo é `backend/ml/modelo2/base_externa.py` e `backend/ml/scripts/biblioteca_estilos.py` (os comandos `baixar` e `conferir`). Rodo a suíte na entrega das Partes C a G.

## Os commits

| hash | mensagem |
|---|---|
| `69d72b55` | Pedido 53: o texto do pedido (a biblioteca de estilos: a clusterizacao das passagens e o KNN) |
| `248626fd` | Pedido 53, Parte A: o ADR 0034 (a biblioteca de estilos: os grupos aceitos e o KNN), registrado antes de qualquer conta; a base externa fora do git |
| `7bcefe33` | Pedido 53, Parte B: a base Assetto Corsa Gym baixada e conferida (8,59 GB, CC BY 4.0); parado sem o nivel dos pilotos; o relatorio |

## O envio ao GitHub

**Não enviei nada.**

**Antes do envio, conferi os commits da branch:**

- nenhum arquivo acima de 50 MB (o maior é o `base.json`, com 166 KB);
- nada de `data/`, nenhuma gravação, nenhum `.ai` e nenhum segredo.

**Os comandos para você rodar no terminal:**

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 push -u origin etapa/biblioteca-de-estilos
```

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 ls-remote origin refs/heads/etapa/biblioteca-de-estilos
```

O hash do segundo comando precisa ser igual ao do `git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 rev-parse HEAD`.

## Itens para o backlog (não editei o `docs/backlog.md`)

1. **Pedir aos autores do Assetto Corsa Gym** o mapa de cada código de piloto para o nível e confirmar se os três `A_*` são uma pessoa só. Com a resposta, refazer o pedido 53 com o nível verdadeiro.
2. **Conferir a contagem das voltas** contra a Tabela 1 do artigo (761 contra 927), lendo como o repositório dos autores separa as voltas.
3. **No merge depois do 52,** resolver a tabela do índice dos ADRs (as linhas do 0033 e do 0034).
