#!/usr/bin/env python3
"""Legge un report scaricato da Google Ads (CSV o XLSX, in italiano o inglese)
e stampa un riepilogo JSON con numeri gia' puliti.

Uso:
  python3 leggi_report.py <file> [--tipo campagne|termini]

--tipo campagne  (default) righe per campagna: spesa, clic, lead, costo per lead
--tipo termini   righe per termine di ricerca, ordinate per spesa
"""
import csv
import io
import json
import re
import sys

COLONNE = {
    "campagna": ["campagna", "campaign", "nome campagna", "campaign name"],
    "termine": ["termine di ricerca", "search term", "termine", "query di ricerca"],
    "gruppo": ["gruppo di annunci", "ad group"],
    "corrispondenza": ["tipo di corrispondenza", "match type", "corrispondenza"],
    "stato": ["stato", "status", "stato campagna", "campaign status"],
    "spesa": ["costo", "cost", "spesa"],
    "clic": ["clic", "clicks", "click"],
    "impressioni": ["impressioni", "impr.", "impressions", "impr"],
    "lead": ["conversioni", "conversions", "conv."],
    "valore": ["valore conv.", "conv. value", "valore conversioni", "conversion value"],
    "budget": ["budget", "budget giornaliero", "daily budget"],
    "strategia": ["tipo di strategia di offerta", "bid strategy type", "strategia di offerta"],
}

TOTALI = re.compile(r"^(totale|total)", re.I)


def numero(v):
    """'1.234,56 €' -> 1234.56 ; '1,234.56' -> 1234.56 ; '--' -> 0"""
    if v is None:
        return 0.0
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace("€", "").replace("%", "").replace(" ", "").replace(" ", "")
    if s in ("", "--", "-", " --"):
        return 0.0
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+", s):      # 2.993 -> migliaia italiane
        s = s.replace(".", "")
    elif re.fullmatch(r"-?\d{1,3}(,\d{3})+", s):     # 2,993 -> migliaia inglesi
        s = s.replace(",", "")
    elif "," in s and "." in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return 0.0


def righe_da_file(path):
    if path.lower().endswith((".xlsx", ".xlsm")):
        import openpyxl
        ws = openpyxl.load_workbook(path, read_only=True, data_only=True).active
        return [["" if c is None else c for c in r] for r in ws.iter_rows(values_only=True)]
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "utf-16", "latin-1"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    sample = text[:5000]
    delim = "\t" if sample.count("\t") > sample.count(",") and sample.count("\t") > sample.count(";") else (
        ";" if sample.count(";") > sample.count(",") else ",")
    return list(csv.reader(io.StringIO(text), delimiter=delim))


def trova_intestazione(righe):
    """Google Ads mette 1-2 righe di titolo prima delle intestazioni."""
    for i, r in enumerate(righe[:15]):
        celle = [str(c).strip().lower() for c in r]
        if any(c in COLONNE["spesa"] for c in celle) and (
            any(c in COLONNE["campagna"] for c in celle) or any(c in COLONNE["termine"] for c in celle)):
            return i
    raise SystemExit("Intestazione non trovata: serve almeno la colonna Costo e Campagna o Termine di ricerca.")


def mappa(intest):
    out = {}
    low = [str(c).strip().lower() for c in intest]
    for chiave, nomi in COLONNE.items():
        for j, c in enumerate(low):
            if c in nomi:
                out[chiave] = j
                break
    return out


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    path = sys.argv[1]
    tipo = "campagne"
    if "--tipo" in sys.argv:
        tipo = sys.argv[sys.argv.index("--tipo") + 1]

    righe = righe_da_file(path)
    h = trova_intestazione(righe)
    m = mappa(righe[h])
    chiave = "termine" if tipo == "termini" else "campagna"
    if chiave not in m:
        raise SystemExit(f"Colonna '{chiave}' non trovata. Colonne lette: {righe[h]}")

    dati = []
    for r in righe[h + 1:]:
        if not r or len(r) <= m[chiave]:
            continue
        nome = str(r[m[chiave]]).strip()
        if not nome or TOTALI.match(nome):
            continue
        riga = {"nome": nome}
        for k in ("gruppo", "corrispondenza", "stato", "strategia", "campagna"):
            if k in m and k != chiave and len(r) > m[k]:
                riga[k] = str(r[m[k]]).strip()
        for k in ("spesa", "clic", "impressioni", "lead", "valore", "budget"):
            if k in m and len(r) > m[k]:
                riga[k] = round(numero(r[m[k]]), 2)
        s, l = riga.get("spesa", 0), riga.get("lead", 0)
        riga["costo_per_lead"] = round(s / l, 2) if l else None
        dati.append(riga)

    dati.sort(key=lambda x: x.get("spesa", 0), reverse=True)
    spesa = round(sum(d.get("spesa", 0) for d in dati), 2)
    lead = round(sum(d.get("lead", 0) for d in dati), 2)
    clic = sum(d.get("clic", 0) for d in dati)
    print(json.dumps({
        "tipo": tipo,
        "colonne_trovate": sorted(m.keys()),
        "righe": len(dati),
        "totali": {
            "spesa": spesa, "lead": lead, "clic": clic,
            "costo_per_lead": round(spesa / lead, 2) if lead else None,
            "tasso_conv_clic": round(lead / clic * 100, 2) if clic else None,
        },
        "dati": dati if tipo == "campagne" else dati[:300],
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
