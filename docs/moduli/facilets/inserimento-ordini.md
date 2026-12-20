---
title: Inserimento ordini
description: "L'Inserimento ordini di FacileTS in cinque passi: fornitore, partita, articolo, cliente, quantità e prezzo. La riga va nell'ordine aperto del cliente o in uno nuovo."
modulo: FacileTS
maschera_id: IDD_TS_INSERIMENTO
---

# Inserimento ordini

Una procedura in cinque passi che parte dalla **merce** invece che dal cliente:
si sceglie il fornitore, la sua partita e l'articolo, poi il cliente a cui
va, e infine colli, quantità e prezzo.

!!! info "In sintesi"

    - **Percorso:** Pagina iniziale ▸ Ordini dei clienti ▸ Inserimento ordini
    - **Scorciatoia:** ++f2++ avanti (al passo 5 salva la riga), ++esc++ indietro, ++f3++ filtro dei clienti al passo 4
    - **Permessi richiesti:** nessuno

---

## A cosa serve

È il modo di lavorare di chi ha davanti la merce appena arrivata e la
distribuisce ai clienti: per ogni partita di un fornitore si assegnano i colli
ai clienti, uno dopo l'altro. Dopo ogni riga salvata la procedura ricomincia
dal fornitore.

## Prerequisiti

Prima di usare questa maschera occorre:

- le partite dei fornitori, cioè i loro carichi, nell'anno di lavoro;
- i clienti in anagrafica.

## La maschera

![Inserimento ordini, scelta del fornitore](../../assets/img/facilets/inserimento-ordini.png)

In alto la **barra dei passi**: **Fornitore**, **Partita**, **Articolo**,
**Cliente**, **Quantità e prezzo**. Il passo in corso è evidenziato; quelli
conclusi hanno il segno di spunta e, sotto il nome, la scelta fatta. Toccando un
passo concluso si torna lì per cambiare la scelta. Sotto la barra c'è il
contenuto del passo.

| Passo | Cosa si vede | Cosa si fa |
|---|---|---|
| **1 Fornitore** | I fornitori a riquadri, con il logo o le iniziali: prima i **preferiti** dell'operatore, poi quelli con partite aperte, a pagine (**Pagina 1 di 4**, con le frecce). Sotto il nome, *Preferito* e il numero di partite aperte. | Tocca il fornitore. La ricerca restringe i riquadri a ogni lettera. |
| **2 Partita** | Le partite aperte del fornitore nell'anno, dalla più recente, con numero e data. | Tocca la partita. |
| **3 Articolo** | Gli articoli della partita, a riquadri, con i colli disponibili **nel deposito dell'operatore** e la foto, se c'è. Al mercato una partita caricata in sede ha colli solo se vi è arrivata con un [trasferimento](../versioni/ortofrutta/trasferimenti-fra-depositi.md). | Tocca l'articolo. |
| **4 Cliente** | La ricerca dei clienti e il tasto **F3 - Con ordini in lavorazione**, che mostra i clienti con un ordine aperto, uno per ordine. Con **Chiedi il registro** c'è anche il tasto **Registro:** con la lettera. | Tocca il cliente, o l'ordine aperto. |
| **5 Quantità e prezzo** | Un avviso con i colli ancora disponibili nella partita e il peso medio per collo; **Colli**, **Quantità** e **Prezzo** con il tastierino, **Ultimi prezzi**, l'origine e l'**Importo riga**. | Scrivi i valori e salva. |

![Inserimento ordini, quantità e prezzo](../../assets/img/facilets/inserimento-ordini-passo5.png)

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| Ricerca (passi 1 e 4) |  | Al passo 1 restringe i fornitori a ogni lettera; al passo 4 cerca i clienti per nome o codice, da sola dal terzo carattere o con ++enter++. | testo |
| **Registro** |  | Solo con **Chiedi il registro**: il tasto apre **Scegli il registro**, con tutti i registri. Si parte da quello dell'utente, se ne ha uno, altrimenti da quello degli ordini della ditta; scegliendo un ordine in lavorazione si prende il suo. | registri |
| **Colli** |  | I colli per il cliente. | intero |
| **Quantità** | ● | La quantità, nell'unità di misura dell'articolo. | fino a 99.999,999, tre decimali |
| **Prezzo** | ● | Il prezzo unitario. Può essere zero solo con **Accetta prezzi a zero** nelle [Impostazioni](impostazioni.md). | fino a quattro decimali |
| **Origine** |  | Proposta dall'articolo; il tasto apre la tabella delle origini, con le righe alte, comode col tocco. | tabella delle origini |

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Inizio** |  | Torna alla pagina iniziale; con colli, quantità o prezzo scritti e non salvati chiede conferma. |
| **Indietro** | ++esc++ | Torna al passo prima; dal passo 1 esce, come **Inizio**. |
| **F2 - Avanti** | ++f2++ | Conferma la scelta evidenziata nel passo e va al successivo. |
| **F2 - Salva riga** | ++f2++ | Al passo 5, al posto di **Avanti**: controlla e salva la riga. |
| **F3 - Con ordini in lavorazione** | ++f3++ | Al passo 4: mostra i clienti con un ordine salvato o emesso, ciascuno con il numero e la data dell'ordine. |
| **Ultimi prezzi** |  | Al passo 5: gli [ultimi prezzi](ricerche.md#ultimi-prezzi) praticati per l'articolo. |

## Come si fa

### Assegnare a un cliente i colli di una partita

1. Tocca il fornitore.
2. Tocca la partita.
3. Tocca l'articolo.
4. Cerca il cliente e toccalo.
5. Batti **Colli**, **Quantità** e **Prezzo** sul tastierino.
6. Tocca **F2 - Salva riga**: la procedura torna al passo 1 e sotto il titolo
   dice in quale ordine è andata la riga, per esempio *Riga salvata
   nell'ordine 18/A di …*.

### In quale ordine va la riga

La riga va nell'**ordine aperto** del cliente — salvato o emesso, sullo stesso
registro e compatibile con la riga — e, se non ce n'è uno, in un ordine
nuovo. Un ordine emesso si riapre per scrivere la riga e si riemette subito
dopo, come in [Gestione ordini](gestione-ordini.md), anche se un errore
interrompe il salvataggio. Un ordine nuovo creato per la riga, se la riga non
si salva, si cancella. Scegliendo al passo 4 un ordine in lavorazione, la riga
va in quell'ordine.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Partita chiusa !* | Al passo 2 hai scelto una partita che nel frattempo è stata chiusa. | Scegli un'altra partita. |
| *Numero Colli non impostato!<br><br>Vuoi Continuare ?* | **Colli** è zero. La risposta proposta è **No**. | **No** torna sui colli; **Sì** salva lo stesso. |
| *Colli impostati non disponibili!<br><br>Vuoi Continuare ?* | I colli sono più di quelli ancora disponibili nella partita. La risposta proposta è **No**. | **No** torna sui colli; **Sì** salva lo stesso. |
| *Q.ta difforme dalla media !<br><br>Vuoi Continuare ?* | La quantità si scosta di più del 15% dal peso atteso, cioè dai **colli indicati per il peso medio di un collo** dell'articolo. Non compare con **Niente avvisi sulle quantità** nelle Impostazioni, né quando l'articolo non ha un peso medio o i colli sono zero. | **No** torna sulla quantità; **Sì** salva lo stesso. |
| *Data esterna all' esercizio<br>corrente<br><br>Impossibile continuare !* | La data di oggi non è nell'anno su cui stai lavorando. | Entra nell'anno giusto. |
| *Impossibile riaprire l'ordine …: la riga non è stata salvata.* | La riga andava in un ordine emesso, ma l'ordine non si è potuto riaprire, per esempio perché nel frattempo è stato evaso. Si resta al passo 5. | Salva di nuovo: la riga andrà in un altro ordine aperto o in uno nuovo. |
| *L'ordine n. …/… non è stato emesso: la giacenza non è aggiornata.<br>Riaprilo e salvalo di nuovo.* | La riga è salvata, o il salvataggio si è interrotto per un errore, ma l'ordine non si è potuto emettere; prima compare il messaggio dell'errore. L'ordine resta **Salvato** e la giacenza non tiene conto delle sue righe. | Salva un'altra riga per lo stesso cliente, o correggi una riga dell'ordine da [Ordini in lavorazione](ordini-in-lavorazione.md): l'ordine si emette. Se l'avviso si ripete, chiama l'assistenza. |
| *Uscire senza salvare la riga?* | Esci con colli, quantità o prezzo scritti e non salvati. La risposta proposta è **No**. | **Sì** esce senza salvare. |
| *Mostrati 500 di …: scrivi nella ricerca per trovare gli altri* | Al passo 4: i clienti che rispondono sono più di 500. | Restringi la ricerca. |

Senza cliente, partita o articolo la riga non si salva: il programma suona e
torna al passo che manca. Lo stesso, tornando sul campo, con la quantità a zero
o con il prezzo a zero quando i prezzi a zero non sono accettati.

## Note

L'Inserimento ordini si usa anche per **correggere una riga** da
[Ordini in lavorazione](ordini-in-lavorazione.md): si apre direttamente al passo
5, con il titolo **Modifica riga**, e i passi da 1 a 4 sono già fissati e non
si cambiano. Il primo comando della barra si chiama **Ordine** e riporta a
Ordini in lavorazione.

## Vedi anche

- [Ordini in lavorazione](ordini-in-lavorazione.md)
- [Gestione ordini](gestione-ordini.md)
- [Impostazioni](impostazioni.md)
- [Partite](../versioni/ortofrutta/partite.md)
