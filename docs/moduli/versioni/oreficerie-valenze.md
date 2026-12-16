---
title: Valenze di lavorazione
description: La tabella delle valenze di lavorazione dell'oreficeria, con cui si attribuisce un costo di manodopera ai codici di lavorazione.
modulo: Oreficerie
maschera_id: IDD_VALENZE
---

# Valenze di lavorazione

La valenza è il costo di lavorazione: quanto vale, in denaro, la manodopera
associata a un certo tipo di lavoro sull'oro o sull'argento. Questa tabella
raccoglie le valenze e il loro importo.

!!! warning "Solo nella versione Oreficerie"

    Il ramo **Oreficerie** non è presente in tutte le installazioni: se la
    versione non è quella dell'oreficeria, **all'avvio il programma toglie
    l'intero ramo dalla barra dei menu**. Non trovarlo non è un guasto: la
    tua versione non ha questo modulo. Vedi
    [Versioni specifiche](index.md).

!!! info "In sintesi"

    - **Percorso:** Menu ▸ Oreficerie ▸ Inserimento Valenze di Lavorazione *(oppure* Modifica Valenze di Lavorazione*)*
    - **Scorciatoia:** nessuna; la maschera si apre dal menu
    - **Permessi richiesti:** nessun profilo predefinito; **Inserimento** e **Modifica** si abilitano separatamente per ogni utente da [Archivi ▸ Utenti](../anagrafiche/utenti.md)

---

## A cosa serve

Serve a tenere l'elenco delle lavorazioni con il loro costo, per non doverlo
ridigitare ogni volta. L'importo registrato qui è quello che il programma
propone quando la lavorazione viene richiamata.

L'elenco si stampa con **Menu ▸ Oreficerie ▸ Stampa Valenze di Lavorazione**.

!!! info "Dove la valenza viene richiamata"

    La valenza è un **valore di riferimento** che si tiene in tabella e si
    richiama per codice dove serve: è un prontuario, non un automatismo.

    Il valore che porta **non viene mai imposto**: dove compare è un importo
    **proposto**, che si può correggere sul momento senza toccare la
    tabella. La tabella si cambia quando cambia il riferimento per tutti,
    non per il singolo caso.

## Prerequisiti

*Nessuno.*

## La maschera

![Valenze di lavorazione](../../assets/img/versioni/oreficerie-valenze.png)

È una finestra unica, senza schede: la **barra dei comandi** e tre campi.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Codice** | ● | Identificativo della valenza. In modifica non si cambia. | Fino a 3 caratteri, convertiti in maiuscolo |
| **Descrizione** | ● | Il nome della lavorazione, come compare negli elenchi e nelle stampe. | Fino a 30 caratteri, convertiti in maiuscolo |
| **Importo** | | Il costo della lavorazione. | Numero con due decimali |

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - Salva** | ++f2++ | Registra la valenza. In inserimento la maschera si svuota per la successiva. |
| **F3 - Prec.** | ++f3++ | Passa alla valenza precedente. Sulla prima la maschera resta dove si trova. |
| **F4 - Succ.** | ++f4++ | Passa alla valenza successiva. Sull'ultima la maschera resta dove si trova. |
| **F5 - Cerca** | ++f5++ | Apre l'elenco delle valenze. |
| **F6 - Elimina** | ++f6++ | Cancella la valenza, previa conferma, e passa alla successiva (alla precedente, se era l'ultima). Se non ne resta nessuna la maschera si chiude. |
| **Ricarica** | | Rilegge la valenza dall'archivio, abbandonando le modifiche non salvate. |

Valgono inoltre:

| Comando | Scorciatoia | Effetto |
|---|---|---|
| Guida | ++f1++ | Apre questa pagina. |
| Chiusura | ++esc++ | Chiude la maschera. |

## Come si fa

### Registrare una lavorazione

1. Apri **Menu ▸ Oreficerie ▸ Inserimento Valenze di Lavorazione**.
2. Digita il **Codice** e la **Descrizione**: sono obbligatori, e il programma
   li scrive in maiuscolo.
3. Indica l'**Importo** della lavorazione.
4. Premi **F2 - Salva**. La maschera si svuota, pronta per la successiva.

### Ritrovare e modificare una valenza

1. Apri **Menu ▸ Oreficerie ▸ Modifica Valenze di Lavorazione**.
2. Premi **F5 - Cerca** e scegli la valenza dall'elenco, oppure scorri con
   **F3 - Prec.** e **F4 - Succ.**.
3. Correggi i campi e premi **F2 - Salva**.

### Scorrere le valenze

In **Modifica Valenze di Lavorazione** la maschera si apre sulla valenza con
il codice più alto, e **F3 - Prec.** e **F4 - Succ.** scorrono in ordine di
codice. Dopo **F5 - Cerca** seguono invece l'ordine dell'elenco, che parte per
descrizione.

Agli estremi la maschera non si chiude: sulla prima valenza **F3 - Prec.**, e
sull'ultima **F4 - Succ.**, lasciano in vista quella che c'è.

## Controlli e messaggi

Il codice e la descrizione sono obbligatori: se li lasci vuoti il programma
**emette un segnale acustico** e riporta il cursore sul campo mancante, senza
mostrare alcun messaggio.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Confermi la Cancellazione....* | Conferma richiesta da **F6 - Elimina**. | **Sì** elimina. La risposta preimpostata è **No**. |
| *Non è possibile eliminare il record poiché utilizzato in alcuni record del database.* | La voce è già usata da qualche parte. | Non si cancella finché è in uso. |
| *In archivio è già presente un record con lo stesso codice.* | Il codice digitato è già di un'altra voce. | Cambia codice. |
| *Il record è stato modificato da un altro nodo della rete.* | Un altro utente ha salvato la stessa voce mentre la modificavi. | Premi **Ricarica**, verifica cosa è cambiato e rifai le tue modifiche. |
| *Il record è stato cancellato da un altro nodo della rete.* | Un altro utente l'ha eliminata mentre la modificavi. | La maschera si chiude: non c'è più nulla da salvare. |

## Note

!!! note "Il codice non si cambia"

    Una volta registrata, la valenza si ritrova per codice: il codice non è
    modificabile in un secondo momento. Per cambiarlo occorre registrare una
    nuova valenza ed eliminare la vecchia.

## Vedi anche

- [Versioni specifiche](index.md)
- [Carico merci](../magazzino/carico-merci.md)
