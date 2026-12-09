"""Pedido 55: a validacao dos ganhos da pratica (03/12, 23h21).

A permutacao exata da diferenca de mediana (linha de base 1 menos pratica), nas voltas limpas e
nas completas, e a mediana das limpas de cada sessao do historico, para situar as duas sessoes.
Le `pratica_completa.json` e `historico_completo.json` da pasta de trabalho (fora do repositorio).

Uso:
  python -I pratica_55_validacao.py <pasta de trabalho>
"""
import json, itertools, sys
import numpy as np
P = sys.argv[1]
d = json.load(open(P + "/pratica_completa.json", encoding="utf-8"))
lb = [v for v in d["voltas"]["linha_de_base"] if v["completa"]]
pr = [v for v in d["voltas"]["pratica"] if v["completa"] and not v.get("fora_pelo_piloto")]
def perm(a, b, est):
    a, b = np.array(a), np.array(b); obs = est(a) - est(b); tudo = np.concatenate([a, b]); n = len(a); ge = tot = 0
    for idx in itertools.combinations(range(len(tudo)), n):
        m = np.zeros(len(tudo), bool); m[list(idx)] = True
        x = est(tudo[m]) - est(tudo[~m]); tot += 1; ge += x >= obs - 1e-12
    return obs, ge / tot, tot
for nome, f in (("limpas", lambda v: v["limpa"]), ("completas", lambda v: True)):
    a = [v["tempo_s"] for v in lb if f(v)]; b = [v["tempo_s"] for v in pr if f(v)]
    obs, p, tot = perm(a, b, np.median)
    print(f"{nome}: LB {sorted(round(x,3) for x in a)} | P {sorted(round(x,3) for x in b)} | mediana LB-P {obs:.3f} s | p unilateral exato {p:.4f} ({tot} arranjos)")
# historico: medianas das limpas por sessao
h = json.load(open(P + "/historico_completo.json", encoding="utf-8"))
linhas = []
for nome, s in sorted(h["sessoes"].items()):
    if s.get("limpas", 0) >= 3 and isinstance(s.get("mediana_limpas_s"), (int, float)):
        linhas.append((s["mediana_limpas_s"], nome, s["limpas"], s["completas"], s.get("melhor_limpa_s"), s["grupo"]))
linhas.sort()
for i, l in enumerate(linhas): print(i + 1, l)
