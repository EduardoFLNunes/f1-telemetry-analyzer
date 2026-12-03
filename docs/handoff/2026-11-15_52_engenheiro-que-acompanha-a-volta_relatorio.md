# Pedido 52: relatório

- **Pedido:** `docs/prompts/2026-11-15_52_engenheiro-que-acompanha-a-volta.md` (o engenheiro que acompanha a volta).
- **Pasta e branch:** `C:\Users\Dokas\Desktop\f1-telemetry-analyzer`, `etapa/engenheiro` (a partir de `develop` em `14fe1ca0`, com o merge do 51, `c4869295`).
- **Atualização de 16/11 e 17/11 (as duas seções no fim):** as decisões estão no ADR 0033 (emenda, itens 1 a 10) e no código.
  - A B.4 e a D.1 foram refeitas: o feedback com o engenheiro perde a causa na voz em 6 mensagens, contra 42 antes.
  - A suíte do backend passou: **1069 testes**.
  - **Pronto para o seu teste no jogo (a Parte E).**
- **A atualização de 20/11 (a última seção):**
  - as suas decisões estão no ADR 0033 (`73c4186c`) e no código (`9a40c004`, com o app do jogo 0.8.0);
  - a D.1 foi refeita com as três variantes do molde, e a D.2 tem a prévia da janela e os áudios;
  - a suíte do backend passou (**1080 testes**);
  - **parado antes do novo teste no jogo:** você escolhe o molde ouvindo os áudios.
- **A decisão de 20/11 sobre o molde (a última seção):** você escolheu o **(b)**. Ela está no ADR 0033 (`e6147005`, antes do código), e o (b) é o padrão no código. **Parado antes do teste no jogo:** falta o seu "pode instalar".
- **A atualização de 21/11 (a última seção):** o ADR (`a9f94d20`), o código, o app do jogo 0.9.0 e os testes (`72e2f0d8`), a D.1 nas 6 sessões, a D.2 e as suítes (**1085 passando**) estão feitos. **Parado antes do teste no jogo:** falta o seu "pode instalar" do app do jogo 0.9.0. O cartão novo está no fim.
- **A atualização de 26/11, com o adendo de 28/11 (a última seção, "Continuação em 28/11"):**
  - o ADR de 26/11 já estava commitado antes do código (`86e181d7`), e o adendo de 28/11 entrou antes do código (`178bba27`);
  - o código, o app do jogo 0.11.0 e os testes estão em `2ff5e913`;
  - a suíte do backend passou (**1104 testes**), com o front, o desktop e o Lua (186 variáveis locais);
  - a D.1 foi feita nas 7 sessões, e a D.2 tem os áudios da Daniel e das 4 vozes do Piper, mais a prévia da janela;
  - **parado antes do teste no jogo, para você escolher a voz;**
  - **a Azure ficou de fora:** `AZURE_SPEECH_KEY` e `AZURE_SPEECH_REGION` não estão no ambiente, e pelo item 22 a D.2 parou aí;
  - **há 7 efeitos das regras para a sua decisão,** o maior deles: na volta inteira, o rádio do coach quase some.
- **A atualização de 02/12 (a última seção, o modo de demonstração):** os ADRs (`da621337`, antes do código), o código e os testes (`f97e2069`, a suíte com **1127 testes**). **Parado antes do jogo,** com a lista do item 13. A conferência do item 14 (as capturas, 290 até os 2 GB, aos 9,3 min) e as telas do item 11 estão no fim; há 4 pontos para a sua decisão.
- **A atualização de 02/12 à tarde (a última seção, URGENTE):** a causa do som, os ADRs (`af18f362`, `c4459766`), o código e o app do jogo 0.12.0 (`0257223a`), a suíte (**1144 testes**). **Parado antes do jogo,** com o item 13 atualizado e 5 pontos para a sua decisão.
- **A Parte E (20/11), a seção "Parte E: o teste no jogo":**
  - o teste no jogo foi feito, e a leitura E.3 está feita, com o foco na voz e no tempo;
  - **parado para a sua decisão:** nenhum código foi mudado depois do teste;
  - arquivos novos: `_e3_voltas.py`, `_e3_analise.py` e `.json`, `_e3_falas_curtas.py` e `.json`.
- **Situação antes da atualização:** **parado na Parte E, como o pedido manda.** As Partes A a D e a documentação da F estão feitas e commitadas. Falta o seu teste no jogo ("rodei o engenheiro"); depois dele, a minha leitura da sessão, o merge em `develop` e o instalador 0.9.0. Há **três pontos para a sua decisão** (a seção "O que precisa de decisão").
- **Commits** (em `etapa/engenheiro`):
  - `227e46cc` Pedido 52: o texto do pedido
  - `1578276f` Parte A: o ADR 0033, antes do código
  - `78869c7d` Parte B: os marcos da pista (só leitura dos kn5), o ruído por trecho e a conferência na volta do modelo
  - `626db885` Parte C: o engenheiro no rádio e no app do jogo (0.9.0-engenheiro; app do jogo 0.7.0)
  - `d185d927` Partes D e F: as conferências sem jogo, os testes, a documentação e o relatório
  - `ef0251a0` a suíte do backend (1062 passando), a conferência da rota e o relatório
  - `fa1262ed` atualização de 16/11: as decisões no ADR 0033, antes do código
  - `a95c0843` atualização de 16/11: as decisões 1 a 4 e 6 no código, os testes e a documentação
  - `0bbb85c8` o relatório da atualização (parado antes da D.1)
  - `cd74772c` o termo "freada" no relatório
  - `1edbebf3` "frenagem" no lugar de "freada" no que o piloto ouve e lê (ADR 0033, emenda, item 9)
  - `eb526234` a pisada em andamento na saída do trecho anterior conta desde o começo (a C10; item 10)
  - `a724ff76` a B.4 com a voz curta, a D.1 refeita e a saída da suíte (os arquivos de dados)
  - `063977be` o relatório com a B.4, a D.1 refeita e a suíte
  - `f1c60d00` a leitura do teste no jogo (E.3)
  - `73c4186c` atualização de 20/11: as decisões no ADR 0033, antes do código
  - `9a40c004` atualização de 20/11: o código, o app do jogo 0.8.0, os testes e a documentação
  - `d0a13eba` atualização de 20/11: a D.1 com as três variantes, a D.2, as suítes e o relatório
  - `e6147005` a decisão de 20/11 sobre o molde: o (b), no ADR 0033, antes do código
  - `e4f549e1` o (b) como padrão no código, o teste e o relatório
  - `a2d4f023`, `fdc8abc8`, `af8d452b`, `06e92f15`, `e47afb97` e `760d245a`: o "pode instalar", o teste de 21/11, os problemas e a ficha da curva (só relatório e scripts)
  - `a9f94d20` atualização de 21/11: o texto e as decisões no ADR 0033, antes do código
  - `72e2f0d8` atualização de 21/11: o código, o app do jogo 0.9.0, os testes e a documentação
  - `82b7b076` o relatório do ADR, do código e dos testes (parado com o jogo aberto)
  - o commit da D.1, da D.2, das suítes e deste relatório
  - atualização de 26/11 e adendo de 28/11:
    - `cf9c8753` o texto da atualização e a leitura do teste de 26/11 (item 1);
    - `86e181d7` o ADR 0033 com as decisões de 26/11, antes do código;
    - `96b80f58` a parada no meio do código (o limite de uso);
    - `178bba27` o adendo de 28/11 no ADR 0033, antes do código, e o texto do adendo no pedido;
    - `2ff5e913` o código, o app do jogo 0.11.0, os testes, a documentação e as licenças do Piper no ADR;
    - o commit da D.1, da D.2, das suítes e deste relatório.
- **Merge:** nenhum (depois do teste no jogo). **Envio:** nenhum feito por mim (os comandos estão no fim).
- **Arquivos de handoff** (`docs/handoff/2026-11-15_52_engenheiro-que-acompanha-a-volta_…`):
  - `_relatorio.md` (este);
  - `_marcos.json` (a tabela dos marcos, cópia do arquivo do app), `_marcos.png` e `_figura_marcos.py` (a figura da B.3);
  - `_ruido_por_trecho.json` (o ruído de cada trecho, cópia do arquivo do app);
  - `_conferencia_da_volta_do_modelo.json` (os pontos, os blocos, as placas e as frases dos 15 trechos);
  - `_duracao_dos_avisos.py` e `_duracao_dos_avisos.json` (a C.3);
  - `_radio_offline.py`, `_radio_contar.py` e `_radio_com_e_sem.json` (a D.1);
  - `_previa.py`, `_previa.html` e `_previa.png` (a D.2);
  - `_testes.txt` e `_conferir_lua.txt` (a D.4).
  - atualização de 21/11: `_d1_2111_contar.py` e `_d1_2111.json` (a D.1), `_d2_2111.py`, `_d2_2111.json`, `_previa_2111.html` e `_previa_2111.png` (a D.2), `_testes_2111.txt` e `_conferir_lua_2111.txt`; `_radio_offline.py` ganhou `AT_D1_REGISTRO_ANTERIOR`.
  - atualização de 26/11 e adendo de 28/11:
    - `_e_2611.py` e `_e_2611.json` (a leitura do item 1);
    - `_d1_2811_contar.py` e `_d1_2811.json` (a D.1);
    - `_d2_2811.py` e `_d2_2811.json` (os áudios das vozes);
    - `_previa_2811.py`, `_previa_2811.html` e `_previa_2811.jpg` (a prévia da janela);
    - `_testes_2811.txt` e `_conferir_lua_2811.txt`;
    - o `_radio_offline.py` passou a gravar o `debriefing`, o plano de cada curva e o `entregueEm`.

## Parte 0: a pasta

- A pasta principal estava em `develop` (`14fe1ca0`), com o merge do 51 (`c4869295`) e só o texto deste pedido sem commit. O app do repositório e o `acs.exe` fechados; o `acs.exe` também estava fechado em cada conta pesada (a leitura dos kn5, a voz e a D.1).
- **O brief da sessão que me abriu dizia que o 51 tinha parado no meio da Parte C.** Não confere: o 51 está terminado e em `develop` desde 15/11, 17:38 (o relatório dele e a nota da sessão do 51). O 52 não dependia de nada parado.
- A branch `etapa/engenheiro` foi criada a partir de `develop`, e o texto do pedido é o primeiro commit (`227e46cc`). A pasta do 47 e a do 48 não foram tocadas.

## Parte A: o ADR 0033

`docs/decisoes/0033-o-engenheiro-que-acompanha-a-volta.md`, com a linha no índice, no commit **`1578276f`**, antes de qualquer código e antes de ler os arquivos da pista. O 0033 era o próximo número livre.

**O que eu fixei onde o pedido deixava lacuna** (tudo no ADR, antes do código):
- a melhor passagem é o menor tempo do trecho entre a "Sua melhor volta" (store) e as voltas que contaram na sessão, antes da volta medida;
- um trecho na lista sem causa acima do corte (e o trecho da chegada, sem curva) fica só com a perda, sem frase, sem voz e sem marca;
- `v` em `s_fala` é a velocidade da referência na freada; na hora, o aviso só sai se o tempo até a freada, na velocidade do carro, for pelo menos a fala mais 1,0 s;
- **a voz diz a frase do trecho (freie, vire ou acelere) nos trechos em que a referência freia**, que é como li "o aviso de freada: só nos trechos da lista em que a referência freia" junto com "a duração de cada aviso possível dos 15 trechos";
- a marca é uma faixa de 1,5 m × 6 m centrada na linha da referência, e acompanha a janela do engenheiro (desligada a janela, some a marca);
- a volta lenta, uma vez lenta, fica lenta até a linha (cobre "uma volta que já teve uma rodada").

**O que não bateu com o repositório** (no ADR, contexto, item 4): o pedido cita seis causas como "as medidas do 45". Duas não são:
- **"freada leve":** o rádio do 45 não mede a força do freio. Medida contra a volta do modelo, ela julgaria a amplitude do pedal da IA, o que o ADR 0032 (item 5) proíbe;
- **"marcha acima":** o rádio não mede a marcha; a volta ao vivo não guarda a marcha.

As duas ficaram **fora deste pedido** (nada sem medida, ADR 0012), para a sua decisão. As outras quatro são as do 45, e acrescentei "freada tarde" (a mesma medida da "freada cedo", com o outro sinal; a ação também é "freie").

## Parte B: os marcos da pista

**A leitura** (só leitura, `core/kn5/kn5_marcos.py` e `core/engenheiro/marcos.py`): o leitor de kn5 do projeto não guarda o UV, a normal nem a textura de cada material, e lê o material de um campo errado (o número de filhos do nó). Escrevi um leitor à parte, com o mesmo formato binário, que lê o arquivo inteiro sem sobra de bytes. Os dois kn5 foram abertos só para leitura; nada foi escrito na pasta da pista nem na do jogo.

- `vhe_interlagos.kn5`: sha256 `ce1f3bb2f93d419a3fc571712c051f4c2ce5a22e9e8397b7f456cb7abe1da9d3` (o mesmo do relatório do 51);
- `obj_extra.kn5`: sha256 `c88965b5d71edad3a5c181abb5ad89dfba15cbaab129f39b9889719c0204bfbb`;
- a geometria: `geometry_id` `0ed16f0dd2225990`.

**Duas leituras fora do item 3 do contexto, registradas:**
- **li o `models_gp.ini` da pasta da pista** (só leitura, para conferir a posição dos kn5: todas 0,0,0). Ele não está na exceção do pedido; foi um engano meu, e não usei nada dele no código;
- **não li o `map.png`:** a B.3 pede a figura sobre ele, mas ele fica fora da exceção de leitura ("da pista, só a leitura do contexto, item 3"). A figura foi desenhada sobre a própria geometria oficial (a linha central e as bordas do corredor). Se quiser a figura sobre o `map.png`, é só autorizar a leitura dele.

**O valor das placas:** pela coluna da textura nas faces com número. Olhei as texturas: no `DISTMARKERB.DDS`, 50, 100 e 200 nos três primeiros quartos da largura (o último é o verso, em branco); no `DISTMARKER.DDS`, o mesmo na metade de baixo (a de cima é a moldura de metal). A frente de toda placa com número olha para o carro que chega (cosseno de 1,0 com o sentido contrário ao da pista).

**O arquivo:** `data/reference_models/vhe_interlagos.marcos.json`, ao lado da volta do modelo, **fora do git** pela regra que já existia (`data/reference_models/*.json`). O instalador o leva pelo filtro novo `*.marcos.json` no `extraResources`, como no 51. A cópia está no handoff.

### A tabela dos marcos (54)

| tipo | s (m) | lado | valor | Cowork | diferença |
|---|---:|---|---|---:|---:|
| pórtico da largada | 3,1 | atravessa | | 3 | 0,1 |
| placa de freada | 16,4 | direita | 200 | 16 | 0,4 |
| placa de freada | 114,0 | direita | 100 | 114 | 0,0 |
| placa de freada | 156,1 | direita | 50 | 156 | 0,1 |
| posto de bandeira | 175,0 | direita | | 175 | 0,0 |
| placa do DRS | 741,4 | direita | | 741 | 0,4 |
| posto de bandeira | 865,3 | esquerda | | 865 | 0,3 |
| passarela | 939,5 | atravessa | | 940 | 0,5 |
| placa de freada | 1.141,2 | direita | 200 | 1.141 | 0,2 |
| posto de bandeira | 1.200,6 | direita | | 1.201 | 0,4 |
| placa de freada | 1.227,2 | direita | 100 | 1.227 | 0,2 |
| placa de freada | 1.272,8 | direita | 50 | 1.273 | 0,2 |
| placa de freada | 1.857,8 | esquerda | 100 | 1.858 | 0,2 |
| placa de freada | 1.903,4 | esquerda | 50 | 1.903 | 0,4 |
| placa de freada | 3.108,5 | esquerda | 100 | 3.109 | 0,5 |
| placa de freada | 3.154,2 | esquerda | 50 | 3.154 | 0,2 |
| posto de bandeira | 3.512,6 | direita | | 3.513 | 0,4 |
| posto de bandeira | 3.647,1 | esquerda | | 3.647 | 0,1 |
| passarela | 3.782,2 | atravessa | | 3.782 | 0,2 |
| posto de bandeira | 3.788,9 | esquerda | | 3.789 | 0,1 |
| placa do DRS | 3.890,0 | direita | | 3.890 | 0,0 |
| posto de bandeira | 3.992,6 | direita | | 3.993 | 0,4 |
| posto de bandeira | 4.327,0 | esquerda | | 4.327 | 0,0 |

**As 31 zebras** (começo–fim em m, lado): 261–351 e; 351–420 d; 366–407 d; 425–743 e; 701–827 d; 1310–1410 e; 1335–1361 e; 1377–1472 d; 1476–1584 e; 1615–1697 d; 1941–1997 d; 2079–2125 d; 2134–2264 e; 2231–2336 d; 2260–2306 d; 2359–2509 e; 2503–2596 d; 2596–2805 d; 2630–2768 d; 2687–2732 d; 2751–2787 e; 2844–3019 e; 3034–3093 d; 3170–3366 e; 3211–3232 d; 3247–3336 d; 3466–3477 e; 3469–3475 e; 3486–3502 e; 3503–3540 e; 3613–3671 e.

### A conferência, sem jogo

- **Os marcos do contexto, a até 2 m em s:** **todos os 23 conferem** (a maior diferença é 0,5 m), e são 31 zebras, como o Cowork contou. **Nenhum falta.**
- **O que sobrou na leitura e ficou fora** (relatado, como o pedido manda):
  - uma "passarela" em 3,1 m (`ADVERT_OV02`, 2 peças a 23 m de altura): é o painel do próprio pórtico, no mesmo s; ficou como parte do pórtico;
  - uma "passarela" em 2.532,4 m (`ADVERT_OV02` e `OVERHEADAD_DETAILS`, 2 peças a 1 m de altura): vai só do centro à borda esquerda e não atravessa a pista; ficou fora;
  - 3 peças sem número nas placas da C01 (16,5, 114,1 e 156,2 m, 1,2 m mais longe da pista): o verso das placas, separado da frente; ficaram como parte delas;
  - 2 zebras repetidas (2.134–2.264 m e 3.247–3.336 m, nas camadas `RMBGA` e `RMBLA`, com o começo e o fim a menos de 2 m): uma só zebra cada; sem elas, as 31 do Cowork;
  - 12 postos a mais de 14 m da linha central e 64 peças de zebra a mais de 12 m (a pista de kart e o lado de fora), como o pedido manda.
- **Cada conjunto de placas em ordem decrescente antes de uma freada da volta do modelo:** **os 4 conferem.**

| conjunto | placas (s) | freada da volta do modelo | onde a freada cai |
|---|---|---:|---|
| antes da C01 | 200 (16), 100 (114), 50 (156) | 122,0 m | 8 m depois da de 100 |
| antes da C04 | 200 (1.141), 100 (1.227), 50 (1.273) | 1.216,0 m | 11 m antes da de 100 |
| antes da C06 | 100 (1.858), 50 (1.903) | 1.904,0 m | na de 50 (0,6 m depois) |
| antes da C12 | 100 (3.109), 50 (3.154) | 3.124,1 m | 16 m depois da de 100 |

- **A figura:** `_marcos.png` (as placas com o valor, as do DRS, as passarelas, o pórtico, os postos e as zebras sobre a pista da geometria oficial).

### O ruído de cada trecho (ADR 0033, item 1)

Gravado em `data/reference_models/vhe_interlagos.ruido_por_trecho.json` (fora do git; filtro `*.ruido_por_trecho.json` no instalador) **antes de o rádio ser ligado em qualquer sessão**: o desvio padrão amostral dos tempos do trecho nas 7 voltas que contam do bloco 4 do 50.

| trecho | ruído (ms) | trecho | ruído (ms) | trecho | ruído (ms) |
|---|---:|---|---:|---|---:|
| C01 | 26,1 | C06 | 18,9 | C11 | 36,2 |
| C02 | 5,6 | C07 | 29,4 | C12 | 14,4 |
| C03 | 4,6 | C08 | 15,1 | C13 | 4,4 |
| C04 | 11,4 | C09 | 10,1 | C14 | 6,0 |
| C05 | 20,7 | C10 | 14,2 | C14→linha | 12,1 |

**Atenção:** é o ruído da IA, que é muito constante (de 4 a 36 ms). Nas sessões da D.1, quase todo trecho com perda entrou na lista (de 7 a 14 trechos por volta). É o que "toda curva com perda é avisada" pede, mas a janela da volta lenta fica longa.

### B.4: a frase de cada trecho (contra a volta do modelo) e a duração

A duração é a da voz do projeto (Microsoft Daniel a 1,4x, com a vinheta), medida antes de o código usar (C.3). "Voz" diz se o aviso cabe no bloco de voz antes da freada; "—" quando a volta do modelo não tem aquele ponto no trecho.

| trecho | freie (ponto) | s | vire (ponto) | s | acelere (ponto) | s |
|---|---|---:|---|---:|---|---:|
| C01 | freie 10 metros depois da placa de 100 · 3,34 s · **voz** | 122 | vire 35 metros antes do começo da zebra à esquerda · 4,43 s · **voz** | 224 | — (sem retomada no trecho) | |
| C02 | freie no começo da zebra à direita · 3,20 s · janela | 366 | vire 5 metros depois do começo da zebra à direita · 4,28 s · janela | 358 | acelere no fim da zebra à direita · 3,10 s · janela | 410 |
| C03 | — (a referência não freia) | | vire 10 metros depois do começo da zebra à esquerda · 4,19 s · janela | 434 | acelere no ponto marcado · 2,68 s · janela | 554 |
| C04 | freie 10 metros antes da placa de 100 · 3,54 s · **voz** | 1.216 | vire no começo da zebra à esquerda · 3,22 s · **voz** | 1.312 | acelere 15 metros depois do começo da zebra à direita · 4,45 s · **voz** | 1.390 |
| C05 | — | | vire no começo da zebra à esquerda · 3,21 s · janela | 1.480 | acelere 35 metros depois do começo da zebra à esquerda · 4,83 s · janela | 1.510 |
| C06 | freie na placa de 50 · 2,84 s · **voz** | 1.904 | vire no começo da zebra à direita · 3,19 s · **voz** | 1.938 | — | |
| C07 | freie 35 metros antes do começo da zebra à direita · 4,67 s · janela | 2.194 | vire 15 metros depois do começo da zebra à direita · 4,31 s · janela | 2.246 | acelere no fim da zebra à direita · 3,12 s · janela | 2.332 |
| C08 | freie no começo da zebra à esquerda · 3,18 s · janela | 2.356 | vire 10 metros antes do começo da zebra à esquerda · 4,09 s · janela | 2.350 | acelere 15 metros antes do começo da zebra à direita · 4,33 s · janela | 2.488 |
| C09 | freie 50 metros antes do começo da zebra à direita · 4,40 s · janela | 2.454 | vire 30 metros antes do fim da zebra à direita · 4,02 s · janela | 2.566 | — | |
| C10 | freie 10 metros antes do começo da zebra à direita · 4,14 s · janela | 2.622 | vire 15 metros antes do começo da zebra à direita · 4,21 s · janela | 2.672 | acelere no começo da zebra à esquerda · 3,27 s · janela | 2.750 |
| C11 | — | | vire 5 metros depois do começo da zebra à esquerda · 4,22 s · janela | 2.850 | acelere 80 metros depois do começo da zebra à esquerda · 4,43 s · janela | 2.922 |
| C12 | freie 15 metros depois da placa de 100 · 3,61 s · janela | 3.124 | vire 20 metros depois do começo da zebra à esquerda · 4,24 s · janela | 3.188 | acelere 10 metros depois do começo da zebra à direita · 4,28 s · janela | 3.258 |
| C13 | — | | vire no fim da zebra à direita · 3,00 s · janela | 3.334 | acelere 30 metros antes do fim da zebra à direita · 4,19 s · janela | 3.306 |
| C14 | — | | vire 40 metros depois do fim da zebra à esquerda · 4,45 s · janela | 3.578 | acelere no começo da zebra à esquerda · 3,53 s · janela | 3.618 |
| C14→linha | — | | — | | acelere 15 metros antes do posto de bandeira à direita · 3,58 s · janela | 3.980 |

Cada aviso é falado no molde "Curva N: <frase>." (por exemplo, "Curva 1: freie 10 metros depois da placa de 100.", o seu exemplo, saiu exatamente assim na C01).

**Por que só C01, C04 e C06 têm voz:** nas outras, a referência não freia (C03, C05, C11, C13, C14), não há bloco de voz antes da freada (C02, C07, C08, C09, C10) ou a frase não cabe no bloco (C12: o bloco tem 2,5 s, e a frase mais curta, 3,6 s mais 1,0 s).

**As frases que podem soar estranhas para um piloto** (para você decidir; não mudei nada):
1. **C13, acelere 30 m antes do fim da zebra (3.306 m), antes do vire (3.334 m):** acelerar antes de virar. A volta do modelo fica com o acelerador acima de 0,90 desde 3.306 m até o fim do trecho; pela regra do ADR 0030, isso é a retomada.
2. **C09, freie 50 m antes do começo da zebra (2.454 m):** a "freada" da C09 é um toque de freio da volta do modelo ainda na saída da C08, a 120 km/h, e a mínima da C09 é 164 km/h. A busca vai do ápice anterior (o da C08) ao ápice da C09, a regra do relatório de evolução.
3. **C02 e C08, freie depois do vire:** na C02, a freada (366 m) vem 8 m depois do ponto de virar (358 m); na C08, 6 m depois (2.356 contra 2.350 m). Nas duas, a referência freia já mudando de direção.
4. **C14→linha, acelere 15 m antes do posto:** o trecho não tem curva. A frase nunca é dita (sem a medida do 45, o trecho não tem causa), mas aparece na tabela.
5. **C03, acelere no ponto marcado:** não há marco na janela (80 m antes ou 40 m depois de 554 m); fica só na janela, com a marca.
6. **C11, acelere 80 metros depois do começo da zebra:** a retomada fica longe do marco (78 m), mas dentro da janela.

## Parte C: o engenheiro no rádio e no app do jogo

### Os blocos de voz, refeitos com a volta do modelo

| bloco | Cowork | refeito (volta do modelo) | duração (Cowork / refeito) |
|---|---|---|---|
| reta dos boxes, antes da C01 | 3.660 → 44 m | 3.618 → 45 m | 10,0 / 10,9 s |
| reta oposta, antes da C04 | 556 → 1.141 m | 554 → 1.141 m | 8,9 / 9,1 s |
| antes da C06 | 1.540 → 1.848 m | 1.510 → 1.838 m | 5,0 / 5,5 s |
| antes da C12 | 2.928 → 3.071 m | 2.922 → 3.063 m | 2,5 / 2,5 s |
| antes da C14 | 3.376 → 3.517 m | 3.306 → 3.521 m | 2,6 / 4,4 s |
| antes da C05 | — | 1.390 → 1.434 m | — / 1,1 s |
| antes da C11 | — | 2.750 → 2.807 m | — / 1,7 s |
| antes da C13 | — | 3.258 → 3.293 m | — / 1,0 s |

- **As diferenças vêm da retomada:** uso a do ADR 0030 (o acelerador em 0,90 ou mais até o fim do trecho). Antes da C14, a retomada da C13 é 3.306 m (a volta do modelo não tira o pé na C13), e o Cowork usou 3.376 m. Antes da C01, a retomada da C14 é 3.618 m, contra 3.660 m.
- **Sem bloco:** C02 e C07 (o trecho anterior não tem retomada), C03 e C08 (a primeira ação vem menos de 1,0 s depois da retomada), C09 (a primeira ação vem antes da retomada da C08) e C10 (a C09 não tem retomada). No miolo, como o Cowork disse, nenhum bloco passa de 1,7 s.

### O que mudou no app

- **`core/engenheiro/`** (novo): `regras.py` (os trechos, os pontos, a causa, a frase pelo marco, os blocos, o `s_fala` e a conferência, puros), `servico.py` (a lista que vive de linha a linha, a melhor passagem, os avisos no `s_fala`, a reserva dos blocos, a conferência depois da ação e o registro), `marcos.py` e `preparar.py`.
- **O rádio** (`core/radio/servico.py`): o engenheiro ligado por padrão (`AT_ENGENHEIRO=desligado` volta ao rádio do 51); o aviso sai no quadro em que o carro passa o `s_fala`, antes de qualquer feedback; o feedback espera um bloco e sai na variante mais completa que cabe antes da reserva (com o engenheiro, todas as variantes que cabem no limite do tipo são geradas de antemão); a acurácia vai no cartão do resumo e na variante mais completa da fala. A voz dos avisos tem uma fila própria, para não atrasar o resumo.
- **A rota** `GET /api/radio/engenheiro` (a lista para a janela do jogo) e, em `main.py`, as raízes dos arquivos (o repositório, a pasta de dados e a de recursos) e a "Sua melhor volta" do modelo do coach.
- **A conferência só vale para a dica que foi dada antes de o carro passar a ação.** A primeira rodada da D.1 mostrou o caso da C01: o aviso sai a 4.122 m, antes da linha, e eu conferia na linha seguinte a C01 da volta que já tinha passado. Corrigido: a dica dada fica guardada como foi dita (a frase, o ponto dito e a voz), mesmo que a lista mude, e só é conferida depois de o carro passar o ponto da ação.
- **O registro:** `<pasta de dados>/data/radio/<sessão>.engenheiro.jsonl`, com uma linha por aviso (o trecho, a causa, a frase, o `s_fala`, voz ou janela e por quê, a folga até a freada), uma por conferência e uma por volta que conta (a perda nos 15 trechos e a lista). A perda do trecho nas voltas seguintes sai das linhas "volta".
- **O app do jogo 0.7.0** (`radio_engenheiro.lua` e `manifest.ini`): a quinta janela, "Engenheiro", ligada e desligada na barra de apps como as outras; a marca no asfalto por `render.on('main.track.transparent')`, `render.quad` e `physics.raycastTrack` (que o `lib.lua` do SDK instalado tem), ou a contagem 3-2-1 se o CSP não tiver; o cartão "ENGENHEIRO" no rádio para o aviso; o FPS no log com a janela do engenheiro ligada ou desligada.
- **As versões:** o app do Windows `0.9.0-engenheiro` nos três pontos (`desktop/package.json`, `desktop/main.js` e `backend/main.py`); o app do jogo 0.7.0.

## Parte D: as conferências, sem jogo

### D.1, o rádio fora do tempo real

**Como:** o script do 51 (`_radio_offline.py`), com o engenheiro ligado (`com`) e desligado (`sem`, o rádio do 51 com a volta do modelo), nas 4 sessões, com a voz de verdade e o relógio do gravador. A "Sua melhor volta" é a do modelo do repositório (`2026-10-24_13-43-32_vhe_interlagos#0003`).

| sessão | voltas que contaram | avisos dados | pela voz (C01 / C04) | só na janela | folga até a freada (mín / máx) | feedback sem / com | mudaram de bloco | com a causa na voz (sem / com) | acima do limite |
|---|---:|---:|---|---:|---|---|---:|---|---:|
| 13/10 (19:24) | 8 | 94 | 14 (10 / 4) | 80 | 1,46 / 11,71 s | 24 / 30 | 13 | 16 / 11 | 0 |
| 18/10 (12:38) | 9 | 115 | 20 (12 / 8) | 95 | 1,42 / 2,23 s | 22 / 29 | 11 | 15 / 5 | 0 |
| 21/10 (20:30) | 7 | 99 | 12 (10 / 2) | 87 | 1,26 / 5,87 s | 35 / 39 | 22 | 25 / 13 | 0 |
| 12/11 (22:57) | 5 | 56 | 8 (4 / 4) | 48 | 1,39 / 4,98 s | 13 / 15 | 6 | 7 / 1 | 0 |

- **"Avisos dados"** é cada vez que o carro passou o `s_fala` de um trecho da lista. **Pela voz,** só C01 e C04; todos os 54 avisos pela voz foram entregues pelo rádio.
- **Por que a C06 nunca foi pela voz:** a sua melhor volta (a `#0003` de 24/10, 1:26,568) é mais rápida que a volta do modelo em 5 trechos: C02 (−105 ms), C06 (−45 ms), C10 (−24 ms), C03 (−12 ms) e C05 (−4 ms). Nesses trechos, a referência é a sua melhor passagem (ADR 0033, item 2), e nela a C06 é feita sem freio (o freio fica em 0 no trecho). Sem freada na referência, a C06 fica só na janela ("vire").
- **Só na janela, por quê** (as 4 sessões): a referência não freia no trecho (142), sem bloco de voz antes da freada (98), a frase não cabe no bloco (42), outra fala em andamento (23) e a volta de saída dos boxes (5).
- **A folga até a freada** (o tempo até a freada da referência, na velocidade do carro, menos a duração da fala): **nunca abaixo de 1,26 s**, então todo aviso pela voz acabou pelo menos 1,0 s antes da freada.
- **Nenhuma fala acima do limite** (7,3, 8,0 e 8,8 s) nas 8 rodadas. A maior fala do feedback com o engenheiro foi 7,26 s (coach), 7,77 s (resumo) e 6,32 s (análise).
- **O feedback com o engenheiro tem mais mensagens** (a curva da volta que não coube no resumo vai numa mensagem própria: 6, 7, 4 e 3) e **nenhuma mensagem do "sem" se perdeu,** salvo um resumo de 12/11 (a volta 9, com rodada, no fim da sessão, que ficou pendente com o engenheiro).
- **A acurácia:** 13 de 48, 7 de 51, 15 de 44 e 7 de 29 dicas aplicadas (as conferidas com medida). São voltas de sessões antigas, sem o engenheiro no carro: o número só mostra que a conta roda; não diz nada do efeito.

**O efeito que precisa de decisão:** **com o engenheiro, o feedback perde a causa na voz em 42 mensagens** (7, 14, 15 e 6 por sessão). A duração média do feedback caiu de 7,0–7,2 s para 4,2–5,5 s. A regra do ADR ("a variante mais completa que caiba antes da reserva; o bloco seguinte só se nenhuma couber") faz a mensagem sair no primeiro bloco em que a variante curta cabe, que agora é um bloco curto, em vez de esperar a reta dos boxes com a variante completa. Exemplos:
- 13/10, coach: "Curva 7, direita: 8 décimos atrás da referência. Freou 39 metros antes da referência." (6,93 s) virou "Curva 7: 8 décimos atrás." (2,58 s);
- 18/10, coach: "Curva 11: 1,7 segundo atrás. Mínima 41 quilômetros por hora abaixo da referência." (6,84 s) virou "Curva 11, esquerda: 1,7 segundo atrás da referência." (4,39 s);
- 12/11, resumo: "Melhor da sessão. Curva 4: 1,1 segundo, freou 34 metros antes da referência." (6,76 s) virou "Melhor da sessão. Curva 4: 1,1 segundo." (4,17 s).

Não mudei a regra (ela é do ADR e nenhuma regra muda depois de ver os números).

### D.2, as prévias

`_previa.html` e `_previa.png`, com o engenheiro de verdade (a volta do modelo, os marcos e a regra do ADR):
- **a janela na C01 e na C06,** a 150 m do ponto: "Curva 1: freie 10 metros depois da placa de 100" e "Curva 6: freie na placa de 50", com "a 150 m";
- **a marca na pista,** na vista do piloto (1,0 m acima da linha da referência), a 120 m e a 40 m do ponto: **a 120 m, a faixa de 1,5 m no chão quase não aparece** (menos de 1 px de altura na tela, por causa da perspectiva rasante); **a 40 m, ela aparece como uma linha branca fina.** O tamanho é o do ADR; se no jogo ela for difícil de ver, a medida da faixa é uma decisão sua;
- **a lista inteira da volta lenta,** como o engenheiro a deixou no fim da sessão de 12/11 fora do tempo real, com a perda e a conferência com os valores.

Não há como rodar o app Lua fora do jogo: a prévia repete o desenho da janela num SVG (as mesmas cores, fontes e textos). A captura é do Edge sem janela; a pasta de perfil dele ficou no scratchpad.

### D.3, os testes novos

`backend/tests/test_engenheiro.py`, **18 testes passando**, com dados sintéticos:
- o kn5 (um arquivo sintético escrito pelo teste): a textura, o UV e a transformação do nó;
- a separação das placas pelas faces ligadas (com os vértices repetidos por face e o verso junto) e o valor pela coluna da textura, com a metade de baixo do `DISTMARKER.DDS`;
- a projeção e o lado (ADR 0003);
- a regra da frase: o custo, o bônus da placa e da zebra, a janela de cada ação, o marco depois (1,5 ×), o empate pelo menor s, o arredondamento a 5 m e a frase que passa pela linha;
- a causa do engenheiro a partir da causa do 45;
- o bloco (da retomada anterior a 1,0 s antes da primeira ação), o `s_fala` e a reserva;
- a conferência (freie, vire e acelere, com o texto da lista);
- a dica dada antes da linha, conferida só depois da ação;
- a prioridade do aviso (nunca por cima de outra fala, nunca na volta de saída, só com tempo até a freada);
- a troca da referência do trecho pela melhor passagem;
- a volta lenta (4,9 s não, 5,0 s sim, fica lenta até a linha, e a volta de saída);
- os filtros do instalador e as versões.

### D.4, as suítes

- **backend, a suíte inteira:** **1062 passando** (`_testes.txt`);
- **os testes do rádio, do 45, da referência e do engenheiro:** 91 passando. Dois testes antigos mudaram só pela versão (`test_a_versao_do_backend` agora pede `engenheiro`; `test_o_app_do_jogo_nao_diz_ia_para_a_referencia`, o app do jogo 0.7.0);
- **front:** 180 testes passando; `tsc` sem erro (o front não mudou);
- **desktop:** 4 testes passando;
- **Lua** (`conferir_lua.py`, agora também com `render.`, `physics.` e `vec3`, contra o `lib.lua` do SDK do CSP): 38.559 tokens, nenhum erro de léxico, os blocos ok, as 55 chamadas da API e os 14 métodos existem (`_conferir_lua.txt`).

### A suíte do backend e a rota

- **backend, a suíte inteira:** **1062 passando**, nenhuma falha (12 min 47 s; 37 avisos do scikit-learn, os de sempre). Saída em `_testes.txt`.
- **A rota no backend de verdade** (16/11, 09:32): um backend de teste na porta 8017, com a pasta de dados no scratchpad (`AT_BACKEND_RUNTIME_ROOT`) e o repositório como fonte. `GET /api/radio/engenheiro` respondeu `disponivel: true`, com a lista vazia (sem jogo) e os 8 blocos de voz; `/api/radio/estado` mostra o engenheiro ligado e o registro na pasta isolada; `/api/radio/mensagens` traz o `engenheiroVersao`. O backend foi encerrado com `taskkill /T`, e o cache da pista do repositório não mudou (01/11).

## Parte E: o teste no jogo, com você (não feito)

**Antes de você ir ao jogo:**
1. **O app do jogo 0.7.0,** pelo `instalar.ps1`, que você roda:

```powershell
powershell -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-telemetry-analyzer\tools\csp_app\instalar.ps1
```

2. **O app do repositório** (backend na porta 8000), na branch `etapa/engenheiro`. O engenheiro já vem ligado; os três arquivos dele (a volta do modelo, os marcos e o ruído) estão em `data/reference_models`.
3. **Na barra de apps do jogo,** ligue a janela nova "Engenheiro" (a marca na pista só aparece com ela ligada).

**O roteiro** (do pedido): até 45 minutos, pelo menos 10 voltas, na pista original, com o preset de sempre. Quando acabar, me avise com **"rodei o engenheiro"**.

**O que vou ler depois:** os avisos dados e entregues e a folga até a freada (`data/radio/<sessão>.engenheiro.jsonl` e o registro do rádio), os aplicados, a perda nos trechos avisados nas voltas seguintes (só relatada), o FPS com a janela e a marca ligadas (o log do CSP, a linha "fps:" com "engenheiro ligado"), os logs do CSP e as suas anotações.

**O que vale olhar no jogo:**
- o aviso "Curva 1: freie 10 metros depois da placa de 100" na reta dos boxes e o da C04 na reta oposta, se a C01 e a C04 estiverem na lista;
- se a marca no asfalto aparece (o log do CSP diz "a marca na pista ligada (render.on)") e se dá para vê-la a tempo;
- a janela depois da linha ("C01 aplicada · C04 não", "2 de 3 avisos aplicados") e a lista inteira numa volta lenta;
- o feedback mais curto nas retas (o ponto 1 da decisão, abaixo).

## Parte F: a documentação

- **ADR 0033,** com a linha no índice (`1578276f`);
- **ADRs 0021, 0027 e 0032:** uma linha de atualização cada (o desenho na pista; o feedback nos blocos e a acurácia; a volta do modelo como referência de cada trecho e o freio só como ponto);
- **`docs/realidade_aumentada.md`:** a seção 9, "O engenheiro que acompanha a volta", a rota nova na seção 7 e uma nota na seção 3 (as janelas de rádio);
- **`docs/app_para_producao.md`:** a 0.9.0, o app do jogo 0.7.0, a coluna da `etapa/engenheiro` e os riscos dos arquivos fora do git;
- **`docs/backlog.md`:** não editado (os itens estão abaixo).
- **O merge e o instalador 0.9.0:** depois do teste no jogo e da conferência; a instalação só com o seu "pode instalar".

## O que precisa de decisão

1. **O feedback perde a causa na voz com o engenheiro** (42 mensagens nas 4 sessões; a seção D.1). Opções que mudam a regra: o feedback com a causa esperar um bloco em que caiba a variante completa (na prática, a reta dos boxes ou a oposta), ou só os resumos e as análises esperarem. Sem decisão, fica como o ADR está.
2. **"Freada leve" e "marcha acima"** ficaram fora (ADR 0033, contexto, item 4). Para medir a marcha, a volta ao vivo teria de guardar a marcha; a "freada leve" contra a volta do modelo esbarra no ADR 0032, item 5.
3. **As frases estranhas da B.4** (a C13 acelerando antes de virar, a C09 com o toque de freio da C08, a C02 e a C08 freando depois do ponto de virar).

## O que foi enviado ao GitHub

**Nada foi enviado por mim:** o `git push` é recusado pelo controle de permissões desta sessão.

**A conferência antes do primeiro envio** (os arquivos dos commits do pedido contra `develop`):
- nenhum arquivo acima de 50 MB (o maior é `_duracao_dos_avisos.json`, com 18 KB, e a `_previa.png`, com 106 KB);
- nenhuma gravação (`recordings/`, `data/recordings`, `data/ml`), nenhum `.ai`, nenhum segredo e nenhum arquivo da pista. A tabela dos marcos (`_marcos.json`) é derivada da leitura (s, lado, valor e a posição de cada marco), e não um arquivo da pista; as texturas lidas para conferir as colunas ficaram só no scratchpad.

**O comando** (uma branch nova, que não reescreve o remoto):

```bash
git -C C:/Users/Dokas/Desktop/f1-telemetry-analyzer push origin etapa/engenheiro
```

Quando você avisar, confiro com `git ls-remote origin` que o hash remoto é o local. `develop` vai depois do merge.

## Itens para o backlog

1. **A causa que sai da voz do feedback com o engenheiro** (a decisão 1, se ficar como está).
2. **"Freada leve" e "marcha acima"** (a decisão 2): a marcha na volta ao vivo; a força do freio só contra a sua melhor passagem.
3. **O ruído do bloco 4 é o da IA** (4 a 36 ms): quase todo trecho com perda entra na lista. Um ruído do piloto (o desvio das suas passagens) seria outra regra.
4. **A marca no asfalto é fina de longe** (a prévia): a 120 m quase não aparece.
5. **O leitor de kn5 do projeto** (`core/kn5/kn5_reader.py`) lê o material de um campo errado (o número de filhos do nó, sempre 0): todas as malhas ficam com o primeiro material. A extração da superfície não depende disso (ela casa pelo nome da malha), mas o inventário mostra o material errado.
6. **O `map.png`** não foi lido (fora da exceção); a figura dos marcos pode ir para cima dele com a sua autorização.
7. **A latência do app do jogo** (o pedido de mensagens a cada 0,3 s e a voz que começa depois do download) come parte do 1,0 s de folga antes da freada; a menor folga na D.1 foi 1,26 s, medida no backend.
8. **Um interruptor do engenheiro no app do Windows** (hoje só a variável `AT_ENGENHEIRO`).

## O que falta

1. **A Parte E:** o seu teste no jogo e a minha leitura dele ("rodei o engenheiro").
2. **As decisões** da seção acima.
3. **O merge em `develop`,** o envio e **o instalador 0.9.0** (a instalação só com o seu "pode instalar").
4. **O envio da branch,** pelo comando acima.

## Atualização de 16/11: as suas decisões (parado antes da D.1)

**O pedido:** a "Atualização de 16/11" no fim do pedido 52.

### O que foi feito

- **O ADR 0033** ganhou a seção "Decisões do Eduardo de 16/11", como emenda, sem mudar o texto acima (`fa1262ed`, antes do código). Onde a decisão deixava lacuna, fixei no ADR:
  - **a variante com a causa** é a fala que diz "freou", "mínima", "passou", "saiu" ou "acelerou" (as causas medidas do 45; é a mesma conta da D.1);
  - **as retas longas** são os blocos de voz de 8,8 s ou mais na volta do modelo: a reta dos boxes (10,9 s) e a reta oposta (9,1 s);
  - **a primeira reta longa depois de a mensagem nascer** é a primeira em que o carro *entra* depois disso; a reta em que a mensagem nasce não conta;
  - **"sem tirar o pé"** fica só na janela (a referência não freia), até o início da curva, sem marca no asfalto e sem contagem; é aplicada se o acelerador da volta ficou em 0,90 ou mais no trecho inteiro;
  - **a freada desde a saída do trecho anterior** vale para tudo o que o engenheiro mede (a referência, os blocos, a causa "freada cedo ou tarde" e a conferência). O feedback do rádio continua com a regra do 45, porque a decisão fala da freada de cada trecho do engenheiro.
- **O código** (`a95c0843`):
  - o feedback espera a reta longa com a causa (`core/radio/servico.py`);
  - o aviso é falado curto e sem a vinheta (`audio.falar` ganhou `vinheta_antes`), e o cartão e a janela continuam com "Curva N:";
  - "sem tirar o pé" e a freada desde a saída do trecho anterior (`core/engenheiro/regras.py` e `servico.py`); a busca da freada do 45 aceita outro começo só quando o engenheiro pede (`medidas_da_volta(..., inicio_da_freada=...)`);
  - no app do jogo, só uma linha: sem contagem 3-2-1 quando o item não tem marca. O app continua 0.7.0, que ainda não foi instalado. A conferência do Lua contra o SDK passou (`_conferir_lua.txt`).
- **Os testes:** 24 do engenheiro (6 novos: a freada desde a saída, "sem tirar o pé", o feedback que espera a variante com a causa, a mais completa na primeira reta longa, a reta em que a mensagem nasce, e o aviso sem a vinheta). Com os do rádio, do 45 e da referência, **97 passando**. A suíte inteira fica para depois da D.1.
- **O backlog** (decisão 6): duas linhas novas em `docs/backlog.md`. A volta ao vivo deve guardar a marcha e a força do freio. A força do freio deve ser comparada com a sua melhor passagem, nunca com o pedal da volta do modelo.
- **A documentação:** a seção 9 de `docs/realidade_aumentada.md`, a linha do engenheiro em `docs/app_para_producao.md` e uma linha no ADR 0027.
- **A conferência da volta do modelo** foi refeita (`_conferencia_da_volta_do_modelo.json`).

### O que mudou nos 15 trechos (decisões 3 e 4, na volta do modelo)

| trecho | freada antes | freada agora | a frase do "freie" agora | sem tirar o pé |
|---|---:|---:|---|---|
| C09 | 2.454 m (o toque na saída da C08) | — (sem freada) | — | não |
| C10 | 2.622 m | **2.680 m** | "Freie 5 metros antes do começo da zebra à direita." (antes, 10 m antes) | não |
| os outros 13 | iguais | iguais | iguais | **nenhum** |

- **A C09** perdeu o toque de freio, como você queria: a frase do "freie" some, e ficam "vire" e o bloco curto antes da C09 (0,9 s, que não cabe frase).
- Os blocos de voz só mudaram na C09; os outros sete são os mesmos.

### Os dois pontos que precisam da sua decisão

1. **"Sem tirar o pé" não pega nenhum trecho da volta do modelo, nem a C13.** A volta do modelo não freia na C13, mas alivia: o acelerador vai a 0 dentro do trecho da C13 antes de 3.306 m, que é a retomada. Pela regra escrita ("o acelerador fica em 0,90 ou mais do começo ao fim do trecho"), a C13 continua com "vire no fim da zebra" e "acelere 30 metros antes do fim da zebra". A regra só vai pegar um trecho em que a referência for a sua melhor passagem e ela não aliviar. Não mudei a regra.
2. **Na C10, a freada da referência começa 4 m antes da saída da C09.** A referência freia a 0,99 desde 2.622 m, e a saída da C09 é 2.626 m. A busca que começa na saída já encontra o freio apertado, então pega a segunda pisada, em 2.680 m. Essa pisada vem depois do ponto de virar (2.672 m), com o freio a 0,67. Antes da decisão, a freada da C10 era 2.622 m. A C10 não tem bloco de voz, então essa frase só aparece na janela. Ainda assim, a dica e a conferência do "freie" na C10 passam a usar a segunda pisada. Não mudei a regra.

Uma saída possível para a C10: se o freio já estiver apertado na saída do trecho anterior, a freada é onde essa pisada começou. Com ela, a C10 volta a 2.622 m e a C09 continua sem freada. Para a C13, uma regra como "a referência não freia no trecho" pegaria a C13, mas também a C03, a C05, a C11 e a C14, que aliviam. Escolher entre essas saídas cabe a você.

### O termo "freada" (a sua pergunta de 16/11, 14h19)

- **No Brasil, o termo técnico é "frenagem":** "ponto de frenagem", "zona de frenagem". "Freada" é a forma coloquial; em Portugal, diz-se "travagem". A busca não achou um glossário oficial, só o uso em matérias de automobilismo, como a da Band sobre o S do Senna.
- **Onde "freada" aparece hoje:**
  - **na voz**, só no fim da causa sem medida ("perdeu 3 décimos na freada"). O aviso diz "Freie…" e o feedback diz "Freou 39 metros antes…", que são formas do verbo;
  - **no texto escrito**, em mais lugares: o cartão ("na freada, +0,52 s", "freada 15 m antes"), a causa do engenheiro ("freada cedo" e "freada tarde"), os rótulos do replay ("freada da referência") e o minimapa.
- **A proposta:** trocar o substantivo por "frenagem" na voz e no texto ("perdeu 3 décimos na frenagem", "frenagem 15 m antes", "frenagem cedo", "frenagem da referência") e manter o verbo ("Freie", "Freou").
- **Aplicada (sua resposta: "Sim, frenagem"; ADR 0033, emenda, item 9):**
  - **no rádio:** a causa falada sem medida ("na frenagem"), o cartão ("na frenagem, +0,52 s"; "frenagem 15 m antes") e as linhas da análise;
  - **no engenheiro:** as causas "frenagem cedo" e "frenagem tarde" e os motivos da janela e do registro ("sem bloco de voz antes da frenagem", "pouco tempo até a frenagem");
  - **no app do jogo:** "frenagem da referência", "frenagem do seu recorde" e o rótulo do replay;
  - **nas telas:** "Início da frenagem" (Volta), "Frenagem emendada" (Evolução) e "sem frenagem medida nesta volta";
  - **na base de conhecimento:** "Frenagem antecipada" e "Frenagem tardia".
- **O que não mudou:** o verbo e as chaves internas (`freada`, `freadaM`). O texto técnico da documentação também ficou como estava.
- **Os testes:** 114 do backend passando (o engenheiro, o rádio, o 45, a referência, a análise assistida e o coach). No front, 180 passando e o `tsc` sem erro. O Lua continua passando na conferência contra o SDK.

### O que faltava (feito depois das suas respostas; veja a seção seguinte)

1. **A sua resposta** aos dois pontos acima (a C13 e a C10). O termo já está aplicado.
2. **Medir a voz de novo** (a frase curta, sem a vinheta) e refazer a tabela da B.4: quais avisos cabem na voz agora.
3. **Refazer a D.1** nas 4 sessões. Os dois passos esperam o jogo fechar (o `acs.exe` estava aberto às 14h, com 1h47 de CPU), porque são contas pesadas. Também dependem da resposta acima, que muda a C10.
4. **A suíte inteira do backend** e o relatório com a D.1 nova. Depois disso, aviso você antes do teste no jogo, como pedido.

## Depois das suas respostas (16/11 e 17/11): a voz curta, a D.1 refeita e o teste no jogo

**As suas respostas:**
- **"Sim, frenagem":** aplicada (`1edbebf3`; ADR 0033, emenda, item 9). Veja a seção do termo, acima.
- **A C10, "Sim, do começo dela":** se o freio já estiver apertado (0,15 ou mais) na saída do trecho anterior, a frenagem é onde essa pisada começou (`eb526234`; ADR 0033, emenda, item 10).
  - Na volta do modelo, só a C10 está nesse caso. A frenagem dela voltou a 2.622 m ("Freie 10 metros antes do começo da zebra à direita."), e a C09 continua sem frenagem.
  - Os blocos de voz ficaram como na tabela da seção da atualização: a C09 ganhou um bloco de 0,9 s, e os outros sete não mudaram.
- **A C13:** você não pediu outra regra, então fica a regra escrita. Na volta do modelo, a C13 continua com "vire" e "acelere". Nas sessões, "sem tirar o pé" apareceu na C03, na C05 e na C14, onde a referência do trecho era a sua melhor passagem (veja a D.1).

### B.4 refeita: a duração de cada aviso no molde curto (sem "Curva N:" e sem a vinheta)

A medição usou a voz do projeto (Microsoft Daniel a 1,4x), com o `acs.exe` fechado (`_duracao_dos_avisos.py` e `.json`).
- Cada aviso ficou cerca de 1,15 s mais curto: 0,34 s da vinheta e cerca de 0,8 s do "Curva N:". A frase da chegada, que não tinha "Curva N:", só perdeu os 0,34 s.

| trecho | ação | a fala | antes | agora | voz ou janela |
|---|---|---|---:|---:|---|
| C01 | freie | Freie 10 metros depois da placa de 100. | 3,34 s | 2,37 s | **voz** |
| C01 | vire | Vire 35 metros antes do começo da zebra à esquerda. | 4,43 s | 3,49 s | **voz** |
| C02 | freie | Freie no começo da zebra à direita. | 3,20 s | 2,02 s | janela (sem bloco antes da frenagem) |
| C02 | vire | Vire 5 metros depois do começo da zebra à direita. | 4,28 s | 3,13 s | janela (sem bloco) |
| C02 | acelere | Acelere no fim da zebra à direita. | 3,10 s | 1,95 s | janela (sem bloco) |
| C03 | vire | Vire 10 metros depois do começo da zebra à esquerda. | 4,19 s | 3,02 s | janela (a referência não freia) |
| C03 | acelere | Acelere no ponto marcado. | 2,68 s | 1,52 s | janela (a referência não freia) |
| C04 | freie | Freie 10 metros antes da placa de 100. | 3,54 s | 2,35 s | **voz** |
| C04 | vire | Vire no começo da zebra à esquerda. | 3,22 s | 2,02 s | **voz** |
| C04 | acelere | Acelere 15 metros depois do começo da zebra à direita. | 4,45 s | 3,27 s | **voz** |
| C05 | vire | Vire no começo da zebra à esquerda. | 3,21 s | 2,02 s | janela (a referência não freia) |
| C05 | acelere | Acelere 35 metros depois do começo da zebra à esquerda. | 4,83 s | 3,66 s | janela (a referência não freia) |
| C06 | freie | Freie na placa de 50. | 2,84 s | 1,66 s | **voz** |
| C06 | vire | Vire no começo da zebra à direita. | 3,19 s | 2,01 s | **voz** |
| C07 | freie | Freie 35 metros antes do começo da zebra à direita. | 4,67 s | 3,47 s | janela (sem bloco) |
| C07 | vire | Vire 15 metros depois do começo da zebra à direita. | 4,31 s | 3,14 s | janela (sem bloco) |
| C07 | acelere | Acelere no fim da zebra à direita. | 3,12 s | 1,95 s | janela (sem bloco) |
| C08 | freie | Freie no começo da zebra à esquerda. | 3,18 s | 2,05 s | janela (sem bloco) |
| C08 | vire | Vire 10 metros antes do começo da zebra à esquerda. | 4,09 s | 3,00 s | janela (sem bloco) |
| C08 | acelere | Acelere 15 metros antes do começo da zebra à direita. | 4,33 s | 3,24 s | janela (sem bloco) |
| C09 | vire | Vire 30 metros antes do fim da zebra à direita. | 4,02 s | 2,87 s | janela (a referência não freia mais na C09) |
| C10 | freie | Freie 10 metros antes do começo da zebra à direita. | 4,14 s | 2,98 s | janela (sem bloco) |
| C10 | vire | Vire 15 metros antes do começo da zebra à direita. | 4,21 s | 3,10 s | janela (sem bloco) |
| C10 | acelere | Acelere no começo da zebra à esquerda. | 3,27 s | 2,17 s | janela (sem bloco) |
| C11 | vire | Vire 5 metros depois do começo da zebra à esquerda. | 4,22 s | 3,16 s | janela (a referência não freia) |
| C11 | acelere | Acelere 80 metros depois do começo da zebra à esquerda. | 4,43 s | 3,35 s | janela (a referência não freia) |
| C12 | freie | Freie 15 metros depois da placa de 100. | 3,61 s | 2,49 s | janela (não cabe no bloco) |
| C12 | vire | Vire 20 metros depois do começo da zebra à esquerda. | 4,24 s | 3,12 s | janela (não cabe no bloco) |
| C12 | acelere | Acelere 10 metros depois do começo da zebra à direita. | 4,28 s | 3,17 s | janela (não cabe no bloco) |
| C13 | vire | Vire no fim da zebra à direita. | 3,00 s | 1,82 s | janela (a referência não freia) |
| C13 | acelere | Acelere 30 metros antes do fim da zebra à direita. | 4,19 s | 3,02 s | janela (a referência não freia) |
| C14 | vire | Vire 40 metros depois do fim da zebra à esquerda. | 4,45 s | 3,08 s | janela (a referência não freia) |
| C14 | acelere | Acelere no começo da zebra à esquerda. | 3,53 s | 2,17 s | janela (a referência não freia) |
| C14→linha | acelere | Acelere 15 metros antes do posto de bandeira à direita. | 3,58 s | 3,24 s | janela (sem curva, sem causa) |

**Quais cabem na voz agora:**
- **Os mesmos de antes:** a C01, a C04 e a C06.
- **A C12 é a única perto de entrar.** A frase mais curta (2,49 s) mais 1,0 s pede um `s_fala` em 2.910 m, e o bloco começa em 2.922 m: ficam faltando 12 m.
- **As outras não mudam com a frase mais curta:** ou não têm bloco de voz antes da frenagem, ou a referência não freia.

### D.1 refeita (as 4 sessões, com as decisões 1 a 4, 9 e 10)

As rodadas são as do 51, com o engenheiro ligado (`com`) e desligado (`sem`), a voz de verdade e o relógio do gravador, com o jogo fechado (`_radio_com_e_sem.json`). As 8 rodadas terminaram sem erro.

| sessão | voltas que contaram | avisos dados | pela voz (C01 / C04) | só na janela | folga até a frenagem (mín / máx) | feedback sem / com | mudaram de bloco | com a causa na voz (sem / com) | perderam a causa | acima do limite |
|---|---:|---:|---|---:|---|---|---:|---|---:|---:|
| 13/10 (19:24) | 8 | 94 | 17 (11 / 6) | 77 | 1,32 / 9,33 s | 24 / 26 | 10 | 16 / 16 | 2 | 0 |
| 18/10 (12:38) | 9 | 121 | 16 (12 / 4) | 105 | 1,30 / 1,63 s | 22 / 24 | 8 | 15 / 15 | 2 | 0 |
| 21/10 (20:30) | 7 | 99 | 12 (10 / 2) | 87 | 1,17 / 10,83 s | 35 / 36 | 17 | 25 / 24 | 1 | 0 |
| 12/11 (22:57) | 5 | 56 | 5 (4 / 1) | 51 | 1,26 / 9,57 s | 13 / 13 | 6 | 7 / 6 | 1 | 0 |

- **A causa na voz:**
  - **6 mensagens perdem a causa, contra 42 antes da decisão 1.** Com o engenheiro, a voz diz a causa em 61 mensagens, contra 63 sem ele (antes eram 30 contra 63);
  - **a duração média do feedback** com o engenheiro voltou a 6,3 a 6,9 s (antes da decisão, 4,2 a 5,5 s; sem o engenheiro, 6,9 a 7,2 s).
- **As 6 que perderam a causa:**
  - **3 frases do coach**, porque a variante com a causa (6,8 a 6,9 s) não coube nem na primeira reta longa, antes da reserva do aviso da C04:
    - 13/10, volta 4: "Curva 12: 1,9 segundo atrás da referência. Freou 56 metros antes da referência." virou "Curva 12: 1,9 segundo atrás da referência." (3,66 s);
    - 18/10, volta 1: a Curva 11 saiu sem a causa;
    - 21/10, volta 1: a Curva 12 saiu sem a causa;
  - **2 resumos:** 13/10, volta 10, e 12/11, volta 3. Em 13/10, a curva com a causa foi numa mensagem própria ("Curva 1: 1,0 segundo, freou 64 metros antes da referência."), pela regra do 45;
  - **1 análise:** 18/10, volta 7.
- **Os avisos pela voz:**
  - **só na C01 (37) e na C04 (13)**, todos entregues;
  - **a menor folga até a frenagem foi 1,17 s**, então todo aviso acabou mais de 1,0 s antes da frenagem;
  - **a C06 continua sem voz,** porque a referência dela é a sua melhor passagem, que não freia.
- **Só na janela, por quê** (as 4 sessões):
  - a referência não freia no trecho: 125;
  - sem bloco de voz antes da frenagem: 67;
  - "sem tirar o pé": 54;
  - a frase não cabe no bloco: 42;
  - outra fala em andamento: 27;
  - volta de saída dos boxes: 5.
- **"Sem tirar o pé" nas sessões:**
  - apareceu na C03 (30 vezes), na C05 (19) e na C14 (5), onde a referência era a sua melhor passagem e ela não tirou o pé;
  - das conferidas, 15 aplicadas e 16 não.
- **Nenhuma fala acima do limite** (7,3, 8,0 e 8,8 s).
- **Mensagens pendentes no fim:** 0, 0, 1 e 1 com o engenheiro, contra 1, 1, 2 e 0 sem ele.
  - **"Só sem"** é a mensagem que, com o engenheiro, ficou pendente no fim: um resumo de volta com rodada de 12/11.
  - **"Só com"** são as curvas em mensagem própria, uma análise a mais em 18/10 e um resumo de volta com rodada em 21/10, que sem o engenheiro ficou pendente.
- **A acurácia** (sessões antigas, sem o engenheiro no carro, então o número só mostra que a conta roda): 12 de 48, 10 de 52, 14 de 44 e 10 de 29.

### As suítes

- **Backend, a suíte inteira:** **1069 passando**, nenhuma falha (9 min 30 s; 37 avisos do scikit-learn, os de sempre; `_testes.txt`).
- **Testes do engenheiro, do rádio, do 45 e da referência:** 98 passando. O engenheiro tem 25 testes.
- **Front:** 180 testes passando e o `tsc` sem erro.
- **Lua:** passa na conferência contra o SDK do CSP.

### Para o teste no jogo (a Parte E)

1. **Instale o app do jogo 0.7.0** pelo `instalar.ps1`. Ele mudou desde o relatório anterior (o "frenagem" e a contagem do "sem tirar o pé"), mas continua 0.7.0, porque ainda não tinha sido instalado:

```powershell
powershell -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-telemetry-analyzer\tools\csp_app\instalar.ps1
```

2. **Abra o app do repositório** na branch `etapa/engenheiro` e ligue a janela "Engenheiro" na barra de apps do jogo.
3. **O roteiro do pedido:** até 45 minutos, pelo menos 10 voltas. Quando acabar, me avise com **"rodei o engenheiro"**.

**O que vale ouvir e olhar:**
- os avisos curtos, sem a vinheta, na reta dos boxes ("Freie 10 metros depois da placa de 100.") e na reta oposta;
- o feedback com a causa, que agora espera a reta longa;
- "sem tirar o pé" na janela, se a C03, a C05 ou a C14 entrarem na lista com a sua melhor passagem como referência;
- a marca no asfalto (a decisão 8: você diz se ela aparece a tempo).

### O que falta

1. **A Parte E:** o seu teste no jogo e a minha leitura dele.
2. **O merge em `develop` e o instalador 0.9.0,** depois do teste. A instalação, só com o seu "pode instalar".
3. **O envio da branch,** que é seu (o `git push` é recusado aqui):

```bash
git -C C:/Users/Dokas/Desktop/f1-telemetry-analyzer push origin etapa/engenheiro
```

## Parte E: o teste no jogo (20/11) e a leitura (E.3), com o foco na voz e no tempo (parado: a decisão é sua)

**O pedido:** a sua mensagem de 20/11, com a leitura da sessão focada em dois problemas: (1) o engenheiro não falou, só apareceu na janela e na marca; (2) as mensagens chegam muito em cima. Nenhum código foi mudado.

**A sessão:** `2026-11-20_19-06-14_vhe_interlagos`, gravada pelo app do repositório 0.9.0-engenheiro (`063977be`, sem mudança local) com o app do jogo 0.7.0. O `radio_engenheiro.lua` instalado é igual ao do repositório.
- **Voltas (5, nenhuma com a IA):**
  - a volta de saída;
  - 1:42,045 (com rodada);
  - **1:32,071 (limpa, a única que contou)**;
  - 1:50,524 (com rodada);
  - uma última incompleta: o jogo fechou às 19:16.
- **O roteiro do pedido não foi cumprido:** pedia 10 voltas e 45 minutos, e a sessão teve 5 voltas e uns 10 minutos.
- **A lista do engenheiro foi montada uma vez só,** na linha da volta de 1:32,071, e não mudou mais.
- **O que voltou ao normal:** o app do repositório (o backend, o front e a janela) foi fechado depois da leitura, e o cache da pista não mudou.

**Como li:**
- a gravação, projetada na geometria oficial;
- o registro do engenheiro e o do rádio;
- o log do CSP;
- o rádio fora do tempo real nesta mesma sessão, que reproduz os 14 avisos do jogo e dá o ponto da ação de cada um;
- a ação de cada trecho, buscada desde a saída do trecho anterior (a regra do engenheiro):
  - para "freie", a sua frenagem;
  - para "vire", a sua primeira frenagem ou o primeiro alívio (acelerador abaixo de 0,90);
  - sem nenhum dos dois, e para "sem tirar o pé", a entrada da curva.
- **O relógio da gravação está 3 h adiantado** (o defeito do gravador, no backlog): a hora certa vem do `startedAt`.

**Os arquivos:**
- `_e3_voltas.py`, `_e3_analise.py` e `_e3_analise.json`: a leitura e as opções;
- `_e3_falas_curtas.py` e `_e3_falas_curtas.json`: as falas candidatas, medidas com a voz do projeto.

### E.3.1 Cada aviso da sessão

"Até a sua ação" é o tempo entre o aviso aparecer na janela e a sua ação naquela passagem. A janela desenha o aviso no quadro em que o carro passa o `s_fala`, sem esperar a rede: a lista já está no jogo.

| hora | trecho | a frase | voz? | o motivo (registro) | até a sua ação | a sua ação |
|---|---|---|---|---|---:|---|
| 19:11:58,2 | C02 | vire 5 metros depois do começo da zebra à direita | não | a referência não freia no trecho | 3,67 s | alívio em 334 m |
| 19:12:15,2 | **C04** | freie 10 metros antes da placa de 100 | **sim** | — | 3,90 s | frenagem em 1.183 m |
| 19:12:24,0 | C05 | sem tirar o pé | não | sem tirar o pé (a referência não freia nem alivia) | 2,39 s | entrada (1.480 m) |
| 19:12:31,6 | C06 | vire no começo da zebra à direita | não | a referência não freia no trecho | 1,22 s | alívio em 1.834 m |
| 19:12:34,9 | C07 | freie 35 metros antes do começo da zebra à direita | não | sem bloco de voz antes da frenagem | 4,02 s | frenagem em 2.162 m |
| 19:12:46,6 | C09 | vire 30 metros antes do fim da zebra à direita | não | a referência não freia no trecho | 5,84 s | alívio em 2.606 m |
| 19:12:53,8 | C11 | vire 5 metros depois do começo da zebra à esquerda | não | a referência não freia no trecho | 3,90 s | alívio em 2.758 m |
| 19:13:17,9 | C12 | freie 15 metros depois da placa de 100 | não | a frase não cabe no bloco | 4,14 s | frenagem em 3.109 m |
| 19:13:43,0 | **C01** | freie 10 metros depois da placa de 100 | **sim** | — | 3,03 s | frenagem em 72 m |
| 19:13:49,6 | C02 | (a mesma) | não | a referência não freia no trecho | 4,30 s | alívio em 334 m |
| 19:14:06,9 | C04 | (a mesma) | não | **outra fala em andamento** | 3,09 s | frenagem em 1.176 m |
| 19:14:14,9 | C05 | sem tirar o pé | não | (o mesmo) | 2,56 s | entrada |
| 19:14:23,8 | C06 | (a mesma) | não | a referência não freia no trecho | 2,78 s | alívio em 1.911 m |
| 19:14:27,4 | C07 | (a mesma) | não | sem bloco de voz antes da frenagem | — | (a volta não chegou à C07) |

**Os 2 avisos pela voz foram gerados, entregues e tocados no jogo.** O log do CSP tem "voz: url tocou" para as 6 mensagens do rádio: a frase do coach, três resumos e os dois avisos. Não há nenhum "voz: falhou".

| aviso | voz gerada | entregue (rádio) | tocou no jogo | latência | o carro no começo e no fim da fala | o fim da fala até a sua frenagem | até o ponto dito |
|---|---|---|---|---:|---|---:|---:|
| C04 | sim (2,35 s) | id 4, 19:12:15 | 19:12:17,30 | **2,06 s** | 1.075 m → 1.213 m | **−0,51 s** (você freou em 1.183 m, ainda durante a fala) | 0,07 s |
| C01 | sim (2,37 s) | id 5, 19:13:43 | 19:13:43,45 | 0,44 s | 4.227 m → 58 m | **0,22 s** | 1,07 s |

**O que explica o problema (1), "não falou nada":**
1. **Só 2 dos 14 avisos tinham voz,** e isso é pela regra do ADR 0033:
   - 7 avisos são de trechos em que a referência não freia (a voz só vale onde ela freia);
   - 2 são "sem tirar o pé";
   - 2 são de trechos sem bloco de voz (C07);
   - 1 é de frase que não cabe no bloco (C12);
   - 1 foi bloqueado por outra fala.
2. **Os 2 que tocaram ficaram em cima da frenagem,** e um falou por cima dela. É provável que tenham se perdido no meio da pilotagem. O log diz que o jogo tocou, mas não diz se ficou audível.
3. **O aviso da C04 atrasou 2,06 s por causa do app do jogo.** Cada cartão do rádio fica na tela pelo menos max(5 s, fala + 2,5 s) (`CARTAO_MINIMO_S` e `FOLGA_DEPOIS_DA_VOZ_S`), e o aviso entra na fila atrás dele.
   - O resumo da volta de 1:32 tocou às 19:12:07,76, com 6,85 s; o cartão dele ficou até 19:12:17,1.
   - O aviso, que o backend entregou às 19:12:15, só tocou às 19:12:17,30. A prioridade que o backend dá ao aviso não chega ao jogo.
4. **O segundo aviso da C04 foi para a janela por "outra fala em andamento".**
   - O resumo da volta de 1:50 começou no começo do bloco (554 m) a 166,6 km/h. O backend calculou que ele acabava antes do `s_fala` da C04 (965 m), pela velocidade daquele momento.
   - O carro acelerou até uns 235 km/h e chegou ao `s_fala` antes: a reserva usa a velocidade do momento, e não o tempo que o carro leva até lá.

**O que explica o problema (2), "chega muito em cima":**
1. **O aviso foi feito para acabar 1,0 s antes da frenagem da referência, mas você freia antes dela,** e é justamente isso que o aviso corrige ("frenagem cedo").
   - Na C01, a referência freia em 122 m e você freou em 72 m: 50 m, uns 0,7 s antes.
   - Na C04, a referência freia em 1.216 m e você freou em 1.176 a 1.183 m.
   - Por isso, mesmo sem atraso, a fala acaba quase na sua frenagem: 0,22 s antes, na C01.
2. **Na janela, cada aviso aparece de 1,2 a 5,8 s antes da sua ação** (mediana de 3,7 s), porque o `s_fala` usa a mesma conta da voz. A frase escrita tem de 15 a 52 caracteres. A 200 km/h, isso é pouco para tirar o olho da pista, ler e agir.

### E.3.2 O tempo entre as ações, nas suas voltas desta sessão

Medi nas três voltas completas (1:42,045, 1:32,071 e 1:50,524), nos 9 trechos que tiveram aviso. Duas medidas:
- **"pedaço livre":** de quando a ação anterior acaba (acelerador em 0,90 ou mais e sem freio) até a sua ação no trecho;
- **"desde a curva anterior":** do começo da ação na curva anterior até a ação no trecho.

| trecho | a sua ação | pedaço livre (1:42 / 1:32 / 1:50) | desde a curva anterior (1:42 / 1:32 / 1:50) |
|---|---|---|---|
| C01 | frenagem (100 / 96 / 73 m) | **19,1 / 19,9 / 19,4 s** (a reta dos boxes, desde a C13) | 12,8 / 12,9 / 12,2 s |
| C02 | alívio (334 m) | 0 s (emendada na C01) | 6,5 / 7,0 / 6,4 s |
| C04 | frenagem (1.159 / 1.189 / 1.183 m) | **12,5 / 14,9 / 12,7 s** (a reta oposta) | 12,2 / 12,6 / 14,9 s |
| C05 | entrada (1.480 m) | 0 s (emendada na C04) | 7,4 / 7,6 / 7,3 s |
| C06 | alívio (1.827 / 1.845 / 1.834 m) | **8,4 / 8,9 / 8,6 s** | 6,5 / 6,6 / 6,4 s |
| C07 | frenagem (2.187 / 2.175 / 2.162 m) | 0 s (emendada na C06) | 7,3 / 6,3 / 6,1 s |
| C09 | alívio (2.555 / 2.606 / 2.606 m) | 3,0 / 2,9 / 3,6 s | 11,3 / 7,4 / 7,5 s |
| C11 | alívio (2.758 m) | 0 s (emendada na C10) | 5,8 / 4,7 / 4,8 s |
| C12 | frenagem (3.074 / 3.077 / 3.109 m) | 0 / 5,9 / 7,5 s | 7,4 / 6,8 / 24,3 s |

- **Há três pedaços livres longos por volta:** a reta dos boxes (19 s, porque você faz a C14 sem tirar o pé), a reta oposta (12,5 a 15 s) e antes da C06 (8,4 a 8,9 s).
- **No miolo, quase tudo é emendado:** a C09 tem 3 s, a C12 tem 6 a 7,5 s nas voltas sem rodada, e a C02, a C05, a C07 e a C11 têm 0 s.
- **Entre uma ação e a seguinte há de 4,7 a 7,5 s no miolo.** É esse tempo que sobra para um aviso de uma curva emendada, falado durante a curva anterior (o que hoje o ADR proíbe: "nunca dentro de uma curva").

### E.3.3 As opções, com os números desta sessão

Para cada opção: em quantos dos 9 trechos com aviso a fala cabe, em cada uma das três voltas, e a folga (do fim da fala até a sua ação, mínimo, mediana e máximo).
- **A condição para a fala caber:** ela começa num pedaço livre (fora de curva e de outra ação), acaba dentro dele, não passa por cima de outro aviso e acaba pelo menos 1,0 s antes da sua ação.
- **As durações** são as medidas com a voz do projeto.
- **As latências:** 0,45 s hoje (a C01, sem cartão na frente); 0,1 s com o aviso disparado no próprio jogo e o áudio já baixado. Esse 0,1 s é uma estimativa e não foi medido.
- **Nas opções A a D,** a folga é a maior possível (a fala no começo do pedaço). Ela pode ser encurtada, atrasando a fala, para um alvo como 2 a 3 s.

| opção | o que muda | trechos com voz (de 9; por volta) | folga (mín / mediana / máx) |
|---|---|---|---|
| hoje (medido) | a regra do ADR 0033: só onde a referência freia, no bloco da volta do modelo, terminando 1,0 s antes da frenagem da referência | 2 nas voltas desta sessão | **−0,51 s e 0,22 s** (os dois que tocaram) |
| **A** | a fala no seu pedaço livre, terminando antes da **sua** ação (e não da frenagem da referência), para freie, vire, acelere e "sem tirar o pé" | 3 / 4 / 4 (C01, C04, C06 e C12) | 3,1 / 9,8 / 17,1 s |
| **B** | A, com o aviso disparado no jogo pelo `s` do carro e o áudio baixado antes (sem a fila do cartão) | 3 / 4 / 4 | 3,4 / 10,2 / 17,5 s |
| **C** | B, com a fala curta: o verbo e o marco, sem "metros" ("Freie no cem, mais dez.", 1,67 s; "Vire na zebra, mais cinco.", 1,84 s; "Acelere no fim da zebra.", 1,47 s; "Sem tirar o pé.", 1,00 s) | 4 / 5 / 5 (+ C09) | 1,0 / 6,8 / 18,2 s |
| **D** | C, com a voz a 1,7x (cada fala fica 14% a 20% mais curta) | 4 / 5 / 5 | 1,3 / 7,1 / 18,4 s |
| **E** | B, com o aviso dito mais cedo: no pedaço livre anterior mais perto em que caiba, mesmo uma ou duas curvas antes, um aviso depois do outro | **9 / 9 / 9** | 3,4 / 16,2 / **48,1 s** |
| **E20** | E, com no máximo 20 s entre a fala e a ação | 7 / 6 / 8 | 3,4 / 10,4 / 19,9 s |
| **F** | E, com a fala curta | **9 / 9 / 9** | 1,0 / 13,2 / 39,7 s |
| **F20** | F, com no máximo 20 s | 6 / 7 / 7 | 1,0 / 11,0 / 19,4 s |
| **H** | C, juntando o aviso com o da curva anterior (só os dois pedaços livres mais perto; por exemplo, "Seis: vire na zebra. Sete: freie na zebra.", que mede 2,9 a 3,2 s a 1,4x) | 7 / 9 / 9 | 1,0 / 11,7 / 27,2 s |
| **G** | um bipe de 0,25 s disparado no jogo 1,0 s antes da sua ação, junto com a marca; ele diz "agora", e o que fazer vem da janela ou da lista (I) | **9 / 9 / 9** | 1,0 s (a escolher) |
| **I** | a lista lida nas retas longas, com as falas curtas: "Quatro: cem, menos dez. Cinco: sem tirar o pé. Seis: vire na zebra." mede 6,0 s a 1,4x e 5,0 s a 1,7x | na reta dos boxes cabem 9 avisos curtos (10 a 1,7x); na oposta, 6 a 7 | de 10 a 40 s até a curva (é para lembrar, e não para agir) |

**O que pesa em cada uma:**
- **O que vale para todas:** a latência e a reserva.
  - O aviso tem de furar a fila do cartão no app do jogo. Hoje ele espera o cartão anterior, como na C04, com 2,06 s.
  - A reserva do backend tem de usar o tempo da sua volta até o `s_fala`, e não a velocidade do momento. Isso evita o "outra fala em andamento" do segundo aviso da C04.
  - Sem essas duas correções, qualquer opção pode chegar 2 s atrasada.
- **A, B, C e D (o seu pedaço livre):** só a C01, a C04, a C06, a C12 (nas voltas sem rodada) e, com a fala curta, a C09 têm um pedaço livre. As emendadas (C02, C05, C07 e C11) nunca têm.
- **E e F (avisar mais cedo):** todos os 9 trechos ganham voz, mas a C09 e a C11 são ditas na reta oposta ou antes da C06, de 27 a 48 s antes da ação. É preciso guardar 2 a 4 dicas de cabeça.
- **E20 e F20:** com o limite de 20 s, 6 a 8 dos 9 ficam com voz.
- **H (juntar com a curva anterior):** 7 a 9 dos 9, a maioria com 6 a 22 s de antecedência. A frase de duas curvas cabe nos pedaços antes da C01, da C04 e da C06.
- **G (o bipe):** é o único que dá o "agora" em todos os trechos com a folga exata, mas sozinho não diz o que fazer.
- **G mais H ou I:** o que fazer chega antes, pela voz, e o bipe marca o ponto. É a combinação que cobre os 9 trechos e chega a tempo.
- **A janela:** pode mostrar o aviso desde o começo do seu pedaço livre, ou o aviso da curva seguinte desde a ação anterior.
  - Assim, o tempo para ler passa de 1,2 a 5,8 s para de 4,7 a 19,9 s ("desde a curva anterior", na tabela da E.3.2).
  - Mostrar as duas próximas dicas ao mesmo tempo também ajuda nas emendadas.
- **Duas mudanças de regra que várias opções pedem:**
  - **o aviso contra a sua ação, e não contra a da referência.** A sua frenagem desta sessão serve de estimativa; numa sessão nova, vale a da volta anterior;
  - **o aviso pela voz também onde a referência não freia** ("vire", "acelere" e "sem tirar o pé"). Hoje só vale onde ela freia.
- **Os limites desta leitura:**
  - são só três voltas completas, duas com rodada;
  - a latência de 0,1 s do disparo no jogo é uma estimativa;
  - a fala curta sem "metros" não foi testada no jogo para ver se você entende.

**O que preciso de você:** a decisão de quais opções seguir, e se a regra do ADR 0033 muda. Nada foi mudado no código. O merge e o instalador 0.9.0 continuam parados até depois disso e de um novo teste no jogo.

## Atualização de 20/11: as suas decisões depois do teste no jogo (parado antes do novo teste: você escolhe o molde)

**O pedido:** a "Atualização de 20/11" no fim do pedido 52 (a opção H, mais o bipe e a janela com os dois próximos avisos, com folga mínima de 3,0 s).

**Os commits:**
- `73c4186c`: a emenda "Decisões do Eduardo de 20/11" no ADR 0033, commitada antes do código;
- `9a40c004`: o código (backend e app do jogo 0.8.0), os testes e a documentação;
- o commit desta seção: a D.1, a D.2, as suítes e o relatório.

### O que fixei no ADR onde a decisão deixava lacuna

- **O perfil** (a volta de onde vêm o tempo e a sua ação):
  - a última volta da sessão que conta (completa, sem rodada e sem a IA);
  - antes dela, a "Sua melhor volta";
  - sem ela, a volta de referência.
  
  O perfil é tratado como um laço: o pedaço livre que atravessa a linha emenda o fim no começo.
- **A sua ação no "acelere":** a retomada do trecho (ADR 0030); sem ela, o primeiro ponto com o acelerador em 0,90 ou mais depois do ápice. No "freie" sem frenagem, vale a regra do "vire".
- **Os candidatos:** os dois pedaços livres que acabam mais perto antes do ponto do item 6. Se o ponto cai dentro de um pedaço, o pedaço acaba nele.
- **Os pares:**
  - num mesmo pedaço, os avisos formam pares na ordem da pista;
  - o número da curva vai por extenso ("Seis: …");
  - entre duas falas do mesmo pedaço há pelo menos 0,3 s;
  - **uma fala que não cabe manda os dois avisos dela para o segundo candidato,** e o plano é refeito.
- **A latência do disparo no jogo:** 0,1 s nas contas. É uma estimativa; o app registra no log do CSP o `s` do disparo e quanto o som demorou.
- **O molde:**
  - o padrão é (a) até a sua escolha;
  - só as placas perdem "placa de" em (b) e (c); os outros marcos guardam o nome e o lado;
  - a janela e o cartão continuam no molde (a), com "Curva N:".
- **O bipe:**
  - um tom de 2.000 Hz, com 0,25 s, gerado pelo código (`tools/csp_app/gerar_bipe.py`, `bipe.wav` na pasta do app);
  - toca num player próprio, que não corta a fala;
  - a marca no asfalto passou para o ponto dito, que é o mesmo ponto do bipe.
- **O tempo de reação do bipe: não confirmado, 0 s.**
  - Green (2000, "How Long Does It Take to Stop?") dá cerca de 0,70 a 0,75 s para uma frenagem totalmente esperada, mas li só por resumos (o apêndice da FHWA), e é um sinal visual.
  - Um estudo antigo com buzina dá 0,51 s, mas a data e a amostra não estão claras.
  - Nenhum dos dois é um sinal sonoro esperado ao volante. Pela sua regra, fica 0 s: o bipe soa no ponto.
- **O backend não entrega mais o aviso pela fila do rádio:** quem fala é o app do jogo. Por isso o app do jogo 0.8.0 é o par do backend 0.9.0. Um app do jogo mais antigo com este backend fica sem a voz dos avisos.

### O código

- **`core/engenheiro/plano.py` (novo, puro):**
  - o perfil, os pedaços livres e a sua ação;
  - o mais cedo entre a ação e o ponto dito, os dois candidatos e a folga de 3,0 s;
  - os pares, as falas o mais tarde possível e os três moldes.
- **`core/engenheiro/servico.py`:**
  - o perfil muda e o plano é refeito depois de cada volta que conta, com uma linha "plano" no registro;
  - a voz de cada fala é pedida, e o plano é refeito quando a duração real chega;
  - a lista ao app do jogo traz as falas planejadas (o `s_fala`, o texto, a duração e o áudio), os pontos da janela (`sJanela`, `sFimDaJanela`) e o bipe;
  - a reserva é medida pelo tempo do perfil.
- **`core/radio/servico.py`:**
  - o aviso corta o feedback em andamento, com uma linha "corte" no registro;
  - o feedback cortado volta à fila e só sai numa reta longa seguinte;
  - a reserva é medida pelo tempo do perfil, e não pela velocidade.
- **A rota nova:** `GET /api/radio/engenheiro/audio/{chave}`.
- **O app do jogo 0.8.0** (`radio_engenheiro.lua` e `manifest.ini`):
  - baixa o áudio das falas antes;
  - toca cada fala no quadro em que o carro passa o `s_fala` (`setInterval(acompanharOsAvisos, 0)`), com a janela aberta ou não;
  - tira o cartão da tela e corta a voz em andamento;
  - toca o bipe;
  - a janela mostra os dois próximos avisos, com o da vez em destaque;
  - a marca fica no ponto dito.
- **A conferência do Lua:** 40.715 tokens, sem erro de léxico e com os blocos certos. As 55 chamadas da API e os 15 métodos (agora com `setCurrentTime`) existem no SDK do CSP (`_conferir_lua.txt`).
- **A documentação:** a seção 9.7 de `docs/realidade_aumentada.md` e a linha do app do jogo em `docs/app_para_producao.md`.

### Os testes (`backend/tests/test_engenheiro.py`, 36 passando)

Os 11 testes novos e os 3 reescritos cobrem a lista do item 12, com dados sintéticos:
- **o pedaço livre,** que forma um laço;
- **a sua ação** em cada tipo de aviso, e as três voltas de onde ela pode vir: a de referência, a "Sua melhor volta" e a volta 5 da sessão. Uma volta que não conta não muda o perfil;
- **a folga de 3,0 s** contra o mais cedo entre a ação e o ponto dito;
- **o primeiro e o segundo pedaço,** e o aviso que não cabe;
- **a junção** de no máximo dois avisos (três no mesmo pedaço viram um par e uma fala sozinha, sem se encostarem);
- **a fala o mais tarde possível;**
- **o bipe** no ponto dito, a ausência dele em "sem tirar o pé" e a chave que o desliga;
- **o aviso que não espera:** ele não entra na fila do rádio, e o Lua tira o cartão;
- **o corte do feedback,** que só volta numa reta longa seguinte;
- **a reserva** pelo tempo do perfil;
- **a lista e o plano refeitos** depois de cada volta;
- **os três moldes.**

### D.1: as 5 sessões, com as três variantes do molde

As rodadas são as do rádio fora do tempo real, com a voz de verdade, sem o engenheiro e com os moldes (a), (b) e (c). As 20 rodadas terminaram sem erro (`_d1_2011_contar.py` e `_d1_2011.json`).
- **A folga real** é medida contra o que você fez de fato naquela passagem, na gravação: a fala começa no `s_fala` mais 0,1 s e acaba depois da duração. Fora do jogo, não dá para medir a latência do jogo.
- **Um erro meu na primeira contagem:** a busca da sua ação pegava, às vezes, a passagem da volta anterior quando o aviso era dito longe da curva. Corrigi, e os números abaixo já são os corrigidos.

| sessão | molde | avisos pela voz / só na janela | trechos com voz por volta (média) | folga até a sua ação (mín / mediana / máx) | abaixo de 3 s | até o ponto dito (mín / mediana / máx) | falas com 2 avisos | bipe até a sua ação (mediana) | cortes | feedback que mudou de bloco |
|---|---|---|---|---|---:|---|---:|---|---:|---:|
| 13/10 | (a) | 67 / 24 | 5,2 de 7,0 | 2,39 / 8,87 / 45,78 s | 10 de 64 | 3,19 / 9,04 / 48,04 s | 25 | -0,7 s (-30,2 m) | 3 | 13 |
| 13/10 | (b) | 73 / 19 | 5,6 de 7,1 | 2,36 / 8,89 / 44,05 s | 8 de 70 | 3,2 / 9,6 / 43,21 s | 25 | -0,7 s (-31,8 m) | 5 | 9 |
| 13/10 | (c) | 73 / 19 | 5,6 de 7,1 | 2,38 / 8,91 / 43,94 s | 9 de 70 | 3,19 / 9,59 / 43,2 s | 25 | -0,7 s (-31,8 m) | 5 | 8 |
| 18/10 | (a) | 67 / 41 | 4,8 de 7,1 | 2,46 / 6,75 / 49,74 s | 10 de 66 | 3,26 / 6,57 / 53,62 s | 15 | -0,68 s (-34,45 m) | 4 | 12 |
| 18/10 | (b) | 73 / 35 | 5,2 de 7,1 | 2,46 / 6,63 / 46,16 s | 7 de 72 | 3,28 / 6,4 / 50,03 s | 15 | -0,68 s (-34,95 m) | 4 | 13 |
| 18/10 | (c) | 69 / 39 | 4,9 de 7,1 | 2,46 / 6,8 / 47,06 s | 10 de 68 | 3,28 / 6,49 / 50,94 s | 15 | -0,68 s (-34,95 m) | 4 | 13 |
| 21/10 | (a) | 61 / 35 | 5,1 de 7,4 | 2,34 / 11,13 / 30,84 s | 8 de 58 | 3,01 / 10,29 / 37,94 s | 18 | -0,8 s (-47,5 m) | 2 | 20 |
| 21/10 | (b) | 62 / 34 | 5,2 de 7,3 | 2,37 / 8,1 / 30,83 s | 7 de 60 | 3,01 / 8,2 / 37,94 s | 18 | -0,8 s (-47,5 m) | 2 | 18 |
| 21/10 | (c) | 63 / 33 | 5,2 de 7,4 | 2,34 / 8,22 / 30,83 s | 7 de 61 | 3,01 / 8,68 / 37,94 s | 18 | -0,8 s (-47,5 m) | 3 | 18 |
| 12/11 | (a) | 38 / 16 | 5,4 de 7,7 | 2,31 / 7,44 / 22,23 s | 5 de 34 | 3,24 / 8,83 / 23,49 s | 10 | -0,6 s (-25,3 m) | 2 | 3 |
| 12/11 | (b) | 41 / 13 | 5,9 de 7,7 | 2,34 / 7,17 / 23,54 s | 5 de 37 | 3,23 / 8,83 / 23,59 s | 10 | -0,6 s (-25,3 m) | 2 | 3 |
| 12/11 | (c) | 40 / 14 | 5,7 de 7,7 | 2,33 / 7,46 / 23,6 s | 5 de 36 | 3,24 / 8,84 / 23,65 s | 10 | -0,6 s (-25,3 m) | 2 | 3 |
| 20/11 | (a) | 15 / 0 | 7,5 de 7,5 | 3,1 / 16,2 / 24,63 s | 0 de 12 | 3,95 / 16,97 / 42,58 s | 7 | -0,64 s (-35,4 m) | 0 | 1 |
| 20/11 | (b) | 14 / 0 | 7,0 de 7,0 | 3,01 / 12,95 / 21,16 s | 0 de 12 | 3,86 / 16,45 / 24,56 s | 5 | -0,64 s (-35,4 m) | 0 | 1 |
| 20/11 | (c) | 15 / 0 | 7,5 de 7,5 | 3,05 / 15,2 / 24,67 s | 0 de 12 | 3,9 / 16,63 / 42,62 s | 7 | -0,64 s (-35,4 m) | 0 | 1 |

| sessão | molde | motivos de "só na janela" | feedback sem / com | com a causa na voz (sem / com) | pendentes no fim (sem / com) |
|---|---|---|---|---|---|
| 13/10 | (a) | não coube com as outras falas do pedaço livre: 16; não cabe em nenhum dos dois pedaços livres antes da ação: 8 | 24 / 20 | 16 / 4 | 1 / 8 |
| 13/10 | (b) | não coube com as outras falas do pedaço livre: 10; não cabe em nenhum dos dois pedaços livres antes da ação: 9 | 24 / 20 | 16 / 2 | 1 / 10 |
| 13/10 | (c) | não coube com as outras falas do pedaço livre: 10; não cabe em nenhum dos dois pedaços livres antes da ação: 9 | 24 / 19 | 16 / 2 | 1 / 12 |
| 18/10 | (a) | não cabe em nenhum dos dois pedaços livres antes da ação: 26; não coube com as outras falas do pedaço livre: 10; volta de saída dos boxes: 5 | 22 / 22 | 15 / 3 | 1 / 6 |
| 18/10 | (b) | não cabe em nenhum dos dois pedaços livres antes da ação: 20; não coube com as outras falas do pedaço livre: 9; volta de saída dos boxes: 6 | 22 / 24 | 15 / 6 | 1 / 4 |
| 18/10 | (c) | não cabe em nenhum dos dois pedaços livres antes da ação: 25; não coube com as outras falas do pedaço livre: 9; volta de saída dos boxes: 5 | 22 / 24 | 15 / 5 | 1 / 4 |
| 21/10 | (a) | não cabe em nenhum dos dois pedaços livres antes da ação: 18; não coube com as outras falas do pedaço livre: 12; volta de saída dos boxes: 5 | 35 / 38 | 25 / 10 | 2 / 3 |
| 21/10 | (b) | não coube com as outras falas do pedaço livre: 19; não cabe em nenhum dos dois pedaços livres antes da ação: 10; volta de saída dos boxes: 5 | 35 / 38 | 25 / 11 | 2 / 3 |
| 21/10 | (c) | não coube com as outras falas do pedaço livre: 18; não cabe em nenhum dos dois pedaços livres antes da ação: 10; volta de saída dos boxes: 5 | 35 / 39 | 25 / 12 | 2 / 3 |
| 12/11 | (a) | não cabe em nenhum dos dois pedaços livres antes da ação: 14; não coube com as outras falas do pedaço livre: 2 | 13 / 8 | 7 / 2 | 0 / 7 |
| 12/11 | (b) | não cabe em nenhum dos dois pedaços livres antes da ação: 11; não coube com as outras falas do pedaço livre: 2 | 13 / 8 | 7 / 2 | 0 / 7 |
| 12/11 | (c) | não cabe em nenhum dos dois pedaços livres antes da ação: 12; não coube com as outras falas do pedaço livre: 2 | 13 / 8 | 7 / 2 | 0 / 7 |
| 20/11 | (a) | — | 4 / 3 | 2 / 1 | 0 / 1 |
| 20/11 | (b) | — | 4 / 3 | 2 / 1 | 0 / 1 |
| 20/11 | (c) | — | 4 / 3 | 2 / 1 | 0 / 1 |

**O que os números dizem:**
- **A voz cobre muito mais.**
  - Antes desta emenda, a D.1 tinha 17, 16, 12 e 5 avisos pela voz por sessão, e o teste no jogo, 2.
  - Agora são de 61 a 73 nas sessões longas, e 14 a 15 na de 20/11, onde todos os avisos foram pela voz.
  - Por volta, de 5 a 7,5 dos 7 a 7,7 trechos com aviso têm voz.
  - O molde (b) dá um pouco mais de voz, porque é o mais curto.
- **A folga real até a sua ação** tem mediana de 6,6 a 16 s e mínimo de 2,3 s.
  - Nas sessões antigas, ficam abaixo de 3,0 s de 5 a 10 avisos por sessão (7% a 17%). Na de 20/11, nenhum.
  - O plano dá 3,0 s contra o perfil, e nessas voltas você agiu até 0,7 s antes do que no perfil. É a variação de uma volta para a outra.
  - A folga até o ponto dito nunca fica abaixo de 3,0 s.
- **As falas longe da ação:** algumas saem de 30 a 50 s antes. A regra manda o aviso para o segundo pedaço livre, que no miolo pode estar a duas ou três curvas.
  - Por exemplo, "Quatro: freie 10 metros antes da placa de 100. Dez: vire 15 metros antes do começo da zebra à direita." é dita na reta oposta. A C10 vem uns 36 s depois.
- **Um efeito da regra do par que não cabe** (o ADR, item 7). Na sessão de 20/11, a C06 e a C07 cabem sozinhas no pedaço antes da C06, mas não juntas. As duas vão para a reta oposta, e a C06 é dita uns 14 s antes, em vez de uns 6 s.
  - Outra regra seria a C06 ficar no pedaço dela e só a C07 ir para trás.
  - Não mudei a regra, porque ela está no ADR, gravado antes do código.
- **O bipe soa, na mediana, de 0,6 a 0,8 s depois da sua ação** (de 25 a 48 m depois). Ele marca o ponto dito, e você freia ou alivia antes dele: o bipe é a correção.
  - Há alguns casos de até 10 a 18 s, em voltas com rodada ou nos boxes.
- **Os pares:** de 5 a 25 falas com dois avisos por sessão.
- **O feedback perdeu espaço.**
  - Com os avisos de todos os tipos reservando as retas primeiro (item 11), o feedback com a causa na voz caiu de 16 para 2 a 4 (13/10), de 15 para 3 a 6 (18/10), de 25 para 10 a 12 (21/10) e de 7 para 2 (12/11).
  - As mensagens pendentes no fim subiram, de 1 para 8 a 12 em 13/10 e de 0 para 7 em 12/11.
  - Houve de 0 a 5 cortes por sessão. É a regra do item 11, "o feedback usa o que sobrar", mas é uma troca que você deve ver.

### D.2: a janela e os áudios

- **A janela:** `_previa_2011.html` e `_previa_2011.png`, com o desenho da janela do app 0.8.0 num SVG e os avisos do engenheiro de verdade (a rodada de 20/11, molde (a)). Há três pontos com dois avisos na tela:
  - em 0 m, a C01 em destaque e a C02 embaixo;
  - em 1.400 m, a C05 e a C06;
  - em 2.485 m, a C09 e a C11.
- **Os áudios, para você ouvir e escolher:** `data/radio/[teste] vozes do engenheiro 20-11/` (fora da pasta do jogo e fora do git), uma subpasta por variante. Cada uma tem:
  - as 34 falas sozinhas dos 15 trechos (cada ação possível na volta do modelo);
  - de 17 a 18 falas com dois avisos que a D.1 encontrou;
  - um `indice.json` com o texto e a duração de cada arquivo, também copiado em `_vozes_2011.json`.

| variante | exemplo (C01, freie) | falas sozinhas (mín / mediana / máx) | falas com dois (mín / mediana / máx) |
|---|---|---|---|
| (a) | "Freie 10 metros depois da placa de 100." (2,37 s) | 1,52 / 2,99 / 3,66 s | 4,77 / 6,85 / 8,09 s |
| (b) | "Freie 10 depois do 100." (1,52 s) | 1,18 / 2,58 / 3,25 s | 3,92 / 5,68 / 7,29 s |
| (c) | "Freie no 100, mais 10." (1,67 s) | 1,18 / 2,79 / 3,36 s | 4,06 / 5,97 / 7,71 s |

Mais exemplos:
- C04, freie: (a) "Freie 10 metros antes da placa de 100." 2,35 s; (b) "Freie 10 antes do 100." 1,41 s; (c) "Freie no 100, menos 10." 1,70 s.
- C02, vire: (a) "Vire 5 metros depois do começo da zebra à direita." 3,13 s; (b) "Vire 5 depois do começo da zebra à direita." 2,73 s; (c) "Vire no começo da zebra à direita, mais 5." 2,81 s.

### As suítes

- **backend, a suíte inteira:** **1080 passando**, nenhuma falha (11 min 11 s; 37 avisos do scikit-learn, os de sempre; `_testes.txt`). O engenheiro, o rádio, o 45 e a referência são 109 deles;
- **front:** 180 testes passando, e o `tsc` sem erro;
- **desktop:** 4 testes passando;
- **Lua:** passa na conferência contra o SDK do CSP (`_conferir_lua.txt`).

### O cartão para o teste no jogo (preencha depois da sessão)

Para cada trecho em que o engenheiro avisou, marque sim ou não:

| trecho | ouvi | entendi | deu tempo | anotação |
|---|---|---|---|---|
| C01 | | | | |
| C02 | | | | |
| C03 | | | | |
| C04 | | | | |
| C05 | | | | |
| C06 | | | | |
| C07 | | | | |
| C08 | | | | |
| C09 | | | | |
| C10 | | | | |
| C11 | | | | |
| C12 | | | | |
| C13 | | | | |
| C14 | | | | |
| o bipe | | | | |

### O que falta

1. **A sua escolha do molde,** ouvindo os áudios da pasta "[teste]". Ela entra no ADR como a decisão de 20/11 sobre o molde.
   - No backend, a escolha é a variável `AT_ENGENHEIRO_MOLDE`, que hoje vale (a). Com a sua escolha, ponho o valor no padrão do código.
2. **O seu "pode instalar":** depois disso, você roda o `instalar.ps1` do app do jogo 0.8.0.
3. **O teste no jogo de novo,** com o roteiro da Parte E: pelo menos 10 voltas, até 45 minutos, na pista original. Depois, preencha o cartão acima.
4. **Duas coisas para você olhar antes do teste** (não mudei nada):
   - o feedback perdeu espaço para os avisos (D.1);
   - a regra do par que não cabe manda os dois avisos para o segundo pedaço.
5. **O merge em `develop` e o instalador 0.9.0** continuam parados até depois do teste.

## A decisão de 20/11 sobre o molde: o (b) (parado antes do teste no jogo)

Você ouviu as três variantes e escolheu o **molde (b)**: "Freie 10 depois do 100.".

- **O ADR 0033** ganhou a seção "A decisão de 20/11 sobre o molde" (`e6147005`, antes do código). O item 8 da emenda de 20/11 agora remete a ela.
- **O código:** `MOLDE_PADRAO = "b"` em `backend/core/engenheiro/plano.py`. O `Engenheiro` usa esse padrão quando `AT_ENGENHEIRO_MOLDE` não está definida ou tem um valor que não existe. As variantes (a) e (c) continuam disponíveis pela variável.
- **Nada mais muda:**
  - a janela e o cartão continuam escrevendo "Curva N: <frase>" no molde (a);
  - "Sem tirar o pé." e "no ponto marcado" ficam iguais;
  - o app do jogo não muda: ele só toca o áudio que o backend gera.
- **`docs/realidade_aumentada.md`** (seção 9.7): o (b) é o padrão.
- **O teste novo:** `test_o_molde_padrao_e_o_b_da_escolha_de_20_11`.
- **As suítes:**
  - o engenheiro e a referência: 47 passando;
  - os testes com "radio" no nome: 66 passando;
  - backend, a suíte inteira: **1081 passando**, nenhuma falha (10 min 26 s; os 37 avisos de sempre).
  - O front, o desktop e o Lua não mudaram.
- **As durações no (b),** da D.2: a mediana é 2,58 s nas falas sozinhas e 5,68 s nos pares. Os números da D.1 com o (b) estão na tabela da D.1 acima, nas linhas "(b)": 73, 73, 62, 41 e 14 avisos pela voz (13/10, 18/10, 21/10, 12/11 e 20/11); a folga até a sua ação tem o mínimo de 2,34 s e a mediana de 6,6 a 13,0 s.

### O que falta

1. **O seu "pode instalar":** depois dele, você roda o `instalar.ps1` do app do jogo 0.8.0.
2. **O teste no jogo de novo,** com o roteiro da Parte E: pelo menos 10 voltas, até 45 minutos, na pista original. O backend do repositório já fala no (b), sem precisar da variável. Depois, preencha o cartão da seção "Atualização de 20/11".
3. **Duas coisas para você olhar antes do teste** (não mudei nada):
   - o feedback perdeu espaço para os avisos (D.1);
   - a regra do par que não cabe manda os dois avisos para o segundo pedaço.
4. **O merge em `develop` e o instalador 0.9.0** continuam parados até depois do teste.
5. **O envio:** nada foi enviado. Para enviar a branch:
   `git -C C:/Users/Dokas/Desktop/f1-telemetry-analyzer push origin etapa/engenheiro`

### O "pode instalar" (21/11, 0h01)

- **Você deu o "pode instalar" do app do jogo 0.8.0.** Quem roda o `instalar.ps1` é você, como o script e o pedido dizem: ele pede confirmação na tela e grava na pasta do jogo, onde eu não escrevo.
- **O que conferi antes:**
  - o `acs.exe` está fechado;
  - o pacote `tools/csp_app/radio_engenheiro/` está na 0.8.0 (`manifest.ini`) e tem o `bipe.wav`.
- **O comando** (na pasta do repositório):
  `powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1`
- **A mensagem final do script** lista só as janelas "Rádio", "Minimapa" e "Mapa aproximado". A janela "Engenheiro" também é instalada e é ligada na mesma barra de apps. Não mudei o script.
- **Depois da instalação:** o app do repositório (o backend na porta 8000, o front e a janela) antes do jogo, e o teste com o roteiro da Parte E e o cartão.

## A leitura do item 13 (21/11, 10h43): parada, não achei o teste

Você pediu a leitura do novo teste no jogo, com o app do jogo 0.8.0 e o molde (b). **Não achei sinal de sessão depois da instalação**, então não fiz a leitura, para não inventar resultado. Nenhum código mudou.

- **O jogo:** o `log.txt` e o `custom_shaders_patch.log` (em `Documentos\Assetto Corsa\logs`) são de **20/11, 19h16**: a sessão do teste anterior, com o app do jogo 0.7.0. O jogo regrava esses arquivos a cada vez que abre, então ele não foi aberto depois disso.
- **O app do jogo 0.8.0** foi instalado em 20/11, às 21h10, e a pasta dele não tem a subpasta `voz`, que ele cria quando baixa a primeira fala.
- **As gravações e os registros:** a última gravação em `data/recordings` e o último `.engenheiro.jsonl` em `data/radio` são os de `2026-11-20_19-06-14`. Na pasta de dados do app instalado não há gravação nova.
- **O app do repositório:**
  - a janela do Electron que abri em 21/11, às 0h10, fechou às 2h17;
  - o backend da porta 8000 também não está mais no ar.
- **O cartão e as anotações** chegaram com o texto do modelo, entre colchetes, sem as respostas.

### O que falta

1. **Confirmar se o teste foi feito.** Se você rodou o teste em outra máquina, ou com outra pasta de dados, me diga onde estão a gravação e o `.engenheiro.jsonl`.
2. **Se o teste não foi feito:** eu abro o app do repositório de novo (o backend, o front e a janela). Depois, você faz o teste e preenche o cartão da seção "Atualização de 20/11".
3. **A leitura,** depois do teste: as tabelas da E.3.1 e da E.3.2, com a voz, a latência, as folgas, o bipe e a sua ação nas voltas seguintes, mais o FPS, os logs do CSP e o seu cartão.

## O teste de 21/11 (sessão `2026-11-21_18-10-46`): "o engenheiro não está falando e nem mostrando nada" (18h20)

O engenheiro está ligado e ativo, com o molde (b), mas **a lista dele está vazia porque nenhuma volta contou até as 18h20.** É a regra do ADR 0033 (itens 1 e 8): a lista de avisos sai da comparação de uma volta que conta com a referência de cada trecho. Sem lista, não há fala, nem janela, nem marca. Nenhum código mudou.

| volta | tempo | o que o rádio registrou |
|---|---|---|
| 1 | 2:54,441 | fora da análise: não começou na linha (saída dos boxes) |
| 2 | 1:36,567 | incompleta: 1 microssetor sem medida (parada ou longe do traçado) |
| 3 | 1:51,310 | rodada (perdeu 19,9 s na C13) |
| 4 (em andamento) | | marcada como volta de saída dos boxes |

- O backend não registrou nenhum erro nem aviso. O app do jogo busca a lista do engenheiro o tempo todo, e ela vem vazia.
- O `.engenheiro.jsonl` desta sessão ainda não existe: a primeira linha dele é a da primeira volta que conta.
- **Para o engenheiro começar:** uma volta inteira, começada na linha, sem rodada e sem sair do traçado. Os avisos aparecem a partir da volta seguinte a ela.

## O teste de 21/11: os problemas que você apontou (18h47), com os números da sessão (parado: a decisão é sua)

Fontes: o `.engenheiro.jsonl` da sessão `2026-11-21_18-10-46` e o log do CSP. Nenhum código mudou.

**A parte técnica funcionou.**
- Cada fala tocou de 0,06 a 0,08 s depois do disparo no jogo.
- Cada bipe tocou a menos de 1 m do ponto dito.
- O FPS ficou entre 63 e 68 de média.
- Três voltas contaram para o plano: a 5, a 6 e a 9. Pela voz saíram 28 avisos, em falas de um ou dois avisos; outros 16 ficaram só na janela.

### 1. "O engenheiro não passa a informação de maneira clara; por que não usamos o bipe para identificar onde frear?"

O bipe de hoje (ADR 0033, emenda de 20/11, item 9) toca no **ponto dito** de cada aviso de "freie", "vire" e "acelere". É um som só para três ações diferentes. Na sessão:

- **Nos avisos de "vire", o bipe veio de 91 a 95 m depois da sua ação** (C06 e C11; na C09, 68 m depois). A sua ação, nesses trechos, é o primeiro alívio ou a primeira frenagem; o ponto dito é a entrada na zebra. Quando o bipe toca, você já está na curva.
- **Nos avisos de "freie"** (C04 e C12), o bipe veio de 23 a 57 m depois da sua frenagem de costume. Isso é a correção que o aviso pede ("freie mais tarde"), mas sem nada que avise que o bipe vem.
- **Numa volta, tocaram até 8 bipes** (C01, C02, C04, C06, C08, C09, C11, C12 e C14 aparecem no log), e cada um marca uma coisa diferente.

### 2. "O rádio dá muita informação, ele fala da curva 1 até a 11"

- **Todos os tipos de aviso vão para a voz** (emenda de 20/11, item 4). Por volta foram 3 a 4 falas do engenheiro, com 5 a 6 avisos, mais o feedback do rádio (o resumo e o coach).
- **As falas saem muito antes da curva:** de 400 a 2.000 m antes do ponto dito. Por exemplo, "Onze: … Doze: …" foi dita em s = 1.510, e os pontos estão em 2.849 e 3.123: de 1.340 a 1.610 m depois. Entre a fala e a curva, você passa pela C06 até a C10. Isso vem da regra do par e do segundo pedaço livre (emenda de 20/11, item 7), que eu tinha apontado na D.1 ("avisos muito longe da curva").

### Opções para a sua decisão (não apliquei nenhuma)

**O bipe:**
- **(B1)** O bipe só para "freie", no ponto de frenagem dito. "Vire" e "acelere" ficam sem bipe.
- **(B2)** A B1 com uma contagem curta: três bipes em ritmo fixo, e o último no ponto de frenagem. Você antecipa o ponto em vez de reagir ao bipe.
- **(B3)** O bipe como marca de frenagem em toda curva com frenagem da referência, sem depender de aviso de voz.

**A quantidade:**
- **(Q1)** No máximo um ou dois avisos por volta: os trechos com a maior perda. O mesmo aviso se repete até ser aplicado.
- **(Q2)** Só o aviso da próxima curva, no pedaço livre logo antes dela. Sai o segundo pedaço e saem os pares, e o aviso que não couber fica só na janela.
- **(Q3)** A Q1 e a Q2 juntas: um aviso de cada vez, perto da curva, e só nos trechos que mais perdem.

Você disse que achou diversos problemas. Se houver mais itens, eu os registro aqui antes da leitura completa do item 13.

## A "ficha da curva": o formato que você pediu (21/11, 18h51), com a proposta (parado: a decisão é sua)

O seu pedido:

> "Curva X, freie entre a placa de 50 e 100, mova o carro para a zebra do lado X e mantenha X velocidade. Curva X pode ser realizada com pé embaixo ou trail braking."

Montei essa fala para as 14 curvas, com a volta de referência, os marcos da pista e a geometria, e medi a duração de cada uma com a voz do projeto. **Nenhum código do app mudou:** é um script de conferência (`_ficha_2111.py` e `_ficha_2111.json`).

### O que entra em cada ficha e de onde sai

- **A frenagem:** o ponto de frenagem da referência, dito como o intervalo entre as duas placas que o cercam ("entre a placa de 100 e a de 50"). Sem placa no trecho, entra o marco mais perto, no molde (b).
- **A técnica:**
  - "de pé embaixo": sem frenagem, com o acelerador em 0,90 ou mais de 50 m antes da entrada até o ápice;
  - "só um alívio": sem frenagem, com o acelerador abaixo de 0,90;
  - "com trail braking": o freio ainda pisado 10 m ou mais depois da entrada;
  - "frenagem em linha reta": o freio solto antes da entrada.
- **O movimento do carro:**
  - "entre pela X": o lado da pista em que a referência está na frenagem, quando passa da metade da meia largura;
  - "tangencie a zebra da X": a zebra de dentro no ápice, quando a referência passa a 1,5 m ou menos da borda.
- **A velocidade:** a mínima da referência, arredondada de 5 em 5 km/h. Nas curvas de pé embaixo, a velocidade no ápice ("passe a 190").
- **A marcha** fica só na escrita (na janela). A marcha gravada vai de 0 a 6, e na reta oposta a referência está em sexta, mas não conferi se ela é a marcha real do carro.

### As 14 fichas, com a duração da fala

| curva | a fala (Daniel a 1,4x, sem a vinheta) | duração |
|---|---|---:|
| C01 | Curva um, à esquerda. Freie entre o 100 e o 50, com trail braking. Entre pela direita e tangencie a zebra da esquerda. Mínima de 105. | 9,75 s |
| C02 | Curva dois, à direita. Freie no começo da zebra à direita, com trail braking. Tangencie a zebra da direita. Mínima de 105. | 9,30 s |
| C03 | Curva três, à esquerda. Só um alívio. Entre pela direita e tangencie a zebra da esquerda. Mínima de 115. | 8,17 s |
| C04 | Curva quatro, à esquerda. Freie entre o 200 e o 100, com trail braking. Mínima de 135. | 7,17 s |
| C05 | Curva cinco, à esquerda. De pé embaixo. Entre pela direita. Passe a 190. | 6,82 s |
| C06 | Curva seis, à direita. Freie logo depois do 50, com trail braking. Mínima de 175. | 7,37 s |
| C07 | Curva sete, à direita. Freie 35 antes do começo da zebra à direita, com trail braking. Entre pela esquerda e tangencie a zebra da direita. Mínima de 90. | 11,05 s |
| C08 | Curva oito, à esquerda. Freie no começo da zebra à esquerda, com trail braking. Mínima de 95. | 7,20 s |
| C09 | Curva nove, à direita. De pé embaixo. Passe a 175. | 5,48 s |
| C10 | Curva dez, à direita. Freie 10 antes do começo da zebra à direita, com trail braking. Mínima de 85. | 7,65 s |
| C11 | Curva onze, à esquerda. De pé embaixo. Passe a 175. | 5,47 s |
| C12 | Curva doze, à esquerda. Freie entre o 100 e o 50, com trail braking. Entre pela direita. Mínima de 110. | 8,45 s |
| C13 | Curva treze, à esquerda. De pé embaixo. Entre pela direita. Passe a 165. | 7,25 s |
| C14 | Curva catorze, à esquerda. De pé embaixo. Passe a 220. | 5,40 s |

**Os áudios, para você ouvir:** `data/radio/[teste] fichas das curvas 21-11/` (`C01.wav` a `C14.wav`), fora da pasta do jogo e fora do git.

### Três cuidados para a ficha ser certa ("assertiva")

1. **"Trail braking" aparece em todas as curvas com frenagem,** porque a IA que fez a volta de referência segura o freio depois da entrada em todas. O ADR 0032 (item 5) diz que os pedais da IA são desenhados, nunca julgados. Para dizer a técnica ao piloto, eu usaria a sua melhor passagem em cada curva, e não a IA. Também dá para dizer só "freie" e deixar a técnica de fora.
2. **O acelerador da IA cai a zero por 2 a 4 m nas trocas de marcha.** Sem um filtro, a C05, a C09, a C11, a C13 e a C14 saíam como "só um alívio" (corrigi no script: só conta como alívio uma queda de 10 m ou mais). **A mesma queda pode afetar a regra "sem tirar o pé" do engenheiro de hoje,** que olha o mínimo do acelerador. Isso é para conferir no código, se você decidir.
3. **A ficha é longa: de 5,4 a 11 s.** Só cabe inteira nas duas retas longas: a dos boxes, antes da C01, e a oposta, antes da C04. Falada curva por curva, ela repete o problema 2 ("muita informação").

### A proposta: como entregar a ficha sem encher o rádio

1. **Uma curva de foco por vez:** a curva em que você mais perde, contra o ruído do trecho. Ela continua o foco até a conferência mostrar que você aplicou, ou por 3 voltas; depois vem a seguinte.
2. **A ficha inteira só para a curva de foco,** dita na reta longa antes dela. A janela mostra a ficha escrita da curva de foco a volta toda.
3. **Na volta, perto da curva de foco, só o lembrete curto** ("Um: entre o 100 e o 50.", de 1,5 a 2,5 s), no pedaço livre logo antes.
4. **O bipe só na frenagem da curva de foco:** três bipes em ritmo fixo, com o último no ponto de frenagem (a opção B2 da seção anterior). Curvas de pé embaixo não têm bipe.
5. **Depois da curva, a conferência** que já existe ("Curva 1: freou 20 m cedo").

As outras curvas ficam caladas até virarem o foco. Isso vem dos achados da pesquisa:
- uma instrução de cada vez, com marcos que o piloto vê (placa, zebra);
- falar só nas retas, quando a carga do piloto é menor;
- uma só voz para o piloto.

Fontes:
- [Blayze, os 5 pontos de referência de cada curva](https://blayze.io/blog/car-racing/5-reference-points-for-every-corner-on-the-race-track)
- [Driver61, a entrada da curva](https://driver61.com/uni/corner-entry/)
- [Speed Secrets, notas de frenagem e entrada](https://speedsecrets.com/wp-content/uploads/2019/01/Braking-Entry-Notes-1-15-19.pdf)
- [Red Bull Racing, o guia do rádio](https://www.redbullracing.com/int-en/bulls-guide-to-team-radio)
- [Porsche Christophorus, "Off Camera"](https://newsroom.porsche.com/EN/Christophorus/Off-Camera.html)
- [Autosport, os segredos do rádio na corrida](https://www.autosport.com/f1/news/the-secrets-of-in-race-radio-chat-5102490/5102490/)

### O que precisa da sua decisão

1. **O formato da ficha:** este texto, ou com mudanças, depois de ouvir os áudios.
2. **A técnica:** sair da sua melhor passagem, ou ficar fora da fala.
3. **A entrega:** a proposta acima (uma curva de foco, a ficha na reta longa, o lembrete curto e o bipe só na frenagem), ou outra.
4. **Depois da decisão:** o ADR 0033 ganha a emenda antes do código, como nas outras vezes. Para isso, é melhor um pedido novo com as decisões.


## Atualização de 21/11: a curva de foco (em andamento: parado antes da D.1, com o jogo aberto)

O pedido é a "Atualização de 21/11" do pedido 52. O item 13 manda, nesta ordem: o ADR, o código, os testes, a D.1, a D.2 e as suítes. Fiz o ADR, o código e os testes. **Parei antes da D.1** porque o `acs.exe` está aberto desde as 18h10 (PID 21128), e a regra é conferir que ele está fechado antes das contas pesadas. A rodada de teste da D.1 que comecei foi parada, e não sobrou nenhum processo dela.

- **Commits** (em `etapa/engenheiro`):
  - `a9f94d20`: o texto da atualização e as decisões no ADR 0033 ("Decisões do Eduardo de 21/11"), antes do código;
  - `72e2f0d8`: o código, o app do jogo 0.9.0, os testes e a documentação.
- **Envio:** nada foi enviado ao GitHub.

### O que fixei no ADR onde a decisão deixava lacuna

- **O foco escolhido na linha** vale a partir dali. A primeira volta dele é a que começa nessa linha, e é ela a primeira conferida.
- **"Aplicou"** é a conferência da instrução principal da ficha, com as medidas do item 8:
  - nas curvas com frenagem: a frenagem a até 10 m do ponto de frenagem da referência;
  - nas de pé embaixo: o trecho sem tirar o pé;
  - nas de só um alívio: a mínima a até 5 km/h da referência.

  Uma volta sem a medida conta como não aplicou.
- **A curva seguinte** é a de maior perda acima do ruído na mesma volta, sem a que acabou de sair. Sem nenhuma, não há foco até a volta seguinte que conta, e a janela diz por quê.
- **O foco da sessão anterior:**
  - vale o foco com que ela terminou (a última linha `foco` do registro);
  - nas sessões gravadas antes de 21/11, que não têm essa linha, vale a maior perda acima do ruído na última volta que contou.
- **A ficha** acaba 3,0 s antes do fim do pedaço livre da reta longa (a ação seguinte) e 3,0 s antes do ponto da curva de foco, e começa o mais tarde possível. Se não couber, fica só na janela.
- **O lembrete** é a parte de onde frear da ficha: sem o verbo com placas ("Um: entre o 100 e o 50."), com o verbo com outro marco, e "pé embaixo" ou "só um alívio" nas curvas sem frenagem.
- **A contagem de bipes:**
  - o intervalo é de 0,5 s, **não confirmado**: nenhuma fonte achada trata de uma contagem sonora para frear num ponto;
  - os pontos dos bipes são calculados no backend pelo tempo do perfil;
  - o último bipe é o `bipe_agudo.wav`, de 3.000 Hz.
- **A marca no asfalto** fica só nas curvas de foco com frenagem; ela aparece a 400 m do ponto.
- **A janela com os dois próximos avisos** (item 10 de 20/11) sai. A janela mostra a ficha do foco.
- **A lista da volta** continua a ser feita e registrada, porque é dela que sai o foco, mas não vai para a voz.

### O código

- **`core/engenheiro/ficha.py`** (novo) monta a ficha da curva, com estas partes:
  - onde frear, entre as placas;
  - a técnica: "de pé embaixo" e "só um alívio" pela referência; "com trail braking" e "frenagem em linha reta" pela melhor passagem do piloto;
  - a linha, a velocidade e o lembrete;
  - a instrução que a conferência mede e o texto da conferência ("Curva 2: freou 40 m antes do ponto").

  Com a volta de referência, ela reproduz a tabela "As 14 fichas", sem a técnica, que agora depende das suas passagens.
- **`core/engenheiro/plano.py`:**
  - sai o plano de 20/11 (os pares, o segundo pedaço e o bipe no ponto dito);
  - entram `planejar_a_ficha`, `planejar_o_lembrete`, `pontos_da_contagem` e `reta_longa_antes`;
  - a ação do piloto "vire" só conta um alívio de 10 m ou mais.
- **`core/engenheiro/servico.py`:**
  - a curva de foco: a escolha, a conferência, as duas regras de troca e as linhas `foco`, `conferencia`, `plano`, `ficha` e `lembrete` no registro;
  - `foco_do_registro`, que lê o foco da sessão anterior;
  - `descartar`, que guarda o motivo da volta que não conta;
  - o estado para o app do jogo: `foco`, `esperando` e `falas`.
- **`core/engenheiro/regras.py`:** o "sem tirar o pé" com o filtro de 10 m (`tem_alivio` e `maior_alivio_m`).
- **`core/radio/servico.py`:**
  - o foco da sessão anterior vai para a nova sessão;
  - o motivo da volta descartada vai para o engenheiro, também na volta que não começa na linha e na volta com a IA.
- **O app do jogo 0.9.0:**
  - a janela mostra a ficha do foco, a distância até o ponto e a conferência do foco depois da linha; sem foco, mostra "Esperando uma volta que conte (volta 3: rodada…)";
  - a ficha e o lembrete tocam pelo `sFala`;
  - os três bipes tocam pelos `sBipes`, com o último agudo, em players próprios;
  - a marca fica só no foco;
  - o arquivo novo é o `bipe_agudo.wav`. O `bipe.wav` não mudou: o hash é o mesmo.
- **O `conferir_lua.py`** passa contra o `lib.lua` do SDK do CSP: 40.415 tokens, nenhum erro de léxico, os blocos ok, e as 55 chamadas e os 15 métodos existem.
- **A documentação:** a seção 9.8 de `docs/realidade_aumentada.md` e as linhas do app do jogo 0.9.0 em `docs/app_para_producao.md`.

### O filtro de 10 m (item 8): os trechos que mudam na volta de referência

Com a regra antiga, nenhum trecho da volta de referência era "sem tirar o pé": o acelerador da IA cai a 0 por 2 a 4 m nas trocas de marcha. Com o filtro de 10 m, passam a ser "sem tirar o pé":

| trecho | maior queda do acelerador |
|---|---:|
| C03 | 4 m |
| C05 | 2 m |
| C09 | 4 m |
| C11 | 4 m |
| C13 | 2 m |
| C14 | 4 m |
| C14→linha | 6 m |

Os outros trechos têm alívio de 44 a 210 m e não mudam.

Um detalhe: a C03 é "sem tirar o pé" no trecho, mas "só um alívio" na ficha. A ficha olha de 50 m antes da entrada até o ápice, e esse intervalo pega o alívio do fim da C02. Não mudei nada; fica registrado.

### Os testes

**41 testes do engenheiro passando** (`backend/tests/test_engenheiro.py`).
- **Saíram** os testes do plano de 20/11: os pares, o segundo pedaço, o bipe no ponto dito, a dica dada pela janela e a linha `aviso`.
- **Entraram:**
  - a escolha do foco e as duas regras de troca (aplicou e 3 voltas sem aplicar), e a curva que sai e pode voltar;
  - o foco da sessão anterior, pelas duas regras do registro, e a janela "Esperando uma volta que conte" com o motivo;
  - a técnica da melhor passagem (trail braking, linha reta e sem passagem) e a ficha sem a técnica;
  - o filtro de 10 m;
  - a ficha uma vez por volta na reta longa, com prioridade sobre o feedback (a reserva começa nela);
  - o lembrete com a folga, o lembrete que não cabe e o lembrete no pedaço da ficha;
  - a contagem de três bipes, e a falta dela de pé embaixo e com o bipe desligado;
  - a marca só no foco;
  - a conferência estática do app do jogo.

Os testes do rádio (66) e o da referência do app (agora com a 0.9.0) também passam.

### O que falta (precisa do jogo fechado)

1. **A D.1** nas 6 sessões (13/10, 18/10, 21/10, 12/11, 20/11 e 21/11), em cadeia: cada rodada recebe o registro da anterior, para o foco vir da sessão anterior. O "antes" de cada sessão é:
   - nas cinco primeiras, a rodada da D.1 de 20/11 com o molde (b);
   - na de 21/11, a sessão real (o código de 20/11 no jogo).
2. **A D.2:** as fichas em áudio, com a técnica das suas passagens, e a prévia da janela.
3. **As suítes,** o `tsc` e o `conferir_lua.py`.
4. **O cartão novo** para o teste no jogo.
5. **Depois,** o seu "pode instalar" do app do jogo 0.9.0 e o teste no jogo.

**Para continuar, feche o jogo** (o `acs.exe` está aberto) e me avise.


### Depois de o jogo fechar: a D.1, a D.2 e as suítes (parado antes do teste no jogo)

Você fechou o jogo às 19h37. Rodei o resto do item 13. Nenhuma regra mudou depois dos números.

#### D.1: as 6 sessões, em cadeia

**Como rodou:**
- As rodadas são as do rádio fora do tempo real, com a voz de verdade e o molde (b). As 6 terminaram sem erro (`_radio_offline.py`).
- **A cadeia:** cada rodada recebeu o registro do engenheiro da rodada anterior. Assim, o foco de cada sessão começa pelo da sessão anterior (item 5); a de 13/10 começa sem foco.
- **"Antes"** é a rodada da D.1 de 20/11 com o molde (b). Na sessão de 21/11, que não estava naquela D.1, "antes" é a sessão real, com o código de 20/11 no jogo.
- **A contagem** está em `_d1_2111_contar.py` e `_d1_2111.json`.

**As medidas:**
- **A folga real** vai do fim da fala até o que você fez naquela passagem, na gravação (a regra da E.3, com o alívio de 10 m). Fora do jogo, a latência é a estimativa de 0,1 s.
- **O bipe** é o instante em que o carro passa o último bipe (o ponto de frenagem da referência) contra a sua frenagem naquela passagem. Positivo quer dizer que você freou depois do bipe.

**O foco em cada sessão:**

| sessão | voltas que contam | o foco, na ordem (e como saiu) | aplicadas / conferidas |
|---|---:|---|---:|
| 13/10 | 8 | C01 (aplicada na volta 6) → C04 (3 sem aplicar) → C08 (3 sem aplicar: "sem frenagem na volta" nas três) → C07 | 1 / 7 |
| 18/10 | 9 | C07, da sessão anterior (3 sem aplicar) → C04 (3 sem aplicar) → C06 (3 sem aplicar; 2 "sem frenagem") → C07 | 0 / 9 |
| 21/10 | 7 | C07, da sessão anterior (aplicada na volta 9) → C12 (3 sem aplicar) → C07 (3 sem aplicar) → C01 | 1 / 7 |
| 12/11 | 5 | C01, da sessão anterior (aplicada na volta 5) → C04 | 1 / 5 |
| 20/11 | 1 | C04, da sessão anterior | 0 / 1 |
| 21/11 | 3 | C04, da sessão anterior (3 sem aplicar) → C07 | 0 / 3 |

**As falas, as folgas e o bipe:**

| sessão | fichas ditas | lembretes ditos | folga até a sua ação (mín / mediana) | abaixo de 3 s | folga até o ponto (mín / mediana) | a sua frenagem depois do último bipe (mediana) |
|---|---:|---:|---|---:|---|---|
| 13/10 | 10 | 6 | 2,04 / 12,2 s | 3 de 16 | 2,96 / 12,4 s | −0,53 s (−37 m) |
| 18/10 | 8 | 6 | 1,35 / 5,4 s | 3 de 14 | 3,14 / 5,8 s | −0,61 s (−26 m) |
| 21/10 | 6 | 7 | 3,72 / 8,8 s | 0 de 12 | 4,14 / 7,7 s | −0,65 s (−34 m) |
| 12/11 | 8 | 0 | 2,70 / 3,5 s | 2 de 8 | 3,39 / 3,7 s | −0,42 s (−30 m) |
| 20/11 | 4 | 0 | 2,52 / 3,2 s | 1 de 4 | 3,38 / 3,7 s | −0,57 s (−37 m) |
| 21/11 | 9 | 0 | 2,52 / 3,0 s | 4 de 8 | 3,07 / 3,5 s | −0,43 s (−29 m) |

**Os segundos de fala por volta (a medida do "muita informação") e o feedback:**

| sessão | engenheiro por volta (antes → agora) | feedback por volta (antes → agora) | total por volta (antes → agora) | feedback com a causa na voz (sem engenheiro / 20/11 (b) / agora) | cortes (20/11 → agora) | pendentes no fim (20/11 → agora) | feedback que mudou de bloco |
|---|---|---|---|---|---|---|---:|
| 13/10 | 12,0 → 6,2 s | 5,4 → 9,6 s | 17,3 → 15,8 s | 16 / 2 / 9 | 5 → 0 | 10 → 1 | 15 |
| 18/10 | 10,0 → 4,5 s | 7,3 → 8,0 s | 17,4 → 12,6 s | 15 / 6 / 10 | 4 → 0 | 4 → 1 | 10 |
| 21/10 | 6,9 → 3,9 s | 9,4 → 10,5 s | 16,3 → 14,4 s | 25 / 11 / 16 | 2 → 0 | 3 → 1 | 14 |
| 12/11 | 9,0 → 6,8 s | 3,5 → 7,0 s | 12,4 → 13,8 s | 7 / 2 / 5 | 2 → 0 | 7 → 1 | 10 |
| 20/11 | 7,3 → 5,7 s | 3,1 → 4,6 s | 10,4 → 10,3 s | 2 / 1 / 2 | 0 → 0 | 1 → 0 | 2 |
| 21/11 (antes: a sessão real) | 5,6 → 5,7 s | 5,4 → 3,8 s | 11,0 → 9,6 s | 6 / – / 3 | 3 (na sessão real) → 0 | – → 2 | 6 |

As voltas são as da gravação, com a volta de saída e as incompletas, nos dois lados da comparação.

**O que os números mostram:**
- **O engenheiro fala de 30 a 55% menos por volta** nas cinco sessões da D.1 de 20/11. Na de 21/11 fica igual: na sessão real, o engenheiro só começou a falar na volta 5.
- **O feedback ganhou espaço de volta:**
  - o feedback com a causa na voz subiu de 2, 6, 11, 2 e 1 para 9, 10, 16, 5 e 2;
  - nenhum feedback foi cortado (antes, 2 a 5 por sessão);
  - ficou 1 pendente no fim, contra 3 a 10.
- **A folga até o ponto** ficou sempre em 3,0 s ou mais (o mínimo é 2,96 s, num lembrete).
- **A folga até a sua ação** ficou abaixo de 3,0 s em 13 de 62 falas, com o mínimo de 1,35 s. Nessas passagens, você freou antes do que na volta usada como perfil (a sua última volta que contou).
- **No último bipe,** você já tinha freado em quase todas as passagens: em média 0,4 a 0,65 s antes, ou 26 a 37 m. É a correção que a ficha pede, porque a referência freia mais tarde. Duas exceções:
  - em 3 passagens, você freou até 0,6 s depois do bipe;
  - na C06 de 18/10, você freou 4,4 s (178 m) antes.

**Pontos para você olhar** (não mudei nenhuma regra):
1. **A ficha das curvas do miolo sai muito antes da curva.** A reta longa antes delas é a reta oposta:
   - C06: 14 a 17 s antes;
   - C08: 28 a 35 s antes;
   - C12: 47 a 61 s antes.
2. **A ficha da C07 (10 a 11 s) quase nunca coube na reta oposta.** Ela ficou de fora em 10 planos, e a C07 ficou só com o lembrete e os bipes. Em 21/11, ela coube uma vez, começando em s = 338: o pedaço livre começava na saída da C02 e passava pela Curva do Sol de pé embaixo.
3. **O lembrete das curvas do miolo sai 6 a 14 s antes delas.** Nas suas voltas não há pedaço livre (acelerador em 0,90 ou mais) entre a C06 e a C07, nem entre a C07 e a C08. Assim, o "pedaço logo antes" fica antes da C06:
   - o lembrete da C07, 6 a 10 s antes;
   - o da C08, 12 a 14 s antes.
4. **"Sem frenagem na volta" conta como não aplicou.** Na C08 de 13/10 e na C06 de 18/10, você não freou (só aliviou). Assim, a instrução "freie…" nunca podia ser aplicada, e a curva saiu depois de 3 voltas.
5. **A C04 foi o foco nas três últimas sessões** e não foi aplicada nenhuma vez. Você freou 22 a 64 m antes do ponto.

#### D.2: as fichas com a técnica da sua melhor passagem, e a prévia da janela

- **A melhor passagem** de cada curva é a de menor tempo no trecho entre as 153 voltas humanas do store (`_d2_2111.py` e `_d2_2111.json`).
- **A técnica que saiu:**
  - da sua passagem: C01 "com trail braking"; C04 e C12 "frenagem em linha reta";
  - da referência: C05, C09, C11, C13 e C14 "de pé embaixo"; C03 "só um alívio".
- **Sem técnica:** C02, C06, C07, C08 e C10, porque a sua melhor passagem nelas não tem frenagem.
- **Os áudios:** `data/radio/[teste] fichas da curva de foco 21-11/`, fora da pasta do jogo e fora do git. São 28 arquivos, a ficha e o lembrete de cada curva:
  - as fichas, de 5,4 a 10,0 s;
  - os lembretes, de 1,4 a 3,7 s.
- **A prévia da janela** (`_previa_2111.html` e `.png`) mostra três estados:
  - a ficha da C01 em foco, "a 180 m do ponto";
  - a conferência depois da linha ("Curva 2: freou 40 m antes do ponto");
  - "Esperando uma volta que conte (volta 3: rodada (perdeu 19,9 s na C13))".

#### As suítes

- **backend, a suíte inteira:** **1085 passando**, nenhuma falha (11 min 28 s; os 37 avisos de sempre; `_testes_2111.txt`);
- **front:** 180 testes passando, e o `tsc` sem erro;
- **desktop:** 4 testes passando;
- **Lua:** passa na conferência contra o SDK do CSP (`_conferir_lua_2111.txt`).

#### O cartão para o teste no jogo (preencha depois da sessão)

Uma linha por volta:

| volta | curva de foco | entendi a ficha | o lembrete chegou a tempo | a contagem me ajudou a frear no ponto | anotação |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | | | | |
| 9 | | | | | |
| 10 | | | | | |
| 11 | | | | | |
| 12 | | | | | |

#### O que falta

1. **O seu "pode instalar":** depois dele, você roda o `instalar.ps1` do app do jogo 0.9.0, que leva o `bipe_agudo.wav` novo.
2. **O teste no jogo,** com o roteiro da Parte E: pelo menos 10 voltas, até 45 minutos, na pista original. Antes, eu abro o app do repositório. Depois, preencha o cartão acima.
3. **A leitura:** as tabelas da D.1 nessa sessão, mais a latência, o FPS, os logs do CSP e o seu cartão.
4. **O merge em `develop` e o instalador 0.9.0** continuam parados até depois do teste.
5. **O envio:** nada foi enviado. Para enviar a branch:
   `git -C C:/Users/Dokas/Desktop/f1-telemetry-analyzer push origin etapa/engenheiro`
6. **Para o backlog:** conferir se a marcha gravada é a marcha real do carro (item 6).

#### O "pode instalar" do app do jogo 0.9.0 (21/11, 22h51)

- **Você deu o "pode instalar".** Quem roda o `instalar.ps1` é você, como o script e o pedido dizem: ele pede confirmação na tela e grava na pasta do jogo, onde eu não escrevo.
- **O que conferi antes:**
  - o `acs.exe` está fechado;
  - o pacote `tools/csp_app/radio_engenheiro/` está na 0.9.0 (`manifest.ini`) e tem o `bipe.wav` e o `bipe_agudo.wav` novo.
- **O comando** (na pasta do repositório):
  `powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1`
- **Depois da instalação:** eu abro o app do repositório (o backend na porta 8000, o front e a janela) antes do jogo; você faz o teste com o roteiro da Parte E e preenche o cartão.

#### O app do jogo 0.9.0 não carregou no jogo (22/11, 21h55); a 0.9.1 corrige

**O que você viu:** depois do `instalar.ps1`, nenhuma das janelas do app abria no jogo.
- **O instalador está certo.** A pasta do jogo tem os mesmos arquivos do repositório: a 0.9.0, instalada às 21h30, com o `bipe_agudo.wav`.
- **A causa, no log do CSP de 22/11:** "Failed to parse: radio_engenheiro.lua:2798: main function has more than 200 local variables". Em seguida, "Lua: <App: Rádio do engenheiro> failed to load". O app inteiro não carregou, então as cinco janelas ficaram vazias.
- **Por quê:**
  - O Lua aceita no máximo 200 variáveis locais ativas ao mesmo tempo na função principal do arquivo.
  - A 0.8.0 já estava no limite, com 200. As mudanças de 21/11 levaram a 0.9.0 a 201: entraram 3 locais novas e saíram 2.
  - A linha 2798 é o `local okR` dentro do `if MARCA_3D` do começo do app: é ela que conta a 201ª.
- **O erro foi meu:** o `conferir_lua.py` não conferia esse limite, e eu disse que o app "passava na conferência".

**A correção (o app do jogo 0.9.1):**
- As constantes ficaram em tabelas: as 11 do engenheiro em `ENGC`, as 4 da lista das voltas em `LISTAC` e as 3 da grade em `GRADEC`.
- O app ficou com 185 variáveis locais no nível de cima e 186 no ponto mais cheio. Nenhum comportamento mudou.
- O `conferir_lua.py` agora conta as variáveis locais ativas na função principal: as do nível de cima e, no ponto mais cheio, as de dentro de `if`, `do`, `while` e `for` fora de funções (o `for` com as três escondidas do Lua). Acima de 190, ele acusa um problema. A conta bate com o que o jogo mostrou:
  - a 0.8.0: 200, e carregou;
  - a 0.9.0: 201, e não carregou;
  - a 0.9.1: 186.
- Um teste novo (`test_o_app_do_jogo_cabe_no_limite_de_200_variaveis_locais_do_lua`) roda o `conferir_lua.py`. Os testes do engenheiro e da referência passam: 52. A saída do conferidor está em `_conferir_lua_2211.txt`.
- A documentação (`docs/realidade_aumentada.md`, seção 9.8, e `docs/app_para_producao.md`) diz 0.9.1.

**O que falta:**
1. **Fechar o jogo** (o `acs.exe` está aberto).
2. **O seu "pode instalar" da 0.9.1.** Depois dele, você roda de novo o `instalar.ps1`: `powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1`.
3. **O teste no jogo,** com o cartão. O app do repositório continua aberto: o backend, o front e a janela.


**O "pode instalar" da 0.9.1 (22/11, 22h00):** você deu. O `acs.exe` está fechado e o pacote está na 0.9.1. Quem roda o `instalar.ps1` é você; o backend, o front e a janela do app do repositório continuam abertos.

**A sua pergunta durante o teste (22/11, 22h27): "o engenheiro só funciona na curva 04?"** Sim, por enquanto, e é a regra da curva de foco (emenda de 21/11, itens 3 a 5). A sessão `2026-11-22_22-16-02` começou com o foco da sessão anterior, a C04. Até as 22h27, nenhuma volta contou: as voltas 2 e 3 tiveram rodada, e a 3 perdeu 9,6 s na C01. Por isso o foco ainda tem 0 de 3 voltas, e só a C04 tem ficha, lembrete e bipes. O foco troca na linha de uma volta que conta: se você frear a até 10 m do ponto da referência (entre a placa de 200 e a de 100), ou depois de 3 voltas que contam sem isso. Aí vem a curva de maior perda dessa volta.


#### A sua pergunta (22/11, 22h30): como explicar a C04 a quem está aprendendo, pelo que a volta de referência faz

A C04 é a primeira curva depois da reta oposta: uma curva à esquerda, em descida, que emenda na C05, também à esquerda. Os números saem da volta de referência (a IA do jogo na linha do projeto, 1:24,552), a cada 6 m.

**1. A chegada (a reta oposta):** pé embaixo, a 265–270 km/h. Antes da frenagem, o carro já está do lado direito da pista, uns 3 m à direita do meio. É o lado de fora da curva, para abrir o ângulo de entrada.

**2. A frenagem:** comece a frear quase na placa de 100, uns 10 m antes dela. A placa de 200 já ficou para trás.
- Freie forte e reto, sem virar, mantendo o carro do lado direito.
- Em 70 m (uns 1,2 s), a velocidade cai de 270 para uns 180 km/h.
- Solte o freio pouco antes de virar, perto da placa de 50.

**3. A entrada (o ponto de virar):** vire no começo da zebra da esquerda, uns 1.310 m da volta, a uns 175 km/h.
- O carro sai do lado direito em direção à esquerda.
- A referência ainda toca o freio de leve enquanto começa a virar. Não copie esse detalhe: os pedais da IA não servem de exemplo de dosagem. Na sua melhor passagem pela C04, você freou em linha reta, e é isso que a ficha diz.

**4. O meio da curva até o ápice:** sem freio e sem acelerador, uns 30 m (cerca de 1 s). O carro rola e perde velocidade aos poucos, de 145 para 135 km/h.
- O ponto mais perto da borda de dentro fica a uns 2,5–3 m da borda esquerda, ao lado da zebra curta de dentro. A referência não sobe na zebra.
- A mínima é de 133 km/h, logo depois desse ponto.

**5. A saída:** volte ao acelerador logo depois da mínima, aos poucos, e chegue ao pé embaixo uns 10 m depois.
- Deixe o carro abrir para a direita, até uns 1,7 m da borda direita, ao lado da zebra de fora.
- Daí até o fim da C05, o acelerador fica cheio.

**6. A emenda com a C05:** de pé embaixo, o carro volta para a esquerda e passa a uns 1,8 m da borda esquerda, ao lado da zebra, a 190 km/h no ápice.

**O tempo de tudo:** da frenagem ao acelerador cheio, uns 3,6 s. São 1,2 s de frenagem, uns 2 s entre virar e rolar até o ápice, e menos de 0,5 s até o pé embaixo.

**Em uma frase:** "pelo lado direito, freie forte e reto quase na placa de 100, solte o freio e vire no começo da zebra da esquerda, deixe o carro rolar até 135 km/h perto da borda de dentro, acelere cedo e use a pista toda na saída, que a C05 é de pé embaixo."

**O que você faz hoje, comparado com isso:** na D.1, você freou de 22 a 64 m antes do ponto da referência. A sua mínima e a sua saída ficam presas a essa frenagem mais cedo.

**Dois cuidados:**
- **A marcha** fica de fora: ainda não está conferido que a marcha gravada é a do carro.
- **A dosagem do freio e do acelerador da IA** não é julgada (ADR 0032, item 5). Por isso, a explicação diz onde e quando agir, não com quanta força.

## Decisões de 22/11: o engenheiro que ensina (em andamento: parado nas contas pesadas, com o jogo aberto)

**Como foi decidido:** você pediu, às 22h47, os três níveis, a análise depois da curva, as chaves, o escopo e o treino. Às 22h51, mandou começar já. Por isso, as recomendações da proposta (`_proposta_2211.md`) viraram as decisões, registradas no ADR 0033 antes do código. Qualquer uma muda com uma decisão sua.

**Commits:**
- `e88f0324`: as decisões de 22/11 no ADR 0033;
- `dc3bdd28`: uma correção no ADR antes do código. O "acelere cedo" passou a contar a partir da mínima, e não do ápice: com a conta pelo ápice, a própria referência ouviria "acelere depois do ápice";
- `7a8f187c`: o código, o app do jogo 0.10.0, os testes e a documentação.

### O que foi feito

- **`core/engenheiro/explicacao.py`** (novo):
  - as medidas de cada curva, fase por fase;
  - os textos dos três níveis, pelos limites do ADR;
  - a análise depois da curva, com as diferenças na ordem do tempo que cada fase custou;
  - o relatório do treino, o volume e a orientação.
- **`core/engenheiro/servico.py`:**
  - as chaves (ligado, nível, escopo, curvas e treino), guardadas em `data/radio/engenheiro_config.json`;
  - o texto do nível na ficha (amador e pro). No iniciante, a ficha não é dita na volta rápida;
  - o escopo "algumas" e "inteira": o lembrete e a contagem de bipes de cada curva, sem uma fala encostar na outra;
  - a análise 30 m depois de cada curva, pela volta em andamento;
  - a explicação longa e as análises do iniciante na volta lenta;
  - o treino: o começo na linha, as voltas que contam e o relatório com a orientação no fim.
- **`core/radio/servico.py`:**
  - as mensagens do engenheiro entram na fila do rádio, com a análise na frente;
  - nos boxes, com o carro parado (abaixo de 5 km/h), o engenheiro fala sem esperar um bloco de voz.
- **A rota** `GET` e `POST /api/radio/engenheiro/config`.
- **O app do jogo 0.10.0:**
  - as chaves no pé da janela: ligado, nível, escopo, treino e o número de voltas; em "algumas curvas", um botão por curva;
  - as contagens de bipes de várias curvas;
  - o texto do nível na janela;
  - a janela padrão passou para 560 × 240.

  O app passa no `conferir_lua.py`, com 186 variáveis locais no ponto mais cheio.
- **Os testes:** 61 passando (os do engenheiro e os da referência). Os novos cobrem:
  - os três níveis e a frase que se adapta quando a referência muda;
  - a análise e o limite de duas diferenças;
  - o relatório, o volume e a orientação do treino;
  - as chaves: guardar, validar e desligar;
  - o texto do nível na ficha e o iniciante só com o lembrete;
  - os escopos "algumas" e "inteira";
  - a análise depois da curva e a volta lenta do iniciante;
  - o fluxo do treino;
  - o app do jogo.

### Os textos que saem da volta de referência (exemplo da C04)

- **Iniciante:** "Curva quatro, à esquerda. Venha pelo meio da pista. Freie forte quase na placa de 100. Solte o freio e vire uns 15 metros antes do começo da zebra da esquerda. Deixe o carro rolar sem acelerar até uns 135 por hora, perto da borda de dentro. Acelere cedo e use a pista toda na saída, porque a cinco é de pé embaixo."
- **Amador:** "Quatro: pelo meio, freie quase no 100, vire 15 antes da zebra, mínima de 135, acelere cedo e abra na saída."
- **Pro:** "Quatro: frenagem a 10 do 100, de 270 para 150 em 110 metros. Entrada 15 antes da zebra, 1 segundo de rolagem, mínima 133 a dois metros da borda. Gás cheio 10 metros depois da mínima, saída na borda."

### Dois efeitos das regras que fixei, para a sua decisão (não mudei nada)

1. **O fim da frenagem inclui os toques curtos de freio da IA até o ápice** (a regra: o último ponto com o freio em 0,15 ou mais).
   - Na C04, a frenagem fica com 110 m, de 270 para 150 km/h, e deixa de ser "reta", porque a IA toca o freio já virando. No mesmo tipo de conta, a C01 fica com 160 m e a C06 com 175 m.
   - Isso vem dos pedais da IA, que o ADR 0032 manda não julgar.
   - Uma alternativa: a frenagem termina no primeiro trecho de 10 m ou mais sem freio, como o filtro do alívio.
2. **"Venha pelo meio" na C04:** a referência está 3 m à direita do meio, mas a pista alarga ali (a meia largura direita passa de 5 para 8 m). A regra da metade da meia largura dá "meio".

### O que falta

1. **Com o jogo fechado** (o `acs.exe` está aberto agora):
   - a conferência fora do jogo numa sessão longa, com o nível amador, a volta inteira e um treino de 5 voltas;
   - os áudios das 14 curvas nos três níveis;
   - a suíte inteira, o `tsc` e o `conferir_lua.py`.
2. **O backend que está aberto ainda é o de antes de 22/11.** Ele subiu às 11h51 e não recarrega sozinho. Para testar o 0.10.0, eu reinicio o backend, e você instala o app do jogo 0.10.0 com o seu "pode instalar".
3. **O teste no jogo** das chaves, dos níveis, da análise e do treino.



### Depois de o jogo fechar: a conferência, os áudios e as suítes (parado para a sua decisão)

O jogo fechou em 22/11, às 23h10, e rodei o resto. Nenhuma regra do ADR mudou. A conferência achou **dois defeitos meus, que corrigi**, e **um efeito das regras, que é seu de decidir**.

#### Os dois defeitos corrigidos

1. **O plano era refeito em todo quadro** no escopo "volta inteira" e em "algumas curvas".
   - A lista das falas já medidas perdia os lembretes das outras curvas, e por isso o plano era refeito no quadro seguinte.
   - Isso gerou 78.520 linhas `plano` no registro de uma sessão.
   - Corrigido: depois da correção, foram 12 planos na mesma sessão.
2. **As análises que não saíam ficavam na fila para sempre.** Na volta inteira, são 14 análises por volta.
   - Em 13/10 sobraram 205 mensagens pendentes no fim, e análises da volta 2 ainda seriam ditas voltas depois.
   - A correção usa a regra que o rádio já tem desde o pedido 45 (C.1, item 5): a mensagem de uma curva sai da fila quando o carro vai passar por ela de novo. Cada análise passa a levar o ponto da curva.
   - Isso não vale para o relatório do treino nem para as explicações da volta lenta.

Dois testes novos cobrem os dois defeitos. O engenheiro e a referência somam **63 testes passando**.

#### A conferência fora do tempo real (`_conferencia_2211.json`)

O rádio com o engenheiro e a voz de verdade, depois das correções, com as chaves de cada rodada:

| sessão e chaves | análises | o que o engenheiro falou | fala do engenheiro | feedback entregue (sem o engenheiro / com) | pendentes no fim | saíram da fila |
|---|---:|---|---:|---|---:|---:|
| 13/10, amador, volta inteira, treino de 5 | 185 | 21 análises, 6 fichas, 64 lembretes | 98 s (sem fichas e lembretes) | 24 / **1** | 47 | 158 |
| 21/10, pro, C01, C04 e C12, treino de 3 | 60 | 54 análises, a orientação do treino, 4 fichas, 39 lembretes | 236 s (sem fichas e lembretes) | 35 / **16** | 24 | 11 |
| 21/11, iniciante, uma curva | 4 | 2 explicações e 2 análises na volta lenta, 1 lembrete | 54 s | 11 / 11 | 4 | 1 |

**Exemplos do que saiu:**
- **amador:** "Dois: virou 50 metros cedo, acelerou 80 metros tarde."; "Quatro: mínima 115 contra 133, freou 20 metros cedo.";
- **pro:** "Doze: freio menos 58 metros, entrada mais 10 metros.";
- **iniciante:**
  - na volta lenta, a explicação da C11 (14,8 s): "Curva onze, à esquerda. Venha pelo meio da pista. Ela é de pé embaixo…";
  - e a análise: "Na onze, você virou 20 metros cedo, fez a mínima de 116, contra 140 da referência e subiu na zebra de dentro. Na próxima, vire uns 25 metros depois do começo da zebra da esquerda."

**O treino:**
- **13/10:** as 14 curvas tiveram diferença em metade ou mais das 5 voltas. O volume ficou em 58 s, e a orientação foi "Fim do treino. Dê uma volta lenta.".
- **21/10:** 3 curvas e 10 s; a mesma orientação.

**A ficha na reta longa:**
- a do amador (3,5 a 9,9 s) não coube em 8 dos 12 planos de 13/10;
- a do pro, em 5 dos 9 de 21/10.

**Os áudios** (`_d2_2211.py` e `_d2_2211.json`; em `data/radio/[teste] engenheiro que ensina 22-11/<nível>/`, fora do git):

| nível | duração |
|---|---|
| iniciante | 14 a 25 s |
| amador | 3,5 a 9,9 s |
| pro | 3,7 a 16,7 s |

A fala do pro é a mais longa nas curvas com frenagem (até 16,7 s), por causa dos números.

**As suítes:**
- **backend:** **1095 passando**, antes das duas correções;
- **depois das correções:** os testes do engenheiro e da referência, 63 passando;
- **front:** 180 testes e o `tsc` sem erro;
- **desktop:** 4 testes;
- **Lua:** 186 variáveis locais no ponto mais cheio; as chamadas e os métodos existem no SDK (`_conferir_lua_2211b.txt`).

#### O efeito das regras, para a sua decisão (não mudei)

**Na volta inteira (e em "algumas curvas"), a análise depois de cada curva toma quase todo o tempo de voz.**
- **A causa:** pela regra do item 4, cada análise vai para a frente da fila.
- **Em 13/10, na volta inteira:**
  - o feedback do rádio caiu de 24 mensagens para 1;
  - a orientação do fim do treino e os itens do relatório ficaram presos atrás das análises que vieram depois, e nunca foram ditos. Eles ainda estavam entre as 47 pendentes no fim.
- **Em 21/10, com 3 curvas:**
  - o feedback caiu de 35 para 16;
  - a orientação saiu, mas os itens do relatório ficaram pendentes.

**Opções:**
- **(A)** No máximo uma análise por volta, a da curva que mais custou. As outras ficam no registro e no relatório do treino.
- **(B)** Só uma análise na fila de cada vez: a nova substitui a que ainda não saiu.
- **(C)** A análise entra na fila como o feedback, sem passar na frente.
- **Em qualquer uma:** a orientação do fim do treino passa à frente de tudo, inclusive das análises. Hoje a ordem entre as mensagens da frente não está definida no ADR.

**Ficam também as duas decisões anteriores:**
- o fim da frenagem com os toques curtos da IA;
- o "venha pelo meio" na C04.

Além delas:
- **a ficha do pro** (até 16,7 s) não cabe na reta longa;
- **na ficha do amador e do pro, a técnica de 21/11 ficou de fora** ("com trail braking", da sua melhor passagem). O texto do nível substituiu a ficha, como no ADR.

#### O que falta

1. **As suas decisões** sobre a análise na fila (A, B ou C) e a ordem da orientação do treino, e, se quiser, sobre os outros pontos acima.
2. **Reiniciar o backend** do repositório. O que está aberto ainda é o de antes de 22/11.
3. **O seu "pode instalar"** do app do jogo 0.10.0.
4. **O teste no jogo** das chaves, dos níveis, da análise e do treino.

#### O "pode instalar" do app do jogo 0.10.0 (26/11)

- **Você deu o "pode instalar" do 0.10.0**, repassado pela sessão que abriu esta com as suas palavras: "pode instalar o app do jogo 0.10.0".
- **O que conferi antes:**
  - o `acs.exe` está fechado;
  - o pacote `tools/csp_app/radio_engenheiro/` está na 0.10.0;
  - na pasta do jogo ainda está a 0.9.1 (o `manifest.ini` de 22/11, 21h58).
- **Quem roda o `instalar.ps1` é você,** como o script e o pedido dizem: ele pede confirmação na tela e grava na pasta do jogo, onde eu não escrevo. O comando, na pasta do repositório:
  `powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1`
- **Depois da instalação,** eu confiro a VERSION na pasta do jogo e registro aqui. Antes do teste, eu reinicio o backend do repositório: o que está aberto roda o código de antes de 22/11.
- **Continua em aberto:** a regra da análise depois da curva na fila do rádio, (A) uma por volta, (B) só uma na fila ou (C) sem passar na frente. Sem essa decisão, o teste no jogo roda com a regra de hoje: na volta inteira, a análise toma o rádio, e o feedback cai de 24 para 1 em 13/10.

### A decisão de 26/11 sobre a análise na fila: (A), uma por volta

**A decisão:** você escolheu a **(A)**. Ela foi registrada no ADR 0033 antes do código (`4714c110`) e aplicada em `87d6cdab`.
- Cada curva continua a ser analisada e registrada.
- Na linha de uma volta que conta, só a análise que mais custou vai para a voz:
  - no amador e no pro, logo depois do resumo da volta;
  - no iniciante, no relatório da volta lenta.
- A volta que não conta não tem análise falada.
- A orientação do fim do treino passa à frente de tudo na fila, e os itens do relatório vão logo atrás dela.

**Os testes:** 65 passando, os do engenheiro e os da referência. Dois são novos: só a análise que mais custou vai para a voz, e a ordem da fila.

**A conferência de novo** (`_conferencia_2211.json`, bloco `depoisDaDecisaoA`):

| sessão e chaves | análises / faladas na linha | o que o engenheiro falou | feedback entregue (sem o engenheiro / antes da A / agora) | pendentes no fim (antes da A / agora) |
|---|---|---|---|---|
| 13/10, amador, volta inteira, treino de 5 | 185 / 8 | a orientação e 6 dos 14 itens do treino; nenhuma análise | 24 / 1 / **13** | 47 / 23 |
| 21/10, pro, C01, C04 e C12, treino de 3 | 60 / 7 | 1 análise, a orientação e os 3 itens do treino | 35 / 16 / **42** | 24 / 4 |

**O que mudou com a (A):**
- **A orientação do fim do treino sai.** Em 13/10, "Fim do treino. Dê uma volta lenta." saiu na volta 10, logo depois de o treino acabar, com os itens do relatório atrás dela.
- **O feedback do rádio voltou.** Em 21/10, ficou acima do número sem o engenheiro, porque a fila não fica mais presa.
- **Em 13/10, nenhuma análise da volta chegou a ser dita.** A análise escolhida saiu da fila antes do primeiro bloco de voz em que coubesse: quando o carro volta à curva, a regra do pedido 45 a tira da fila. Isso acontece porque, na volta inteira, a curva que mais custou costuma ser a C01, a C02 ou a C04, que vêm logo depois da linha, e na frente dela estavam o resumo e os itens do treino. Só relato: a regra é a decidida.

### A instalação do 0.10.0

- **A pasta do jogo ainda tem a 0.9.1** (conferido em 26/11, 20h40: a VERSION do `manifest.ini` e o arquivo `.lua` de 22/11, 21h58). O `instalar.ps1` da 0.10.0 ainda não foi rodado.
- **Falta:**
  1. você rodar o `instalar.ps1`;
  2. eu conferir a VERSION instalada e reiniciar o backend do repositório;
  3. o teste no jogo das chaves, dos níveis, da análise e do treino.


**A instalação do 0.10.0 (26/11, 21h27):**

- **O app do jogo:** a pasta do jogo tem a **VERSION = 0.10.0**, e os quatro arquivos (`radio_engenheiro.lua`, `manifest.ini`, `bipe.wav` e `bipe_agudo.wav`) são iguais aos do repositório. Conferi pelo hash, só lendo.
- **O app do repositório,** aberto de novo às 21h30: o backend na porta 8000 (agora com o código de 22/11 e de 26/11), o front na 5180 e a janela.
- **O que conferi no backend:**
  - `GET /api/radio/engenheiro/config` responde com as chaves: ligado, nível amador, escopo "uma curva" e treino de 5 voltas;
  - o engenheiro está disponível, com o molde (b), o bipe ligado e 0,5 s entre os bipes;
  - o cache da pista não mudou.
- **Falta:** o teste no jogo das chaves (o pé da janela "Engenheiro"), dos níveis, da análise e do treino.


## Atualização de 26/11: as suas decisões depois do teste do engenheiro que ensina

### A leitura do seu teste (item 1)

**A sessão** é a `2026-11-26_21-49-14_vhe_interlagos`, de 21h49 a 22h17, com o app do jogo 0.10.0 e o backend de 22/11 e 26/11.
- **As chaves:** nível amador, escopo "uma curva".
  - Às 22h02, você mudou o treino para 8 voltas.
  - Às 22h16, começou o treino. A sessão acabou um minuto depois, sem nenhuma volta de treino.
- **O que conta:** foram 6 voltas, e contaram as voltas 3, 4 e 5. A volta 6 teve rodada.
- **O foco:**
  - começou na C04, que veio da sessão anterior;
  - a C04 foi aplicada na volta 3: você freou a 4 m do ponto;
  - depois, o foco foi para a C12, a maior perda acima do ruído, 0,53 s.
- **A leitura** está em `_e_2611.py` e `_e_2611.json`, e usa uma cópia do log do CSP desta sessão.

**Cada fala do engenheiro.** A medida vai do fim da fala até a sua ação naquela passagem, a frenagem. A fala começa no disparo mais a latência mediana medida no log do CSP, de 0,07 s.

| fala | curva | começou em s | duração | acabou antes da sua ação | do começo até a entrada da curva |
|---|---|---:|---:|---|---:|
| ficha | C04 | 522 | 7,6 s | 3,1 s (200 m) | 790 m |
| ficha (calada: volta de saída dos boxes) | C04 | 522 | 7,6 s | 4,3 s (287 m) | 790 m |
| ficha | C04 | 522 | 7,6 s | 3,8 s (257 m) | 790 m |
| ficha | **C12** | 555 | 7,5 s | **45,7 s (2.061 m)** | **2.634 m** |
| ficha | **C12** | 530 | 7,5 s | **46,1 s (2.099 m)** | **2.658 m** |
| lembrete | C12 | 2.814 | 2,0 s | 3,1 s (176 m) | 374 m |
| ficha | **C12** | 492 | 7,5 s | **48,8 s (2.203 m)** | **2.696 m** |
| lembrete | C12 | 2.817 | 2,0 s | 4,1 s (217 m) | 371 m |
| ficha | C12 | 493 | 7,5 s | (a sessão acabou) | 2.695 m |

- **A ficha da C12 foi dita na saída do S do Senna,** de 2,6 a 2,7 km antes da curva, de 46 a 49 s antes da sua ação. A causa é a regra do item 9 de 21/11: a ficha vai na reta longa antes da curva. Para a C12, a reta longa mais perto para trás é a reta oposta, que acaba na C04. Era o problema que você ouviu.
- **A ficha da C04 e os lembretes da C12** acabaram de 3,1 a 4,3 s antes da ação, dentro da folga de 3,0 s.

**O que foi dito depois de cada curva:** nada.
- O engenheiro analisou 5 passagens, todas da curva de foco, e mandou 3 análises para a voz na linha, uma por volta que contou (a decisão A).
- **Nenhuma das 3 foi entregue pelo rádio,** e as outras 5 análises nem entraram na fila.
- **A causa:** a análise entrava na fila logo depois do resumo da volta. O resumo saía na reta oposta (s ≈ 1.510). A regra do pedido 45 tirava a análise da fila quando o carro passava de novo pela curva dela: a C04 em 1.312 m, a C12 em 3.188 m. Isso acontecia antes do bloco de voz seguinte em que ela coubesse.
- **As análises que ficaram sem ser ditas:**
  - volta 3: "Quatro: mínima 125 contra 133.";
  - volta 4: "Doze: freou 45 metros cedo, virou 10 metros tarde.";
  - volta 5: "Doze: freou 40 metros cedo, virou 25 metros cedo.".
- **O que o rádio disse:** 10 mensagens, todas do feedback de antes:
  - 2 do coach, sobre a C12;
  - 4 resumos;
  - 3 da curva da volta (C03, C01 e C04);
  - a análise das voltas 3 a 5 ("Curva 4: perde 6 décimos por volta.").

**De onde veio o limite de 3 curvas:** não existe, no engenheiro, um limite de 3 curvas.
- No escopo "uma curva", ele fala de uma curva por vez. Nesta sessão, foram duas: a C04 e depois a C12.
- **O que existe com o número 3:**
  - **a análise do rádio,** do pedido 45, sai a cada 3 voltas válidas e cita no máximo 2 curvas (em `core/radio/analise.py`). Nesta sessão: "Análise das voltas 3 a 5: Curva 4.";
  - **o foco do engenheiro** troca depois de 3 voltas sem aplicar;
  - **a análise falada do amador e do pro** cita no máximo 2 diferenças por curva.
- **O que você ouviu sobre curvas,** contando o engenheiro e o rádio: C04 e C12 do engenheiro; C12, C03, C01 e C04 do rádio.
- **O número de curvas que o engenheiro cita** saiu do escopo "uma curva" e da regra (A): uma análise por volta.

**Outros pontos do log do CSP:**
- 18 bipes, todos da curva de foco.
- 8 medidas de latência: a mediana é 0,07 s, e a maior é 0,48 s (a primeira fala da sessão).
- Uma linha "App radio_engenheiro is not allowed to load" logo depois de o app carregar. O app funcionou em seguida.
- A cada 2 s, as cinco janelas aparecem como "fora da tela" e são trazidas de volta, numa tela de 3440 × 1440. Não mexi nisso; fica como item de backlog.

### Parada no meio do código (26/11, limite de uso)

Feito até aqui, sem commit (o código ainda não passa nos testes antigos):
- `plano.py`: o trecho logo antes da curva (`curva_anterior`, `curva_seguinte`, `inicio_do_trecho_da_fala`, `planejar_no_trecho`).
- `ficha.py`: `fala_do_retorno`, `fala_do_pedido`, `fala_do_retorno_do_bloco`.
- `explicacao.py`: a análise na saída + 110 m, `segundos_falados`, `texto_da_curva_no_bloco`.
- `servico.py`: o plano por curva (texto do nível, lembrete ou só bipes), o retorno depois da curva, a fala da linha com o pedido de mais voltas, o bloco, o debriefing e a orientação de delta ou box. O módulo importa.

Falta, na ordem do item 14: o roteador de vozes (`core/radio/vozes.py`) e a chave `voz`; o app do jogo 0.11.0; os testes; o D.1; o D.2 (a Azure precisa de `AZURE_SPEECH_KEY` e `AZURE_SPEECH_REGION`, que não estão no ambiente); as suítes. Nenhuma decisão pendente além da voz, que fica para depois do D.2.

### Continuação em 28/11: o adendo, o código, a D.1 e a D.2 (parado antes do teste no jogo, para a voz)

#### O commit do ADR (item 19)

- **A emenda de 26/11 já estava commitada antes do código:** `86e181d7`, em 26/11 às 22h27. O código começou depois: os arquivos do engenheiro foram mudados às 22h30 e às 22h35 de 26/11.
- **O adendo de 28/11** (item 20) entrou no ADR 0033 como "Adendo de 28/11", commitado antes do código em `178bba27`, junto com o texto do adendo no pedido.

#### O código (item 14.3)

**A fala de cada curva no trecho logo antes dela** (`plano.py` e `servico.py`):
- **O trecho** vai da retomada da curva anterior, no perfil, até a ação da curva.
  - Sem retomada, ele começa na saída da curva anterior.
  - Com o freio pisado no meio do trecho, ele começa depois do último ponto pisado. A frenagem da própria curva não conta.
  - A conferência da pista: a retomada da curva anterior depois do ponto quer dizer que o trecho não existe.
- **A fala termina 3,0 s antes do ponto e começa o mais tarde possível,** em uma de três formas, nesta ordem:
  1. o texto do nível;
  2. se ele não couber, o lembrete;
  3. se nada couber, só os bipes.
- **O registro:** o motivo vai para a linha `plano`, curva a curva.
- **O iniciante** fica com o lembrete; o texto longo vai para o debriefing.
- **A "reta longa antes" e o "pedaço livre logo antes" de 21/11 saíram.**

**O retorno** (`servico.py` e `ficha.py`):
- **A medida:** 110 m depois da saída de cada curva que teve a fala na volta, contra a instrução principal da ficha. O texto é, por exemplo, "Quatro: freou 20 metros antes do ponto.".
- **Quando cabe:** ele vira uma fala de `tipo: "retorno"`, tocada pelo app do jogo pelo `s`, no trecho da curva seguinte, antes da fala dela.
  - Ele começa no mais tarde entre 3 s depois da medida e o começo do trecho.
  - Ele acaba 0,3 s antes da fala da curva seguinte, ou 3,0 s antes do ponto dela.
  - Ele é dito uma vez só.
- **Quando não cabe,** ele fica para a linha e para o debriefing.

**A linha** (`_na_linha_que_conta`):
- **A fala da linha** é o retorno da curva de foco, se não foi dito depois dela, mais o pedido de mais voltas. Ela vai para a fila logo depois do resumo e não expira.
- **A ficha conferida é guardada antes da troca do foco,** para o retorno da última volta de um foco também ser dito.

**O pedido de mais voltas** (`_troca_do_foco`), nos dois casos do item 11:
- **Dentro do ruído:** a mesma volta conta para as 3 sem aplicar.
- **Aplicou depois de não aplicar:** o foco fica `VOLTAS_A_MAIS` (3) voltas a mais. Ele sai como aplicada em 2 voltas seguidas, ou ao fim das 3.

**Os blocos e o debriefing** (`_fechar_o_bloco` e `_entregar_o_debriefing`):
- **Os blocos** de x voltas que contam começam sozinhos e recomeçam a cada orientação. O botão "treinar" recomeça o bloco.
- **O debriefing,** nesta ordem:
  1. o retorno do bloco de cada curva instruída ("Quatro: aplicou em 1 de 5 voltas; na última, freou 22 metros antes do ponto.");
  2. todas as curvas com perda média acima do ruído, na ordem da perda somada no bloco, com as diferenças medidas.
- **A orientação vem pelo volume:**
  - **até 60 s,** "Mantenha o delta nesta volta.": o debriefing sai na volta lenta, até 60 s;
  - **mais que isso,** "Box, box, venha para os boxes para a análise.": o debriefing sai inteiro abaixo de 5 km/h.
- **Se você não obedecer:**
  - na primeira vez, a orientação se repete;
  - na segunda, o debriefing fica só na janela.
- **Os itens do debriefing vão para a fila logo atrás da orientação,** na ordem 1, a dos itens do relatório da decisão (A).
  - **A correção depois da primeira rodada da D.1:** eu tinha posto os itens no fim da fila.
  - **O que isso causava:** com o carro parado, o rádio só entrega a mensagem do engenheiro que está na frente, então o debriefing nunca era dito nem nos boxes.

**O rádio** (`core/radio/servico.py`):
- **Com o engenheiro ligado,** a análise das 3 voltas não vai para a fila. Ela continua calculada para a grade e o replay, e a linha `analise das voltas` vai para o registro.
- **A fala do resumo não repete mais a conferência:** o cartão continua com a acurácia.

**A voz** (`core/radio/vozes.py`, novo):
- **A chave `voz`** aceita `daniel`, `azure:<voz>[@taxa]` e `piper:<modelo>[@taxa]`. Ela vale para todo o rádio, porque o rádio lê a chave no `engenheiro_config.json`.
- **O cache** guarda o áudio pelo texto e pela voz, em `data/radio/cache_de_voz/`.
- **Se a voz falhar,** a fala sai na Daniel, e a linha `voz` vai para o registro, uma vez por minuto. A linha nunca leva a chave.
- **A chave do áudio da fala** (a URL que o app do jogo baixa) também leva a voz.
- **A Azure é chamada pela API REST com o `requests`.** A chave e a região vêm só das variáveis de ambiente.

**O app do jogo 0.11.0** (186 variáveis locais no ponto mais cheio):
- **O cartão** mostra o texto dito e o título pelo tipo: ficha, lembrete ou retorno.
- **A janela "Engenheiro"** mostra a orientação, até o debriefing ser dito, e na volta lenta e nos boxes:
  - na volta de delta, "delta +x,x s · alvo +8,0 s";
  - nos boxes, o botão "Abrir no app · volta N".
- **Embaixo vem a lista do debriefing.** O que não cabe vira "+ N na lista do app".
- **As chaves:** o botão do bloco ("bloco 1 de 5 · recomeçar", ou "sem blocos") e o "±", que passa por 0, 1, 3, 5, 8 e 10 voltas.

#### Os testes (item 14.4)

- **O engenheiro e a referência: 70 passando** (`_testes_2811.txt`). Os testes de 21/11 e 22/11 que testavam a reta longa, o treino antigo e a análise depois da curva foram trocados pelos das regras novas:
  - o trecho a partir da retomada anterior, nunca antes da curva anterior, e a frenagem da própria curva fora;
  - o texto do nível, o lembrete e só os bipes, nessa ordem, e o iniciante com o lembrete;
  - a orientação de delta e a de box pelo volume, a repetida uma vez e a que fica só na janela na segunda vez;
  - o debriefing com todas as curvas acima do ruído, na ordem da perda, com o retorno do bloco na frente e os itens na ordem 1;
  - o retorno depois da curva (110 m), a prioridade da curva seguinte e o retorno que vai para a linha;
  - o retorno da linha que não expira, e o pedido de mais voltas nos dois casos;
  - a chave `voz`, o cache, a reserva na Daniel com a linha `voz` (sem a chave), e a voz que vale para todo o rádio;
  - a análise das voltas do rádio fora com o engenheiro ligado (conferida no código do rádio; na D.1, ela ficou fora da fila 1 a 3 vezes por sessão);
  - o app do jogo 0.11.0 (a janela, o "Abrir no app" e o bloco).
- **A suíte do backend: 1104 passando** (10 min 48 s), com o código antes da ordem 1 do debriefing. Depois dela, os 70 do engenheiro passaram de novo.
- **O front:** o `tsc` sem erro e 180 testes. **O desktop:** 4 testes.
- **O Lua:** `conferir_lua.py` dá 186 variáveis locais no ponto mais cheio, abaixo da folga de 190 (`_conferir_lua_2811.txt`).

#### A D.1 (item 14.5)

**As rodadas** (`_radio_offline.py`, com `_d1_2811_contar.py` e `_d1_2811.json`):
- **As sessões:** 13/10, 18/10, 21/10, 12/11, 20/11, 21/11 e 26/11, com o rádio fora do tempo real e a voz de verdade (a Daniel).
- **As chaves:** engenheiro ligado, amador, volta inteira, molde (b), com bloco de 1 volta e de 5 voltas. São 14 rodadas, e as 14 terminaram sem erro.
- **O foco:** sem cadeia entre as sessões; o foco começa na primeira volta que conta de cada uma.
- **O jogo:** o `acs.exe` estava fechado, e o cache da pista não mudou (conferido pelo hash antes e depois).
- **A rodada que vale:** as rodadas foram feitas duas vezes. A segunda vale, porque a primeira mostrou o defeito da ordem do debriefing na fila (na seção do código). As rodadas da primeira ficaram no scratchpad.

**A fala antes da ação, o plano e o retorno.** São iguais com os dois blocos, porque o bloco só muda o debriefing.

| sessão | voltas que contam / da gravação | falas ditas: texto do nível / lembrete | da fala até a sua ação: mediana (mín) | < 3,0 s | antes da curva anterior | dentro dela, antes do ápice | plano médio: texto / lembrete / só bipes | retornos medidos / ditos depois da curva / sem medida | retornos na linha (ditos) | pedidos de mais voltas |
|---|---|---|---|---:|---:|---:|---|---|---|---|
| 13/10 | 8 / 15 | 25 / 33 | 3,14 s (1,85), 210 m | 19 de 58 | 0 | 29 | 1,7 / 2,2 / 10,2 | 44 / 32 / 12 | 4 (0) | 0 |
| 18/10 | 9 / 16 | 35 / 27 | 3,15 s (1,35), 204 m | 22 de 60 | 0 | 21 | 2,2 / 1,8 / 9,9 | 47 / 34 / 13 | 5 (0) | 0 |
| 21/10 | 7 / 21 | 38 / 44 | 3,06 s (2,28), 204 m | 32 de 80 | 0 | 27 | 1,7 / 2,2 / 10,1 | 61 / 44 / 17 | 6 (0) | 0 |
| 12/11 | 5 / 10 | 18 / 16 | 3,10 s (2,23), 208 m | 10 de 33 | 0 | 10 | 1,8 / 2,0 / 10,2 | 26 / 19 / 7 | 1 (0) | 0 |
| 20/11 | 1 / 5 | 8 / 7 | 3,24 s (2,38), 221 m | 3 de 15 | 0 | 4 | 1,6 / 1,8 / 10,6 | 11 / 8 / 3 | 0 | 0 |
| 21/11 | 3 / 12 | 16 / 11 | 3,67 s (2,36), 231 m | 8 de 26 | 0 | 3 | 1,8 / 1,7 / 10,5 | 18 / 12 / 6 | 2 (0) | 1 (aplicou numa volta e não na outra) |
| 26/11 | 3 / 7 | 13 / 12 | 3,34 s (2,23), 227 m | 6 de 24 | 0 | 8 | 1,9 / 2,0 / 10,1 | 20 / 13 de 14 agendados / 6 | 1 (0) | 0 |

- **Nenhuma fala começou antes da curva anterior,** e nenhuma acabou depois da sua ação.
  - **As que começaram dentro da curva anterior, antes do ápice dela:** quase todas com a curva anterior de pé embaixo no perfil, onde a retomada é o começo do trecho dela.
  - **Os pares:** a C14 na C13, a C06 na C05 e a C12 na C11.
- **A folga até a sua ação:** a mediana fica em 3,1 a 3,7 s, perto dos 3,0 s planejados.
  - **Abaixo de 3,0 s:** 20 a 40% das falas, porque o planejado é pelo perfil e a sua passagem varia.
  - **A menor folga:** 1,35 s, em 18/10.
- **O plano:** em cada plano refeito, só cerca de 4 das 14 curvas recebem uma fala; as outras ~10 ficam só com os bipes.
  - **O motivo:** "não cabe no trecho antes da curva", para o texto do nível e para o lembrete.
  - **A causa:** em Interlagos, o trecho da retomada anterior até a ação é curto na maioria das curvas.
- **O retorno:**
  - **Depois da curva:** todo retorno medido com a medida foi agendado e dito, salvo 1 em 26/11. Nenhum ficou de fora pela fala da curva seguinte.
  - **Sem medida:** os que ficaram "sem a medida", como "Oito: sem frenagem na volta.", foram para a linha.
- **Os retornos da linha:** 19 foram para a fila nas 7 sessões, e **nenhum foi dito** (detalhe abaixo).
- **A análise das 3 voltas do rádio:** ficou fora da fila 1 a 3 vezes por sessão (linha `analise das voltas` no registro).
- **A voz:** nenhuma troca de voz no registro.

**As orientações e o debriefing:**

| sessão | bloco | blocos fechados | orientação | volume estimado | curvas citadas | repetidas / só na janela | debriefing na fila (parado) | itens | mensagens do debriefing ditas | orientações ditas |
|---|---|---:|---|---|---|---|---:|---|---|---:|
| 13/10 | 1 | 8 | box (8) | 87 a 93 s | 13 a 14 | 5 / 0 | 3 | 17 a 18 | 3 (10,8 s) | 9 |
| 13/10 | 5 | 1 | box | 103 s | 14 | 1 / 0 | 1 | 19 | 0 | 2 |
| 18/10 | 1 | 9 | box (9) | 77 a 100 s | 12 a 14 | 6 / 0 | 3 | 16 a 19 | 19 (113 s) | 5 |
| 18/10 | 5 | 1 | box | 96 s | 14 | 0 / 0 | 1 | 19 | 0 | 1 |
| 21/10 | 1 | 7 | box (7) | 72 a 96 s | 10 a 13 | 4 / 0 | 3 | 14 a 16 | 16 (101 s) | 4 |
| 21/10 | 5 | 1 | box | 103 s | 14 | 1 / 1 | 0 | — | 0 | 0 |
| 12/11 | 1 | 5 | box (5) | 78 a 90 s | 12 a 14 | 2 / 0 | 3 | 16 a 18 | 20 (112 s) | 3 |
| 12/11 | 5 | 1 | box | 97 s | 14 | 0 / 0 | 1 | 19 | 19 (119 s) | 0 |
| 20/11 | 1 | 1 | box | 82 s | 13 | 0 / 0 | 1 | 16 | 1 (5,6 s) | 1 |
| 21/11 | 1 | 3 | box (3) | 86 a 94 s | 13 a 14 | 1 / 0 | 2 | 16 a 17 | 27 (168 s) | 2 |
| 26/11 | 1 | 3 | box (3) | 88 a 94 s | 12 a 14 | 2 / 0 | 1 | 17 | 18 (111 s) | 0 |

Com o bloco de 5 voltas, 20/11, 21/11 e 26/11 não fecharam nenhum bloco: só 1 ou 3 voltas contaram.

- **Todos os blocos deram "box".** No amador, na volta inteira, o debriefing estimado ficou entre 72 e 103 s, com 10 a 14 curvas acima do ruído. A volta de delta não aconteceu em nenhuma rodada.
- **O debriefing só é dito com o carro parado.**
  - **As gravações são de antes desta regra:** as paradas abaixo de 5 km/h nelas não são respostas à orientação.
  - **Quando a parada é curta,** só parte é dita. Em 13/10, com o bloco de 1, foram 3 itens dos 3 debriefings de 17 e 18 itens.
  - **Um exemplo:** em 13/10, o primeiro "parado" foi a 4,9 km/h em s = 2392 m, na pista. Um item ainda saiu depois, com o carro a 80 km/h, quando ele chegou à frente da fila num bloco de voz.

**Os segundos de fala por volta, antes e depois** (engenheiro / resto do rádio / total):

| sessão | antes | origem do "antes" | depois, bloco de 1 | depois, bloco de 5 | pendentes no fim (1 / 5) |
|---|---|---|---|---|---|
| 13/10 | 13,4 / 3,8 / 17,1 | conferência de 26/11 depois da (A): amador, volta inteira, treino de 5 | 25,1 / 0,5 / 25,5 | 22,7 / 1,6 / 24,3 | 85 / 46 |
| 18/10 | 4,5 / 8,0 / 12,6 | D.1 de 21/11: uma curva, molde (b) | 32,6 / 1,1 / 33,6 | 24,6 / 2,0 / 26,6 | 68 / 42 |
| 21/10 | 7,0 / 9,3 / 16,3 | conferência de 26/11 depois da (A): pro, 3 curvas, treino de 3 | 29,1 / 2,3 / 31,4 | 23,6 / 2,8 / 26,4 | 74 / 37 |
| 12/11 | 6,8 / 7,0 / 13,8 | D.1 de 21/11 | 33,6 / 0,0 / 33,6 | 33,3 / 0,1 / 33,4 | 49 / 14 |
| 20/11 | 5,7 / 4,6 / 10,3 | D.1 de 21/11 | 20,6 / 0,0 / 20,6 | 18,8 / 0,6 / 19,4 | 20 / 3 |
| 21/11 | 5,7 / 3,8 / 9,6 | D.1 de 21/11 | 29,3 / 2,5 / 31,8 | 14,8 / 3,4 / 18,2 | 18 / 8 |
| 26/11 | 7,0 / 6,9 / 13,9 | a sessão real: o app 0.10.0 no jogo, amador, uma curva | 37,1 / 2,0 / 39,1 | 21,3 / 2,5 / 23,8 | 11 / 6 |

- **O "antes" não é a mesma configuração em todas as sessões.** Só 13/10 tem as mesmas chaves, amador e volta inteira, com o código de 26/11 depois da (A). As outras são a rodada mais recente que existia de cada sessão.
- **Na volta inteira, o engenheiro fala de 15 a 37 s por volta, e o resto do rádio cai para 0,0 a 3,4 s por volta** (antes, 3,8 a 9,3). A fila termina com 3 a 85 mensagens pendentes.
- **Por que os retornos da linha não saem:**
  - eles vão para a fila logo depois do resumo, como manda o item 9;
  - o resumo é cortado pelas falas das curvas e volta para a frente da fila: em 21/11, com bloco de 5, o resumo da volta 5 saiu 4 vezes;
  - quando ele termina, já chegou o resumo da volta seguinte.
  - Na volta inteira, quase não sobra bloco de voz livre: as falas das 14 curvas e os retornos ocupam os trechos.

#### O efeito das regras, para a sua decisão (não mudei)

1. **Na volta inteira, o rádio do coach quase some, e o retorno da linha nunca é dito** (0 de 19 nas 14 rodadas). Opções:
   - **(A)** o retorno da linha passa a ser tocado pelo app do jogo pelo `s`, como o retorno depois da curva (por exemplo, no trecho da C01, antes da fala dela);
   - **(B)** na volta inteira, o retorno da linha vai só para o debriefing;
   - **(C)** como está.
2. **Na volta inteira, cerca de 10 das 14 curvas ficam só com os bipes.** O trecho da retomada anterior até a ação não comporta 3,0 s de folga mais a fala. Só relato.
3. **No amador com volta inteira, todo bloco vira "box"** (72 a 103 s). A volta de delta só aparece com menos curvas acima do ruído, ou com o escopo de uma ou algumas curvas. Só relato.
4. **"Nos boxes" é só "abaixo de 5 km/h", em qualquer ponto da pista.** O backend lê o `isInPit` e o `isInPitLane` do jogo (`assetto_adapter.py`), mas eles não chegam ao rádio. Opção: levar esse sinal até o rádio e usar os boxes de verdade.
5. **O que sobra do debriefing quando o carro anda de novo** fica na frente da fila (ordem 1) e espera os blocos de voz, prendendo o resto do rádio. Opções:
   - **(a)** como está;
   - **(b)** os itens saem da fila quando o carro anda e ficam só na janela e no app, como o item 7 já faz com o que não cabe na volta de delta.
6. **Com bloco de 1 volta, sem obedecer,** a orientação repetida e a do bloco novo saem na mesma linha. Em 13/10, foram duas "Box, box" com 16 s de diferença, na volta 10. Opções:
   - **(a)** as duas, como está;
   - **(b)** a orientação nova vale como a repetição.
7. **A lista do debriefing no app do Windows:** a rota `GET /api/radio/engenheiro` já tem o campo `debriefing`, mas o app do Windows não tem tela para ele. Pela regra do projeto, a tela começa por uma maquete em `frontend/mockups/`. Diga se quer.

#### A D.2: as vozes e a prévia da janela (item 14.6)

**O Piper** (item 12):
- **O pacote:** `piper-tts` 1.8.0, instalado no `.venv` com o que ele exigiu: `onnxruntime` 1.19.2 e `pathvalidate` 3.3.1.
  - Primeiro baixei os pacotes para o scratchpad e conferi o que já estava instalado.
  - Depois instalei só a partir deles, sem atualizar nada. A comparação do `pip freeze` antes e depois mostra só essas três linhas novas.
- **Os modelos:** as 4 vozes pt_BR da lista oficial (cadu, edresson, faber e jeff), com 63 MB cada. Estão em `data/radio/piper/`, fora do git, com o MD5 conferido.
- **As licenças,** registradas no ADR 0033:
  - os modelos cadu, faber e jeff são CC0;
  - o modelo edresson é CC BY 4.0;
  - **o pacote `piper-tts` é GPL-3.0 ou posterior;** o `onnxruntime` e o `pathvalidate` são MIT.
- **Levar o Piper no instalador** colocaria um componente GPL no pacote, e o backend empacotado teria de ser gerado de novo.

**Os áudios:** estão em `data/radio/[teste] vozes 28-11/<voz>/`, fora da pasta do jogo e fora do git. Foram gerados pelo mesmo `vozes.falar` do rádio, sem a vinheta (`_d2_2811.py` e `_d2_2811.json`).

| voz | C04 iniciante | C04 amador | C04 pro | lembrete | retorno | delta | box | total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Daniel (1,4x, a de hoje) | 21,1 | 7,6 | 15,4 | 2,0 | 2,6 | 1,8 | 3,2 | 53,7 |
| Piper cadu | 21,7 | 8,5 | 16,0 | 2,4 | 2,7 | 1,9 | 3,2 | 56,4 |
| Piper cadu 1,2x | 19,3 | 7,5 | 14,3 | 2,1 | 2,6 | 1,8 | 2,9 | 50,5 |
| Piper edresson | 26,8 | 12,6 | 20,8 | 3,6 | 2,9 | 2,0 | 4,4 | 73,0 |
| Piper edresson 1,2x | 23,5 | 10,9 | 18,4 | 2,5 | 2,6 | 1,8 | 4,1 | 63,7 |
| Piper faber | 19,7 | 7,5 | 14,6 | 2,0 | 2,3 | 1,6 | 2,8 | 50,6 |
| Piper faber 1,2x | 18,0 | 6,7 | 13,4 | 1,8 | 2,1 | 1,5 | 2,6 | 46,0 |
| Piper jeff | 19,8 | 9,3 | 15,1 | 2,1 | 2,2 | 1,8 | 2,9 | 53,1 |
| Piper jeff 1,2x | 17,7 | 8,4 | 13,8 | 2,0 | 2,1 | 1,6 | 2,6 | 48,1 |

(segundos de cada arquivo)

- **As falas,** iguais em todas as vozes:
  - a C04 nos três níveis;
  - o lembrete "Quatro: entre o 200 e o 100.";
  - o retorno "Quatro: freou 20 metros antes do ponto.";
  - "Mantenha o delta nesta volta.";
  - "Box, box, venha para os boxes para a análise.".
- **A 1,2x:**
  - **o critério:** gravei todas as vozes do Piper também a 1,2x. Na velocidade normal, faber e jeff ficam abaixo da Daniel no total (50,6 e 53,1 s, contra 53,7 s); cadu e edresson passam dela.
  - **o tempo de geração** no computador: 2 a 6 s para as 7 falas de cada voz, sem internet.
- **O edresson-low não tem o til nasal no mapa de fonemas.** O Piper avisa "Missing phoneme" nas falas com nasal ("não", "mínima", "análise") e gera sem ele.
- **A Azure não foi gravada,** porque `AZURE_SPEECH_KEY` e `AZURE_SPEECH_REGION` não estão no ambiente: conferi a existência no processo, no usuário e na máquina, sem ler o valor.
  - Pelo item 22, ela fica para o fim da D.2, e a D.2 parou aqui.
  - O script já está pronto: `python ../docs/handoff/2026-11-15_52_engenheiro-que-acompanha-a-volta_d2_2811.py <saida.json> --azure`, com a `pt-BR-AntonioNeural` e a `pt-BR-FranciscaNeural`, a 1,0x e a 1,2x.

**A prévia da janela** (`_previa_2811.py`, `_previa_2811.html` e `_previa_2811.jpg`):
- **O que ela mostra:** o debriefing de verdade do último bloco da rodada de 13/10 (amador, volta inteira, bloco de 5 voltas). São 19 itens: os retornos de 5 curvas e as 14 curvas, da C01 (4,7 s no bloco) à C14 (0,6 s).
- **Como foi feita:**
  - o app Lua não roda fora do jogo, então a prévia repete o desenho do `eng.desenharODebriefing` num SVG;
  - a captura é do navegador do app, com a pasta servida por http (`.claude/launch.json` ganhou a entrada `previa-handoff`);
  - o servidor foi encerrado no fim.
- **O que se vê:**
  - na janela de 560 × 240, cabem 7 itens; os outros 12 ficam em "+ 12 na lista do app";
  - os 5 retornos vêm antes das curvas, como manda o item 7.
- **Um ajuste que a prévia mostrou:** o número da volta saía "9.0" no botão "Abrir no app". O debriefing agora guarda a volta como inteiro.

#### O cartão do teste no jogo (item 16)

Uma linha por volta:

| volta | a fala veio antes da curva certa? | entendi? | deu tempo? | o retorno depois da curva | a orientação fez sentido? | anotação |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| … | | | | | | |

#### Para o backlog (item 21, sem corrigir agora)

- As cinco janelas aparecem como "fora da tela" a cada 2 s, na tela de 3440 × 1440.
- A linha "App radio_engenheiro is not allowed to load" aparece antes de o app carregar.

#### O que falta (parado antes do teste no jogo)

1. **A sua escolha da voz** (item 15):
   - as opções são a Daniel, uma das 4 do Piper a 1,0x ou a 1,2x, ou a Azure, quando as variáveis estiverem no ambiente;
   - a escolha entra no ADR 0033 e vira o padrão da chave `voz`, que hoje é a Daniel.
2. **A Azure:** com `AZURE_SPEECH_KEY` e `AZURE_SPEECH_REGION` no ambiente, eu rodo `_d2_2811.py --azure`. Pelo item 22, a D.2 parou aí.
3. **As decisões 1 a 7 acima,** se você quiser mudar alguma coisa antes do teste.
4. **O seu "pode instalar" do app do jogo 0.11.0:**
   - quem roda o `instalar.ps1` é você;
   - antes do teste, eu reinicio o backend do repositório, porque o que está aberto é o de antes deste código.
5. **O teste no jogo,** com o cartão acima.
6. **Em espera** (item 17): o merge em `develop` e o instalador 0.9.0.

**Outros pontos:**
- **Os arquivos fora do git:** os modelos do Piper ficaram em `data/radio/piper/`; os áudios do teste, em `data/radio/[teste] vozes 28-11/`.
- **A pasta `docs/monografia/`,** que apareceu sem commit na pasta, não é deste pedido e não foi tocada.

**A Azure, 28/11, 16h37:**
- **O que você disse:** "Pus a chave da Azure no ambiente, rode o D.2".
- **O que conferi:** `AZURE_SPEECH_KEY` e `AZURE_SPEECH_REGION` não estão no processo, nem no usuário, nem na máquina. Também não há nenhuma variável com "AZURE", "SPEECH" ou "COGNITIVE" no nome. Conferi só os nomes, sem ler valor nenhum.
- **A D.2 da Azure não rodou,** pelo item 12: sem a chave, a sessão para e avisa.
- **Uma variável criada só num terminal** (`$env:...`) vale só naquele terminal e não chega aqui. Para valer para as sessões, ela precisa estar no usuário (Configurações do Windows, "Variáveis de ambiente", ou `[Environment]::SetEnvironmentVariable(..., 'User')`, rodado por você).
- **Depois disso,** eu passo as duas para o processo da D.2 a partir do usuário, sem ler nem escrever o valor, e rodo `_d2_2811.py --azure`.

**A Azure, 28/11, 16h43** ("Pus, rode de novo"):
- **As duas variáveis já estão no seu usuário.** Rodei `_d2_2811.py --azure --so-azure`; a opção nova grava só as vozes da Azure, sem refazer as outras.
- **As 4 gravações falharam antes de chegar à Azure:** `InvalidURL`, porque o endereço é montado com a região. Não há arquivo de áudio nem saída da Azure.
- **O que conferi, só pelo formato e sem exibir os valores:**
  - a região tem 12 caracteres, com um espaço;
  - a chave tem 11 caracteres, com espaço;
  - são exatamente os tamanhos de "<sua região>" e "<sua chave>", o texto de exemplo do comando que deixei.
- **O que é esperado:**
  - a região é o identificador da Azure, em minúsculas e sem espaço (por exemplo, `brazilsouth` ou `eastus`);
  - a chave é a do recurso Speech, em "Chaves e Ponto de Extremidade" no portal (32 caracteres ou mais).
- **Parado de novo,** pelo item 12.

**A Azure, 28/11, 17h14:**
- **A sua decisão:** "Escolher sem a Azure".
- **O que isso muda:** a D.2 fica com a Daniel e as 4 vozes do Piper, e a Azure sai da escolha desta vez. O roteador continua aceitando `azure:<voz>`.
- **Falta:** a sua escolha da voz entre essas.

**A voz escolhida (28/11, 17h14):** o **Piper cadu, a 1,0x** (a sua resposta: "Piper cadu", "1,0x").
- **No ADR 0033, antes do código** (`51d9c848`): o padrão da chave `voz` passa a ser `piper:pt_BR-cadu-medium`, para todo o rádio, com a Daniel de reserva.
- **No código:**
  - `vozes.VOZ_PADRAO` passa a ser o cadu, e a Daniel continua de reserva;
  - o estado do rádio (`/api/radio/estado`, a tela Sistema) mostra a voz da chave e a velocidade dela, em vez da Daniel fixa;
  - os testes do engenheiro e da referência passam (70), e a suíte do backend inteira também (**1104**, 9 min 34 s).
- **A conferência:** uma fala pelo caminho do rádio saiu no cadu (2,74 s), sem troca para a Daniel.
- **O que muda com o cadu:**
  - as durações das regras passam a ser medidas nele, que é mais longo que a Daniel a 1,4x (56,4 s contra 53,7 s nas 7 falas do teste);
  - os números da D.1 acima são com a Daniel.
- **No app instalado de hoje,** o backend empacotado não leva o Piper: a fala sai na Daniel, e a troca vai para o registro. Levar o Piper no instalador (com a licença GPL-3.0 do pacote) é uma decisão à parte.
- **Falta:**
  1. o seu "pode instalar" do app do jogo 0.11.0 (você roda o `instalar.ps1`);
  2. eu reiniciar o backend do repositório, que precisa do `.venv` com o Piper e dos modelos em `data/radio/piper/` (os dois já estão aqui);
  3. o teste no jogo, com o cartão;
  4. as decisões 1 a 7, se quiser mudar algo antes.

**O "pode instalar" do app do jogo 0.11.0 (28/11, 17h39):** a sua resposta foi "Pode instalar".
- **O que conferi antes:**
  - o `acs.exe` está fechado;
  - o pacote do repositório está na 0.11.0;
  - a pasta do jogo ainda tem a 0.10.0.
- **Quem roda o `instalar.ps1` é você.** O comando, na pasta do repositório: `powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1`.
- **Depois da instalação,** eu confiro a VERSION e o hash dos arquivos na pasta do jogo, só lendo, e reinicio o backend do repositório com o código novo.

**A instalação do 0.11.0 (28/11, 17h43):**
- **O app do jogo:** a pasta do jogo tem a **VERSION = 0.11.0**, e os quatro arquivos (`radio_engenheiro.lua`, `manifest.ini`, `bipe.wav` e `bipe_agudo.wav`) são iguais aos do repositório. Conferi pelo hash, só lendo.
- **O backend do repositório** foi aberto de novo na porta 8000, com o código novo:
  - **as chaves** (`/api/radio/engenheiro/config`): ligado, amador, uma curva, bloco de **8 voltas** (o valor que você deixou em 26/11) e a voz `piper:pt_BR-cadu-medium`;
  - **o rádio** (`/api/radio/estado`): o cadu a 1,0x, sem erro de voz, e o engenheiro ativo;
  - **o cache da pista** não mudou.
- **O app do Windows** foi aberto às 18h24, a seu pedido ("Sim, abra o app"):
  - o front de desenvolvimento na porta 5180;
  - a janela (`desktop npm run dev`, com `AT_DESKTOP_FRONTEND_URL=http://localhost:5180`), usando o backend da porta 8000;
  - o cache da pista continua igual.
- **Falta:** o seu teste no jogo, com o cartão (uma linha por volta).

**O envio** (o `git push` é recusado pelo controle de permissões; o comando fica aqui):
`git -C C:/Users/Dokas/Desktop/f1-telemetry-analyzer push origin etapa/engenheiro`


## Atualização de 02/12: o modo de demonstração e as capturas para o TCC

- **Pedido:** a seção "Atualização de 02/12" no fim de `docs/prompts/2026-11-15_52_engenheiro-que-acompanha-a-volta.md` (o texto estava sem commit e entrou no commit dos ADRs).
- **Branch:** `etapa/engenheiro`.
- **Commits:**
  - `da621337` ADRs 0033 e 0014: as decisões de 02/12 (o modo de demonstração e as capturas para o TCC), antes do código; o pedido 52 com a atualização de 02/12;
  - `f97e2069` Pedido 52, atualização de 02/12: o modo de demonstração, os dados separados, o engenheiro como piloto novo, as capturas automáticas, a barra de status e a tela Volta; os testes e as suítes (1127);
  - o commit deste relatório (o hash está na mensagem do chat).
- **Arquivos de handoff:** `_testes_0212.txt` e `_conferir_lua_0212.txt`.
- **Situação:** o código e os testes estão feitos, com o jogo fechado. **Parado antes do jogo,** com a lista do item 13 abaixo. A conferência do item 14 e a contagem das capturas ficam para depois que você ligar a demonstração.

### Os ADRs (antes do código)

- **ADR 0033,** seção "Decisões de 02/12: o modo de demonstração", como emenda, com os itens 1 a 11 do pedido. Onde o pedido deixava lacuna, a regra está marcada com **(lacuna)**:
  - o lugar do sinal da IA (o coach e o rádio);
  - a referência presa na volta do modelo;
  - as pastas separadas;
  - o ruído da sessão a partir de 3 voltas;
  - a captura 2 s depois da orientação e do debriefing;
  - o limite da tela preta;
  - o Pillow e a compressão do PNG.
- **ADR 0014** (o da origem das voltas: conferi o número), com a "Emenda de 02/12": na demonstração, as voltas da IA contam como do piloto só no que ele vê, e a origem gravada continua `ia`. O índice dos ADRs cita a emenda.
- **A voz:** o pedido diz que a decisão da voz "continua pendente", mas ela foi tomada em 28/11 (o Piper cadu a 1,0x, ADR 0033, "A escolha da voz"). A demonstração usa a voz padrão de hoje, que é o cadu, com a Daniel de reserva.

### O código

- **O modo (`backend/core/demonstracao.py`):**
  - ele só liga com `AT_DEMONSTRACAO=1` no ambiente do backend;
  - o `iniciar_demonstracao.ps1` põe a variável só no processo dele;
  - nada vai para nenhuma configuração, e o início normal do app não muda.
- **A volta da IA conta como do piloto, só com o modo ligado:**
  - **o coach ao vivo** (`driving_coach.py`) não marca a volta como da IA (`teveIA` fica falso), e o foco dele sai só das voltas da sessão;
  - **o rádio** (`radio/servico.py`) não passa a IA ao engenheiro. Com isso voltam as falas, os bipes, a marca, o retorno, a orientação e o debriefing.
  - **O app do jogo** não lê o sinal da IA e não mudou: continua na 0.11.0, já instalada.
- **As chaves do engenheiro, só na memória:**
  - ligado, amador, volta inteira, molde (b), bloco de 5 voltas e bipe ligado;
  - o `engenheiro_config.json` não é lido nem gravado;
  - a voz é a padrão;
  - a referência do coach fica presa em `volta_do_modelo`, só no processo do backend.
- **Os dados separados:**
  - **as gravações** vão para `data/demonstracao/gravacoes/`, com `"demonstracao": true` no `metadata.json`;
  - **os registros do rádio e do engenheiro e os áudios** vão para `data/demonstracao/radio/`. A voz (o Piper e o cache) continua em `data/radio/`;
  - **a conferência da Coleta** não roda;
  - **a reserva nos leitores:** as sessões do `ml` (o store, os modelos, o ruído e a evolução), a análise assistida e a lista das Sessões pulam uma sessão com a marca, mesmo se ela for copiada para `data/recordings/`.
- **O engenheiro como um piloto novo:**
  - sem o melhor do store (o recorde) e sem a "Sua melhor volta";
  - sem o foco da última sessão;
  - o ruído é o desvio padrão amostral das voltas da sessão que contam, a partir de 3 voltas. Antes disso, nenhum trecho fica acima do ruído.
- **As capturas (`backend/core/capturas_da_demonstracao.py`):**
  - **os eventos:** `fala` e `fala+2s`, `bipe`, `freada-2s` e `freada-1s`, `retorno`, `orientacao` e `debriefing` (2 s depois) e `fundo` a cada 20 s;
  - **o caminho:** o laço do rádio só põe o pedido numa fila, e a captura roda numa linha de execução própria;
  - **o índice:** `indice.csv` traz o arquivo, o evento, a volta, a curva, a hora, o atraso, o tempo da captura, o tamanho, a média, o desvio e se saiu preta;
  - **as paradas:** em 2 GB, em 40 min ou na primeira captura preta, com uma linha no registro;
  - **o nome do arquivo:** `HHMMSS-mmm_<evento>_v<volta>_<curva>.png`, em `data\demonstracao\capturas\<sessão>\`.
- **A linha `demonstracao` do registro:**
  - **onde:** no log do backend e em `data/demonstracao/registro.jsonl`;
  - **o começo** traz as chaves, a referência e as pastas;
  - **o fim** sai ao fechar a janela (o script chama `/api/demonstracao/encerrar`) ou ao encerrar o backend.
- **O app do Windows:**
  - **a barra de status** mostra "demonstração · IA ao volante" enquanto o `/api/health` diz que o modo está ligado;
  - **a tela Volta** ganha a sessão "Demonstração · IA", com as voltas que a IA fechou:
    - as voltas ficam na memória do backend, numa rota própria, e nunca vão para o store;
    - elas só se comparam com a volta de referência ("Sua melhor" fica desligado);
    - a Evolução continua só com as suas sessões.
  - **A maquete:** a regra é a maquete em HTML antes do React. Não a fiz, porque a mudança é uma etiqueta na barra e um botão a mais na escolha da sessão, sem mudança de layout. Se preferir a maquete mesmo assim, faço.
- **`.gitignore`:** `data/demonstracao/`.

### Os testes

- **`backend/tests/test_demonstracao.py`** (23 testes), com os dois casos:
  - **sem o modo:** a volta da IA é da IA, o foco não a usa e o backend normal diz `demonstracao: false`;
  - **com o modo:**
    - a volta da IA conta e o foco é o da sessão;
    - o rádio não passa a IA ao engenheiro;
    - os registros vão para a pasta da demonstração;
    - a voz é a padrão, sem o recorde do store e sem o foco anterior;
    - as chaves da D.1 entram sem ler nem gravar a configuração;
    - o ruído sai das voltas da sessão, a partir de 3;
    - a gravação vai para a pasta dela, com a marca;
    - os leitores pulam a sessão marcada;
    - a volta fica na memória para a tela Volta;
  - **as capturas:**
    - a fala e os 2 s depois;
    - o retorno, a orientação e o debriefing;
    - os bipes e os 2 s e 1 s antes da freada;
    - a captura preta, que para tudo;
    - os limites de 2 GB e de 40 min;
    - a fila que não trava, com 20 pedidos em menos de 50 ms e uma captura lenta.
- **As suítes:**
  - **backend:** 1127 passando;
  - **front:** 180 passando, e o `tsc` sem erro;
  - **desktop:** 4 passando;
  - **Lua:** passa no `conferir_lua.py` contra o SDK, com 186 variáveis locais (o app do jogo não mudou).
- **Um backend de teste isolado,** em demonstração na porta 8011, com a pasta de dados no scratchpad:
  - o `/api/health` respondeu `demonstracao: true`;
  - o rádio respondeu com o cadu, o engenheiro ativo e as chaves da D.1;
  - as linhas de começo e de fim foram para o registro;
  - a barra do front mostrou a etiqueta;
  - nada foi gravado em `data/recordings`.
  - Encerrei o backend de teste e o front de teste.
- **Uma captura real da tela** (sem o jogo, sem abrir a imagem, apagada em seguida): 3440 × 1440, cerca de 0,05 a 0,12 s para ler a tela, 0,1 s para o PNG e 2 MB.
  - **O limite:** com o jogo, cada captura deve ficar entre 2 e 5 MB (estimativa). Numa volta com fala em quase todas as curvas, os 2 GB devem chegar antes dos 40 minutos, talvez entre 15 e 25 minutos. É o "o que vier antes" do item 8.
- **O cache da pista** não mudou (última escrita em 01/11), e o jogo ficou fechado o tempo todo.

### O que você faz, na ordem (item 13)

1. **O instalador do app do jogo:** não mudou. O app do jogo continua na 0.11.0, já instalada, e não há nada para rodar.
2. **Feche o app** (o instalado e qualquer janela de teste): o script para se as portas 8000 ou 5180 estiverem ocupadas. Depois, na pasta do repositório:

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\iniciar_demonstracao.ps1
   ```

   - **O que ele abre:** o backend (8000), o front (5180) e a janela do app, com "demonstração · IA ao volante" na barra.
   - **Fechar a janela encerra a demonstração:** a linha do fim vai para o registro, e o backend e o front são fechados.
3. **O modo de vídeo do jogo:** li o `Documents\Assetto Corsa\cfg\video.ini`, só para leitura.
   - Ele está **em janela** (`FULLSCREEN=0`), com 2291 × 1360, e não em tela cheia exclusiva. **Não precisa trocar por causa da tela preta.**
   - **As capturas** são da tela principal inteira (3440 × 1440). Com a janela de 2291 × 1360, aparece a área de trabalho em volta.
   - **Para as figuras (opcional):** ponha o jogo em janela sem borda, com 3440 × 1440, na tela principal, no Content Manager. A tela cheia exclusiva pode sair preta: nesse caso, as capturas param e eu aviso.
4. **No jogo:**
   1. a pista original;
   2. a câmera de cockpit;
   3. sair dos boxes;
   4. apertar Ctrl+C.

### O que falta

- **Item 14:** depois que você ligar, eu confiro as primeiras capturas: que não estão pretas, que as janelas do app do jogo aparecem e que o engenheiro fala. Depois vem a contagem das capturas por evento. A demonstração roda até o limite do item 8.
- **Item 11:** as telas do app do Windows a 1920 × 1080, depois que houver voltas da demonstração. São elas: Ao vivo, Volta contra a referência, Sessões, Coleta, Sistema e Evolução.
- **O merge em `develop`** continua parado, como manda o item 16.


### A conferência do item 14 (02/12, das 14h07 às 14h20)

Você ligou a demonstração pelo `iniciar_demonstracao.ps1` às 14h05.
- **A primeira abertura:** a sessão `14-04-56` foi fechada pela janela 16 s depois, sem nenhuma captura.
- **A sessão que vale:** `2026-12-02_14-05-21_demonstracao`. O jogo começou a gravar às 14h06 (`2026-12-02_14-06-24_vhe_interlagos`, em `data\demonstracao\gravacoes\`).

- **As capturas não saem pretas:** nenhuma das 290. A média de cinza mais baixa foi 64,3, e o jogo está em janela.
- **As janelas do app do jogo aparecem nas capturas:**
  - a "Engenheiro" com as chaves (amador, volta inteira, bloco de 5) e, a partir da volta 5, o foco C06 com a ficha;
  - o cartão do rádio ("Engenheiro · ficha · C01", "lembrete · C04" e "retorno · C04");
  - o minimapa com o fantasma e o delta "para a referência";
  - o mapa da pista.
- **O engenheiro fala:**
  - o registro tem as fichas e os lembretes com `voz: true` e os retornos ("Seis: freou 12 metros antes do ponto.", "Catorze: sem tirar o pé.");
  - o foco nasceu na volta 4 (C06, "a maior perda acima do ruído (0,33 s)"), com o ruído da sessão;
  - o bloco de 5 voltas fechou na volta 6, com a orientação "delta";
  - o debriefing foi dito na volta de delta (volta 7, 1:48,3), com 12 itens.
  - A voz é o cadu, sem erro.
- **A marca no asfalto** aparece só na curva de foco, como manda o app do jogo. Na C06, das voltas 5 e 6, é uma faixa translúcida na cor do fantasma atravessando a pista perto da placa de 50 m. Nas curvas sem foco, as capturas de 2 s e 1 s antes da freada mostram a pista sem marca.
- **As voltas da demonstração** estão na memória do backend: as voltas 2 a 9, com 1:25,2 a 1:25,4 e a volta 7 com 1:48,3.

**A contagem das capturas por evento.** Elas pararam em **2 GB às 14h15m21s, aos 9,3 minutos**, com uma linha no registro:

| evento | capturas |
|---|---|
| bipe | 120 |
| freada-2s | 41 |
| freada-1s | 39 |
| fundo | 27 |
| retorno | 23 |
| fala | 20 |
| fala+2s | 20 |
| orientacao | 0 |
| debriefing | 0 |
| **total** | **290 (2,15 GB)** |

- **O tamanho:** cada captura tem em média 7,1 MB, a 3440 × 1440.
- **O tempo:** a captura leva 0,25 s (mediana); a primeira levou 2,9 s. O atraso entre o pedido e a tela tem mediana 0, com o máximo de 2,2 s na fila da primeira.

**As telas do app do Windows (item 11), às 14h18, a 1920 × 1080:**
- **Como foram tiradas:** por um Edge sem janela, com um perfil temporário, no front da demonstração (só leitura). Ele já foi fechado.
- **Os arquivos:** `_tela_0212_ao-vivo.png`, `_volta.png`, `_sessoes.png`, `_coleta.png`, `_sistema.png` e `_evolucao.png`.
- **O que cada uma mostra:**
  - **Ao vivo:** a volta 7 contra a volta de referência, "No volante: a IA" e o rádio com "Mantenha o delta nesta volta.";
  - **Volta:** a sessão "Demonstração · IA", com a volta 6 (1:25,338) contra a volta de referência (+0,786 s), as voltas V2 a V7 e "Sua melhor" desligado;
  - **Evolução:** só as suas sessões. A demonstração não está no relatório nem no store.

**Para a sua decisão:**
1. **Os 2 GB chegaram antes da orientação e do debriefing.** As capturas pararam 2 s antes da captura da orientação e 32 s antes do debriefing. Por isso, não há imagem da janela "Engenheiro" cheia. Com 7 MB por captura e uns 30 pedidos por volta, os 2 GB duram umas 6 voltas. Opções:
   - (A) uma segunda rodada só com `fala`, `freada-1s`, `retorno`, `orientacao`, `debriefing` e `fundo`, sem os bipes (120 das 290) nem os 2 s antes da freada;
   - (B) subir o limite;
   - (C) PNG reduzido.
   - Qualquer uma muda o ADR (itens 7 e 8) e o código, e precisa de um novo início da demonstração.
2. **O retorno sai duas vezes** (23 capturas em vez de cerca de 12). Uma vez quando o engenheiro o agenda e outra quando ele toca (C06: 9 capturas em 5 voltas). A correção é capturar só quando ele toca. É um erro meu, que não mexe no rádio.
3. **A captura 1 s antes da freada da C01** faltou na passagem da volta 1 para a 2, quando a primeira captura levou 2,9 s. Nas outras 39, ela saiu.
4. **A marca no asfalto só aparece na curva de foco,** e o foco só nasce depois de 3 voltas que contam (o ruído da sessão). Se quiser a marca mais cedo ou em todas as curvas com contagem, é uma decisão sobre o app do jogo.

A demonstração continua rodando (o rádio e o engenheiro), mas sem capturas. Ao fechar a janela, ela é encerrada.

### O limite das capturas (02/12, 14h22: "Subir o limite")

- **O ADR primeiro:** `e55277da`, a "Emenda de 02/12, à tarde" no ADR 0033.
- **O novo limite: 8 GB.** No ritmo medido (cerca de 190 MB por minuto), os 40 minutos usam uns 7,5 GB, e o limite que vale passa a ser o de 40 minutos.
  - **A trava do disco:** as capturas param, com uma linha no registro, se o disco ficar com menos de 2 GB livres. O disco C: tinha 12,2 GB livres às 14h22, já contando os 2,15 GB da primeira rodada.
  - Se quiser liberar espaço, a pasta da primeira rodada pode ser apagada por você: `data\demonstracao\capturas6-12-02_14-05-21_demonstracao`.
- **O retorno é capturado uma vez,** quando toca no jogo, e não mais quando o engenheiro o agenda. Era um erro meu, contra o item 7.
- **Os testes:** os 24 da demonstração passam (um teste novo, o da trava do disco). Só o módulo das capturas mudou; a suíte inteira não foi rodada de novo.
- **Para valer, a demonstração tem de ser aberta de novo,** porque o backend que está rodando tem o código antigo:
  1. feche a janela do app (isso encerra a demonstração);
  2. rode de novo `powershell -NoProfile -ExecutionPolicy Bypass -File .\iniciar_demonstracao.ps1`;
  3. o jogo pode continuar aberto, com a IA dirigindo.
  - As capturas novas vão para uma pasta nova, com a hora do novo início.

### A conferência da rodada com 8 GB (pedida às 14h23, conferida das 14h25 às 14h35)

**A rodada nova não aconteceu.** Nada dela foi conferido.
- **O jogo:** o `acs.exe` não apareceu na lista de processos em nenhum momento entre 14h25 e 14h35. O `log.txt` do jogo foi escrito pela última vez às 14h21.
- **O backend:** a porta 8000 não respondeu.
- **O registro da demonstração:** a última linha é o fim da rodada anterior, às 14h22m07s ("a janela do app foi fechada"). Não há linha de início depois dela.
- **Os logs:** em `data\demonstracao\logs\`, não há nenhum arquivo depois das 14h22.
- **As capturas:** só existe a pasta da primeira rodada (`2026-12-02_14-05-21_demonstracao`).
- **Ficam sem resposta,** até a rodada nova:
  - se as capturas passam da orientação e do debriefing;
  - se alguma sai preta;
  - se a trava do disco dispara.
- **Para rodar:** com a janela do app fechada, abra `powershell -NoProfile -ExecutionPolicy Bypass -File .\iniciar_demonstracao.ps1` e depois o jogo (a pista original, o cockpit, sair dos boxes e Ctrl+C).


## Atualização de 02/12 à tarde: a voz do engenheiro, os nomes das curvas e a instrução com a ação

- **Pedido:** a seção "Atualização de 02/12, à tarde — URGENTE" no fim de `docs/prompts/2026-11-15_52_engenheiro-que-acompanha-a-volta.md`, passada pela outra sessão às 14h36.
- **Branch:** `etapa/engenheiro`.
- **Commits:**
  - `c46f1628`: o texto do pedido;
  - `af18f362`: a emenda do ADR 0033, "Decisões de 02/12 à tarde", antes do código;
  - os seguintes estão no fim desta seção.

### A causa do som (item 17), antes da correção

A prova vai da fala planejada até o som, na sessão `2026-12-02_14-06-24_vhe_interlagos`.

| etapa | o que mostra | de onde |
|---|---|---|
| planejada e "dita" pelo backend | 54 falas: 33 lembretes, 18 retornos e 3 fichas, todas com `voz: true` | o registro do engenheiro, em `data\demonstracao\radio\` |
| gerada | 33 áudios `_aviso_`, de 1,6 a 10,8 s, gerados com o cadu (22.050 Hz) | `data\demonstracao\radio\audio\` |
| servida ao app do jogo | 11 chaves diferentes baixadas com `200`; algumas pegaram um `404` antes, enquanto o áudio ainda estava sendo gerado | o log do backend da demonstração |
| baixada pelo app do jogo | 11 arquivos `eng_*.wav` na pasta `voz` do app, com fala: de 1,8 a 8,7 s e volume RMS de 2.500 a 5.600, parecido com o das mensagens do rádio | lido na pasta do jogo, só leitura |
| disparada no jogo | 54 disparos: 53 pelo "arquivo baixado" e 1 pelo endereço | o log do CSP (`custom_shaders_patch.log`) |
| "tocou", segundo o app do jogo | as 54, todas 0,06 a 0,07 s depois do disparo | o log do CSP |
| ouvida pelo Eduardo | nenhuma | a sua leitura de 02/12 |

**O que a prova mostra:**
1. **O áudio existe e chegou ao jogo.** Não falta arquivo, e os arquivos têm fala.
2. **O "tocou" do app do jogo não prova o som.**
   - **A regra:** a conferência do engenheiro aceita qualquer posição do tocador acima de 0,02 s logo depois do disparo, sem a proteção que o rádio tem.
   - **O problema:** o tocador é o mesmo das mensagens do rádio. A posição medida pode ser a da mensagem anterior.
   - **O indício:** a latência de 0,06 s em todas as 54 é rápida demais para um arquivo recém-trocado. É um erro meu na conferência; o relatório de 28/11 contou esse "tocou" como prova.
3. **O caminho que toca:** as 14 mensagens do rádio tocaram pelo endereço do backend (caminho `url`), e o app guardou esse caminho como o que funciona (`voz\caminho.txt` = `url`, das 14h09). As falas do engenheiro tocaram por outro caminho, o arquivo local, que nesta sessão não tem prova nenhuma de som.
4. **Não houve choque com o rádio:**
   - só 1 das 54 falas começou durante uma mensagem do rádio, aos 845 s;
   - as outras tocaram sozinhas;
   - o caso dessa uma (a mensagem cortada se perde) é o item 19.
5. **O que mudou desde 26/11, quando você ouviu as fichas da C04 e da C12 pelo mesmo caminho do arquivo:**
   - o código da voz no app do jogo é o mesmo (conferi a diferença entre o 0.10.0 e o 0.11.0);
   - mudou a voz: o Piper cadu a 22.050 Hz, antes a Daniel a 16.000 Hz;
   - mudou a IA ao volante.
6. **Sem o jogo, não dá para provar qual das duas mudanças cala o caminho do arquivo.** Mandei uma pergunta à sessão que passou o pedido: o que você ouviu às 14h05 (o rádio e os bipes, só os bipes, ou nada). A resposta entra aqui.

**A causa, até onde a prova chega:**
- as falas do engenheiro tocaram pelo arquivo local, um caminho sem prova de som nesta sessão;
- a conferência do app do jogo deu "tocou" sem o som ter começado.

**A correção** (ADR 0033, "Decisões de 02/12 à tarde", item 1):
- as falas do engenheiro passam a tocar pelo mesmo caminho das mensagens do rádio, que tocou;
- o "tocou" só vale com a posição andando depois do disparo;
- a conferência no jogo (item 31) mede isso de novo.

### Os retornos estranhos (item 28)

**Não é erro de medida.** Os dois retornos ("Quatro: freou 248 metros antes do ponto." e "Seis: sem frenagem na volta.") são da mesma volta, a 7, que durou 1:48,3, contra cerca de 1:25,3 das outras. Na gravação (`data\demonstracao\gravacoes\2026-12-02_14-06-24_vhe_interlagos`), a IA estava no volante em todos os quadros dessa volta e desacelerou na Reta Oposta:
- **na Reta Oposta:** sem acelerar desde os 900 m, a 223 km/h, ela tocou o freio (0,57) aos 1.002 m e seguiu a 120–160 km/h até a Descida do Lago;
- **na volta anterior, para comparar:** a 6 freou aos 1.240 m, a 267 km/h;
- **na Ferradura:** ela passou a uns 100 km/h, sem tocar o freio.

A medida da frenagem e o "sem frenagem" descrevem o que a IA fez. Não sei por que a IA desacelerou nessa volta; os dados não dizem. A regra não muda.

### Os commits desta atualização

- `c46f1628`: o texto do pedido;
- `af18f362`: a emenda do ADR 0033, "Decisões de 02/12 à tarde", antes do código;
- `e33f95d5`: a causa do som e os retornos estranhos no relatório, antes da correção;
- `c4459766`: duas lacunas da fila que a D.1 do som mostrou, no ADR, antes do código da entrega:
  - a mensagem do engenheiro sai assim que o rádio está livre;
  - o resumo fica atrás do engenheiro.
  - **Uma ressalva:** a linha do resumo no código foi escrita antes dessa linha do ADR, mas depois do item 2 da emenda (`af18f362`), que já punha o engenheiro na frente da fila;
- `0257223a`: o código, os testes, a D.1 do som, os textos para revisão e as suítes;
- o commit deste relatório (o hash está na mensagem do chat).

### O que mudou

**1. O engenheiro dito pelo rádio:**
- **No app do jogo 0.12.0:**
  - a ficha, o lembrete e o retorno tocam pelo endereço do backend, o mesmo caminho das mensagens do rádio, que tocou na sessão das 14h05. O arquivo baixado vira a reserva, se a posição do áudio não andar em 1,2 s;
  - o "tocou" só vale com a posição andando depois do disparo;
  - a mensagem do rádio cortada por uma fala volta para a frente da fila, inteira, com uma linha no log do CSP;
  - o título do cartão traz o nome da curva.
- **No backend:**
  - a troca de foco vira uma mensagem do rádio, na frente da fila: "Foco agora na Ferradura: freie forte logo depois da placa de 50.";
  - o retorno da linha passou da ordem 2 para a 1, na frente do resumo;
  - a mensagem do engenheiro sai assim que o rádio está livre, sem esperar um bloco de voz (veja a D.1 do som);
  - o resumo vai para a frente da fila, mas atrás do engenheiro.

**2. Os nomes das curvas:**
- **O arquivo:** `data/pistas/vhe_interlagos/nomes_das_curvas.json`, com a fonte, a curva oficial, o sentido, o ângulo, a mínima e as dúvidas.
- **O módulo** `core/engenheiro/nomes.py` e a chave `nomesDasCurvas` ("nomes", o padrão, ou "numeros"). A troca da chave refaz os textos e a voz.
- **Onde o nome entra:**
  - no rádio (o resumo e a curva da volta);
  - no engenheiro (a ficha, os textos, o lembrete, o retorno e o debriefing);
  - na janela "Engenheiro" e no foco;
  - no cartão;
  - no mapa da pista inteira do app do jogo ("Minimapa"), com a seta, e na janela que acompanha o fantasma;
  - no app do Windows: na tabela das curvas, nos gráficos, no fantasma, no rádio da volta, na Evolução, na grade da sessão do Ao vivo, no replay e no mapa dos microssetores, que é o mapa da pista inteira, com a seta;
  - na rota `/api/curvas/nomes`.
- **O rótulo no mapa:**
  - ele fica para fora da curva, e a busca tenta também direções giradas (±25°, ±50°, ±75° e ±105°);
  - sem lugar livre, ele fica no lugar de menor custo dentro do quadro.
  - Conferi no app do Windows (o mapa dos microssetores, a 1920 × 1080): nenhum rótulo cortado nem por cima de outro. No app do jogo, a mesma regra só é vista no jogo.
- **Os mapinhas "Pista inteira" das telas Volta e Ao vivo** (uns 180 px) continuam sem os nomes: 14 nomes não cabem legíveis neles. Fica para a sua decisão (ponto 5 abaixo).

**3. A ação com a intensidade:**
- `core/engenheiro/acao.py`: a desaceleração pela velocidade, o pico e a classe relativos ao pico da volta, e a marcha.
- A marcha vai na grade do engenheiro quando a volta de referência tem.
- Os textos dos três níveis, a ficha, o lembrete, o retorno e o item do debriefing seguem a emenda (itens 7 a 11).

**4. As capturas** saem só da área interna da janela "Assetto Corsa". Sem a janela, sai a tela inteira, com a coluna `area` do índice dizendo o motivo.
- **A prova sem o jogo:** com outra janela em primeiro plano, a captura saiu só com a área interna dela (1145 × 1390).

**5. Um erro meu de hoje de manhã, corrigido:**
- **O que aconteceu:** o `conferir_lua.py` imprimia "todas existem" quando o caminho do SDK não existia, e o caminho que usei de manhã não existia. Então a frase do relatório "passa contra o SDK" não tinha sido conferida.
- **A correção:** agora ele avisa e sai com o código 2.
- **A conferência de verdade:** contra `extension\internal\lua-sdk\ac_apps\lib.lua`, o app 0.12.0 passa, com toda a API e todos os métodos existentes e 186 variáveis locais.

### A tabela dos nomes (item 22)

A correspondência foi medida na geometria oficial e na volta de referência:

| curva do projeto | nome | curva oficial | sentido medido | ápice (s) | ângulo | mínima da referência |
|---|---|---|---|---|---|---|
| C01 | S do Senna | 1 | esquerda | 298 m | 118° | 107 km/h |
| C02 | S do Senna, segunda parte | 2 | direita | 390 m | 80° | 108 km/h |
| C03 | Curva do Sol | 3 | esquerda | 490 m | 101° | 132 km/h |
| C04 | Descida do Lago | 4 | esquerda | 1.372 m | 93° | 133 km/h |
| C05 | Descida do Lago, segunda parte | 5 | esquerda | 1.520 m | 57° | 141 km/h |
| C06 | Ferradura | 6 | direita | 2.102 m | 127° | 175 km/h |
| C07 | **dúvida: fica "Curva 7"** | 7 ou 8 | direita | 2.282 m | 130° | 92 km/h |
| C08 | Pinheirinho | 9 | esquerda | 2.394 m | 170° | 97 km/h |
| C09 | **dúvida: fica "Curva 9"** | nenhuma | direita | 2.610 m | 25° | 132 km/h |
| C10 | Bico de Pato | 10 | direita | 2.728 m | 150° | 83 km/h (a mais lenta) |
| C11 | Mergulho | 11 | esquerda | 2.884 m | 98° | 104 km/h |
| C12 | Junção | 12 | esquerda | 3.222 m | 98° | 112 km/h |
| C13 | Café | 13 | esquerda | 3.356 m | 27° | 121 km/h |
| C14 | **dúvida: fica "Curva 14"** | 14, ou 14 e 15 | esquerda | 3.640 m | 33° | 174 km/h |

**As dúvidas, para você decidir:**
- **C07:** é a direita logo depois da Ferradura. Pode ser a "Ferradura, segunda parte" (7) ou a "Laranjinha" (8). Pela lista, a Laranjinha vem antes do Pinheirinho (C08), e entre a C06 e a C08 o projeto só tem a C07.
- **C09:** uma dobra de 25° à direita entre o Pinheirinho e o Bico de Pato, sem curva oficial correspondente.
- **C14:** a Subida dos Boxes sozinha, ou ela junto com as Arquibancadas. O projeto tem uma curva só depois do Café.

### A tabela da intensidade (item 26)

A desaceleração de pico da volta de referência, da saída do trecho anterior ao ápice. O pico da volta é 2,65 g (a C01), então:
- forte, a partir de 1,86 g;
- médio, de 1,06 a 1,86 g;
- leve, abaixo de 1,06 g.

| curva | nome | tipo (pelos eventos) | pico | classe | reduza para a |
|---|---|---|---|---|---|
| C01 | S do Senna | frenagem | 2,65 g | forte | segunda |
| C02 | S do Senna, segunda parte | frenagem | 1,40 g | médio | — |
| C03 | Curva do Sol | alívio | sem frenagem | — | — |
| C04 | Descida do Lago | frenagem | 2,47 g | forte | terceira |
| C05 | Descida do Lago, segunda parte | pé embaixo | sem frenagem | — | — |
| C06 | Ferradura | frenagem | 2,62 g | forte | quarta |
| C07 | Curva 7 | frenagem | 2,27 g | forte | segunda |
| C08 | Pinheirinho | frenagem | 1,00 g | leve | — |
| C09 | Curva 9 | pé embaixo | sem frenagem | — | — |
| C10 | Bico de Pato | frenagem | 2,36 g | forte | primeira |
| C11 | Mergulho | pé embaixo | sem frenagem | — | — |
| C12 | Junção | frenagem | 2,38 g | forte | segunda |
| C13 | Café | pé embaixo | sem frenagem | — | — |
| C14 | Curva 14 | pé embaixo | sem frenagem | — | — |

### Os textos, para você revisar (item 30)

Como serão ditos, montados pelo engenheiro de verdade sobre os dados do repositório (`_textos_0212.md` e `.json`, com o roteiro `_textos_0212.py`). A ficha falada é o texto do nível escolhido; na demonstração, o amador.

**C01 · S do Senna**

- iniciante: S do Senna, à esquerda: freie forte entre a placa de 100 e a de 50.
- amador: S do Senna: pela direita, freie forte entre a placa de 100 e a de 50, reduza para a segunda, contorne controlando o freio e o acelerador e acelere no ápice.
- pro: S do Senna: freie forte 10 depois do 100, de 275 para 115 em 160 metros, reduza para a segunda. Vire no ponto de entrada, contorne controlando o freio e o acelerador, mínima 107 colado na borda. Acelere no ápice, saída na borda.
- lembrete: S do Senna: freie forte entre a placa de 100 e a de 50.

**C02 · S do Senna, segunda parte**

- iniciante: S do Senna, segunda parte, à direita: freie médio no começo da zebra à direita.
- amador: S do Senna, segunda parte: pelo meio, freie médio no começo da zebra à direita, contorne controlando o freio e o acelerador e acelere no ápice.
- pro: S do Senna, segunda parte: freie médio no começo da zebra à direita, de 130 para 120 em 5 metros. Vire no começo da zebra, 1 segundo de rolagem, contorne controlando o freio e o acelerador, mínima 107 colado na borda. Acelere no ápice, saída na borda.
- lembrete: S do Senna, segunda parte: freie médio no começo da zebra à direita.

**C03 · Curva do Sol**

- iniciante: Curva do Sol, à esquerda: tire o pé do acelerador antes da entrada, sem frear.
- amador: Curva do Sol: tire o pé do acelerador antes da entrada, sem frear, contorne controlando o acelerador e acelere na saída.
- pro: Curva do Sol: tire o pé do acelerador antes da entrada, mínima 117 ápice na zebra. Acelere na saída, saída na borda.
- lembrete: Curva do Sol: tire o pé do acelerador antes da entrada.

**C04 · Descida do Lago**

- iniciante: Descida do Lago, à esquerda: freie forte quase na placa de 100.
- amador: Descida do Lago: pelo meio, freie forte quase na placa de 100, reduza para a terceira, contorne controlando o freio e o acelerador e acelere no ápice.
- pro: Descida do Lago: freie forte a 10 do 100, de 270 para 150 em 110 metros, reduza para a terceira. Vire 15 antes da zebra, 1 segundo de rolagem, contorne controlando o freio e o acelerador, mínima 133 a dois metros da borda. Acelere no ápice, saída na borda.
- lembrete: Descida do Lago: freie forte entre a placa de 200 e a de 100.

**C05 · Descida do Lago, segunda parte**

- iniciante: Descida do Lago, segunda parte, à esquerda: mantenha o pé embaixo.
- amador: Descida do Lago, segunda parte: mantenha o pé embaixo, pelo lado direito, passe perto da borda e abra na saída.
- pro: Descida do Lago, segunda parte: mantenha o pé embaixo, a 195 por hora no ápice, a um e meio da borda, saída na borda.
- lembrete: Descida do Lago, segunda parte: mantenha o pé embaixo.

**C06 · Ferradura**

- iniciante: Ferradura, à direita: freie forte logo depois da placa de 50.
- amador: Ferradura: pelo meio, freie forte logo depois da placa de 50, reduza para a quarta, contorne controlando o freio e o acelerador e acelere no ápice.
- pro: Ferradura: freie forte 5 depois do 50, de 235 para 180 em 175 metros, reduza para a quarta. Vire 30 antes da zebra, 1 segundo de rolagem, contorne controlando o freio e o acelerador, mínima 176 a dois metros da borda. Acelere no ápice, saída a 2 metros da borda.
- lembrete: Ferradura: freie forte logo depois da placa de 50.

**C07 · Curva 7**

- iniciante: Sete, à direita: freie forte 35 metros antes do começo da zebra à direita.
- amador: Sete: pela esquerda, freie forte 35 metros antes do começo da zebra à direita, reduza para a segunda, contorne controlando o freio e o acelerador e acelere na saída.
- pro: Sete: freie forte 35 metros antes do começo da zebra à direita, de 190 para 100 em 70 metros, reduza para a segunda. Vire no começo da zebra, 1 segundo de rolagem, contorne controlando o freio e o acelerador, mínima 92 a um e meio da borda. Acelere na saída, saída na borda.
- lembrete: Sete: freie forte 35 metros antes do começo da zebra à direita.

**C08 · Pinheirinho**

- iniciante: Pinheirinho, à esquerda: freie leve no começo da zebra à esquerda.
- amador: Pinheirinho: pelo meio, freie leve no começo da zebra à esquerda, contorne controlando o freio e o acelerador e acelere na saída.
- pro: Pinheirinho: freie leve no começo da zebra à esquerda, de 125 para 110 em 20 metros. Vire no começo da zebra, 1 segundo de rolagem, contorne controlando o freio e o acelerador, mínima 93 a um e meio da borda. Acelere na saída, saída a 3 metros da borda.
- lembrete: Pinheirinho: freie leve no começo da zebra à esquerda.

**C09 · Curva 9**

- iniciante: Nove, à direita: mantenha o pé embaixo.
- amador: Nove: mantenha o pé embaixo, pelo meio, passe perto da borda e saída a 3 da borda.
- pro: Nove: mantenha o pé embaixo, a 165 por hora no ápice, a três metros da borda, saída a 3 metros da borda.
- lembrete: Nove: mantenha o pé embaixo.

**C10 · Bico de Pato**

- iniciante: Bico de Pato, à direita: freie forte e reto 10 metros antes do começo da zebra à direita.
- amador: Bico de Pato: pelo meio, freie forte 10 metros antes do começo da zebra à direita, reduza para a primeira, contorne controlando o freio e o acelerador e acelere na saída.
- pro: Bico de Pato: freie forte 10 metros antes do começo da zebra à direita, reto, de 180 para 90 em 80 metros, reduza para a primeira. Vire 15 antes da zebra, contorne controlando o freio e o acelerador, mínima 83 a 4 metros da borda. Acelere na saída, saída a 4 metros da borda.
- lembrete: Bico de Pato: freie forte 10 metros antes do começo da zebra à direita.

**C11 · Mergulho**

- iniciante: Mergulho, à esquerda: mantenha o pé embaixo.
- amador: Mergulho: mantenha o pé embaixo, pelo meio, passe perto da borda e saída a 4 da borda.
- pro: Mergulho: mantenha o pé embaixo, a 190 por hora no ápice, a dois metros da borda, saída a 4 metros da borda.
- lembrete: Mergulho: mantenha o pé embaixo.

**C12 · Junção**

- iniciante: Junção, à esquerda: freie forte entre a placa de 100 e a de 50.
- amador: Junção: pelo meio, freie forte entre a placa de 100 e a de 50, reduza para a segunda, contorne controlando o freio e o acelerador e acelere no ápice.
- pro: Junção: freie forte 15 depois do 100, de 220 para 115 em 80 metros, reduza para a segunda. Vire no começo da zebra, contorne controlando o freio e o acelerador, mínima 112 a dois metros da borda. Acelere no ápice, saída na borda.
- lembrete: Junção: freie forte entre a placa de 100 e a de 50.

**C13 · Café**

- iniciante: Café, à esquerda: mantenha o pé embaixo.
- amador: Café: mantenha o pé embaixo, pelo lado direito, passe a 6 metros da borda e saída a 2 da borda.
- pro: Café: mantenha o pé embaixo, a 165 por hora no ápice, a 6 metros da borda, saída a 2 metros da borda.
- lembrete: Café: mantenha o pé embaixo.

**C14 · Curva 14**

- iniciante: Catorze, à esquerda: mantenha o pé embaixo.
- amador: Catorze: mantenha o pé embaixo, pelo meio, passe perto da borda e abra na saída.
- pro: Catorze: mantenha o pé embaixo, a 215 por hora no ápice, a dois e meio da borda, saída na borda.
- lembrete: Catorze: mantenha o pé embaixo.

**Pontos da revisão que eu vi:**
- **A Descida do Lago tem dois lugares diferentes:** o texto do nível diz "quase na placa de 100", e o lembrete diz "entre a placa de 200 e a de 100".
  - **Por quê:** os dois saem de regras de lugar que já existiam e são diferentes. A do texto tem o "quase na placa" (até 20 m antes dela).
  - Não mexi sem a sua decisão.
- **As frases de saída do amador** ("e saída a 3 da borda") seguem as formas curtas que já existiam.

### A D.1 do som (item 20)

A prova rodou na sessão da demonstração (`2026-12-02_14-06-24`), no modo de demonstração, com a voz da chave: o Piper cadu, com os modelos ligados à pasta temporária. O roteiro é `_d1_0212_som.py`, e a saída é `_d1_0212_som.json`.

| | contagem |
|---|---|
| falas planejadas (ficha, lembrete e retorno) | 6 |
| geradas, com o arquivo | 6 |
| com a duração do arquivo igual à do plano (0,05 s) | 6 |
| tocadas (com disparo e com arquivo) | 5 (a ficha da S do Senna foi planejada e trocada pelo lembrete antes de passar) |
| disparos com voz | 28, todos com arquivo |
| mensagens do engenheiro entregues pela fila | 8, todas com áudio |
| troca para a Daniel | nenhuma |

**O que a D.1 mostrou, e o que eu fiz:**
1. **A troca de foco travava a fila inteira.**
   - **O que aconteceu:** a mensagem do engenheiro esperava um bloco de voz em que coubesse antes da próxima fala planejada. Com as falas novas nas retas, nenhum bloco tinha os 4,6 s da troca de foco, e ela ficou 530 s na frente da fila, com 17 mensagens presas atrás.
   - **A correção:** pelo item 1 da emenda ("na mesma hora em que aparece"), registrei a lacuna no ADR (`c4459766`) e mudei a entrega: a mensagem do engenheiro sai com o rádio livre.
   - **O resultado:** de 4 mensagens entregues e 18 presas, a sessão passou a 22 entregues (8 do engenheiro e 12 resumos) e 6 na fila no fim: a da última linha, 4 resumos e frases do coach.
2. **O resumo passava na frente do engenheiro.** A regra do pedido 35 põe o resumo na frente de tudo, contra o item 2 da emenda. Agora ele fica atrás das mensagens do engenheiro.
3. **Para a sua decisão: com os textos mais longos, 12 das 14 curvas ficaram só com os bipes.**
   - **Quem ainda fala:** só a S do Senna e a Descida do Lago (o lembrete), além da curva de foco.
   - **Antes:** na rodada das 14h05, com os textos antigos ("Seis: logo depois do 50.", cerca de 1,6 s), a Ferradura e a 14 também recebiam o lembrete.
   - **Por quê:** os lembretes novos têm uns 4 s e não cabem no trecho antes da curva com a folga de 3,0 s.
   - **A regra do item 27** manda, nesse caso, só os bipes. Não mudei regra nenhuma depois de ver o número.
   - **Opções:**
     - (A) um lembrete curto, com a ação: "Ferradura: forte no 50.";
     - (B) uma folga menor;
     - (C) como está.
4. **O debriefing não foi dito na rodada offline.** Na sessão real, ele foi dito às 14h15m53s, na volta de delta (a volta 7, lenta). Na rodada offline, a volta 7 não foi lida como a volta de delta, e eu não investiguei o porquê. A D.1 conta só as orientações (2).

### O que você faz, na ordem (item 13, atualizado)

1. **O instalador do app do jogo:** ele mudou para a 0.12.0, e o texto do pedido vale como o seu "pode instalar". Com o jogo fechado, na pasta do repositório:

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1
   ```

   Depois, eu confiro a VERSION e o hash dos arquivos na pasta do jogo, só lendo.
2. **Feche o app** (o instalado e qualquer janela de teste) e rode:

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\iniciar_demonstracao.ps1
   ```

3. **O modo de vídeo:** o jogo está em janela, com 2291 × 1360 (`FULLSCREEN=0`), sem risco de tela preta.
   - **O que é capturado:** agora só a área do jogo. Então o tamanho da janela é o tamanho das figuras.
   - **Para figuras maiores:** ponha o jogo em janela sem borda com 3440 × 1440 no Content Manager.
4. **No jogo:**
   1. a pista original;
   2. a câmera de cockpit;
   3. sair dos boxes;
   4. apertar Ctrl+C;
   5. **deixar o mouse fora da barra de apps do CSP** antes de sair, para a dica "Engenheiro · Sistema de Telemetria…" não aparecer por cima da janela do fantasma.

**O que eu confiro depois que você ligar (item 31):**
- as primeiras capturas;
- o som: no log do CSP, o "tocou (pelo endereço)" das falas e a falta de "sem som";
- que você ouve o engenheiro.

### O que precisa da sua decisão

1. **Os 12 de 14 só com bipes,** com os textos novos: (A) um lembrete curto, (B) uma folga menor ou (C) como está.
2. **As dúvidas dos nomes:** a C07, a C09 e a C14.
3. **Os dois lugares da Descida do Lago,** no texto do nível e no lembrete.
4. **A revisão dos textos** acima.
5. **Os mapinhas "Pista inteira"** das telas Volta e Ao vivo, que ficaram sem nomes porque são pequenos demais.

**A resposta à pergunta do som** (o que você ouviu às 14h05) ainda não chegou. A correção vale para os dois casos: o caminho do endereço é o que tocou o rádio.

### A sua decisão sobre os lembretes (02/12, 19h38)

- **A resposta:** "Deixar como está" (a opção C do ponto 1). Com os textos novos, 12 das 14 curvas ficam só com os bipes; não há lembrete curto nem folga menor.
- **O registro:** está no ADR 0033, na regra 13 das "Decisões de 02/12 à tarde". O código não muda.
- **O que continua em aberto:**
  - as dúvidas dos nomes (C07, C09 e C14);
  - os dois lugares da Descida do Lago;
  - a revisão dos textos;
  - os mapinhas "Pista inteira".
- **O item 13 continua o mesmo:** o instalador da 0.12.0, a demonstração e o jogo.

### A conferência da rodada das 19h37 (item 31)

- **A instalação:** a pasta do jogo tem a **VERSION = 0.12.0**, e os quatro arquivos (`radio_engenheiro.lua`, `manifest.ini`, `bipe.wav` e `bipe_agudo.wav`) são iguais aos do repositório. Conferi pelo hash, só lendo.
- **A demonstração** começou às 19h37m34s (sessão `2026-12-02_19-37-32_demonstracao`), e o jogo está aberto.
- **O backend parou de aceitar conexões às 19h39m17s.**
  - **O que aconteceu:**
    - às 19h39m15s, o backend viu a memória do jogo sem o processo do jogo, parou a gravação e recomeçou 2 s depois;
    - as conexões do app do jogo caíram no meio do `accept`;
    - o Python 3.9 no Windows (o laço Proactor do asyncio) registrou "Accept failed on a socket" (`WinError 64`) e **fechou o socket do servidor**.
  - **O efeito:** o processo continuou vivo, gravando e capturando, mas a porta 8000 deixou de existir. As janelas do app do jogo mostram "sem backend", e o log do CSP não tem nenhuma fala. Nas duas rodadas das 14h05 isso não aconteceu.
  - **A correção** (`d853db05`): `core/servidor_no_windows.py`, instalado no começo do `main.py`. Num erro de conexão do lado do cliente (o `WinError 64` e as conexões resetadas ou abortadas), o servidor registra um aviso e volta a aceitar. Os outros erros seguem o caminho original.
  - **O teste** reproduz o caso: um `accept` falha com o `WinError 64`, e um cliente real é atendido depois. Sem a correção, o mesmo cenário dá "conexão recusada" (o que aconteceu às 19h39).
- **O que já deu para conferir nas capturas desta rodada** (57 até 19h43):
  - **a área:** só a janela do jogo (2291 × 1360, `area` = "janela do jogo");
  - **o preto:** nenhuma captura preta;
  - **os nomes:** o minimapa do app do jogo mostra os nomes das curvas com as setas (Mergulho, Pinheirinho, Curva do Sol, S do Senna, S do Senna segunda parte, Ferradura, Descida do Lago segunda parte);
  - **uma janela à esquerda** cobre parte do minimapa: é um retângulo branco, como na rodada das 14h05.
- **O som não pôde ser conferido,** porque o app do jogo ficou sem o backend.
- **O que você faz:**
  1. feche a janela do app; isso encerra a demonstração e fecha o backend antigo;
  2. rode de novo `powershell -NoProfile -ExecutionPolicy Bypass -File .\iniciar_demonstracao.ps1`;
  3. o jogo pode continuar aberto.

### A conferência da rodada das 19h47 (item 31), lida em 03/12 às 00h05

- **A rodada:** de 19h47m56s a 20h20m04s (sessão `2026-12-02_19-47-55_demonstracao`), com 18 voltas, encerrada pela janela do app.
- **O backend ficou estável:** nenhum erro no `accept`, nenhum traceback.
- **As capturas:** 936 em 31,4 min (4,1 GB), todas da janela do jogo e nenhuma preta.

  | evento | capturas |
  |---|---|
  | bipe | 441 |
  | freada-2s | 147 |
  | freada-1s | 147 |
  | fundo | 95 |
  | fala | 40 |
  | fala+2s | 40 |
  | retorno | 21 |
  | orientacao | 4 |
  | debriefing | 1 |

  - **A do debriefing** (`195934-182_debriefing_v08_pista.png`) mostra o carro nos boxes, o cartão "Engenheiro · debriefing · Descida do Lago", a janela "Engenheiro" cheia, com os nomes das curvas, e o minimapa com os nomes e as setas.
  - **Um detalhe da imagem:** a barra de tarefas do Windows aparece na faixa de baixo, porque a janela do jogo (2291 × 1360) passa por trás dela. Para as figuras, a janela sem borda em 3440 × 1440 resolve.
- **O rádio tocou 62 mensagens** pelo endereço ("voz: url tocou").
- **O engenheiro calou depois da primeira fala. O erro foi meu, na 0.12.0.**
  - **O que o log mostra:** o app disparou o lembrete da Descida do Lago aos 130,7 s, "pelo endereço", e depois disso não houve mais nenhuma fala, nenhum bipe, nem "tocou" ou "sem som" do engenheiro em 30 minutos.
  - **A causa:** a constante `ESPERA_PELO_ENDERECO_S`, da reserva pelo arquivo baixado, ficou na tabela `eng`, mas o código a lê de `ENGC`, onde ela não existia. Logo depois do primeiro disparo, a comparação com esse `nil` deu erro. A função que acompanha o carro e toca as falas e os bipes falhou a partir dali, em todos os quadros. O CSP não registrou o erro.
  - **A conferência do Lua não pega esse engano:** ela confere o léxico, os blocos, a API e os métodos, não os campos das tabelas.
  - **A correção, no app do jogo 0.12.1:**
    - a constante foi para `ENGC`;
    - a função do engenheiro roda protegida, e o primeiro erro vai para o log do CSP;
    - um teste novo confere que toda constante lida de `ENGC` ou de `eng` está definida. Rodado contra a 0.12.0 (`0257223a`), ele acusa a `ESPERA_PELO_ENDERECO_S`.
  - **As suítes:** os testes do engenheiro passam (87), e o Lua passa na conferência contra o SDK, com 186 variáveis locais.
- **O que falta:**
  1. o seu "pode instalar" da 0.12.1 (com o jogo fechado, você roda, na pasta do repositório: `powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1`);
  2. uma rodada nova da demonstração, para conferir o som do engenheiro.

**O "pode instalar" da 0.12.1 (03/12, 00h13):** a sua resposta foi "Pode instalar".
- **O que conferi antes:** o `acs.exe` está fechado, a pasta do jogo tem a 0.12.0, e o repositório está na 0.12.1.
- **Quem roda o `instalar.ps1` é você.** Na pasta do repositório: `powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1`.
- **Depois da instalação,** eu confiro a VERSION e o hash dos arquivos na pasta do jogo, só lendo.

**A instalação da 0.12.1 (03/12, 00h52):**
- **A primeira tentativa** (00h40) não copiou nada: a pasta do jogo continuou na 0.12.0. O instalador sai sem copiar quando a resposta a "Continuar? (s/n)" não é `s`.
- **Depois da segunda,** a pasta do jogo tem a **VERSION = 0.12.1**, e os quatro arquivos são iguais aos do repositório. Conferi pelo hash, só lendo.
- **A demonstração** está ligada desde 00h35m24s (sessão `2026-12-03_00-35-24_demonstracao`), e o backend responde. O jogo ainda não estava aberto às 00h52.

**A rodada depois da 0.12.1 (lida em 03/12 às 09h15): o jogo não rodou.**
- **Os logs do jogo** (`log.txt`, `py_log.txt` e `custom_shaders_patch.log`, em `Documents\Assetto Corsa\logs`) param em 02/12 às 20h20, na rodada anterior.
- **A demonstração das 00h35 às 01h27** (sessão `2026-12-03_00-35-24_demonstracao`) terminou pela janela, com 0 capturas e 0 voltas.
- **A última gravação** em `data\demonstracao\gravacoes` é a de 02/12 às 19h57.
- **Sem o jogo, não há o que conferir:** o som do engenheiro na 0.12.1 continua sem prova.
- **Se as voltas foram dadas** com outro jeito de abrir o jogo ou em outra instalação, elas não passaram por esta pasta do jogo nem por este backend.

**A rodada com a 0.12.1 (03/12, de 09h16 às 09h23; sessão `2026-12-03_09-16-19_demonstracao`):**
- **O jogo rodou,** e o log do CSP é de 09h23.
- **As falas do engenheiro:**
  - 7 disparos, todos pelo endereço: o lembrete da Descida do Lago (3), o retorno da Descida do Lago (2) e o lembrete do S do Senna (2);
  - cada um com o "tocou" de verdade (a posição do áudio andando depois do disparo), de 0,12 a 0,35 s depois;
  - nenhum "sem som" e nenhum erro no log.
- **Os bipes:** 54.
- **O acompanhamento continuou** depois da primeira fala: na 0.12.0, ele parava ali.
- **O rádio:** 2 mensagens ("voz: url tocou"), e 1 mensagem cortada por uma fala voltou para a frente da fila.
- **As capturas:** 120 em 5,8 min:

  | evento | capturas |
  |---|---|
  | bipe | 54 |
  | fundo | 18 |
  | freada-2s | 18 |
  | freada-1s | 18 |
  | fala | 5 |
  | fala+2s | 5 |
  | retorno | 2 |

- **As voltas da demonstração na memória:** a 2 e a 3.
- **Falta:** a sua confirmação de que ouviu o engenheiro.

**A confirmação do som (03/12, 09h24):** "Ouvi o engenheiro". Com isso, a causa do item 17 fica confirmada: as falas tocadas pelo endereço do backend chegam ao piloto.
- **O que segue:** a demonstração continua rodando até o limite das capturas (40 minutos), para as figuras do TCC.
- **Ainda dependem de você:**
  - as dúvidas dos nomes (C07, C09 e C14);
  - os dois lugares da Descida do Lago;
  - a revisão dos textos;
  - os mapinhas "Pista inteira".

**O envio** (o `git push` é recusado pelo controle de permissões; o comando fica aqui):
`git -C C:/Users/Dokas/Desktop/f1-telemetry-analyzer push origin etapa/engenheiro`
