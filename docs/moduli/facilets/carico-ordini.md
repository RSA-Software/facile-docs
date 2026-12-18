---
title: Carico ordini
description: "Il Carico ordini di FacileTS: gli ordini ai fornitori da ricevere, le righe con il ricevuto sull'ordinato, la pesatura della merce arrivata e la chiusura dell'ordine."
modulo: FacileTS
maschera_id: IDD_CARICO_ORD
---

# Carico ordini

La schermata della merce in arrivo: gli ordini ai fornitori ancora da ricevere,
riga per riga, con quanto è già arrivato. Da qui si pesa e si carica la merce,
e si chiude l'ordine quando è finito.

!!! info "In sintesi"

    - **Percorso:** Pagina iniziale ▸ Merce in arrivo ▸ Carico ordini
    - **Scorciatoia:** ++f2++ pesa e carica, ++f8++ chiude l'ordine, ++esc++ torna alla pagina iniziale
    - **Permessi richiesti:** nessuno
    - **All'avvio:** si apre da sola con **Carico ordini** nelle [Impostazioni](impostazioni.md)

---

## A cosa serve

Quando arriva un camion, l'operatore cerca l'ordine del fornitore, sceglie la
riga dell'articolo arrivato e la pesa: ogni pesata confermata diventa merce
caricata in magazzino e si scala dall'ordine. Quando dal fornitore non arriverà
altro, l'ordine si chiude anche se non è stato ricevuto tutto.

## Prerequisiti

Prima di usare questa maschera occorre:

- un ordine al fornitore emesso nell'anno, fatto in Facile;
- per pesare con la bilancia e stampare le etichette, la bilancia e le
  stampanti indicate nel [file di configurazione](avvio.md#il-file-di-configurazione).

## La maschera

![Carico ordini](../../assets/img/facilets/carico-ordini.png)

- A sinistra, **Ordini da ricevere**: la ricerca e gli ordini ai fornitori
  emessi o evasi in parte, dal più vecchio. Per ogni ordine numero, fornitore,
  data e vettore, e lo stato.
- A destra, **Righe dell'ordine** scelto: articolo e codice, **Ricevuto /
  ordinato** con la barra di avanzamento, **Colli** e **Prezzo**. In alto
  quante righe ha l'ordine e quante sono complete. Sotto, i tasti **F2 - Pesa e
  carica** e **F8 - Chiudi ordine**.

Lo stato dell'ordine dipende da quanto è arrivato:

| Stato | Colore | Quando |
|---|---|---|
| **Da ricevere** | blu | Non è arrivato ancora niente. |
| **In parte** | giallo | Almeno una riga ha ricevuto meno dell'ordinato. |
| **Ricevuto** | verde | Tutte le righe hanno ricevuto almeno l'ordinato. |

Le righe ricevute in parte — qualcosa è arrivato, ma meno dell'ordinato — sono
in rosso e in grassetto; una riga che ha ricevuto l'ordinato, o di più, è
completa.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| Ricerca degli ordini |  | Una parte del numero o del fornitore: l'elenco si restringe a ogni lettera. Vuota, mostra in grigio *Cerca fornitore o numero*. | testo |

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Inizio** | ++esc++ | Torna alla pagina iniziale. |
| Tastiera (icona) |  | Apre la [tastiera a schermo](ricerche.md#la-tastiera-a-schermo) sulla ricerca. |
| **F2 - Pesa e carica** | ++f2++ | Apre la [pesatura](pesatura.md) della riga scelta. Anche ++enter++, ++space++ o ++f10++ su una riga. |
| **F8 - Chiudi ordine** | ++f8++ | Segna l'ordine come ricevuto, dopo la conferma: l'ordine sparisce dall'elenco. |

## Come si fa

### Ricevere la merce di un ordine

1. Scrivi nella ricerca il numero dell'ordine o il nome del fornitore.
2. Tocca l'ordine: a destra compaiono le sue righe.
3. Tocca la riga dell'articolo arrivato.
4. Tocca **F2 - Pesa e carica** e fai le pesate: vedi [Pesatura](pesatura.md).
5. Conferma il carico: tornato qui, la riga mostra il nuovo ricevuto e
   l'ordine diventa **In parte** o **Ricevuto**.

### Chiudere un ordine che non arriverà per intero

1. Tocca l'ordine.
2. Tocca **F8 - Chiudi ordine** e rispondi **Sì**: l'ordine non compare più fra
   quelli da ricevere.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Confermi la chiusura dell'ordine?<br><br>Scegliendo "SI" l'ordine sarà marcato come ricevuto e scomparirà dalla lista.* | Hai toccato **F8 - Chiudi ordine**. La risposta proposta è **No**. | **Sì** chiude l'ordine, che in Facile diventa evaso. |

## Note

Lo stato **Ricevuto** dell'elenco dice solo che è arrivato tutto: l'ordine
resta fra quelli da ricevere finché non lo chiudi con **F8 - Chiudi ordine**.

## Vedi anche

- [Pesatura](pesatura.md)
- [Partite](../versioni/ortofrutta/partite.md)
