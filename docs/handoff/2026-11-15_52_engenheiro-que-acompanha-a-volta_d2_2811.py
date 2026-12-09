"""Pedido 52, decisoes de 26/11, item 12: o teste das vozes, para o Eduardo escolher ouvindo.

* **as falas** (iguais em todas as vozes): a C04 nos tres niveis (os textos que o engenheiro prepara pela volta de
  referencia), o lembrete da C04, um retorno com numeros (a conferencia de 21/11 de uma frenagem 20 m antes do ponto),
  "Mantenha o delta nesta volta." e "Box, box, venha para os boxes para a análise.";
* **as vozes:** a Daniel (OneCore, a 1,4x, a de hoje) e as vozes pt_BR do Piper (os modelos em `data/radio/piper/`,
  fora do git), na velocidade normal e a 1,2x; a Azure so com `AZURE_SPEECH_KEY` e `AZURE_SPEECH_REGION` no ambiente
  (sem elas, a rodada da Azure fica de fora e a saida diz isso);
* **os audios:** `data/radio/[teste] vozes 28-11/<voz>/<fala>.wav` (fora da pasta do jogo e fora do git), sem a
  vinheta, pelo `core.radio.vozes` (o mesmo caminho do radio). Se uma voz falhar, a fala nao e gravada na Daniel no
  lugar dela: o erro vai para a saida.

Uso (na pasta backend): python <este arquivo> <saida.json> [--azure] [--so-azure]
"""
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, ".")
from core.assisted_analysis import volta_do_modelo as VM  # noqa: E402
from core.engenheiro import explicacao as E  # noqa: E402
from core.engenheiro import ficha as F  # noqa: E402
from core.engenheiro import marcos as M  # noqa: E402
from core.engenheiro import regras as R  # noqa: E402
from core.radio import vozes  # noqa: E402
from core.radio.analise import grade  # noqa: E402
from core.radio.janelas import carregar_geometria  # noqa: E402

SAIDA = Path(sys.argv[1])
COM_AZURE = "--azure" in sys.argv
REPO = Path("..").resolve()
PASTA_DO_RADIO = REPO / "data" / "radio"
DESTINO = PASTA_DO_RADIO / "[teste] vozes 28-11"

track = carregar_geometria(REPO)
L = float(track.length)
trechos = R.trechos_da_pista(track)
st = VM.como_volta_do_store(VM.encontrar([REPO], "vhe_interlagos"))
g = grade(st)
mc = M.encontrar([REPO], "vhe_interlagos")["marcos"]
pontos = M.pontos_de_referencia(mc)
curvas = [i for i, t in enumerate(trechos) if t.tem_curva]
k = next(i for i in curvas if trechos[i].nome == "C04")
t = trechos[k]
m = E.medidas_da_curva(g, track, trechos, k, F.lado_da_curva(track, t), mc)
tipo = E.tipo_da_curva(g, track, trechos, k)
kn = next((j for j in curvas if j > k), curvas[0])
seguinte = E._seguinte(E.tipo_da_curva(g, track, trechos, kn), R.numero_da_curva(trechos[kn].nome))
textos = E.textos_da_curva(m, R.numero_da_curva(t.nome), tipo, seguinte, L, pontos)
ficha = F.ficha_da_curva(k, {"grade": g, "tempoS": float(st["tempoS"])}, track, trechos, mc, pontos, None)
instrucao = F.instrucao_principal(ficha)
conf = R.conferir(instrucao, {"freada": float(ficha["sFreada"]) - 20.0}, L)
FALAS = {
    "1_C04_iniciante": textos["iniciante"],
    "2_C04_amador": textos["amador"],
    "3_C04_pro": textos["pro"],
    "4_lembrete_C04": ficha["lembrete"],
    "5_retorno_C04": F.fala_do_retorno(ficha, conf),
    "6_delta": "Mantenha o delta nesta volta.",
    "7_box": "Box, box, venha para os boxes para a análise.",
}
VOZES = ["daniel"]
for modelo in sorted((PASTA_DO_RADIO / "piper").glob("pt_BR-*.onnx")):
    VOZES += [f"piper:{modelo.stem}", f"piper:{modelo.stem}@1.2"]
azure = {"pedida": COM_AZURE, "variaveis": bool(os.environ.get("AZURE_SPEECH_KEY") and os.environ.get("AZURE_SPEECH_REGION"))}
if "--so-azure" in sys.argv:          # 28/11: so a Azure (as outras ja estavam gravadas)
    VOZES = []
if COM_AZURE and azure["variaveis"]:
    for nome in ("pt-BR-AntonioNeural", "pt-BR-FranciscaNeural"):
        VOZES += [f"azure:{nome}", f"azure:{nome}@1.2"]


def pasta_da_voz(voz):
    return DESTINO / voz.replace(":", "_").replace("@", "_a_")


saida = {"falas": FALAS, "azure": azure, "vozes": {}}
for voz in VOZES:
    item = {"duracaoS": {}, "geracaoS": {}, "erro": None}
    trocas = []
    for nome, texto in FALAS.items():
        destino = pasta_da_voz(voz) / f"{nome}.wav"
        destino.parent.mkdir(parents=True, exist_ok=True)
        inicio = time.perf_counter()
        try:
            dur = vozes.falar(texto, destino, voz, PASTA_DO_RADIO, vinheta_antes=False, registrar=trocas.append)
        except Exception as erro:
            item["erro"] = f"{type(erro).__name__}: {str(erro)[:200]}"
            break
        if trocas:                       # a voz falhou e a fala saiu na Daniel: nao vale para o teste
            item["erro"] = f"a voz falhou: {trocas[-1].get('motivo')}"
            destino.unlink(missing_ok=True)
            break
        item["duracaoS"][nome] = round(float(dur), 2)
        item["geracaoS"][nome] = round(time.perf_counter() - inicio, 2)
    item["totalS"] = round(sum(item["duracaoS"].values()), 2)
    saida["vozes"][voz] = item
    print(voz, item["totalS"], item["erro"] or "", flush=True)
SAIDA.write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
