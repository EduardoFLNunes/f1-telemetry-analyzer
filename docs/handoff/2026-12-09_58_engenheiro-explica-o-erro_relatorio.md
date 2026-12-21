# Pedido 58 — o engenheiro explica o erro (relatório)

- **Pedido:** `docs/prompts/2026-12-09_58_engenheiro-explica-o-erro.md`
- **Branch:** `etapa/engenheiro-explica-o-erro`, a partir de `develop` (`7bb2a7e0`). Sem merge e sem envio.
- **Commits:**
  - `d8fee03e` — o texto do pedido
  - `927e8928` — emenda do ADR 0033 com os limites, antes de abrir as gravações
  - `ebbc01e7` — a frenagem pelo que a curva pede e o erro explicado (então não testado)
  - `be65692a` — o que os replays mostraram, e os testes
  - `51820313` — o ponto da cautela ao menos 20 m antes (então não testado)
  - `3f6fe767` — relatório parcial
  - `95bb1e5e` — "Mude" diz quantos metros mais cedo; testado, replays refeitos
  - `17532196` — o relatório final
  - `026680c2` — o merge em `develop` (pasta `-53`), **sem conflito**; `6735d8ac` — o merge do relatório da entrega
  - Pasta principal, em `etapa/engenheiro`: `99d4e39c`, `6bc80c82` e `a39398cd`. São cherry-picks, por isso os hashes diferem dos da branch. Quando `etapa/engenheiro` chegar a `develop`, as mudanças do pedido 58 aparecem duas vezes com o mesmo conteúdo; não se espera conflito.
  - o commit desta atualização
- **Arquivos de handoff** (`docs/handoff/2026-12-09_58_engenheiro-explica-o-erro…`): `_relatorio.md`, `_falas-por-rodada.md`, `_replay.py`, `_replay.json`, `_pytest.txt`, `.patch`.
- **Datas:** as sessões de "hoje" saíram com 10/12 no relógio da máquina (o pedido fala em 09/12).

## Estado

Corrigido e testado fora do jogo. **Ainda não foi ouvido no jogo.**

- Engenheiro, rádio, nomes e ação: 138 testes passaram e 1 foi pulado.
- Suíte completa do backend (antes das duas últimas mudanças): 1.153 passaram, 42 pulados, 1 falha (teste antigo da classe pelo pico, já reescrito e passando) e 4 erros em `test_ml_service.py`. Esses 4 são do ambiente: falta `data/cache/tracks` nesta pasta de trabalho.
- **Trava descumprida sem querer:** o `acs.exe` abriu às 20:05, durante a suíte completa, que só encerrei por volta das 20:10. Eu conferia o jogo só antes de começar. Nos replays seguintes o jogo estava fechado.
- Pasta principal só lida: os replays gravam em pasta temporária.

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

Passagens das cinco sessões em que ele chegou na freada com 85 % ou mais da velocidade da referência. Cada célula é "rodou ou saiu / passagens".

| Onde ele freou, contra o ponto pedido | Ferradura (1904 m) | Junção (3124 m) | S do Senna |
|---|---|---|---|
| 30 m ou mais antes | 2 / 8 | 0 / 16 | 0 / 8 |
| 15 a 30 m antes | 0 / 3 | 0 / 13 | 0 / 8 |
| no ponto (15 m antes a 5 m depois) | 1 / 1 | **6 / 11** | 0 / 21 |
| mais tarde | — | — | 0 / 10 |

- **Junção:** o ponto é fazível, mas sem folga: 5 passagens limpas em 11 no ponto, contra 29 em 29 freando 15 m ou mais antes.
- **Ferradura:** **não dá para dizer se o ponto é impossível.** Ele quase nunca pisou no freio ali. A única passagem "no ponto" tinha o freio em 0,11 quando o carro rodou: ele tirou o pé, não freou forte. Ele costuma frear de 25 a 55 m antes, com 40 % a 95 % de pedal. Na sessão das 18-30, em várias voltas nem freou.
- **S do Senna:** freia em reta, com muita velocidade a tirar, e nenhuma rodada, mesmo no ponto e com 100 % de pedal. Por isso "forte" funcionou ali. Na Ferradura a referência freia já com o carro virando (até 4,2 g laterais).

Isto é uma associação nos dados dele, não uma prova de causa.

## 2. Por que o engenheiro não dizia por que ele rodou

- **Nunca foi implementado.** A decisão do pedido 52 tira a volta com rodada da análise. O rádio só considerava rodada uma curva que perdia mais de 5 s.
- **O retorno** depois da curva só media o ponto de frenagem. Sem a medida, ficava calado.
- **A explicação das curvas existia e nunca chegou a ele** (defeito de desenho). No iniciante, o texto longo só saía no debriefing, a cada 8 voltas que contam. Na sessão das 18-30 contaram **5 de 13**.

## 3. O que mudou

- **Frenagem:** forte, médio, leve ou "só um toque" pela fração de velocidade que a curva tira, e "soltando aos poucos ao virar" onde a referência segura o freio para dentro da curva.
- **Erro:** rodada, saída de pista e traçado perdido, com a causa lida no instante em que o carro escapa e uma frase na frente da fila do rádio.
- **Erro repetido:** uma classe a menos e o ponto da passagem limpa dele, sempre ao menos 20 m antes da referência, com os metros ditos, até 2 passagens limpas.
- **Explicação:** a primeira frase do erro termina com a técnica da curva. Parado por 10 s, o debriefing sai sem esperar as 8 voltas.
- Só o backend muda. O app do jogo não.

Os limites foram fixados no ADR 0033 antes de abrir as gravações. Os ajustes feitos **depois** de vê-las estão anotados lá, com data. Os replays posteriores não são uma validação independente.

## 4. O que o engenheiro novo falaria

Cada episódio foi lido da gravação e casado com a fala. A tabela é a da sessão das 18-30, a de 13 voltas da sua queixa. As outras sessões de hoje e as de 03/12 estão, com as frases inteiras, em `_falas-por-rodada.md`: **todas as rodadas têm fala**. Isto confere que o engenheiro não deixou episódio sem fala, não que os critérios peguem toda rodada.

| Tempo | Onde | Causa que ele ouve | O que ele pede |
|---|---|---|---|
| 3:14 | Ferradura, saída | saiu antes do ápice, sem chegar mais rápido nem frear mais tarde | conferir o ponto de virar; freie leve depois da placa de 50 |
| 3:48 | Junção | freando forte com o carro virando | soltar o freio aos poucos |
| 5:09 | Curva 7 | saiu antes do ápice, mesmo caso | conferir o ponto de virar |
| 5:32 | Bico de Pato | freando forte com o carro virando | soltar o freio aos poucos |
| 5:54 | Junção, 2ª vez | o mesmo | freie médio antes da placa de 100, 20 m mais cedo |
| 6:05 | — | nada: é a volta para a pista depois da rodada | — |
| 8:44 | Curva 7, 2ª | freando forte virando; 20 m depois da volta limpa | freie médio, 20 m mais cedo |
| 9:17 | Mergulho | acelerou antes de desvirar o volante | acelerar aos poucos |
| 10:44 | Bico de Pato, 2ª | freando forte virando | freie médio, 20 m mais cedo |
| 14:12 | Curva do Sol | o carro escapou no meio da curva | entrar mais devagar |
| 15:18 | Pinheirinho, saída | chegou rápido demais | frear mais cedo |
| 18:28 | Bico de Pato, 3ª | a traseira escapou na freada | freie médio, 20 m mais cedo |
| 22:34 | Descida do Lago | abriu demais na saída; freou 20 m depois da volta limpa | entrar mais devagar e virar antes de acelerar |
| 23:45 | Junção, 3ª | a traseira escapou na freada; 15 m depois da volta limpa | freie médio, 20 m mais cedo |
| 26:49 | Mergulho, 2ª | acelerou antes de desvirar | acelerar aos poucos |

## 5. Limites

- **A frase da Ferradura (3:14) responde pouco.** Na saída de pista, a causa é lida quando as rodas saem, e o deslize durante a freada fica de fora.
- Em 5:09 o carro saiu e depois rodou; ele chama de saída de pista.
- As causas são regras simples sobre freio, acelerador, força lateral e velocidade. Volante e escorregamento por roda não entram.
- Uma batida sai como rodada.
- O engenheiro novo fala bem mais: numa sessão de 13 voltas podem sair mais de vinte falas novas, entre erros e traçado. Você disse que o antigo atrapalhava, então vale decidir se os avisos de traçado ficam.
- O debriefing de carro parado não confere se o carro está nos boxes. Parado 10 s na pista, ele sai, e pode ter mais de 15 itens.
- Um marco da pista pode confundir ("40 metros depois do começo da zebra à esquerda"). Por isso a frase diz quantos metros mais cedo.
- A frase sai cerca de 2 s depois do erro, e o rádio ainda espera a janela dele.

## 6. Entrega (11/12) e como testar no jogo

A retenção do pedido 57 foi dirigida em 11/12 (21h10 a 21h32), e o Eduardo mandou levar a correção.

**O que foi feito, na ordem:**
1. Conferido: `acs.exe` fechado, sem `uvicorn` e, depois de esperar o pytest do pedido 57 (pid 18620, desde 21:40) acabar, sem nenhum outro `pytest`.
2. As suítes do engenheiro, do rádio e dos nomes na minha branch: 138 passaram, 1 pulado.
3. **`develop`** (pasta `-53`, antes na minha lista de pastas intocáveis, aberta pela mesma sessão que a criou): `git merge --no-ff`, commit `026680c2` ("Merge do pedido 58: …"), como os merges anteriores. As mesmas suítes em `develop`: 138 passaram, 1 pulado.
4. **Pasta principal**, `etapa/engenheiro`, que **não mudou de branch**: `etapa/engenheiro` (`f0b0c00f`) está dentro de `develop`, mas passar a pasta para `develop` levaria 65 commits de outros pedidos (47, 53, 55…). Por isso apliquei só os 8 commits do pedido 58 com `cherry-pick` numa branch temporária sobre `f0b0c00f`, testei essa árvore (138 passaram, 1 pulado) e fiz `merge --ff-only`. A branch foi a `99d4e39c`. Nada foi enviado ao remoto.
5. A branch temporária `tmp/58-sobre-52` fica local, só como apoio.

Só os arquivos que o pedido 58 muda são iguais em `f0b0c00f` e em `develop`. **A pasta principal continua com a árvore do pedido 52, sem os 65 commits dos pedidos 47, 53 e 55 que `develop` tem.**

**O Eduardo, para testar** (o `instalar.ps1` **é** necessário: conferi só leitura e o app `radio_engenheiro` não está em `D:\SteamLibrary\steamapps\common\assettocorsa\apps\lua`):
1. Com o jogo fechado, na pasta principal:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1 -PastaDoJogo "D:\SteamLibrary\steamapps\common\assettocorsa"
   ```
2. Se o backend já estiver rodando, feche e suba de novo, na pasta principal e **sem** `AT_ENGENHEIRO=desligado` (esse valor é só do "sem retorno" da ABBA):
   ```powershell
   .venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend
   ```
   As chaves do engenheiro e o `engenheiro_config.json` ficam como estão.
3. A primeira partida não deve ser mais lenta: conferi as listas `INVENTORY_CODE` e `STORE_CODE` de `backend/ml/data/session_cache.py` inteiras e só têm arquivos de `ml/`, nenhum do engenheiro nem do rádio.
4. Na Ferradura, ouça "freie leve", não "forte".
5. Rode uma vez na Junção: depois de uns segundos deve vir "Junção: você rodou: …" com o porquê.
6. Rode de novo no mesmo lugar: deve vir "Mude: …, 20 metros mais cedo que o normal".
7. Passe limpo duas vezes: a orientação normal volta.
8. Pare o carro por 10 s com ao menos uma volta contada: o debriefing deve sair.
9. O que ele falou fica em `data\radio\<sessão>.engenheiro.jsonl`, nas linhas `erro do piloto`.

## 7. Decisão do Eduardo: os avisos de traçado perdido

Não há chave, e nada foi mudado. Para tirá-los, apague o `elif desde_a_linha: self._conferir_o_tracado(k)` em `backend/core/engenheiro/servico.py` (linhas 1049-1050). Para falar menos, aumente `VOLTAS_ENTRE_AVISOS_DE_TRACADO = 2` (linha 64).
