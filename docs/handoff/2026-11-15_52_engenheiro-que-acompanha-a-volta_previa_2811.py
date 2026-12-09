"""Pedido 52, D.2 das decisoes de 26/11: a previa fora do jogo da janela "Engenheiro" do app do jogo 0.11.0, com o
debriefing de uma rodada da D.1 (o rádio fora do tempo real): a volta de delta (a orientacao, o delta ao vivo contra o
alvo e a lista) e os boxes (a orientacao, o "Abrir no app" e a lista).

O app Lua nao roda fora do jogo: a previa repete o desenho de `eng.desenharODebriefing` (as posicoes, as fontes, as
cores do `CORES` do app e o corte das linhas) num SVG. O delta ao vivo e um exemplo (+6,4 s; a volta lenta comeca em
+5,0 s e o alvo e +8,0 s).

Uso: python <este arquivo> <saida da D.1 (.json)> <saida.html>
"""
import html
import json
import math
import sys
from pathlib import Path

ENTRADA, SAIDA = Path(sys.argv[1]), Path(sys.argv[2])
COR = {"painel": "rgba(8,9,11,0.62)", "vermelho": "#e10600", "texto": "#f2f4f5", "apoio": "#b8c2cc",
       "fraco": "#8c979f", "ganho": "#6f9bff", "perda": "#ffa24a", "botao": "rgba(17,18,20,0.92)"}
W, H = 560, 240


def texto(x, y, t, tamanho, cor):
    return (f'<text x="{x}" y="{y + tamanho}" font-size="{tamanho}" fill="{cor}" font-family="Segoe UI">'
            f'{html.escape(t)}</text>')


def corte(t, limite):
    return t if len(t) <= limite else t[:limite - 1] + "…"


def decimal(v, casas=1):
    return f"{v:.{casas}f}".replace(".", ",")


def janela(db, tipo, dif=6.4, alvo=8.0, volta_lenta=5.0, feitas=0, x=5):
    partes = [f'<rect x="0" y="0" width="{W}" height="{H}" rx="10" fill="{COR["painel"]}"/>',
              f'<rect x="0" y="0" width="6" height="{H}" rx="3" fill="{COR["vermelho"]}"/>',
              texto(20, 8, "ENGENHEIRO", 13, COR["vermelho"])]
    pe = 26
    fundo = H - pe - 4
    # as chaves no pe da janela (eng.desenharAsChaves)
    bx = 20
    for rotulo in ("ligado", "nível: amador", "volta inteira", f"bloco {feitas} de {x} · recomeçar", "±"):
        w = len(rotulo) * 6.2 + 12
        partes.append(f'<rect x="{bx}" y="{H - 22}" width="{w:.0f}" height="16" rx="3" '
                      f'fill="{COR["vermelho"] if rotulo == "ligado" else COR["botao"]}"/>')
        partes.append(texto(bx + 6, H - 21, rotulo, 11, COR["texto"]))
        bx += w + 6
    y = 30
    orientacao = "Mantenha o delta nesta volta." if tipo == "delta" else "Box, box, venha para os boxes para a análise."
    partes.append(texto(20, y, orientacao, 16, COR["vermelho"]))
    y += 24
    if tipo == "box":
        rotulo = f"Abrir no app · volta {db.get('volta')}"
        w = len(rotulo) * 6.2 + 12
        partes.append(f'<rect x="20" y="{y}" width="{w:.0f}" height="16" rx="3" fill="{COR["botao"]}"/>')
        partes.append(texto(26, y + 1, rotulo, 11, COR["texto"]))
        y += 24
    else:
        cor = COR["ganho"] if dif >= volta_lenta else COR["perda"]
        partes.append(texto(20, y, f"delta +{decimal(dif)} s  ·  alvo +{decimal(alvo)} s", 20, cor))
        y += 28
    itens = db.get("itens") or []
    largura = max(30, math.floor((W - 40) / 6.6))
    for k, it in enumerate(itens):
        if y > fundo - 16:
            partes.append(texto(20, y, f"+ {len(itens) - k} na lista do app", 11, COR["fraco"]))
            break
        partes.append(texto(20, y, corte(str(it.get("texto") or it.get("trecho")), largura), 13,
                            COR["apoio"] if it.get("tipo") == "retorno" else COR["texto"]))
        y += 17
    corpo = "\n  ".join(partes)
    return f'<svg width="{W}" height="{H}" style="background:#5a6470">\n  {corpo}</svg>'


d = json.loads(ENTRADA.read_text(encoding="utf-8"))
db = d.get("debriefing")
if db and isinstance(db.get("volta"), float) and db["volta"].is_integer():
    db["volta"] = int(db["volta"])            # as rodadas de antes da correcao guardavam 9.0
if not db:
    fim = [x for x in d["registroDoEngenheiro"] if x.get("tipo") == "bloco" and x.get("evento") == "fim"]
    assert fim, "a rodada nao fechou nenhum bloco"
    db = {"volta": fim[-1]["volta"], "itens": fim[-1]["itens"]}
itens = db.get("itens") or []
lista = "".join(f"<tr><td>{html.escape(str(i.get('tipo')))}</td><td>{html.escape(str(i.get('trecho')))}</td>"
                f"<td>{'' if i.get('perdaNoBlocoS') is None else decimal(float(i['perdaNoBlocoS']), 2)}</td>"
                f"<td>{html.escape(str(i.get('texto')))}</td></tr>" for i in itens)
pagina = f"""<!doctype html><meta charset="utf-8"><title>[teste] Pedido 52: o debriefing na janela do engenheiro</title>
<body style="background:#1b1f24;color:#eee;font-family:Segoe UI;margin:16px;font-size:13px">
<h3>Pedido 52, D.2 de 26/11: a janela "Engenheiro" do app do jogo 0.11.0 (prévia fora do jogo)</h3>
<p>O debriefing do último bloco da rodada {html.escape(d['sessao'])} (amador, volta inteira, bloco de
{d['configDoEngenheiro'].get('treinoVoltas')} voltas), volta {db.get('volta')}: {len(itens)} itens.</p>
<p>A volta de delta: a orientação, o delta ao vivo contra o alvo (exemplo: +6,4 s) e a lista</p>
{janela(db, "delta", x=d['configDoEngenheiro'].get('treinoVoltas'))}
<p>Os boxes: a orientação, o "Abrir no app" da última volta do bloco e a lista</p>
{janela(db, "box", x=d['configDoEngenheiro'].get('treinoVoltas'))}
<h3>A lista inteira (a rota <code>GET /api/radio/engenheiro</code>, campo <code>debriefing</code>)</h3>
<table border="1" cellpadding="4" style="border-collapse:collapse"><tr><th>tipo</th><th>curva</th><th>perda no bloco (s)</th><th>texto</th></tr>{lista}</table>
</body>"""
SAIDA.write_text(pagina, encoding="utf-8")
print(SAIDA, len(itens), "itens")
