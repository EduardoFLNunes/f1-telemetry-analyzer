# Realidade aumentada: o rádio do engenheiro, os mapas, o replay da curva e o engenheiro que acompanha a volta (pedido 31, ADR 0020; pedidos 35 e 36, ADR 0021; pedido 52, ADR 0033)

O rádio leva o que o coach já decide até o piloto, durante a volta, com o jogo em tela cheia: uma mensagem curta, num cartão dentro do jogo e em voz, no momento em que dá para ouvir. É o jeito de o Modelo 2 chegar ao piloto (ADR 0018). O rádio não decide nada do coach: quais frases saem, o limite de 3 por volta, o foco e o limiar continuam no coach. Desde o pedido 35, ele também analisa as voltas a cada 3 voltas válidas, lendo só o que a volta ao vivo e o store já medem (ADR 0021). O app do jogo ganhou dois mapas com o fantasma da referência: o minimapa, com a pista inteira, e o mapa aproximado, a vista de perto da tela Volta. Desde o pedido 36, todo número falado tem a unidade (seção 2.6), os dois mapas marcam a freada da IA e o engenheiro mostra o que diz: o replay da curva (seção 5.4), no jogo e na tela Ao vivo.

## 1. Como funciona

1. **O coach ao vivo** mede a volta na geometria oficial e, quando um microssetor de foco passa o limiar, publica uma frase (`coaching_event`).
2. **O backend monta cada mensagem uma vez** (`backend/core/radio/texto.py`), com o cartão e a fala. São quatro tipos:

   | tipo | quando nasce | a fala dura até |
   |---|---|---|
   | frase do coach | quando o coach publica (no máximo 3 por volta, regra do coach) | cerca de 6 s |
   | resumo | na linha de chegada | cerca de 7 s |
   | análise | a cada 3 voltas válidas da sessão (pedido 35) | cerca de 8 s |
   | teste | pela tela Sistema | — |

   **As regras da escrita:** português com acento, número com vírgula, microssetor contado a partir de 1 (o índice 2 do coach é o microssetor 3) e curva pelo nome técnico, com o lado por extenso (ADR 0003). Sempre a diferença medida contra uma volta real, nunca um ganho prometido (ADR 0012).
3. **Ela espera uma janela de rádio** (seção 3) e só é entregue se a fala inteira cabe no que resta da janela, na velocidade do carro. Nada é dito dentro das 14 curvas. Sai uma por vez: a seguinte espera o áudio da anterior acabar. O resumo vai para a frente da fila.
4. **O app do jogo e a tela Ao vivo** leem as mensagens entregues em `/api/radio/mensagens` e mostram o mesmo texto. A tela Volta usa a mesma escrita nas frases de uma volta gravada.

## 2. O que o rádio diz (pedido 35)

> **Desde o pedido 51 (ADR 0032), a referência é a volta do modelo:** a melhor volta válida da L2, 1:24,552. Onde os exemplos abaixo dizem "da IA", a fala de hoje diz "da referência" ("atrás da referência", "freou 34 metros antes da referência", "a referência freia 12 m depois de você"); "do seu recorde" e "da melhor da sessão" ficam, e "Melhor volta da sessão" virou "Melhor da sessão". Os exemplos ficam como foram medidos na época. Nas 4 sessões de 13/10, 18/10, 21/10 e 12/11, fora do tempo real e com a voz de verdade, nenhuma mensagem perdeu a causa com a troca, três ganharam a causa (o "Melhor da sessão" é mais curto), nenhuma fala passou do limite e nenhuma fala, cartão ou rótulo diz "IA" para a referência (`docs/handoff/2026-11-15_51_volta-de-referencia-do-modelo_radio_antes_e_depois.json`).

Os exemplos são das sessões de 13/10 e 18/10, passadas pelo rádio fora do tempo real, com a voz de verdade e o cronômetro do gravador (handoff do pedido 35). Desde o pedido 36, as falas são as com as unidades (seção 2.6), da mesma passagem refeita (handoff do pedido 36).

### 2.1 A frase do coach com a causa

A voz diz a curva, a diferença e a causa principal, quando o `evidence` do coach tiver:

- **a regra:**
  1. a freada, quando a diferença do ponto de freada passa de 15 m;
  2. senão, a mínima, quando a diferença passa de 8 km/h;
  3. abaixo dos dois cortes, a voz não diz causa.
- **exemplos:**

  *Medidos antes do pedido 45, com as palavras de então ("Freia", "Mínima de", "Passa"). As palavras de hoje estão nas seções 2.2 e 2.6; a duração nova de cada variante está no relatório do pedido 45.*

  | cartão | fala | dura |
  |---|---|---|
  | C12, esquerda · +1,87 s para a volta da IA no microssetor 44 · a IA freia 54 m depois de você | "Curva 12: 1,9 segundo atrás da IA. Freia 54 metros antes da IA." | 6,2 s |
  | C11, esquerda · +1,25 s para a volta da IA no microssetor 39 · mínima da IA 94 km/h, a sua 64 km/h | "Curva 11: 1,3 segundo atrás. Mínima de 64 contra 94 quilômetros por hora." | 7,2 s |

O cartão continua com todos os números (os dois tempos, a freada e a mínima).

### 2.2 O resumo na linha

**Pedido 45 (ADR 0027):** o resumo diz onde e por quê. Pela ordem de importância:

1. a diferença para a melhor volta da sessão ("atrás da melhor da sessão"); ou "melhor volta da sessão", com o quanto ela foi mais rápida; ou "recorde pessoal", se bater a melhor de todas as sessões do store, para o carro e a pista;
2. a curva da volta, com a perda e a causa;
3. a diferença para a referência escolhida: "da IA" (o padrão) ou "do seu recorde" (a sua melhor volta limpa do store);
4. a diferença para a anterior, só quando a volta melhorou sem ser a melhor;
5. o tempo. O cartão sempre traz o tempo e todos os números.

As variantes vão da mais completa à mais curta e perdem os itens de baixo para cima; fica a primeira que cabe em 8,0 s (decisão do Eduardo de 12/11; era 7,7 s). **Toda diferença diz contra quem** (mesma decisão): "Melhor volta da sessão, 2,5 segundos atrás do seu recorde."

| cartão | fala | dura |
|---|---|---|
| Volta 7: 1:29,432 · melhor volta, −0,168 s · +4,603 s para a volta da IA (1:24,829) · mais perdeu na C01, esquerda: +0,77 s; na mínima, +0,41 s; passou 7,5 m por fora no ápice | "Melhor volta, 2 décimos mais rápida. Curva 1: 8 décimos, passou 8 metros por fora no ápice." | 7,33 s |
| Volta 11: 2:39,687 · +70,255 s para a sua melhor (1:29,432) · +74,857 s para a volta da IA (1:24,829) · volta com rodada: fora da análise | "Volta com rodada: 2 minutos e 39,7 segundos, 70,3 segundos atrás da sua melhor." | 7,41 s |

Os dois são de 01/11, com a voz de verdade e as palavras de antes de 12/11 ("Melhor volta", "da sua melhor"). **O que cabe:** pela ordem de importância, a diferença para a IA é a primeira a sair quando a curva precisa caber. Com o limite de 8,0 s, os números de cada sessão estão no relatório do pedido 45.

- **A melhor volta** é a mais rápida da sessão entre as que contam para a análise.
- **A curva e a causa** só entram numa volta que conta: completa pela regra do coach, com as medidas e sem rodada. A volta da IA continua calada.
- **A regra "boxes" do coach** (a lateral acima de 10 m, abaixo de 90 km/h) só vale no pit lane desde o pedido 45: em Interlagos, os microssetores 54 a 59 e 0 a 10. Antes, uma saída larga em qualquer ponto da pista deixava a volta incompleta.
- **O porquê:** o trecho da curva (freada, mínima ou saída) com a maior parte da perda, pelas separações da diferença acumulada do pedido 43; a causa é a medida desse trecho, se ela passar do corte (ADR 0027). Sem medida acima do corte, a voz diz só o trecho: "perdeu 3 décimos na saída".
- **A curva que não cabe** vai numa mensagem própria (`origem: curva`), no fim da fila. Se o carro passar pela curva antes de achar uma janela, a mensagem sai da fila.
- **O replay do resumo:** a curva citada, com o trecho da causa marcado.

### 2.3 A análise das voltas

- **Quando:** a cada 3 voltas válidas da sessão, sobre essas 3. Uma volta é válida quando:
  - não teve a IA;
  - o coach mediu todos os microssetores;
  - a volta ao vivo tem o relógio medido em pelo menos 90% dos pontos da grade;
  - **nenhuma curva perdeu mais de 5 s contra a referência** (pedido 36, decisão do Eduardo de 22/10). Uma perda dessas é uma rodada ou uma saída de pista: no teste de 21/10, a volta 5 perdeu 26,5 s na C12 e entrou na primeira análise. A volta com rodada não conta para a análise, e o resumo dela diz o tempo e a diferença sem citar a curva. É uma regra só do rádio (`PERDA_DE_RODADA_S` em `core/radio/analise.py`): o coach, o store e as regras de volta válida do store não mudam.
- **As curvas:** até 2 das 14, pela maior perda mediana contra a referência escolhida na Coleta, e só as perdidas em pelo menos 2 das 3 voltas.
- **As medidas de cada curva** (`backend/core/radio/analise.py`), sempre "sua volta menos a referência", em mediana das 3 voltas:

  | medida | de onde vem |
  |---|---|
  | perda no trecho da curva | o relógio da grade, do meio da reta anterior ao meio da seguinte (o trecho do relatório de evolução) |
  | ponto de freada (m) | o primeiro ponto com o freio acima de 0,15, do ápice anterior ao ápice (o relatório de evolução) |
  | mínima (km/h) | a menor velocidade dentro da curva (o relatório de evolução) |
  | volta ao acelerador cheio (m) | montada aqui: o primeiro ponto, do ápice ao fim do trecho, com o acelerador em 0,95 ou mais |
  | traçado (m) | montado aqui: a posição lateral no ponto da mínima da referência, com o lado por extenso (ADR 0003) |

  A volta do piloto é a grade que a volta ao vivo guarda, com a projeção que o coach já faz; a referência é a volta do store v2. Nenhuma conta de física nova.
- **O que vai na fala:** as diferenças que mais pesam, até 2 por curva. O peso é a diferença dividida pelo corte da medida (seção 2.4); só entra o que passa do corte. Se a fala não couber em cerca de 8 s, sai a variante mais curta (seção 2.5).
- **Como cada diferença é falada:** uma frase, como na frase do coach, com a unidade e contra quem (seção 2.6):
  - "Freou 46 metros antes da IA.";
  - "Mínima 26 quilômetros por hora abaixo da IA.";
  - "Acelerou 14 metros depois da IA.";
  - "Passou 8 metros por fora no ápice.": de 2 m para cima, o número inteiro; abaixo de 2 m, com a vírgula e no singular ("1,8 metro").

  Contra a sua melhor volta (a referência "minha melhor"), "do seu recorde" (era "da sua melhor" até 12/11). Se couber, a análise começa pela tendência: "Média 9 décimos mais lenta que as 3 anteriores." (pedido 45).
- **O cartão:** as curvas com todos os números, uma linha por curva.
- **Exemplos:**

  *Medidos antes do pedido 45, com as palavras de então ("Freia", "Mínima de", "Passa"). As palavras de hoje estão nas seções 2.2 e 2.6; a duração nova de cada variante está no relatório do pedido 45.*

  | sessão | cartão | fala | dura |
  |---|---|---|---|
  | 18/10 | Análise das voltas 3, 7 e 8 · C04 perde 1,04 s por volta · C01 perde 0,95 s por volta, contra a volta da IA. Linha da C04: perde 1,04 s por volta (1,04 s · 1,06 s · 0,22 s); mínima 102 contra 128 km/h; freada 40 m antes; acelerador cheio 16 m depois; traçado 1,5 m mais à direita | "Curva 4: perde 1,0 segundo por volta. Mínima de 102 contra 128 quilômetros por hora." (sem a abertura, para caber) | 7,8 s |
  | 18/10 | Análise das voltas 9, 12 e 13 · C01 perde 0,86 s por volta · C05 perde 0,55 s por volta | "Análise das voltas 9, 12 e 13. Curva 1: perde 9 décimos por volta. Freia 46 metros antes da IA." | 8,7 s |
  | 13/10 | Análise das voltas 6 a 8 · C01 perde 1,09 s por volta · C11 perde 0,70 s por volta | "Análise das voltas 6 a 8. Curva 1: perde 1,1 segundo por volta. Freia 36 metros antes da IA." | 8,3 s |
  | 21/10 | Análise das voltas 16 a 18 · C01 perde 1,21 s por volta · C10 perde 0,46 s por volta | "Voltas 16 a 18. Curva 1: perde 1,2 segundo por volta. Passa 8 metros mais à direita que a IA." | 8,3 s |

### 2.4 Os cortes e o porquê

Abaixo do corte, a diferença está dentro da variação normal do próprio piloto de uma volta para outra, e não é dita. Cada corte é a mediana do desvio-padrão volta a volta daquela medida, por curva e por sessão, nas 73 voltas humanas do store v2 de 11/10 a 18/10, arredondada:

| medida | variação medida (mediana; p75) | corte |
|---|---|---|
| ponto de freada | 14,7 m; 21,6 m | 15 m |
| mínima | 7,7 km/h; 10,9 km/h | 8 km/h |
| volta ao acelerador cheio | 10,7 m; 18,7 m | 10 m |
| traçado | 1,76 m; 2,25 m | 1,8 m |

Na análise, vale a mediana de 3 voltas, que varia menos que uma volta: o corte de uma volta é, então, conservador. A frase do coach usa os mesmos cortes da freada e da mínima.

### 2.5 Quanto cabe em cada janela

- **A voz a 1,4x** (era 1,25x no pedido 31): os números falados por extenso faziam a frase com a causa, o resumo com a curva e a análise passarem de 6, 7 e 8 s. Não estava no pedido 35 e ficou registrada como desvio no relatório dele. **O Eduardo aprovou a 1,4x em 22/10** (pedido 36).
- **As variantes:** cada mensagem traz a fala da mais completa à mais curta. O rádio gera o áudio e fica com a primeira que cabe no limite do tipo: 7,3 s (frase do coach), 7,7 s (resumo; 8,0 s desde 12/11, pedido 45) e 8,8 s (análise). Eram os 6, 7 e 8 s do pedido 35 com 10% de folga; a frase do coach subiu de 6,6 para 7,3 s no pedido 36, decisão do Eduardo, para a causa com a unidade caber (seção 2.6).
- **A entrega:** só quando a fala inteira cabe no que resta da janela, pela velocidade do carro, com 0,3 s de folga.
- **Nas duas sessões** (todas as falas couberam no que restava da janela):

  | sessão | tipo | mensagens | a fala dura | onde foi entregue |
  |---|---|---|---|---|
  | 18/10 | resumo | 13 | 6,1 a 7,7 s | 12 na reta oposta (723 m, sobrando 7,8 a 8,7 s), 1 na reta dos boxes |
  | 18/10 | frase do coach | 2 | 5,9 a 6,2 s | reta dos boxes (3.697 m, sobrando 13,8 e 15,6 s) |
  | 18/10 | análise | 2 | 7,9 e 8,1 s | reta dos boxes (sobrando 12,9 e 12,2 s) |
  | 13/10 | resumo | 13 | 6,1 a 7,7 s | 11 na reta oposta, 2 na reta dos boxes |
  | 13/10 | frase do coach | 6 | 5,8 a 6,5 s | reta dos boxes (5 em 3.697 m, 1 em 3.953 m) |
  | 13/10 | análise | 1 | 6,8 s | reta dos boxes (sobrando 12,3 s) |

  A janela entre a C05 e a C06 (1.637 a 1.818 m, cerca de 3 s a 200 km/h) não recebeu nenhuma fala: nenhuma cabe nela.

### 2.6 As unidades (pedido 36)

Pedido 51: as palavras que dizem contra quem passaram a "da referência" (a volta do modelo), "do seu recorde" ou "da melhor da sessão". A regra da unidade não mudou: quando a fala não cabe, sai primeiro a segunda causa, depois a primeira, e por último o "da referência", nunca a unidade (`test_todo_numero_falado_tem_a_unidade_em_todos_os_tipos_de_mensagem` e `tests/test_referencia_do_app.py`).

Todo número falado tem a sua unidade (`backend/core/radio/texto.py`):

| o quê | regra | exemplos |
|---|---|---|
| tempo abaixo de 1 s | em décimos | "7 décimos", "1 décimo", "menos de 1 décimo" |
| tempo de 1 s para cima | uma casa, "segundo" no singular abaixo de 2 | "1,2 segundo", "5,4 segundos" |
| tempo da volta | minutos e segundos | "1 minuto e 29,1 segundos", "2 minutos e 8,2 segundos" |
| distância | o inteiro; abaixo de 2 m, uma casa e no singular | "46 metros", "1,8 metro" |
| mínima | a diferença, com a unidade (pedido 45) | "Mínima 26 quilômetros por hora abaixo da IA." |
| velocidade na saída | a diferença, com a unidade (pedido 45) | "saiu 8 quilômetros por hora mais lento" |

- **Contra quem:** a diferença diz a referência ("atrás da IA", "antes da IA", "que a IA"; "do seu recorde" contra a sua melhor volta, desde 12/11). Sem espaço, sai ("Freia 15 metros antes.").
- **A ordem do corte,** quando a fala não cabe no limite do tipo (seção 2.5): **a unidade nunca sai.**
  - na frase do coach: sai o lado da curva, depois o "contra quem" e, por último, a causa;
  - na análise: sai a segunda curva, depois a abertura encurta ("Voltas 16 a 18."), depois a segunda causa, o "contra quem", a abertura inteira e, por último, a primeira causa.
- **O teste:** `test_todo_numero_falado_tem_a_unidade...` (em `backend/tests/test_radio.py`) passa todas as falas de todas as variantes por um leitor que acusa número sem unidade.
- **Quantas mensagens perderam a causa** por causa das unidades, nas três sessões passadas pelo rádio (handoff do pedido 36), entre as que têm causa (a frase do coach com a causa, o resumo com a curva que mais perdeu e a análise):

  | sessão | antes das unidades | com as unidades e o limite de 6,6 s | com o limite de 7,3 s (o atual) |
  |---|---|---|---|
  | 13/10 | 0 de 12 | 2 de 12 | 0 de 12 |
  | 18/10 | 0 de 13 | 2 de 13 | 0 de 13 |
  | 21/10 | 0 de 18 | 6 de 18 | 0 de 18 |

  Todas são frases do coach da C11 com a mínima: "Curva 11, esquerda: 1,3 segundo atrás da IA. Mínima de 64 contra 94 quilômetros por hora." dura de 6,8 a 7,2 s na variante mais curta com a causa, e o limite era 6,6 s: a causa da C11 saía, e a voz dizia só a curva e o tempo. **Com o limite de 7,3 s, nenhuma mensagem perde a causa** nas três sessões, e todas continuam sendo entregues (as frases do coach duram de 6,0 a 7,3 s).

## 3. As janelas de rádio

Uma janela é um trecho da geometria oficial fora das 14 curvas (`backend/core/radio/janelas.py`):

- **a curva:** o trecho em que a pista curva (`ml.track.corners.detect_corners`, como o relatório de evolução);
- **as margens:** 120 m antes de cada curva (a freada) e 30 m depois (a saída);
- **o tamanho mínimo:** 80 m.

Em Interlagos, isso dá três janelas:

| janela | onde |
|---|---|
| 723 a 1.192 m | a reta oposta, depois do S do Senna |
| 1.637 a 1.818 m | entre a C05 e a C06 |
| 3.697 a 104 m | a reta dos boxes, que cruza a linha |

**Com o engenheiro ligado (pedido 52),** o feedback não usa mais estas janelas: usa os blocos de voz da seção 9.4.

Uma frase do miolo (C06 a C14) espera a reta dos boxes. A posição do carro é a projeção na geometria oficial que o coach já faz (`LiveDrivingCoach.posicao_oficial`), sem cálculo novo.

## 4. A voz

- **A escolhida:** **Microsoft Daniel (OneCore, pt-BR), a 1,4x** (`VELOCIDADE_PADRAO` em `core/radio/audio.py`; a 1,25x até o pedido 35). A 1,4x foi um desvio do pedido 35, aprovado pelo Eduardo em 22/10 (seção 2.5).
- **Como é gerada:** pelo `backend/core/radio/voz.ps1`, com o PowerShell do Windows, sem instalar nada.
- **As três vozes pt-BR deste Windows,** testadas no pedido 31 com a mesma frase ("Curva 1, esquerda: 0,74 atrás da IA."), a 1,25x:

| voz | interface | gera em | dura (com a vinheta) |
|---|---|---|---|
| Microsoft Daniel | OneCore (`Windows.Media.SpeechSynthesis`) | 1,5 s | 4,5 s |
| Microsoft Maria | OneCore | 0,8 s | 4,8 s |
| Microsoft Maria Desktop | SAPI 5 (`System.Speech`) | 1,0 s | 4,8 s |

- **Por que a Daniel:**
  - as vozes OneCore são as mais novas do Windows;
  - a Daniel foi a mais curta das três (cabe melhor numa reta);
  - uma voz masculina grave se separa melhor do ronco do motor.
- **Como trocar:** a voz fica em `core/radio/audio.py` (`VOZ_PADRAO`). As três amostras estão no handoff do pedido 31.
- **A vinheta antes da voz:** gerada pelo próprio código, sem som copiado de transmissão. É um estalo curto de ruído e dois bipes descendo (1.400 e 1.050 Hz).
- **O arquivo:** um WAV por mensagem em `<pasta de dados>/data/radio/audio/`, mono, 16 bits, com o silêncio das pontas cortado.

## 5. O app do jogo

- **A versão:** 0.4.1 (`manifest.ini`, `VERSION = 0.4.1`), a que está instalada no jogo desde 24/10. Ela entrou em `develop` no pedido 40; antes, só estava em `etapa/radio-unidades-e-replay` (commit `0092ed38`), e o `instalar.ps1` de `develop` instalava a 0.4.0.
- **Onde fica:** `tools/csp_app/radio_engenheiro/`:
  - `manifest.ini`;
  - `radio_engenheiro.lua`;
  - `pista.json`: a pista simplificada para quando o backend estiver fora do ar, o nome das 14 curvas e onde fica a imagem da pista detalhada no mundo;
  - `pista_detalhada.png`: a pista do mapa aproximado (seção 5.3) e do replay da curva (seção 5.4).

  Os dois arquivos são gerados por `tools/csp_app/gerar_pista.py`, a partir da geometria oficial e do cache da pista. Se o cache mudar, rode de novo.
- **Quatro janelas,** ligadas e desligadas cada uma na barra de apps do jogo:
  - **"Rádio · Sistema de Telemetria e Otimização de Trajetórias":** o cartão e a voz;
  - **"Minimapa · Sistema de Telemetria e Otimização de Trajetórias":** a pista inteira, o carro e o fantasma;
  - **"Mapa aproximado · Sistema de Telemetria e Otimização de Trajetórias":** a vista de perto, que gira com o carro;
  - **"Replay da curva · Sistema de Telemetria e Otimização de Trajetórias"** (pedido 36, versão 0.4.0): a curva de que o rádio fala, com a sua linha e a da referência.
- **O encaixe na janela** (pedido 36, Parte D.1): no teste de 21/10, o minimapa cortava à direita. Fora do jogo, isso não se reproduz; as causas possíveis são a janela passando da borda da tela, o recorte padrão do ImGui e o espaçamento interno da janela. Desde o pedido 36, os mapas e o replay se encaixam na parte visível da janela (a janela menos o que passa da tela, pelo `ui.windowPos` e o tamanho da tela do jogo) e desenham com o recorte da janela inteira. Cada janela escreve uma vez no log do CSP as suas medidas (`[radio_engenheiro] minimapa: janela 300 x 300 em 1600 x 40; tela 1920 x 1080, escala 1,00; cursor ...; visível de 0,0 a 300,300`), para confirmar a causa no jogo. **No teste de 22/10,** o minimapa estava em −9 × 543 numa tela de 2.560 × 1.080: 9 px da janela passavam da borda esquerda, e a área visível começou em 9 px. É a primeira causa (a janela passando da borda da tela), agora com o encaixe cuidando dela.
- **A janela salva fora da tela** (versão 0.4.1, teste de 24/10): o jogo trocou do monitor de 2.560 px para o de 1.920 px, e o mapa aproximado abriu na posição salva (x = 2.188), fora da tela; não era desenhado e o mouse não o alcançava. A cada 2 s, uma janela ligada do app com menos de 40 px dentro da tela volta para dentro (`ac.getAppWindows` e `AppWindowAccessor:move`), com uma linha no log do CSP.
- **O que não faz:** não muda o carro, os controles nem nada do jogo, e não desenha na pista.
- **Onde grava:** só na subpasta `voz` da própria pasta do app (ADR 0021, item 6), que ele limpa dos `.wav` ao abrir.
- **Onde pôr as janelas:** num canto, sem cobrir o centro da tela. A posição é a do modo de mover apps do jogo.
- **A conferência sem o jogo:** `tools/csp_app/conferir_lua.py` confere o léxico, os blocos, a API e os métodos usados contra o `lib.lua` do SDK do CSP instalado (só leitura). Ele também acusa `type(...) == 'function'` numa função da API, o erro que calou o app no teste de 18/10.

### 5.1 O rádio

- **As mensagens:** a cada 0,3 s, pede as novas ao backend (`http://127.0.0.1:8000`). O CSP aceita no máximo dois pedidos de uma vez; o app tem uma fila só e nunca passa de dois.
- **O cartão:**
  - carbono e vermelho, por pelo menos 5 s (12 s na análise);
  - na análise, o resumo em até duas linhas e uma linha por curva, com todos os números.
- **A voz tem três caminhos, um depois do outro** (pedido 35, Parte B):
  1. **pela URL do backend** (`ui.MediaPlayer` aceita URL);
  2. **pelo arquivo** que o backend grava em `data/radio/audio/`: o backend manda o caminho (`audioArquivo`), e os apps do CSP podem ler fora da pasta deles (o `rules.json` do SDK só tira o acesso a arquivos dos scripts de carro e de pista);
  3. **baixando o áudio** com `web.get` e gravando-o em `voz\<id>.wav`, dentro da pasta do app. O anterior é apagado quando o seguinte toca.
- **Como o app decide:**
  - um caminho tocou quando a posição do áudio anda (`player:currentTime()`). Se não tocar em 2,5 s (5 s na primeira mensagem, enquanto o CSP carrega o Media Foundation), o app passa ao seguinte;
  - o caminho que tocou fica em `voz\caminho.txt` e é o primeiro tentado na próxima vez.
- **O log do CSP:** uma linha por mensagem:
  - `[radio_engenheiro] voz: <caminho> tocou`, com os caminhos que falharam antes entre parênteses;
  - ou `[radio_engenheiro] voz: falhou: <caminho>: <motivo>; ...`.
- **O volume:** `VOLUME_DO_RADIO`, no começo do arquivo, de 0 a 1. O som sai pelo áudio do jogo, e o volume geral do Assetto Corsa vale por cima.
- **O que funcionou no jogo** (teste de 21/10): **a URL do backend.** As 30 mensagens da sessão tocaram por ela (`voz: url tocou`), sem nenhuma falha; os outros dois caminhos não foram precisos. O caminho fica guardado em `voz\caminho.txt`.
- **Com o backend fora do ar:** um ponto apagado e "rádio sem backend" no rodapé da janela, e o aviso uma vez no log do CSP.
- **Se a API do CSP não tiver o que o app usa:** avisa uma vez e fica calado. Se faltar só o que o minimapa ou o terceiro caminho da voz usam, só eles ficam de fora.

### 5.2 O minimapa

Pedido 51 (app do jogo 0.6.0): o fantasma é a volta do modelo, com o rótulo "Referência"; a diferença diz "para a referência" (ou "para o seu recorde"). Prévia: `docs/handoff/2026-11-15_51_volta-de-referencia-do-modelo_minimapa_boxes.png`.

- **A pista tratada:**
  - **o que é:** o contorno do asfalto tratado do cache da pista (`asphaltSurface.loops`), a mesma camada que o mapa do app e o mapa aproximado desenham. Só entram os laços com pelo menos 1.000 m² (o contorno de fora, o buraco do miolo, as áreas de escape e dos boxes), e cada laço é simplificado pelo Douglas-Peucker com 2 m de tolerância: em Interlagos, 12 contornos e 363 pontos. As camadas do cache estão em (x, −z) e viram (x, z), a posição do carro (`core/radio/minimapa.py`, `contorno_do_asfalto`);
  - **até o fechamento do pedido 35,** eram as duas bordas da geometria oficial (o centro mais e menos a largura do corredor). Elas só ficam quando o backend não tem o cache da pista, e a rota diz isso em `pista.origem`;
  - **como é desenhada:** o contorno, sem preencher o asfalto (o desenho do CSP não preenche polígonos côncavos). Uma vez, num `ui.ExtraCanvas`, refeito só quando o minimapa muda ou a janela muda de tamanho. A cada quadro, o app só desenha essa imagem;
  - **a orientação:** a mesma do mapa do app (`base(x, z) = (z, −x)`, `frontend/src/volta/projecao.ts`);
  - **as marcas:** a linha do s = 0 (da geometria oficial, só como marca) e as curvas da última análise, com um círculo e o nome (C01...);
  - **a freada da IA** (pedido 36): só a da próxima curva, uma marca curta atravessando a pista, na cor do fantasma. O ponto é o do relatório de evolução (`ml.comparison.evolution.braking_point`: o freio da referência passa de 0,15, do ápice anterior ao ápice), e a marca vai da borda esquerda à direita da geometria oficial nesse ponto (`core/radio/minimapa.py`, `freadas_da_referencia`). Em Interlagos, a IA freia em 8 das 14 curvas (C01, C02, C04, C06, C07, C08, C10 e C12), as mesmas do relatório de evolução. Uma curva em que a referência não freia fica sem marca.
- **O carro:** a posição vem do próprio jogo, a cada quadro (`ac.getCar(0).position`), sem pedir nada ao backend. A posição do jogo e a da geometria oficial estão no mesmo sistema de coordenadas: é a mesma que o coach projeta.
- **O fantasma da referência escolhida na Coleta:**
  - a volta é baixada do backend uma vez, quando o app abre ou quando a referência ou a análise mudam (a `minimapaVersao` das mensagens). Ela vem em todos os 2.167 pontos da grade do store (2 m), com a posição, o tempo e o pedal;
  - **o alinhamento dos relógios:** o cronômetro do jogo zera na linha do jogo, 1,463 m depois do s = 0 (pedido 33; o backend usa a medida do store, 1,495 m, pedido 34). O tempo da referência conta desde o s = 0. O backend manda o tempo da referência na linha do jogo (`tempoNaLinhaDoJogoS`, 0,020 s na volta da IA), e o app soma: **tempo da referência = cronômetro do jogo + tempoNaLinhaDoJogoS**. O fantasma fica no ponto da referência com esse tempo;
  - aparece depois da primeira passagem pela linha (o cronômetro da volta de saída dos boxes não serve).
- **A diferença ao vivo, em segundos e com sinal:**
  - **calculada no app:** o tempo do carro (o mesmo alinhamento) menos o da referência no ponto dela mais perto do carro, projetado no segmento. É a conta da tela Volta;
  - **por que no app:** a posição do carro é a do jogo, a cada quadro, e o app já tem a referência inteira. Pelo backend, a diferença chegaria a cada pedido de 0,3 s, ocuparia um dos dois pedidos que o CSP permite e pararia com o backend fora do ar;
  - **a conferência fora do jogo:** a mesma conta, portada para Python, nas sessões de 13/10 e 18/10, contra a conta da grade (o s do carro pela linha central e o tempo da referência nesse s):
    - a diferença do app ficou a 0,010 s da grade na mediana (p95 de 0,04 s em 18/10 e de 0,06 s em 13/10);
    - o fantasma ficou a 0,5 m, ao longo da pista, de onde a grade o põe (p95 de 1,0 m);
    - os poucos pontos acima de 0,5 s (0,1% em 13/10 e 0,9% em 18/10) foram com o carro a mais de 20 m da linha central, fora da pista;
    - os números são os mesmos com a referência em 362 pontos (a primeira versão) e em 2.167.
- **As cores:** as da tela Volta (`frontend/src/theme/tokens.css`):
  - o carro, "você": branco com o anel vermelho;
  - o fantasma: o miolo escuro com o anel claro;
  - a diferença em laranja quando perde e em azul quando ganha.
- **Com o backend fora do ar:**
  - a pista vem da `pista.json` da pasta do app;
  - o carro continua;
  - sem a volta de referência, o texto de cima diz, discreto, "sem fantasma: backend fora do ar". O texto quebra a linha e cabe na largura da janela;
  - se o backend cair depois de o app ter baixado a referência, o fantasma continua (os dados estão no app) e o canto de baixo diz "sem backend".
- **O custo no jogo:**
  - a cada 10 s, o app escreve no log do CSP o FPS do jogo (`ac.getSim().fps`, lido a cada 1 s): a média, a mínima e a máxima, e se cada mapa estava ligado ou desligado. O formato da linha: `[radio_engenheiro] fps: média <n> (mín <n>, máx <n>) em 10 s; minimapa ligado; mapa aproximado desligado` (ou `ligado e desligado`, quando mudou no meio). Com o jogo pausado ou num replay, a leitura não conta;
  - **o custo medido no jogo** (21/10, 285 janelas de 10 s): com os dois mapas desligados, 140,9 FPS de média; com os dois ligados, 136,9 (a tela Ao vivo aberta no app). Com a tela Sessões, 138,9 e 136,0. **Os dois mapas juntos custam de 3 a 4 FPS, cerca de 3%.** No teste, os dois foram desligados juntos, então o custo de cada um não aparece separado;
  - **a tela do app não muda o FPS do jogo:** 137,0 de média com a tela Ao vivo aberta e 136,1 com a tela Sessões;
  - fora do jogo: a rota monta o minimapa em cerca de 20 ms, uma vez, e manda 64 KB. A cada quadro, o app desenha a imagem da pista, dois círculos e o texto, e procura o ponto mais perto em cerca de 34 segmentos da referência.

### 5.3 O mapa aproximado

Pedido 51 (app do jogo 0.6.0): a marca "freada da IA" virou "freada da referência", e o rótulo do fantasma, "Referência". Prévia na freada da C04: `docs/handoff/2026-11-15_51_volta-de-referencia-do-modelo_aproximado_c04.png`.

Pedido depois do primeiro teste no jogo (21/10): a vista de perto da tela Volta ("fantasma por curva"), dentro do jogo, ao lado do minimapa.

- **A câmera:**
  - segue o carro, um pouco abaixo do meio da janela, para mostrar mais da pista à frente;
  - gira com a pista, como a tela Volta. A direção é a da volta de referência perto do carro, mais estável que a do carro numa escorregada; sem ela, é a do carro. O giro acompanha em cerca de 0,15 s;
  - abre com 120 m no lado menor da janela. **A roda do mouse,** com o ponteiro sobre a janela, aproxima até 50 m e afasta até 400 m.
- **A pista detalhada:**
  - as camadas do cache que o mapa do app desenha (`drawTrackSurface`): o asfalto, a pintura classificada (o limite em branco, os boxes em amarelo, as vias de serviço em cinza) e as zebras (a base escura com as faixas brancas), com as cores e as larguras do app;
  - desenhada uma vez numa imagem, `pista_detalhada.png` (2.788 × 4.118 px, 3 px por metro, 0,56 MB), pelo `gerar_pista.py`;
  - a cada quadro, o app desenha essa imagem girada (`ui.drawImageQuad`): cada canto da janela volta para o mundo e daí para a imagem, que está nas coordenadas do mapa (x, −z), as mesmas da posição do carro;
  - sem a imagem, ou enquanto ela carrega, o app desenha só o contorno do asfalto, como no minimapa.
- **Por cima da pista:**
  - **o seu traçado** desde a linha, pintado pelo pedal: o freio em vermelho, o acelerador cheio em verde e o parcial em amarelo. O app lê a posição e os pedais do jogo 20 vezes por segundo e guarda um ponto a cada 1,5 m;
  - **o traçado do fantasma,** da linha até onde ele está, mais apagado, com o pedal da volta de referência;
  - **o nome das 14 curvas,** na mesma posição da tela Volta (do lado de fora, a largura da pista mais 9 m do ápice);
  - **o fantasma,** com "IA" ou "Sua melhor". Fora da janela, ele vira uma seta na borda, apontando para onde está;
  - **o carro,** "Você · V<n>", com o número da volta do jogo;
  - **a diferença,** a mesma do minimapa, numa faixa escura no alto;
  - **a freada da IA** (pedido 36): em todas as curvas que aparecem na janela, uma linha atravessando o asfalto, um pouco além das bordas, com o rótulo "freada da IA" ("freada do seu recorde", contra a sua melhor volta, desde 12/11). O ponto é o mesmo do minimapa. O seu traçado mostra onde você freou: o vermelho começa ali.
- **A conferência fora do jogo:** uma prévia em HTML repete as contas do app (a câmera, a imagem girada, os traçados e as marcas), com a referência da IA e instantes reais da sessão de 18/10:
  - **na saída da reta dos boxes,** a pintura amarela dos boxes fica à esquerda, como na tela Volta;
  - **na freada da C04,** o carro e os dois traçados ficam dentro do asfalto, e a curva vira para a esquerda.
- **O custo:** uma imagem e algumas centenas de pontos por quadro. O FPS entra no mesmo registro do minimapa. O custo medido está na seção 5.2: os dois mapas juntos, de 3 a 4 FPS.

### 5.4 O replay da curva (pedido 36)

O engenheiro mostra o que diz: quando o rádio fala de uma curva, a janela mostra essa curva vista de cima, com a sua passagem e a da referência lado a lado. O mesmo replay aparece na tela Ao vivo, sob o cartão.

- **O que mostra:**
  - a curva sobre a pista tratada (no jogo, a `pista_detalhada.png`; na tela Ao vivo, as camadas do cache que o mapa do app desenha), com a entrada para cima;
  - **as duas linhas:** "você" em vermelho e "IA (referência)" (ou "Sua melhor") em claro, da entrada à saída;
  - **os dois carros,** cada um andando no seu próprio tempo a partir da mesma entrada: a diferença aparece sozinha, no quanto a referência abre;
  - **as duas freadas,** um traço em cada linha, com a distância ("você freia 34 m antes da IA");
  - **as duas mínimas,** no ponto de cada uma, em km/h;
  - **o traçado:** uma seta, no ponto da mínima da referência, da linha da referência à sua, com a distância e o lado ("você passa 7,9 m mais à direita");
  - **no alto:** a curva, o lado, a volta e o tempo perdido na curva ("C01, esquerda · volta 17 · perde 1,21 s nesta curva");
  - os rótulos não se cobrem, não cobrem os carros e as marcas e não saem da janela: cada um procura um lugar livre em volta do seu ponto e, se precisar ir mais longe, ganha um fio até ele.
- **De onde vem cada dado** (`backend/core/radio/replay.py`), só com o que o rádio já tem, sem física nova:

  | dado | de onde vem |
  |---|---|
  | a sua volta | na frase do coach, a volta em que a frase saiu (a volta ao vivo, ou a que acabou de fechar, se a entrega já passou da linha; só com o relógio medido em pelo menos 90% da curva). A volta de saída dos boxes não tem o relógio (ele começa na linha), e a frase dela fica sem replay. Na análise, das 3 voltas analisadas, a de perda na curva mais perto da mediana |
  | a referência | a volta do store v2 escolhida na Coleta, a mesma do rádio |
  | as linhas | a geometria oficial (o centro mais a normal vezes a posição lateral), o traçado da tela Volta, de 50 m antes da primeira freada (ou do começo da curva) até 60 m depois do fim da curva |
  | o tempo de cada carro | o relógio da grade, zerado na mesma entrada |
  | as freadas | o primeiro ponto com o freio acima de 0,15, do ápice anterior ao ápice (o relatório de evolução) |
  | as mínimas | a menor velocidade dentro da curva (o relatório de evolução) |
  | o traçado | a posição lateral no ponto da mínima da referência, a mesma medida da análise (ADR 0003) |
  | o tempo perdido | o trecho do relatório de evolução, a mesma perda da análise |

- **Quando aparece, no jogo:**
  - **na reta:** junto com a fala de uma análise ou de uma frase do coach com causa. Toca cada curva citada, uma depois da outra, e some quando a janela de rádio acaba (o `restaS` que o backend manda na mensagem: o que resta da janela, pela velocidade do carro, na entrega). Como a fala, nunca aparece dentro das 14 curvas;
  - **nos boxes ou com o jogo pausado:** a última análise, em repetição, com a janela 1,6 vez maior, até você sair. A janela volta ao tamanho de antes na saída;
  - o resumo na linha e a frase do coach sem causa não têm replay.
- **Na tela Ao vivo:** sob o cartão da análise e da frase do coach com causa, a mesma animação, uma vez, e o botão "Repetir o replay".
- **A rota:** `GET /api/radio/replay/<id>`, uma vez por mensagem. A mensagem diz se tem replay (`replay.url` e as curvas). Uma análise com 2 curvas ocupa cerca de 20 KB; uma frase do coach, cerca de 8 KB.
- **A medida da frase do coach e a do replay não eram a mesma** (achado da conferência ponta a ponta de 22/10; resolvido pelo pedido 43, na seção 5.4.1). A voz e o cartão da frase do coach dizem o que o coach mediu no microssetor (o `evidence`: a freada e as mínimas daquele trecho de cerca de 70 m); o replay mede a curva inteira, pela regra do relatório de evolução. Na C12 da volta 2 de 21/10, a voz diz "Freia 16 metros antes da IA." e o cartão "mínima da IA 145 km/h, a sua 101 km/h", e o replay mostra "você freia 56 m antes da IA" e as mínimas de 90 e 98 km/h. Na análise das voltas, a fala e o replay usam a mesma medida.
- **A conferência ponta a ponta** (22/10): o backend do repositório numa porta de teste, com as pastas isoladas, tocou a sessão de 21/10 pelo caminho do jogo, e a tela Ao vivo, apontada para ele, mostrou o replay da frase da C12 da volta 2 sob o cartão, com o botão de repetir (capturas no handoff do pedido 36).
- **A conferência fora do jogo:** uma prévia em HTML repete as contas da janela (a câmera, a imagem girada, as linhas, as marcas e o encaixe dos rótulos) com 3 curvas reais da sessão de 21/10: a C01 e a C10 da segunda análise e a C12 da primeira. Na C01 da segunda análise, os 7,9 m do traçado batem: a distância entre os dois pontos da seta é 7,941 m, e cada ponto está sobre a sua linha.
- **O custo:**
  - **no backend:** montar o replay leva cerca de 1 ms numa frase do coach e 3 ms numa análise com 2 curvas (sessão de 21/10, 9 replays), uma vez, na entrega;
  - **no jogo:** a cada quadro, uma imagem, duas linhas de 120 a 200 pontos, as marcas e os rótulos, e só enquanto o replay está na tela. O FPS entra no mesmo registro dos mapas (`replay ligado` ou `desligado`). **No teste de 22/10,** com as 4 janelas ligadas, 119,4 FPS de média (21 blocos de 10 s, de 112 a 127), numa tela de 2.560 × 1.080. Só houve um bloco com tudo desligado (137,3, no começo), e o replay não chegou a aparecer, porque a IA dirigiu a sessão e o rádio ficou calado; o custo de cada janela ainda não está medido.

#### 5.4.1 Os números da voz e os 4 visuais (pedido 43)

**A regra dos números da voz** (decisão do Eduardo de 29/10): no replay de uma frase do coach, todo número escrito é o da voz, com a unidade e o arredondamento do cartão. As linhas e os carros continuam os da curva inteira.

| rótulo | na frase do coach | na análise (decisão do Eduardo de 01/11) |
|---|---|---|
| a freada | "você freia 16 m antes da IA": o `brakeDeltaM` do coach, arredondado como no cartão; as duas marcas nos inícios de frenagem que o coach guardou (`yourBrakeOnsetM`, `referenceBrakeOnsetM`) | "você freia 42 m antes da IA": a mediana do cartão; a marca da referência na freada dela, e a sua a essa distância |
| as mínimas | "mínima 101 km/h" e "mínima 145 km/h": os números do cartão; as marcas no ponto mais lento de cada grade dentro do microssetor da fala (a mesma regra do coach: a menor velocidade do microssetor) | as medianas do cartão; as marcas nos pontos da volta mostrada |
| o traçado | **não aparece:** o coach não mede o lado (decisão do Eduardo: sem a seta) | a mediana do cartão; a seta mede o rótulo, no ponto da mínima da referência |
| o alto | "C12, esquerda · volta 2 · perde 0,64 s no trecho da fala": o tempo do cartão | "perde 0,81 s nesta curva": a perda mediana do cartão |
| o trecho da fala | o microssetor que a voz mediu, uma faixa clara na pista e nos visuais, com o rótulo "trecho da fala" | — |

- **Sem a freada na voz** (a frase só com a mínima), o replay da frase não tem as marcas de freada.
- **A janela cresce** para conter o microssetor da fala e as freadas do coach. O microssetor 39, que o coach chama de "Curva 11", fica quase todo na saída da C10 e começa 55 m antes da janela da C11. O relógio da volta tem de ter sido medido em 90% da janela crescida; sem isso, a frase fica sem replay (em 21/10, a frase da C11 da volta 15, cuja grade só tinha pontos a partir de 38 m dentro do trecho).
- **A conferência fora do tempo real** (as sessões de 13/10, 18/10 e 21/10, com a voz de verdade): antes, os 15 replays de frases do coach tinham algum rótulo com um número que não estava no cartão nem na voz. Depois, nenhum dos 14 (a frase da C11 da volta 15 de 21/10 ficou sem replay). Nas análises, de 5 em 5 para 0 em 5.
- **Na análise, as linhas, os carros e a faixa do pedal continuam os da volta mais perto da mediana;** os rótulos e as marcas de freada mostram as medianas. Por isso a marca da sua freada pode não coincidir com o ponto em que aquela volta freou, e a ponta da seta do traçado pode ficar fora da sua linha. Nas 10 curvas das 3 sessões, a janela da animação não mudou.

**Os 4 visuais.** Sob a animação, no jogo e no cartão da tela Ao vivo, de cima para baixo:

1. **a faixa do pedal** (C.3): duas faixas pela distância, "você" e "IA", com o freio, o acelerador parcial e o acelerador cheio nas cores do traçado pintado pelo pedal (freio a partir de 0,15; acelerador cheio a partir de 0,9: as do mapa aproximado e da tela Volta);
2. **a diferença acumulada** (C.2): o seu tempo menos o da referência; sobe quando você perde (área laranja) e desce quando você ganha (azul), com as separações na freada (a primeira das duas), na mínima (a da referência) e na saída (o fim da curva). **Na análise, cobre o trecho inteiro da curva:** começa em zero na entrada do trecho e termina exatamente no "perde X s". O eixo dela é o do trecho, e não o da animação; o cursor some quando o carro está fora do trecho. Na frase do coach, vai da entrada à saída do replay;
3. **a velocidade** (C.1): as duas velocidades pela distância, com as freadas (traço) e as mínimas (ponto).

- **O cursor:** uma linha de cada cor, em cada visual, onde cada carro está, no mesmo tempo da animação.
- **Os números:** os visuais não escrevem número; os eixos dizem a unidade ("velocidade (km/h) pela distância (m)", "diferença acumulada (s)"). Na frase do coach, o único número continua sendo o da voz.
- **De onde vem cada dado:** da mesma rota do replay, uma vez por mensagem. A velocidade de cada ponto (`velocidades`), o passo da grade (`passoM`, a distância é o índice vezes o passo), a distância de cada marca desde a entrada (`dM`), as separações (`secoes`) e o trecho da fala (`voz`). O tempo e o pedal já vinham nas linhas. Nada de física nova.
- **Quando a janela é pequena:** o replay fica com pelo menos 150 px; os visuais entram enquanto couberem, na ordem pedal, diferença e velocidade (a velocidade sai primeiro). Na janela de 420 × 300 e na de 300 × 300, entram o pedal e a diferença; com 314 px ou mais de altura, entram os três. Nos boxes, a grade ocupa até 185 px (8 voltas e 2 de fora) da janela 1,6 vez maior: numa janela de 420 × 300, com 8 voltas, a velocidade também fica de fora; numa de 420 × 480 ou maior, os três entram.
- **Com o backend do 0.5.0** (sem os campos novos), a janela e a tela mostram o replay como antes, sem os visuais e sem erro.

**A diferença acumulada contra a voz:**

- **na frase do coach,** a subida dentro do trecho da fala ficou a até 0,05 s do tempo da voz em 12 das 14 frases (o arredondamento da voz, em décimos). As duas outras são da C11 (−0,06 s). O coach mede nos quadros, com a passagem interpolada entre dois quadros e a referência do modelo; o replay usa a grade da volta ao vivo e a volta do store;
- **na análise, o fim da linha é o "perde X s nesta curva":** nas 10 curvas das 5 análises, a diferença é 0,000 s. Antes da decisão de 01/11, a linha cobria a janela do replay, e a diferença ia de −0,31 a +0,35 s, porque o trecho da curva não coincide com a janela: o da C01 começa 300 m antes da entrada do replay, e o da C14 termina 386 m depois da saída.

**A grade da sessão** (C.4, `GET /api/radio/grade`):

- **o que mostra:** as voltas válidas da sessão nas linhas e as 14 curvas nas colunas. Cada célula tem a perda na curva contra a referência, em segundos, com a cor (laranja quando você perde, azul quando ganha, mais forte até 1 s). É a mesma perda da análise: a célula da curva citada, na volta citada, tem o número que a análise usou;
- **as curvas citadas** ficam com o contorno vermelho, na volta citada: a frase do coach na volta dela; a análise na volta das 3 mais perto da mediana (a do replay). A frase citada numa volta que ficou de fora não tem célula para marcar e aparece na lista das voltas de fora: nas 3 sessões, só 1 das 18 frases do coach caiu numa volta da grade;
- **as voltas de fora,** com o motivo e as curvas citadas nelas ("volta 12: incompleta (1:43,199); citada: C11"): a IA no volante, a volta incompleta (nem todos os microssetores medidos), a rodada ou saída de pista (uma curva com mais de 5 s), a volta sem as medidas e a que o rádio não viu fechar na linha (achada pelo buraco na numeração das voltas);
- **onde:** na tela Ao vivo, sob os cartões do rádio, lida a cada 5 s; no jogo, só nos boxes ou com o jogo pausado, depois de uma análise entregue e com a janela do replay ligada, embaixo da janela grande do replay, com as últimas 8 voltas válidas e as 2 últimas de fora. **No jogo, ela não foi confirmada:** no teste de 01/11, a ida aos boxes caiu com a janela desligada. O backend do 0.5.0 não tem a rota: a janela fica sem a grade e registra isso uma vez no log do CSP.

**A conferência ponta a ponta** (01/11): o backend do repositório na porta 8011, com as pastas isoladas, tocou 21/10 desde a volta 1, e a tela Ao vivo, numa aba "[teste]", mostrou o replay da frase da C12 da volta 2 e o da primeira análise, com os visuais, e a grade com as curvas citadas. A análise e a grade foram repetidas com as decisões de 01/11, desde a volta 8, em velocidade 3 (capturas no handoff do pedido 43).

**O custo:**

- **a rota:** uma frase do coach passou de 6,7 a 8,2 KB para 8,3 a 11,4 KB; uma análise com 2 curvas, de 15,7 a 18,3 KB para 22,3 a 25,4 KB (as 3 sessões). Longe dos 60 KB;
- **montar o replay no backend:** a mediana foi de 3,4 para 4,3 ms numa frase do coach e de 3,9 para 7,4 ms numa análise, uma vez, na entrega;
- **no jogo:** a cada quadro, enquanto o replay está na tela, mais 3 linhas de 120 a 200 pontos, os trechos do pedal e as áreas da diferença. **No teste de 01/11** (CSP 0.3.1, 2.560 × 1.080), com as 4 janelas ligadas, 98,3 FPS de média (153 blocos de 10 s, de 55,1 a 107,2); com o replay desligado, 108,4 (48 blocos); com tudo desligado, 126,9 (2 blocos). Nos 5 blocos com o replay na tela, 99,3, contra cerca de 101,5 nos vizinhos. O custo de ter a janela aberta não saiu limpo, porque o FPS varia muito ao longo da sessão.

#### 5.4.2 O replay de perto, os boxes e o botão (pedido 45)

**A câmera** (`cameraDaCurva` no app do jogo e `cameraDePerto` na tela Ao vivo, a mesma conta):

- **acompanha os carros:** o centro fica entre "você" e a referência, com 80 m no lado menor da área. Com 80 m, um carro de 4,5 m fica com cerca de 15 px numa janela de 300 px. A orientação continua a de antes (a entrada para cima), fixa durante a curva;
- **o começo:** a curva inteira por 1 s, parada na entrada, e 0,8 s de aproximação;
- **os dois carros sempre na tela:** se eles se afastam mais que a janela, a câmera se afasta o necessário, no máximo até a curva inteira, onde os dois sempre cabem;
- **o trecho da causa ou da fala** fica marcado na pista e passa na metade da velocidade, quando o tempo deixar. Na reta, o replay continua acabando com a janela de rádio (`restaS`); se a curva não couber, ele começa um pouco antes do trecho;
- **a roda do mouse** muda o zoom, de 50 a 400 m, como no mapa aproximado. Sobre a lista, ela rola a lista;
- **os rótulos** continuam sem se sobrepor. A marca fora da tela não ganha rótulo: os números da voz ficam no alto (`textoDaVoz`).

**Os boxes** (nos boxes ou com o jogo pausado):

- **a janela abre sozinha,** mesmo desligada, cresce 2 vezes e volta como estava na saída. Quem vigia é um `setInterval`: uma janela desligada não é chamada;
- **a lista:** todas as voltas da sessão, com o número, o tempo (M:SS,mmm), a diferença para a melhor e o estado, com o motivo: válida, com rodada, da IA ou incompleta. A lista rola;
- **a grade é o caminho para o replay:** um clique numa célula toca a curva; um clique na volta toca a volta inteira, com a célula da curva acesa, e um clique numa curva pula para ela. As voltas com rodada também tocam, com o aviso "fora da análise: rodada". As da IA ficam fora;
- **a volta que não começou na linha** (a saída dos boxes, o carro movido) entra na lista e toca, com o tempo corrido do cronômetro do jogo. Ela não tem resumo, fica fora da análise e não mostra a diferença para a melhor, porque esse tempo inclui as paradas. Com o carro movido no meio da volta, fica o pedaço que mediu mais pontos;
- **sem volta fechada,** a janela diz "nenhuma volta fechada nesta sessão".

**O botão "Abrir no app":** o app do jogo só faz o pedido ao backend local (`POST /api/radio/abrir-no-app`), e o backend avisa o app do Windows pelo WebSocket que já existe (`abrir_replay`). Nada de protocolo registrado, pacote novo ou arquivo na pasta do jogo. O app abre a tela Ao vivo com o replay grande, com os 4 visuais e, se a volta já estiver no store, o caminho para a tela Volta. Sem nenhuma janela do app ligada, o botão diz "o app do Windows está fechado". A janela pede para vir para a frente; o Windows pode só piscar a barra de tarefas.

**O minimapa** mostra também a diferença ao vivo para a melhor volta da sessão, quando ela existe (`GET /api/radio/melhor`).

**O app do jogo 0.5.0 com o backend do 0.5.0 e do 0.6.0:** sem `/api/radio/voltas` (404), a janela fica como antes, com a última análise e a grade; sem `melhorVolta`, o minimapa fica com a diferença de sempre.

### 5.5 Instalar, ligar e remover

O Eduardo roda os scripts; o Claude Code não grava na pasta do jogo (ADR 0020).

1. **Instalar,** com o jogo fechado:
   ```
   powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1
   ```
   O script:
   - pede a pasta do jogo, com `D:\SteamLibrary\steamapps\common\assettocorsa` como sugestão;
   - confere que ela tem o `acs.exe` e o `extension\installed.log` do CSP;
   - mostra o que vai copiar e pede confirmação;
   - apaga e copia de novo só `apps\lua\radio_engenheiro\` (a subpasta `voz` vai junto).

   O `-ExecutionPolicy Bypass` vale só para esse comando e não muda a configuração do Windows.
2. **Ligar:**
   - abra o app do repositório (o backend com o rádio) antes do jogo;
   - no jogo, abra a barra de apps, no lado direito da tela, e ligue as janelas "Rádio", "Minimapa", "Mapa aproximado" e "Replay da curva".
3. **Conferir:** na tela Sistema, "Mandar mensagem de teste". O cartão aparece no jogo e a voz toca. O log do CSP diz por qual caminho.
4. **Remover:**
   ```
   powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\remover.ps1
   ```
   Apaga só `apps\lua\radio_engenheiro\`, depois de conferir que a pasta é mesmo a do rádio.

## 6. O registro e a avaliação do Modelo 2

- **Onde fica:** cada mensagem entregue vai para `<pasta de dados>/data/radio/<sessão>.jsonl`, fora da pasta de gravações (e fora do git).
- **O que tem cada linha:**
  - o id, a hora e a volta;
  - o `s` e a velocidade do carro na entrega, e a janela;
  - o `s` da geometria oficial do que foi medido (o fim do microssetor), o microssetor (a partir de 1) e a curva;
  - o texto, a fala, quanto ela dura e a origem (`coach`, `resumo`, `analise` ou `teste`);
  - na frase do coach, a causa dita;
  - o que restava da janela na entrega (`restaS`) e, quando há, o replay (o caminho e as curvas; pedido 36);
  - no resumo, o tempo da volta e a curva que mais perdeu;
  - **na análise:**
    - as voltas analisadas;
    - as curvas, com a perda em cada uma das 3 voltas;
    - as diferenças ditas;
    - a referência (o tipo e a volta).
- **Nenhum leitor do ML confunde essa pasta com uma sessão:** as varreduras do inventário e do store procuram `player.jsonl` dentro das pastas de gravação (`data/recordings`), e `data/radio` não tem nenhum.
- **Como medir se a curva citada melhorou** (ADR 0020, decisão 6; ADR 0021, item 7):
  - para cada análise, pegue as curvas citadas e a perda delas nas 3 voltas analisadas;
  - no store v2, meça a perda da mesma curva, contra a mesma referência, nas 3 voltas válidas seguintes da sessão, com as medidas do relatório de evolução (os mesmos trechos);
  - compare as duas medianas, e compare com as curvas não citadas, para separar o efeito do rádio da melhora geral.
- **O registro basta, com uma ressalva:** o número da volta é o do contador do jogo, e o store numera as voltas pela ordem no arquivo. Para achar a volta no store, cruze pelo tempo da volta, que o resumo de cada volta traz no mesmo registro. Numa gravação antiga (13/10), o contador do jogo se repetiu numa passagem pela linha, e dois resumos saíram como "Volta 10".

## 7. As rotas

| rota | o que faz |
|---|---|
| `GET /api/radio/mensagens?desde=<id>&instancia=<inst>` | as mensagens entregues depois do id e a `minimapaVersao`; outra instância (o backend reiniciou) devolve todas |
| `GET /api/radio/audio/{id}` | o WAV da mensagem |
| `POST /api/radio/teste` | a mensagem de teste, entregue na hora (só pela tela Sistema) |
| `GET /api/radio/estado` | as janelas, a voz, o que está esperando e as voltas válidas da sessão |
| `GET /api/radio/minimapa` | a pista simplificada, a volta de referência com o tempo e o pedal, o alinhamento da linha do jogo, o nome das 14 curvas e as curvas da última análise (pedido 35); desde o pedido 36, a freada da referência em cada curva (`referencia.freadas`) |
| `GET /api/radio/replay/{id}` | os dados do replay da curva de uma mensagem entregue (pedido 36); 404 sem replay. Desde o pedido 43, os dados dos visuais e, na frase do coach, os números da voz e o trecho da fala |
| `GET /api/radio/grade` | a grade da sessão (pedido 43): a perda por curva das voltas válidas, as voltas de fora com o motivo e as curvas citadas |
| `GET /api/radio/voltas` | todas as voltas da sessão (pedido 45): o tempo, a diferença para a melhor, o estado com o motivo, a perda por curva e se tem replay |
| `GET /api/radio/replay-da-volta/{volta}?curva=C01` | o replay de qualquer volta ou curva da sessão, no formato de `/replay/{id}` (pedido 45); sem `curva`, a volta inteira; 404 sem os pontos da volta |
| `GET /api/radio/melhor` | a melhor volta da sessão, em pontos, para a diferença no minimapa (pedido 45) |
| `GET /api/radio/engenheiro` | a lista do engenheiro (pedido 52): a frase, o `s_fala`, o ponto da ação, a voz ou só a janela, a conferência, a acurácia e a volta lenta |
| `POST /api/radio/abrir-no-app` | o pedido do botão da janela do jogo (pedido 45): avisa o app do Windows pelo WebSocket; diz se ele está fechado |
| `GET /api/store/numeros` | o número do jogo de cada volta do store, para a tela Volta usar o mesmo número do rádio (pedido 45) |
| `GET /api/live/volta` | a volta em andamento inteira, na grade oficial |
| `GET /api/live/volta/novos?versao=<v>&desde=<seq>` | só os pontos novos e a posição do carro (pedido 35); a volta inteira só numa volta nova |
| `POST /api/teste/reproduzir`, `POST /api/teste/parar`, `GET /api/teste/estado` | só nos testes (`AT_TESTE_REPRODUTOR=1`): toca uma gravação pelo caminho do jogo, para medir a tela Ao vivo sem o jogo |

## 8. A pesquisa do que o rádio diz (pedido 45)

Como engenheiros e coaches falam com o piloto: curto e direto, na reta, um número e um alvo, uma correção por vez. "0,8 s mais lento no setor 2" não diz o que fazer; "freando cedo demais na curva 5" diz. A decisão e as fontes estão no ADR 0027:

- Autosport, "The secrets of in-race radio chat": https://www.autosport.com/f1/news/the-secrets-of-in-race-radio-chat-5102490/5102490/
- Formula1.com, "FIA clarifies radio transmission restrictions" (2014): https://www.formula1.com/en/latest/article/fia-clarifies-radio-transmission-restrictions.4uSbLsruNnnmXXDqUjh7yV
- RACER, 18/03/2016: https://racer.com/2016/03/18/f1-radio-coaching-intolerable-whiting/
- Coach Dave Academy, "How to use Auto Insights (AI coaching) in Delta": https://coachdaveacademy.com/documentation/how-to-use-auto-insights-ai-coaching-in-delta/
- Trophi.ai, "Mansell": https://www.trophi.ai/sim-racing-features/mansell

## 9. O engenheiro que acompanha a volta (pedido 52, ADR 0033)

O engenheiro diz o que fazer **antes da curva**, por um marco que se vê na pista: a voz diz "Freie 10 metros depois da placa de 100.", e o cartão e a janela escrevem "Curva 1: freie 10 metros depois da placa de 100". O Modelo 1 diz onde e quanto (a volta do modelo, ADR 0032); o rádio do 45 diz por quê; o engenheiro diz o que fazer. Ele fica ligado por padrão; `AT_ENGENHEIRO=desligado` volta ao rádio do pedido 51.

### 9.1 A lista da volta

- **Na linha,** numa volta que conta (completa, com as medidas, sem rodada, sem a IA), os 15 trechos do ADR 0030 são comparados com a referência de cada trecho: a volta do modelo, ou a melhor passagem do piloto (a "Sua melhor volta" e as voltas da sessão) onde ela for mais rápida.
- **Entra** todo trecho com perda acima do ruído do trecho: o desvio dos tempos daquele trecho nas 7 voltas do bloco 4 do pedido 50 (de 4,4 ms na C13 a 36,2 ms na C11; `data/reference_models/vhe_interlagos.ruido_por_trecho.json`). É o ruído da IA, que é muito constante: na prática, quase todo trecho com perda entra.
- **A causa** é a do 45 (a parte da perda que mais perdeu): freada cedo ou tarde → "freie"; mínima baixa ou traçado → "vire"; na saída, o acelerador cheio 10 m ou mais depois → "acelere". "Freada leve" e "marcha acima" ficaram para uma versão futura (ADR 0033, contexto, item 4, e a decisão de 16/11, item 6; o backlog). Um trecho sem causa acima do corte fica na lista só com a perda.
- **"Sem tirar o pé"** (decisão de 16/11, item 3): num trecho com curva em que a referência do trecho não freia nem alivia (o acelerador em 0,90 ou mais do começo ao fim do trecho), a frase de qualquer causa é "sem tirar o pé", sem marco e sem metros, só na janela, até o início da curva, sem a marca no asfalto. É aplicada se o acelerador da volta ficou em 0,90 ou mais no trecho inteiro.
- **O ponto de freada do engenheiro** (decisão de 16/11, item 4): o freio acima de 0,15, da saída do trecho anterior ao ápice (antes, do ápice anterior). O feedback do rádio continua com a regra do 45.
- **A dica não aplicada continua na lista** até ser aplicada.

### 9.2 Os marcos

Lidos dos arquivos da pista, só leitura (`python -m core.engenheiro.marcos <pasta da pista>`, na pasta `backend`), para `data/reference_models/vhe_interlagos.marcos.json` (fora do git; o instalador leva pelo filtro `*.marcos.json`): 10 placas de freada (200, 100 e 50 antes da C01 e da C04; 100 e 50 antes da C06 e da C12), 2 placas do DRS, 2 passarelas, o pórtico da largada, 8 postos de bandeira a até 14 m da linha central e 31 zebras.

### 9.3 A frase

O marco de menor custo na janela da ação (para frear, até 150 m antes do ponto ou 60 m depois; para virar e acelerar, 80 m antes ou 40 m depois). O custo é a distância, 1,5 vez quando o marco vem depois; uma placa vale 15 m a menos para frear, e o começo ou o fim de uma zebra, 10 m a menos para virar e acelerar. Os metros vão arredondados a 5 m; abaixo de 5 m, "na placa de 100". Sem marco na janela, a frase fica só na janela do jogo, "no ponto marcado".

### 9.4 A voz e os blocos

- **O aviso** é só a frase, sem "Curva N:" e sem a vinheta (decisão de 16/11, item 2). Sai em `s_fala = s_freada − v × (t_frase + 1,0 s)`, só nos trechos em que a referência freia e cuja frase cabe no bloco de voz antes da freada. Na hora, ele só sai se o tempo até a freada, na velocidade do carro, for pelo menos a fala mais 1,0 s; nunca por cima de outra fala, nunca na volta de saída dos boxes nem com a IA.
- **Os blocos de voz** (na volta do modelo, da retomada do trecho anterior a 1,0 s antes da primeira ação):

| bloco | de | até | duração |
|---|---:|---:|---:|
| reta dos boxes, antes da C01 | 3.618 m | 45 m | 10,9 s |
| reta oposta, antes da C04 | 554 m | 1.141 m | 9,1 s |
| antes da C05 | 1.390 m | 1.434 m | 1,1 s |
| antes da C06 | 1.510 m | 1.838 m | 5,5 s |
| antes da C11 | 2.750 m | 2.807 m | 1,7 s |
| antes da C12 | 2.922 m | 3.063 m | 2,5 s |
| antes da C13 | 3.258 m | 3.293 m | 1,0 s |
| antes da C14 | 3.306 m | 3.521 m | 4,4 s |

- **Pela voz, só a C01, a C04 e a C06** têm aviso possível: nas outras, a referência não freia, não há bloco antes da freada ou a frase não cabe (a C12: 2,5 s de bloco e 3,6 s de frase).
- **O feedback** (a frase do coach, o resumo e a análise) sai no começo de um bloco, antes da reserva dos avisos (decisão de 16/11, item 1): espera o bloco em que cabe a variante mais completa com a causa ("freou", "mínima", "passou", "saiu" ou "acelerou"); na prática, a reta dos boxes ou a reta oposta, as **retas longas** (os blocos de 8,8 s ou mais). Se ela não couber nem na primeira reta longa em que o carro entra depois de a mensagem nascer, sai nessa reta a variante mais completa que couber, e a mensagem não espera mais. Uma mensagem sem variante com a causa sai na mais completa que caiba, no primeiro bloco em que caiba. Com o engenheiro, todas as variantes que cabem no limite do tipo são geradas de antemão.

### 9.5 A janela "Engenheiro" e a marca na pista (app do jogo 0.7.0; a 0.8.0 está na seção 9.7)

- **Na volta rápida:** a frase de cada trecho da lista, do `s_fala` até o ponto da ação, com a distância; depois da linha, por 8 s, o sinal da conferência ("C01 aplicada · C04 não") e a acurácia ("2 de 3 avisos aplicados").
- **Na volta lenta** (5,0 s ou mais atrás da melhor da sessão naquele ponto, ou a volta de saída dos boxes; uma vez lenta, até a linha): a lista inteira, com a perda e a conferência com os valores.
- **A marca:** com a janela aberta, uma faixa de 1,5 m × 6 m no asfalto, na cor do fantasma, centrada na linha da referência, no ponto da ação de cada trecho da lista (`render.on('main.track.transparent')`, `render.quad` e `physics.raycastTrack` para a altura do asfalto). Sem essa API, a janela mostra a contagem 3-2-1 até o ponto.
- **A conferência da dica:** freou a até 10 m do ponto dito, a mínima a até 5 km/h da referência ou a retomada a até 10 m do ponto dito. Só é conferida a dica cujo ponto da ação o carro passou depois de ela ser dada (a da C01, dada antes da linha, é conferida na volta seguinte).

### 9.6 O registro

`<pasta de dados>/data/radio/<sessão>.engenheiro.jsonl`: uma linha por aviso (o trecho, a causa, a frase, o `s_fala`, se foi pela voz ou só pela janela e por quê, a folga até a freada), uma por conferência (aplicada ou não, com o valor) e uma por volta que conta (a perda em cada um dos 15 trechos e a lista). É a entrada do protocolo de avaliação e da tela Volta (pedido 53).

### 9.7 Depois do teste de 20/11: a voz que sai a tempo (ADR 0033, emenda de 20/11; app do jogo 0.8.0; a 0.9.0 está na seção 9.8)

O teste no jogo de 20/11 mostrou dois problemas. Só 2 de 14 avisos foram pela voz, e os dois acabaram em cima da frenagem, um deles com 2,06 s de atraso pela fila do cartão. A emenda de 20/11 muda o caminho do aviso:
- **Quem fala é o app do jogo, pelo `s` do carro.**
  - O backend planeja as falas da volta e manda a lista com o áudio de cada uma (`GET /api/radio/engenheiro`, campo `falas`, e `GET /api/radio/engenheiro/audio/{chave}`).
  - O app baixa os áudios antes e toca cada fala no quadro em que o carro passa o `s_fala`.
  - O cartão que estiver na tela sai, e a fala de feedback em andamento é cortada. O corte vai para o registro (linha `corte`), e o feedback cortado volta numa reta longa seguinte.
- **Todo aviso pode ir para a voz** (freie, vire, acelere e "sem tirar o pé"), calculado contra a **ação do piloto**, e não contra a da referência.
  - A ação do piloto vem do **perfil**: a última volta da sessão que conta; antes dela, a "Sua melhor volta"; sem ela, a volta de referência.
  - Depois de cada volta que conta, o plano é refeito.
- **A folga mínima é de 3,0 s** antes do mais cedo entre a ação do piloto e o ponto dito. A conta inclui uma latência de 0,1 s, que é uma estimativa e é medida no teste pelo log do app.
- **A fala acontece num pedaço livre** (acelerador em 0,90 ou mais e sem freio), no mais perto antes da ação em que caiba; senão, no segundo mais perto.
  - Dois avisos no mesmo pedaço vão juntos, com o número da curva ("Seis: vire na zebra. Sete: freie na zebra."), e cada fala sai o mais tarde possível.
  - O plano está em `core/engenheiro/plano.py`.
- **O molde da fala é um parâmetro** (`AT_ENGENHEIRO_MOLDE`):
  - (a) "Freie 10 metros depois da placa de 100.";
  - (b) "Freie 10 depois do 100.";
  - (c) "Freie no 100, mais 10.".

  O Eduardo escolheu o (b) ouvindo os áudios (ADR 0033, a decisão de 20/11 sobre o molde), e ele é o padrão. A janela e o cartão continuam com "Curva N:" no molde (a).
- **O bipe:** um tom de 2.000 Hz e 0,25 s (`bipe.wav`, gerado por `tools/csp_app/gerar_bipe.py`), tocado pelo app no ponto dito.
  - O tempo de reação ficou em 0 s: nenhuma fonte confirmou um valor para um sinal sonoro esperado.
  - "Sem tirar o pé" não tem bipe.
  - `AT_ENGENHEIRO_BIPE=desligado` desliga o bipe.
- **A janela** mostra os dois próximos avisos, cada um desde o fim da ação anterior a ele, com o da vez em destaque. **A marca no asfalto** fica no ponto dito.
- **A reserva do feedback** usa o tempo do perfil até a primeira fala planejada à frente, e não a velocidade do momento.

### 9.8 Depois do teste de 21/11: a curva de foco (ADR 0033, emenda de 21/11; app do jogo 0.9.1)

O teste de 21/11 mostrou que a voz sai a tempo, mas o engenheiro falava de curvas demais, cedo demais, e o bipe marcava coisas diferentes. A emenda de 21/11 troca a entrega:
- **Uma curva de foco por vez:** a de maior perda acima do ruído, na linha de cada volta que conta. O engenheiro só fala dela.
  - Ela sai do foco quando a conferência mostra que o piloto aplicou a ficha ou depois de 3 voltas que contam sem aplicar. Aí vem a curva seguinte em perda.
  - Antes da primeira volta que conta, o foco vem da última sessão na pista (o registro do engenheiro). Sem foco, a janela diz "Esperando uma volta que conte" e o motivo da última volta descartada.
- **A ficha da curva** (`core/engenheiro/ficha.py`): a curva e o lado, onde frear entre as placas, a técnica, a linha e a velocidade, pela volta de referência.
  - "Com trail braking" ou "frenagem em linha reta" vêm da melhor passagem do piloto, nunca do pedal da IA; sem ela, a técnica fica de fora.
  - A marcha fica fora até ser conferida.
  - A ficha é dita uma vez por volta na reta longa antes da curva (a dos boxes ou a oposta), com prioridade sobre o feedback, e a janela mostra a ficha escrita a volta toda.
- **O lembrete** ("Um: entre o 100 e o 50.") é dito no pedaço livre logo antes da curva, com a folga de 3,0 s; se não couber, ou se cair no pedaço da ficha, não há lembrete.
- **A contagem de três bipes:** os dois primeiros iguais (`bipe.wav`, 2.000 Hz) e o último mais agudo (`bipe_agudo.wav`, 3.000 Hz), no ponto de frenagem da referência, a 0,5 s um do outro (o intervalo não foi confirmado por nenhuma fonte). Só nas curvas em que a referência freia. `AT_ENGENHEIRO_BIPE=desligado` desliga.
- **A marca no asfalto** fica só na curva de foco, no ponto de frenagem.
- **O alívio só conta com 10 m ou mais** de acelerador abaixo de 0,90 (a queda na troca de marcha não conta), também no "sem tirar o pé".
- **O registro** ganha as linhas `foco`, `ficha`, `lembrete` e `plano` da ficha, e a `conferencia` só do foco; a linha `aviso` sai.
- **O app do jogo 0.9.1:** a 0.9.0 não carregou no jogo ("main function has more than 200 local variables"). O Lua aceita no máximo 200 variáveis locais ativas na função principal do arquivo, e o app chegou a 201. As constantes do engenheiro, da lista das voltas e da grade foram para tabelas (186 no ponto mais cheio), e o `tools/csp_app/conferir_lua.py` passou a contar esse limite, pedindo folga até 190.

### 9.9 O engenheiro que ensina (ADR 0033, decisões de 22/11; app do jogo 0.10.0)

- **As medidas de cada curva** (`core/engenheiro/explicacao.py`): a chegada, a frenagem, o ponto de virar, a frenagem reta, o trecho sem pedal, a mínima, o ápice, o acelerador cheio, a saída e a curva seguinte, tiradas da volta de referência. As frases saem delas pelos limites do ADR, então uma volta de referência nova muda as frases sozinha.
- **Os três níveis:**
  - **iniciante:** a explicação longa vai para a volta lenta e para os boxes; na volta rápida ficam o lembrete e os bipes;
  - **amador:** a frase resumida, dita como a ficha, na reta longa;
  - **pro:** a frase técnica, no mesmo lugar.
- **A análise depois da curva:** 30 m depois da saída de cada curva do escopo, a passagem da volta em andamento é comparada com a referência, fase por fase, na ordem do tempo que cada fase custou.
  - No amador e no pro, no máximo duas diferenças vão para a frente da fila do rádio.
  - No iniciante, a explicação inteira fica para a volta lenta.
- **O escopo:** uma curva (a de foco), algumas curvas (a lista) ou a volta inteira.
  - Fora a do foco, cada curva tem o lembrete e a contagem de bipes.
  - Um lembrete que encostaria em outra fala fica de fora.
- **As chaves** (ligado, nível, escopo e treino) ficam no pé da janela "Engenheiro" do jogo e no backend (`GET` e `POST /api/radio/engenheiro/config`, guardadas em `data/radio/engenheiro_config.json`).
- **O treino:** X voltas (5 por padrão) com as análises guardadas. No fim, o relatório vira mensagens do rádio, com a orientação pelo volume da fala:
  - até 60 s, uma volta lenta;
  - até 180 s, N voltas lentas;
  - mais que isso, volta lenta e boxes.

  Nos boxes, com o carro parado, o engenheiro fala sem esperar um bloco de voz.



### 9.10 Depois do teste de 26/11: a fala logo antes da curva, o retorno e o debriefing (ADR 0033, decisões de 26/11 e adendo de 28/11; app do jogo 0.11.0)

- **A fala de cada curva** fica no trecho que vai da retomada da curva anterior até a ação da curva, o mais tarde possível, 3,0 s antes do ponto. Nunca antes da curva anterior. Uma fala por curva: o texto do nível; se não couber, o lembrete; se nada couber, só os bipes e a janela. O iniciante fica com o lembrete; o texto longo vai para o debriefing. A "reta longa antes" de 21/11 deixa de valer.
- **O retorno:** 110 m depois da saída de cada curva que recebeu a fala, a passagem é medida contra a instrução principal da ficha ("Quatro: freou 20 metros antes do ponto."). O app do jogo toca o retorno pelo `s`, no trecho da curva seguinte, antes da fala dela, se couber; senão, ele vai para a linha (o da curva de foco) e para o debriefing. Ele não sai da fila sem ser dito.
- **O pedido de mais voltas** ("Me dê mais três voltas nessa frenagem"): na linha, junto com o retorno, quando a diferença ficou dentro do ruído do trecho, ou quando aplicou numa volta e não na anterior (o foco fica mais 3 voltas).
- **Os blocos de x voltas** (a chave `treinoVoltas`; 0 = sem blocos) correm sozinhos desde a primeira volta que conta. Na linha que fecha o bloco:
  - até 60 s de debriefing, "Mantenha o delta nesta volta." (uma volta lenta, com o delta ao vivo contra o alvo de +8,0 s na janela);
  - mais, "Box, box, venha para os boxes para a análise." (nos boxes, com o carro parado, o debriefing inteiro; a janela oferece o "Abrir no app").
  - O debriefing tem o retorno das curvas instruídas e todas as curvas com perda acima do ruído no bloco, na ordem do tempo perdido, sem número fixo. A janela e a rota `GET /api/radio/engenheiro` (campo `debriefing`) têm a lista inteira.
- **Com o engenheiro ligado, a análise das 3 voltas do rádio (pedido 45) sai da fila** (adendo de 28/11). O resumo, a frase do coach e a curva da volta continuam.
- **A voz** é a chave `voz` da configuração (`daniel`, `azure:<voz>` ou `piper:<modelo>`), para todo o rádio, com cache pelo texto e pela voz e a Daniel de reserva (`core/radio/vozes.py`). O padrão é o Piper `pt_BR-cadu-medium` a 1,0x, a escolha do Eduardo em 28/11. Sem o Piper ou sem o modelo, como no app instalado de hoje, a fala sai na Daniel.
