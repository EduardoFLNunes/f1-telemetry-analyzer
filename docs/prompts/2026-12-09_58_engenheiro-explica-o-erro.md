# Pedido 58 — o engenheiro explica o erro (diagnóstico e correção)

Pedido do Eduardo, feito no chat em 09/12 às 19h05, repassado a esta sessão. O texto abaixo é a mensagem recebida.

> Nota desta sessão: o relógio da máquina marca 10/12/2026 nas gravações desta sessão ABBA
> (`2026-12-10_18-13-16` e `2026-12-10_18-30-00`). Os nomes dos arquivos deste pedido seguem os que foram pedidos.

## Contexto (da sessão que abriu o pedido)

TCC de telemetria assistida no Assetto Corsa, Interlagos (`vhe_interlagos`, `rss_formula_rss_3_v6_2026`). O engenheiro de pista (pedido 52, versão 0.12.1) dá instruções por voz, bipes e marca no asfalto, com app Lua pelo CSP e backend FastAPI. As chaves nos blocos B são nível iniciante e escopo "inteira" (`data\radio\engenheiro_config.json`), e o registro de cada fala fica no arquivo `.engenheiro.jsonl` junto das gravações em `data\recordings`; as sessões de 03/12 e de 09/12 são as relevantes. O pedido 57 está medindo se o sistema ajuda o piloto (ABBA), então o sistema usado na sessão de hoje não pode mudar durante o experimento. O Eduardo defende o TCC nesta semana.

## Tarefa

Pedido 58 (do Eduardo, no chat, 09/12 às 19h05): diagnosticar e corrigir o engenheiro de pista. Responda em português. Siga o `CLAUDE.md`. Use a ferramenta `advisor` depois de se orientar e antes de escolher a abordagem, e de novo antes de dar o pedido por terminado.

**As palavras do Eduardo, ditas entre os blocos B1 e B2 da sessão ABBA** (a mensagem veio cortada no fim):

> "toda vez que o radio pede para freia, ele pede para freiar forte, e toda vez que freiei forte o carro rodou, tem um grave problema no radio, fiz 13 voltas e nao sei quantas contaram, quase desliguei o engenheiro porque estava me atrapalhando na ferradura e na junção, me ajudou muito no S do Senna, mas ali realmente é para freiar forte, alem disso o engenheiro nao me falou o porque eu rodei, isso TEM QUE TER, foi um dos pedidos, ele tem que explicar a curva, na ferradura ELE PEDE PARA FREIAR FORTE DEPOIS DA PLACA DE 50, TODA VEZ QUE FIZ ISSO EU RODEI!"

> "CADÊ O INSIGHT DE POR QUE O MEU CARRO RODOU, PQ EU SAÍ DA PISTA, POR QUE PERDI O TRAÇADO. O ENGENHEIRO TEM QUE TRAZER ESSAS INFORMAÇÕES. RODEI DIVERSAS VEZES NO MESMO PONTO E O ENGENHEIRO NÃO CONSEGUIU REALIZAR UMA ANÁLISE PARA ENTENDER POR QUE EU ESTOU RODANDO. ELE TEM QUE CONSEGUIR ANALISAR E ME PASSAR O PORQUÊ DE EU ESTAR ERRANDO NAQUELE PONTO."

> "PRECISO QUE [a sessão] REALIZE O DIAGNÓSTICO E A CORREÇÃO DE POR QUE O ENGENHEIRO SÓ MANDA FREIAR FORTE, POR QUE ELE NÃO ESTÁ COM UM ALGORITMO QUE IDENTIFIQUE POR QUE O PILOTO ESTÁ ERRADO E PASSE A INSTRUÇÃO PARA ELE, QUE ELE EXPLIQUE MELHOR CERTAS CURVAS, COMO CURVA EM QUE SE DEVE TIRAR O P[é]"

## O que entregar

1. **Diagnóstico, com evidência:** por que toda instrução de frenagem sai como "freie forte". Veja na Ferradura e na Junção o ponto, a intensidade e a pressão de freio que o engenheiro pede, o que a volta de referência (ADR 0032) realmente faz ali e o que o Eduardo fez nas voltas em que rodou. Confira se o ponto pedido (depois da placa de 50) é fisicamente fazível para ele ou só para a IA do jogo, que freia diferente. Compare com o S do Senna, onde funcionou.
2. **Diagnóstico do que falta:** o que o engenheiro faz hoje quando o piloto roda, sai da pista ou perde o traçado, por que não explicou nada, e o que o pedido 52 (`docs/prompts` e `docs/handoff` dele) prometia sobre isso. Diga se é defeito ou se nunca foi implementado.
3. **Correção:** (a) a instrução de frenagem proporcional ao que a curva pede (forte, leve, só tirar o pé, aliviar progressivamente), nunca "forte" por padrão; (b) a análise do erro por curva (rodada, saída de pista, perda de traçado): a causa a partir da telemetria (ponto e pressão de freio, velocidade de entrada, soltura do freio, volante, acelerador, escorregamento), dita ao piloto em frase curta e na hora certa, e com erro repetido no mesmo ponto mudando a orientação; (c) a explicação das curvas que pedem técnica diferente. Testes para tudo, usando as gravações dele só para leitura.
4. **Relatório** em `docs/handoff/2026-12-09_58_engenheiro-explica-o-erro_relatorio.md`, e o texto do pedido (esta mensagem) em `docs/prompts/2026-12-09_58_engenheiro-explica-o-erro.md`, como primeiro commit.

## Travas, porque ele está dirigindo o experimento agora (blocos B2 e A2, e a retenção pelo menos 24 h depois)

- Trabalhe só na sua pasta de trabalho, em branch própria a partir de `develop` (confira). A pasta principal `C:\Users\Dokas\Desktop\f1-telemetry-analyzer` é só de leitura: o backend e o app do jogo que ele está usando saem dela. As pastas -47, -48, -53, -55 e -57 não são mexidas.
- Não faça merge, não envie nada ao remoto, não rode `instalar.ps1` nem `remover.ps1`, não toque na pasta do jogo nem na da pista, não mate nem reinicie processos que não são seus, não abra nada na porta 8000.
- Não mude o `data\radio\engenheiro_config.json` nem qualquer dado da pasta principal. Não apague, mova nem copie gravações para dentro do git.
- Com o `acs.exe` aberto, só leia e escreva código: pytest e contas pesadas só com o jogo fechado (confira antes de cada um).
- Se subir o backend depois, use `AT_BACKEND_RUNTIME_ROOT` para não regravar `data/cache/tracks`.
- Não instale nem atualize pacotes. Uma sessão de implementação por vez (ADR 0008).
- Não calcule resultados da ABBA nem escreva nada do pedido 57.

A correção só entra na pasta principal ou em `develop` quando o Eduardo pedir. Diga no relatório como ele vai testar no jogo.
