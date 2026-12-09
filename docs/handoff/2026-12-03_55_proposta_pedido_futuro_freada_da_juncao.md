# Proposta de pedido futuro: o ponto de frenagem da Junção

- **Origem:** o Eduardo, no chat da sessão da Parte D do pedido 55, em 03/12 às 23h01: "Coloque esse pedido para um pedido futuro, a gente avaliar onde esse ponto de frenagem da junção."
- **Quem escreve o pedido:** o Cowork, com o número da vez. Este arquivo só guarda o assunto e o que já foi visto.
- **Nada foi mudado** no engenheiro, no rádio, na volta do modelo nem nas placas.

## O que o Eduardo notou

Na prática de 03/12 (`2026-12-03_22-32-32_vhe_interlagos`), o engenheiro disse várias vezes na Junção (C12): "freou 40 / 26 / 28 / 16 metros antes do ponto". Para o Eduardo, a reta da Junção não tem essa metragem antes da freada dele. Ele suspeita que o engenheiro mede a freada de outra curva (o Mergulho ou o Bico de Pato).

## O que já foi visto, só lendo (03/12, 22h45 e 22h58)

- **Onde o engenheiro busca a freada:** a partir da saída do trecho anterior, a C11 (`core.engenheiro.regras.inicio_da_busca_da_freada`). A freada é a primeira subida do freio de menos de 0,15 para 0,15 ou mais (`ml.comparison.evolution.braking_point`, `BRAKE_ONSET`).
- **Os números do ADR 0030 e do pedido 52** (`docs/handoff/2026-11-15_52_engenheiro-que-acompanha-a-volta_conferencia_da_volta_do_modelo.json`):
  - C11 (Mergulho): de 2758,1 a 3024,1 m. A volta do modelo não freia ali, só alivia;
  - C12 (Junção): de 3024,1 a 3262,1 m;
  - a placa de 100 fica em 3108,5 m e a de 50 em 3154,2 m;
  - a freada do modelo, o ponto do engenheiro e a marca no asfalto ficam em 3124,1 m.
- **No `player.jsonl` da prática (11 voltas gravadas):**
  - não há freio entre 2700 e 3000 m (só 4 amostras numa volta);
  - a primeira pisada, com o freio em 0,15 ou mais, cai entre 3083 e 3137 m, logo depois do pico de velocidade (cerca de 200 km/h);
  - o freio passa de 0,5 entre 10 e 33 m depois da primeira pisada;
  - em três voltas a primeira pisada veio depois do ponto do modelo.
- **Leitura provisória:** a medida é da própria Junção. Duas coisas explicam a diferença com a sensação do piloto:
  - o engenheiro conta o primeiro toque no pedal, e não a pisada forte;
  - 26 m a 200 km/h são cerca de 0,5 s.
- **O que falta confirmar:**
  - se a distância do jogo (`distanceAlongTrack`) e o `s` da geometria oficial batem na Junção. Pela gravação, a diferença é de alguns metros, e varia;
  - se a placa de 100 está de fato em 3108,5 m na pista (os marcos do pedido 52 vieram do mapa da pista).

## O que o pedido futuro poderia pedir

1. **Conferir no jogo, com uma volta de teste:**
   - a posição das placas de 100 e de 50 e a da marca no asfalto da Junção;
   - essas posições contra o `s` da geometria e a distância do jogo.
2. **Decidir o que conta como "freou":**
   - o primeiro toque (0,15 hoje), ou um limiar maior (0,5, por exemplo);
   - a mesma regra para todas as curvas, registrada em ADR.
3. **Rever o texto do retorno.** Hoje ele diz "X metros antes do ponto". Poderia dizer também em quanto tempo isso equivale, ou citar a placa ("você freou antes da placa de 100").
4. **Rever onde cai o lembrete da Junção.** O plano de 03/12 marca a fala em s = 2769 m, com cerca de 3,7 s, dentro do Mergulho.
