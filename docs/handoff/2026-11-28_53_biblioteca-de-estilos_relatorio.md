# Relatório do pedido 53: a biblioteca de estilos (a clusterização das passagens e o KNN)

- **Pedido:** `docs/prompts/2026-11-28_53_biblioteca-de-estilos.md`. Ele foi retomado depois da parada da Parte B com duas decisões do Eduardo:
  - 28/11, 22:23: "Nível pelo tempo, A_* um";
  - 28/11, à noite: "Seguir com o store atual", para a conferência C.3.
- **Situação:** **feito** (Partes 0 a G).
  - **Sem merge:** o pedido manda esperar o 52.
  - **Sem envio:** os comandos estão em "O envio ao GitHub".
- **Pasta e branch:** `C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53`, branch `etapa/biblioteca-de-estilos`, a partir de `develop` em `8f18f830`.
- **Commits:**
  - `69d72b55` Pedido 53: o texto do pedido (a biblioteca de estilos: a clusterizacao das passagens e o KNN)
  - `248626fd` Pedido 53, Parte A: o ADR 0034 (a biblioteca de estilos: os grupos aceitos e o KNN), registrado antes de qualquer conta; a base externa fora do git
  - `7bcefe33` Pedido 53, Parte B: a base Assetto Corsa Gym baixada e conferida (8,59 GB, CC BY 4.0); parado sem o nivel dos pilotos; o relatorio
  - `1b39415d` Pedido 53: o hash da Parte B no relatorio
  - `38a896ed` Pedido 53: a emenda do ADR 0034 (o nivel da base inferido pelo tempo e os codigos A_* como um piloto, decisao do Eduardo de 28/11), antes de qualquer conta
  - `3ef1ed4b` Pedido 53: esclarecimento no ADR 0034 (o .ld identico nas pastas de AR e de M fica fora nas duas)
  - `e5fcd5ef` Pedido 53, Partes C e D: as passagens e as 10 medidas nos dois lados (a mesma funcao, conferida contra a do pedido 38), o nivel pelo tempo, os agrupamentos, os criterios e o KNN; os testes
  - `45898489` Pedido 53, Partes E, F e G: a biblioteca e o KNN, o perfil na C14, as posições contínuas, as três figuras, o _numeros.json, o resultado no ADR 0034, a lista viva e a seção 4 do Modelo 2; a suíte e o relatório
  - o commit que preenche este hash (o último da branch)
- **Arquivos de handoff** (`docs/handoff/`, prefixo `2026-11-28_53_biblioteca-de-estilos_`):
  - `relatorio.md` (este);
  - `base.json`: a origem, a licença, a revisão, as datas, o tamanho e o sha256 dos 656 arquivos baixados, mais a conferência da Parte B;
  - `numeros.json`: todos os números das figuras e das tabelas. Inclui as conferências da C.3, os vetores, a contagem, as curvas da base, a Parte D inteira e a Parte E;
  - `pytest.txt`: a suíte do backend.
- **Figuras:** em `docs/monografia/imagens/`: `fig_4_estilo_silhueta.png`, `fig_4_estilo_grupos.png` e `fig_4_estilo_perfil.png`.

## Resumo

1. **O resultado, para a monografia:**
   - **Grupos de estilo foram aceitos só em 2 dos 5 tipos de curva agrupados,** os dois com estrutura **fraca**:
     - lenta, raio de 50 a 150 m: silhueta de 0,264, só passagens da base, nenhuma curva de Interlagos;
     - rápida, raio de 50 a 150 m: silhueta de 0,411, a C14.
   - **Nas curvas lentas de raio abaixo de 50 m e nas médias,** onde estão 13 das 14 curvas de Interlagos, **nenhum grupo de estilo foi aceito.** A silhueta fica abaixo de 0,25, ou os grupos são pequenos ou de um piloto só.
2. **Nenhum agrupamento coincidiu com o nível** (a maior informação mútua normalizada foi 0,19), e nenhum foi reprovado por sessão ou carro.
3. **A mistura gaussiana não passou em nenhum tipo:** a silhueta dela fica entre −0,10 e 0,50.
4. **O KNN, deixando um piloto de fora, foi aceito nos dois tipos com grupo:**

   | tipo | acurácia | classe mais frequente | intervalo de 90% |
   |---|---:|---:|---|
   | lenta, raio de 50 a 150 m | 0,898 | 0,673 | [0,846; 0,940] |
   | rápida, raio de 50 a 150 m | 0,954 | 0,735 | [0,926; 0,985] |

5. **Na C14:**
   - **eu:** 40% das minhas passagens ficam "não conclusivas", e as conclusivas vão 95% para o grupo 0;
   - **a IA do jogo:** as 14 passagens vão para o grupo 1, o de retomada e acelerador pleno muito antes da mínima. Esse grupo é 77% de passagens minhas;
   - **a volta do modelo** vai para o grupo 0.
6. **Nas outras curvas,** a minha posição e a da IA são dadas nas medidas contínuas, como o percentil por nível da base (seção "Parte E").
7. **Duas ressalvas mudam a leitura:**
   - o nível da base é inferido pelo tempo, e não confirmado pela base;
   - a conferência C.3 bate no código, mas não no dado, porque o store foi regravado em 15/11.

## Parte 0: a pasta

- **A branch e a base:** conferi `etapa/biblioteca-de-estilos` a partir de `develop` (`8f18f830`), sem mudança sem commit. O texto do pedido é o primeiro commit (`69d72b55`).
- **O Python:** o `.venv` da pasta principal, pelo caminho completo, com o código da pasta do 53. Usei o scikit-learn 1.6.1, o numpy 1.26.3, o pandas 2.1.4, o scipy 1.11.4, o matplotlib 3.9.4 e o huggingface_hub 0.36.2. **Não instalei nada.**
- **Os dados da pasta principal, só lidos pelo caminho completo:**
  - o store v2 (`data\ml\laps_grid_v2.parquet` e `_meta.json`);
  - as voltas de fora do store que o pedido 38 leu (o cache dele em `data\ml\modelo2\fora_do_store.*`);
  - o arquivo da volta do modelo (`data\reference_models\vhe_interlagos.volta_do_modelo.json`) e a gravação original dela, na pasta do app instalado (`2026-11-15_02-47-12_vhe_interlagos_teste_m1`), para o volante e as acelerações. A grade da gravação bate com a do arquivo em 0,0000005 s e 0,0005 km/h;
  - a geometria oficial (`data\cache\tracks\…`);
  - para a conferência C.3: as passagens gravadas pelo pedido 38 (`data\ml\modelo2\passagens.parquet` e `rodada1_refeita\`) e o store anterior (`data\ml\_backup_antes_pedido54\`).
- **Nada foi gravado na pasta principal.** As saídas ficam em `data\ml\biblioteca_estilos\` e `data\externo\` da pasta do 53, fora do git. Não abri a pasta do jogo nem a da pista.
- **O processador:** o `acs.exe` estava fechado antes de cada conta pesada (a leitura dos `.ld`, as passagens, os agrupamentos, a Parte E e a suíte).

## Parte A: o ADR 0034

- **Commit:** `248626fd`, antes de qualquer conta, com a linha no índice. O 0033 está na pasta principal (pedido 52), então este é o 0034.
- **O que o ADR fixa além do pedido** (item por item, no ADR):
  - o tipo de curva só é agrupado com pelo menos 40 passagens de pelo menos 3 pilotos;
  - as curvas da base saem da regra do `detect_corners` de Interlagos (\|curvatura\| > 1/200 m⁻¹, trechos mínimos de 25 m, junção até 30 m), com o filtro de 12 m, na trajetória da referência;
  - o começo da frenagem segue a regra do pedido 38 (o percentil 10 das passagens, menos 10 m);
  - cada medida entra como Δ para a referência do mesmo carro e depois como escore-z por tipo de curva. O vetor tem as medidas definidas em pelo menos 80% das passagens;
  - a volta válida da base: cobertura de 98%, nenhum buraco acima de 20 m, no máximo 1,20 × a referência e fora do box;
  - a mistura gaussiana usa a covariância de menor BIC em cada *k*;
  - o Jaccard sai de 100 reamostragens com 80% dos pilotos;
  - o *k* do KNN é escolhido de novo em cada rodada, deixando um piloto de fora;
  - a estabilidade do perfil é medida pela distância de variação total;
  - entre os agrupamentos aceitos, fica o de maior silhueta.
- **A emenda (`38a896ed`, item 12),** pela sua decisão, antes de qualquer conta:
  - os três códigos `A_*` são um piloto, "A";
  - o nível é inferido pelo tempo relativo (a mediana, entre os carros e as pistas, da melhor volta ÷ a referência). A ordem é 1 profissional, 4 especialistas, 5 casuais e o resto iniciantes, com a marca "inferido pelo tempo de volta, não confirmado pela base".
- **O esclarecimento (`3ef1ed4b`):** o mesmo `.ld` (o mesmo sha256) está nas pastas `20240425_AR` e `20240426_M` (GT3, Barcelona, `stint_1`).
  - Vi isso porque AR e M empataram exatamente no tempo relativo, na primeira leitura do nível. Nenhuma medida de estilo tinha sido olhada.
  - Como não se sabe de quem é, o arquivo ficou fora nas duas pastas. AR e M ficaram sem volta válida e saíram.
  - **Isso foi decidido por mim, sem a sua resposta.** Se preferir outra solução, ela muda só a base: são 12 voltas de 2 códigos.

## Parte B: a base Assetto Corsa Gym

### A licença, o tamanho e o formato

| item | valor |
|---|---|
| origem | `huggingface.co/datasets/dasgringuen/assettoCorsaGym`, revisão `ad1df12c49cce10f159ba31967744750bb9edd8b` (13/11/2024) |
| licença | **CC BY 4.0**. A citação é Remonda et al., NeurIPS 2024 (arXiv 2407.16680) |
| repositório inteiro | 146,96 GB (a maior parte são as políticas SAC) |
| baixado | **656 arquivos, 8,59 GB:** 6,46 GB de `.pkl` e `.csv`, 2,12 GB de `.ld` e `.ldx` e o README. Só as voltas humanas, sem as políticas e sem a pasta `indi` |
| data | 28/11/2026, das 22:01 às 22:12. Todos os tamanhos batem com os do Hugging Face, e o sha256 de cada arquivo está em `base.json` |
| onde | `data\externo\assetto_corsa_gym\` da pasta do 53, fora do git |
| como | `hf_hub_download` do pacote já instalado, pelos endereços diretos e com a revisão fixada. Nenhum pacote novo |

- **`.pkl`:**
  - é um pickle do Python: abrir um pickle pode executar código;
  - por isso, ele só é lido com um leitor restrito às classes do numpy (`ler_pkl`). Antes, conferi os opcodes sem executar nada;
  - **não tem o acelerador nem o freio** (só o `brakeStatus`, 0 ou 1).
- **`.ld` (MoTeC):**
  - foi gravado pelo ACTI, com 169 canais a 100 Hz;
  - é lido por um leitor escrito aqui (`canais_ld`), sem pacote;
  - **todas as 106 pastas com `.ld` têm os canais usados:** acelerador, freio, volante, velocidade, acelerações, posição normalizada no traçado, coordenadas, tempos, contagem de voltas, box e rodas fora.
- **A taxa original** muda de 47,6 a 333,3 Hz de pasta para pasta (o cartão do conjunto diz 50 Hz).

### Os pilotos, os níveis e a conferência

- **O identificador:**
  - só existe no nome da pasta, em 16 códigos (o artigo fala em 15 pilotos). Com os `A_*` juntos (emenda), são 14;
  - depois do arquivo duplicado, AR e M saíram, e **ficaram 12 pilotos com voltas válidas.**
- **O nível de cada piloto não existe** na base, no `paths.yml` nem no artigo, nem no apêndice. **Foi inferido pelo tempo** (emenda):

| ordem | piloto | tempo relativo (mediana) | carros × pistas | nível inferido |
|---:|---|---:|---:|---|
| 1 | NiM | 1,0000 | 5 | profissional |
| 2 | A | 1,0027 | 6 | especialista |
| 3 | WL | 1,0081 | 6 | especialista |
| 4 | HC | 1,0467 | 10 | especialista |
| 5 | XX | 1,0572 | 2 | especialista |
| 6 | OP | 1,0599 | 9 | casual |
| 7 | KW | 1,1197 | 4 | casual |
| 8 | RRK | 1,1276 | 6 | casual |
| 9 | IN | 1,1308 | 3 | casual |
| 10 | ST | 1,1356 | 6 | casual |
| 11 | NH | 1,1460 | 2 | iniciante |
| 12 | AB | 1,1471 | 6 | iniciante |

- **As voltas:**
  - são 749 completas (761 menos as 12 do arquivo duplicado), e **557 são válidas** pela regra do ADR;
  - o artigo diz 927. A diferença não está confirmada: a minha contagem tira as voltas parciais das pontas de cada arquivo;
  - o `Lap Invalidated` e o `In Pit` nunca ligam.

| carro | pista | completas | válidas | referência | piloto da referência |
|---|---|---:|---:|---|---|
| BMW Z4 GT3 | Barcelona | 128 | 89 | 1:48,380 | NiM |
| BMW Z4 GT3 | Red Bull Ring | 99 | 90 | 1:31,160 | NiM |
| BMW Z4 GT3 | Monza | 82 | 75 | 1:50,880 | NiM |
| Dallara F317 | Indianápolis (oval) | 3 | 3 | 0:59,660 | HC |
| Dallara F317 | Barcelona | 168 | 87 | 1:37,520 | NiM |
| Dallara F317 | Red Bull Ring | 132 | 98 | 1:23,520 | NiM |
| Dallara F317 | Monza | 98 | 83 | 1:44,300 | A |
| Mazda Miata | Barcelona | 22 | 16 | 2:38,280 | HC |
| Mazda Miata | Red Bull Ring | 9 | 9 | 2:17,320 | OP |
| Mazda Miata | Monza | 8 | 7 | 2:50,240 | HC |

- **O tempo da grade** bate com o `Last Lap Time` do jogo em até 0,027 s, e em 0,009 s no desvio.

## Parte C: as passagens e as medidas

### A regra das curvas da base

- **A grade:** a posição normalizada no traçado × o comprimento da pista, a cada 2 m. O comprimento é a mediana da distância percorrida nas voltas da pista: Barcelona 4.609 m, Red Bull Ring 4.294 m, Monza 5.762 m e Indianápolis 4.051 m.
- **As curvas:**
  - a trajetória (x, y) da volta de referência de cada carro e pista;
  - a curvatura pelo Savitzky–Golay de 12 m;
  - a regra do `detect_corners` de Interlagos: \|curvatura\| > 1/200 m⁻¹, trechos de 25 m ou mais, junção até 30 m;
  - o ápice é o ponto de maior curvatura, e o "meio" é o trecho com \|curvatura\| ≥ 0,6 × a maior.
- **As fases:**
  - o começo da frenagem (b) é o percentil 10 do começo da frenagem das passagens daquele carro na curva, menos 10 m, limitado ao fim da curva anterior;
  - a mínima e a retomada do acelerador seguem as regras do pedido 38 (a função `medir`).
- **O resultado da regra:**
  - Barcelona tem 12 curvas (GT3), 14 (F317) e 13 (Miata);
  - Red Bull Ring tem 8, 8 e 7;
  - Monza tem 10 em cada carro;
  - **Indianápolis (oval) tem 0 curvas:** a velocidade fica entre 241 e 246 km/h, e o raio passa de 200 m.

### As medidas e a conferência com o pedido 38 (C.3)

- **As 10 medidas** são calculadas pela mesma função (`biblioteca.medir`) nos dois lados, com os marcos do pedido 38 (`corner_window`).
  - A "entrada do volante" usa \|volante\| ≥ 15% do pico, porque o sinal do volante da base não é o mesmo do nosso.
  - No vetor, as medidas do freio (7 e 8) quase sempre caem. Elas só existem com frenagem de 0,6 s ou mais e com a referência freando na mesma curva.
- **A conferência:**
  - **o código bate:** nas 2.016 passagens das 144 voltas do pedido 38, a função do próprio pedido 38 (`measure_passage`), rodada no store de hoje, e a nova dão o mesmo valor (diferença zero) nas três medidas em comum: a posição da mínima, a mínima ÷ a entrada e o tempo até o pico do freio;
  - **o dado não bate:** contra o `estilo.json` do pedido 38, 6 das 15 medianas diferem, em até 0,011.

| tipo (pedido 38) | quem | medida | n agora | n no 38 | mediana agora | no 38 | diferença |
|---|---|---|---:|---:|---:|---:|---:|
| lenta | piloto | posição da mínima | 780 | 780 | 0,5581 | 0,5541 | +0,0040 |
| lenta | piloto | mínima ÷ entrada | 780 | 780 | 0,5313 | 0,5312 | +0,0001 |
| média | piloto | tempo até o pico | 159 | 161 | 0,2327 | 0,2354 | −0,0027 |
| rápida | IA | posição da mínima | 14 | 14 | 0,0227 | 0,0114 | +0,0113 |
| rápida | IA | mínima ÷ entrada | 14 | 14 | 0,9996 | 0,9995 | +0,0001 |

As outras 10 batem exatamente.

- **A causa:**
  - o store v2 foi regravado em 15/11 (pedido 51), e as grades de algumas voltas antigas mudaram. A diferença se concentra nas C02, C07 e C09;
  - o store de 15/11 (o backup de antes do pedido 54) dá as mesmas diferenças;
  - as passagens do pedido 38 regravadas em 17/11 batem com as de 25/10;
  - não existe cópia do store de 22/10.
- **A decisão:** como o pedido manda parar se não bater, perguntei. Você decidiu **seguir com o store atual.**

### A tabela de contagem

**Passagens por tipo de curva, no vetor (completas):**

| tipo de curva | base | minhas | IA do jogo | volta do modelo |
|---|---:|---:|---:|---:|
| lenta, raio de 50 a 150 m | 675 | 0 | 0 | 0 |
| lenta, raio abaixo de 50 m | 1.626 | 465 | 84 | 6 |
| média, raio de 50 a 150 m | 2.265 | 652 | 84 | 6 |
| média, raio abaixo de 50 m | 0 | 131 | 14 | 1 |
| média, raio acima de 150 m | 88 | 0 | 0 | 0 |
| rápida, raio de 50 a 150 m | 354 | 144 | 14 | 1 |
| **total** | **5.008** | **1.392** | **196** | **14** |

**Por nível (base):**

| tipo de curva | profissional | especialista | casual | iniciante |
|---|---:|---:|---:|---:|
| lenta, raio de 50 a 150 m | 46 | 447 | 173 | 9 |
| lenta, raio abaixo de 50 m | 154 | 1.160 | 279 | 33 |
| média, raio de 50 a 150 m | 230 | 1.643 | 338 | 54 |
| média, raio acima de 150 m | 12 | 62 | 12 | 2 |
| rápida, raio de 50 a 150 m | 38 | 264 | 43 | 9 |

**Por piloto (base):**

| tipo de curva | A | AB | HC | IN | KW | NH | NiM | OP | RRK | ST | WL | XX |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lenta, raio de 50 a 150 m | 229 | 5 | 116 | 3 | 20 | 4 | 46 | 124 | 5 | 21 | 32 | 70 |
| lenta, raio abaixo de 50 m | 812 | 22 | 174 | 24 | 38 | 11 | 154 | 162 | 34 | 21 | 99 | 75 |
| média, raio de 50 a 150 m | 1.202 | 40 | 209 | 43 | 51 | 14 | 230 | 179 | 44 | 21 | 149 | 83 |
| média, raio acima de 150 m | 51 | 2 | 7 | 0 | 4 | 0 | 12 | 5 | 1 | 2 | 4 | 0 |
| rápida, raio de 50 a 150 m | 190 | 6 | 39 | 6 | 2 | 3 | 38 | 25 | 6 | 4 | 25 | 10 |

**Por carro (base, todas as passagens):**

| tipo de curva | GT3 | F317 | Miata |
|---|---:|---:|---:|
| lenta, raio de 50 a 150 m | 445 | 87 | 222 |
| lenta, raio abaixo de 50 m | 1.015 | 963 | 119 |
| média, raio de 50 a 150 m | 988 | 1.416 | 0 |
| média, raio acima de 150 m | 90 | 0 | 0 |
| rápida, raio de 50 a 150 m | 0 | 366 | 0 |

- **As curvas de Interlagos por tipo** (a mínima da volta do modelo e o menor raio da geometria oficial):
  - lenta, raio abaixo de 50 m: C01, C02, C07, C08, C10 e C12;
  - média, raio de 50 a 150 m: C03, C05, C06, C09, C11 e C13;
  - média, raio abaixo de 50 m: C04;
  - rápida, raio de 50 a 150 m: C14.
- **As minhas passagens por sessão** estão em `numeros.json` (`parte_c.contagem.minhas_por_tipo_e_sessao`). São 16 sessões.
- **O desequilíbrio da base:** pela regra de 1,20 × a referência, o piloto A tem metade das passagens da base, e os iniciantes têm 2%.

## Parte D: a clusterização

- **IMN** é a informação mútua normalizada (média aritmética).
- **As medidas** são numeradas como no ADR: 1, a posição da mínima; 2, a mínima ÷ a entrada; 3, a fração perto da mínima; 4, a retomada; 5, do ápice ao pleno; 6, a aceitação do acelerador; 7, o tempo até o pico do freio; 8, o fim da soltura; 9, a sobreposição de freio e volante; 10, a fração sem pedal.
- **O Jaccard** é o médio de 100 reamostragens com 80% dos pilotos.
- **O veredito** aplica a regra do ADR, item 8.
- **A frase técnica de cada grupo,** em todos os agrupamentos, está no anexo, no fim.

#### lenta, raio de 50 a 150 m

- **Passagens que formam grupos:** 675, de 12 pilotos (0 minhas).
- **Medidas do vetor:** 1, 2, 3, 4, 5, 6, 10.

| método | *k* | silhueta | BIC | passagens por grupo | pilotos por grupo | Jaccard por grupo | IMN nível | IMN carro | IMN sessão | veredito |
|---|---:|---:|---:|---|---|---|---:|---:|---:|---|
| k-means | 2 | 0,225 | — | 487 / 188 | 12 / 12 | 0,94 / 0,84 | 0,05 | 0,03 | — | reprovado (silhueta) |
| mistura (completa) | 2 | 0,177 | 10448 | 372 / 303 | 9 / 12 | 0,93 / 0,91 | 0,13 | 0,08 | — | reprovado (silhueta) |
| k-means | 3 | 0,264 | — | 454 / 103 / 118 | 11 / 11 / 10 | 0,92 / 0,85 / 0,84 | 0,09 | 0,07 | — | aceito |
| mistura (completa) | 3 | 0,116 | 10092 | 297 / 329 / 49 | 12 / 8 / 9 | 0,84 / 0,87 / 0,72 | 0,14 | 0,07 | — | reprovado (silhueta) |
| k-means | 4 | 0,220 | — | 386 / 102 / 61 / 126 | 11 / 11 / 10 / 11 | 0,78 / 0,81 / 0,61 / 0,54 | 0,05 | 0,05 | — | reprovado (silhueta, estabilidade) |
| mistura (diagonal) | 4 | -0,017 | 8256 | 122 / 234 / 66 / 253 | 9 / 12 / 9 / 9 | 0,64 / 0,58 / 0,59 / 0,70 | 0,12 | 0,13 | — | reprovado (silhueta, estabilidade) |
| k-means | 5 | 0,169 | — | 53 / 157 / 86 / 311 / 68 | 8 / 8 / 10 / 10 / 7 | 0,55 / 0,62 / 0,79 / 0,80 / 0,71 | 0,09 | 0,15 | — | reprovado (silhueta, estabilidade) |
| mistura (completa) | 5 | -0,039 | 8080 | 24 / 287 / 92 / 258 / 14 | 7 / 9 / 8 / 12 / 6 | 0,39 / 0,73 / 0,63 / 0,54 / 0,25 | 0,12 | 0,11 | — | reprovado (silhueta, estabilidade, tamanho) |
| k-means | 6 | 0,202 | — | 353 / 94 / 19 / 6 / 74 / 129 | 9 / 10 / 7 / 4 / 7 / 10 | 0,62 / 0,76 / 0,58 / 0,59 / 0,71 / 0,40 | 0,10 | 0,12 | — | reprovado (silhueta, estabilidade, tamanho) |
| mistura (completa) | 6 | -0,042 | 7536 | 88 / 185 / 111 / 145 / 120 / 26 | 10 / 7 / 11 / 8 / 9 / 8 | 0,33 / 0,54 / 0,37 / 0,61 / 0,76 / 0,47 | 0,11 | 0,13 | — | reprovado (silhueta, estabilidade) |

**A mistura gaussiana com as duas covariâncias** (a candidata em cada *k* é a de menor BIC):

| *k* | BIC completa | silhueta completa | BIC diagonal | silhueta diagonal |
|---:|---:|---:|---:|---:|
| 2 | 10448 | 0,177 | 11326 | 0,186 |
| 3 | 10092 | 0,116 | 10862 | 0,066 |
| 4 | 9812 | -0,088 | 8256 | -0,017 |
| 5 | 8080 | -0,039 | 8528 | -0,018 |
| 6 | 7536 | -0,042 | 7996 | -0,098 |

#### lenta, raio abaixo de 50 m

- **Passagens que formam grupos:** 2091, de 13 pilotos (465 minhas).
- **Medidas do vetor:** 1, 2, 3, 4, 5, 6, 9, 10.

| método | *k* | silhueta | BIC | passagens por grupo | pilotos por grupo | Jaccard por grupo | IMN nível | IMN carro | IMN sessão | veredito |
|---|---:|---:|---:|---|---|---|---:|---:|---:|---|
| k-means | 2 | 0,146 | — | 1224 / 867 | 13 / 13 | 0,85 / 0,82 | 0,01 | 0,02 | 0,01 | reprovado (silhueta) |
| mistura (completa) | 2 | 0,089 | 35977 | 1127 / 964 | 13 / 11 | 0,91 / 0,89 | 0,08 | 0,01 | 0,01 | reprovado (silhueta) |
| k-means | 3 | 0,156 | — | 1063 / 378 / 650 | 13 / 13 / 13 | 0,68 / 0,56 / 0,70 | 0,04 | 0,04 | 0,02 | reprovado (silhueta, estabilidade) |
| mistura (completa) | 3 | 0,069 | 35127 | 875 / 813 / 403 | 10 / 13 / 13 | 0,86 / 0,75 / 0,72 | 0,08 | 0,02 | 0,02 | reprovado (silhueta) |
| k-means | 4 | 0,168 | — | 245 / 406 / 969 / 471 | 13 / 13 / 13 / 13 | 0,71 / 0,70 / 0,79 / 0,74 | 0,05 | 0,02 | 0,03 | reprovado (silhueta) |
| mistura (completa) | 4 | 0,022 | 34585 | 732 / 686 / 364 / 309 | 13 / 10 / 13 / 13 | 0,69 / 0,79 / 0,61 / 0,74 | 0,09 | 0,02 | 0,03 | reprovado (silhueta) |
| k-means | 5 | 0,158 | — | 812 / 221 / 423 / 229 / 406 | 13 / 13 / 13 / 13 / 13 | 0,78 / 0,74 / 0,72 / 0,76 / 0,67 | 0,05 | 0,02 | 0,04 | reprovado (silhueta) |
| mistura (completa) | 5 | 0,022 | 34182 | 339 / 167 / 137 / 792 / 656 | 13 / 8 / 12 / 13 / 9 | 0,68 / 0,63 / 0,61 / 0,70 / 0,78 | 0,09 | 0,02 | 0,03 | reprovado (silhueta) |
| k-means | 6 | 0,146 | — | 332 / 318 / 763 / 210 / 283 / 185 | 12 / 13 / 12 / 13 / 13 / 10 | 0,67 / 0,69 / 0,76 / 0,76 / 0,62 / 0,70 | 0,05 | 0,02 | 0,05 | reprovado (silhueta) |
| mistura (completa) | 6 | -0,026 | 33803 | 301 / 192 / 445 / 248 / 175 / 730 | 13 / 8 / 9 / 13 / 8 / 13 | 0,52 / 0,54 / 0,76 / 0,56 / 0,29 / 0,55 | 0,09 | 0,03 | 0,04 | reprovado (silhueta, estabilidade) |

**A mistura gaussiana com as duas covariâncias** (a candidata em cada *k* é a de menor BIC):

| *k* | BIC completa | silhueta completa | BIC diagonal | silhueta diagonal |
|---:|---:|---:|---:|---:|
| 2 | 35977 | 0,089 | 40246 | 0,071 |
| 3 | 35127 | 0,069 | 39259 | 0,089 |
| 4 | 34585 | 0,022 | 38727 | 0,015 |
| 5 | 34182 | 0,022 | 38403 | 0,047 |
| 6 | 33803 | -0,026 | 38233 | 0,069 |

#### média, raio de 50 a 150 m

- **Passagens que formam grupos:** 2917, de 13 pilotos (652 minhas).
- **Medidas do vetor:** 1, 2, 3, 4, 5, 6, 10.

| método | *k* | silhueta | BIC | passagens por grupo | pilotos por grupo | Jaccard por grupo | IMN nível | IMN carro | IMN sessão | veredito |
|---|---:|---:|---:|---|---|---|---:|---:|---:|---|
| k-means | 2 | 0,223 | — | 1890 / 1027 | 13 / 13 | 0,90 / 0,82 | 0,04 | 0,00 | 0,01 | reprovado (silhueta) |
| mistura (completa) | 2 | 0,014 | 23654 | 2003 / 914 | 13 / 12 | 0,70 / 0,55 | 0,01 | 0,05 | 0,01 | reprovado (silhueta, estabilidade) |
| k-means | 3 | 0,213 | — | 1801 / 1085 / 31 | 13 / 13 / 1 | 0,91 / 0,81 / 1,00 | 0,04 | 0,00 | 0,02 | reprovado (silhueta, tamanho) |
| mistura (completa) | 3 | -0,009 | 18717 | 901 / 777 / 1239 | 12 / 13 / 12 | 0,76 / 0,71 / 0,74 | 0,06 | 0,03 | 0,02 | reprovado (silhueta) |
| k-means | 4 | 0,220 | — | 1702 / 484 / 31 / 700 | 13 / 13 / 1 / 12 | 0,86 / 0,74 / 1,00 / 0,70 | 0,06 | 0,00 | 0,03 | reprovado (silhueta, tamanho) |
| mistura (completa) | 4 | -0,033 | 18313 | 952 / 900 / 1063 / 2 | 13 / 12 / 12 / 2 | 0,60 / 0,77 / 0,71 / 0,02 | 0,06 | 0,03 | 0,02 | reprovado (silhueta, estabilidade, tamanho) |
| k-means | 5 | 0,246 | — | 1636 / 469 / 180 / 601 / 31 | 13 / 13 / 11 / 12 / 1 | 0,88 / 0,81 / 0,69 / 0,74 / 1,00 | 0,08 | 0,00 | 0,03 | reprovado (silhueta, tamanho) |
| mistura (completa) | 5 | -0,046 | 14501 | 858 / 498 / 153 / 569 / 839 | 11 / 13 / 13 / 6 / 13 | 0,85 / 0,84 / 0,60 / 0,75 / 0,75 | 0,07 | 0,02 | 0,04 | reprovado (silhueta) |
| k-means | 6 | 0,262 | — | 160 / 596 / 1540 / 160 / 31 / 430 | 9 / 12 / 13 / 11 / 1 / 13 | 0,72 / 0,76 / 0,90 / 0,85 / 1,00 / 0,73 | 0,07 | 0,00 | 0,04 | reprovado (tamanho) |
| mistura (completa) | 6 | -0,043 | 11532 | 443 / 553 / 867 / 599 / 313 / 142 | 12 / 6 / 11 / 13 / 13 / 13 | 0,83 / 0,74 / 0,78 / 0,51 / 0,43 / 0,51 | 0,08 | 0,04 | 0,04 | reprovado (silhueta, estabilidade) |

**A mistura gaussiana com as duas covariâncias** (a candidata em cada *k* é a de menor BIC):

| *k* | BIC completa | silhueta completa | BIC diagonal | silhueta diagonal |
|---:|---:|---:|---:|---:|
| 2 | 23654 | 0,014 | 30598 | -0,001 |
| 3 | 18717 | -0,009 | 21627 | -0,021 |
| 4 | 18313 | -0,033 | 20235 | -0,037 |
| 5 | 14501 | -0,046 | 22080 | -0,059 |
| 6 | 11532 | -0,043 | 16442 | -0,041 |

#### média, raio abaixo de 50 m

- **Passagens que formam grupos:** 131, de 1 pilotos (131 minhas).
- **Situação:** amostra insuficiente: menos de 3 pilotos. Não foi agrupado.

#### média, raio acima de 150 m

- **Passagens que formam grupos:** 88, de 9 pilotos (0 minhas).
- **Medidas do vetor:** 1, 2, 3, 4, 5, 6, 10.

| método | *k* | silhueta | BIC | passagens por grupo | pilotos por grupo | Jaccard por grupo | IMN nível | IMN carro | IMN sessão | veredito |
|---|---:|---:|---:|---|---|---|---:|---:|---:|---|
| k-means | 2 | 0,754 | — | 86 / 2 | 9 / 2 | 0,99 / 0,85 | 0,02 | — | — | reprovado (tamanho) |
| mistura (diagonal) | 2 | 0,499 | -658 | 78 / 10 | 8 / 6 | 0,98 / 0,91 | 0,05 | — | — | reprovado (tamanho) |
| k-means | 3 | 0,468 | — | 12 / 74 / 2 | 4 / 9 / 2 | 0,88 / 0,97 / 0,95 | 0,03 | — | — | reprovado (tamanho) |
| mistura (completa) | 3 | 0,299 | -838 | 13 / 72 / 3 | 6 / 7 / 3 | 0,60 / 0,89 / 0,73 | 0,09 | — | — | reprovado (tamanho) |
| k-means | 4 | 0,465 | — | 15 / 2 / 59 / 12 | 6 / 2 / 6 / 4 | 0,52 / 0,95 / 0,86 / 0,94 | 0,09 | — | — | reprovado (estabilidade, tamanho) |
| mistura (diagonal) | 4 | 0,322 | -829 | 77 / 8 / 2 / 1 | 8 / 5 / 2 / 1 | 0,88 / 0,73 / 0,97 / 0,77 | 0,08 | — | — | reprovado (tamanho) |
| k-means | 5 | 0,451 | — | 15 / 2 / 12 / 58 / 1 | 6 / 2 / 4 / 6 / 1 | 0,94 / 1,00 / 0,89 / 0,94 / 1,00 | 0,11 | — | — | reprovado (tamanho) |
| mistura (completa) | 5 | 0,257 | -1060 | 24 / 2 / 4 / 14 / 44 | 5 / 2 / 3 / 6 / 3 | 0,29 / 1,00 / 0,35 / 0,48 / 0,71 | 0,18 | — | — | reprovado (estabilidade, tamanho) |
| k-means | 6 | 0,424 | — | 52 / 12 / 1 / 2 / 9 / 12 | 5 / 4 / 1 / 2 / 4 / 5 | 0,94 / 0,79 / 1,00 / 1,00 / 0,61 / 0,88 | 0,19 | — | — | reprovado (tamanho) |
| mistura (diagonal) | 6 | 0,260 | -1126 | 44 / 2 / 2 / 1 / 35 / 4 | 5 / 2 / 2 / 1 / 8 / 3 | 0,88 / 0,77 / 1,00 / 1,00 / 0,72 / 0,60 | 0,14 | — | — | reprovado (tamanho) |

**A mistura gaussiana com as duas covariâncias** (a candidata em cada *k* é a de menor BIC):

| *k* | BIC completa | silhueta completa | BIC diagonal | silhueta diagonal |
|---:|---:|---:|---:|---:|
| 2 | -625 | 0,455 | -658 | 0,499 |
| 3 | -838 | 0,299 | -747 | 0,311 |
| 4 | -824 | 0,263 | -829 | 0,322 |
| 5 | -1060 | 0,257 | -1013 | 0,251 |
| 6 | -914 | 0,427 | -1126 | 0,260 |

#### rápida, raio de 50 a 150 m

- **Passagens que formam grupos:** 498, de 13 pilotos (144 minhas).
- **Medidas do vetor:** 1, 2, 3, 4, 5, 6, 10.

| método | *k* | silhueta | BIC | passagens por grupo | pilotos por grupo | Jaccard por grupo | IMN nível | IMN carro | IMN sessão | veredito |
|---|---:|---:|---:|---|---|---|---:|---:|---:|---|
| k-means | 2 | 0,364 | — | 75 / 423 | 3 / 13 | 0,75 / 0,92 | 0,02 | — | 0,04 | aceito |
| mistura (completa) | 2 | 0,121 | -936 | 292 / 206 | 10 / 13 | 0,82 / 0,79 | 0,02 | — | 0,06 | reprovado (silhueta) |
| k-means | 3 | 0,411 | — | 366 / 75 / 57 | 10 / 3 / 11 | 0,89 / 0,75 / 0,83 | 0,05 | — | 0,06 | aceito |
| mistura (completa) | 3 | 0,066 | -2076 | 93 / 283 / 122 | 11 / 9 / 12 | 0,45 / 0,89 / 0,64 | 0,04 | — | 0,06 | reprovado (silhueta, estabilidade) |
| k-means | 4 | 0,305 | — | 297 / 67 / 52 / 82 | 8 / 3 / 10 / 10 | 0,84 / 0,70 / 0,83 / 0,71 | 0,11 | — | 0,08 | aceito |
| mistura (completa) | 4 | 0,072 | -4375 | 61 / 253 / 90 / 94 | 5 / 6 / 12 / 10 | 0,69 / 0,91 / 0,66 / 0,79 | 0,10 | — | 0,07 | reprovado (silhueta) |
| k-means | 5 | 0,339 | — | 48 / 50 / 267 / 61 / 72 | 10 / 5 / 8 / 3 / 11 | 0,72 / 0,84 / 0,90 / 0,73 / 0,83 | 0,11 | — | 0,07 | aceito |
| mistura (completa) | 5 | 0,013 | -4528 | 51 / 253 / 28 / 97 / 69 | 6 / 6 / 4 / 11 / 12 | 0,70 / 0,87 / 0,35 / 0,58 / 0,54 | 0,09 | — | 0,07 | reprovado (silhueta, estabilidade) |
| k-means | 6 | 0,353 | — | 36 / 51 / 60 / 252 / 72 / 27 | 7 / 5 / 3 / 8 / 10 / 8 | 0,78 / 0,90 / 0,74 / 0,84 / 0,84 / 0,70 | 0,12 | — | 0,08 | aceito |
| mistura (completa) | 6 | -0,024 | -4911 | 61 / 59 / 253 / 15 / 60 / 50 | 6 / 10 / 6 / 4 / 11 / 6 | 0,45 / 0,62 / 0,77 / 0,25 / 0,55 / 0,77 | 0,08 | — | 0,07 | reprovado (silhueta, estabilidade, tamanho) |

**A mistura gaussiana com as duas covariâncias** (a candidata em cada *k* é a de menor BIC):

| *k* | BIC completa | silhueta completa | BIC diagonal | silhueta diagonal |
|---:|---:|---:|---:|---:|
| 2 | -936 | 0,121 | 179 | 0,120 |
| 3 | -2076 | 0,066 | -433 | 0,055 |
| 4 | -4375 | 0,072 | -1003 | 0,050 |
| 5 | -4528 | 0,013 | -1660 | 0,004 |
| 6 | -4911 | -0,024 | -1689 | 0,012 |

### O que significam os grupos aceitos

**Lenta, raio de 50 a 150 m** (*k-means*, *k* = 3, silhueta 0,264, fraca; só a base):

- **grupo 0** (454 passagens, 11 pilotos): a passagem típica, perto da média em tudo, com mais tempo perto da mínima (z +0,26) e menos tempo sem pedal (z −0,23);
- **grupo 1** (103 passagens, 11 pilotos): a mínima tarde na curva (z +1,28) e a retomada do acelerador cedo em relação à mínima (z −1,17), uma curva em V com a mínima no fim;
- **grupo 2** (118 passagens, 10 pilotos): a retomada e o acelerador pleno tarde (z +1,19 e +1,20), uma saída paciente.

**Rápida, raio de 50 a 150 m** (*k-means*, *k* = 3, silhueta 0,411, fraca; a C14 e as curvas rápidas do F317):

- **grupo 0** (366 passagens, 10 pilotos, 84 minhas): a retomada e o pleno um pouco depois da média (z +0,42 e +0,36);
- **grupo 1** (75 passagens, 3 pilotos, **58 minhas**): a retomada e o pleno muito antes da mínima (z −2,15 e −1,98). É a passagem de pé quase embaixo;
- **grupo 2** (57 passagens, 11 pilotos, 2 minhas): a mínima tarde (z +1,86) e uma queda maior de velocidade (a mínima ÷ a entrada com z −1,81). É a passagem com frenagem ou alívio forte.

**Nenhum agrupamento foi "nível de desempenho"** (a maior IMN com o nível foi 0,19), e nenhum foi reprovado por sessão ou por carro (a maior IMN foi 0,15).

**Uma limitação vista depois dos números, sem mudar regra:**

- o grupo 1 da C14 tem 77% de passagens minhas;
- o critério de carro só olha as passagens da base, e a base, nesse tipo, só tem o F317;
- a IMN entre o grupo e o lado (o nosso contra a base) é 0,158, abaixo de 0,50. Mesmo assim, o grupo pode refletir o carro e o simulador, e não só o estilo.

## Parte E: a biblioteca e o KNN

### O KNN

| tipo | agrupamento | *k* final | acurácia (deixando um piloto de fora) | classe mais frequente | intervalo de 90% | veredito |
|---|---|---:|---:|---:|---|---|
| lenta, raio de 50 a 150 m | *k-means*, *k* = 3 | 5 | 0,898 | 0,673 | [0,846; 0,940] | aceito |
| rápida, raio de 50 a 150 m | *k-means*, *k* = 3 | 3 | 0,954 | 0,735 | [0,926; 0,985] | aceito |

**A matriz de confusão (linhas: o grupo; colunas: o previsto):**

| lenta, raio de 50 a 150 m | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 445 | 3 | 6 |
| 1 | 24 | 77 | 2 |
| 2 | 32 | 2 | 84 |

| rápida, raio de 50 a 150 m | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 362 | 1 | 3 |
| 1 | 10 | 64 | 1 |
| 2 | 8 | 0 | 49 |

- **O *k* escolhido em cada rodada** está em `numeros.json`: entre 3 e 7 na lenta, e sempre 3 na rápida.
- **O limiar de "não conclusiva"** (o percentil 95 da distância média aos *k* vizinhos dentro da biblioteca) é 2,717 na lenta e 1,669 na rápida.

### O meu perfil (só a C14)

| | passagens | não conclusivas | grupo 0 | grupo 1 | grupo 2 |
|---|---:|---:|---:|---:|---:|
| todas as minhas, pelo KNN treinado sem mim | 144 | 58 (40,3%) | 95,3% | 4,7% | 0% |
| sessão 2026-10-11 (a única com 10 passagens conclusivas ou mais) | 10 | — | 100% | 0% | 0% |
| para comparar: o agrupamento (com a minha participação) | 144 | — | 84 | 58 | 2 |

- **A estabilidade entre sessões não pode ser medida:** só uma sessão tem 10 passagens conclusivas ou mais. O valor calculado, 0,954, vem de uma sessão só.
- **As passagens minhas do grupo 1 ficam "não conclusivas" para o KNN treinado sem mim,** porque, sem elas, o grupo 1 tem 17 passagens de 2 pilotos. É mais um sinal de que esse grupo é do nosso lado.

### A IA do jogo e a volta do modelo (marca: pedais do controlador da IA, ADR 0032, item 5; só posicionadas)

| | passagens | não conclusivas | grupo 0 | grupo 1 | grupo 2 |
|---|---:|---:|---:|---:|---:|
| IA do jogo (C14) | 14 | 0 | 0% | 100% | 0% |
| volta do modelo (C14) | 1 | 0 | 100% | 0% | 0% |

### As posições contínuas nas curvas sem grupo aceito (item 10, informativo)

- **O que a tabela mostra:** a mediana do escore-z e o percentil dessa mediana entre as passagens de cada nível da base. Os níveis são P (profissional), E (especialista), C (casual) e I (iniciante).
- **Por que é informativa:** o ADR manda dar as posições contínuas quando nenhum grupo é aceito. Como houve grupo em dois tipos, elas ficam como informação nos tipos sem grupo onde eu apareço. Os números por sessão estão em `numeros.json` (`parte_e.percentis_informativos`).

**Lenta, raio abaixo de 50 m** (C01, C02, C07, C08, C10 e C12):

| medida | eu: z | P | E | C | I | IA: z | P | E | C | I |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 posição da mínima | −0,12 | 22 | 42 | 37 | 6 | −0,22 | 14 | 35 | 35 | 6 |
| 2 mínima ÷ entrada | +0,16 | 95 | 83 | 80 | 85 | −0,31 | 20 | 28 | 55 | 67 |
| 3 perto da mínima | +0,13 | 68 | 53 | 53 | 70 | +0,47 | 89 | 77 | 75 | 85 |
| 4 retomada | +0,65 | 92 | 93 | 88 | 70 | +0,59 | 91 | 92 | 88 | 70 |
| 5 do ápice ao pleno | +0,00 | 96 | 66 | 57 | 55 | −0,48 | 54 | 31 | 28 | 27 |
| 6 aceitação do acelerador | +0,03 | 25 | 42 | 69 | 94 | +0,61 | 72 | 71 | 83 | 97 |
| 9 sobreposição freio e volante | −0,54 | 13 | 27 | 41 | 49 | +0,26 | 55 | 64 | 71 | 82 |
| 10 sem pedal | +0,53 | 92 | 93 | 80 | 39 | −0,35 | 40 | 61 | 51 | 6 |

**Média, raio de 50 a 150 m** (C03, C05, C06, C09, C11 e C13):

| medida | eu: z | P | E | C | I | IA: z | P | E | C | I |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 posição da mínima | −0,13 | 54 | 57 | 61 | 52 | −0,13 | 54 | 57 | 61 | 52 |
| 2 mínima ÷ entrada | +0,23 | 55 | 58 | 72 | 70 | +0,23 | 55 | 58 | 72 | 70 |
| 3 perto da mínima | −0,03 | 44 | 37 | 60 | 48 | −0,08 | 40 | 34 | 58 | 46 |
| 4 retomada | +0,10 | 30 | 50 | 49 | 43 | −0,07 | 18 | 37 | 39 | 28 |
| 5 do ápice ao pleno | −0,49 | 32 | 18 | 15 | 4 | −0,69 | 7 | 8 | 12 | 2 |
| 6 aceitação do acelerador | −0,07 | 36 | 43 | 52 | 63 | +0,04 | 51 | 52 | 57 | 69 |
| 10 sem pedal | +0,15 | 50 | 69 | 70 | 44 | +0,15 | 50 | 69 | 70 | 44 |

- **A leitura nas lentas fechadas:** eu tiro mais velocidade relativa da entrada (a mínima ÷ a entrada no percentil 80 a 95), retomo o acelerador mais tarde em relação à mínima (percentil 70 a 93), fico mais tempo sem pedal (percentil 80 a 93, menos contra os iniciantes) e sobreponho menos o freio e o volante (percentil 13 a 49).
- **A IA:** sobrepõe mais o freio e o volante e fica menos tempo sem pedal.
- **Por que algumas linhas se repetem entre mim e a IA nas médias** (medidas 1, 2 e 10): a mediana cai no mesmo valor discreto (a mínima no começo da curva, com Δ igual a zero).

### Fora do vetor, relatados à parte

| | tempo relativo (mediana) | uso relativo da aderência (mediana) |
|---|---:|---:|
| profissional (base) | 1,004 | 1,000 |
| especialista (base) | 1,021 | 0,957 |
| casual (base) | 1,120 | 0,898 |
| iniciante (base) | 1,153 | 0,792 |
| eu (contra a volta do modelo) | 1,074 | 0,867 |
| IA do jogo (contra a volta do modelo) | 1,006 | 0,982 |

- **A comparação entre os lados é só indicativa:** o tempo e a aderência são relativos à referência de cada lado.
- **A consistência** (o desvio de cada medida entre as passagens do piloto na mesma curva) está em `numeros.json` (`parte_e.a_parte`). A IA é de 3,7 a 16,4 vezes mais consistente que eu, conforme a medida.

## Parte F: as figuras e os números

Todas estão em `docs/monografia/imagens/`, em PNG de 300 dpi, com Times New Roman, em português, sem título dentro da figura e com vírgula decimal.

1. **`fig_4_estilo_silhueta.png`:** a silhueta por *k* e por método (*k-means*, mistura completa e mistura diagonal), um painel por tipo agrupado, com a linha de 0,25. Os agrupamentos aceitos ficam circulados.
2. **`fig_4_estilo_grupos.png`:** as passagens da base nas duas primeiras componentes principais, por tipo. A cor é o grupo aceito, nos dois tipos com grupo, e o nível inferido, nos outros. As minhas passagens (x), as da IA (triângulo) e a volta do modelo (estrela) ficam por cima.
3. **`fig_4_estilo_perfil.png`:** o meu perfil na C14 (todas as minhas e a única sessão com 10 passagens conclusivas), com a IA e a volta do modelo.

**Os números de cada figura** (os valores, a variância das componentes e as contagens) estão em `numeros.json` (`figuras`), junto com as tabelas das Partes C a E.

**Sugestões de legenda para o Word:**

- **Figura 4.x:** silhueta média por número de grupos (*k*) e por método, em cada tipo de curva. A linha tracejada marca 0,25; os círculos marcam os agrupamentos que passaram em todos os critérios do ADR 0034.
- **Figura 4.y:** passagens da base nas duas primeiras componentes principais de cada tipo de curva, com as passagens do piloto, as da IA do jogo e a volta do modelo por cima.
- **Figura 4.z:** proporção das passagens do piloto, da IA do jogo e da volta do modelo em cada grupo aceito da curva rápida (C14).

## Parte G: a documentação

- **ADR 0034:** a emenda (item 12), o esclarecimento do arquivo duplicado e a seção "Resultado". A linha do índice ganhou o resultado.
- **`docs/tecnica_de_pilotagem_lista.md`:** E3 e E4 com o resultado, F1 feita (✅) e uma linha no histórico.
- **`docs/modelo2_tecnica_e_estilo.md`:** a seção 4, "A biblioteca de estilos", com o que foi feito, o resultado, a leitura e onde ficam as saídas.
- **O código:**
  - `backend/ml/modelo2/base_externa.py`: o download, o leitor restrito do pickle, o leitor do `.ld` e a conferência;
  - `backend/ml/modelo2/biblioteca.py`: as passagens, as 10 medidas, as curvas da base, o nível pelo tempo e a normalização;
  - `backend/ml/modelo2/agrupamento.py`: os métodos, os critérios, o KNN, o perfil e os percentis;
  - os scripts `ml/scripts/biblioteca_estilos.py` (`baixar`, `conferir` e `passagens`), `_rodar_agrupamentos_53.py` (Parte D), `_biblioteca_53.py` (Parte E) e `_figuras_53.py` (Parte F). A Parte C, refeita pelo comando `passagens`, dá exatamente as mesmas passagens.
- **O `docs/backlog.md` não foi editado.** Os itens estão no fim.

## Testes

- **A suíte do backend:** **1.024 passed, 41 skipped, 4 errors, nenhuma falha,** em 8 min 36 s. A saída está em `pytest.txt`.
- **Os 4 erros são do ambiente, não deste pedido:**
  - são os testes de `tests/test_ml_service.py`, que procuram a geometria em `data/cache/tracks/` da própria pasta;
  - a pasta do 53 é uma worktree sem `data/cache`, e esses testes não importam nada do código novo.
- **A primeira rodada achou uma falha real,** que foi corrigida:
  - o teste de guarda `test_so_o_resultado_do_pedido_47_pede_as_sessoes_da_copia` (ADR 0029) acusou que `biblioteca.py` pedia as sessões da cópia da pista por conta própria;
  - agora ele usa `ml.pista_teste.etapas.sessoes_da_copia()`, o mesmo caminho do `volta_do_modelo.py`;
  - as passagens refeitas são idênticas às usadas nas Partes D a F.
- **Os testes novos (10):**
  - `tests/test_base_externa.py` (3): o pickle restrito, o leitor do `.ld` num arquivo sintético e o filtro das pastas humanas;
  - `tests/test_biblioteca_estilos.py` (7): a curvatura de um círculo, os tipos de curva, o nível pelo tempo, as medidas numa passagem sintética, dois grupos separados aceitos (e "nível de desempenho" quando coincidem com o nível), o ruído reprovado pela silhueta e o KNN deixando um piloto de fora.

## O envio ao GitHub

**Não enviei nada**, como você pediu.

**Antes do envio, conferi os commits da branch:**

- nenhum arquivo acima de 50 MB (o maior é o `numeros.json`, com cerca de 340 KB);
- nada de `data/` (a base fica em `data/externo/`, no `.gitignore`), nenhuma gravação, nenhum `.ai` e nenhum segredo.

**Os comandos para você rodar no terminal:**

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 push -u origin etapa/biblioteca-de-estilos
```

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 ls-remote origin refs/heads/etapa/biblioteca-de-estilos
```

O hash do segundo comando precisa ser igual ao do `git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 rev-parse HEAD`.

## Coisas que não batiam com o contexto

1. **O nível por piloto e os 15 pilotos:** a base não traz o nível, e são 16 códigos. Decidido por você: o nível pelo tempo e os `A_*` como um piloto.
2. **As 927 voltas:** encontrei 749 completas, depois do arquivo duplicado, e 557 válidas.
3. **A telemetria dos `.pkl` não tem os pedais;** os `.ld` têm.
4. **A taxa de amostragem** não é a que o cartão do conjunto diz (ver a Parte B).
5. **Um `.ld` duplicado** aparece em duas pastas de pilotos (AR e M) e ficou fora.
6. **A conferência C.3 com o pedido 38** bate no código, mas não no dado. Decidido por você: seguir com o store atual.
7. **O ADR 0033** ainda não está em `develop`, e o índice dos ADRs vai precisar de ajuste à mão no merge.

## Itens para o backlog (não editei o `docs/backlog.md`)

1. **Pedir aos autores do Assetto Corsa Gym** o mapa de cada código para o nível e a confirmação dos `A_*`. Com a resposta, refazer a Parte D com o nível verdadeiro.
2. **Gravar eu e a IA no Dallara F317, numa pista da base** (lista viva, F2 e F3). É o caminho para separar o estilo do carro e do simulador, que o grupo 1 da C14 sugere.
3. **Conferir a contagem das voltas** contra a Tabela 1 do artigo (749/761 contra 927).
4. **Registrar a mudança das grades do store v2 em 15/11** (pedido 51). As passagens do pedido 38 mudaram em cerca de 12% na posição da mínima, sobretudo nas C02, C07 e C09. Os resultados do Modelo 2 que dependem disso podem precisar de uma rodada nova.
5. **No merge depois do 52,** resolver a tabela do índice dos ADRs (as linhas do 0033 e do 0034).
6. **A medida 9 (a sobreposição de freio e volante)** usa o módulo do volante. Ela pode ser revista com o sinal do volante da base, quando ele for conferido.

## Anexo: a frase técnica de cada grupo, em todos os agrupamentos

A frase cita as duas medidas de maior \|z\| médio do grupo.

#### lenta, raio de 50 a 150 m

- **k-means, *k* = 2** (reprovado):
  - grupo 0 (487 passagens): do ápice ao pleno abaixo da média (z -0,40); retomada relativa abaixo da média (z -0,31).
  - grupo 1 (188 passagens): do ápice ao pleno acima da média (z +1,03); retomada relativa acima da média (z +0,93).
- **mistura (completa), *k* = 2** (reprovado):
  - grupo 0 (372 passagens): do ápice ao pleno abaixo da média (z -0,28); fração sem pedal abaixo da média (z -0,19).
  - grupo 1 (303 passagens): do ápice ao pleno acima da média (z +0,34); fração perto da mínima abaixo da média (z -0,21).
- **k-means, *k* = 3** (aceito):
  - grupo 0 (454 passagens): fração perto da mínima acima da média (z +0,26); fração sem pedal abaixo da média (z -0,23).
  - grupo 1 (103 passagens): posição da mínima acima da média (z +1,28); retomada relativa abaixo da média (z -1,17).
  - grupo 2 (118 passagens): do ápice ao pleno acima da média (z +1,20); retomada relativa acima da média (z +1,19).
- **mistura (completa), *k* = 3** (reprovado):
  - grupo 0 (297 passagens): do ápice ao pleno acima da média (z +0,42); posição da mínima abaixo da média (z -0,16).
  - grupo 1 (329 passagens): do ápice ao pleno abaixo da média (z -0,33); aceitação do acelerador acima da média (z +0,19).
  - grupo 2 (49 passagens): fração sem pedal acima da média (z +1,22); aceitação do acelerador abaixo da média (z -0,68).
- **k-means, *k* = 4** (reprovado):
  - grupo 0 (386 passagens): do ápice ao pleno abaixo da média (z -0,31); fração perto da mínima acima da média (z +0,28).
  - grupo 1 (102 passagens): do ápice ao pleno acima da média (z +1,46); retomada relativa acima da média (z +1,12).
  - grupo 2 (61 passagens): posição da mínima acima da média (z +1,80); retomada relativa abaixo da média (z -1,43).
  - grupo 3 (126 passagens): aceitação do acelerador abaixo da média (z -1,10); fração perto da mínima abaixo da média (z -1,07).
- **mistura (diagonal), *k* = 4** (reprovado):
  - grupo 0 (122 passagens): retomada relativa acima da média (z +0,31); aceitação do acelerador acima da média (z +0,26).
  - grupo 1 (234 passagens): aceitação do acelerador abaixo da média (z -0,42); do ápice ao pleno acima da média (z +0,21).
  - grupo 2 (66 passagens): fração sem pedal acima da média (z +0,97); fração perto da mínima abaixo da média (z -0,64).
  - grupo 3 (253 passagens): do ápice ao pleno abaixo da média (z -0,31); aceitação do acelerador acima da média (z +0,29).
- **k-means, *k* = 5** (reprovado):
  - grupo 0 (53 passagens): posição da mínima acima da média (z +1,88); retomada relativa abaixo da média (z -1,62).
  - grupo 1 (157 passagens): fração sem pedal abaixo da média (z -1,13); aceitação do acelerador abaixo da média (z -0,40).
  - grupo 2 (86 passagens): do ápice ao pleno acima da média (z +1,59); retomada relativa acima da média (z +1,17).
  - grupo 3 (311 passagens): do ápice ao pleno abaixo da média (z -0,37); fração perto da mínima acima da média (z +0,30).
  - grupo 4 (68 passagens): fração perto da mínima abaixo da média (z -1,84); aceitação do acelerador abaixo da média (z -0,87).
- **mistura (completa), *k* = 5** (reprovado):
  - grupo 0 (24 passagens): fração sem pedal acima da média (z +2,41); mínima ÷ entrada abaixo da média (z -1,84).
  - grupo 1 (287 passagens): fração sem pedal abaixo da média (z -0,30); do ápice ao pleno abaixo da média (z -0,27).
  - grupo 2 (92 passagens): retomada relativa acima da média (z +0,34); aceitação do acelerador acima da média (z +0,27).
  - grupo 3 (258 passagens): do ápice ao pleno acima da média (z +0,31); aceitação do acelerador abaixo da média (z -0,29).
  - grupo 4 (14 passagens): mínima ÷ entrada acima da média (z +2,70); do ápice ao pleno abaixo da média (z -1,38).
- **k-means, *k* = 6** (reprovado):
  - grupo 0 (353 passagens): do ápice ao pleno abaixo da média (z -0,25); fração sem pedal abaixo da média (z -0,22).
  - grupo 1 (94 passagens): do ápice ao pleno acima da média (z +1,59); retomada relativa acima da média (z +1,09).
  - grupo 2 (19 passagens): posição da mínima acima da média (z +2,99); mínima ÷ entrada abaixo da média (z -2,22).
  - grupo 3 (6 passagens): mínima ÷ entrada acima da média (z +6,33); posição da mínima abaixo da média (z -0,65).
  - grupo 4 (74 passagens): fração perto da mínima abaixo da média (z -1,75); aceitação do acelerador abaixo da média (z -0,96).
  - grupo 5 (129 passagens): retomada relativa abaixo da média (z -1,15); posição da mínima acima da média (z +0,66).
- **mistura (completa), *k* = 6** (reprovado):
  - grupo 0 (88 passagens): aceitação do acelerador acima da média (z +0,72); fração perto da mínima acima da média (z +0,56).
  - grupo 1 (185 passagens): fração sem pedal abaixo da média (z -0,46); retomada relativa abaixo da média (z -0,40).
  - grupo 2 (111 passagens): aceitação do acelerador abaixo da média (z -1,18); fração perto da mínima abaixo da média (z -1,03).
  - grupo 3 (145 passagens): do ápice ao pleno abaixo da média (z -0,40); aceitação do acelerador acima da média (z +0,28).
  - grupo 4 (120 passagens): retomada relativa acima da média (z +0,32); aceitação do acelerador acima da média (z +0,25).
  - grupo 5 (26 passagens): fração sem pedal acima da média (z +1,73); posição da mínima acima da média (z +1,33).

#### lenta, raio abaixo de 50 m

- **k-means, *k* = 2** (reprovado):
  - grupo 0 (1224 passagens): sobreposição freio e volante abaixo da média (z -0,62); retomada relativa abaixo da média (z -0,39).
  - grupo 1 (867 passagens): sobreposição freio e volante acima da média (z +0,81); fração sem pedal abaixo da média (z -0,58).
- **mistura (completa), *k* = 2** (reprovado):
  - grupo 0 (1127 passagens): do ápice ao pleno acima da média (z +0,30); fração sem pedal acima da média (z +0,19).
  - grupo 1 (964 passagens): fração sem pedal abaixo da média (z -0,52); do ápice ao pleno abaixo da média (z -0,33).
- **k-means, *k* = 3** (reprovado):
  - grupo 0 (1063 passagens): sobreposição freio e volante abaixo da média (z -0,49); retomada relativa abaixo da média (z -0,48).
  - grupo 1 (378 passagens): fração sem pedal acima da média (z +1,24); aceitação do acelerador abaixo da média (z -0,71).
  - grupo 2 (650 passagens): sobreposição freio e volante acima da média (z +1,02); fração sem pedal abaixo da média (z -0,66).
- **mistura (completa), *k* = 3** (reprovado):
  - grupo 0 (875 passagens): fração sem pedal abaixo da média (z -0,53); do ápice ao pleno abaixo da média (z -0,35).
  - grupo 1 (813 passagens): aceitação do acelerador abaixo da média (z -0,34); sobreposição freio e volante abaixo da média (z -0,27).
  - grupo 2 (403 passagens): do ápice ao pleno acima da média (z +1,00); retomada relativa acima da média (z +0,55).
- **k-means, *k* = 4** (reprovado):
  - grupo 0 (245 passagens): fração sem pedal acima da média (z +1,45); retomada relativa acima da média (z +0,95).
  - grupo 1 (406 passagens): sobreposição freio e volante acima da média (z +1,00); posição da mínima abaixo da média (z -0,86).
  - grupo 2 (969 passagens): fração sem pedal abaixo da média (z -0,52); do ápice ao pleno abaixo da média (z -0,44).
  - grupo 3 (471 passagens): sobreposição freio e volante abaixo da média (z -1,12); retomada relativa abaixo da média (z -0,70).
- **mistura (completa), *k* = 4** (reprovado):
  - grupo 0 (732 passagens): aceitação do acelerador abaixo da média (z -0,36); posição da mínima abaixo da média (z -0,18).
  - grupo 1 (686 passagens): fração sem pedal abaixo da média (z -0,48); do ápice ao pleno abaixo da média (z -0,40).
  - grupo 2 (364 passagens): fração sem pedal acima da média (z +0,71); sobreposição freio e volante abaixo da média (z -0,52).
  - grupo 3 (309 passagens): do ápice ao pleno acima da média (z +1,24); aceitação do acelerador acima da média (z +0,71).
- **k-means, *k* = 5** (reprovado):
  - grupo 0 (812 passagens): do ápice ao pleno abaixo da média (z -0,50); fração sem pedal abaixo da média (z -0,46).
  - grupo 1 (221 passagens): do ápice ao pleno acima da média (z +1,36); aceitação do acelerador acima da média (z +1,12).
  - grupo 2 (423 passagens): sobreposição freio e volante abaixo da média (z -1,15); retomada relativa abaixo da média (z -0,79).
  - grupo 3 (229 passagens): fração sem pedal acima da média (z +1,48); retomada relativa acima da média (z +0,91).
  - grupo 4 (406 passagens): sobreposição freio e volante acima da média (z +1,08); fração sem pedal abaixo da média (z -0,94).
- **mistura (completa), *k* = 5** (reprovado):
  - grupo 0 (339 passagens): do ápice ao pleno acima da média (z +1,11); aceitação do acelerador acima da média (z +0,69).
  - grupo 1 (167 passagens): mínima ÷ entrada acima da média (z +1,12); sobreposição freio e volante abaixo da média (z -0,81).
  - grupo 2 (137 passagens): fração sem pedal acima da média (z +1,03); posição da mínima acima da média (z +0,93).
  - grupo 3 (792 passagens): aceitação do acelerador abaixo da média (z -0,33); fração sem pedal abaixo da média (z -0,16).
  - grupo 4 (656 passagens): fração sem pedal abaixo da média (z -0,47); do ápice ao pleno abaixo da média (z -0,40).
- **k-means, *k* = 6** (reprovado):
  - grupo 0 (332 passagens): sobreposição freio e volante acima da média (z +1,34); fração sem pedal abaixo da média (z -0,83).
  - grupo 1 (318 passagens): sobreposição freio e volante abaixo da média (z -1,27); retomada relativa abaixo da média (z -0,95).
  - grupo 2 (763 passagens): do ápice ao pleno abaixo da média (z -0,47); fração sem pedal abaixo da média (z -0,42).
  - grupo 3 (210 passagens): fração sem pedal acima da média (z +1,56); retomada relativa acima da média (z +0,94).
  - grupo 4 (283 passagens): aceitação do acelerador abaixo da média (z -1,16); do ápice ao pleno acima da média (z +0,93).
  - grupo 5 (185 passagens): aceitação do acelerador acima da média (z +1,39); do ápice ao pleno acima da média (z +1,07).
- **mistura (completa), *k* = 6** (reprovado):
  - grupo 0 (301 passagens): do ápice ao pleno acima da média (z +1,07); aceitação do acelerador acima da média (z +0,74).
  - grupo 1 (192 passagens): mínima ÷ entrada acima da média (z +1,02); sobreposição freio e volante abaixo da média (z -0,76).
  - grupo 2 (445 passagens): fração sem pedal abaixo da média (z -0,44); do ápice ao pleno abaixo da média (z -0,42).
  - grupo 3 (248 passagens): fração sem pedal acima da média (z +0,66); aceitação do acelerador abaixo da média (z -0,55).
  - grupo 4 (175 passagens): retomada relativa acima da média (z +1,26); sobreposição freio e volante acima da média (z +0,57).
  - grupo 5 (730 passagens): fração sem pedal abaixo da média (z -0,49); retomada relativa abaixo da média (z -0,41).

#### média, raio de 50 a 150 m

- **k-means, *k* = 2** (reprovado):
  - grupo 0 (1890 passagens): do ápice ao pleno abaixo da média (z -0,47); fração sem pedal acima da média (z +0,21).
  - grupo 1 (1027 passagens): do ápice ao pleno acima da média (z +0,87); fração sem pedal abaixo da média (z -0,65).
- **mistura (completa), *k* = 2** (reprovado):
  - grupo 0 (2003 passagens): fração sem pedal abaixo da média (z -0,21); posição da mínima abaixo da média (z -0,17).
  - grupo 1 (914 passagens): mínima ÷ entrada acima da média (z +0,22); aceitação do acelerador acima da média (z +0,17).
- **k-means, *k* = 3** (reprovado):
  - grupo 0 (1801 passagens): do ápice ao pleno abaixo da média (z -0,48); fração sem pedal acima da média (z +0,25).
  - grupo 1 (1085 passagens): do ápice ao pleno acima da média (z +0,72); fração sem pedal abaixo da média (z -0,67).
  - grupo 2 (31 passagens): retomada relativa acima da média (z +6,04); aceitação do acelerador abaixo da média (z -3,60).
- **mistura (completa), *k* = 3** (reprovado):
  - grupo 0 (901 passagens): mínima ÷ entrada acima da média (z +0,23); aceitação do acelerador acima da média (z +0,17).
  - grupo 1 (777 passagens): do ápice ao pleno acima da média (z +0,47); aceitação do acelerador abaixo da média (z -0,16).
  - grupo 2 (1239 passagens): fração sem pedal abaixo da média (z -0,33); fração perto da mínima acima da média (z +0,28).
- **k-means, *k* = 4** (reprovado):
  - grupo 0 (1702 passagens): do ápice ao pleno abaixo da média (z -0,50); fração sem pedal acima da média (z +0,28).
  - grupo 1 (484 passagens): do ápice ao pleno acima da média (z +1,33); posição da mínima abaixo da média (z -0,61).
  - grupo 2 (31 passagens): retomada relativa acima da média (z +6,04); aceitação do acelerador abaixo da média (z -3,60).
  - grupo 3 (700 passagens): fração perto da mínima acima da média (z +1,03); fração sem pedal abaixo da média (z -1,00).
- **mistura (completa), *k* = 4** (reprovado):
  - grupo 0 (952 passagens): do ápice ao pleno acima da média (z +0,38); aceitação do acelerador abaixo da média (z -0,20).
  - grupo 1 (900 passagens): mínima ÷ entrada acima da média (z +0,22); aceitação do acelerador acima da média (z +0,17).
  - grupo 2 (1063 passagens): fração perto da mínima acima da média (z +0,25); fração sem pedal abaixo da média (z -0,24).
  - grupo 3 (2 passagens): mínima ÷ entrada acima da média (z +18,18); fração sem pedal abaixo da média (z -0,70).
- **k-means, *k* = 5** (reprovado):
  - grupo 0 (1636 passagens): do ápice ao pleno abaixo da média (z -0,50); mínima ÷ entrada acima da média (z +0,15).
  - grupo 1 (469 passagens): do ápice ao pleno acima da média (z +1,36); posição da mínima abaixo da média (z -0,72).
  - grupo 2 (180 passagens): fração sem pedal acima da média (z +1,36); posição da mínima acima da média (z +1,35).
  - grupo 3 (601 passagens): fração perto da mínima acima da média (z +1,12); fração sem pedal abaixo da média (z -1,07).
  - grupo 4 (31 passagens): retomada relativa acima da média (z +6,04); aceitação do acelerador abaixo da média (z -3,60).
- **mistura (completa), *k* = 5** (reprovado):
  - grupo 0 (858 passagens): posição da mínima abaixo da média (z -0,24); do ápice ao pleno abaixo da média (z -0,23).
  - grupo 1 (498 passagens): aceitação do acelerador acima da média (z +0,28); fração sem pedal acima da média (z +0,16).
  - grupo 2 (153 passagens): posição da mínima acima da média (z +1,27); fração perto da mínima abaixo da média (z -0,94).
  - grupo 3 (569 passagens): do ápice ao pleno abaixo da média (z -0,29); mínima ÷ entrada acima da média (z +0,23).
  - grupo 4 (839 passagens): fração sem pedal abaixo da média (z -0,50); posição da mínima abaixo da média (z -0,35).
- **k-means, *k* = 6** (reprovado):
  - grupo 0 (160 passagens): retomada relativa abaixo da média (z -1,68); do ápice ao pleno abaixo da média (z -1,42).
  - grupo 1 (596 passagens): fração perto da mínima acima da média (z +1,11); fração sem pedal abaixo da média (z -1,09).
  - grupo 2 (1540 passagens): do ápice ao pleno abaixo da média (z -0,39); posição da mínima abaixo da média (z -0,16).
  - grupo 3 (160 passagens): fração sem pedal acima da média (z +1,54); posição da mínima acima da média (z +1,27).
  - grupo 4 (31 passagens): retomada relativa acima da média (z +6,04); aceitação do acelerador abaixo da média (z -3,60).
  - grupo 5 (430 passagens): do ápice ao pleno acima da média (z +1,40); posição da mínima abaixo da média (z -0,68).
- **mistura (completa), *k* = 6** (reprovado):
  - grupo 0 (443 passagens): aceitação do acelerador acima da média (z +0,27); fração sem pedal acima da média (z +0,16).
  - grupo 1 (553 passagens): do ápice ao pleno abaixo da média (z -0,33); mínima ÷ entrada acima da média (z +0,23).
  - grupo 2 (867 passagens): posição da mínima abaixo da média (z -0,25); do ápice ao pleno abaixo da média (z -0,24).
  - grupo 3 (599 passagens): fração sem pedal abaixo da média (z -0,46); fração perto da mínima acima da média (z +0,44).
  - grupo 4 (313 passagens): posição da mínima abaixo da média (z -0,98); do ápice ao pleno acima da média (z +0,89).
  - grupo 5 (142 passagens): posição da mínima acima da média (z +0,93); fração perto da mínima abaixo da média (z -0,84).

#### média, raio acima de 150 m

- **k-means, *k* = 2** (reprovado):
  - grupo 0 (86 passagens): posição da mínima abaixo da média (z -0,14); mínima ÷ entrada acima da média (z +0,14).
  - grupo 1 (2 passagens): posição da mínima acima da média (z +6,28); mínima ÷ entrada abaixo da média (z -6,06).
- **mistura (diagonal), *k* = 2** (reprovado):
  - grupo 0 (78 passagens): mínima ÷ entrada acima da média (z +0,20); posição da mínima abaixo da média (z -0,19).
  - grupo 1 (10 passagens): mínima ÷ entrada abaixo da média (z -1,64); posição da mínima acima da média (z +1,50).
- **k-means, *k* = 3** (reprovado):
  - grupo 0 (12 passagens): retomada relativa abaixo da média (z -2,29); do ápice ao pleno abaixo da média (z -1,24).
  - grupo 1 (74 passagens): retomada relativa acima da média (z +0,37); do ápice ao pleno acima da média (z +0,15).
  - grupo 2 (2 passagens): posição da mínima acima da média (z +6,28); mínima ÷ entrada abaixo da média (z -6,06).
- **mistura (completa), *k* = 3** (reprovado):
  - grupo 0 (13 passagens): do ápice ao pleno acima da média (z +0,60); retomada relativa acima da média (z +0,41).
  - grupo 1 (72 passagens): mínima ÷ entrada acima da média (z +0,22); posição da mínima abaixo da média (z -0,19).
  - grupo 2 (3 passagens): fração sem pedal acima da média (z +4,92); posição da mínima acima da média (z +4,13).
- **k-means, *k* = 4** (reprovado):
  - grupo 0 (15 passagens): do ápice ao pleno acima da média (z +1,41); aceitação do acelerador acima da média (z +0,97).
  - grupo 1 (2 passagens): posição da mínima acima da média (z +6,28); mínima ÷ entrada abaixo da média (z -6,06).
  - grupo 2 (59 passagens): aceitação do acelerador abaixo da média (z -0,42); retomada relativa acima da média (z +0,28).
  - grupo 3 (12 passagens): retomada relativa abaixo da média (z -2,29); do ápice ao pleno abaixo da média (z -1,24).
- **mistura (diagonal), *k* = 4** (reprovado):
  - grupo 0 (77 passagens): mínima ÷ entrada acima da média (z +0,21); posição da mínima abaixo da média (z -0,19).
  - grupo 1 (8 passagens): mínima ÷ entrada abaixo da média (z -0,68); retomada relativa acima da média (z +0,39).
  - grupo 2 (2 passagens): posição da mínima acima da média (z +6,28); mínima ÷ entrada abaixo da média (z -6,06).
  - grupo 3 (1 passagens): fração sem pedal acima da média (z +7,91); fração perto da mínima abaixo da média (z -1,58).
- **k-means, *k* = 5** (reprovado):
  - grupo 0 (15 passagens): do ápice ao pleno acima da média (z +1,44); aceitação do acelerador acima da média (z +0,87).
  - grupo 1 (2 passagens): posição da mínima acima da média (z +6,28); mínima ÷ entrada abaixo da média (z -6,06).
  - grupo 2 (12 passagens): retomada relativa abaixo da média (z -2,29); do ápice ao pleno abaixo da média (z -1,24).
  - grupo 3 (58 passagens): aceitação do acelerador abaixo da média (z -0,43); fração perto da mínima acima da média (z +0,28).
  - grupo 4 (1 passagens): fração sem pedal acima da média (z +7,91); fração perto da mínima abaixo da média (z -1,58).
- **mistura (completa), *k* = 5** (reprovado):
  - grupo 0 (24 passagens): fração perto da mínima abaixo da média (z -0,52); retomada relativa acima da média (z +0,38).
  - grupo 1 (2 passagens): posição da mínima acima da média (z +6,28); mínima ÷ entrada abaixo da média (z -6,06).
  - grupo 2 (4 passagens): fração sem pedal acima da média (z +1,85); aceitação do acelerador acima da média (z +1,24).
  - grupo 3 (14 passagens): retomada relativa abaixo da média (z -1,85); aceitação do acelerador acima da média (z +0,96).
  - grupo 4 (44 passagens): fração perto da mínima acima da média (z +0,58); aceitação do acelerador abaixo da média (z -0,45).
- **k-means, *k* = 6** (reprovado):
  - grupo 0 (52 passagens): fração perto da mínima acima da média (z +0,50); aceitação do acelerador abaixo da média (z -0,41).
  - grupo 1 (12 passagens): retomada relativa abaixo da média (z -2,29); do ápice ao pleno abaixo da média (z -1,24).
  - grupo 2 (1 passagens): fração sem pedal acima da média (z +7,91); fração perto da mínima abaixo da média (z -1,58).
  - grupo 3 (2 passagens): posição da mínima acima da média (z +6,28); mínima ÷ entrada abaixo da média (z -6,06).
  - grupo 4 (9 passagens): fração perto da mínima abaixo da média (z -1,36); aceitação do acelerador abaixo da média (z -0,59).
  - grupo 5 (12 passagens): do ápice ao pleno acima da média (z +1,54); aceitação do acelerador acima da média (z +1,22).
- **mistura (diagonal), *k* = 6** (reprovado):
  - grupo 0 (44 passagens): aceitação do acelerador abaixo da média (z -0,48); fração perto da mínima acima da média (z +0,41).
  - grupo 1 (2 passagens): fração perto da mínima acima da média (z +1,77); posição da mínima acima da média (z +1,27).
  - grupo 2 (2 passagens): posição da mínima acima da média (z +6,28); mínima ÷ entrada abaixo da média (z -6,06).
  - grupo 3 (1 passagens): fração sem pedal acima da média (z +7,91); fração perto da mínima abaixo da média (z -1,58).
  - grupo 4 (35 passagens): retomada relativa abaixo da média (z -0,52); aceitação do acelerador acima da média (z +0,52).
  - grupo 5 (4 passagens): do ápice ao pleno acima da média (z +1,34); aceitação do acelerador acima da média (z +1,20).

#### rápida, raio de 50 a 150 m

- **k-means, *k* = 2** (aceito):
  - grupo 0 (75 passagens): retomada relativa abaixo da média (z -2,15); do ápice ao pleno abaixo da média (z -1,98).
  - grupo 1 (423 passagens): retomada relativa acima da média (z +0,37); do ápice ao pleno acima da média (z +0,35).
- **mistura (completa), *k* = 2** (reprovado):
  - grupo 0 (292 passagens): mínima ÷ entrada acima da média (z +0,33); do ápice ao pleno abaixo da média (z -0,29).
  - grupo 1 (206 passagens): do ápice ao pleno acima da média (z +0,41); posição da mínima acima da média (z +0,36).
- **k-means, *k* = 3** (aceito):
  - grupo 0 (366 passagens): retomada relativa acima da média (z +0,42); do ápice ao pleno acima da média (z +0,36).
  - grupo 1 (75 passagens): retomada relativa abaixo da média (z -2,15); do ápice ao pleno abaixo da média (z -1,98).
  - grupo 2 (57 passagens): posição da mínima acima da média (z +1,86); mínima ÷ entrada abaixo da média (z -1,81).
- **mistura (completa), *k* = 3** (reprovado):
  - grupo 0 (93 passagens): aceitação do acelerador acima da média (z +0,46); do ápice ao pleno acima da média (z +0,43).
  - grupo 1 (283 passagens): mínima ÷ entrada acima da média (z +0,33); do ápice ao pleno abaixo da média (z -0,33).
  - grupo 2 (122 passagens): mínima ÷ entrada abaixo da média (z -0,66); do ápice ao pleno acima da média (z +0,43).
- **k-means, *k* = 4** (aceito):
  - grupo 0 (297 passagens): fração perto da mínima acima da média (z +0,50); aceitação do acelerador abaixo da média (z -0,49).
  - grupo 1 (67 passagens): retomada relativa abaixo da média (z -2,29); do ápice ao pleno abaixo da média (z -2,14).
  - grupo 2 (52 passagens): posição da mínima acima da média (z +2,05); mínima ÷ entrada abaixo da média (z -1,74).
  - grupo 3 (82 passagens): fração perto da mínima abaixo da média (z -1,14); aceitação do acelerador acima da média (z +0,91).
- **mistura (completa), *k* = 4** (reprovado):
  - grupo 0 (61 passagens): fração perto da mínima acima da média (z +0,75); fração sem pedal abaixo da média (z -0,56).
  - grupo 1 (253 passagens): do ápice ao pleno abaixo da média (z -0,38); mínima ÷ entrada acima da média (z +0,32).
  - grupo 2 (90 passagens): posição da mínima acima da média (z +1,38); mínima ÷ entrada abaixo da média (z -1,19).
  - grupo 3 (94 passagens): aceitação do acelerador acima da média (z +0,77); do ápice ao pleno acima da média (z +0,53).
- **k-means, *k* = 5** (aceito):
  - grupo 0 (48 passagens): posição da mínima acima da média (z +2,20); mínima ÷ entrada abaixo da média (z -1,63).
  - grupo 1 (50 passagens): fração sem pedal abaixo da média (z -2,09); fração perto da mínima acima da média (z +0,78).
  - grupo 2 (267 passagens): aceitação do acelerador abaixo da média (z -0,47); retomada relativa acima da média (z +0,40).
  - grupo 3 (61 passagens): retomada relativa abaixo da média (z -2,41); do ápice ao pleno abaixo da média (z -2,25).
  - grupo 4 (72 passagens): aceitação do acelerador acima da média (z +1,24); fração perto da mínima abaixo da média (z -1,11).
- **mistura (completa), *k* = 5** (reprovado):
  - grupo 0 (51 passagens): fração sem pedal abaixo da média (z -2,06); fração perto da mínima acima da média (z +0,76).
  - grupo 1 (253 passagens): do ápice ao pleno abaixo da média (z -0,38); mínima ÷ entrada acima da média (z +0,32).
  - grupo 2 (28 passagens): fração perto da mínima acima da média (z +0,99); posição da mínima abaixo da média (z -0,82).
  - grupo 3 (97 passagens): aceitação do acelerador acima da média (z +0,77); fração perto da mínima abaixo da média (z -0,53).
  - grupo 4 (69 passagens): fração sem pedal acima da média (z +1,22); mínima ÷ entrada abaixo da média (z -1,08).
- **k-means, *k* = 6** (aceito):
  - grupo 0 (36 passagens): posição da mínima acima da média (z +2,39); aceitação do acelerador acima da média (z +0,55).
  - grupo 1 (51 passagens): fração sem pedal abaixo da média (z -2,06); fração perto da mínima acima da média (z +0,78).
  - grupo 2 (60 passagens): retomada relativa abaixo da média (z -2,43); do ápice ao pleno abaixo da média (z -2,26).
  - grupo 3 (252 passagens): aceitação do acelerador abaixo da média (z -0,52); retomada relativa acima da média (z +0,42).
  - grupo 4 (72 passagens): aceitação do acelerador acima da média (z +1,24); fração perto da mínima abaixo da média (z -1,07).
  - grupo 5 (27 passagens): mínima ÷ entrada abaixo da média (z -2,66); fração sem pedal acima da média (z +1,89).
- **mistura (completa), *k* = 6** (reprovado):
  - grupo 0 (61 passagens): posição da mínima acima da média (z +0,47); aceitação do acelerador acima da média (z +0,44).
  - grupo 1 (59 passagens): aceitação do acelerador acima da média (z +1,01); fração perto da mínima abaixo da média (z -0,70).
  - grupo 2 (253 passagens): do ápice ao pleno abaixo da média (z -0,38); mínima ÷ entrada acima da média (z +0,32).
  - grupo 3 (15 passagens): retomada relativa acima da média (z +0,64); fração perto da mínima acima da média (z +0,57).
  - grupo 4 (60 passagens): mínima ÷ entrada abaixo da média (z -1,30); fração sem pedal acima da média (z +1,27).
  - grupo 5 (50 passagens): fração sem pedal abaixo da média (z -2,08); fração perto da mínima acima da média (z +0,75).
