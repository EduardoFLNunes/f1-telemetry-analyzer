# Pedido 58 — o engenheiro explica o erro (relatório)

- **Pedido:** `docs/prompts/2026-12-09_58_engenheiro-explica-o-erro.md`
- **Branch:** `etapa/engenheiro-explica-o-erro`, a partir de `develop` (`7bb2a7e0`). Sem merge e sem envio.
- **Commits:**
  - `d8fee03e` — Pedido 58: o texto do pedido (o engenheiro explica o erro)
  - `927e8928` — emenda do ADR 0033 com os limites, antes de abrir as gravações
  - `ebbc01e7` — a frenagem pelo que a curva pede e o erro explicado (então não testado), relatório parcial
  - `be65692a` — o que os replays mostraram, e os testes
  - o commit deste relatório
- **Arquivos de handoff:** este relatório e `2026-12-09_58_engenheiro-explica-o-erro_replay.py`.
- **Datas:** as sessões de "hoje" saíram com 10/12 no relógio da máquina (o pedido fala em 09/12).

## Estado

**PARCIAL: falta uma rodada de testes e replays, esperando o jogo fechar.**
- Testes do engenheiro e do rádio: 122 passaram antes da última mudança (o ponto da cautela 20 m antes).
- Suíte completa do backend: 1.153 passaram, 42 pulados, 1 falhou (um teste antigo da classe pelo pico, já reescrito e ainda não rodado) e 4 erros em `test_ml_service.py`, que este trabalho não toca (causa não conferida).
- **Trava descumprida sem querer:** uma segunda rodada da suíte começou com o jogo fechado, o `acs.exe` abriu às 20:05 e ela só foi encerrada por volta das 20:10. Eu conferia o jogo só antes de começar. Os replays dessa rodada não chegaram a começar.
- Leitura apenas: nenhum arquivo de `data/` da pasta principal foi escrito entre 19:40 e 20:02, quando os replays rodaram.

## 1. Por que toda frenagem saía como "forte"

A classe vinha do **pico** de desaceleração da curva contra o pico da volta. A volta de referência é pilotada pela IA, que usa o freio a 0,99 em quase toda freada. O pico satura e não separa as curvas. Havia ainda dois "forte" por padrão no código. O engenheiro não pede pressão de pedal: pede o ponto e a palavra.

| Curva | v na frenagem → mínima (km/h) | quanto tira | antes | depois |
|---|---|---|---|---|
| S do Senna | 277 → 107 | 61 % | forte | forte |
| S do Senna, 2ª | 131 → 117 | 11 % | médio | só um toque |
| Descida do Lago | 270 → 133 | 51 % | forte | forte |
| **Ferradura** | 236 → 175 | **26 %** | **forte** | **leve** |
| Curva 7 | 191 → 92 | 52 % | forte | forte |
| Pinheirinho | 124 → 97 | 22 % | leve | leve |
| Bico de Pato | 181 → 83 | 54 % | forte | forte |
| Junção | 221 → 112 | 49 % | forte | forte, soltando aos poucos |

### O ponto pedido é fazível para ele?

Passagens das cinco sessões em que ele chegou na freada com 85 % ou mais da velocidade da referência. "Rodou/saiu" é deriva de 45° ou mais, ou 3 rodas fora, em algum ponto da passagem.

| Onde ele freou, contra o ponto pedido | Ferradura (1904 m) | Junção (3124 m) | S do Senna |
|---|---|---|---|
| 30 m ou mais antes | 2 de 8 | 0 de 16 | 0 de 8 |
| 15 a 30 m antes | 0 de 3 | 0 de 13 | 0 de 8 |
| no ponto (de 15 m antes a 5 m depois) | 1 de 1 | **6 de 11** | 0 de 21 |
| mais tarde | — | — | 0 de 10 |

- **Junção:** o ponto é fazível, mas não com folga: 5 passagens limpas em 11 no ponto, contra 29 em 29 freando 15 m ou mais antes.
- **Ferradura:** ele quase nunca freou no ponto. Na única vez em velocidade, com 40 % de pedal, rodou. Costuma frear de 25 a 55 m antes, com 40 % a 95 % de pedal. **A amostra não permite dizer que o ponto é impossível.** Ela mostra que "forte depois da placa de 50" não é o que ele consegue fazer. Na sessão das 18-30, em várias voltas ele nem freou para a Ferradura (só tirou o pé).
- **S do Senna:** freia em reta, com 61 % da velocidade a tirar, e nenhuma rodada. Por isso "forte" funcionou ali. Na Ferradura a referência freia já com o carro virando (até 4,2 g laterais).

Isto é uma associação nos dados dele, não uma prova de causa.

## 2. Por que o engenheiro não dizia por que ele rodou

- **Nunca foi implementado.** A decisão do pedido 52 tira a volta com rodada da análise. O rádio só considerava rodada uma curva que perdia mais de 5 s.
- **O retorno** depois da curva só media o ponto de frenagem. Sem a medida, ficava calado.
- **A explicação das curvas existia e nunca chegou a ele** (defeito de desenho). No iniciante, o texto longo só saía no debriefing, a cada 8 voltas que contam. Na sessão das 18-30 contaram **5 de 13** (voltas 4, 7, 9, 10 e 12 do registro).

## 3. O que mudou

- **Frenagem:** forte, médio, leve ou "só um toque" pela fração de velocidade que a curva tira, e "soltando aos poucos ao virar" onde a referência segura o freio para dentro da curva.
- **Erro:** rodada, saída de pista e traçado perdido, com a causa lida no instante em que o carro escapa e uma frase na frente da fila do rádio.
- **Erro repetido:** uma classe a menos e o ponto da passagem limpa dele, sempre ao menos 20 m antes da referência, até 2 passagens limpas.
- **Explicação:** a primeira frase do erro termina com a técnica da curva. Parado por 10 s, o debriefing sai sem esperar as 8 voltas.
- O app do jogo não muda. Só o backend.

Os limites foram fixados no ADR 0033 antes de abrir as gravações. Cinco ajustes vieram **depois** de vê-las e estão anotados lá, com data. Os replays posteriores aos ajustes não são uma validação independente.

## 4. O que o engenheiro novo falaria

*(A preencher, rodada a rodada, depois da última rodada de replays.)*

## 5. Limites

- **Ainda não foi ouvido no jogo.**
- O engenheiro novo fala bem mais: numa sessão de 13 voltas podem sair mais de vinte falas novas, entre erros e traçado. Você disse que o antigo atrapalhava, então vale decidir se os avisos de traçado ficam.
- O debriefing de carro parado não confere se o carro está nos boxes: parado 10 s na pista depois de uma batida, ele sai, e pode ter mais de 15 itens.
- As causas são regras simples sobre freio, acelerador, força lateral e velocidade. Volante e escorregamento por roda não entram. "Confira o ponto em que você vira" é genérico.
- Uma batida (Curva do Sol, 23 g) sai como rodada.
- A mudança na segunda vez é sempre na freada, mesmo quando a causa foi o acelerador (o conselho sobre o pé direito continua na frase).
- A frase sai cerca de 2 s depois do erro, e o rádio ainda espera a janela dele.
- Não conferi se toda rodada que você teve foi detectada.

## 6. Como testar no jogo, depois da retenção

Não traga antes da retenção: a correção mudaria a condição "com o sistema" da ABBA.

1. Passada a retenção, peça para levar a branch `etapa/engenheiro-explica-o-erro` para `develop` e para a pasta principal.
2. Reinicie o backend como de costume. Não precisa rodar o `instalar.ps1`.
3. Na Ferradura, ouça "freie leve", não "forte".
4. Rode uma vez na Junção: depois de uns segundos deve vir "Junção: você rodou: ..." com o porquê.
5. Rode de novo no mesmo lugar: a frase deve começar o conselho com "Mude:" e pedir freada antes.
6. Passe limpo duas vezes: a orientação normal volta.
7. Pare o carro por 10 s com ao menos uma volta contada: o debriefing deve sair.
8. O que ele falou fica em `data\radio\<sessão>.engenheiro.jsonl`, nas linhas `erro do piloto`.
