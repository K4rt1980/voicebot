#!/usr/bin/env python3
"""Calcola fee Horizon e i tre scenari lead/contratti per un budget mensile.

Uso:
  python3 calcola.py <budget_mensile> [<budget_account_2> ...]

Ogni numero e' il budget di un account/dominio (10.000-50.000 EUR al mese).
"""
import json
import sys

MIN, MAX = 10_000, 50_000

# Fee: 15% a 10.000 EUR, scende in proporzione fino al 10% a 50.000 EUR.
# Per passare agli scaglioni (15% primi 10k, 10% da 10k a 30k, 7,5% oltre)
# imposta MODO_FEE = "scaglioni".
MODO_FEE = "proporzionale"
SCAGLIONI = [(10_000, 0.15), (30_000, 0.10), (50_000, 0.075)]

SCENARI = [
    {"nome": "Prudente", "costo_lead": 18.0, "conv": 0.18},
    {"nome": "Medio", "costo_lead": 17.0, "conv": 0.20},
    {"nome": "Ottimo", "costo_lead": 17.5, "conv": 0.25},
]


def fee(b):
    if MODO_FEE == "scaglioni":
        tot, prev = 0.0, 0
        for soglia, pct in SCAGLIONI:
            if b > prev:
                tot += (min(b, soglia) - prev) * pct
            prev = soglia
        return tot
    pct = 0.15 - 0.05 * (b - MIN) / (MAX - MIN)
    return b * pct


def account(b):
    avvisi = []
    if b < MIN:
        avvisi.append(f"Sotto il minimo di {MIN} EUR: la fee resta quella di {MIN} EUR (1.500 EUR).")
    if b > MAX:
        avvisi.append(f"Sopra il massimo di {MAX} EUR per account: serve un secondo dominio/account.")
    bc = min(max(b, MIN), MAX)
    f = fee(bc)
    scen = []
    for s in SCENARI:
        lead = b / s["costo_lead"]
        contratti = lead * s["conv"]
        scen.append({
            "scenario": s["nome"],
            "costo_lead": s["costo_lead"],
            "conv_percento": round(s["conv"] * 100),
            "lead": round(lead),
            "contratti": round(contratti),
            "costo_contratto_media": round(s["costo_lead"] / s["conv"]),
            "costo_contratto_con_fee": round((b + f) / contratti) if contratti else None,
        })
    return {
        "budget": b,
        "fee": round(f),
        "fee_percento": round(f / bc * 100, 2),
        "totale": round(b + f),
        "scenari": scen,
        "avvisi": avvisi,
    }


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    budgets = [float(x.replace(".", "").replace(",", ".")) for x in sys.argv[1:]]
    acc = [account(b) for b in budgets]
    print(json.dumps({
        "modo_fee": MODO_FEE,
        "account": acc,
        "totale_budget": round(sum(budgets)),
        "totale_fee": sum(a["fee"] for a in acc),
        "totale_investimento": sum(a["totale"] for a in acc),
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
