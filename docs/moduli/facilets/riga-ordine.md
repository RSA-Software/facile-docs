---
title: Riga ordine
description: "La riga d'ordine di FacileTS: ricerca dell'articolo, scelta della partita aperta e dell'origine, colli, quantità e prezzo con il tastierino, ultimi prezzi praticati."
modulo: FacileTS
maschera_id: IDD_TOUCH_ROW
---

# Riga ordine

La schermata con cui si scrive una riga dell'ordine del cliente: l'articolo, la
partita da cui prendere la merce, l'origine, i colli, la quantità e il prezzo.

!!! info "In sintesi"

    - **Percorso:** [Gestione ordini](gestione-ordini.md) ▸ **F4 - Nuovo ordine**, **Aggiungi** o **Modifica**
    - **Scorciatoia:** ++f2++ salva la riga, ++f3++ filtro degli articoli, ++esc++ esce
    - **Permessi richiesti:** nessuno

---

## A cosa serve

Ogni articolo che il cliente prende diventa una riga. La riga dice anche **da
quale partita** esce la merce: così il venduto si lega al conferimento del
produttore, come nel resto della [versione Ortofrutta](../versioni/ortofrutta/index.md).
Il titolo dice **Nuova riga** o **Modifica riga**; sotto, il cliente e
l'ordine.

## Prerequisiti

Prima di usare questa maschera occorre:

- un ordine aperto del cliente, creato da [Gestione ordini](gestione-ordini.md);
- per indicare la partita, il carico della partita dell'articolo.

## La maschera

![Riga ordine](../../assets/img/facilets/riga-ordine.png)

- A sinistra, **Articolo**: la ricerca, il tasto **F3 - Solo con partite
  aperte** e l'elenco degli articoli, con il codice e il deposito sotto la
  descrizione. In alto a destra quanti ne sono stati trovati.
- In alto a destra l'**articolo scelto**, con codice, unità di misura e
  aliquota IVA, e il tasto **Ultimi prezzi**.
- Al centro, **Partita**: le partite aperte dell'articolo, ciascuna con numero,
  data, fornitore e colli ancora disponibili nel deposito dell'operatore,
  comprese le partite arrivate lì con un trasferimento; in fondo la voce **\*\*\*
  NESSUNA PARTITA \*\*\***. Sotto, il tasto dell'origine.
- A destra, **Colli, quantità e prezzo**, il **Totale riga** e il tastierino.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| Ricerca dell'articolo |  | Una parte della descrizione o il codice. La ricerca parte da sola dal terzo carattere, con ++enter++ o con **OK** della [tastiera a schermo](ricerche.md#la-tastiera-a-schermo). | testo |
| **Articolo** | ● | Si sceglie toccandolo nell'elenco. | — |
| **Partita** |  | La partita da cui esce la merce. Finché non ne tocchi una resta scelta **\*\*\* NESSUNA PARTITA \*\*\***. Le partite sono dalla più recente. | partite aperte dell'articolo |
| **Origine** |  | Il paese d'origine della merce. Se l'articolo ne ha una nelle sue classificazioni, è già proposta; il tasto **Origine: tocca per sceglierla** apre la tabella delle origini, con le righe alte, comode col tocco. | tabella delle origini |
| **Colli** |  | Il numero di colli. | intero |
| **Quantità** | ● | La quantità, nell'unità di misura dell'articolo, indicata fra parentesi accanto all'etichetta. | fino a 99.999,999, tre decimali |
| **Prezzo** | ● | Il prezzo unitario. **Ultimi prezzi** propone quelli già praticati per l'articolo. | fino a quattro decimali |
| **Totale riga** |  | Quantità per prezzo, calcolato. | — |

Il campo su cui scrive il tastierino è quello evidenziato: per passare a un
altro tocca il campo. **Canc** toglie l'ultima cifra.

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Ordine** |  | Torna a [Gestione ordini](gestione-ordini.md) senza salvare; con dati scritti chiede conferma. |
| **Esci** | ++esc++ | Come **Ordine**. |
| **F2 - Salva riga** | ++f2++ | Controlla e salva la riga, e torna a Gestione ordini. |
| **F3 - Solo con partite aperte** |  ++f3++ | Mostra solo gli articoli con almeno una partita aperta. All'apertura è acceso (blu pieno); un tocco lo spegne. |
| **Ultimi prezzi** |  | Apre gli [ultimi prezzi](ricerche.md#ultimi-prezzi) dell'articolo: il prezzo scelto diventa quello della riga. |
| Tastiera (icona) |  | Apre la [tastiera a schermo](ricerche.md#la-tastiera-a-schermo) sulla ricerca. |

## Come si fa

### Scrivere una riga con la partita

1. Scrivi nella ricerca le prime lettere dell'articolo, per esempio `ARA`.
2. Tocca l'articolo nell'elenco: compaiono le sue partite aperte.
3. Tocca la partita da cui esce la merce.
4. Controlla l'origine; per cambiarla tocca il suo tasto e scegline un'altra.
5. Tocca **Colli** e batti il numero sul tastierino, poi fai lo stesso con
   **Quantità** e **Prezzo**.
6. Tocca **F2 - Salva riga**: la riga compare nell'ordine, in Gestione ordini.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nessun Articolo Selezionato* | Hai salvato senza aver toccato un articolo nell'elenco. | Tocca l'articolo e salva di nuovo. |
| *E' stato indicato un numero di colli pari a zero!<br><br>Vuoi Continuare ?* | **Colli** è zero. La risposta proposta è **No**. | **No** torna sui colli; **Sì** salva lo stesso. |
| *Nessuna Partita selezionata!<br><br>Vuoi continuare ?* | L'articolo ha partite aperte, ma è rimasta scelta **\*\*\* NESSUNA PARTITA \*\*\***. | **No** per toccare la partita; **Sì** salva la riga senza partita. |
| *Il numero di colli della partita non è sufficiente!<br><br>Vuoi continuare ?* | Riga nuova: i colli chiesti sono più di quelli ancora disponibili nella partita scelta. | **No** torna sui colli; **Sì** salva lo stesso. |
| *Documento non modificabile !* | Hai toccato **F2 - Salva riga**, ma l'ordine nel frattempo non è più salvato né emesso, per esempio perché è stato evaso. La riga non si salva e si torna a Gestione ordini. | Nessuna: l'ordine non si cambia più da qui. |
| *L'ordine n. …/… non è stato emesso: la giacenza non è aggiornata.<br>Riaprilo e salvalo di nuovo.* | La riga è salvata, o il salvataggio si è interrotto per un errore, ma l'ordine non si è potuto emettere; prima compare il messaggio dell'errore. L'ordine resta **Salvato** e la giacenza non tiene conto delle sue righe. | Salva di nuovo la riga con **F2 - Salva riga**, o riaprila da Gestione ordini con **Modifica** e salvala: l'ordine si emette. Se l'avviso si ripete, chiama l'assistenza. |
| *Il record è stato modificato da un altro nodo della rete.* | In modifica: mentre la riga era aperta, un altro operatore l'ha corretta e salvata. La riga non si salva e l'ordine non si tocca. | Esci dalla riga, riaprila con **Modifica**, verifica cosa è cambiato e rifai le tue correzioni. |
| *Il record è stato cancellato da un altro nodo della rete.* | In modifica: mentre la riga era aperta, un altro operatore l'ha tolta. | Esci dalla riga: l'elenco si aggiorna. |
| *Uscire senza salvare la riga?* | Esci con **Ordine**, **Esci** o ++esc++ dopo aver scritto qualcosa. La risposta proposta è **No**. | **Sì** esce e la riga non si salva. |
| *Mostrati 500 di …: scrivi nella ricerca per trovare gli altri* | Avviso sopra l'elenco: gli articoli che rispondono sono più di 500. | Restringi la ricerca. |

Con la **quantità** o il **prezzo** a zero la riga non si salva: il programma
suona e porta il tastierino su quel campo.

## Note

Se l'ordine è **Emesso**, mentre la riga è aperta resta emesso. Solo quando
tocchi **F2 - Salva riga** il programma rilegge l'ordine, lo riapre il tempo
di scrivere la riga e lo riemette subito dopo, ricalcolato. Se un errore
interrompe il salvataggio, l'ordine emesso torna comunque **Emesso** e la riga
resta a video: puoi salvarla di nuovo.

L'ordine appena creato con **F4 - Nuovo ordine** e un ordine **Salvato** non
si riaprono: la riga si scrive e l'ordine si emette. Se esci senza salvare,
l'ordine nuovo rimasto senza righe si cancella, mentre quello salvato resta
salvato.

In modifica, se mentre la riga è aperta un altro operatore la corregge o la
toglie, salvando ricevi il messaggio d'errore e la riga non si sovrascrive.

Correggendo una riga che indica una partita ormai chiusa, la partita resta
quella: compare nell'elenco con **(chiusa)** o **(non disponibile)** accanto al
numero, e non si perde salvando.

## Vedi anche

- [Gestione ordini](gestione-ordini.md)
- [Ricerche, tastiera e ultimi prezzi](ricerche.md)
- [Partite](../versioni/ortofrutta/partite.md)
