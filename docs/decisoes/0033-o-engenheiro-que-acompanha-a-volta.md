# 0033 — O engenheiro que acompanha a volta

- **Status:** aceita (pedido 52). Registrada antes de qualquer código, antes de ler os arquivos da pista e antes de qualquer conta nas gravações
- **Data:** 2026-11-15
- **Decisor:** Eduardo
- **Usa:** a volta do modelo como referência (ADR 0032), os 15 trechos e os pontos de linha (ADR 0030), as causas e os limites do rádio (ADR 0027), o app do jogo (ADRs 0020 e 0021). **Refina:** 0021 (o app do jogo passa a desenhar na pista) e 0027 (o feedback espera os blocos de voz). **Mantém:** o Modelo 1, o Modelo 2, o store v2 e a volta do modelo

## Contexto

1. **O engenheiro** é a parte do Modelo 2 que leva o diagnóstico ao piloto durante a volta (ADR 0018: o rádio é o caminho do Modelo 2 até o piloto). O Modelo 1 diz onde e quanto (a volta do modelo, ADR 0032); o Modelo 2 diz por quê (as causas que o rádio do pedido 45 mede); o engenheiro diz o que fazer, antes da curva, por um marco que se vê na pista.
2. **As decisões do Eduardo de 14/11 e 15/11:**
   - toda curva com perda é avisada, sem limite de quantidade;
   - a referência é a volta do modelo (`data/reference_models/vhe_interlagos.volta_do_modelo.json`). Num trecho em que o piloto for mais rápido que ela, a referência daquele trecho é a melhor passagem dele. A volta da IA do jogo nunca é referência;
   - o aviso vem durante a volta, antes da curva, pelo marco da pista e depois os metros ("Curva 1: freie 10 metros depois da placa de 100"). Nunca "xx metros antes da curva": o piloto não tem trena, só os marcos;
   - a voz faz duas coisas: o aviso antes da curva e o feedback das curvas, nas retas. O bipe fica para a versão 2;
   - a janela durante a volta é a realidade aumentada (o app do jogo). Na volta lenta, a janela mostra a lista inteira;
   - os marcos vêm dos arquivos da pista, sem sessão de marcação.
3. **O que o rádio já mede** (pedido 45, `core/radio/analise.py`), por curva e contra uma volta de referência: o ponto de freada (freio acima de 0,15, corte de 15 m), a mínima (corte de 8 km/h), o traçado no ponto da mínima da referência (corte de 1,8 m), a volta ao acelerador cheio (0,95, corte de 10 m) e a velocidade no fim da curva (corte de 8 km/h), e as partes da perda (reta, freada, mínima e saída). A causa principal é a medida da parte que mais perdeu (`causa_da_curva`).
4. **O que não bate com o pedido** (registrado antes do código): o pedido cita seis causas, "as medidas do 45: freada cedo, freada leve, mínima baixa, acelerador tarde, marcha acima, traçado aberto". Duas delas não são medidas do rádio do 45:
   - **"freada leve"** (a força do freio) não é medida pelo rádio. Medida contra a volta do modelo, ela julgaria a amplitude do pedal da IA, o que o ADR 0032 (item 5) proíbe: "o formato dos pedais só é desenhado, nunca julgado";
   - **"marcha acima"** não é medida pelo rádio: a volta ao vivo (`VoltaAoVivo`) não guarda a marcha. Só a volta do modelo tem a marcha.

   As duas ficam **fora deste pedido** (ADR 0012: nada sem medida) e vão para a decisão do Eduardo (o relatório do pedido 52 e o backlog). As outras quatro são as do 45.

## Decisão

### 1. A lista da volta

- **Quando:** ao cruzar a linha, numa volta que conta para a análise do rádio (completa pela regra do coach, com as medidas, sem rodada, sem a IA, ADR 0027). As voltas que não contam (incompleta, com rodada, de saída ou de entrada nos boxes, com a IA) não põem nem tiram nada da lista: os trechos dela ficam sem medida.
- **Os trechos:** os 15 do ADR 0030 (14 curvas e o trecho da chegada), com os limites da tabela dele.
- **O tempo de um trecho:** o relógio da volta (o `elapsed` desde o s = 0) interpolado no fim menos no começo, como no ADR 0030. A perda é o tempo do trecho na volta menos o da referência do trecho (item 2).
- **O ruído de cada trecho:** o desvio padrão amostral dos tempos daquele trecho nas 7 voltas que contam do bloco 4 do pedido 50 (a L2, `trechos_s` de `docs/handoff/2026-11-12_50_linha-do-projeto_resultado.json`). É calculado e gravado num arquivo do projeto antes de o rádio ser ligado em qualquer sessão, e não muda depois.
- **Entra na lista** todo trecho com perda maior que o ruído do trecho, sem limite de quantidade.
- **A causa principal de cada trecho** é a do rádio do 45 (`causa_da_curva`, a medida da parte da perda que mais perdeu, acima do corte), medida contra a referência do trecho, e vira uma das quatro causas do engenheiro:

| a parte e a medida do 45 | a causa do engenheiro | a ação |
|---|---|---|
| freada: o ponto de freada antes da referência (≤ −15 m) | freada cedo | freie |
| freada: o ponto de freada depois da referência (≥ +15 m) | freada tarde | freie |
| mínima: a mínima abaixo da referência (≤ −8 km/h) | mínima baixa | vire |
| mínima: senão, o traçado no ápice (≥ 1,8 m) | traçado (por fora ou por dentro) | vire |
| saída: a volta ao acelerador cheio depois da referência (≥ +10 m) | acelerador tarde | acelere |

  - "freada tarde" não está entre as seis do pedido, mas é a mesma medida da "freada cedo" com o outro sinal, e a ação é a mesma ("freie" no ponto da referência);
  - na parte da saída, o 45 olha a velocidade no fim da curva; o engenheiro olha a volta ao acelerador cheio, que é a medida do 45 que diz a ação ("acelere"). Se ela não passar do corte, a saída fica sem causa;
  - **um trecho na lista sem causa acima do corte** (ou o trecho da chegada, que não tem curva) fica na lista só com a perda: aparece na lista inteira da janela (volta lenta), sem frase de ação, sem voz e sem marca.
- **Uma dica não aplicada continua na lista até ser aplicada** (item 8). Na linha, primeiro se confere a dica de cada trecho da lista; depois, a volta nova põe os trechos dela (um trecho que volta à lista ganha a causa nova); por fim, saem da lista os trechos com a dica aplicada que a volta nova não pôs de volta. Uma volta que não conta não confere nada.
- **A lista vale de uma linha à seguinte.** Um aviso cujo `s_fala` cai antes da linha (a C01, cujo aviso começa na reta dos boxes) usa a lista em vigor naquele ponto.

### 2. A referência de cada trecho e os pontos

- **A referência do trecho** é a volta do modelo. Se a melhor passagem do piloto pelo trecho for mais rápida que a da volta do modelo, a referência daquele trecho é a volta dessa passagem. **A melhor passagem** é o menor tempo do trecho entre a "Sua melhor volta" (ADR 0032, do store) e as voltas que contaram na sessão, antes da volta medida.
- **Sem a volta do modelo** para a pista e o carro, o engenheiro fica calado (a janela diz "A volta de referência desta pista ainda não foi gerada pelo modelo").
- **Os pontos de cada trecho,** na referência do trecho:
  - **a freada:** onde o freio passa de 0,15, do ápice anterior ao ápice (`ml.comparison.evolution.braking_point`, a regra do relatório de evolução e do 45). Sem freada, o trecho não tem ponto de freada;
  - **a entrada:** o início da curva (`pontos_de_linha_s.entrada`, ADR 0030);
  - **a retomada:** o primeiro ponto do trecho a partir do qual o acelerador fica em 0,90 ou mais até o fim do trecho (ADR 0030, item 5). Sem isso, o trecho não tem retomada.
- **O ponto da ação:** freie, a freada; vire, a entrada; acelere, a retomada.

### 3. Os marcos

A tabela da Parte B do pedido 52, lida dos arquivos da pista (só leitura), com o tipo, o `s` na geometria oficial, o lado (pelo vetor normal da geometria, positivo à esquerda, ADR 0003) e, nas placas de freada, o valor. Os tipos: placa de freada (50, 100 ou 200), placa do DRS, passarela, pórtico da largada, posto de bandeira e zebra (começo e fim, com o lado). A tabela fica num arquivo ao lado dos outros da pista, com o sha256 dos kn5 lidos e o `geometry_id`.

### 4. A frase

**A ação, pela causa:** freada cedo ou tarde: "freie"; mínima baixa ou traçado: "vire"; acelerador tarde: "acelere".

**O ponto, pelo marco de menor custo:**
- **a janela:** para frear, o marco serve se estiver até 150 m antes do ponto ou até 60 m depois; para virar e acelerar, até 80 m antes ou 40 m depois. Todos os tipos de marco servem para as três ações;
- **o custo:** com `d` = o `s` do ponto menos o `s` do marco, em metros (na volta, pelo caminho mais curto), o custo é `d` quando o marco vem antes (`d ≥ 0`) e `1,5 × |d|` quando vem depois;
- **o bônus:** uma placa de freada vale 15 m a menos para frear; o começo ou o fim de uma zebra, 10 m a menos para virar e para acelerar;
- **o empate:** o marco de menor `s`;
- **o texto:** com `|d| < 5 m`, "freie na placa de 100"; senão, `|d|` arredondado a 5 m (meio para cima): "freie 10 metros depois da placa de 100", "vire 15 metros antes do começo da zebra à direita". Os nomes: "placa de 50/100/200", "placa do DRS", "passarela", "pórtico da largada", "posto de bandeira à direita/à esquerda", "começo/fim da zebra à direita/à esquerda" (zebras e postos levam o lado);
- **o molde da voz:** "Curva N: <frase>." ("Curva 1: freie 10 metros depois da placa de 100.");
- **sem marco na janela:** a frase fica só na janela, "Curva N: <ação> no ponto marcado", com a marca desenhada (item 7), e sem voz.

### 5. A voz

- **O aviso:** só nos trechos da lista em que a referência do trecho freia e que têm frase com marco. A voz diz a frase do trecho (freie, vire ou acelere).
- **Onde começa:** `s_fala = s_freada − v × (t_frase + 1,0 s)`, com `v` a velocidade da referência do trecho na freada e `t_frase` a duração da fala gerada pela voz do projeto (Microsoft Daniel a 1,4x). Assim, a fala acaba pelo menos 1,0 s antes da freada na velocidade da referência.
- **Na hora:** a fala sai quando o carro passa o `s_fala`, se o tempo até a freada, na velocidade do carro, for pelo menos `t_frase + 1,0 s`. Senão, o aviso daquela volta fica só na janela.
- **Os blocos de voz:** na volta do modelo, cada bloco vai da retomada do trecho anterior até 1,0 s (no relógio da volta do modelo) antes da primeira ação do trecho (a freada ou a entrada, a que vier antes). O trecho da chegada não tem ação: o bloco da reta dos boxes vai da retomada da C14 até a primeira ação da C01. Um trecho anterior sem retomada não abre bloco.
- **O aviso cabe no bloco** quando o `s_fala` fica dentro do bloco que termina na freada dele. O trecho sem bloco que caiba a frase fica só na janela.
- **A reserva:** em cada bloco, do primeiro `s_fala` dos avisos da lista em vigor até o fim do bloco.
- **O feedback nas retas:** a frase do coach, o resumo e a análise (ADR 0027) saem no começo de um bloco, na variante mais completa que caiba antes da reserva (e dentro do limite do tipo: 7,3, 8,0 e 8,8 s), na velocidade do carro. Se nenhuma couber, a mensagem espera o bloco seguinte. As variantes, os limites e a ordem do corte não mudam.
- **A prioridade:** o aviso nunca é cortado nem adiado pelo feedback.
- **Nunca** dentro de uma curva, nunca por cima de outra fala, nunca na volta de saída dos boxes nem nas voltas da IA.

### 6. A realidade aumentada

Uma janela nova no app do jogo, "Engenheiro", ligada e desligada na barra de apps como as outras quatro:
- **na volta rápida:** a frase de cada trecho da lista (os de voz e os sem voz), de `s_fala` até o ponto da ação. Para os sem voz, `s_fala` usa a mesma conta, com a velocidade da referência no ponto da ação. Depois da linha, por alguns segundos, só o sinal da conferência por trecho ("C01 aplicada", "C04 não");
- **na volta lenta:** a lista inteira, com a frase, a perda e a conferência com os valores ("C01: freou a 98 m do marco, dito 100"). **A volta lenta:** a diferença ao vivo para a melhor volta da sessão de 5,0 s ou mais naquele ponto, ou a volta de saída ou de entrada nos boxes, ou uma volta que já teve uma rodada ou ficou incompleta.

### 7. A marca na pista

- **Se a API do CSP instalada tiver o que é preciso** (`render.on` com o evento da pista transparente, `render.quad` e `physics.raycastTrack`, conferidos no `lib.lua` do SDK), a marca do ponto da ação é desenhada no asfalto, em 3D, na cor do fantasma: uma faixa de 1,5 m de comprimento atravessando a linha da referência (6 m de largura, centrada nela), de `s_fala` até o carro passar o ponto, nos trechos da lista.
- **Senão,** a janela mostra a contagem 3-2-1 até o ponto, pelo tempo até ele (a distância dividida pela velocidade do carro).
- **O ADR 0021 ganha uma linha:** o app do jogo passa a desenhar na pista, só a marca do engenheiro.

### 8. A conferência da dica

Na volta seguinte à dica, com a volta medida:
- **freie:** aplicada se o ponto de freada (freio acima de 0,15, a mesma regra) ficou a até 10 m do ponto dito;
- **vire:** aplicada se a mínima do trecho ficou a até 5 km/h da mínima da referência do trecho;
- **acelere:** aplicada se a retomada (ADR 0030) ficou a até 10 m do ponto dito.

**O ponto dito** é o do texto: o `s` do marco mais os metros ditos (ou o próprio marco, "na placa de 100"); sem marco, o ponto da ação. Um trecho sem a medida na volta (por exemplo, sem freada) fica "sem medida" e a dica continua. **O trecho sem causa** (item 1) não tem dica e não é conferido.

### 9. A acurácia da volta

"2 de 3 avisos aplicados": as dicas conferidas na volta e quantas foram aplicadas. Na janela, depois da linha; no resumo, só na variante mais completa da fala (é o primeiro item a sair no corte), e sempre no cartão.

### 10. O registro

Em `<pasta de dados>/data/radio/<sessão>.engenheiro.jsonl`, uma linha por aviso planejado (a volta, o trecho, a causa, a frase, o `s_fala`, "voz" ou "janela", e depois se foi entregue e se foi aplicado) e uma linha por volta que conta (a perda em cada um dos 15 trechos e a conferência), de onde sai a perda do trecho avisado nas voltas seguintes. É a entrada do protocolo de avaliação e da tela Volta (pedido 53).

### 11. O que o engenheiro nunca diz

Nada sem medida (ADR 0012); nenhum conselho de setup; a volta da IA do jogo nunca é referência (ADR 0032); nenhuma frase sobre a força do freio ou a marcha até uma decisão própria (contexto, item 4).

## Consequências

- O rádio passa a usar os blocos de voz no lugar das janelas geométricas do pedido 31 quando o engenheiro está ligado. As frases do coach e as análises podem esperar mais: no miolo (da C07 à C13), pela conta do Cowork, nenhum bloco passa de 1,5 s.
- O app do jogo ganha a quinta janela e desenha na pista (a exceção do ADR 0020 continua do mesmo tamanho: só a pasta do app, só pelos scripts).
- Os marcos e o ruído por trecho são arquivos derivados, fora do git, que o instalador leva pelo mesmo filtro do `extraResources`.
- O engenheiro pode ser desligado no backend (`AT_ENGENHEIRO=desligado`); com ele desligado, o rádio volta a ser o do pedido 51.

## Decisões do Eduardo de 16/11

Emenda depois do relatório da parada na Parte E (o pedido 52, "Atualização de 16/11"). O texto acima fica como estava; onde ele e esta seção divergem, vale esta seção. Registrada antes de mudar o código.

1. **O feedback espera a reta longa com a causa** (muda o item 5, "o feedback nas retas"):
   - **a variante com a causa** é a fala que diz uma das causas medidas do rádio do 45 (a freada, a mínima, o traçado, a saída ou o acelerador: "freou", "mínima", "passou", "saiu" ou "acelerou"). **A variante alvo** de uma mensagem é a mais completa com a causa entre as que cabem no limite do tipo (7,3, 8,0 e 8,8 s);
   - a frase do coach, o resumo e a análise (e a curva da volta que não coube no resumo) saem no começo do bloco em que a variante alvo cabe antes da reserva dos avisos, na velocidade do carro;
   - **as retas longas** são os blocos de voz que duram pelo menos o maior limite do feedback (8,8 s) na volta do modelo: a reta dos boxes (10,9 s) e a reta oposta (9,1 s);
   - **a primeira reta longa depois de a mensagem nascer** é a primeira em que o carro entra depois disso (a reta em que a mensagem nasce não conta). Se a variante alvo não couber nem nela, sai nessa reta a variante mais completa que couber, como o rádio do 45 fazia. A mensagem nunca espera mais do que até essa reta: dali em diante, sai no primeiro bloco em que alguma variante caiba antes da reserva;
   - uma mensagem sem nenhuma variante com a causa segue a regra do item 5 (a mais completa que caiba, no primeiro bloco em que caiba);
   - os limites (7,3, 8,0 e 8,8 s) e a ordem do corte não mudam. O aviso de freada continua com a prioridade: nunca é cortado nem adiado pelo feedback, e o feedback nunca passa da reserva.
2. **O molde curto do aviso** (muda o item 4, "o molde da voz"): a voz diz só a frase, sem "Curva N:" e sem a vinheta: "Freie 10 metros depois da placa de 100.". O cartão do rádio e a janela do jogo continuam escrevendo "Curva N: <frase>". O `t_frase` do `s_fala` é a duração dessa fala curta, medida com a voz do projeto.
3. **"Sem tirar o pé"** (muda o item 4, "a ação"): num trecho com curva em que a referência do trecho não freia nem alivia (o acelerador fica em 0,90 ou mais do começo ao fim do trecho), a frase de qualquer causa é "sem tirar o pé", sem marco e sem metros. Vale para todo trecho nessa condição, e não só para a C13. Por ser um trecho em que a referência não freia, a frase fica só na janela (item 5), de `s_fala` até o início da curva (`pontos_de_linha_s.entrada`), sem a marca no asfalto e sem a contagem 3-2-1. **A conferência** (item 8): aplicada se, na volta, o acelerador ficou em 0,90 ou mais do começo ao fim do trecho.
4. **A freada só depois da saída do trecho anterior** (muda o item 2, "a freada"): a busca do ponto de freada de cada trecho começa na saída do trecho anterior (`pontos_de_linha_s.saida`; antes da C01, o fim do trecho da chegada, que é a linha) e vai até o ápice do trecho, e não mais do ápice anterior. Vale para todos os trechos e para tudo o que o engenheiro mede com ela: o ponto de freada da referência, os blocos de voz, a medida "freada cedo ou tarde" da causa do engenheiro e a conferência do "freie". O feedback do rádio (as medidas do 45 nas frases do coach, no resumo e na análise) continua com a regra dele.
5. **A C02 e a C08 ficam como estão:** a referência freia já mudando de direção, e "freie no começo da zebra" está certa.
6. **"Freada leve" e "marcha acima" ficam para uma versão futura** (o contexto, item 4, continua valendo): o coach deve ler a pressão aplicada no freio e a marcha usada na curva. Vão para o backlog: a volta ao vivo guardar a marcha e a força do freio; e a força do freio comparada com a melhor passagem do piloto, nunca com o pedal da volta do modelo (ADR 0032, item 5).
7. **A conferência fora do tempo real (a D.1) é refeita** nas 4 sessões com as decisões 1 a 4, antes do teste no jogo.
8. **A marca no asfalto fica como está** (item 7) para o teste no jogo; o Eduardo diz no jogo se ela aparece a tempo.
9. **"Frenagem", e não "freada"** (16/11, 14h20, depois do relatório da atualização): no que o piloto ouve e lê, o substantivo é "frenagem", o termo dos pilotos no Brasil ("ponto de frenagem"). As causas do engenheiro passam a "frenagem cedo" e "frenagem tarde"; o cartão do rádio, "na frenagem" e "frenagem 15 m antes"; o app do jogo, "frenagem da referência"; as telas, "Início da frenagem" e "Frenagem emendada". O verbo fica ("Freie", "Freou"). As chaves internas (`freada`, `freadaM`) e o texto técnico da documentação não mudam.
10. **A pisada em andamento na saída do trecho anterior** (16/11, depois do relatório da atualização; muda o item 4 desta seção): se o freio já estiver apertado (0,15 ou mais) na saída do trecho anterior, a frenagem do trecho é onde essa pisada começou, mesmo antes da saída. Senão, vale o item 4. Na volta do modelo, só a C10 está nesse caso: a frenagem dela começa em 2.622 m, 4 m antes da saída da C09 (2.626 m), e não na segunda pisada (2.680 m). A C09 continua sem frenagem.

## Decisões do Eduardo de 20/11

Emenda depois do teste no jogo de 20/11 e da leitura E.3 (o pedido 52, "Atualização de 20/11"). O texto acima fica como estava; onde ele e esta seção divergem, vale esta seção. Registrada antes de mudar o código. Os números da E.3 são o motivo das decisões; nenhuma regra abaixo muda depois de ver os números da D.1 nova. **Tudo vale para qualquer pista e qualquer trecho**; Interlagos é só o exemplo.

**A escolha:** a opção H da E.3 (juntar o aviso com o da curva anterior, com a fala curta), mais o bipe (G) e a janela com as duas próximas dicas, com uma folga mínima de 3,0 s.

### As correções (valem para todo aviso)

1. **O aviso nunca espera na fila do app do jogo.**
   - Quando o aviso chega, o cartão que estiver na tela sai, e uma fala de feedback em andamento é cortada.
   - O corte vai para o registro do engenheiro (uma linha "corte": a mensagem cortada, a fala do aviso e onde).
   - O feedback cortado não volta a tocar na mesma reta: ele volta à fila e só pode sair numa reta longa seguinte. Lá vale a decisão 1 de 16/11: a variante com a causa, se couber; senão, a mais completa que couber.
2. **O aviso é disparado no próprio jogo, pelo `s` do carro, com o áudio já baixado** (a opção B).
   - O backend manda ao app do jogo (`GET /api/radio/engenheiro`) a lista das falas planejadas, cada uma com o `s_fala`, o texto, a duração e o endereço do áudio.
   - O app baixa os áudios antes, e toca cada fala no quadro em que o carro passa o `s_fala`, sem esperar a rede. Sem o arquivo baixado, toca pelo endereço.
   - O backend não entrega mais o aviso pela fila de mensagens do rádio: quem fala é o app do jogo. O backend registra e acompanha a fala pelo mesmo `s`, para a reserva e o corte.
   - **A latência do disparo no jogo** entra nas contas como 0,1 s: é uma estimativa, a ser medida no teste. O app do jogo registra no log o `s` do disparo e o do começo do som.
3. **A reserva de fala usa o tempo da volta do item 5 até o ponto,** e não a velocidade do momento: o tempo que o carro leva de um `s` a outro vem do perfil de tempo daquela volta.

### As regras novas do aviso

4. **Todo aviso pode ir para a voz:** "freie", "vire", "acelere" e "sem tirar o pé". A regra "a voz só onde a referência freia" (item 5) sai. A janela e o cartão continuam para todos os avisos.
5. **O aviso é calculado contra a ação do piloto, e não contra a da referência.**
   - **A ação do piloto num trecho** é buscada desde a saída do trecho anterior (a emenda de 16/11, item 4) até o ápice:
     - para "freie", a frenagem (freio de 0,15 ou mais; uma pisada em andamento na saída conta desde o começo, item 10 de 16/11). Sem frenagem, vale a regra do "vire";
     - para "vire", a primeira frenagem ou o primeiro alívio (acelerador abaixo de 0,90); sem nenhum dos dois, a entrada da curva (`pontos_de_linha_s.entrada`);
     - para "sem tirar o pé", a entrada da curva;
     - para "acelere", o ponto em que ele volta ao acelerador: a retomada do trecho (ADR 0030, item 5). Sem ela, o primeiro ponto com o acelerador em 0,90 ou mais depois do ápice, até o fim do trecho. Sem nenhum dos dois, o aviso fica só na janela e no bipe.
   - **De qual volta (o perfil):**
     - a última volta da sessão que conta (completa pela regra do coach, sem rodada e sem a IA);
     - antes de haver uma, a "Sua melhor volta" guardada da pista;
     - sem ela, a volta de referência (a volta do modelo).
   - **Depois de cada volta que conta,** o backend refaz o plano das falas (os `s_fala`) e manda a lista nova ao app do jogo.
   - **O pedaço livre que atravessa a linha de chegada** usa a volta anterior: o perfil é tratado como um laço, e o fim da volta emenda no começo dela.
6. **A folga mínima: 3,0 s.**
   - A fala acaba pelo menos 3,0 s antes do mais cedo destes dois pontos: a ação esperada do piloto (item 5) e o ponto dito no aviso.
   - "Mais cedo" é no tempo do perfil, andando para a frente desde o pedaço livre.
   - A conta inclui a latência do item 2: o disparo, mais 0,1 s, mais a duração da fala, acaba até 3,0 s antes do ponto.
7. **Onde a fala acontece (a opção H):**
   - **O pedaço livre,** no perfil: um trecho contínuo com o acelerador em 0,90 ou mais e o freio abaixo de 0,15.
     - Ele vai de quando a ação anterior acaba até a ação seguinte.
     - Se o ponto do item 6 cair dentro de um pedaço livre, o pedaço acaba nele.
   - **Os dois candidatos de cada aviso:** o pedaço livre que acaba mais perto antes do ponto do item 6 e o seguinte para trás. Nunca um pedaço mais antigo que esses dois.
   - **A fala começa e acaba dentro do pedaço livre:** nunca dentro de uma curva nem durante outra ação, e nunca por cima de outro aviso. Entre duas falas do mesmo pedaço há pelo menos 0,3 s.
   - **A escolha do pedaço:**
     1. Cada aviso vai para o primeiro candidato em que a fala dele sozinha cabe com a folga do item 6; senão, para o segundo.
     2. Num mesmo pedaço, os avisos são postos em pares na ordem da pista (o 1º com o 2º, o 3º com o 4º), e cada par vira uma fala só, com o número da curva por extenso ("Seis: vire na zebra. Sete: freie na zebra."). No máximo dois avisos por fala; um aviso sozinho continua sem o número (16/11, item 2).
     3. As falas do pedaço são postas de trás para a frente, cada uma o mais tarde possível que respeite a folga de todos os avisos dela e não encoste na fala seguinte.
     4. Uma fala que não couber (o pedaço ficou cheio) manda os seus avisos para o segundo candidato, e o plano é refeito. Um aviso que não couber em nenhum dos dois fica só na janela e no bipe, com o motivo no registro.
   - **A duração de cada fala** é a da voz do projeto, medida ao gerar o áudio. Até lá, entra uma estimativa: a soma das falas sozinhas mais 0,8 s num par. O plano é refeito quando a duração real chega.
8. **O molde da fala é um parâmetro com três variantes** (`AT_ENGENHEIRO_MOLDE`: `a`, `b` ou `c`):
   - **(a)** o molde curto de 16/11: "Freie 10 metros depois da placa de 100.";
   - **(b)** o verbo, a distância e o marco, sem "metros" e sem "placa": "Freie 10 depois do 100." ("dez depois do cem");
   - **(c)** o verbo e o marco, com a correção no fim: "Freie no 100, mais 10." ("no cem, mais dez").
   - **Nas três:**
     - só as placas perdem "placa de"; os outros marcos guardam o nome e o lado ("Vire 5 depois do começo da zebra à direita.");
     - "Sem tirar o pé." e "no ponto marcado" não mudam;
     - a velocidade da voz não muda.
   - **O padrão era (a) até a escolha do Eduardo,** que ele fez ouvindo, antes do teste no jogo: ver "A decisão de 20/11 sobre o molde", abaixo.
   - **A janela e o cartão** continuam escrevendo "Curva N: <frase>" no molde (a), que é o mais completo para ler.
9. **O bipe (a opção G):**
   - **O som:** um bipe curto (0,25 s), gerado pelo código (um tom só, de 2.000 Hz, diferente da vinheta e de qualquer som do rádio). Ele é instalado junto com o app do jogo (`bipe.wav`), e o app toca o bipe pelo `s` do carro num player próprio, que não corta a fala.
   - **O ponto:** o ponto dito no aviso, o mesmo da marca na pista (a marca passa a ser desenhada no ponto dito). Ele é antecipado do tempo de reação: o bipe soa quando o tempo até o ponto, na velocidade do carro, fica menor ou igual ao tempo de reação.
   - **O que o bipe marca:** o ponto dito, e não a ação de costume do piloto. É ele que corrige a ação.
   - **O tempo de reação** é um parâmetro (`TEMPO_DE_REACAO_AO_BIPE_S`). **Não confirmado:**
     - nenhuma fonte achada dá um valor para um sinal sonoro esperado ao volante;
     - Green (2000, "How Long Does It Take to Stop?", *Transportation Human Factors* 2(3)) dá cerca de 0,70 a 0,75 s para uma frenagem totalmente esperada, mas só foi lido por resumos (o apêndice da FHWA, publicação 06-033), e para um sinal visual;
     - um estudo antigo dá 0,51 s depois de uma buzina (citado num artigo da Indiana Academy of Science, sem a data e a amostra claras).
     
     Por isso, o valor inicial é 0 s: o bipe soa no ponto.
   - **Quais avisos:** "freie", "vire" e "acelere". "Sem tirar o pé" não tem bipe, porque não há ação para marcar.
   - **A chave:** `AT_ENGENHEIRO_BIPE=desligado` desliga o bipe, como o `AT_ENGENHEIRO`. O padrão é ligado.
   - **O bipe é a única exceção ao "nunca dentro de uma curva"** (item 5): ele não é uma fala.
10. **A janela mostra sempre os dois próximos avisos:**
    - cada um aparece desde o fim da ação anterior a ele, que é o começo do pedaço livre logo antes da ação do piloto, e não mais desde o `s_fala`;
    - o da vez fica em destaque e sai depois da ação: o mais tarde entre a ação do piloto e o ponto dito, mais 20 m;
    - os textos continuam com "Curva N:".
11. **O feedback continua como na decisão 1 de 16/11.** A reserva das retas longas é feita primeiro para os avisos, agora de todos os tipos: a reserva de um bloco começa no `s_fala` da primeira fala planejada à frente do carro dentro dele. O feedback usa o que sobrar, medido pelo tempo do perfil (item 3).

**O app do jogo** sobe para a 0.8.0.

## A decisão de 20/11 sobre o molde

O Eduardo ouviu as três variantes (os áudios da D.2, em `data/radio/[teste] vozes do engenheiro 20-11/`) e escolheu o **molde (b)**: o verbo, a distância e o marco, sem "metros" e sem "placa" ("Freie 10 depois do 100.").

- **O (b) é o padrão** de `AT_ENGENHEIRO_MOLDE` (`MOLDE_PADRAO` em `core/engenheiro/plano.py`). As variantes (a) e (c) continuam disponíveis pela variável.
- **O resto do item 8 não muda:** só as placas perdem "placa de"; "Sem tirar o pé." e "no ponto marcado" ficam iguais; a janela e o cartão continuam escrevendo "Curva N: <frase>" no molde (a).
- **O teste no jogo** confirma se a fala é entendida a tempo (o cartão do relatório do pedido 52: "ouvi", "entendi" e "deu tempo").

## Decisões do Eduardo de 21/11

O segundo teste no jogo (21/11, sessão `2026-11-21_18-10-46`) mostrou que a parte técnica funciona. O problema é outro: o engenheiro fala de curvas demais, cedo demais, e o bipe marca coisas diferentes. O Eduardo trocou a entrega de 20/11 pela **curva de foco**, com a **ficha da curva** que ele pediu.

Esta seção é uma emenda: o texto acima dela não muda, e cada item diz o que troca. Tudo vale para qualquer pista e qualquer trecho; Interlagos é só o exemplo. Nenhuma regra muda depois de ver os números da D.1 nova.

### O que sai e o que fica da emenda de 20/11

1. **Sai:**
   - o aviso de voz para toda curva (item 4 de 20/11);
   - as falas com dois avisos e o segundo pedaço livre (item 7 de 20/11);
   - o bipe em todo aviso de "freie", "vire" e "acelere" (item 9 de 20/11), com o tempo de reação dele;
   - a janela com os dois próximos avisos (item 10 de 20/11): a janela passa a mostrar a ficha da curva de foco (item 10 abaixo).
2. **Fica:**
   - a fala que não espera a fila do app do jogo, com o corte do feedback (item 1 de 20/11);
   - o disparo no jogo pelo `s` do carro, com o áudio já baixado (item 2 de 20/11);
   - a reserva pelo tempo do perfil (item 3 de 20/11);
   - a ação do piloto e o perfil (item 5 de 20/11);
   - a folga mínima de 3,0 s, com a latência de 0,1 s (item 6 de 20/11);
   - o molde (b), no lembrete;
   - a conferência depois da curva (item 8), agora só da curva de foco;
   - a lista da volta (item 1): ela continua a ser feita e registrada a cada volta que conta, porque é dela que sai a curva de foco. Ela não vai mais para a voz.

### A curva de foco

3. **Uma curva de foco por vez.**
   - **A escolha:** na linha de cada volta que conta, vale o trecho de maior perda entre os trechos com curva cuja perda passa do ruído do trecho (item 1). A perda é a mesma do item 1: o tempo do trecho contra a referência dele (item 2).
   - **O começo:** o foco escolhido na linha vale a partir dali. A primeira volta dele é a que começa nessa linha.
   - **O engenheiro só fala da curva de foco.** As outras ficam caladas na voz e no bipe até virarem o foco.
4. **A troca do foco**, na linha de cada volta que conta com a curva em foco:
   - **Aplicou:** é a conferência da instrução principal da ficha, com as medidas do item 8:
     - nas curvas em que a referência freia: a frenagem a até 10 m do ponto de frenagem da referência (`APLICADA_FREADA_M`);
     - nas de pé embaixo: o trecho sem tirar o pé, com o filtro do item 8 abaixo;
     - nas de só um alívio: a mínima a até 5 km/h da mínima da referência (`APLICADA_MINIMA_KMH`).
   - **Volta sem a medida** ("sem frenagem na volta"): conta como não aplicou.
   - **3 voltas que contam com a mesma curva em foco sem aplicar:** a curva sai do foco.
   - **A curva seguinte:** a de maior perda acima do ruído nessa mesma volta, sem a que acabou de sair. Uma curva que saiu sem ser aplicada pode voltar mais tarde.
   - **Sem nenhuma curva acima do ruído:** não há foco até a volta seguinte que conta.
   - **O registro:** cada troca gera uma linha `foco`, com a curva, o motivo e a volta.
5. **Antes da primeira volta que conta:**
   - **O foco vem da última sessão nesta pista que tenha volta que conta.** Ele é lido do registro do engenheiro (`<sessão>.engenheiro.jsonl`, na mesma pasta):
     - vale o foco com que aquela sessão terminou, que é a última linha `foco`;
     - nas sessões gravadas antes desta emenda, que não têm essa linha, vale a curva de maior perda acima do ruído na última volta que contou (a última linha `volta`).
   - **Sem essa sessão,** não há foco até a primeira volta que conta.
   - **A janela nunca fica vazia sem explicação:**
     - sem foco, ela mostra "Esperando uma volta que conte" e o motivo da última volta descartada ("volta 3: rodada");
     - com um foco vindo da sessão anterior, ela diz de qual sessão ele veio.

### A ficha da curva de foco

6. **O texto da ficha** é o da tabela "As 14 fichas" do relatório do pedido 52: a curva e o lado, onde frear, a técnica, a linha e a velocidade. Tudo sai da volta de referência, menos a técnica com frenagem (item 7). Em detalhe:
   - **Onde frear:** o ponto de frenagem da referência (a regra do item 9 de 16/11), descrito pelas placas em volta dele:
     - "entre a placa de 100 e a de 50", quando há uma placa antes e outra depois;
     - "antes da placa de 100", quando só há placa depois;
     - "logo depois da placa de 50", quando o ponto fica até 40 m depois da última placa.

     Sem placa no trecho, entra o marco mais perto, no molde (b), pela regra do item 4.
   - **A linha:**
     - "entre pela X": o lado da pista em que a referência está na frenagem (ou 50 m antes da entrada), quando ela passa da metade da meia largura;
     - "tangencie a zebra da X": a zebra de dentro que cobre o ápice (até 25 m dele), quando a referência passa a 1,5 m ou menos da borda.
   - **A velocidade:**
     - a mínima da referência de 50 m antes da entrada até a saída, de 5 em 5 km/h ("Mínima de 105.");
     - nas curvas de pé embaixo, a velocidade no ápice ("Passe a 190.").
   - **A marcha fica fora da fala e da janela** até alguém conferir que a marcha gravada é a marcha real do carro. Isso vai para o backlog.
   - **Um exemplo:**
     - a fala: "Curva um, à esquerda. Freie entre o 100 e o 50, com trail braking. Entre pela direita e tangencie a zebra da esquerda. Mínima de 105.";
     - a escrita: "Curva 1, à esquerda; freie entre a placa de 100 e a de 50, com trail braking; entre pela direita e tangencie a zebra da esquerda; mínima de 105 km/h.".
7. **A técnica:**
   - **"De pé embaixo" e "só um alívio"** vêm da volta de referência, porque dependem só de onde ela freia ou alivia:
     - de pé embaixo: sem frenagem e sem alívio (item 8) de 50 m antes da entrada até o ápice;
     - só um alívio: sem frenagem, mas com alívio.
   - **"Com trail braking" ou "frenagem em linha reta"** vêm da melhor passagem do piloto naquela curva, nunca do pedal da IA (ADR 0032, item 5):
     - "com trail braking": o freio pisado (0,10 ou mais) 10 m ou mais depois da entrada;
     - "frenagem em linha reta": o freio solto antes disso.
   - **A melhor passagem do piloto** é a mesma do item 2: a de menor tempo no trecho, entre a "Sua melhor volta" e as voltas da sessão que contam.
   - **Sem uma passagem do piloto com frenagem naquela curva,** a técnica fica fora da fala e da escrita.
8. **O alívio só conta com 10 m ou mais seguidos de acelerador abaixo de 0,90.** A queda de 2 a 4 m na troca de marcha não conta.
   - A mesma regra vale para o "sem tirar o pé" do engenheiro (emenda de 16/11, item 3): o trecho é "sem tirar o pé" quando não tem nenhum alívio de 10 m ou mais.
   - A conferência do "sem tirar o pé" usa a mesma regra.
9. **Quando a ficha é dita:** uma vez por volta, enquanto a curva for o foco, na reta longa antes dela.
   - **A reta longa** é a reta dos boxes ou a oposta, a que vier primeiro antes da curva de foco. São os blocos de 8,8 s ou mais na volta do modelo (emenda de 16/11, item 1).
   - **No perfil,** a ficha fica no pedaço livre que contém o fim dessa reta. Ela acaba pelo menos 3,0 s antes de dois pontos: o fim desse pedaço (a ação seguinte) e o ponto da curva de foco (item 6 de 20/11). Ela começa o mais tarde possível.
   - **Se não couber,** não há ficha pela voz naquela volta: ela fica na janela, e o motivo vai para o registro.
   - **A ficha tem prioridade sobre o feedback nessa reta.** A reserva do bloco começa no `s_fala` da ficha (item 11 de 20/11), e o feedback usa a outra reta longa e o que sobrar.
10. **A janela:**
    - mostra a escrita da ficha da curva de foco a volta toda, com a distância até o ponto de frenagem;
    - depois da linha, por alguns segundos, mostra a conferência do foco.
11. **O lembrete curto,** no molde (b) e com o número da curva por extenso.
    - **O texto** é a parte da ficha que diz onde frear:
      - com placas, sem o verbo: "Um: entre o 100 e o 50.";
      - com outro marco, com o verbo: "Dois: freie no começo da zebra à direita.";
      - nas curvas sem frenagem: "Cinco: pé embaixo." ou "Três: só um alívio.".
    - **Onde:** no pedaço livre logo antes da curva de foco, o mais tarde possível, com a folga mínima de 3,0 s. É o pedaço mais perto antes do mais cedo destes dois pontos: a ação do piloto e o ponto de frenagem.
    - **A ação do piloto** é a do item 5 de 20/11, conforme a curva:
      - onde a referência freia, a frenagem;
      - nas de pé embaixo, a entrada;
      - nas de só um alívio, a primeira frenagem ou o primeiro alívio.
    - **Se não couber,** não há lembrete, e fica só a contagem de bipes.
    - **Se a ficha e o lembrete caírem no mesmo pedaço livre,** fica só a ficha.

### A contagem de bipes

12. **Três bipes em ritmo fixo,** com o último no ponto de frenagem da referência na curva de foco, que é o mesmo ponto da marca no asfalto.
    - **O som:** os dois primeiros iguais (`bipe.wav`, 2.000 Hz, 0,25 s) e o último mais agudo (`bipe_agudo.wav`, 3.000 Hz, 0,25 s). Os dois são gerados por `tools/csp_app/gerar_bipe.py`.
    - **O intervalo** (`INTERVALO_DA_CONTAGEM_S`) é de 0,5 s: o primeiro bipe soa 1,0 s antes do ponto. **Não confirmado:**
      - nenhuma fonte achada dá o intervalo de uma contagem sonora para frear num ponto;
      - os estudos de alerta sonoro ao volante tratam de um alerta sem aviso, e não de uma contagem esperada;
      - o teste no jogo dirá se esse valor ajuda.
    - **Os pontos dos bipes** são calculados no backend pelo tempo do perfil: o último no ponto de frenagem, e os outros 0,5 s e 1,0 s antes dele, na velocidade da volta do perfil. O app do jogo toca cada bipe quando o carro passa o ponto dele.
    - **Só nas curvas em que a referência freia.** As de pé embaixo e as de só um alívio não têm bipe.
    - **A chave** `AT_ENGENHEIRO_BIPE=desligado` continua a desligar o bipe. O padrão é ligado.
13. **A marca no asfalto** fica só na curva de foco e só nas curvas em que a referência freia, no ponto de frenagem da referência.

### O registro

14. **Novas linhas** no `<sessão>.engenheiro.jsonl`:
    - `foco`: a curva, a origem (a volta da sessão ou a sessão anterior), o motivo da escolha ou da troca, e as voltas em foco;
    - `ficha` e `lembrete`: cada fala dita, com o `s_fala`, a duração e a folga planejada;
    - `conferencia`: a do foco, com a medida.

    A linha `aviso` deixa de existir.

**O app do jogo** sobe para a 0.9.0.

## Decisões do Eduardo de 22/11: o engenheiro que ensina

No chat de 22/11, às 22h30 e às 22h47, o Eduardo pediu cinco coisas:
- três níveis de explicação (iniciante, amador e pro);
- a análise de cada curva logo depois dela, dizendo onde o piloto errou, comparado com o que foi dito;
- uma chave para o engenheiro e outra para o escopo (uma curva, algumas curvas ou a volta inteira);
- o treino: X voltas analisadas e, no fim, a orientação de volta lenta, voltas lentas ou volta lenta e boxes, pelo volume do relatório;
- a frase que se adapta quando a volta de referência muda.

A proposta está em `docs/handoff/2026-11-15_52_engenheiro-que-acompanha-a-volta_proposta_2211.md`. Às 22h51, o Eduardo mandou começar já. **As recomendações da proposta valem como decisões.** Os limites abaixo são os da proposta, e qualquer um muda com uma decisão dele.

Esta seção é uma emenda: o texto acima dela não muda, salvo onde ela diz. Tudo vale para qualquer pista e qualquer trecho. Nenhuma regra muda depois de ver os números da conferência.

### As medidas de cada curva (a base dos três níveis e da análise)

1. **As fases da curva:** cada curva é descrita por estas medidas, tiradas de uma passagem (a da volta de referência, ou a do piloto):
   - **a chegada:** o lado da pista 20 m antes da frenagem (ou 50 m antes da entrada, sem frenagem). Ele conta quando a distância ao meio passa da metade da meia largura;
   - **a frenagem:** o ponto, pela regra do item 9 de 16/11, e a velocidade nele. A frenagem termina no último ponto, até o ápice, com o freio em 0,15 ou mais;
   - **o ponto de virar:** o primeiro ponto, depois da frenagem (ou depois de 50 m antes da entrada), em que o carro se move 1 m ou mais para o lado de dentro da curva, contado a partir da posição na chegada;
   - **a frenagem reta:** quando o carro se move menos de 1 m para o lado durante a frenagem;
   - **o trecho sem pedal:** o maior trecho seguido, entre a frenagem e a mínima, com o freio abaixo de 0,15 e o acelerador abaixo de 0,10;
   - **a mínima:** a menor velocidade de 50 m antes da entrada até a saída, com o ponto dela;
   - **o ápice:** o ponto mais perto da borda de dentro, entre a entrada e a saída, com a distância até ela. Se a distância for menor que 0, o carro está em cima da zebra;
   - **o acelerador cheio:** o primeiro ponto depois da mínima com o acelerador em 0,90 ou mais;
   - **a saída:** o ponto mais perto da borda de fora entre a mínima e 100 m depois da saída da curva, com a distância até ela;
   - **a curva seguinte:** de pé embaixo, com frenagem ou com alívio (a regra da ficha de 21/11).
2. **Os limites das palavras.** São os que fazem a frase se adaptar sozinha quando a volta de referência muda:

   | a palavra | o limite |
   |---|---|
   | "quase na placa de X" | o ponto até 15 m antes da placa |
   | "entre a placa de X e a de Y" | o ponto entre duas placas, a mais de 15 m da seguinte |
   | "logo depois da placa de X" | o ponto até 40 m depois da placa |
   | "forte e reto" | a frenagem reta |
   | "vire no começo da zebra" | o ponto de virar a até 10 m do começo de uma zebra do lado de dentro |
   | "deixe rolar" | o trecho sem pedal de 15 m ou mais |
   | "perto da borda de dentro" | o ápice a até 3,0 m da borda |
   | "em cima da zebra" | o ápice a menos de 0 m da borda |
   | "acelere cedo" | o acelerador cheio até 15 m depois da mínima |
   | "acelere depois da mínima" | o acelerador cheio mais de 15 m depois da mínima |
   | "use a pista toda na saída" | a saída a até 1,5 m da borda de fora |

   - A dosagem dos pedais da IA continua fora (ADR 0032, item 5): as frases dizem onde e quando, nunca com quanta força.
   - A marcha continua fora (emenda de 21/11, item 6).
   - **Corrigido antes do código (22/11):** o "acelere cedo" conta a partir da mínima, e não do ápice. O ápice deste item é o ponto mais perto da borda de dentro, que na C04 vem 26 m antes da mínima. Contado do ápice, a própria referência ouviria "acelere depois do ápice", o contrário da tabela da proposta (o acelerador cheio 10 m depois da mínima).

### Os três níveis

3. **O piloto escolhe o nível:** iniciante, amador ou pro. O padrão é **amador**.
   - **Iniciante:** a explicação longa, fase por fase.
     - Na volta rápida, só o lembrete e a contagem de bipes.
     - A explicação longa vai para a volta lenta e para os boxes.
   - **Amador:** a frase resumida ("Quatro: pela direita, freie forte quase no 100, vire no começo da zebra, mínima de 135, acelere cedo e abra na saída."), no lugar da ficha de 21/11. Vale a mesma regra do item 9 de 21/11: uma vez por volta, na reta longa antes da curva.
   - **Pro:** a frase técnica, com os números ("Quatro: frenagem a 10 do 100, reta, de 270 para 180 em 70 metros. …"), no mesmo lugar da do amador.
   - O lembrete e a contagem de bipes são os de 21/11, nos três níveis.

### A análise depois da curva

4. **Depois de cada curva do escopo,** o engenheiro mede a passagem do piloto com as mesmas medidas, na volta em andamento.
   - **Quando:** 30 m depois da saída da curva.
   - **A comparação:** com a referência. Entram só as diferenças acima destes limites:
     - a frenagem 10 m ou mais (`APLICADA_FREADA_M`);
     - o ponto de virar 10 m ou mais;
     - a mínima 5 km/h ou mais (`APLICADA_MINIMA_KMH`);
     - o ápice 1,0 m ou mais da borda;
     - o acelerador cheio 10 m ou mais;
     - a saída 1,0 m ou mais da borda.
   - **A ordem:** a maior primeiro, pelo tempo que cada fase custou contra a referência. Essa é a comparação por fase do Modelo 2 (ADR 0023): o tempo da passagem menos o da referência, em três trechos:
     - da busca da frenagem ao ponto de virar;
     - do ponto de virar à mínima;
     - da mínima à saída.
   - **Amador e pro:** no máximo duas diferenças, numa frase curta ("Quatro: freou 45 metros cedo, mínima 111 contra 135."). Ela vai para a fila do rádio na frente das outras e sai no primeiro bloco de voz em que couber, pelas regras do feedback.
   - **Iniciante:** a explicação inteira das diferenças vai para o relatório da volta lenta e dos boxes.
   - **Sem diferença acima dos limites,** nada é dito.
   - **Uma passagem sem a medida** (o carro saiu da pista, os boxes ou uma rodada) não é analisada.
   - **O registro:** cada análise gera uma linha `analise`.
   - A conferência do foco (21/11, item 4) não muda.

### O escopo e as chaves

5. **O escopo:**
   - **uma curva:** a curva de foco de 21/11, com as mesmas regras;
   - **algumas curvas:** a lista que o piloto escolhe. O foco é a de maior perda acima do ruído entre elas;
   - **a volta inteira:** todas as curvas, e o foco entre todas.

   Em "algumas" e "inteira":
   - a ficha (amador ou pro) é só a do foco;
   - cada curva do escopo tem o lembrete e a contagem de bipes;
   - cada curva do escopo tem a análise depois dela.
   - **Os lembretes de várias curvas** são planejados um a um, na ordem da pista, cada um o mais tarde possível no pedaço livre logo antes da curva, com a folga de 3,0 s. Um lembrete que encostaria em outro (menos de 0,3 s entre os dois) fica de fora, com o motivo no registro.
6. **As chaves:**
   - o engenheiro ligado ou desligado;
   - o nível;
   - o escopo, com a lista das curvas;
   - o treino, com o número de voltas.

   Elas ficam no backend (`GET` e `POST /api/radio/engenheiro/config`), guardadas em `<pasta de dados>/data/radio/engenheiro_config.json`, e são mudadas pelos botões da janela "Engenheiro" do jogo.
   - **Desligado:** sem ficha, sem lembrete, sem bipe, sem marca e sem análise. A janela diz "engenheiro desligado".
   - **`AT_ENGENHEIRO=desligado`** continua a desligar o engenheiro no backend.

### O treino

7. **O treino de X voltas** (o padrão é 5; 0 é sem treino).
   - **O começo:** ele começa na linha seguinte ao botão.
   - **Durante as X voltas que contam:** o engenheiro guia como estiver configurado, e cada curva do escopo é analisada (item 4).
   - **O relatório, no fim das X voltas:**
     - entram as curvas com diferença acima dos limites em metade ou mais das voltas;
     - cada fase entra com a mediana das voltas;
     - as curvas vão na ordem do tempo perdido.
   - **O volume do relatório** é o tempo de fala para explicá-lo no nível escolhido: a duração medida pela voz, ou, antes dela, as palavras divididas por 2,5 por segundo (a voz do projeto a 1,4x).
   - **A orientação:**

     | volume | o que o engenheiro diz |
     |---|---|
     | até 60 s | "Fim do treino. Dê uma volta lenta." |
     | de 60 a 180 s | "Fim do treino. Dê N voltas lentas.", com N igual ao volume dividido por 60, arredondado para cima |
     | mais de 180 s | "Fim do treino. Dê uma volta lenta e entre nos boxes." |
   - **Os itens do relatório** vão para a fila do rádio, um por curva, e saem pelas regras do feedback.
   - **Nos boxes,** com o carro parado (abaixo de 5 km/h), o rádio entrega as mensagens do engenheiro uma depois da outra, sem esperar um bloco de voz. As outras mensagens continuam com a regra de antes.
   - **O registro:** cada treino gera uma linha `treino`, com as voltas, o relatório, o volume e a orientação.
8. **Na volta lenta** (ADR 0033, item 6), no nível iniciante, o engenheiro põe na fila do rádio a explicação longa de cada curva do escopo à frente do carro, uma por curva, uma vez por volta lenta.

**O app do jogo** sobe para a 0.10.0.

### A decisão do Eduardo de 26/11 sobre a análise na fila

A conferência de 22/11 mostrou que, na volta inteira, a análise depois de cada curva tomava o rádio: o feedback caiu de 24 para 1 em 13/10, e a orientação do fim do treino nunca foi dita. O Eduardo escolheu a opção **(A)**. Ela troca o que o item 4 diz sobre a fila:

- **No máximo uma análise por volta, a da curva que mais custou.**
  - Cada curva do escopo continua a ser analisada 30 m depois da saída, e cada análise vai para o registro (linha `analise`) e para o relatório do treino.
  - **Na linha de uma volta que conta,** só a análise de maior custo daquela volta vai para a voz. O custo de uma curva é a soma do tempo perdido nas fases com diferença.
  - **Uma volta que não conta** (rodada, boxes ou a IA) não tem análise falada.
- **Amador e pro:** essa análise vai para a fila do rádio logo depois do resumo da volta, à frente do resto do feedback. Ela sai da fila se o carro voltar àquela curva antes de ela ser dita (a regra do pedido 45, C.1, item 5).
- **Iniciante:** só essa análise vai para o relatório da volta lenta.
- **A orientação do fim do treino passa à frente de tudo,** inclusive do resumo e da análise. Os itens do relatório vão logo atrás dela. Esse ponto valia para qualquer uma das três opções da proposta.

## Decisões do Eduardo de 26/11, depois do teste no jogo

O teste de 26/11, com o app do jogo 0.10.0, mostrou cinco problemas:
- a ficha da C12 dita na saída do S do Senna, 46 a 49 s antes da ação;
- nenhuma análise dita depois da curva;
- só a curva que mais custou;
- nenhum retorno sobre o que foi pedido;
- a voz.

A leitura está no relatório do pedido 52, na seção "Atualização de 26/11". Esta seção é uma emenda: o texto acima dela não muda, salvo onde ela diz. Tudo vale para qualquer pista, nível e escopo; Interlagos é só o exemplo. Onde a decisão deixava lacuna, a regra está marcada com **(lacuna)**.

### 1. O engenheiro fala de uma curva logo antes dela

1. **O trecho da fala de uma curva:**
   - **O começo:** a retomada da curva anterior (ADR 0030; a curva anterior é o trecho com curva antes dela, e antes da C01 é a última da volta), no perfil (a volta da emenda de 20/11, item 5).
     - **(lacuna)** Sem retomada na curva anterior, o trecho começa na saída dela.
     - **(lacuna)** Se o freio passar de 0,15 dentro do trecho, o trecho começa depois do último ponto com o freio pisado.
   - **O fim:** a ação da curva, a mesma da emenda de 20/11, item 5.
   - **Onde a fala nunca acontece:** antes da curva anterior, nem na reta longa de outra curva.
   - **O que deixa de valer:** a "reta longa antes" (21/11, item 9) e o "pedaço livre logo antes" (21/11, item 11).
2. **A folga continua 3,0 s** até o mais cedo destes dois pontos: a ação esperada e o ponto dito. A fala começa o mais tarde possível dentro do trecho.
3. **Uma fala por curva, nesta ordem:**
   - o texto do nível;
   - se ele não couber, o lembrete;
   - se nada couber, só a contagem de bipes e a janela.

   O motivo vai para o registro. A explicação completa vai para o debriefing (item 7). Vale para a curva de foco e para cada curva do escopo.
4. **O iniciante continua sem o texto longo na volta rápida:** ele fica com o lembrete (ou só os bipes). O texto longo vai para o debriefing.

### 2. As orientações: a volta de delta e os boxes

5. **O bloco:** são as x voltas que contam da chave de treino (`treinoVoltas`; com x = 0, não há blocos).
   - **(lacuna)** Os blocos correm sozinhos, desde a primeira volta que conta da sessão, e recomeçam depois de cada orientação.
   - O botão "treinar" passa a recomeçar o bloco.
6. **Na linha que fecha um bloco, o engenheiro orienta.** Há uma de duas orientações:
   - **"Mantenha o delta nesta volta",** quando o debriefing cabe numa volta de delta: o volume, pela regra de 22/11, é de até 60 s.
     - A volta de delta é uma volta lenta, pela regra da volta lenta (5,0 s ou mais atrás da melhor da sessão).
     - Nela, o engenheiro faz o debriefing.
     - A janela mostra o delta ao vivo contra o alvo. O alvo (`ALVO_DO_DELTA_S`) é **+8,0 s** sobre a melhor volta da sessão **(lacuna)**: 3 s acima do limite da volta lenta, para ela não virar rápida por engano.
   - **"Box, box, venha para os boxes para a análise",** quando o debriefing passa de 60 s.
     - Nos boxes, com o carro parado (abaixo de 5 km/h), ele fala o debriefing inteiro.
     - A janela oferece o "Abrir no app" da última volta do bloco.
   - **Se o piloto não obedecer** e a volta seguinte for rápida (uma volta que conta), o debriefing não é dito durante ela. Na linha seguinte, a orientação se repete uma vez.
     - **(lacuna)** Se ele não obedecer de novo, o debriefing fica só na janela e no app, e o bloco recomeça.
   - **A orientação passa à frente de tudo na fila,** como na decisão de 26/11 sobre a análise na fila.

### 3. As curvas de maior perda, sem um número fixo

7. **O debriefing** é feito no nível escolhido e, nesta ordem, diz:
   1. **o retorno do bloco:** o resumo das curvas que receberam instrução (item 8);
   2. **todas as curvas com perda acima do ruído do trecho:** a soma das perdas das voltas do bloco, na ordem do tempo perdido, com quanto cada uma custou no bloco e as diferenças medidas (a análise de 22/11, com a mediana das voltas).
   - **O limite é só o tempo:**
     - na volta de delta, o que não couber em 60 s fica para a janela e o app;
     - nos boxes, é dito tudo.
   - **A janela do jogo e o app mostram a lista inteira** (a rota `GET /api/radio/engenheiro`, campo `debriefing`).
   - Não há mais limite de número de curvas.

### 4. O retorno sobre o que foi pedido

8. **O retorno:** para cada curva que recebeu uma instrução na volta (o texto do nível ou o lembrete), o engenheiro compara o que o piloto fez com a instrução principal da ficha. A medida é a mesma da conferência de 21/11: se aplicou, quanto falta e em que direção ("Quatro: freou 20 metros antes do ponto.").
   - **Quando:** a passagem é medida 110 m depois da saída da curva **(lacuna)**, quando a volta em andamento já tem os dados da saída (a medida da saída vai até 100 m depois dela).
     - **Corrigido nesta emenda:** a análise de 22/11 media 30 m depois da saída, ainda sem esses dados.
   - **Logo depois da curva:** o retorno é dito no trecho da curva seguinte, antes da fala dela, se couber. Ele acaba 0,3 s antes da fala da curva seguinte (ou, sem ela, 3,0 s antes da ação dessa curva) e começa no mais cedo entre o começo do trecho e o fim da geração do áudio.
   - **A fala antes da próxima curva tem prioridade.** Se o retorno não couber com ela, ele vai só para o debriefing.
   - **O retorno depois da curva é tocado pelo app do jogo, pelo `s`,** como a ficha. Ele não passa pela fila do rádio, e a regra do pedido 45 (C.1, item 5) não vale para ele.
9. **Na linha, a fala do engenheiro é o retorno da curva de foco** (o que ela recebeu, ou "sem retorno" se não houve medida), se ele não foi dito depois da curva. Isso muda a decisão (A) de 26/11:
   - a curva que mais custou vai para a lista do debriefing;
   - a fala da linha vai para a fila logo depois do resumo, e não sai da fila sem ser dita.
10. **Nenhum retorno sai da fila sem ser dito.** No debriefing (na volta de delta ou nos boxes), a regra do pedido 45 não vale.
11. **O pedido de mais voltas** ("Me dê mais três voltas nessa frenagem"; nas curvas sem frenagem, "nessa curva"), dito na linha, junto com o retorno. Vale em dois casos:
    - **a diferença está dentro do ruído:** a instrução não foi aplicada, mas a perda do trecho contra a referência não passou do ruído do trecho **(lacuna)**. O ruído é em segundos; a diferença da instrução é em metros ou km/h. Essa volta conta para as 3 sem aplicar;
    - **aplicou numa volta e não na outra:** a instrução foi aplicada nesta volta, mas não na anterior em foco.
      - **(lacuna)** Nesse caso, o foco não sai por ter aplicado. Ele fica por mais 3 voltas que contam (`VOLTAS_A_MAIS`, que começa em 3).
      - **(lacuna)** Sai como aplicada se aplicar em 2 voltas seguidas, ou ao fim das 3 voltas pela regra de antes.

    A regra da troca do foco (3 voltas sem aplicar) continua.

### 5. A voz

12. **O teste das vozes,** para o Eduardo escolher ouvindo. Três vozes ficam frente a frente:
    - a Daniel (OneCore, a 1,4x), a de hoje;
    - duas vozes neurais da Microsoft, pela API oficial da Azure AI Speech (REST, com o `requests` que o projeto já tem): a `pt-BR-AntonioNeural` e mais uma pt-BR da mesma família;
    - as vozes pt_BR do Piper, sem internet.

    O que vale para cada uma:
    - **A chave da Azure** fica só nas variáveis de ambiente `AZURE_SPEECH_KEY` e `AZURE_SPEECH_REGION`. Ela nunca aparece no chat, num arquivo, num log, num commit nem no relatório. Sem ela, a sessão para e avisa.
    - **O Piper:**
      - o pacote `piper-tts`, com o que ele exigir, pode ser instalado no ambiente do backend (só neste pedido);
      - os modelos ficam em `data/`, fora do git;
      - a licença de cada voz, pelo cartão do modelo, é registrada neste ADR quando o modelo é baixado.
    - **As falas do teste** são iguais em todas as vozes:
      - a C04 nos três níveis;
      - um lembrete;
      - um retorno com números;
      - "Mantenha o delta nesta volta";
      - "Box, box, venha para os boxes para a análise".

      Cada voz é gravada na velocidade normal, e também a 1,2x se a normal ficar longa, numa pasta "[teste]" fora da pasta do jogo, com a duração de cada arquivo.
13. **A voz vira uma chave da configuração** (`voz`), com a Daniel como reserva.
    - **O cache:** o áudio gerado fica num cache, pelo texto e pela voz.
    - **A reserva:** se a voz escolhida falhar (sem internet ou sem chave), a fala sai na Daniel, e a troca vai para o registro (linha `voz`).
    - **A mesma voz vale para todo o rádio:** o engenheiro, o resumo e o coach.
    - **As durações das regras** (a folga, o trecho e os blocos) são as medidas com a voz escolhida. Isso já vale hoje, porque as durações são medidas no áudio gerado.
    - **O padrão é a Daniel** até a escolha do Eduardo, que entra neste ADR.

**O app do jogo** sobe para a 0.11.0.

### Adendo de 28/11

14. **A análise das voltas do rádio sai com o engenheiro ligado.** O "só 3" do teste de 26/11 era ela (pedido 45: sai a cada 3 voltas válidas e cita no máximo 2 curvas).
    - **Com o engenheiro ligado** (com a volta de referência e a chave `ligado`), a mensagem dessa análise não vai para a fila. As curvas de maior perda ficam com o debriefing (item 7): todas as que estiverem acima do ruído do trecho.
      - **(lacuna)** A análise continua calculada e guardada, porque a grade dos boxes, o replay e o minimapa do app do jogo leem dela. Só a mensagem sai.
    - **Com o engenheiro desligado,** ela continua como está.
    - **O resto do rádio não muda:** o resumo, a frase do coach e a curva da volta continuam, sempre atrás da orientação do engenheiro na fila.
    - **(lacuna)** O retorno da linha (item 9) é dito uma vez só, na mensagem do engenheiro. A fala do resumo deixa de repetir a conferência; o cartão do resumo continua mostrando a acurácia.

### As vozes do Piper baixadas (28/11, item 12)

Os modelos pt_BR da lista oficial do Piper (`rhasspy/piper-voices`, `voices.json`), baixados em 28/11 para `data/radio/piper/`, fora do git, com o MD5 conferido. A licença de cada um é a do cartão do modelo (`MODEL_CARD`):

| voz | qualidade | licença do conjunto de dados (cartão do modelo) |
|---|---|---|
| `pt_BR-cadu-medium` | medium, 22.050 Hz | CC0 |
| `pt_BR-edresson-low` | low, 16.000 Hz | CC BY 4.0 (TTS-Portuguese-Corpus, de Edresson) |
| `pt_BR-faber-medium` | medium, 22.050 Hz | CC0 |
| `pt_BR-jeff-medium` | medium, 22.050 Hz | CC0 |

- **O pacote `piper-tts` 1.8.0 é GPL-3.0 ou posterior** (o `onnxruntime` 1.19.2 e o `pathvalidate` 3.3.1, que vieram com ele, são MIT). Ele foi instalado só no `.venv` do backend, como o pedido autoriza. Levar o Piper no instalador do app é uma decisão à parte: o pacote passaria a ter um componente GPL.
- **O `pt_BR-edresson-low` não tem o til nasal no mapa de fonemas.** O Piper avisa "Missing phoneme" e perde a nasal em "não", "mínima" e "análise".


### A escolha da voz (28/11, item 15)

- **O Eduardo escolheu ouvindo,** sem a Azure ("Escolher sem a Azure"): o **Piper `pt_BR-cadu-medium`, a 1,0x** (a velocidade do modelo). As outras vozes comparadas foram a Daniel a 1,4x, faber e jeff, em `data/radio/[teste] vozes 28-11/`.
- **O padrão da chave `voz` passa a ser `piper:pt_BR-cadu-medium`,** para todo o rádio: o engenheiro, o resumo e o coach.
- **A reserva continua sendo a Daniel.** Sem o pacote `piper-tts` ou sem o modelo em `<pasta de dados>/data/radio/piper/`, a fala sai na Daniel, e a troca vai para o registro (linha `voz`).
  - Isso vale para o app instalado de hoje: o backend empacotado não leva o Piper.
  - Levar o Piper no instalador é uma decisão à parte, por causa da licença GPL-3.0 do pacote.
- **As durações das regras** (a folga, o trecho e o volume do debriefing) passam a ser medidas na voz do cadu, que é mais longa que a Daniel a 1,4x: 56,4 s contra 53,7 s nas 7 falas do teste.


## Decisões de 02/12: o modo de demonstração

O TCC precisa de imagens do sistema funcionando dentro do jogo (as Figuras 1.3 e 2.8 e os slides). O Eduardo põe a IA do jogo para dirigir o carro dele (Ctrl+C) e deixa o app rodando. Hoje, com o Ctrl+C, a volta é marcada como da IA e o rádio se cala.

Esta seção é uma emenda: o texto acima dela não muda, salvo onde ela diz. Ela não muda a voz nem o teste final da Parte E. A escolha de 28/11 continua, e na demonstração sai a voz padrão (o Piper cadu, com a Daniel de reserva). Tudo vale para qualquer pista, carro e nível; Interlagos é só o exemplo. Onde a decisão deixava lacuna, a regra está marcada com **(lacuna)**.

### O modo

1. **Desligado por padrão.** Ele só liga pela variável `AT_DEMONSTRACAO=1` no ambiente do backend. Quem a põe é o `iniciar_demonstracao.ps1`, só no processo dele. Nada disso fica gravado em nenhuma configuração, e o início normal do app nunca liga a demonstração.
2. **Visível enquanto está ligado:**
   - a barra de status do app do Windows mostra "demonstração · IA ao volante";
   - o registro do backend tem uma linha `demonstracao` no começo e no fim.
     - **(lacuna)** O registro fica no log do backend e em `data/demonstracao/registro.jsonl`.
     - **(lacuna)** O fim é o encerramento do backend, a rota de encerrar (o script a chama ao fechar a janela) ou o limite das capturas.
3. **Com ele ligado, as voltas com `isAIControlled` contam como do piloto para tudo o que o piloto vê:**
   - o rádio e o engenheiro: as falas, os bipes, a marca de frenagem no asfalto, o retorno depois da curva, a orientação e o debriefing;
   - as janelas do app do jogo: o cartão, a janela "Engenheiro", o minimapa com o fantasma e o delta;
   - as telas Ao vivo e Volta do app do Windows.
   - **(lacuna)** A mudança fica nos dois pontos que leem o sinal: o coach ao vivo, que marca a volta como da IA, e o rádio, que passa o sinal de cada quadro ao engenheiro. O app do jogo não lê o sinal e não muda.
4. **As chaves do engenheiro na demonstração** são as mesmas da D.1, só na memória: o `engenheiro_config.json` não é lido nem gravado.
   - o engenheiro ligado;
   - o nível amador;
   - a volta inteira;
   - o molde (b);
   - o bloco de 5 voltas.
   - **(lacuna)** A referência do coach fica presa na volta do modelo (`volta_do_modelo`), e a voz é a padrão.

### Os dados separados

5. **A demonstração não pode sujar nenhum resultado do TCC.**
   - **A origem gravada continua a verdadeira (a IA),** e a sessão ganha a marca `"demonstracao": true` no `metadata.json`.
     - **(lacuna)** A gravação vai para `data/demonstracao/gravacoes/`, fora de `data/recordings/`.
     - **(lacuna)** Os leitores das gravações pulam a sessão com a marca, como reserva se ela for copiada para lá. São eles: as sessões do `ml` (o store v2 e as reconstruções, os modelos, o ruído e a evolução), as voltas da análise assistida e a lista das Sessões.
   - **Essas voltas não entram** no store v2 nem em nenhuma reconstrução dele. Também ficam fora dos modelos (Modelo 1, Modelo 2 e a biblioteca de estilos), do ruído por trecho, da tela Evolução e das comparações com as voltas do Eduardo.
   - **O que o engenheiro tira "das voltas do piloto" sai só das voltas da sessão de demonstração,** como se fosse um piloto novo:
     - o recorde, sem o melhor do store;
     - a melhor passagem e o perfil, sem a "Sua melhor volta";
     - o foco, sem o foco da última sessão;
     - os blocos, que são os da sessão;
     - **o ruído (lacuna):** o desvio padrão amostral (ddof = 1) do tempo do trecho nas voltas da sessão que contam, pela regra do ruído do pedido 50.
       - Ele é refeito a cada volta que conta e vale a partir de 3 voltas (`VOLTAS_PARA_O_RUIDO = 3`). Antes disso, nenhum trecho fica acima do ruído.
       - O arquivo do ruído do Eduardo não é lido.
     - **o foco do coach (lacuna):** só das voltas da sessão, sem as medianas do modelo do coach.
   - **O que vem da referência não muda:** a volta do modelo, os marcos e o perfil dela.
   - **Nada da sessão de demonstração é escrito no histórico do Eduardo** nem em nenhum dado persistente dele.
     - **(lacuna)** Os registros do rádio e do engenheiro e os áudios vão para `data/demonstracao/radio/`.
     - **(lacuna)** A conferência da Coleta não roda.
     - **(lacuna)** As voltas da tela Volta ficam só na memória do backend e saem por uma rota própria.
     - O cache de voz (`data/radio/cache_de_voz/`) é o mesmo, porque guarda o áudio de um texto, não um dado do piloto.
6. **Com a demonstração desligada,** tudo fica como hoje: com o Ctrl+C, a volta é da IA e o rádio se cala. Os testes cobrem os dois casos.

### As capturas automáticas

7. **Com a demonstração ligada, o backend salva a tela inteira em PNG,** na resolução nativa, nestes momentos:
   - **`fala`:** no começo de cada fala (o texto do nível, o lembrete ou a ficha), e **`fala+2s`** 2 s depois;
   - **`bipe`:** em cada bipe da contagem;
   - **`freada-2s` e `freada-1s`:** 2 s e 1 s antes de cada ponto de frenagem anunciado (as curvas com a contagem), com a marca no asfalto.
     - **(lacuna)** O tempo até o ponto é a distância dividida pela velocidade do quadro.
   - **`retorno`:** no retorno depois da curva;
   - **`orientacao` e `debriefing`:** com a janela "Engenheiro" cheia.
     - **(lacuna)** A captura sai 2 s depois do evento, porque o app do jogo lê o estado a cada 1 s.
   - **`fundo`:** a cada 20 s.
8. **O arquivo e o limite:**
   - **O nome** leva a hora, o evento, a volta e a curva: `HHMMSS-mmm_<evento>_v<volta>_<curva>.png`.
   - **A pasta** é `data\demonstracao\capturas\<sessão>\`, fora do git, com um `indice.csv` de uma linha por captura.
     - **(lacuna)** A sessão é a hora em que o backend da demonstração subiu.
   - **As capturas param** em 2 GB ou em 40 minutos desde a primeira, o que vier antes, com uma linha no registro. **Mudado em 02/12, à tarde:** o limite passou para 8 GB (ver "Emenda de 02/12, à tarde").
9. **A captura não pode travar o rádio nem o jogo.**
   - Ela roda numa linha de execução própria, fora do laço do rádio. O laço só põe o pedido numa fila.
   - O índice guarda o tempo de cada captura e o atraso entre o pedido e a tela.
   - **(lacuna)** A tela é lida pelo Pillow (`ImageGrab`), que já está no ambiente do backend: nenhum pacote novo. O PNG sai com a compressão 1, a mais rápida.
10. **A tela preta.** Em tela cheia exclusiva, a captura pode sair preta.
    - Antes do jogo, o modo de vídeo é lido no `Documents\Assetto Corsa\cfg\video.ini`, só para leitura.
    - Durante a sessão, uma captura preta vai para o registro, e as capturas param.
      - **(lacuna)** É preta a captura com a média abaixo de 8 e o desvio padrão abaixo de 4. A medida é nos tons de cinza de 0 a 255, numa amostra de 1 a cada 8 pixels em cada direção.
11. **As telas do app do Windows,** como no pedido 51, a 1920 × 1080:
    - Ao vivo, durante uma volta da demonstração;
    - Volta, com a volta da demonstração contra a volta de referência;
    - Sessões, Coleta de dados e Sistema;
    - Evolução, só com as sessões do Eduardo.

### Emenda de 02/12, à tarde: o limite das capturas

A primeira rodada (02/12, 14h05) parou em 2 GB aos 9,3 minutos, com 290 capturas de 7,1 MB em média (3440 × 1440). Ela parou antes da orientação e do debriefing. O Eduardo escolheu "Subir o limite".

1. **O limite de tamanho passa de 2 GB para 8 GB (lacuna no valor).** No ritmo medido (cerca de 190 MB por minuto), os 40 minutos usam uns 7,5 GB. Assim, o limite que vale passa a ser o de 40 minutos.
2. **(lacuna) A trava do disco:** as capturas param, com uma linha no registro, se o disco da pasta das capturas ficar com menos de 2 GB livres. Em 02/12, o disco C: tinha 12,2 GB livres.
3. **O retorno é capturado uma vez só,** quando ele toca no jogo (a linha do registro com a fala). Antes, ele era capturado também quando o engenheiro o agendava, o que contrariava o item 7.
4. **O resto do item 7 não muda.**


## Decisões de 02/12 à tarde: a voz do engenheiro, os nomes das curvas e a instrução com a ação

Na demonstração das 14h05, o Eduardo viu as mensagens na janela "Engenheiro", mas não ouviu o engenheiro. Os números das curvas ("Quatro", "Seis") não dizem onde a curva fica, e o lembrete dizia só o lugar.

Esta seção é uma emenda e passa na frente do resto do pedido 52. O texto acima dela não muda, salvo onde ela diz. Tudo vale para qualquer pista, carro e nível; Interlagos é só o exemplo. Onde a decisão deixava lacuna, a regra está marcada com **(lacuna)**. A causa do som está no relatório do pedido 52 (item 17), com a prova.

### 1. O engenheiro fala pelo rádio

1. **Tudo o que o engenheiro instrui também é dito pelo rádio, na mesma hora em que aparece:**
   - a ficha, o texto do nível, o lembrete, o retorno e o retorno na linha;
   - a troca de foco e o pedido de mais voltas;
   - a orientação (delta ou boxes) e cada item do debriefing.
   - **As linhas de estado da janela** (por exemplo, "Esperando uma volta que conte") não são ditas.
   - **(lacuna) A troca de foco e o pedido de mais voltas** viram mensagens do engenheiro na fila do rádio, na ordem 0. A troca de foco diz "Foco agora em <curva>: <ação curta>.".
   - **(lacuna) O caminho do som:** as falas que o app do jogo toca pelo `s` do carro (a ficha, o lembrete e o retorno) passam a tocar pelo mesmo caminho das mensagens do rádio, o endereço do backend (o caminho `url`). O arquivo baixado vira a reserva, só quando o endereço falha.
   - **(lacuna) A conferência do som no app do jogo** só conta como "tocou" a posição do áudio que anda depois do disparo, como o rádio já faz. Antes, valia qualquer posição acima de 0,02 s, até a da mensagem anterior.
   - **(lacuna, depois da D.1 do som) As mensagens do engenheiro na fila do rádio saem assim que o rádio está livre.** Elas não esperam mais um bloco de voz em que caibam antes da fala planejada seguinte. A regra dos blocos (emendas de 16/11 e 20/11) continua para o feedback do rádio (o coach, o resumo e a análise).
     - **O motivo:** na D.1 da sessão da demonstração, com as falas novas, mais longas, ocupando as retas, nenhum bloco tinha os 4,6 s da troca de foco. Ela ficou na frente da fila por 530 s e travou as 17 mensagens de trás.
     - **Se uma fala planejada começar** enquanto a mensagem é dita, a mensagem é cortada e volta para a frente da fila (o item 2).
   - **(lacuna) O resumo da volta** vai para a frente da fila (a regra do pedido 35), mas atrás das mensagens do engenheiro. Antes, ele passava na frente delas.
2. **A ordem na fila:** a fala do engenheiro vai na frente da fila do rádio.
   - O rádio espera o engenheiro terminar e só depois diz a fila dele, na ordem.
   - **A mensagem cortada:** se uma mensagem do rádio já estava sendo dita quando a fala do engenheiro precisa começar, ela é cortada e volta para a frente da fila. Depois, ela é dita inteira, se ainda valer. **(lacuna)** "Valer" segue a regra da mensagem velha do app do jogo, contada desde que ela chegou. O corte e a volta para a fila vão para o log do app do jogo.
3. **A conferência do som (lacuna):** o teste offline da D.1 conta, para cada fala:
   - a planejada;
   - a gerada: o arquivo existe, e a duração dele é a da fala, com 0,05 s de tolerância;
   - a tocada: o disparo pelo `s`.

### 2. Os nomes oficiais das curvas

4. **O padrão é o nome oficial da curva** em tudo o que o piloto ouve e lê: o rádio, o engenheiro, o cartão, a janela "Engenheiro", o debriefing e as telas do app do Windows.
   - **A numeração continua como opção:** a chave `nomesDasCurvas`, com `"nomes"` (o padrão) ou `"numeros"`, na configuração do engenheiro. A demonstração usa o padrão.
   - **(lacuna) O arquivo:** os nomes vêm de `data/pistas/<pista>/nomes_das_curvas.json`, no repositório e fora da pasta do jogo. Ele traz, para cada curva do projeto, o nome, a curva oficial, o sentido medido e o `s` do ápice, além da fonte.
     - Uma curva sem nome no arquivo usa o número.
     - Uma pista sem arquivo usa a numeração.
   - **Os nomes são sempre os completos,** sem abreviação nem apelido.
   - **Um nome que cobre duas curvas do projeto** usa "<nome>" na primeira e "<nome>, segunda parte" na segunda.
   - **(lacuna) Com a chave em `"numeros"`,** a fala diz o número por extenso ("Quatro"), e a escrita diz "Curva 4".
5. **Interlagos.** A fonte é a numeração oficial de 15 curvas: Mercedes-AMG F1, "How the Interlagos corners got their names", 03/11/2025, conferida com a lista de trechos do GP de São Paulo.
   - **A correspondência** é pela ordem na volta, pelo sentido medido pela curvatura da geometria oficial, pelo ângulo total e pela velocidade mínima da volta de referência. A tabela está no relatório.
   - **As curvas que não batem** com a ordem e o sentido da lista ficam com o número, até a decisão do Eduardo:
     - **C07:** à direita, logo depois da Ferradura. Pode ser a "Ferradura, segunda parte" ou a "Laranjinha".
     - **C09:** uma dobra de 25° à direita, entre o Pinheirinho e o Bico de Pato, sem curva oficial.
     - **C14:** pode ser a "Subida dos Boxes" sozinha ou a "Subida dos Boxes" junto com as "Arquibancadas".
6. **O mapa com os nomes:**
   - **Onde:** no mapa da pista inteira do app do jogo (a janela "Minimapa", e não a que acompanha o fantasma) e nos mapas da pista inteira do app do Windows.
   - **O rótulo:** cada curva ganha o nome, com uma seta curta apontando para o ápice.
   - **(lacuna) A posição:** o rótulo fica para fora da curva, na direção da normal do lado de fora. Se ele cobrir a pista ou outro rótulo, ele é afastado em passos até não cobrir mais.
   - **Com a chave em `"numeros"`,** o mapa mostra os números.

### 3. A instrução diz o que fazer

7. **Toda fala que orienta o piloto tem duas partes, sempre:**
   - **a referência externa:** a placa, a zebra, o marco ou o nome da curva;
   - **a ação do piloto,** com a intensidade.
   - **Nunca** só o lugar nem só o número.
   - **Vale para** a ficha, o texto de cada nível, o lembrete, o retorno e os itens do debriefing.
8. **As ações:**
   - **Frear:** "freie forte", "freie médio" ou "freie leve", com o lugar ("entre a placa de 100 e a de 50", "antes da placa de 100", "logo depois da placa de 50" ou o marco).
   - **Tirar o pé:** "tire o pé do acelerador", nas curvas de alívio.
   - **Pé embaixo:** "mantenha o pé embaixo", com o nome da curva como referência.
   - **A marcha:** "reduza para a <marcha>", quando a menor marcha da referência na curva é mais baixa que a marcha no começo da frenagem.
   - **O meio da curva (lacuna):** "contorne controlando o freio e o acelerador", nas curvas com frenagem, para o amador e o profissional.
   - **A saída:** "acelere no ápice" ou "acelere na saída", pela regra do acelerador cheio que já existe.
9. **Por nível:**
   - **o iniciante** recebe a referência e uma ação só, a mais importante: a frenagem, o alívio ou o pé embaixo;
   - **o amador** recebe a referência e as ações: a linha, a frenagem com a intensidade, a marcha, o meio da curva e a saída;
   - **o profissional** recebe também a velocidade mínima e os números da frenagem.
10. **O lembrete** é "<curva>: <ação com a intensidade> <lugar>.", por exemplo "Descida do Lago: freie forte entre a placa de 200 e a de 100.".
11. **O retorno** diz o que aconteceu e o que fazer na próxima volta: "Ferradura: freou 12 metros antes do ponto. Na próxima, freie forte logo depois da placa de 50.".
    - Quando a ação foi aplicada, a segunda parte é "Mantenha: <ação>.".
    - **O item do debriefing** também termina com "Na próxima, <ação>.".
12. **De onde sai a ação:**
    - **A intensidade do freio** sai da desaceleração medida na volta de referência, e nunca da forma do pedal da IA (ADR 0032, item 5).
      - **(lacuna) A medida:** a desaceleração longitudinal é `−v·dv/ds / g`, pela velocidade e pela distância da grade, com média móvel de 10 m. O pico é tomado da saída do trecho anterior até o ápice da curva.
      - **Os limites** são relativos ao pico da volta inteira (o maior pico de todas as curvas), para valer em qualquer carro:
        - forte, a partir de 70 % do pico da volta;
        - médio, de 40 % a 70 %;
        - leve, abaixo de 40 %.
      - **No trecho em que a referência é a melhor passagem do piloto,** vale a mesma medida, na grade dele.
    - **Frear ou não, tirar o pé ou não, a marcha e o ponto de acelerar** saem dos eventos da referência (o freio ligado ou desligado, o acelerador saindo do pleno e a marcha engatada), sem usar a forma do pedal.
    - **A tabela de Interlagos,** com o pico e a classe de cada curva, está no relatório.
13. **O tempo da fala:** com o texto mais longo, a regra dos 3,0 s antes do ponto continua. Se a ficha não couber, vai o lembrete, que também tem a referência e a ação. Os bipes continuam marcando o ponto.
    - **A decisão do Eduardo de 02/12 (19h38), depois da D.1 do som:** "Deixar como está". Com os textos novos, 12 das 14 curvas de Interlagos ficam só com os bipes (o lembrete de uns 4 s não cabe antes da curva). Não há lembrete curto nem folga menor.

### 4. O que mais apareceu na sessão

14. **Os retornos de 248 m e "sem frenagem" não são erro de medida.** Na volta 7 da sessão `2026-12-02_14-06-24`, a IA desacelerou na Reta Oposta:
    - ela vinha sem acelerar desde os 900 m, tocou o freio (0,57) aos 1.002 m e seguiu a 120–160 km/h;
    - na Ferradura, ela passou a uns 100 km/h sem frear;
    - a volta durou 1:48,3, contra cerca de 1:25,3 das outras.
    - A medida está certa, e a regra não muda.
15. **As capturas** salvam só a área do jogo: a área interna da janela "Assetto Corsa", sem a borda e o título.
    - **(lacuna) Sem a janela do jogo,** sai a tela inteira, com o motivo no índice.
    - **Na lista do Eduardo (item 13):** deixar o mouse fora da barra de apps do CSP antes de sair.

**O app do jogo** sobe para a 0.12.0.

## Emenda de 10/12 (pedido 58): a frenagem pelo que a curva pede, e o erro explicado

Os limites abaixo foram fixados depois de ver os números da volta de referência e o registro do engenheiro da sessão de hoje, e **antes** de abrir a telemetria das rodadas (o jogo estava aberto). O que for ajustado depois de ver as gravações entra numa nota datada nesta emenda.

### 1. A intensidade da frenagem

**O defeito.** A classe saía do pico de desaceleração da curva contra o pico da volta (decisões de 02/12 a tarde, item 12). Em toda freada de verdade a IA chega perto do limite de aderência: em 6 das 8 curvas com frenagem de Interlagos a razão passou de 85 % e todas saíram "forte". A Ferradura, onde a referência só tira 26 % da velocidade, deu 99 %. Havia ainda dois "forte" por padrão no código (sem o pico da volta e sem `acao`).

**A regra nova.** A classe é a fração da velocidade que a curva manda tirar, `(v na frenagem - v mínima) / v na frenagem`, só com velocidade (nenhum pedal da IA; ADR 0032, item 5):

| Fração | Classe |
|---|---|
| 40 % ou mais | forte |
| 30 % a 40 % | médio |
| 15 % a 30 % | leve |
| abaixo de 15 % | só um toque |

Sem velocidade, a frase é "freie", sem intensidade. **Nunca há classe por padrão.**

**Aliviar.** Se a referência ainda tem o freio apertado 10 m ou mais depois da entrada da curva, a frase manda "soltando aos poucos ao virar". O pedal diz onde ela solta, nunca com quanta força.

### 2. O erro do piloto

Nunca foi implementado: a volta com rodada saía da análise (item 1 desta decisão) e o retorno só media o ponto de frenagem.

**Detectar** (no quadro, com o piloto no volante):
- **rodada:** o ângulo entre o nariz e o movimento do carro em 45° ou mais, acima de 20 km/h;
- **saída de pista:** 3 rodas ou mais fora por 0,3 s ou mais;
- **traçado perdido:** na passagem, 0,5 s ou mais perdidos no trecho com o ápice ou a saída a 2,5 m ou mais da referência, sem rodada nem saída.

**A causa** é lida no instante em que o carro começa a escapar (o último quadro com menos de 8° antes do disparo): freio, acelerador, força lateral, velocidade na frenagem e ponto de frenagem, comparados com a última passagem limpa do piloto na curva (sem ela, com a referência).

**Dizer:** uma frase curta na fila do rádio, na frente. O rádio a fala na próxima janela dele.

**Repetir o erro muda a orientação.** Na segunda vez na mesma curva da sessão, a ficha passa a pedir uma classe a menos e o ponto de frenagem seguro do piloto (a última passagem limpa dele ou, sem ela, 20 m antes da referência), até 2 passagens limpas.

**A explicação.** A frase do erro termina com a técnica da curva. Com o carro parado por 10 s e ao menos uma volta contada no bloco, o debriefing sai sem esperar as `treinoVoltas` voltas (hoje contaram 5 de 13, e o bloco de 8 nunca fechou).

**Ajustes de 10/12, DEPOIS de ver as gravações** (o que está acima foi fixado antes). Os replays das sessões de 03/12 e de 10/12 mostraram quatro falhas, e as regras abaixo as corrigem. Elas foram escolhidas olhando para essas gravações, então os replays seguintes não são uma validação independente.
- Um erro dentro da freada de uma curva (de 20 m antes do ponto da referência até a saída) é dessa curva, mesmo que o ápice de uma curva de pé embaixo esteja mais perto. Sem isso, a rodada na freada do Bico de Pato saía como erro da Curva 9.
- Uma passagem com o carro de lado, fora da pista ou abaixo de 40 km/h não serve de passagem limpa nem gera aviso de traçado. Sem isso, saía "mínima 4 contra 83".
- Uma freada que começa com menos de 85 % da velocidade da referência não vira passagem limpa de comparação. Sem isso, saía "chegou 46 quilômetros por hora mais rápido que na sua volta limpa".
- Saída antes do ápice sem chegar 8 km/h mais rápido nem frear 10 m mais tarde não é "chegou rápido demais": o fato dito é que não foi isso.
- No debriefing, o "até passar limpo" de uma curva que já saiu da cautela vira "depois você passou limpo".
- Na cautela, o ponto passa a ser o da passagem limpa dele, mas sempre ao menos 20 m antes do da referência: na Junção, as passagens que frearam de 15 m antes até o ponto rodaram ou saíram em 6 de 11, e as que frearam mais cedo, em 0 de 29. E, quando a causa é o acelerador, o conselho sobre ele continua na frase junto da mudança.
- Com cautela, a frase "Mude" diz quantos metros mais cedo, porque o ponto novo pode ser dito por outro marco.
