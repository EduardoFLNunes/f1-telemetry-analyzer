# Pedido 60: o Modelo 1 atrás de uma volta mais rápida

- **Data:** 12/12/2026, 21h05
- **De:** Eduardo, no chat (o texto foi montado pelo Code a partir da conversa; a citação é a dele)

## O que o Eduardo disse

> "irei rodar o engenheiro agora comigo dirigindo [...] ao mesmo tempo vamos rodar o modelo 1 para tentar gerar uma volta mais rápida, vamos tentar chegar nos 2s de ganho"

## O que fazer

1. **Enquanto ele dirige, sem computação pesada:** ler e planejar. O diagnóstico de onde há folga (a linha, os pontos de frenagem, a velocidade mínima, o acerto), as opções, o custo de cada uma em tempo de máquina e o que o simulador do projeto pode e não pode prever. Dizer com evidência quanto é plausível, sem forçar os 2 s.
2. **Este texto e um ADR** com a meta, o critério e como o resultado será medido no jogo, registrados antes de qualquer conta nova.
3. **A computação só começa com o jogo fechado.** O `acs.exe` é conferido antes de cada conta e durante as longas.
4. **O teste no jogo é do Eduardo.** O Code entrega o roteiro e não roda nada na pasta do jogo.

## O ponto de partida

A melhor volta do projeto é a L2, **1:24,552** (pedido 50; ADRs 0031 e 0032). A melhor volta válida da IA do jogo nessa pista era 1:24,829. Um resultado novo do Modelo 1 só entra na monografia se medido no jogo, com o critério registrado antes. A entrega é em 15/12.

## Travas

- Branch própria a partir de `develop`. A pasta principal é só de leitura; as pastas -47, -48, -53, -55, -57 e -59 não são mexidas.
- Nada ao GitHub sem pedido do Eduardo. Sem instalar pacotes.
- Não tocar na pasta do jogo nem na da pista. A cópia da pista de teste e a linha no jogo só com autorização dele, e o `tools\pista_teste\` só roda se ele mandar.
- Não mudar a volta de referência do app nem o `data\radio`: a referência muda o engenheiro e invalidaria o experimento de hoje.
