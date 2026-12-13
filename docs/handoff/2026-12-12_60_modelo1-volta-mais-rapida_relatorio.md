# Relatório do pedido 60: o Modelo 1 atrás de uma volta mais rápida

- **Pedido:** `docs/prompts/2026-12-12_60_modelo1-volta-mais-rapida.md`
- **Situação:** a L3 está montada; **o teste no jogo não foi feito** (é com você).
- **Branch:** `etapa/modelo1-l3`, a partir de `develop` (`155bca88`). Sem merge e sem envio.
- **Commits:**
  - `f8cf8377` Pedido 60: o texto do pedido e o ADR 0038 (a L3 e o teste dela contra a L2), antes de qualquer conta;
  - `dbb96db6` Pedido 60: a L3 (a L2 com a C4 da C09 a C11) montada pela regra do ADR 0038, a troca da linha e os testes;
  - `6bddd18b` Pedido 60: o relatorio e o roteiro do teste da L3 (nao dirigido);
  - `ed3e1512` Pedido 60: o resultado da L3 corrigido (o JSON e a conferencia L2/L3, provado em fumaca) e a leitura pelo teste da L2;
  - depois dele, só o commit que põe este hash aqui.
- **Arquivos de handoff** (`docs/handoff/2026-12-12_60_modelo1-volta-mais-rapida…`): `_relatorio.md`, `_roteiro.md`, `_l3.json` e `_testes.txt`.

## Em uma frase

**2 s não têm caminho; montei uma L3 que no papel ganha 0,17 s da L2, mas, pelo teste da própria L2, o esperado é perto de zero, e eu não a rodaria.**

## Quanto é plausível

- **A L2 hoje:** melhor volta 1:24,552; mediana 0,121 s abaixo dos C0 vizinhos.
- **Teto grosseiro das linhas já testadas** (a melhor de cada trecho, somada): cerca de −0,64 s contra o C0, ou uns 0,5 s além da L2. Ele mistura dois testes e favorece o acaso. A L1 mostrou o quanto isso engana: teto de −0,46 s, e no jogo +0,44 s.
- **Onde a L2 perde:** C10 (+0,29 s), C01 (+0,10), C02 (+0,06), C14 e a chegada (+0,03 cada).
- **O simulador não serve para decidir:** ele previu a L2 2,3 s mais rápida e ela foi 0,12 s. Na C10, na C04, na C07 e na C08 a calibração zerou o peso dele, porque apontava para o lado errado.
- **Frenagem e velocidade mínima** são da IA, pelo raio da linha; o Modelo 1 decide só a linha.
- **Acerto do carro:** o simulador não o representa, e ele mudaria a IA e o C0 juntos. Não seria ganho do Modelo 1.

As opções e o custo de cada uma estão no ADR 0038. Em máquina, todas são baratas (a busca da L2 levou 150 s; a L3, 14 s). O caro é o seu tempo no jogo: cerca de 1h30.

## A L3

A L2 com a C4 da **C09 à C11**; o resto é a L2.

| trecho | L2 contra o C0 | C4 contra o C0 |
|---|---:|---:|
| C09 | −0,080 | −0,125 |
| C10 | +0,293 | +0,255 |
| C11 | +0,031 | −0,050 |
| **soma** | **+0,244** | **+0,080** |

- **Ganho no papel: 0,17 s.** Não é previsão: a escolha foi feita depois de ver os tempos, e a maior parte vem da C11.
- **Pelo mesmo teste da L2, o ganho quase some** (leitura feita depois da montagem, só relatada):
  - a L1 usou a C4 na C09 naquele teste e deu −0,061 s, contra −0,080 da L2. A troca custaria uns 0,02 s ali, e não ganharia 0,045 (a L1 tinha uma emenda de 4 m logo depois);
  - a C4 da C10 e da C11 nunca rodou naquele teste, e na C11 o ganho da C3 encolheu de −0,064 para −0,014;
  - o mais provável é a L3 ficar entre uns **−0,06 e +0,02 s** da L2.
- **A L3 não resolve a perda da C10.** A C2 é boa ali (+0,04), mas a emenda não pode: na C08/C09 ela fica a 5,40 m da L2, e na C09/C10 a 2,21 m (o limite é 1,0 m).
- **Emendas:** duas, com as linhas a 0,07 m e 0,12 m uma da outra.
- **Restrições, corredor e forma:** dentro, sem reparo.
- **Afastamento da L2:** 95% dos pontos a até 0,61 m; no máximo 2,25 m.
- **Arquivo:** `data\pista_teste\linhas\L3\fast_lane.ai` (nesta pasta de trabalho, fora do git), sha256 `65ea723e…`. A velocidade e os pedais são os do original, como nas outras linhas.

## O critério (ADR 0038, registrado antes da montagem)

- Blocos **C0, L2, L3, L2, C0**, com a IA.
- **A L3 é mais rápida** só se o IC de 95% da diferença das medianas contra os dois blocos de L2 ficar todo abaixo de zero, e a mediana dela for menor que a de cada bloco.
- **O menor ganho que o teste confirma é de uns 0,15 a 0,2 s.** O esperado é perto de zero, então o mais provável é "não confirmado".
- A referência só troca se a L3 passar no critério, a melhor volta dela for igual ou menor que a melhor de cada bloco de C0 e menor que 1:24,552, e você mandar.

## Minha recomendação

**Não rodar o teste da L3.** São 1h30, a três dias da entrega, e é muito improvável que ele confirme alguma coisa. A monografia já tem a L2. Se você quiser rodar assim mesmo, ou mudar a regra antes (por exemplo, usar só diferenças do teste 50, o que hoje deixaria quase sem troca possível), a decisão é sua.

Rodar mais voltas da própria L2 provavelmente baixaria a melhor volta, só por haver mais tentativas. Isso não é ganho do modelo, e não entra como tal.

## O que foi feito no código

- `backend/ml/pista_teste/l3.py` (a escolha e o veredito) e `backend/ml/scripts/l3.py` (`montar` e `resultado`).
- `registro.py` e `trocar_linha.ps1` aceitam a L3 (o manifesto é o `linha_l3.json`).
- Um teste antigo usava "L3" como condição desconhecida; passou a usar "L9".
- **Testes:** 49 passaram, nos três arquivos ligados a esta mudança. **A suíte inteira não foi rodada.**
- **O `resultado` rodou de ponta a ponta numa prova de fumaça**, com blocos falsos sobre as sessões do pedido 50, sem ler a pasta do jogo. Os números dela não valem. Antes, ele quebraria ao gravar o JSON, e a conferência entre a L2 e a L3 ligava pontos distantes; os dois foram corrigidos.
- O teste antigo que recusa `-Condicao L3` continua passando, mas agora só porque falta o `linha_l3.json`.

## Cuidados e limitações

- **As contas rodaram entre 21h13 e 21h22, com o `acs.exe` fechado** em cada conferência. O backend da pasta principal estava aberto. Não havia nenhuma gravação de 12/12 na pasta principal às 21h16, então nenhuma conta coincidiu com um bloco gravado ali.
- **Li, sem escrever,** a pasta principal (`data\ml`, `data\cache\tracks`) e a `-47` (`data\linha_do_projeto`, `data\pista_teste`), e copiei para a minha pasta de trabalho.
- Não toquei na pasta do jogo, na da pista, no `data\radio` nem na volta de referência do app. Nada foi instalado nem enviado.
- **Se for rodar o teste, não arquive esta sessão nem apague a pasta de trabalho** antes do resultado: o `registro.csv` dos blocos fica só nela, fora do git, e não dá para refazer.
- **O ADR 0038 ainda não tem a sua aprovação.** A regra e os números são meus; você pode mudá-los antes do teste.
