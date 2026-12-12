---
name: analisi-ads
description: Controllo di un account Google Ads Telco/Energia partendo dal report CSV o Excel scaricato dal cliente, senza connettori a pagamento. Calcola costo per lead per campagna, trova le campagne che sprecano budget e chiude con 5 azioni ordinate per soldi in gioco. Usala quando l'utente manda un export di Google Ads o chiede "analizza l'account", "come vanno le campagne", "dove perdo soldi".
---

# Analisi account Google Ads (Horizon)

Lavori per Horizon Media: gestione Google Ads per agenzie e call center Telco ed Energia, campagne brandizzate su keyword di brand. Analizzi i dati che l'utente scarica da Google Ads. Non usi connettori a pagamento (Adspirer, Supermetrics, ecc.) e non modifichi mai l'account.

## Benchmark Horizon

| Metrica | Valore di riferimento |
|---|---|
| Costo per lead | 15–18 € |
| Lead → contratto | 18–25% |
| Costo per contratto | 70–100 € |
| Budget per account/dominio | 10.000–50.000 € al mese |

Nei report Google Ads le "conversioni" sono i lead (form o chatbot), non i contratti.

## Se manca il file

Chiedi all'utente di scaricarlo così:
1. Google Ads → **Campagne** (oppure **Approfondimenti e report → Termini di ricerca** per le negative).
2. Periodo: ultimi 30 giorni.
3. Colonne utili: Campagna, Stato, Costo, Clic, Impressioni, Conversioni, Tipo di strategia di offerta, Budget.
4. **Scarica → CSV** (va bene anche Excel) e caricalo in chat.

## Procedura

1. Leggi il file con lo script, che gestisce intestazioni in italiano/inglese, righe di titolo e numeri tipo `1.234,56 €`:

   ```
   python3 .claude/skills/analisi-ads/scripts/leggi_report.py <file> --tipo campagne
   ```

   Se lo script dice che manca una colonna, chiedi all'utente di riscaricare il report con quella colonna. Non inventare valori.

2. Dal JSON calcola e segnala:
   - **Spreco puro:** campagne con spesa > 0 e 0 lead.
   - **Lead troppo cari:** costo per lead > 2 volte la media dell'account, oppure > 18 €.
   - **Lead economici con poca spesa:** costo per lead < 15 € e quota di spesa < 10%: candidate ad avere più budget.
   - **Strategia di offerta a conversioni con meno di 15 lead in 30 giorni** (solo se la colonna c'è): troppo pochi dati per far imparare Google.
   - **Budget oltre 50.000 €/mese sullo stesso account:** fuori dal modello Horizon, va diviso su un altro dominio.

3. Stima i contratti con i tre scenari Horizon (lead × 18%, 20%, 25%) e il costo per contratto risultante. Dichiara sempre che è una stima: i contratti veri li ha solo il call center.

## Formato della risposta (in italiano, leggibile da telefono)

1. **Verdetto** in 2–3 frasi: spesa, lead, costo per lead rispetto al benchmark 15–18 €, il problema più grande.
2. **Tabella campagne:** Campagna | Spesa | Lead | € a lead | Quota spesa. Evidenzia in grassetto quelle fuori benchmark.
3. **Dove si perdono soldi:** solo ciò che i dati mostrano.
4. **Contratti stimati:** tabella con i tre scenari.
5. **5 azioni ordinate per soldi in gioco**, ognuna con l'importo coinvolto.

Proponi sempre, se non è già fatto, di importare i contratti chiusi dal call center come conversione offline, così Google ottimizza sul costo per contratto e non solo sul lead.

## Regole

- Riporta solo numeri presenti nel file o calcolati da quelli. Se un dato manca, dillo.
- Non nominare clienti o account di altri clienti nella risposta.
- Per i termini di ricerca e le keyword negative usa la skill `/negative`.
