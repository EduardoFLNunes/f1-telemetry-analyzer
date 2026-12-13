# 13/12: linha L2 no Ctrl+I da pista original (pedido do Eduardo no chat)

Nao e um pedido numerado. Nada commitado, nada enviado.

## O que foi alterado
- Pasta do jogo (escrita a mao; os scripts de tools\pista_teste recusam isso):
  `content\tracks\vhe_interlagos\gp\ai\fast_lane.ai` = L2 (sha256 4e9f125094c08a95; original 36b57fd8d259755d).
- 6 arquivos de cache do CSP da pista ORIGINAL movidos para o backup (a autorizacao do ADR 0029 so cobria a copia teste_m1).
- Nada no codigo do projeto. O cache da pista do projeto continua 44AE485C.

## Backup e volta (rodar com o jogo fechado)
    powershell -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\backup-linha-interlagos-2026-12-13\restaurar.ps1

Obrigatorio ANTES: da ABBA do engenheiro, de qualquer sessao com a IA e de qualquer conta do pedido 60.
Enquanto a L2 estiver na pista, NAO abrir o backend do jeito normal nem o app instalado: a pista mudou,
e o backend refaria o cache da pista (fonte da geometria do ML) a partir da L2.

## Sessao de hoje
    powershell -ExecutionPolicy Bypass -File C:\Users\Dokas\Desktop\f1-sessao-L2\iniciar.ps1

Dados isolados em `Desktop\f1-sessao-L2\data` (gravacoes e registros nao entram no projeto, no coach nem nas contas).
Conferido em 13/12 11:01: backend subiu sem refazer o cache. Falta ver o engenheiro falar no jogo.

13/12, depois do teste: backend fechado a pedido; a L2 foi MANTIDA na pista original.
