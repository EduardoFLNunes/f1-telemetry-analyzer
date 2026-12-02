# Relatório do pedido 53: a biblioteca de estilos (a clusterização das passagens e o KNN)

- **Pedido:** `docs/prompts/2026-11-28_53_biblioteca-de-estilos.md`. Ele foi retomado depois da parada da Parte B com duas decisões do Eduardo:
  - 28/11, 22:23: "Nível pelo tempo, A_* um";
  - 28/11, à noite: "Seguir com o store atual", para a conferência C.3.
- **Situação:** **feito** (Partes 0 a G), **corrigido em 02/12**. A conferência C.3 de 28/11 estava errada: a diferença vinha do arredondamento das fases no `fases.json`, e não do store. As passagens do nosso lado e as Partes C a F foram refeitas com as fases exatas, com os mesmos vereditos. Este texto já traz os números corrigidos. A versão de 28/11 está no git (`ce0e3abb`), e a continuação de 02/12 (as Partes H e I) está no fim.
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
  - o commit final (Partes E, F e G, as figuras, os números e este relatório): o hash está no chat e em "O envio ao GitHub"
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
     - rápida, raio de 50 a 150 m: silhueta de 0,412, a C14.
   - **Nas curvas lentas de raio abaixo de 50 m e nas médias,** onde estão 13 das 14 curvas de Interlagos, **nenhum grupo de estilo foi aceito.** A silhueta fica abaixo de 0,25, ou os grupos são pequenos ou de um piloto só.
2. **Nenhum agrupamento coincidiu com o nível** (a maior informação mútua normalizada foi 0,19), e nenhum foi reprovado por sessão ou carro.
3. **A mistura gaussiana não passou em nenhum tipo:** a silhueta dela fica entre −0,10 e 0,50.
4. **O KNN, deixando um piloto de fora, foi aceito nos dois tipos com grupo:**

   | tipo | acurácia | classe mais frequente | intervalo de 90% |
   |---|---:|---:|---|
   | lenta, raio de 50 a 150 m | 0,898 | 0,673 | [0,846; 0,940] |
   | rápida, raio de 50 a 150 m | 0,958 | 0,733 | [0,931; 0,991] |

5. **Na C14:**
   - **eu:** 40% das minhas passagens ficam "não conclusivas", e as conclusivas vão 94% para o grupo principal;
   - **a IA do jogo:** as 14 passagens vão para o grupo da retomada antecipada, o de retomada e acelerador pleno muito antes da mínima. Esse grupo é 77% de passagens minhas;
   - **a volta do modelo** vai para o grupo principal.
6. **Nas outras curvas,** a minha posição e a da IA são dadas nas medidas contínuas, como o percentil por nível da base (seção "Parte E").
7. **Duas ressalvas mudam a leitura:**
   - o nível da base é inferido pelo tempo, e não confirmado pela base;
   - a conferência C.3, corrigida em 02/12, bate por inteiro: as 2.016 passagens e todas as medianas do `estilo.json`.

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
- **A conferência (corrigida em 02/12):**
  - **com as fases exatas** (`biblioteca.fases_exatas`: a, ápice e e do `detect_corners`, m1 e m2 do `fases.middle`, b e o trecho levados ao ponto da grade só quando estão a menos de 0,02 mm dele), as 2.016 passagens das 144 voltas do pedido 38 dão, no store atual, exatamente os valores de 25/10 nas três medidas em comum: a posição da mínima, a mínima ÷ a entrada e o tempo até o pico do freio;
  - **todas as medianas do `estilo.json` batem,** com o mesmo número de passagens.
- **O que estava errado em 28/11:**
  - o código lia as posições do `fases.json` com 5 casas;
  - os limites e o ápice das curvas caem sobre pontos da grade, e o `index_of` arredonda para baixo, então um valor arredondado um pouco abaixo deslocava a janela em um ponto (cerca de 12% das passagens, sobretudo nas C02, C07 e C09);
  - por isso, 6 das 15 medianas tinham dado diferença, e eu atribuí a diferença, por engano, à regravação do store em 15/11;
  - o store está igual byte a byte desde 15/11 (pedido 54), e a rodada refeita do pedido 42 (17/11) já reproduzia o pedido 38;
  - a sua decisão de 28/11, "seguir com o store atual", continua valendo: ela só não era necessária.

### A tabela de contagem

**Passagens por tipo de curva, no vetor (completas):**

| tipo de curva | base | minhas | IA do jogo | volta do modelo |
|---|---:|---:|---:|---:|
| lenta, raio de 50 a 150 m | 675 | 0 | 0 | 0 |
| lenta, raio abaixo de 50 m | 1.626 | 466 | 84 | 6 |
| média, raio de 50 a 150 m | 2.265 | 646 | 84 | 6 |
| média, raio abaixo de 50 m | 0 | 131 | 14 | 1 |
| média, raio acima de 150 m | 88 | 0 | 0 | 0 |
| rápida, raio de 50 a 150 m | 354 | 144 | 14 | 1 |
| **total** | **5.008** | **1.387** | **196** | **14** |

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

- **Passagens que formam grupos:** 2092, de 13 pilotos (466 minhas).
- **Medidas do vetor:** 1, 2, 3, 4, 5, 6, 9, 10.

| método | *k* | silhueta | BIC | passagens por grupo | pilotos por grupo | Jaccard por grupo | IMN nível | IMN carro | IMN sessão | veredito |
|---|---:|---:|---:|---|---|---|---:|---:|---:|---|
| k-means | 2 | 0,145 | — | 872 / 1220 | 13 / 13 | 0,80 / 0,83 | 0,01 | 0,02 | 0,01 | reprovado (silhueta) |
| mistura (completa) | 2 | 0,086 | 36033 | 1139 / 953 | 13 / 10 | 0,91 / 0,89 | 0,08 | 0,01 | 0,01 | reprovado (silhueta) |
| k-means | 3 | 0,157 | — | 636 / 385 / 1071 | 13 / 13 / 13 | 0,67 / 0,54 / 0,66 | 0,05 | 0,04 | 0,03 | reprovado (silhueta, estabilidade) |
| mistura (completa) | 3 | 0,071 | 35193 | 877 / 811 / 404 | 10 / 13 / 13 | 0,84 / 0,74 / 0,72 | 0,08 | 0,02 | 0,02 | reprovado (silhueta) |
| k-means | 4 | 0,168 | — | 407 / 971 / 469 / 245 | 13 / 13 / 13 / 13 | 0,70 / 0,80 / 0,74 / 0,71 | 0,05 | 0,02 | 0,03 | reprovado (silhueta) |
| mistura (completa) | 4 | 0,040 | 34655 | 319 / 739 / 879 / 155 | 13 / 10 / 13 / 12 | 0,73 / 0,79 / 0,66 / 0,45 | 0,10 | 0,02 | 0,03 | reprovado (silhueta, estabilidade) |
| k-means | 5 | 0,158 | — | 420 / 223 / 813 / 413 / 223 | 13 / 13 / 13 / 13 / 13 | 0,71 / 0,73 / 0,78 / 0,67 / 0,75 | 0,05 | 0,02 | 0,04 | reprovado (silhueta) |
| mistura (completa) | 5 | -0,001 | 34294 | 598 / 145 / 837 / 250 / 262 | 9 / 7 / 13 / 12 / 13 | 0,77 / 0,49 / 0,68 / 0,51 / 0,49 | 0,09 | 0,02 | 0,03 | reprovado (silhueta, estabilidade) |
| k-means | 6 | 0,147 | — | 771 / 319 / 214 / 286 / 318 / 184 | 12 / 12 / 13 / 13 / 13 / 10 | 0,75 / 0,65 / 0,76 / 0,60 / 0,69 / 0,70 | 0,05 | 0,02 | 0,06 | reprovado (silhueta) |
| mistura (completa) | 6 | 0,015 | 34244 | 153 / 622 / 124 / 154 / 233 / 806 | 13 / 9 / 9 / 8 / 13 / 13 | 0,63 / 0,76 / 0,44 / 0,54 / 0,46 / 0,62 | 0,09 | 0,02 | 0,05 | reprovado (silhueta, estabilidade) |

**A mistura gaussiana com as duas covariâncias** (a candidata em cada *k* é a de menor BIC):

| *k* | BIC completa | silhueta completa | BIC diagonal | silhueta diagonal |
|---:|---:|---:|---:|---:|
| 2 | 36033 | 0,086 | 40322 | 0,074 |
| 3 | 35193 | 0,071 | 39336 | 0,090 |
| 4 | 34655 | 0,040 | 38960 | 0,102 |
| 5 | 34294 | -0,001 | 38404 | -0,011 |
| 6 | 34244 | 0,015 | 38059 | -0,013 |

#### média, raio de 50 a 150 m

- **Passagens que formam grupos:** 2911, de 13 pilotos (646 minhas).
- **Medidas do vetor:** 1, 2, 3, 4, 5, 6, 10.

| método | *k* | silhueta | BIC | passagens por grupo | pilotos por grupo | Jaccard por grupo | IMN nível | IMN carro | IMN sessão | veredito |
|---|---:|---:|---:|---|---|---|---:|---:|---:|---|
| k-means | 2 | 0,219 | — | 1868 / 1043 | 13 / 13 | 0,89 / 0,81 | 0,04 | 0,00 | 0,01 | reprovado (silhueta) |
| mistura (completa) | 2 | 0,015 | 23355 | 913 / 1998 | 12 / 13 | 0,51 / 0,67 | 0,01 | 0,05 | 0,01 | reprovado (silhueta, estabilidade) |
| k-means | 3 | 0,212 | — | 1093 / 1787 / 31 | 13 / 13 / 1 | 0,81 / 0,91 / 1,00 | 0,04 | 0,00 | 0,02 | reprovado (silhueta, tamanho) |
| mistura (completa) | 3 | -0,024 | 18351 | 1119 / 871 / 921 | 12 / 13 / 12 | 0,76 / 0,73 / 0,74 | 0,06 | 0,04 | 0,02 | reprovado (silhueta) |
| k-means | 4 | 0,219 | — | 705 / 1690 / 485 / 31 | 12 / 13 / 13 / 1 | 0,70 / 0,85 / 0,74 / 1,00 | 0,06 | 0,00 | 0,03 | reprovado (silhueta, tamanho) |
| mistura (completa) | 4 | -0,032 | 17699 | 194 / 1039 / 918 / 760 | 13 / 12 / 12 / 13 | 0,20 / 0,71 / 0,77 / 0,55 | 0,06 | 0,03 | 0,02 | reprovado (silhueta, estabilidade) |
| k-means | 5 | 0,240 | — | 445 / 1549 / 31 / 631 / 255 | 13 / 12 / 1 / 12 / 12 | 0,81 / 0,86 / 1,00 / 0,74 / 0,68 | 0,08 | 0,00 | 0,03 | reprovado (silhueta, tamanho) |
| mistura (completa) | 5 | -0,042 | 14337 | 885 / 570 / 838 / 489 / 129 | 11 / 6 / 13 / 13 / 13 | 0,84 / 0,75 / 0,72 / 0,84 / 0,60 | 0,07 | 0,02 | 0,04 | reprovado (silhueta, estabilidade) |
| k-means | 6 | 0,257 | — | 610 / 223 / 1466 / 417 / 164 / 31 | 12 / 12 / 13 / 13 / 10 / 1 | 0,76 / 0,77 / 0,90 / 0,72 / 0,70 / 1,00 | 0,07 | 0,00 | 0,04 | reprovado (tamanho) |
| mistura (completa) | 6 | -0,045 | 14118 | 264 / 816 / 570 / 486 / 617 / 158 | 13 / 11 / 6 / 13 / 13 / 13 | 0,34 / 0,77 / 0,76 / 0,81 / 0,49 / 0,51 | 0,07 | 0,02 | 0,05 | reprovado (silhueta, estabilidade) |

**A mistura gaussiana com as duas covariâncias** (a candidata em cada *k* é a de menor BIC):

| *k* | BIC completa | silhueta completa | BIC diagonal | silhueta diagonal |
|---:|---:|---:|---:|---:|
| 2 | 23355 | 0,015 | 30355 | -0,001 |
| 3 | 18351 | -0,024 | 21301 | -0,019 |
| 4 | 17699 | -0,032 | 19897 | -0,039 |
| 5 | 14337 | -0,042 | 16955 | -0,041 |
| 6 | 14118 | -0,045 | 16378 | -0,042 |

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
| k-means | 2 | 0,367 | — | 74 / 424 | 3 / 13 | 0,75 / 0,92 | 0,02 | — | 0,04 | aceito |
| mistura (completa) | 2 | 0,120 | -927 | 293 / 205 | 10 / 13 | 0,81 / 0,78 | 0,02 | — | 0,07 | reprovado (silhueta) |
| k-means | 3 | 0,412 | — | 58 / 365 / 75 | 11 / 10 / 3 | 0,84 / 0,89 / 0,75 | 0,05 | — | 0,06 | aceito |
| mistura (completa) | 3 | 0,065 | -2072 | 93 / 283 / 122 | 11 / 9 / 12 | 0,44 / 0,90 / 0,62 | 0,04 | — | 0,08 | reprovado (silhueta, estabilidade) |
| k-means | 4 | 0,290 | — | 92 / 289 / 50 / 67 | 10 / 8 / 10 / 3 | 0,73 / 0,84 / 0,84 / 0,71 | 0,10 | — | 0,09 | aceito |
| mistura (completa) | 4 | 0,070 | -4376 | 94 / 61 / 90 / 253 | 10 / 5 / 12 / 6 | 0,76 / 0,70 / 0,66 / 0,91 | 0,10 | — | 0,08 | reprovado (silhueta) |
| k-means | 5 | 0,335 | — | 63 / 263 / 48 / 75 / 49 | 3 / 8 / 10 / 11 / 5 | 0,73 / 0,91 / 0,72 / 0,80 / 0,84 | 0,11 | — | 0,08 | aceito |
| mistura (completa) | 5 | 0,044 | -4355 | 253 / 27 / 98 / 69 / 51 | 6 / 4 / 12 / 10 / 6 | 0,87 / 0,38 / 0,60 / 0,65 / 0,74 | 0,08 | — | 0,08 | reprovado (silhueta, estabilidade) |
| k-means | 6 | 0,350 | — | 50 / 73 / 38 / 66 / 246 / 25 | 5 / 10 / 8 / 3 / 8 / 8 | 0,90 / 0,83 / 0,79 / 0,72 / 0,85 / 0,70 | 0,12 | — | 0,08 | aceito |
| mistura (completa) | 6 | 0,042 | -5484 | 61 / 57 / 41 / 47 / 253 / 39 | 6 / 10 / 5 / 11 / 6 / 3 | 0,46 / 0,63 / 0,69 / 0,58 / 0,79 / 0,51 | 0,11 | — | 0,08 | reprovado (silhueta, estabilidade) |

**A mistura gaussiana com as duas covariâncias** (a candidata em cada *k* é a de menor BIC):

| *k* | BIC completa | silhueta completa | BIC diagonal | silhueta diagonal |
|---:|---:|---:|---:|---:|
| 2 | -927 | 0,120 | 186 | 0,118 |
| 3 | -2072 | 0,065 | -415 | 0,051 |
| 4 | -4376 | 0,070 | -1238 | 0,058 |
| 5 | -4355 | 0,044 | -1657 | 0,003 |
| 6 | -5484 | 0,042 | -1658 | 0,004 |

### O que significam os grupos aceitos

**Lenta, raio de 50 a 150 m** (*k-means*, *k* = 3, silhueta 0,264, fraca; só a base):

- **grupo 0** (454 passagens, 11 pilotos): a passagem típica, perto da média em tudo, com mais tempo perto da mínima (z +0,26) e menos tempo sem pedal (z −0,23);
- **grupo 1** (103 passagens, 11 pilotos): a mínima tarde na curva (z +1,28) e a retomada do acelerador cedo em relação à mínima (z −1,17), uma curva em V com a mínima no fim;
- **grupo 2** (118 passagens, 10 pilotos): a retomada e o acelerador pleno tarde (z +1,19 e +1,20), uma saída paciente.

**Rápida, raio de 50 a 150 m** (*k-means*, *k* = 3, silhueta 0,412, fraca; a C14 e as curvas rápidas do F317). A numeração dos grupos mudou na correção de 02/12; os nomes abaixo seguem o conteúdo:

- **grupo 1, o principal** (365 passagens, 10 pilotos, 84 minhas): a retomada e o pleno um pouco depois da média (z +0,42 e +0,37);
- **grupo 2, o da retomada antecipada** (75 passagens, 3 pilotos, **58 minhas**): a retomada e o pleno muito antes da mínima (z −2,15 e −1,98). É a passagem de pé quase embaixo;
- **grupo 0, o da mínima tarde** (58 passagens, 11 pilotos, 2 minhas): a mínima tarde (z +1,85) e uma queda maior de velocidade (a mínima ÷ a entrada com z −1,79). É a passagem com frenagem ou alívio forte.

**Nenhum agrupamento foi "nível de desempenho"** (a maior IMN com o nível foi 0,19), e nenhum foi reprovado por sessão ou por carro (a maior IMN foi 0,15).

**Uma limitação vista depois dos números, sem mudar regra:**

- o grupo da retomada antecipada, na C14, tem 77% de passagens minhas;
- o critério de carro só olha as passagens da base, e a base, nesse tipo, só tem o F317;
- a IMN entre o grupo e o lado (o nosso contra a base) é 0,158, abaixo de 0,50. Mesmo assim, o grupo pode refletir o carro e o simulador, e não só o estilo.

## Parte E: a biblioteca e o KNN

### O KNN

| tipo | agrupamento | *k* final | acurácia (deixando um piloto de fora) | classe mais frequente | intervalo de 90% | veredito |
|---|---|---:|---:|---:|---|---|
| lenta, raio de 50 a 150 m | *k-means*, *k* = 3 | 5 | 0,898 | 0,673 | [0,846; 0,940] | aceito |
| rápida, raio de 50 a 150 m | *k-means*, *k* = 3 | 3 | 0,958 | 0,733 | [0,931; 0,991] | aceito |

**A matriz de confusão (linhas: o grupo; colunas: o previsto):**

| lenta, raio de 50 a 150 m | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 445 | 3 | 6 |
| 1 | 24 | 77 | 2 |
| 2 | 32 | 2 | 84 |

| rápida, raio de 50 a 150 m | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 53 | 5 | 0 |
| 1 | 4 | 360 | 1 |
| 2 | 1 | 10 | 64 |

- **O *k* escolhido em cada rodada** está em `numeros.json`: entre 3 e 7 na lenta, e sempre 3 na rápida.
- **O limiar de "não conclusiva"** (o percentil 95 da distância média aos *k* vizinhos dentro da biblioteca) é 2,717 na lenta e 1,668 na rápida.

### O meu perfil (só a C14)

| | passagens | não conclusivas | principal | retomada antecipada | mínima tarde |
|---|---:|---:|---:|---:|---:|
| todas as minhas, pelo KNN treinado sem mim | 144 | 57 (39,6%) | 94,3% | 5,7% | 0% |
| sessão 2026-10-11 (a única com 10 passagens conclusivas ou mais) | 11 | — | 90,9% | 9,1% | 0% |
| para comparar: o agrupamento (com a minha participação) | 144 | — | 84 | 58 | 2 |

- **A estabilidade entre sessões não pode ser medida:** só uma sessão tem 10 passagens conclusivas ou mais. O valor calculado, 0,967, vem de uma sessão só.
- **As minhas passagens do grupo da retomada antecipada ficam quase todas "não conclusivas" para o KNN treinado sem mim,** porque, sem elas, esse grupo tem 17 passagens de 2 pilotos. É mais um sinal de que esse grupo é do nosso lado.

### A IA do jogo e a volta do modelo (marca: pedais do controlador da IA, ADR 0032, item 5; só posicionadas)

| | passagens | não conclusivas | principal | retomada antecipada | mínima tarde |
|---|---:|---:|---:|---:|---:|
| IA do jogo (C14) | 14 | 0 | 0% | 100% | 0% |
| volta do modelo (C14) | 1 | 0 | 100% | 0% | 0% |

### As posições contínuas nas curvas sem grupo aceito (item 10, informativo)

- **O que a tabela mostra:** a mediana do escore-z e o percentil dessa mediana entre as passagens de cada nível da base. Os níveis são P (profissional), E (especialista), C (casual) e I (iniciante).
- **Por que é informativa:** o ADR manda dar as posições contínuas quando nenhum grupo é aceito. Como houve grupo em dois tipos, elas ficam como informação nos tipos sem grupo onde eu apareço. Os números por sessão estão em `numeros.json` (`parte_e.percentis_informativos`).

**Lenta, raio abaixo de 50 m** (C01, C02, C07, C08, C10 e C12):

| medida | eu: z | P | E | C | I | IA: z | P | E | C | I |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 posição da mínima | −0,13 | 22 | 42 | 37 | 6 | −0,23 | 14 | 35 | 35 | 6 |
| 2 mínima ÷ entrada | +0,17 | 95 | 84 | 80 | 85 | −0,31 | 20 | 28 | 55 | 67 |
| 3 perto da mínima | +0,13 | 68 | 53 | 53 | 70 | +0,47 | 89 | 77 | 75 | 85 |
| 4 retomada | +0,64 | 92 | 93 | 88 | 70 | +0,59 | 91 | 92 | 88 | 70 |
| 5 do ápice ao pleno | +0,01 | 96 | 66 | 57 | 55 | −0,48 | 54 | 31 | 28 | 27 |
| 6 aceitação do acelerador | +0,02 | 25 | 42 | 68 | 94 | +0,61 | 72 | 71 | 83 | 97 |
| 9 sobreposição freio e volante | −0,53 | 13 | 27 | 41 | 49 | +0,27 | 55 | 64 | 70 | 82 |
| 10 sem pedal | +0,54 | 92 | 93 | 80 | 39 | −0,35 | 40 | 61 | 51 | 6 |

**Média, raio de 50 a 150 m** (C03, C05, C06, C09, C11 e C13):

| medida | eu: z | P | E | C | I | IA: z | P | E | C | I |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 posição da mínima | −0,14 | 54 | 57 | 61 | 52 | −0,14 | 54 | 57 | 61 | 52 |
| 2 mínima ÷ entrada | +0,23 | 55 | 58 | 72 | 70 | +0,23 | 55 | 58 | 72 | 70 |
| 3 perto da mínima | −0,09 | 38 | 33 | 56 | 46 | −0,10 | 37 | 33 | 56 | 46 |
| 4 retomada | +0,10 | 30 | 50 | 49 | 43 | −0,07 | 18 | 37 | 39 | 28 |
| 5 do ápice ao pleno | −0,49 | 30 | 18 | 15 | 4 | −0,69 | 7 | 8 | 12 | 2 |
| 6 aceitação do acelerador | −0,08 | 35 | 43 | 52 | 63 | +0,05 | 51 | 52 | 57 | 69 |
| 10 sem pedal | +0,15 | 50 | 69 | 70 | 44 | +0,15 | 50 | 69 | 70 | 44 |

- **A leitura nas lentas fechadas:** eu tiro mais velocidade relativa da entrada (a mínima ÷ a entrada no percentil 80 a 95), retomo o acelerador mais tarde em relação à mínima (percentil 70 a 93), fico mais tempo sem pedal (percentil 80 a 93, menos contra os iniciantes) e sobreponho menos o freio e o volante (percentil 13 a 48).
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
- **A consistência** (o desvio de cada medida entre as passagens do piloto na mesma curva) está em `numeros.json` (`parte_e.a_parte`). A IA é de 5 a 10 vezes mais consistente que eu em todas as medidas.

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

- **Em 28/11:** a suíte do backend deu **1.024 passed, 41 skipped, 4 errors, nenhuma falha,** em 8 min 36 s (`pytest.txt`). Os 4 erros são os de `tests/test_ml_service.py`, que procuram a geometria em `data/cache/tracks/` da própria pasta, e a pasta do 53 não tem `data/cache`.
- **A primeira rodada achou uma falha real,** corrigida em 28/11: o teste de guarda do ADR 0029 acusou que `biblioteca.py` pedia as sessões da cópia da pista; agora ele usa `ml.pista_teste.etapas.sessoes_da_copia()`.
- **Os testes novos (10):** `tests/test_base_externa.py` (3) e `tests/test_biblioteca_estilos.py` (7).
- **Em 02/12:** a suíte em `develop` depois do merge, e a da Parte I, estão na seção "Continuação de 02/12".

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
6. **A conferência C.3 com o pedido 38:** em 28/11 não bateu, e eu atribuí a diferença ao store. Em 02/12, a causa real apareceu (as fases arredondadas do `fases.json`), e a C.3 passou a bater por inteiro.
7. **O ADR 0033** ainda não está em `develop`, e o índice dos ADRs vai precisar de ajuste à mão no merge.

## Itens para o backlog (não editei o `docs/backlog.md`)

1. **Pedir aos autores do Assetto Corsa Gym** o mapa de cada código para o nível e a confirmação dos `A_*`. Com a resposta, refazer a Parte D com o nível verdadeiro.
2. **Gravar eu e a IA no Dallara F317, numa pista da base** (lista viva, F2 e F3). É o caminho para separar o estilo do carro e do simulador, que o grupo da retomada antecipada da C14 sugere.
3. **Conferir a contagem das voltas** contra a Tabela 1 do artigo (749/761 contra 927).
4. **(Corrigido em 02/12.)** O item de 28/11 dizia que as grades do store v2 tinham mudado em 15/11. Estava errado: a causa era o `fases.json` arredondado, lido pelo código do 53. O item no `docs/backlog.md` foi reescrito com a correção.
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
  - grupo 0 (872 passagens): sobreposição freio e volante acima da média (z +0,81); fração sem pedal abaixo da média (z -0,59).
  - grupo 1 (1220 passagens): sobreposição freio e volante abaixo da média (z -0,61); retomada relativa abaixo da média (z -0,38).
- **mistura (completa), *k* = 2** (reprovado):
  - grupo 0 (1139 passagens): do ápice ao pleno acima da média (z +0,30); fração sem pedal acima da média (z +0,19).
  - grupo 1 (953 passagens): fração sem pedal abaixo da média (z -0,52); do ápice ao pleno abaixo da média (z -0,33).
- **k-means, *k* = 3** (reprovado):
  - grupo 0 (636 passagens): sobreposição freio e volante acima da média (z +1,02); fração sem pedal abaixo da média (z -0,69).
  - grupo 1 (385 passagens): fração sem pedal acima da média (z +1,22); aceitação do acelerador abaixo da média (z -0,74).
  - grupo 2 (1071 passagens): retomada relativa abaixo da média (z -0,48); sobreposição freio e volante abaixo da média (z -0,48).
- **mistura (completa), *k* = 3** (reprovado):
  - grupo 0 (877 passagens): fração sem pedal abaixo da média (z -0,53); do ápice ao pleno abaixo da média (z -0,35).
  - grupo 1 (811 passagens): aceitação do acelerador abaixo da média (z -0,35); sobreposição freio e volante abaixo da média (z -0,27).
  - grupo 2 (404 passagens): do ápice ao pleno acima da média (z +0,99); retomada relativa acima da média (z +0,56).
- **k-means, *k* = 4** (reprovado):
  - grupo 0 (407 passagens): sobreposição freio e volante acima da média (z +1,00); posição da mínima abaixo da média (z -0,87).
  - grupo 1 (971 passagens): fração sem pedal abaixo da média (z -0,52); do ápice ao pleno abaixo da média (z -0,44).
  - grupo 2 (469 passagens): sobreposição freio e volante abaixo da média (z -1,12); retomada relativa abaixo da média (z -0,70).
  - grupo 3 (245 passagens): fração sem pedal acima da média (z +1,46); retomada relativa acima da média (z +0,95).
- **mistura (completa), *k* = 4** (reprovado):
  - grupo 0 (319 passagens): do ápice ao pleno acima da média (z +1,23); aceitação do acelerador acima da média (z +0,68).
  - grupo 1 (739 passagens): fração sem pedal abaixo da média (z -0,52); do ápice ao pleno abaixo da média (z -0,38).
  - grupo 2 (879 passagens): aceitação do acelerador abaixo da média (z -0,30); sobreposição freio e volante abaixo da média (z -0,19).
  - grupo 3 (155 passagens): fração sem pedal acima da média (z +1,17); posição da mínima acima da média (z +0,93).
- **k-means, *k* = 5** (reprovado):
  - grupo 0 (420 passagens): sobreposição freio e volante abaixo da média (z -1,16); retomada relativa abaixo da média (z -0,78).
  - grupo 1 (223 passagens): do ápice ao pleno acima da média (z +1,37); aceitação do acelerador acima da média (z +1,12).
  - grupo 2 (813 passagens): do ápice ao pleno abaixo da média (z -0,50); fração sem pedal abaixo da média (z -0,45).
  - grupo 3 (413 passagens): sobreposição freio e volante acima da média (z +1,08); fração sem pedal abaixo da média (z -0,94).
  - grupo 4 (223 passagens): fração sem pedal acima da média (z +1,52); retomada relativa acima da média (z +0,92).
- **mistura (completa), *k* = 5** (reprovado):
  - grupo 0 (598 passagens): fração sem pedal abaixo da média (z -0,45); do ápice ao pleno abaixo da média (z -0,41).
  - grupo 1 (145 passagens): mínima ÷ entrada acima da média (z +1,33); retomada relativa abaixo da média (z -0,90).
  - grupo 2 (837 passagens): aceitação do acelerador abaixo da média (z -0,29); do ápice ao pleno abaixo da média (z -0,18).
  - grupo 3 (250 passagens): do ápice ao pleno acima da média (z +1,08); fração sem pedal abaixo da média (z -0,53).
  - grupo 4 (262 passagens): fração sem pedal acima da média (z +0,56); do ápice ao pleno acima da média (z +0,54).
- **k-means, *k* = 6** (reprovado):
  - grupo 0 (771 passagens): do ápice ao pleno abaixo da média (z -0,47); fração sem pedal abaixo da média (z -0,41).
  - grupo 1 (319 passagens): sobreposição freio e volante acima da média (z +1,37); fração sem pedal abaixo da média (z -0,86).
  - grupo 2 (214 passagens): fração sem pedal acima da média (z +1,54); retomada relativa acima da média (z +0,93).
  - grupo 3 (286 passagens): aceitação do acelerador abaixo da média (z -1,16); do ápice ao pleno acima da média (z +0,93).
  - grupo 4 (318 passagens): sobreposição freio e volante abaixo da média (z -1,28); retomada relativa abaixo da média (z -0,94).
  - grupo 5 (184 passagens): aceitação do acelerador acima da média (z +1,39); do ápice ao pleno acima da média (z +1,06).
- **mistura (completa), *k* = 6** (reprovado):
  - grupo 0 (153 passagens): posição da mínima acima da média (z +0,94); fração sem pedal acima da média (z +0,86).
  - grupo 1 (622 passagens): fração sem pedal abaixo da média (z -0,45); do ápice ao pleno abaixo da média (z -0,41).
  - grupo 2 (124 passagens): do ápice ao pleno acima da média (z +1,50); aceitação do acelerador acima da média (z +1,49).
  - grupo 3 (154 passagens): mínima ÷ entrada acima da média (z +1,18); sobreposição freio e volante abaixo da média (z -0,84).
  - grupo 4 (233 passagens): do ápice ao pleno acima da média (z +0,89); sobreposição freio e volante acima da média (z +0,65).
  - grupo 5 (806 passagens): aceitação do acelerador abaixo da média (z -0,29); do ápice ao pleno abaixo da média (z -0,18).

#### média, raio de 50 a 150 m

- **k-means, *k* = 2** (reprovado):
  - grupo 0 (1868 passagens): do ápice ao pleno abaixo da média (z -0,48); fração sem pedal acima da média (z +0,21).
  - grupo 1 (1043 passagens): do ápice ao pleno acima da média (z +0,85); fração sem pedal abaixo da média (z -0,64).
- **mistura (completa), *k* = 2** (reprovado):
  - grupo 0 (913 passagens): mínima ÷ entrada acima da média (z +0,23); aceitação do acelerador acima da média (z +0,17).
  - grupo 1 (1998 passagens): fração sem pedal abaixo da média (z -0,21); posição da mínima abaixo da média (z -0,18).
- **k-means, *k* = 3** (reprovado):
  - grupo 0 (1093 passagens): do ápice ao pleno acima da média (z +0,71); fração sem pedal abaixo da média (z -0,67).
  - grupo 1 (1787 passagens): do ápice ao pleno abaixo da média (z -0,48); fração sem pedal acima da média (z +0,25).
  - grupo 2 (31 passagens): retomada relativa acima da média (z +5,99); aceitação do acelerador abaixo da média (z -3,59).
- **mistura (completa), *k* = 3** (reprovado):
  - grupo 0 (1119 passagens): fração perto da mínima acima da média (z +0,28); fração sem pedal abaixo da média (z -0,26).
  - grupo 1 (871 passagens): do ápice ao pleno acima da média (z +0,41); aceitação do acelerador abaixo da média (z -0,18).
  - grupo 2 (921 passagens): mínima ÷ entrada acima da média (z +0,24); do ápice ao pleno abaixo da média (z -0,17).
- **k-means, *k* = 4** (reprovado):
  - grupo 0 (705 passagens): fração perto da mínima acima da média (z +1,03); fração sem pedal abaixo da média (z -0,99).
  - grupo 1 (1690 passagens): do ápice ao pleno abaixo da média (z -0,50); fração sem pedal acima da média (z +0,28).
  - grupo 2 (485 passagens): do ápice ao pleno acima da média (z +1,33); posição da mínima abaixo da média (z -0,61).
  - grupo 3 (31 passagens): retomada relativa acima da média (z +5,99); aceitação do acelerador abaixo da média (z -3,59).
- **mistura (completa), *k* = 4** (reprovado):
  - grupo 0 (194 passagens): fração sem pedal abaixo da média (z -0,58); posição da mínima abaixo da média (z -0,54).
  - grupo 1 (1039 passagens): posição da mínima abaixo da média (z -0,25); fração sem pedal abaixo da média (z -0,25).
  - grupo 2 (918 passagens): mínima ÷ entrada acima da média (z +0,24); do ápice ao pleno abaixo da média (z -0,17).
  - grupo 3 (760 passagens): do ápice ao pleno acima da média (z +0,46); aceitação do acelerador abaixo da média (z -0,31).
- **k-means, *k* = 5** (reprovado):
  - grupo 0 (445 passagens): do ápice ao pleno acima da média (z +1,37); posição da mínima abaixo da média (z -0,70).
  - grupo 1 (1549 passagens): do ápice ao pleno abaixo da média (z -0,51); mínima ÷ entrada acima da média (z +0,17).
  - grupo 2 (31 passagens): retomada relativa acima da média (z +5,99); aceitação do acelerador abaixo da média (z -3,59).
  - grupo 3 (631 passagens): fração perto da mínima acima da média (z +1,09); fração sem pedal abaixo da média (z -1,05).
  - grupo 4 (255 passagens): aceitação do acelerador abaixo da média (z -1,23); fração sem pedal acima da média (z +1,02).
- **mistura (completa), *k* = 5** (reprovado):
  - grupo 0 (885 passagens): posição da mínima abaixo da média (z -0,24); do ápice ao pleno abaixo da média (z -0,23).
  - grupo 1 (570 passagens): do ápice ao pleno abaixo da média (z -0,28); mínima ÷ entrada acima da média (z +0,23).
  - grupo 2 (838 passagens): fração sem pedal abaixo da média (z -0,46); do ápice ao pleno acima da média (z +0,35).
  - grupo 3 (489 passagens): aceitação do acelerador acima da média (z +0,28); posição da mínima abaixo da média (z -0,16).
  - grupo 4 (129 passagens): posição da mínima acima da média (z +1,30); fração perto da mínima abaixo da média (z -0,99).
- **k-means, *k* = 6** (reprovado):
  - grupo 0 (610 passagens): fração perto da mínima acima da média (z +1,10); fração sem pedal abaixo da média (z -1,08).
  - grupo 1 (223 passagens): aceitação do acelerador abaixo da média (z -1,32); fração sem pedal acima da média (z +1,10).
  - grupo 2 (1466 passagens): do ápice ao pleno abaixo da média (z -0,40); posição da mínima abaixo da média (z -0,19).
  - grupo 3 (417 passagens): do ápice ao pleno acima da média (z +1,42); posição da mínima abaixo da média (z -0,68).
  - grupo 4 (164 passagens): retomada relativa abaixo da média (z -1,77); do ápice ao pleno abaixo da média (z -1,46).
  - grupo 5 (31 passagens): retomada relativa acima da média (z +5,99); aceitação do acelerador abaixo da média (z -3,59).
- **mistura (completa), *k* = 6** (reprovado):
  - grupo 0 (264 passagens): posição da mínima abaixo da média (z -0,92); do ápice ao pleno acima da média (z +0,85).
  - grupo 1 (816 passagens): posição da mínima abaixo da média (z -0,28); do ápice ao pleno abaixo da média (z -0,23).
  - grupo 2 (570 passagens): do ápice ao pleno abaixo da média (z -0,28); mínima ÷ entrada acima da média (z +0,23).
  - grupo 3 (486 passagens): aceitação do acelerador acima da média (z +0,28); posição da mínima abaixo da média (z -0,16).
  - grupo 4 (617 passagens): fração sem pedal abaixo da média (z -0,62); fração perto da mínima acima da média (z +0,56).
  - grupo 5 (158 passagens): posição da mínima acima da média (z +1,05); fração perto da mínima abaixo da média (z -0,86).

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
  - grupo 0 (74 passagens): retomada relativa abaixo da média (z -2,16); do ápice ao pleno abaixo da média (z -1,99).
  - grupo 1 (424 passagens): retomada relativa acima da média (z +0,37); do ápice ao pleno acima da média (z +0,35).
- **mistura (completa), *k* = 2** (reprovado):
  - grupo 0 (293 passagens): mínima ÷ entrada acima da média (z +0,33); do ápice ao pleno abaixo da média (z -0,28).
  - grupo 1 (205 passagens): do ápice ao pleno acima da média (z +0,41); posição da mínima acima da média (z +0,37).
- **k-means, *k* = 3** (aceito):
  - grupo 0 (58 passagens): posição da mínima acima da média (z +1,85); mínima ÷ entrada abaixo da média (z -1,79).
  - grupo 1 (365 passagens): retomada relativa acima da média (z +0,42); do ápice ao pleno acima da média (z +0,37).
  - grupo 2 (75 passagens): retomada relativa abaixo da média (z -2,15); do ápice ao pleno abaixo da média (z -1,98).
- **mistura (completa), *k* = 3** (reprovado):
  - grupo 0 (93 passagens): aceitação do acelerador acima da média (z +0,46); do ápice ao pleno acima da média (z +0,42).
  - grupo 1 (283 passagens): mínima ÷ entrada acima da média (z +0,33); do ápice ao pleno abaixo da média (z -0,32).
  - grupo 2 (122 passagens): mínima ÷ entrada abaixo da média (z -0,66); do ápice ao pleno acima da média (z +0,43).
- **k-means, *k* = 4** (aceito):
  - grupo 0 (92 passagens): fração perto da mínima abaixo da média (z -1,04); aceitação do acelerador acima da média (z +0,85).
  - grupo 1 (289 passagens): aceitação do acelerador abaixo da média (z -0,51); fração perto da mínima acima da média (z +0,51).
  - grupo 2 (50 passagens): posição da mínima acima da média (z +2,10); mínima ÷ entrada abaixo da média (z -1,74).
  - grupo 3 (67 passagens): retomada relativa abaixo da média (z -2,28); do ápice ao pleno abaixo da média (z -2,14).
- **mistura (completa), *k* = 4** (reprovado):
  - grupo 0 (94 passagens): aceitação do acelerador acima da média (z +0,77); do ápice ao pleno acima da média (z +0,52).
  - grupo 1 (61 passagens): fração perto da mínima acima da média (z +0,74); retomada relativa acima da média (z +0,56).
  - grupo 2 (90 passagens): posição da mínima acima da média (z +1,38); mínima ÷ entrada abaixo da média (z -1,20).
  - grupo 3 (253 passagens): do ápice ao pleno abaixo da média (z -0,38); mínima ÷ entrada acima da média (z +0,32).
- **k-means, *k* = 5** (aceito):
  - grupo 0 (63 passagens): retomada relativa abaixo da média (z -2,37); do ápice ao pleno abaixo da média (z -2,21).
  - grupo 1 (263 passagens): aceitação do acelerador abaixo da média (z -0,48); retomada relativa acima da média (z +0,41).
  - grupo 2 (48 passagens): posição da mínima acima da média (z +2,20); mínima ÷ entrada abaixo da média (z -1,63).
  - grupo 3 (75 passagens): fração perto da mínima abaixo da média (z -1,14); aceitação do acelerador acima da média (z +1,11).
  - grupo 4 (49 passagens): fração sem pedal abaixo da média (z -2,10); fração perto da mínima acima da média (z +0,76).
- **mistura (completa), *k* = 5** (reprovado):
  - grupo 0 (253 passagens): do ápice ao pleno abaixo da média (z -0,38); mínima ÷ entrada acima da média (z +0,32).
  - grupo 1 (27 passagens): fração perto da mínima acima da média (z +0,99); posição da mínima abaixo da média (z -0,74).
  - grupo 2 (98 passagens): posição da mínima acima da média (z +1,23); fração sem pedal acima da média (z +0,87).
  - grupo 3 (69 passagens): aceitação do acelerador acima da média (z +0,88); fração perto da mínima abaixo da média (z -0,83).
  - grupo 4 (51 passagens): fração sem pedal abaixo da média (z -2,06); fração perto da mínima acima da média (z +0,75).
- **k-means, *k* = 6** (aceito):
  - grupo 0 (50 passagens): fração sem pedal abaixo da média (z -2,07); fração perto da mínima acima da média (z +0,76).
  - grupo 1 (73 passagens): fração perto da mínima abaixo da média (z -1,15); aceitação do acelerador acima da média (z +1,10).
  - grupo 2 (38 passagens): posição da mínima acima da média (z +2,36); aceitação do acelerador acima da média (z +0,50).
  - grupo 3 (66 passagens): retomada relativa abaixo da média (z -2,30); do ápice ao pleno abaixo da média (z -2,15).
  - grupo 4 (246 passagens): aceitação do acelerador abaixo da média (z -0,52); retomada relativa acima da média (z +0,45).
  - grupo 5 (25 passagens): mínima ÷ entrada abaixo da média (z -2,80); fração sem pedal acima da média (z +1,80).
- **mistura (completa), *k* = 6** (reprovado):
  - grupo 0 (61 passagens): aceitação do acelerador acima da média (z +0,45); posição da mínima acima da média (z +0,41).
  - grupo 1 (57 passagens): aceitação do acelerador acima da média (z +1,01); fração perto da mínima abaixo da média (z -0,72).
  - grupo 2 (41 passagens): fração sem pedal abaixo da média (z -2,17); fração perto da mínima acima da média (z +0,76).
  - grupo 3 (47 passagens): mínima ÷ entrada abaixo da média (z -1,77); posição da mínima acima da média (z +1,53).
  - grupo 4 (253 passagens): do ápice ao pleno abaixo da média (z -0,38); mínima ÷ entrada acima da média (z +0,32).
  - grupo 5 (39 passagens): retomada relativa acima da média (z +0,63); fração perto da mínima acima da média (z +0,53).

## Continuação de 02/12: o envio, o merge em `develop` e a reconferência do Modelo 2

- **O pedido:** a seção "Continuação de 02/12" de `docs/prompts/2026-11-28_53_biblioteca-de-estilos.md` (o texto atualizado é o commit `0054de96`).
- **Situação:** **feito** (Partes H e I). Os envios foram recusados pelo controle de permissões e ficaram como comandos. A suíte da Parte I e o merge esperaram o `acs.exe` fechar (14:21) e foram feitos depois.
- **Branches:** `etapa/biblioteca-de-estilos` e `etapa/reconferencia-modelo2`, as duas na pasta do 53. A pasta principal (o 52) e as pastas -47 e -48 só foram lidas.
- **Commits e merges desta continuação:**
  - `0054de96` Pedido 53, continuacao de 02/12: o texto atualizado do pedido
  - `1ff51ffe` Pedido 53, Parte H: os 6 itens do relatorio no backlog
  - `09eb0a84` Merge do pedido 53: a biblioteca de estilos (a clusterização das passagens e o KNN) — em `develop`, `--no-ff`
  - `13acb456` Pedido 53, correcao de 02/12: as fases exatas do pedido 38; a C.3 passa a bater por inteiro; as Partes C a F refeitas; o ADR 0034, a lista viva, a secao 4 e o backlog corrigidos
  - `1702d90b` Merge do pedido 53 (correcao de 02/12): as fases exatas do pedido 38 e as Partes C a F refeitas — em `develop`, `--no-ff`
  - `30edc715` Pedido 53, Parte I: a emenda do ADR 0023 (a regra da reconferência), antes de qualquer conta
  - `769d9bbd` Pedido 53, Parte I: a reconferência do Modelo 2 no store atual, o anexo B, a nota na seção 5 e o `reconferencia.json`
  - `613dd0a6` Pedido 53, Parte I: a contagem exata do A12 na nota da seção 5
  - `16d8dbbd` Pedido 53, continuacao de 02/12: o relatorio (parcial, a espera do acs.exe)
  - `b73785cc` Pedido 53, Parte I: a suite do backend (1024 passed, 41 skipped, os 4 erros de ambiente)
  - `b2eccb53` Merge do pedido 53, Parte I: a reconferencia do Modelo 2 no store atual — em `develop`, `--no-ff`
  - o commit deste fechamento do relatório e o merge dele em `develop` (os hashes estão no chat)
- **Arquivos de handoff novos:**
  - `2026-11-28_53_biblioteca-de-estilos_reconferencia.json` (a Parte I: a origem, a conta nova, a comparação, o anexo A e o anexo B);
  - `2026-11-28_53_biblioteca-de-estilos_pytest_0212.txt` (a suíte da Parte I);
  - este relatório, com o corpo de 28/11 corrigido;
  - o `numeros.json` e as figuras, refeitos.

### Resumo da continuação

1. **O que achei antes de tudo:**
   - a conferência C.3 de 28/11 estava errada. O store v2 não mudou as passagens do pedido 38;
   - a diferença vinha do código do 53, que lia as posições das fases do `fases.json` com 5 casas. Um ponto da grade arredondado um pouco abaixo deslocava a janela da passagem em um ponto;
   - **com as fases exatas, as 2.016 passagens batem.** Corrigi o código, refiz as Partes C a F (os vereditos são os mesmos) e corrigi o ADR 0034, a lista viva, a seção 4 do Modelo 2, o item do backlog e o corpo deste relatório.
2. **Parte H:**
   - o backlog ganhou os 6 itens (`1ff51ffe`; o item do store foi reescrito na correção);
   - **o envio foi recusado pelo controle de permissões da sessão.** Os comandos estão abaixo;
   - o merge em `develop` foi feito sem conflito (`09eb0a84`, e depois `1702d90b` com a correção);
   - a suíte deu 1.024 passed, 41 skipped e os mesmos 4 erros de ambiente.
3. **Parte I:**
   - a rodada 1 do pedido 38 foi refeita no store atual, com o código de hoje, as mesmas 144 voltas e a ordem da origem;
   - **as 2.016 passagens e as 7 saídas são idênticas às de 25/10. Nenhum número do anexo A muda no texto da monografia.** No anexo B, nada muda.
4. **Duas observações para a monografia,** que não são mudanças do store:
   - **A5:** o "0,48 s" do piloto não sai de nenhuma agregação que encontrei (0,44 a 0,52). As passagens são as mesmas, então o número não mudou, mas a origem exata dele não foi encontrada;
   - **B2:** o "no máximo 2 ms" é o arredondamento de 2,57 ms (89,106 contra 89,104 s, na volta da IA de 22/10). Arredondado ao milissegundo, seriam 3 ms. O valor é o mesmo da origem.

### Parte H: o backlog, o envio e o merge

**H.1, o backlog:** os 6 itens do fim do relatório foram acrescentados a `docs/backlog.md`, no formato do arquivo e citando o pedido 53 (`1ff51ffe`). Na correção (`13acb456`):

- o item "as grades do store v2 mudaram em 15/11" foi reescrito como "corrigido em 02/12";
- o item do grupo da C14 passou a usar o nome do grupo, e não o número.

**H.2, o envio:**

- **As conferências antes do primeiro envio,** sobre todos os commits desde `8f18f830`:
  - nada acima de 50 MB, nada de `data/` (a base fica em `data/externo/`, no `.gitignore`), nenhuma gravação e nenhum `.ai`;
  - nenhum segredo: as palavras encontradas ("token", "senha") são texto de regras do pedido.
- **O envio (`git push -u origin etapa/biblioteca-de-estilos`) foi recusado pelo controle de permissões da sessão.** Pelo pedido, segui com o merge local, e todos os envios ficam como comandos para você.

**H.3, o merge em `develop`:**

- **`git worktree list`:** a `develop` não estava aberta em nenhuma pasta (principal: `etapa/engenheiro`; -47: `etapa/trava-do-store-v2`; -48: `etapa/modelo2-rodada-2`; -53: a do 53).
- **`git fetch origin`:** a `develop` local era igual à `origin/develop` (0 à frente e 0 atrás), **ainda em `8f18f830`**, sem nada novo.
- **O merge:** `git merge --no-ff etapa/biblioteca-de-estilos`, sem conflito: `09eb0a84` "Merge do pedido 53: a biblioteca de estilos (a clusterização das passagens e o KNN)".
- **A suíte em `develop`:** **1.024 passed, 41 skipped, 4 errors**, em 9 min 45 s. Os 4 erros são os mesmos 4 testes de `tests/test_ml_service.py` (sem `data/cache` na worktree).
- **A correção** entrou depois, pelo mesmo caminho (`13acb456` na branch, merge `--no-ff` `1702d90b` em `develop`).
- **O envio de `develop`:** não feito (ver H.2). O comando está abaixo, só como avanço simples. `main` e as tags não vão.

**H.4:** não houve motivo de parada. A `develop` não estava aberta em outra pasta, o remoto não tinha divergido, e nenhum merge teve conflito.

**H.5, o que o merge do 52 vai precisar.** Sem mexer na `etapa/engenheiro` (só li as refs):

- **A base de cada branch:** o 52 parte de `14fe1ca0`, e o 53 de `8f18f830`, que descende de `14fe1ca0`.
- **Os arquivos que as duas mudaram em comum** (cada uma contra a sua base): `.gitignore`, `docs/backlog.md` e `docs/decisoes/README.md`. Nos três, as duas acrescentam linhas no mesmo lugar (o fim do arquivo ou o fim da tabela), então o merge vai pedir resolução à mão:
  - **`.gitignore`:** ficam os dois blocos, o do 52 (`data/demonstracao/`, ADR 0033) e o do 53 (`data/externo/`);
  - **`docs/backlog.md`:** ficam as linhas dos dois pedidos (as 2 do 52 e as 6 do 53);
  - **`docs/decisoes/README.md`:**
    - a linha do 0014 fica como o 52 escreveu (com a emenda de 02/12, o modo de demonstração);
    - a do 0023 fica como o 53 escreveu (com a emenda de 02/12, a reconferência);
    - o fim da tabela fica nesta ordem:

```
| [0032](0032-referencia-do-app-e-a-volta-do-modelo.md) | A referência do app é a volta do modelo: … | aceita (pedido 51); … |
| [0033](0033-o-engenheiro-que-acompanha-a-volta.md) | O engenheiro que acompanha a volta: a lista dos trechos com perda, o aviso antes da curva pelo marco da pista, os blocos de voz, a janela e a marca no app do jogo e a conferência da dica | aceita (pedido 52); usa 0030 e 0032; refina 0021 e 0027; "freada leve" e "marcha acima" fora até decisão própria |
| [0034](0034-biblioteca-de-estilos.md) | A biblioteca de estilos: … | aceita (pedido 53); refina 0023, item 3; … |
```

  As linhas do 0032 e do 0034 ficam como estão em `develop`, e a do 0033 como está na `etapa/engenheiro`.
- **O 0033 e o 0034** são arquivos novos, cada um numa branch, e não conflitam.
- **Um cuidado:** o pedido 42 (pasta -48, fora de `develop`) também acrescenta emendas no fim do ADR 0023. O merge dele vai conflitar com a emenda de 02/12 desta continuação. A resolução é manter as duas, pela ordem das datas.

### A correção de 02/12 (a C.3)

**Como apareceu:** ao procurar a origem dos números da Parte I, vi que a rodada refeita do pedido 42 (17/11) reproduzia o pedido 38 lendo o mesmo parquet que eu li. Fui isolando a causa:

1. **O parquet está igual byte a byte desde 15/11** (o relatório do pedido 54).
2. **O código do Modelo 2** (`detectores.py` e `fases.py`) não mudou desde o pedido 38. A função do 48, com o parquet de hoje, também dá o valor que eu tinha dado.
3. **A diferença ficava só na posição da mínima, e de um ponto da grade.** A mínima ÷ a entrada batia, então a velocidade era a mesma. O que mudava era a janela.
4. **As fases:** o 38 calcula as fases exatas (`build_phases`), e o 53 as lia do `fases.json`, com 5 casas. O ápice e os limites caem sobre pontos da grade, e o `index_of` arredonda para baixo, então um valor 0,000005 m abaixo cai no ponto anterior.
5. **Com as posições exatas,** as 2.016 passagens batem nas três medidas (antes: 1.776, 1.698 e 2.002).

**A correção:** `biblioteca.fases_exatas`, com os nomes de cada posição e a tolerância no docstring. Ela para se alguma posição exata se afastar mais de 0,0001 m da gravada. As Partes C a F foram refeitas:

| o quê | 28/11 | 02/12 |
|---|---|---|
| a C.3 (passagens iguais nas 3 medidas) | 1.776 / 1.698 / 2.002 de 2.016 | **2.016 / 2.016 / 2.016** |
| a C.3 (medianas do `estilo.json`) | 6 diferentes, até 0,011 | **todas iguais** |
| as minhas passagens no vetor | 1.392 | 1.387 |
| os vereditos dos agrupamentos | — | **os mesmos:** os mesmos 2 tipos com grupo aceito (*k-means*, *k* = 3) e nenhum "nível de desempenho". Em 5 linhas reprovadas da mistura gaussiana, muda só a lista de critérios que falham (a estabilidade entra ou sai) |
| a silhueta escolhida na rápida | 0,411 | 0,412 |
| o KNN na rápida | 0,954 contra 0,735, [0,926; 0,985] | 0,958 contra 0,733, [0,931; 0,991] |
| o KNN na lenta | 0,898 contra 0,673, [0,846; 0,940] | igual |
| as minhas passagens "não conclusivas" na C14 | 40,3% | 39,6% |
| as minhas conclusivas no grupo principal | 95,3% | 94,3% |
| a IA do jogo na C14 | 100% no grupo da retomada antecipada | igual |
| a maior IMN com o nível | 0,19 | 0,19 |
| os percentis por nível nas curvas sem grupo | — | variam em até 5 pontos (tabelas atualizadas na Parte E acima) |

- **A numeração dos grupos da C14 mudou** (o *k-means* numera ao acaso): o principal é agora o 1, o da retomada antecipada o 2 e o da mínima tarde o 0. As figuras foram refeitas com a numeração nova.
- **Os números anteriores** estão em `data/ml/biblioteca_estilos_antes_0212/`, fora do git, e no commit `ce0e3abb`.

### Parte I: a reconferência do Modelo 2 no store atual

**I.6 e I.7:**

- **A branch:** `etapa/reconferencia-modelo2`, a partir de `develop` depois do merge (em `1702d90b`).
- **A regra de decisão** entrou no ADR 0023 como emenda de 02/12 (`30edc715`), antes de qualquer conta da reconferência. Ela tem os itens do pedido, mais dois:
  - os caches guardados pela origem são usados como a origem os usou;
  - uma origem não encontrada é escrita como tal.
- **O que foi feito antes dela:** a investigação da C.3 e a correção. Elas mexeram nas contas do 53, e não nos números da monografia.

**I.8, a origem e a conta:**

- **A origem dos 14 itens do anexo A:** o pedido 38, rodada 1, de 25/10:
  - o comando foi `python -m ml.scripts.modelo2 todos`, no commit `53d563f1`;
  - o store era o de 22/10 (sha256 `581012ea…`), **que não existe mais;**
  - as saídas estão em `data\ml\modelo2\` da pasta principal, **intactas:** os 7 arquivos têm o sha256 registrado no `resultados.json` do 38;
  - os números da monografia são os do relatório do 38 (o resumo e as Partes C a H). As rodadas 2 a 4 do pedido 42 não estão em `develop` nem na monografia.
- **"O código de hoje nos dados guardados pela origem":** o store de 22/10 não foi guardado. A conta nova usa, portanto, o que a origem guardou (as taxas derivadas e as 10 voltas de fora do store) e o store atual, só lido, para as outras 134 voltas.
- **A conta nova:** `python -m ml.scripts.reconferencia_modelo2 rodar` (de `backend/`):
  - o código é o `ml.scripts.modelo2.run` de hoje, sem mudança;
  - as leituras são feitas pela pasta principal, e a saída vai para `data\ml\reconferencia_modelo2\` do 53;
  - as voltas são as mesmas 144 e na mesma ordem da origem.
- **Por que a ordem importa:** o *bootstrap* do modelo leve e o sorteio do kit usam a semente sobre a ordem das linhas. Na primeira rodada, com a ordem do store atual, só os intervalos e o sorteio mudaram, como o pedido 42 já tinha visto.
- **Nenhuma volta faltou ou mudou de origem.**
- **A comparação** (`python -m ml.scripts.reconferencia_modelo2 comparar`):

| saída | diferenças acima de 10⁻⁹ |
|---|---:|
| `passagens.parquet` (2.016 passagens, todas as colunas) | 0 |
| `fases.json` | 0 |
| `canais_e_conferencias.json` | 0 |
| `erros_por_sessao.json` | 0 |
| `tecnicas.json` | 0 |
| `estilo.json` | 0 |
| `modelo_leve.json` | 0 |
| `rotulagem_gabarito.json` | 0 |

**I.9, a tabela do anexo A:**

| item | na monografia | origem | agora (store atual) | diferença | muda no texto? |
|---|---|---|---|---|---|
| A1 | a C04 de 34 m a 44 m antes da IA | 38, D (informativo), `erros_por_sessao.json` | −34,0 m (17/10) e −44,0 m (16/10), F1 | 0 | não |
| A2 | um trecho sem pedal no meio da C10 | 38, D | M5 explica a C10 no meio em 24/10 (+0,91 s) e na reta seguinte em 16/10 | 0 | não |
| A3 | mais deriva que a IA no meio da C01 | 38, D | E3 +6,10° (5,37 desvios), 21/10 | 0 | não |
| A4 | a IA freia forte na C02, C06 e C08, onde o piloto quase nunca freia | 38, E, `tecnicas.json` e `passagens.parquet` | a IA freia em 100% das passagens; o piloto em 4,6%, 19,2% e 7,7%; F2: IA 100%, piloto 0% | 0 | não |
| A5 | pico do freio: 0,03 s da IA e 0,48 s do piloto | 38, E (texto) | IA 0,03 s. Piloto: **a agregação exata do 0,48 não foi encontrada** (a mediana das passagens dá 0,50, a das medianas por curva 0,44, a das conclusivas 0,52); como as passagens são idênticas, o número não muda | 0 | não |
| A6 | sem pedal na entrada da C04, C06, C07, C10 e C12 em 80% a 98%, contra 7% a 8% da IA | 38, E, `tecnicas.json` | as mesmas 5 curvas; piloto de 80,2% a 98,4%, IA de 7,1% a 7,7% | 0 | não |
| A7 | freio intermediário: 5,6% da IA e 13,5% do piloto | 38, E, `tecnicas.json` (verificações da IA) | 5,63% e 13,49% | 0 | não |
| A8 | mais tempo do ápice ao pleno; em V ou U, iguais | 38, F, `estilo.json` | lentas: ápice ao pleno z −0,54 (IA) e +0,16 (piloto); patamar z −0,15 e +0,03 | 0 | não |
| A9 | z entre −0,55 e +0,55 de sessão para sessão | 38, F, `estilo.json` | −0,55 a +0,55 | 0 | não |
| A10 | ápice ao pleno de 2,1 s para 1,2 s a 1,5 s | 38, F, `estilo.json` | 2,08 s (04/10) e 2,17 s (05/10); 1,23 s (21/10) e 1,46 s (24/10) | 0 | não |
| A11 | R² de −0,29 a 0,68; C09 0,68, C12 0,50; negativo na C06, C07, C11 e C13 | 38, G, `modelo_leve.json` | −0,294 a 0,676; C09 0,676; C12 0,501; negativos: C06, C07, C11 e C13 | 0 | não |
| A12 | sem pedal e uso da aderência com sinal estável na maioria das curvas | 38, G, `modelo_leve.json` | sem pedal: + em 10 de 14; uso da aderência: − em 13 de 14 | 0 | não |
| A13 | na C01, freio com o volante virado anda com um trecho mais lento | 38, G, `modelo_leve.json` | +0,30 s por desvio, [+0,11; +0,39] | 0 | não |
| A14 | 120 passagens para rotulagem | 38, H, `rotulagem_gabarito.json` | 120 | 0 | não |

**I.10, o anexo B:**

| item | na monografia | origem (data e store) | a regravação de 15/11 pode tê-lo afetado? | refeito? | resultado | custo de refazer |
|---|---|---|---|---|---|---|
| B1 | 150 voltas em 15 sessões: 136 do piloto e 14 da IA | pedido 44, D.1 e D.2 (02/11); store de 22/10; a lista em `data/ml/models/metrics.json` | sim, em tese | **sim** (contagem) | as 150 estão no store atual, nas mesmas 15 sessões; 136 `humano` com o equipamento atual. Das 14 da IA, 13 estão `ia` no store, e a `2026-10-22_09-46-01#0001` está `misturada` no campo `origem` (fonte: detector), mas com o indicador `ia`, que é o rótulo usado pelo 44 para as voltas de fora do store (`fontes.json`). Pela mesma conta: 150 = 136 + 14. **Não muda** | segundos |
| B2 | grade x jogo no máximo 2 ms; as 70 fases somam a volta | pedido 38, B e C (25/10), as 10 voltas de fora do store | sim, em tese | **sim** | a maior diferença nas 10 voltas é **2,57 ms, igual na origem e hoje** (o "2 ms" é o arredondamento de 89,106 contra 89,104 s); o fechamento das fases é 0,000 s. **Não muda.** Informativo: nas 150 voltas do 44, no store atual, a maior diferença é de 11,74 ms (p95 3,44 ms) | segundos |
| B3 | LSTM geradora: skill 0,042 (10 de 15 sessões positivas); −0,003 com a F1 | pedido 44 (29/10 a 04/11); store de 22/10 | improvável: 144 das 150 voltas são as do Modelo 2, cujas grades deram as mesmas passagens no store atual; as outras 6 são de 01/11 e não foram conferidas | não (exige treinar) | — | a régua do ADR 0006 levou 5,3 h no pedido 44, mais o treino final |
| B4 | M1 v2: skill 0,487 e 0,207, 6 de 7 critérios, deriva até 6° | pedido 46 (07/11); grades próprias das sessões de treino, lidas das gravações em 24/10 (`data/ml/modelo_carro/grade_*.parquet`) | **não**: não lê o store | não (exige treinar) | — | `validar-v2`: 1 h 35 min só a fase de treino, mais a de teste |
| B5 | medidor x cronômetro 0,36 nas 150 voltas; inverte a ordem do piloto e da IA | pedido 46 (07/11): **origem não encontrada**, porque o número só está no texto do relatório (a seção da busca) e nenhuma saída guarda a conta | improvável (as 150 voltas do 44, ver B3) | não (origem não encontrada) | — | minutos, depois de achar a configuração exata do medidor |
| B6 | Spearman medidor x jogo por microssetor 0,48 | pedido 50 (12 a 15/11), `_medidor.json`, ρ = 0,484 | **não**: usa as voltas da cópia da pista, fora do store | não (não depende do store) | — | — |

**I.11, a documentação:**

- **`docs/modelo2_tecnica_e_estilo.md`:** a seção 5, "Reconferência de 02/12 no store atual", com a tabela do anexo A. Os resultados antigos não foram reescritos.
- **O anexo B:** nenhum item mudou, então não há nota nos documentos dos componentes.

**I.12, as saídas:** as contas estão em `data\ml\reconferencia_modelo2\` (fora do git), e os números em `docs/handoff/2026-11-28_53_biblioteca-de-estilos_reconferencia.json`.

**I.13, os testes e o merge:**

- **A suíte na branch da Parte I** (14:22, com o `acs.exe` fechado): **1.024 passed, 41 skipped, 4 errors**, em 9 min 28 s. Os 4 erros são os mesmos 4 testes de ambiente de `tests/test_ml_service.py` (`pytest_0212.txt`).
- **O merge:**
  - a `develop` não estava aberta em outra pasta, e a `origin/develop` continuava em `8f18f830`;
  - `git merge --no-ff etapa/reconferencia-modelo2`, sem conflito: `b2eccb53`.
- **O envio:** recusado na Parte H; os comandos estão abaixo.

**I.14, o que muda no texto da monografia:** **nada,** pela regra registrada. As duas observações abaixo valem para a escrita, não para a regra:

1. **A5:** confirmar de onde saiu o "0,48 s". As passagens são as mesmas de 25/10, mas nenhuma agregação que testei dá 0,48 (0,44 a 0,52). Se não houver como confirmar, a frase pode ficar sem o número do piloto, ou com "cerca de 0,5 s".
2. **B2:** a maior diferença é 2,57 ms. "No máximo 2 ms" vem do arredondamento; "cerca de 3 ms" seria mais exato.

### Um registro sobre o `acs.exe`

- **O que aconteceu:**
  - não conferi o `acs.exe` antes da terceira rodada da reconferência (a da ordem das voltas de fora do store), hoje de manhã. As outras contas pesadas foram conferidas;
  - às 14:05, disparei a suíte com o `acs.exe` aberto. Vi logo em seguida, parei a suíte (o processo e os filhos) e apaguei a saída incompleta.
- **Como segui:** a suíte e o merge da Parte I esperaram o jogo fechar.

### Os envios para você rodar

**Não enviei nada.** O controle de permissões recusou o primeiro envio. Na ordem:

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 push -u origin etapa/biblioteca-de-estilos
```

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 push -u origin etapa/reconferencia-modelo2
```

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 push origin develop
```

```powershell
git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 ls-remote origin refs/heads/develop refs/heads/etapa/biblioteca-de-estilos refs/heads/etapa/reconferencia-modelo2
```

Os hashes locais estão no chat de cada etapa. Depois do envio, cada hash remoto precisa ser igual ao local (`git -C … rev-parse <ref>`).

- **`develop` vai como avanço simples:** `origin/develop` está em `8f18f830`, que é ancestral dela.
- **`main` e as tags não vão.**

### O que falta

1. **Os envios,** por você, pelos comandos acima. Depois, confira com o `ls-remote` que cada hash remoto é igual ao local (`git -C C:\Users\Dokas\Desktop\f1-telemetry-analyzer-53 rev-parse develop etapa/biblioteca-de-estilos etapa/reconferencia-modelo2`).
2. **As duas observações da monografia** (A5 e B2), para a sua decisão.
3. **O merge do 52,** com as resoluções da H.5.
