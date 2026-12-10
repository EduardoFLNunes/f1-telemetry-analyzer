# Pedido 58 — o engenheiro explica o erro (relatório PARCIAL)

- **Pedido:** `docs/prompts/2026-12-09_58_engenheiro-explica-o-erro.md`
- **Branch:** `etapa/engenheiro-explica-o-erro`, a partir de `develop` (`7bb2a7e0`). Sem merge e sem envio.
- **Commits:** `d8fee03e` (o texto do pedido), `927e8928` (a emenda do ADR 0033 com os limites) e o commit deste relatório com o código.
- **Arquivos de handoff:** só este.
- **Datas:** as gravações da sessão ABBA saíram com 10/12 no relógio da máquina (o pedido fala em 09/12).

## Estado

O código e os testes estão escritos, **mas nada foi executado**: o `acs.exe` está aberto desde antes do começo desta sessão. Só a sintaxe foi conferida. A telemetria das rodadas (`player.jsonl`) **não foi aberta**.

## 1. Por que toda frenagem sai como "forte"

A classe vinha do **pico** de desaceleração da curva contra o pico da volta. A volta de referência é pilotada pela IA, que usa o freio a 0,99 em quase toda freada: o pico satura e não separa as curvas. Na volta de referência:

| Curva | v na frenagem → mínima (km/h) | quanto tira | pico (regra antiga) | antes | depois |
|---|---|---|---|---|---|
| S do Senna | 277 → 107 | 61 % | 100 % | forte | forte |
| S do Senna, 2ª | 131 → 117 | 11 % | 53 % | médio | só um toque |
| Descida do Lago | 270 → 133 | 51 % | 93 % | forte | forte |
| **Ferradura** | 236 → 175 | **26 %** | 99 % | **forte** | **leve** |
| Curva 7 | 191 → 92 | 52 % | 86 % | forte | forte |
| Pinheirinho | 124 → 97 | 22 % | 38 % | leve | leve |
| Bico de Pato | 181 → 83 | 54 % | 89 % | forte | forte |
| Junção | 221 → 112 | 49 % | 90 % | forte | forte, soltando aos poucos |

Havia ainda dois "forte" por padrão no código (`acao.classe` sem o pico da volta e `explicacao.textos_da_curva` sem `acao`). Os dois saíram.

**Registro de hoje (`2026-12-10_18-30-00`):** na Ferradura ele freou 34 a 50 m antes do ponto pedido (1904 m) nas voltas em que a medida saiu; na Junção, 10 a 40 m antes do ponto (3124 m). O engenheiro seguiu pedindo o ponto da IA. Se esse ponto é fazível para ele ainda depende da telemetria.

## 2. O que faltava sobre o erro

- **Nunca foi implementado.** A decisão do pedido 52 tira a volta com rodada da análise ("Trechos sem medida (volta incompleta, com rodada) ficam fora"). A volta com rodada só é descartada, e o motivo aparece na janela. O rádio só considera rodada uma curva que perdeu mais de 5 s.
- **O retorno** depois da curva só mede o ponto de frenagem. Sem a medida, ele fica calado (`motivo: sem a medida`; várias vezes na Ferradura hoje).
- **A explicação das curvas existe, mas nunca chegou a ele.** No nível iniciante o texto longo vai só para o debriefing, que sai a cada 8 voltas que contam. Contaram 5 (voltas 4, 7, 9, 10 e 12), e o registro não tem nenhuma linha de bloco nem de debriefing. É um defeito de desenho.

## 3. A correção (escrita, não testada)

- **Frenagem** (`acao.py`, `ficha.py`, `explicacao.py`): forte, médio, leve ou "só um toque" pela fração de velocidade que a curva tira; "soltando aos poucos ao virar" onde a referência segura o freio para dentro da curva.
- **Erro** (`incidente.py`, novo; `servico.py`): rodada (deriva de 45° ou mais), saída de pista (3 rodas) e traçado perdido, com a causa lida no instante em que o carro escapa e uma frase na frente da fila do rádio.
- **Erro repetido:** uma classe a menos e o ponto de frenagem da passagem limpa dele (sem ela, 20 m antes), até 2 passagens limpas.
- **Explicação:** a primeira frase do erro termina com a técnica da curva; com o carro parado por 10 s o debriefing sai sem esperar as 8 voltas.
- **Rádio** (`core/radio/servico.py`): passa o quadro inteiro para o engenheiro. O app do jogo não muda.
- **Testes:** `backend/tests/test_engenheiro_erros.py` (novo) e o auxiliar de `test_engenheiro.py`. Alguns testes antigos esperam "forte" em curvas que agora são "médio"; serão conferidos um a um ao rodar.

## Falta (com o jogo fechado)

1. Rodar o `pytest` e ajustar as expectativas antigas.
2. Abrir a telemetria de hoje e de 03/12: conferir o sinal da velocidade local, os limites do detector, o que ele fazia em cada rodada, e se o ponto da Ferradura e da Junção é fazível para ele.
3. Passar as gravações pelo detector e conferir as frases.
4. Escrever como testar no jogo.

## Atenção ao experimento

Instalar esta correção antes da retenção muda a condição "com o sistema" da ABBA. A decisão de quando trazer é do Eduardo. Nada foi tocado na pasta principal.
