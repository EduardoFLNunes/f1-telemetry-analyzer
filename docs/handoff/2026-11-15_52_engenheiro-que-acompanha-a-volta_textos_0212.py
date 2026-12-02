"""Pedido 52, decisoes de 02/12 a tarde, item 30: os textos de cada curva como serao ditos, para o Eduardo revisar.

O engenheiro de verdade (a volta do modelo, os marcos e os nomes do repositorio), sem gravacao nenhuma: para cada
curva do projeto, o nome, o pico da desaceleracao e a classe, a marcha, o texto de cada nivel (iniciante, amador e
profissional), a ficha e o lembrete. So leitura.

Uso (na pasta backend): python <este arquivo> <saida.json> <saida.md>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, ".")
from core.engenheiro import nomes as N  # noqa: E402
from core.engenheiro.servico import Engenheiro  # noqa: E402
from core.radio.analise import Pista  # noqa: E402
from core.radio.janelas import carregar_geometria  # noqa: E402

SAIDA, SAIDA_MD = Path(sys.argv[1]), Path(sys.argv[2])
REPO = Path("..").resolve()
track = carregar_geometria(REPO)
pista = Pista.da_geometria(track)
e = Engenheiro(track, pista, lambda: [REPO], lambda fala: None, lambda linha: None, config_path=None,
               demonstracao=True)
assert e.ativo, e.motivo
linhas = []
for t in e.trechos:
    if not t.tem_curva:
        continue
    exp = e.explicacoes.get(t.nome) or {}
    fb = e.fichas_base.get(t.nome) or {}
    acao = exp.get("acao") or {}
    linhas.append({"trecho": t.nome, "nome": N.escrito(t.nome), "tipo": exp.get("tipo"),
                   "picoG": acao.get("picoG"), "picoDaVoltaG": acao.get("picoDaVoltaG"),
                   "classe": acao.get("classe") if exp.get("tipo") == "frenagem" else None,
                   "marcha": acao.get("marcha"), "textos": exp.get("textos"), "ficha": fb.get("fala"),
                   "lembrete": fb.get("lembrete"), "acaoCurta": fb.get("acaoCurta")})
SAIDA.write_text(json.dumps({"pista": "vhe_interlagos", "nomes": N._estado["arquivo"], "curvas": linhas},
                            ensure_ascii=False, indent=1), encoding="utf-8")
md = ["| curva | nome | tipo | pico (g) | classe | marcha |", "|---|---|---|---|---|---|"]
for x in linhas:
    pico = f"{x['picoG']:.2f}".replace(".", ",") if x["picoG"] is not None else "—"
    md.append(f"| {x['trecho']} | {x['nome']} | {x['tipo']} | {pico} | {x['classe'] or 'sem frenagem'} | "
              f"{x['marcha'] or '—'} |")
md.append("")
for x in linhas:
    md.append(f"**{x['trecho']} · {x['nome']}**")
    md.append("")
    for nivel in ("iniciante", "amador", "pro"):
        md.append(f"- {nivel}: {(x['textos'] or {}).get(nivel)}")
    md.append(f"- lembrete: {x['lembrete']}")
    md.append("")
SAIDA_MD.write_text("\n".join(md), encoding="utf-8")
print(len(linhas), "curvas")
