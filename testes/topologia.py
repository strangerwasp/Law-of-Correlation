"""Teste topológico R1 (rodada 6), reconstrução reproduzível.

Desenho declarado no confronto-rossler-plano: topologia real Net_1 contra
100 topologias nulas com grau preservado por rewiring, mesmo modelo por nó
(cinco lags próprios contra o mesmo modelo mais a média dos vizinhos no
lag 1, OLS com intercepto), degraus 25/50/75/100 agregados com pesos
iguais, modo comum removido ponto a ponto antes da normalização por nó,
treino repetições 1 e 2, teste repetição 3. Ganho por degrau = redução
percentual do MSE agrupado dos 28 nós; agregado = média dos quatro degraus.

O algoritmo exato de rewiring e a semente originais não foram declarados
nos pacotes. Aqui: double-edge swaps com orientação sorteada entre as duas
reconecções possíveis, 420 swaps bem-sucedidos por nula (10 por aresta),
semente 7. O ganho da topologia real não depende dessa escolha; a
distribuição das nulas, sim, e a divergência é reportada sem ajuste.

Uso: python3 topologia.py [--dados DIR] [--structure ZIP] [--saida JSON]
"""
import argparse
import json
import zipfile
from pathlib import Path

import numpy as np

DEGREES = [25, 50, 75, 100]
LAGS = 5
N_NODES = 28
SEED = 7
N_NULLS = 100
SWAPS_PER_EDGE = 10

TARGET = {"ganho_real_pct": 0.947, "por_degrau_pct": [1.43, 0.48, 1.05, 0.83],
          "nulas_media_pct": 0.788, "nulas_p95_pct": 1.381,
          "nulas_max_pct": 1.718, "percentil_real": 62}


def load_edges(structure_zip):
    with zipfile.ZipFile(structure_zip) as z:
        text = z.read("Structure/Net_1.dat").decode()
    return [(a - 1, b - 1) for a, b in
            (map(int, line.split()) for line in text.strip().splitlines())]


def load_series(dados, degree, rep):
    x = np.loadtxt(Path(dados) / f"ST_{degree}_{rep}.dat")
    x = x - x.mean(axis=1, keepdims=True)
    return (x - x.mean(axis=0)) / x.std(axis=0)


def design(x):
    cols = [np.ones(len(x) - LAGS)]
    for lag in range(1, LAGS + 1):
        for j in range(N_NODES):
            cols.append(x[LAGS - lag:len(x) - lag, j])
    return np.column_stack(cols), x[LAGS:]


class DegreeData:
    """Gramas de treino/teste por degrau; SSE de qualquer vizinhança sem reler dados."""

    def __init__(self, dados, degree):
        train = [load_series(dados, degree, r) for r in (1, 2)]
        test = load_series(dados, degree, 3)
        z_tr = np.vstack([design(x)[0] for x in train])
        y_tr = np.vstack([design(x)[1] for x in train])
        z_te, y_te = design(test)
        self.gram, self.cross = z_tr.T @ z_tr, z_tr.T @ y_tr
        self.gram_te, self.cross_te = z_te.T @ z_te, z_te.T @ y_te
        self.yy = np.sum(y_te ** 2, axis=0)
        self.base_sse = [self._sse(i, None) for i in range(N_NODES)]

    def _sse(self, i, weights):
        base = [0] + [1 + (lag - 1) * N_NODES + i for lag in range(1, LAGS + 1)]
        if weights is None:
            cols, transform = base, None
            gram = self.gram[np.ix_(cols, cols)]
            gram_te = self.gram_te[np.ix_(cols, cols)]
            cross, cross_te = self.cross[cols, i], self.cross_te[cols, i]
        else:
            # última coluna = combinação weights dos lags 1 de todos os nós
            def expand(matrix):
                out = np.empty((len(base) + 1, len(base) + 1))
                out[:-1, :-1] = matrix[np.ix_(base, base)]
                lag_block = matrix[np.ix_(base, range(1, N_NODES + 1))] @ weights
                out[:-1, -1] = out[-1, :-1] = lag_block
                out[-1, -1] = weights @ matrix[1:N_NODES + 1, 1:N_NODES + 1] @ weights
                return out
            gram, gram_te = expand(self.gram), expand(self.gram_te)
            cross = np.append(self.cross[base, i], weights @ self.cross[1:N_NODES + 1, i])
            cross_te = np.append(self.cross_te[base, i],
                                 weights @ self.cross_te[1:N_NODES + 1, i])
        beta = np.linalg.solve(gram, cross)
        return self.yy[i] - 2 * beta @ cross_te + beta @ gram_te @ beta

    def gain_pct(self, adjacency):
        sse_base = sum(self.base_sse)
        sse_full = 0.0
        for i in range(N_NODES):
            weights = np.zeros(N_NODES)
            weights[adjacency[i]] = 1.0 / len(adjacency[i])
            sse_full += self._sse(i, weights)
        return 100 * (sse_base - sse_full) / sse_base


def adjacency_of(edges):
    adjacency = [[] for _ in range(N_NODES)]
    for a, b in edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    return adjacency


def rewire(edges, rng, n_swaps):
    """Double-edge swaps preservando grau; orientação sorteada a cada swap."""
    edges = [tuple(sorted(e)) for e in edges]
    present = set(edges)
    done = attempts = 0
    while done < n_swaps and attempts < 100 * n_swaps:
        attempts += 1
        i, j = rng.choice(len(edges), 2, replace=False)
        a, b = edges[i]
        c, d = edges[j]
        if len({a, b, c, d}) < 4:
            continue
        candidates = [(a, d), (c, b)] if rng.random() < 0.5 else [(a, c), (b, d)]
        candidates = [tuple(sorted(e)) for e in candidates]
        if candidates[0] == candidates[1] or any(e in present for e in candidates):
            continue
        present.discard(edges[i])
        present.discard(edges[j])
        edges[i], edges[j] = candidates
        present.update(candidates)
        done += 1
    return edges


def aggregate_gain(degree_data, edges):
    adjacency = adjacency_of(edges)
    per_degree = [degree_data[d].gain_pct(adjacency) for d in DEGREES]
    return float(np.mean(per_degree)), per_degree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dados", default=str(
        Path.home() / "workspace/operacao/dados-rossler/extraido"))
    parser.add_argument("--structure", default=str(
        Path.home() / "workspace/operacao/dados-rossler/Structure.zip"))
    parser.add_argument("--saida", default=str(Path(__file__).with_name("topologia.json")))
    args = parser.parse_args()

    edges = load_edges(args.structure)
    degree_data = {d: DegreeData(args.dados, d) for d in DEGREES}
    real_gain, per_degree = aggregate_gain(degree_data, edges)
    print("real %.3f%% por degrau %s" % (real_gain, [round(g, 3) for g in per_degree]))

    rng = np.random.default_rng(SEED)
    null_gains = []
    for k in range(N_NULLS):
        null_edges = rewire(edges, rng, SWAPS_PER_EDGE * len(edges))
        null_gains.append(aggregate_gain(degree_data, null_edges)[0])
        if (k + 1) % 25 == 0:
            print("nulas", k + 1, flush=True)
    null_gains = np.array(null_gains)
    percentile = float(100 * np.mean(null_gains < real_gain))
    result = {
        "desenho": "Net_1 vs 100 nulas grau-preservadas por double-edge swaps "
                   "(orientacao sorteada, 420 swaps/nula, semente 7); modelo por no "
                   "5 lags proprios vs +media dos vizinhos lag1, OLS, modo comum "
                   "removido, treino reps 1-2, teste rep 3, degraus 25-100 pesos iguais",
        "ganho_real_pct": real_gain,
        "ganho_real_por_degrau_pct": per_degree,
        "nulas_media_pct": float(np.mean(null_gains)),
        "nulas_p95_pct": float(np.percentile(null_gains, 95)),
        "nulas_max_pct": float(np.max(null_gains)),
        "percentil_real": percentile,
        "nulas_ganhos_pct": null_gains.tolist(),
        "alvo": TARGET,
    }
    print("nulas media %.3f%% p95 %.3f%% max %.3f%% percentil real %.0f" % (
        result["nulas_media_pct"], result["nulas_p95_pct"],
        result["nulas_max_pct"], percentile))
    Path(args.saida).write_text(json.dumps(result, indent=1, ensure_ascii=False))
    print("saida:", args.saida)


if __name__ == "__main__":
    main()
