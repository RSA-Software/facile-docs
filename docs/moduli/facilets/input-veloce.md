---
title: Input veloce
description: "L'Input veloce di FacileTS: righe d'ordine senza partita, una dopo l'altra, con cliente, articolo, colli e quantità; la riga va nell'ordine di oggi del cliente."
modulo: FacileTS
maschera_id: IDD_FAST_INPUT
---

# Input veloce

Il modo più rapido di prendere le righe d'ordine: cliente, articolo, colli e
quantità, e via con la successiva. Le righe sono senza partita e il prezzo è
quello del listino.

!!! info "In sintesi"

    - **Percorso:** Pagina iniziale ▸ Ordini dei clienti ▸ Input veloce
    - **Scorciatoia:** ++f2++ salva e continua, ++esc++ torna alla pagina iniziale
    - **Permessi richiesti:** nessuno

---

## A cosa serve

Serve quando si prendono molte righe di fila — per esempio dettate al telefono
o lette da un foglio — e la partita si deciderà dopo. Ogni riga va
nell'**ordine di oggi** del cliente: se non c'è, si crea.

## Prerequisiti

Prima di usare questa maschera occorre:

- il cliente in anagrafica;
- l'articolo in anagrafica, con il suo prezzo nel listino del cliente.

## La maschera

![Input veloce](../../assets/img/facilets/input-veloce.png)

- In alto a sinistra **Cliente** e **Articolo**: il codice, la descrizione
  accanto e il tasto **Cerca**.
- In alto a destra **Colli** e **Quantità**, con il tastierino sotto.
- In basso **Inseriti in questa sessione**: le righe salvate da quando hai
  aperto la schermata, con **Ora**, **Cliente**, **Articolo**, **Colli** e
  **Quantità**, l'ultima evidenziata.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Cliente** | ● | Il codice del cliente. **Cerca**, o ++space++ e ++f10++ nel campo, apre la [ricerca dei clienti](ricerche.md#cerca-cliente). | codice cliente |
| **Articolo** | ● | Il codice dell'articolo. **Cerca**, o ++space++ e ++f10++ nel campo, apre la [ricerca degli articoli](ricerche.md#cerca-articolo), che parte da quello che hai scritto. | codice articolo |
| **Colli** | ● | I colli. Almeno uno fra colli e quantità deve essere diverso da zero. | intero |
| **Quantità** | ● | La quantità, nell'unità di misura dell'articolo. | fino a tre decimali |

++enter++ e la freccia in giù passano al campo successivo, la freccia in su al
precedente.

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Inizio** | ++esc++ | Torna alla pagina iniziale. |
| **F2 - Salva e continua** | ++f2++ | Controlla cliente e articolo, salva la riga e la aggiunge all'elenco della sessione. |
| **Cerca** (cliente) |  | Apre **Cerca cliente**. |
| **Cerca** (articolo) |  | Apre **Cerca articolo**. |

## Come si fa

### Inserire una serie di righe

1. Scrivi il codice del cliente, o toccane **Cerca** e sceglilo.
2. Scrivi il codice dell'articolo, o toccane **Cerca** e sceglilo.
3. Tocca **Colli** e **Quantità** e battili sul tastierino.
4. Tocca **F2 - Salva e continua**: la riga compare in **Inseriti in questa
   sessione**.
5. Ripeti dal punto 2 per gli altri articoli dello stesso cliente.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Attenzione!<br><br>Articolo Inesistente<br>Codice …* | Il codice scritto in **Articolo** non corrisponde a nessun articolo. | Correggi il codice o usa **Cerca**. |
| *L'ordine n. …/… non è stato emesso: la giacenza non è aggiornata.<br>Riaprilo e salvalo di nuovo.* | La riga è salvata, o il salvataggio si è interrotto per un errore, ma l'ordine non si è potuto emettere; prima compare il messaggio dell'errore. L'ordine resta **Salvato** e la giacenza non tiene conto delle sue righe. | Salva la riga successiva dello stesso cliente, o correggi una riga dell'ordine da [Ordini in lavorazione](ordini-in-lavorazione.md): l'ordine si emette. Se l'avviso si ripete, chiama l'assistenza. |

Senza cliente, senza articolo o con colli e quantità tutti e due a zero la riga
non si salva: il programma suona e porta sul campo da completare.

## Note

- La riga va nell'ordine del cliente con la **data di oggi**, salvato o
  emesso; se non c'è, si crea un ordine nuovo. Dopo ogni riga l'ordine
  risulta **Emesso**, così la giacenza cala subito: un ordine emesso si riapre
  per scrivere la riga e si riemette, uno salvato si emette. Se un errore
  interrompe il salvataggio, l'ordine torna comunque **Emesso**; un ordine
  appena creato per quella riga, rimasto senza righe, si cancella.
- Se nell'ordine c'è già una riga **dello stesso articolo senza partita**,
  colli e quantità si sommano a quella invece di fare una riga nuova.
- Il prezzo e gli sconti vengono dal listino del cliente (o da quello della
  ditta) e non si vedono in questa schermata.
- L'articolo si controlla sempre prima di salvare, anche se premi ++f2++ subito
  dopo averlo scritto: nelle versioni precedenti, così, si salvava una riga
  senza articolo.

## Vedi anche

- [Ricerche, tastiera e ultimi prezzi](ricerche.md)
- [Ordini in lavorazione](ordini-in-lavorazione.md) — per correggere le righe
