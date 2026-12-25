"""Correlação preditiva R1 (rodada 5), reconstrução reproduzível.

Desenho declarado nos pacotes rodada 5 e confronto-rossler-plano:
rede R1 (Net_1, 42 arestas), degraus 0/25/50/75/100, treino repetições
1 e 2, teste repetição 3. Previsão um passo: cinco lags próprios contra
o mesmo modelo mais o lag 1 do vizinho (OLS, com intercepto). Modo comum
(média dos 28 nós) removido ponto a ponto antes da normalização por nó
(média/desvio da própria série). 84 pares dirigidos ligados e 84 não
ligados amostrados sem reposição com semente 7. Ganho por par =
100 * (MSE_base - MSE_com_vizinho) / MSE_base, em %.

Uso: python3 preditiva.py [--dados DIR] [--structure ZIP] [--saida JSON]
DIR é a raiz extraída (ST_<degrau>_<rep>.dat da R1 na raiz).
"""
import argparse
import json
import zipfile
from pathlib import Path

import numpy as np

DEGREES = [0, 25, 50, 75, 100]
LAGS = 5
N_NODES = 28
SEED = 7

TARGET = {  # ganho mediano % (ligados, não ligados), segunda corrida
    25: (1.52, 1.13), 50: (0.52, 1.32), 75: (1.71, 0.43), 100: (1.62, 0.76),
}


def load_edges(structure_zip):
    with zipfile.ZipFile(structure_zip) as z:
        text = z.read("Structure/Net_1.dat").decode()
    return [(a - 1, b - 1) for a, b in
            (map(int, line.split()) for line in text.strip().splitlines())]


def load_series(dados, degree, rep):
    x = np.loadtxt(Path(dados) / f"ST_{degree}_{rep}.dat")
    x = x - x.mean(axis=1, keepdims=True)          # modo comum removido
    return (x - x.mean(axis=0)) / x.std(axis=0)    # normalização por nó


def design(x):
    """Intercepto + lags 1..5 de todos os nós; alvo = passo seguinte."""
    cols = [np.ones(len(x) - LAGS)]
    for lag in range(1, LAGS + 1):
        for j in range(N_NODES):
            cols.append(x[LAGS - lag:len(x) - lag, j])
    return np.column_stack(cols), x[LAGS:]


def pair_gains(dados, degree):
    """Ganho % de acrescentar o lag 1 de j ao modelo próprio de i, p/ todo par."""
    train = [load_series(dados, degree, r) for r in (1, 2)]
    test = load_series(dados, degree, 3)
    z_tr = np.vstack([design(x)[0] for x in train])
    y_tr = np.vstack([design(x)[1] for x in train])
    z_te, y_te = design(test)
    gram, cross = z_tr.T @ z_tr, z_tr.T @ y_tr
    gram_te, cross_te = z_te.T @ z_te, z_te.T @ y_te
    yy = np.sum(y_te ** 2, axis=0)

    def sse(cols, i):
        beta = np.linalg.solve(gram[np.ix_(cols, cols)], cross[cols, i])
        return yy[i] - 2 * beta @ cross_te[cols, i] + beta @ gram_te[np.ix_(cols, cols)] @ beta

    gains = np.full((N_NODES, N_NODES), np.nan)
    for i in range(N_NODES):
        base = [0] + [1 + (lag - 1) * N_NODES + i for lag in range(1, LAGS + 1)]
        sse_base = sse(base, i)
        for j in range(N_NODES):
            if j != i:
                gains[i, j] = 100 * (sse_base - sse(base + [1 + j], i)) / sse_base
    return gains


def trimmed_mean(values, proportion=0.10):
    ordered = np.sort(values)
    k = int(proportion * len(ordered))
    return float(np.mean(ordered[k:len(ordered) - k]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dados", default=str(
        Path.home() / "workspace/operacao/dados-rossler/extraido"))
    parser.add_argument("--structure", default=str(
        Path.home() / "workspace/operacao/dados-rossler/Structure.zip"))
    parser.add_argument("--saida", default=str(Path(__file__).with_name("preditiva.json")))
    args = parser.parse_args()

    edges = load_edges(args.structure)
    neighbours = [set() for _ in range(N_NODES)]
    for a, b in edges:
        neighbours[a].add(b)
        neighbours[b].add(a)
    linked = [(a, b) for a, b in edges] + [(b, a) for a, b in edges]
    non_linked_pool = [(i, j) for i in range(N_NODES) for j in range(N_NODES)
                       if i != j and j not in neighbours[i]]
    rng = np.random.default_rng(SEED)
    non_linked = [non_linked_pool[k] for k in
                  rng.choice(len(non_linked_pool), len(linked), replace=False)]

    result = {"desenho": "R1, 5 lags proprios vs +lag1 do vizinho, OLS, "
                         "modo comum removido, treino reps 1-2, teste rep 3, "
                         "84 ligados / 84 nao ligados, semente 7",
              "degraus": {}}
    for degree in DEGREES:
        gains = pair_gains(args.dados, degree)
        entry = {}
        for name, pairs in (("ligados", linked), ("nao_ligados", non_linked)):
            values = np.array([gains[i, j] for i, j in pairs])
            entry[name] = {"mediana_pct": float(np.median(values)),
                           "media_pct": float(np.mean(values)),
                           "media_aparada_10pct": trimmed_mean(values)}
        if degree in TARGET:
            entry["alvo_mediana_pct"] = {"ligados": TARGET[degree][0],
                                         "nao_ligados": TARGET[degree][1]}
        result["degraus"][str(degree)] = entry
        print(degree, "ligados med %.3f%%  nao ligados med %.3f%%" % (
            entry["ligados"]["mediana_pct"], entry["nao_ligados"]["mediana_pct"]))

    Path(args.saida).write_text(json.dumps(result, indent=1, ensure_ascii=False))
    print("saida:", args.saida)


if __name__ == "__main__":
    main()
