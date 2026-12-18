---
title: Ordini in lavorazione
description: "Ordini in lavorazione di FacileTS: gli ordini dei clienti salvati o emessi dell'anno, con le righe, per correggerle, toglierle o stampare l'ordine."
modulo: FacileTS
maschera_id: IDD_ORDINI_LAVORAZIONE
---

# Ordini in lavorazione

Tutti gli ordini dei clienti ancora aperti nell'anno, salvati o emessi, con le
loro righe: per correggere una riga, toglierla o stampare l'ordine.

!!! info "In sintesi"

    - **Percorso:** Pagina iniziale ▸ Ordini dei clienti ▸ Ordini in lavorazione
    - **Scorciatoia:** ++f2++ modifica la riga, ++f7++ stampa, ++esc++ torna alla pagina iniziale
    - **Permessi richiesti:** per **Elimina riga**, un utente senza il blocco delle cancellazioni

---

## A cosa serve

Mentre in [Gestione ordini](gestione-ordini.md) si parte dal cliente, qui si
vedono insieme gli ordini di tutti i clienti: è la schermata per ricontrollare
il lavoro della giornata e sistemare una riga sbagliata.

## Prerequisiti

Nessuno.

## La maschera

![Ordini in lavorazione](../../assets/img/facilets/ordini-in-lavorazione.png)

- A sinistra, **Ordini**: la ricerca e gli ordini, con il cliente, numero e
  data, e lo stato **Salvato** o **Emesso**. In alto quanti sono in
  lavorazione.
- A destra le righe dell'ordine scelto, con il numero dell'ordine e il cliente
  nel titolo: **Articolo**, con sotto la partita e il prezzo (e, se ci sono,
  lotto, SSCC e scadenza), **Colli**, **Q.tà**, **Sconti** e **Importo**. Sotto,
  il **Totale ordine (IVA esclusa)** e i tasti **F2 - Modifica riga** ed
  **Elimina riga**.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| Ricerca |  | Una parte del nome del cliente o del numero dell'ordine: l'elenco si restringe a ogni lettera, e la riga scelta resta quella se l'ordine è ancora nell'elenco. | testo |

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Inizio** | ++esc++ | Torna alla pagina iniziale. |
| **F7 - Stampa** | ++f7++ | Stampa l'ordine scelto. |
| Tastiera (icona) |  | Apre la [tastiera a schermo](ricerche.md#la-tastiera-a-schermo) sulla ricerca. |
| **F2 - Modifica riga** | ++f2++ | Apre la riga scelta nell'[Inserimento ordini](inserimento-ordini.md), al passo 5. Anche ++enter++ o ++space++ sulla riga. |
| **Elimina riga** |  | Toglie la riga scelta, dopo la conferma. |

## Come si fa

### Correggere la quantità di una riga

1. Cerca l'ordine per cliente o numero e toccalo.
2. Tocca la riga e poi **F2 - Modifica riga**.
3. Correggi **Colli**, **Quantità** o **Prezzo** con il tastierino.
4. Tocca **F2 - Salva riga**: si torna qui, con la riga e il totale aggiornati.

### Togliere una riga

1. Tocca l'ordine e la riga.
2. Tocca **Elimina riga** e rispondi **Sì**: la riga sparisce e il totale si
   aggiorna.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Confermi la Cancellazione...* | Hai toccato **Elimina riga**. La risposta proposta è **No**. | **Sì** toglie la riga; con **No** l'ordine non si tocca. |
| *Cancellazioni non abilitate per l' utente !* | **Elimina riga** con un utente che ha il blocco delle cancellazioni. | Fai togliere la riga a un utente abilitato, o fai togliere il blocco in [Utenti](../anagrafiche/utenti.md). |
| *Documento non modificabile !* | **F2 - Modifica riga** o **Elimina riga** su un ordine che nel frattempo non è più salvato né emesso, per esempio perché è stato evaso. Compare anche toccando **F2 - Salva riga** nella riga aperta, se l'ordine è cambiato mentre la correggevi. | Nessuna: l'ordine non si cambia più da qui. |
| *Il record è stato modificato da un altro nodo della rete.* | **F2 - Salva riga** nella riga aperta: mentre la correggevi, un altro operatore l'ha corretta e salvata. La riga non si salva e l'ordine non si tocca. | Esci dalla riga, riaprila con **F2 - Modifica riga**, verifica cosa è cambiato e rifai le tue correzioni. |
| *Il record è stato cancellato da un altro nodo della rete.* | **F2 - Salva riga** nella riga aperta: mentre la correggevi, un altro operatore l'ha tolta. | Esci dalla riga: l'elenco si aggiorna. |
| *L'ordine n. …/… non è stato emesso: la giacenza non è aggiornata.<br>Riaprilo e salvalo di nuovo.* | Dopo una riga corretta o tolta, o all'uscita dalla riga, l'ordine non si è potuto emettere, per esempio per un errore del collegamento con gli archivi; prima compare il messaggio dell'errore. L'ordine resta **Salvato** e la giacenza non tiene conto delle sue righe. | Tocca una riga dell'ordine, **F2 - Modifica riga** e salvala: l'ordine si emette. Se l'avviso si ripete, chiama l'assistenza. |

## Note

Un ordine di un cliente è sempre **Emesso**: è l'emissione che fa calare la
giacenza. Mentre correggi una riga l'ordine resta emesso; solo quando tocchi
**F2 - Salva riga** si riapre il tempo di scrivere la riga e si riemette
subito dopo. Uscendo dalla riga senza salvarla l'ordine non si tocca.
Togliendo una riga, un ordine emesso si riapre e si riemette.
Un ordine rimasto **Salvato**, per esempio perché qualcuno lo sta correggendo
in Facile, non si emette uscendo dalla riga senza salvarla, né togliendone una
riga: si emette quando ne salvi una riga. Se un errore interrompe
l'operazione, un ordine che era emesso torna comunque **Emesso**.

## Vedi anche

- [Inserimento ordini](inserimento-ordini.md)
- [Gestione ordini](gestione-ordini.md)
