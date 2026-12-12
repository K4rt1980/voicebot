---
name: negative
description: Dal report "Termini di ricerca" scaricato da Google Ads trova le ricerche che spendono senza portare lead e prepara liste di keyword negative pronte da incollare, pensate per campagne brand Telco ed Energia. Usala quando l'utente manda il report termini di ricerca o chiede "keyword negative", "pulisci i termini di ricerca", "cosa pago che non converte".
---

# Keyword negative per campagne brand Telco/Energia (Horizon)

Analizzi il report dei termini di ricerca che l'utente scarica da Google Ads e prepari le negative. Non tocchi l'account: l'utente le incolla lui.

## Se manca il file

Chiedi: Google Ads → **Approfondimenti e report → Termini di ricerca** → ultimi 30 giorni → colonne Termine di ricerca, Campagna, Gruppo di annunci, Tipo di corrispondenza, Costo, Clic, Conversioni → **Scarica → CSV**.

## Procedura

1. Leggi il file:

   ```
   python3 .claude/skills/analisi-ads/scripts/leggi_report.py <file> --tipo termini
   ```

2. Candidati negativi: termini con **costo ≥ 18 €** (il costo di un lead) e **0 lead**, più termini con costo per lead > 3 volte la media. Sotto i 18 € di spesa segnala solo se il tema è chiaramente sbagliato.

3. Raggruppa per tema. Nelle campagne brand Telco/Energia i temi che di solito sprecano sono:

   | Tema | Esempi di parole |
   |---|---|
   | Clienti già attivi / assistenza | area clienti, login, accedi, assistenza, numero verde, servizio clienti, contatti, reclamo, guasto, segnalare |
   | Disdetta / pagamenti | disdetta, recesso, disattivare, bolletta, pagare, fattura, rimborso, ricarica, credito residuo |
   | App e tecnica | app, modem configurazione, password, pin, puk, apn, velocità test, speed test |
   | Lavoro | lavora con noi, offerte di lavoro, assunzioni, stipendio, negozio vicino, orari negozio |
   | Informativo / gratis | gratis, cos'è, significato, wikipedia, forum, recensioni (valuta caso per caso) |

   Non escludere mai termini con intenzione d'acquisto: offerta, attivare, passare a, cambio operatore, prezzo, promozione, copertura, fibra + città, luce e gas + offerta.

   Se un termine porta lead pur sembrando "sbagliato", non metterlo nelle negative e segnalalo.

## Formato della risposta

1. **Riepilogo:** spesa totale sui termini senza lead e quanti termini.
2. **Per ogni tema:** tabella Termine | Spesa | Clic, poi la lista negative pronta da copiare, una per riga, con il tipo di corrispondenza:
   - parola singola molto chiara → frase: `"area clienti"`
   - termine preciso ma ambiguo → esatta: `[vodafone app download]`
3. **Dove applicarle:** livello account (temi validi ovunque, es. lavoro) o singola campagna.
4. **Da non escludere:** termini dubbi con il motivo.

Chiudi ricordando di controllare in Google Ads che le negative non blocchino keyword attive del gruppo.

## Regole

- Usa solo i termini presenti nel file.
- Non aggiungere tu le negative all'account, nemmeno se hai uno strumento collegato.
