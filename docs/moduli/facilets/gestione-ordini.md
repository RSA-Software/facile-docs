---
title: Gestione ordini (Ordini touch)
description: "La schermata Ordini touch di FacileTS: clienti, ordini e righe in tre colonne, per creare l'ordine di un cliente, aggiungerne, correggerne o toglierne le righe e stamparlo."
modulo: FacileTS
maschera_id: IDD_TOUCH_ORDER
---

# Gestione ordini

Clienti, ordini e righe in una schermata sola: si sceglie il cliente, si apre o
si crea il suo ordine e se ne gestiscono le righe.

!!! info "In sintesi"

    - **Percorso:** Pagina iniziale ▸ Ordini dei clienti ▸ Ordini touch
    - **Scorciatoia:** ++f3++ filtro dei clienti, ++f4++ nuovo ordine, ++f7++ stampa, ++esc++ torna alla pagina iniziale
    - **Permessi richiesti:** per **Elimina**, un utente senza il blocco delle cancellazioni
    - **All'avvio:** si apre da sola con **Ordini touch** nelle [Impostazioni](impostazioni.md)

---

## A cosa serve

È la schermata del banco: il cliente chiede la merce, l'operatore lo cerca,
crea l'ordine e aggiunge una riga per articolo, indicando la partita da cui
prendere la merce. Serve anche per rivedere l'ordine di un cliente che ne ha
già uno aperto, aggiungere o correggere righe e stamparlo.

## Prerequisiti

Prima di usare questa maschera occorre:

- il cliente in anagrafica, non cessato;
- gli articoli e, per indicare la partita, i carichi delle partite.

## La maschera

![Gestione ordini](../../assets/img/facilets/gestione-ordini.png)

Tre colonne:

- **Clienti** — la ricerca, il tasto **F3 - Solo con ordini aperti** e
  l'elenco: nome, e sotto codice e città. Il numero nel pallino è quello degli
  ordini aperti del cliente nell'anno. In alto a destra quanti clienti
  rispondono.
- **Ordini** — il tasto **F4 - Nuovo ordine** e gli ordini **salvati** o
  **emessi** dell'anno del cliente scelto: numero e registro, data e numero di
  righe, e lo stato, **Salvato** in giallo o **Emesso** in verde. In alto
  quanti sono aperti.
- **Righe dell'ordine** — una riga per articolo: descrizione, e sotto partita
  e origine; **Colli**, **Q.tà** con l'unità di misura, **Prezzo**. Sotto
  l'elenco il **Totale ordine (IVA esclusa)** e i tasti **Aggiungi**,
  **Modifica** ed **Elimina**.

Sotto il titolo la riga grigia ricorda il cliente e l'ordine scelti.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| Ricerca dei clienti |  | Una parte del nome del cliente, in qualunque punto. La ricerca parte da sola dal terzo carattere; con la [tastiera a schermo](ricerche.md#la-tastiera-a-schermo) parte quando premi **OK**. Cancellato il testo, torna l'elenco completo. | testo |

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Inizio** | ++esc++ | Torna alla pagina iniziale. |
| **F7 - Stampa** | ++f7++ | Stampa l'ordine scelto. Un ordine salvato viene prima ricalcolato. |
| Tastiera (icona) |  | Apre la [tastiera a schermo](ricerche.md#la-tastiera-a-schermo) sulla ricerca dei clienti. |
| **F3 - Solo con ordini aperti** | ++f3++ | Mostra solo i clienti con almeno un ordine salvato o emesso nell'anno. Acceso è blu pieno; un secondo tocco lo spegne. |
| **F4 - Nuovo ordine** | ++f4++ | Crea un ordine per il cliente scelto e apre la [riga ordine](riga-ordine.md) per la prima riga. Se c'è qualcosa da guardare o da scegliere prima (fido superato, scaduti, note, destinazioni, registro) si apre la schermata [Nuovo ordine](nuovo-ordine.md). Se torni qui senza aver salvato nessuna riga, l'ordine vuoto si cancella. |
| **Aggiungi** |  | Apre la [riga ordine](riga-ordine.md) per una riga nuova dell'ordine scelto. |
| **Modifica** |  | Apre la riga scelta per correggerla. |
| **Elimina** |  | Toglie la riga scelta dall'ordine, dopo la conferma. |

++f2++, o ++enter++ nella ricerca, cerca subito senza aspettare il terzo carattere; le frecce scorrono gli elenchi.

## Come si fa

### Prendere l'ordine di un cliente

1. Scrivi nella ricerca una parte del nome del cliente.
2. Tocca il cliente nell'elenco.
3. Tocca **F4 - Nuovo ordine**.
4. Se si apre la schermata **Nuovo ordine**, guarda la situazione del cliente,
   scegli destinazione e registro e tocca **F2 - Crea ordine**.
5. Nella [riga ordine](riga-ordine.md) scegli l'articolo, la partita, colli,
   quantità e prezzo, e tocca **F2 - Salva riga**.
6. Per le altre righe tocca **Aggiungi**: l'ordine compare fra gli **Ordini**
   come **Emesso**, con le righe e il totale.

### Aggiungere righe a un ordine già emesso

1. Scegli il cliente e, fra gli **Ordini**, l'ordine.
2. Tocca **Aggiungi** e compila la riga.
3. Tocca **F2 - Salva riga**: la riga si aggiunge e l'ordine torna **Emesso**,
   con il totale aggiornato.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Mostrati 500 di …: scrivi nella ricerca per trovare gli altri* | Avviso sopra l'elenco: i clienti che rispondono sono più di 500, e l'elenco mostra i primi 500 in ordine di nome. | Scrivi nella ricerca una parte del nome. |
| *Documento non modificabile !* | **Aggiungi**, **Modifica** o **Elimina** su un ordine che nel frattempo non è più salvato né emesso, per esempio perché è stato evaso. L'elenco degli ordini si aggiorna e l'ordine sparisce. | Nessuna: l'ordine non si cambia più da qui. |
| *Cancellazioni non abilitate per l' utente !* | **Elimina** con un utente che ha il blocco delle cancellazioni. | Fai togliere la riga a un utente abilitato, o fai togliere il blocco in [Utenti](../anagrafiche/utenti.md). |
| *Confermi la cancellazione dell' articolo dall' ordine ?* | Hai toccato **Elimina**. La risposta proposta è **No**. | **Sì** toglie la riga; un ordine emesso resta **Emesso** e il totale si aggiorna. |
| *L'ordine n. …/… non è stato emesso: la giacenza non è aggiornata.<br>Riaprilo e salvalo di nuovo.* | Dopo una riga aggiunta, corretta o tolta, o all'uscita dalla riga ordine, l'ordine non si è potuto emettere, per esempio per un errore del collegamento con gli archivi; prima compare il messaggio dell'errore. L'ordine resta **Salvato** e la giacenza non tiene conto delle sue righe. | Scegli l'ordine, tocca **Modifica** su una riga e salvala con **F2 - Salva riga**: l'ordine si emette. Se l'avviso si ripete, chiama l'assistenza. |

## Note

Un ordine di un cliente è sempre **Emesso**: è l'emissione che fa calare la
giacenza degli articoli appena entrano nell'ordine. Mentre la
[riga ordine](riga-ordine.md) è aperta, con **Aggiungi** o **Modifica**,
l'ordine resta emesso; solo quando tocchi **F2 - Salva riga** si riapre il
tempo di scrivere la riga e si riemette subito dopo, ricalcolato. Uscendo dalla
riga senza salvarla, l'ordine non si tocca. Con **Elimina** un ordine emesso
si riapre per togliere la riga e si riemette.

Un ordine rimasto **Salvato**, per esempio perché qualcuno lo sta correggendo
in Facile, non si emette uscendo dalla riga senza salvarla, né togliendone una
riga: resta salvato. Si emette quando ne salvi una riga.

Se un errore interrompe il salvataggio, un ordine che era emesso torna
comunque **Emesso**.
Quando nemmeno l'emissione riesce, compare l'avviso *L'ordine n. …/… non è
stato emesso* (vedi sopra).

L'elenco dei clienti mostra solo i clienti attivi: quelli con una data di
cessazione, o sostituiti da un altro cliente, non ci sono.

## Vedi anche

- [Riga ordine](riga-ordine.md)
- [Nuovo ordine](nuovo-ordine.md)
- [Ordini in lavorazione](ordini-in-lavorazione.md)
- [Ricerche, tastiera e ultimi prezzi](ricerche.md)
