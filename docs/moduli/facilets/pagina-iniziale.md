---
title: Pagina iniziale di FacileTS
description: "La pagina iniziale di FacileTS: i riquadri delle funzioni divisi per area, la funzione che si apre all'avvio, il cambio di operatore e la fine del lavoro."
modulo: FacileTS
maschera_id: IDD_FACILETS_DIALOG
---

# Pagina iniziale

È la prima schermata di FacileTS: da qui, con un tocco, si apre ogni funzione
del programma, e qui si torna quando la si chiude.

!!! info "In sintesi"

    - **Percorso:** si apre all'avvio
    - **Scorciatoia:** nessuna; ++esc++ chiede se chiudere il programma
    - **Permessi richiesti:** nessuno; tutti gli operatori vedono tutti i riquadri

---

## A cosa serve

Raccoglie in una pagina sola tutte le funzioni di FacileTS: quelle per gli
ordini dei clienti, quella per la merce in arrivo e quelle della postazione.
Anche quando la postazione è impostata per aprire da sola **Ordini touch** o
**Carico ordini**, chiudendo quella funzione si torna qui: il programma si
chiude solo con **Fine lavoro**.

## Prerequisiti

Nessuno.

## La maschera

![Pagina iniziale](../../assets/img/facilets/pagina-iniziale.png)

In alto la **testata**: la data di oggi, il saluto con il nome dell'utente
collegato, la ditta con il suo codice e l'anno di lavoro, e a destra
l'**operatore attivo**. Sotto, i riquadri in tre aree colorate. In fondo, in
piccolo, la versione del programma e il database su cui lavora (**FairCom
c-tree** o **PostgreSQL**).

## Campi

Non applicabile: la pagina non ha campi da compilare.

## Pulsanti e comandi

| Riquadro | Area | Cosa apre |
|---|---|---|
| **Ordini touch** | Ordini dei clienti | [Gestione ordini](gestione-ordini.md): clienti, ordini e righe in una schermata. |
| **Inserimento ordini** | Ordini dei clienti | [Inserimento ordini](inserimento-ordini.md): la riga d'ordine partendo dal fornitore e dalla partita. |
| **Ordini in lavorazione** | Ordini dei clienti | [Ordini in lavorazione](ordini-in-lavorazione.md): le righe degli ordini aperti. |
| **Input veloce** | Ordini dei clienti | [Input veloce](input-veloce.md): righe d'ordine in sequenza rapida. |
| **Carico ordini** | Merce in arrivo | [Carico ordini](carico-ordini.md): l'ordine fornitore e la pesatura della merce arrivata. |
| **Impostazioni** | Postazione | [Impostazioni](impostazioni.md): cosa aprire all'avvio e le opzioni degli ordini. |
| **Cambia operatore** | Postazione | La finestra di accesso, per entrare con un altro utente. |
| **Fine lavoro** | Postazione | Chiude FacileTS, dopo la conferma. |

Il riquadro della funzione che si apre da sola all'avvio porta l'etichetta
**All'avvio**: si sceglie nelle [Impostazioni](impostazioni.md).

## Come si fa

### Passare a un altro operatore

1. Tocca **Cambia operatore**.
2. Nella finestra di accesso scrivi nome utente e password del nuovo operatore.
3. Conferma: la testata mostra il nuovo utente e il suo operatore.

Se annulli la finestra di accesso, resta collegato l'utente di prima.

### Chiudere il programma

1. Tocca **Fine lavoro** (o premi ++esc++).
2. Alla domanda *Confermi l' uscita ?* rispondi **Sì**: FacileTS si chiude.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Confermi l' uscita ?* | Hai toccato **Fine lavoro** o premuto ++esc++ sulla pagina iniziale. La risposta proposta è **No**. | **Sì** chiude il programma; **No** resta sulla pagina. |
| *Impossibile collegarsi al Server !<br><br>Nome Utente o Password non Validi.* | **Cambia operatore** su FairCom c-tree: nome o password del nuovo operatore non sono giusti. La password distingue le maiuscole dalle minuscole. | Riprova con i dati giusti, o annulla per restare con l'utente di prima. |
| *Impossibile riaprire gli archivi con il nuovo utente.<br><br>Resta l' utente precedente.* | **Cambia operatore**: l'accesso è riuscito, ma gli archivi non si riaprono con il nuovo utente. | Il programma resta con l'utente di prima. Se succede di nuovo, rivolgiti all'assistenza. |

## Note

La testata si aggiorna da sola mentre la pagina resta aperta: la data cambia a
mezzanotte e il saluto è **Buongiorno** fino alle 13, **Buon pomeriggio** fino
alle 18 e **Buonasera** dopo.

## Vedi anche

- [Avvio e file di configurazione](avvio.md) — la funzione d'avvio e il database
- [Impostazioni](impostazioni.md)
- [Primo accesso](../../introduzione/primo-accesso.md) — la finestra di accesso
