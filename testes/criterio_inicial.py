"""Critério inicial de invariância (rodada 16), reconstrução reproduzível.

Desenho declarado no pacote rodada 16 e no confronto-rossler-plano: curvas
reais R1-R10 de calibracao_espectral.json normalizadas por s no degrau 100,
distância = MSE à curva média normalizada, tolerância C5 = 0,414 congelada
(tolerance_C5 do JSON). Famílias de 1000 curvas com semente 7: degraus
embaralhados (permutação de uma curva real sorteada) e aleatórias uniformes
entre 0 e 1,5; mais curva plana em 1, invertida (curva média ao contrário),
plana em 0,2 e zero. Passa quem tem distância <= tolerância.

Uso: python3 criterio_inicial.py [--calibracao JSON] [--saida JSON]
"""
import argparse
import json
from pathlib import Path

import numpy as np

DEGREES = ["0", "25", "50", "75", "100"]
SEED = 7
N_CURVES = 1000

TARGET = {"reais_dentro": 9, "embaralhadas_passam_pct": 62.9,
          "aleatorias_passam_pct": 70.1, "plana_1_distancia": 0.1437,
          "invertida_distancia": 0.3121}


def default_calibracao():
    candidates = [Path(__file__).with_name("calibracao_espectral.json"),
                  Path.home() / "workspace/lei-correlacao-repo/tests/calibracao_espectral.json"]
    for candidate in candidates:
        if candidate.exists():
            return str(candidate)
    return str(candidates[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--calibracao", default=default_calibracao())
    parser.add_argument("--saida", default=str(
        Path(__file__).with_name("criterio_inicial.json")))
    args = parser.parse_args()

    data = json.loads(Path(args.calibracao).read_text())
    mean_curve = np.array(data["mean_curve_norm"])
    tolerance = float(data["tolerance_C5"])
    curves = [np.array([data["curves"][cfg][d] / data["curves"][cfg]["100"]
                        for d in DEGREES]) for cfg in data["curves"]]

    def distance(curve):
        return float(np.mean((curve - mean_curve) ** 2))

    rng = np.random.default_rng(SEED)
    shuffled = [rng.permutation(curves[rng.integers(len(curves))])
                for _ in range(N_CURVES)]
    random_curves = [rng.uniform(0, 1.5, len(DEGREES)) for _ in range(N_CURVES)]
    named = {"plana_1": np.ones(len(DEGREES)),
             "invertida": mean_curve[::-1],
             "plana_0_2": np.full(len(DEGREES), 0.2),
             "zero": np.zeros(len(DEGREES))}

    real_distances = [distance(c) for c in curves]
    result = {
        "desenho": "curvas R1-R10 normalizadas por s(100), distancia MSE a curva "
                   "media, tolerancia C5 do JSON, familias de 1000, semente 7",
        "tolerancia_C5": tolerance,
        "curva_media_norm": mean_curve.tolist(),
        "reais_distancias": real_distances,
        "reais_dentro": int(sum(d <= tolerance for d in real_distances)),
        "embaralhadas_passam_pct": float(
            100 * np.mean([distance(c) <= tolerance for c in shuffled])),
        "aleatorias_passam_pct": float(
            100 * np.mean([distance(c) <= tolerance for c in random_curves])),
        "nomeadas": {name: {"distancia": distance(curve),
                            "passa": bool(distance(curve) <= tolerance)}
                     for name, curve in named.items()},
        "alvo": TARGET,
    }
    print("tolerancia %.4f  reais dentro %d/10  embaralhadas %.1f%%  aleatorias %.1f%%" % (
        tolerance, result["reais_dentro"], result["embaralhadas_passam_pct"],
        result["aleatorias_passam_pct"]))
    for name, entry in result["nomeadas"].items():
        print(name, "distancia %.4f" % entry["distancia"], "passa" if entry["passa"] else "nao passa")
    Path(args.saida).write_text(json.dumps(result, indent=1, ensure_ascii=False))
    print("saida:", args.saida)


if __name__ == "__main__":
    main()
