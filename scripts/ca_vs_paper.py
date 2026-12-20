#!/usr/bin/env python3
"""ca_vs_paper.py — Comparación CA vs paper GMB 2022 (dist-1, 47 instancias)."""

import csv
from collections import defaultdict
import numpy as np

RAW_CSV = "results/dist1_raw.csv"
OUT_CSV = "results/ca_vs_paper.csv"

# B&C Z (paper Tabla 2, Distribution 1)
B_C_Z = {
    "a32": 30898.0, "a33": 36287.0, "a34": 35466.0, "a36": 33476.0,
    "a37": 30032.0, "a38": 35998.0, "a39": 35720.0, "a44": 46630.0,
    "a45": 47144.0, "a46": 49272.0, "a48": 45360.0, "a53": 56686.0,
    "a54": 27030.0, "a55": 27560.0, "a60": 30490.0, "a61": 71317.0,
    "a62": 27216.0, "a63": 31059.0, "a64": 32388.0, "a65": 29900.0,
    "a69": 30636.0, "a72": 90978.6, "a80": 37346.0, "att48": 44475.0,
    "c50": 59065.0, "c75": 105589.0, "eil22": 19696.0, "eil23": 8908.3,
    "eil30": 9143.0, "eil31": 73720.0, "eil33": 23916.0, "eil51": 58365.0,
    "eil76": 107161.0, "eil101": 106342.0, "f45": 28535.5, "f71": 90528.5,
    "f135": 8006.4, "tai75A": 48311.5, "tai75B": 56270.5, "tai75C": 31446.5,
    "tai75D": 52084.5, "tai100A": 8432.1, "tai100B": 11879.1,
    "tai100C": 15055.9, "tai100D": 8170.0, "mn101": 742.0, "mn121": 286.0,
}

# ILS(10) Best Z% (paper Tabla 4, negativo = B&C mejor, positivo = ILS mejor)
ILS10_BEST = {
    "a32": -0.17, "a33": 0.00, "a34": -0.03, "a36": 0.22, "a37": -0.09,
    "a38": -0.09, "a39": -0.06, "a44": -0.11, "a45": -0.07, "a46": -0.01,
    "a48": -3.28, "a53": 0.21, "a54": 0.18, "a55": -6.40, "a60": -0.89,
    "a61": 0.13, "a62": 0.87, "a63": -0.44, "a64": -0.48, "a65": 0.25,
    "a69": -1.08, "a72": -11.86, "a80": 0.21, "att48": -0.34, "c50": 0.10,
    "c75": -9.90, "eil22": -1.21, "eil23": 0.00, "eil30": -0.30,
    "eil31": 0.00, "eil33": -1.29, "eil51": -7.18, "eil76": 0.08,
    "eil101": 6.69, "f45": -0.47, "f71": 0.03, "f135": 9.40,
    "tai75A": 0.23, "tai75B": 1.50, "tai75C": -0.82, "tai75D": -2.30,
    "tai100A": 14.58, "tai100B": 5.47, "tai100C": 5.41, "tai100D": 4.90,
    "mn101": 3.23, "mn121": -4.02,
}

# ILS(20) Best Z% (paper Tabla 4)
ILS20_BEST = {
    "a32": -0.17, "a33": 0.00, "a34": -0.03, "a36": 0.22, "a37": -0.03,
    "a38": -0.09, "a39": -0.06, "a44": -0.11, "a45": -0.01, "a46": -0.01,
    "a48": -0.23, "a53": 0.21, "a54": 0.18, "a55": -1.28, "a60": -0.89,
    "a61": 0.20, "a62": 0.87, "a63": -0.44, "a64": -0.19, "a65": 0.26,
    "a69": -0.99, "a72": -11.86, "a80": 0.25, "att48": -0.34, "c50": 0.16,
    "c75": -9.85, "eil22": -1.21, "eil23": 0.00, "eil30": -0.26,
    "eil31": 0.00, "eil33": -1.29, "eil51": -0.25, "eil76": 0.14,
    "eil101": 6.69, "f45": -0.29, "f71": 0.05, "f135": 11.87,
    "tai75A": 0.23, "tai75B": 1.50, "tai75C": -0.82, "tai75D": -2.30,
    "tai100A": 14.58, "tai100B": 5.65, "tai100C": 5.41, "tai100D": 4.97,
    "mn101": 3.23, "mn121": -2.97,
}


def to_paper_name(inst):
    """instanciaa32-DB -> a32 ; instanciaf135 -> f135 ; instanciaeil76A-DB -> eil76"""
    n = inst.replace("instancia", "")
    for suf in ("-DB-2distribution", "-DB"):
        if n.endswith(suf):
            n = n[:-len(suf)]
            break
    if n == "eil76A":
        n = "eil76"
    return n


def load_ca(seed_max):
    data = defaultdict(list)
    with open(RAW_CSV) as f:
        for row in csv.DictReader(f):
            if row["algorithm"] != "CA":
                continue
            if int(row["seed"]) > seed_max:
                continue
            data[to_paper_name(row["instance"])].append(float(row["profit"]))
    return {k: (max(v), min(v), float(np.mean(v))) for k, v in data.items()}


def main():
    ca_10 = load_ca(10)
    ca_20 = load_ca(20)

    rows = []
    for inst in sorted(B_C_Z.keys()):
        if inst not in ca_20:
            print(f"WARN: falta {inst}")
            continue
        bc = B_C_Z[inst]
        ils10 = bc * (1 + ILS10_BEST[inst] / 100.0)
        ils20 = bc * (1 + ILS20_BEST[inst] / 100.0)
        bks10 = max(bc, ils10)
        bks20 = max(bc, ils20)
        cbest10, cworst10, cavg10 = ca_10[inst]
        cbest20, cworst20, cavg20 = ca_20[inst]

        rows.append({
            "instance": inst,
            "B_C_Z": round(bc, 1),
            "BKS_10": round(bks10, 1),
            "BKS_20": round(bks20, 1),
            "CA_best_10": round(cbest10, 1),
            "CA_avg_10": round(cavg10, 1),
            "CA_best_20": round(cbest20, 1),
            "CA_avg_20": round(cavg20, 1),
            "CA_worst_20": round(cworst20, 1),
            "gap_best_10": round((cbest10 - bks10) / bks10 * 100, 2),
            "gap_avg_10": round((cavg10 - bks10) / bks10 * 100, 2),
            "gap_best_20": round((cbest20 - bks20) / bks20 * 100, 2),
            "gap_avg_20": round((cavg20 - bks20) / bks20 * 100, 2),
            "best_z_vs_BC": round((cbest20 - bc) / bc * 100, 2),
            "worst_z_vs_BC": round((cworst20 - bc) / bc * 100, 2),
            "av_z_vs_BC": round((cavg20 - bc) / bc * 100, 2),
        })

    with open(OUT_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)

    print(f"\n=== RESUMEN (n={len(rows)}) ===")
    for key, label in [
        ("gap_best_10", "Gap best (10 seeds) vs BKS"),
        ("gap_avg_10", "Gap avg  (10 seeds) vs BKS"),
        ("gap_best_20", "Gap best (20 seeds) vs BKS"),
        ("gap_avg_20", "Gap avg  (20 seeds) vs BKS"),
        ("best_z_vs_BC", "Best  Z% CA vs B&C"),
        ("worst_z_vs_BC", "Worst Z% CA vs B&C"),
        ("av_z_vs_BC", "Av    Z% CA vs B&C"),
    ]:
        vals = [r[key] for r in rows]
        print(f"  {label:35s} avg={np.mean(vals):+7.2f}%  "
              f"min={min(vals):+7.2f}%  max={max(vals):+7.2f}%")


if __name__ == "__main__":
    main()