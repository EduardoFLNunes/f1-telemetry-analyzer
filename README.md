# Automobilista Telemetria

Telemetria assistida para o **Assetto Corsa**, com o autódromo de **Interlagos** (`vhe_interlagos`) como pista de validação. Trabalho de Conclusão de Curso de Eduardo, entregue em 15/12/2026.

O sistema lê a telemetria do jogo em tempo real, grava as voltas, mede onde o piloto perde tempo em relação a uma volta de referência e devolve isso de três formas: telas de análise num aplicativo desktop, um **engenheiro de pista** que fala pelo rádio durante a volta e um app dentro do próprio jogo (CSP/Lua) com minimapa, replay das curvas e a lista dos boxes.

> **Versão 1.0** (fechada em 15/12/2026): o que foi entregue no TCC está na `main`. A V2.0 parte daqui; os pontos em aberto estão em [docs/backlog.md](docs/backlog.md).

## O que o sistema faz

- **Lê o jogo ao vivo.** Telemetria do carro do jogador pela memória compartilhada do Assetto Corsa e dos oponentes por UDP (`tools/assetto_opponents_exporter/`). Sem o jogo aberto o backend sobe e espera.
- **Reconstrói a pista.** A geometria (linha central, bordas, largura, curvatura, microssetores e as 14 curvas) vem dos arquivos do próprio jogo (`.kn5` e `fast_lane.ai`), e não de CSV nem da trajetória do piloto. Uma única geometria oficial vale para todo o sistema (ADR 0002).
- **Grava e reproduz.** Cada sessão e cada volta ficam em disco, com a origem da volta (humano, IA ou desconhecida, ADR 0014), e podem ser reproduzidas offline no mesmo mapa.
- **Coach pós-volta.** Compara a volta com uma referência e diz a diferença **medida** contra uma volta real, nunca um ganho prometido (ADR 0012). A referência padrão é a **volta do modelo**, uma linha gerada pelo Modelo 1 (ADR 0032); a opção é a melhor volta do próprio piloto.
- **Engenheiro de pista.** Analisa as voltas, escolhe os trechos com perda, avisa antes da curva pelo marco da pista (placa, zebra) e faz um resumo falado nos boxes. Cada fala só afirma o que foi medido (ADR 0027 e ADR 0033).
- **App dentro do jogo.** `tools/csp_app/radio_engenheiro/` é um app Lua do Custom Shaders Patch: janelas do rádio, do replay da curva e da grade da sessão (ADR 0020 e ADR 0021).
- **Aprendizado.** Offline, sobre as voltas gravadas: Modelo 1 (física do carro mais correção aprendida), Modelo 2 (erro, técnica e estilo do piloto) e a biblioteca de estilos (ADR 0017, 0023 e 0034).
- **Avaliação do efeito.** Protocolo para medir se o sistema melhora o piloto: série temporal da prática, efeito do sistema e efeito do engenheiro por delineamento ABBA (ADR 0035, 0036 e 0037).

## Resultados negativos que o projeto registra

Parte do trabalho não passou nos critérios que ele mesmo fixou antes de rodar. Isso está nos ADRs e no backlog:

- **Modelo 1 (M1)** reprovado em 0,5 s à frente: erra as curvas pela velocidade lateral (ADR 0022). A **M1 v2** também foi reprovada (ADR 0028).
- **LSTM geradora de traçado** reprovada na régua do ADR 0026; o modelo final é o sem a F1, salvo e marcado como reprovado, e nada o usa.
- **Experimento controlado** com o piloto suspenso: pediria milhares de voltas por condição (ADR 0016).
- **Sinal "não conclusivo" da M1** não funcionou (limitação registrada).

Ficaram como trabalho futuro: nova busca evolutiva e a M4, que dependem de uma M1 aprovada.

## Arquitetura

```
Assetto Corsa ── memória compartilhada ──┐
   │  └─ UDP dos oponentes ──────────────┤
   │                                      ▼
   │              Backend FastAPI (porta 8000) ── REST + WebSocket ──▶ Frontend React + Vite
   │               live · recording · radio · engenheiro                 (porta 5173)
   │               geometria · coach · coleta · leitura                        │
   │                    │                                                      ▼
   │                    ▼                                          Electron (app desktop)
   │            gravações e cache em disco
   │
   └── app Lua do CSP (radio_engenheiro) ◀── HTTP ── backend
```

Detalhes nos ADRs. O [ARCHITECTURE.md](ARCHITECTURE.md) descreve só as primeiras fases.

### Telas do aplicativo

| Tela | Para quê |
|---|---|
| Ao vivo | mapa, fantasma, rádio e comparação durante a volta |
| Volta | uma volta por microssetor e por curva, com o replay |
| Sessões | lista das sessões e voltas gravadas |
| Evolução | o piloto ao longo das sessões |
| Coleta | conferência das sessões que entram nos modelos |
| Sistema | diagnóstico do backend, do jogo e da qualidade dos dados |

## Estrutura do repositório

```
backend/                 FastAPI
  main.py, routers/      API (live, radio, coleta, leitura, recording, teste, ...)
  core/                  assetto_adapter, live, opponents, geometry/kn5, recording,
                         assisted_analysis (coach), engenheiro, radio, coleta, leitura,
                         data_quality, external_references (FastF1)
  ml/                    aprendizado offline (fora do executável)
    modelo_carro/        Modelo 1: física do carro e correção aprendida
    modelo2/             erro, técnica, estilo e biblioteca de estilos
    models/, optimization/, track/, features/, preprocessing/
  packaging/             build do executável (PyInstaller)
  tests/                 testes automatizados
frontend/                React 18 + TypeScript + Vite (src/aoVivo, volta, evolucao, pages)
desktop/                 Electron e instalador NSIS
tools/
  csp_app/               app Lua do jogo, instalar.ps1 e remover.ps1
  assetto_opponents_exporter/   exportador UDP dos oponentes
  pista_teste/           cópia da pista e trocas de linha para os testes
scripts/                 exportação de KN5, bordas da pista e referências do FastF1
docs/                    decisoes/ (ADRs), backlog.md, handoff/, prompts/, monografia/
data/                    dados locais, fora do git (ver abaixo)
```

## Como executar

Requisitos: Windows, **Python 3.9**, **Node.js 18+** e, para o app do jogo, o Assetto Corsa com o Custom Shaders Patch. O backend e o frontend também sobem em Linux e macOS, só para desenvolvimento.

### Backend e frontend (desenvolvimento)

```powershell
# backend
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
python backend/main.py          # http://localhost:8000  (docs em /docs)

# frontend, em outro terminal
cd frontend
npm install
npm run dev                     # http://localhost:5173
```

Acesse a interface por `localhost`: o Vite pode escutar só em `::1`, e `127.0.0.1` não responde. Para o aprendizado de máquina instale também `backend/ml/requirements.txt`; o PyTorch fica fora do executável de propósito.

### Aplicativo desktop

```powershell
cd desktop
npm install
npm run desktop:dev             # Electron carregando o Vite
npm run dist:win                # gera o instalador em versoes/ (Windows)
```

O instalador guarda os dados do usuário em `%APPDATA%\Automobilista Telemetria`. Passo a passo em [docs/phase12_desktop_packaging_plan.md](docs/phase12_desktop_packaging_plan.md).

### App dentro do jogo

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools\csp_app\instalar.ps1
```

Copia o `radio_engenheiro` só para `apps\lua` da pasta do jogo. Para tirar, `tools\csp_app\remover.ps1`. A voz do resumo só toca com a janela **Rádio** do jogo aberta.

### Modo de demonstração

```powershell
powershell -ExecutionPolicy Bypass -File .\iniciar_demonstracao.ps1
```

A IA do jogo dirige (Ctrl+C) e o app a trata como o piloto, só no que se vê. Gravações e capturas ficam em `data\demonstracao\`.

### Oponentes por UDP

Copie `tools/assetto_opponents_exporter/` para `<Assetto Corsa>/apps/python/ac_opponents_exporter/` e ative-o no jogo. Guia em [docs/phase12_assetto_plugin_setup.md](docs/phase12_assetto_plugin_setup.md).

## Testes

```powershell
python -m pytest backend/tests          # backend
cd frontend; npm test                   # Vitest
cd frontend; npm run typecheck
cd desktop; npm test
```

Na `main` de 21/12/2026 o backend deu **1159 passados, 42 pulados e 4 erros**. Os 4 erros vinham de arquivos de dados ignorados pelo git (cache da geometria e `data/ml/vehicle_envelope.json`) e sumiram ao copiá-los. Não há integração contínua; os testes rodam à mão.

## Dados que não estão no git

`data/` é quase todo ignorado: gravações (`data/recordings/`, dezenas de GB), artefatos do ML (`data/ml/`), cache da pista, a base externa de telemetria (`data/externo/`) e as linhas de teste do jogo (`data/pista_teste/`). Instaladores ficam em `versoes/`, também fora. Quem clonar o repositório não tem as gravações; os testes que dependem delas são pulados ou exigem os artefatos.

Cuidado ao subir o backend com a raiz no repositório: ele regrava o cache da geometria da pista, que é a fonte do ML. Para isolar, use a variável `AT_BACKEND_RUNTIME_ROOT`.

## Documentação

| Onde | O que tem |
|---|---|
| [docs/decisoes/](docs/decisoes/README.md) | os 38 ADRs (0001 a 0038): cada decisão, com contexto e consequências |
| [docs/backlog.md](docs/backlog.md) | pendências abertas, fechadas e trabalho futuro |
| [docs/monografia/](docs/monografia) | figuras do texto do TCC |
| `docs/handoff/` | um relatório por pedido |
| `docs/prompts/` | os pedidos numerados que guiaram o trabalho |
| [backend/ml/README.md](backend/ml/README.md) | o subsistema de aprendizado |
| [docs/modelo_fisico_m1.md](docs/modelo_fisico_m1.md), [docs/modelo2_tecnica_e_estilo.md](docs/modelo2_tecnica_e_estilo.md) | Modelo 1 e Modelo 2 |

`ARCHITECTURE.md`, `QUICKSTART.md`, `INDEX.md`, `CHANGELOG.md` e `BRANCH_STATUS.md` na raiz descrevem as primeiras fases (upload de CSV, Phase 15) e estão **desatualizados**. Valem os ADRs.

## Como o trabalho é conduzido

O repositório foi feito em duas frentes: o Claude Code implementa, e o Claude (Cowork) revisa e escreve os pedidos. As regras estão em [CLAUDE.md](CLAUDE.md): pedidos em `docs/prompts/AAAA-MM-DD_NN_<assunto>.md`, relatório de cada um em `docs/handoff/`, uma sessão de implementação por vez (ADR 0008) e nada enviado ao remoto sem pedido explícito.

Branches: `main` é a V1.0; `develop` acompanha a `main`; cada etapa nasce numa `etapa/<assunto>` e entra por merge.

## Tecnologias

**Backend:** FastAPI, Uvicorn, Pandas, NumPy, SciPy, DuckDB, Pydantic, FastF1 3.4.0, PyInstaller. **ML (offline):** PyTorch, scikit-learn. **Frontend:** React 18, TypeScript, Vite, Zustand, Recharts e Plotly. **Desktop:** Electron e electron-builder (NSIS). **Jogo:** Lua do Custom Shaders Patch.

## Contexto acadêmico

TCC sobre telemetria assistida e análise de desempenho em simulação automobilística. Cada afirmação do sistema vem de uma medida, e os critérios de aceitação de cada modelo foram fixados em ADR antes de rodar. Licença: ainda não definida.
