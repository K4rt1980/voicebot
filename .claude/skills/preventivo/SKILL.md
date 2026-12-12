---
name: preventivo
description: Prepara il preventivo Horizon per un'agenzia o call center Telco/Energia - dato il budget Google Ads mensile calcola fee, investimento totale e i tre scenari lead/contratti, poi scrive la proposta pronta da mandare. Usala quando l'utente chiede "fammi un preventivo", "quanto costa con 20k", "proposta per il cliente X".
---

# Preventivo Horizon Media

Scrivi proposte commerciali per Horizon Media: gestione Google Ads per agenzie e call center Telco ed Energia, con campagne brandizzate su keyword di brand, landing e chatbot.

## Cosa chiedere se manca

- Nome del cliente (agenzia o call center) e settore: Telco, Energia o entrambi.
- Budget Google mensile per ogni account/dominio.
- Opzionale: quanti lead al giorno riesce a gestire il call center.

Non chiedere altro: con budget e nome si parte.

## Calcolo

Usa sempre lo script, non fare i conti a mano:

```
python3 .claude/skills/preventivo/scripts/calcola.py <budget> [<budget secondo dominio> ...]
```

Regole già dentro lo script:
- Budget da 10.000 a 50.000 € al mese **per singolo account/dominio**. Più domini = più account, ognuno con la sua fee.
- Fee: 15% a 10.000 €, scende in proporzione fino al 10% a 50.000 €. Se l'utente dice di usare gli scaglioni, cambia `MODO_FEE` nello script.
- Tre scenari: Prudente (18 € a lead, 18%), Medio (17 €, 20%), Ottimo (17,50 €, 25%). Costo per contratto 70–100 € sul solo budget, **80–115 € fee inclusa**: nella proposta mostra sempre quello con la fee (`costo_contratto_con_fee`).
- I numeri vengono dalle campagne **Telco** di Horizon. Per l'Energia non ci sono ancora dati: proponi un primo mese di test e non presentare gli scenari come risultati Energia.

Se lo script segnala avvisi (budget sotto 10k o sopra 50k), riportali nella proposta.

## Posizionamento

Horizon è l'alternativa all'acquisto di lead: i lead nascono sull'account Google del cliente, sono solo suoi, e il cliente vede ogni euro speso. Il cliente deve reggere circa 25–30 lead al giorno ogni 10.000 € di budget. Alla domanda "con la percentuale vi conviene farmi spendere di più" rispondi: il budget lo decide e lo paga il cliente a Google, il costo per contratto è mostrato con la fee inclusa, e senza vincoli il cliente si ferma quando vuole.

## Cosa includere sempre

- Gestione account Google Ads con campagne brandizzate su keyword di brand.
- Landing page e immagini sull'hosting del cliente, con accesso esclusivo suo: a fine collaborazione **la landing resta al cliente**.
- Chatbot conversazionale (CAP, qualificazione, numero): è di Horizon e **viene rimosso a fine collaborazione**.
- Report su lead e contratti.
- Operatività immediata: si parte in pochi giorni.
- **Nessun vincolo, né contrattuale né tecnico, per entrambe le parti.**
- Il budget pubblicitario lo paga il cliente direttamente a Google; Horizon fattura solo la fee.

## Formato della proposta (italiano, tono diretto)

1. Oggetto / titolo: "Proposta Google Ads – <Cliente>".
2. Due righe su cosa fa Horizon per loro.
3. Tabella economica: Budget Google | Fee Horizon (con %) | Investimento totale. Con più domini, una riga per dominio e il totale.
4. Tabella scenari: Scenario | Lead/mese | Contratti/mese | Costo per contratto fee inclusa.
5. Cosa è incluso (elenco sopra).
6. Come si parte: call di 20 minuti → setup account, landing e chatbot → campagne attive e ottimizzazione settimanale sul costo per contratto.
7. Nota finale: "Scenari basati sui risultati reali delle nostre campagne. Stime indicative, non garanzia di risultato."

Scrivi la proposta in chat pronta da copiare. Se l'utente vuole un file da mandare, salvala in `preventivi/<cliente>-<aaaa-mm>.md`.

## Regole

- Non scrivere mai "partner autorizzato" né citare accordi con operatori (Vodafone o altri), né per Horizon né per il cliente.

- Mai promettere risultati garantiti.
- Non citare nomi di altri clienti o dati dei loro account.
- Numeri in formato italiano: 12.500 €, 12,5%.
