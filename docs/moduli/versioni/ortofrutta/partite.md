---
title: Partite
description: Scheda e stampa del riepilogo di una partita, riepilogo di più partite, fogli di intestazione e passaggio delle partite aperte da un anno all'altro.
modulo: Ortofrutta
maschera_id: IDD_ORT_RIEPILOGO_PARTITA
---

# Partite

Cinque voci di menu che girano tutte intorno alla stessa cosa: sapere **come sta
andando una partita** e che cosa si deve al produttore.

!!! info "In sintesi"

    - **Percorso:** Menu ▸ Ortofrutta ▸ Scheda Riepilogo Partita *(e le voci seguenti)*
    - **Scorciatoia:** ++f2++ totali, ++f3++ stampa, ++f5++ email, ++esc++ esce
    - **Prerequisiti:** la partita deve esistere come [carico merci](../../magazzino/carico-merci.md)

---

## Scheda Riepilogo Partita

È la finestra centrale del modulo: una partita alla volta, riga per riga.

### I campi in alto

| Campo | Descrizione |
|---|---|
| **Fornitore** | Il produttore che ha conferito. Si sceglie col codice o con ++f10++. |
| **Deposito** | `TUTTI`, la scelta proposta, mostra la partita intera, in tutti i depositi; scegliendo un deposito si vede solo quella parte della partita. Vedi [La partita su più depositi](#la-partita-su-piu-depositi). |
| **Partita** | Il numero della partita, cioè il numero del documento di carico. |
| **Movimenti** | `DEL GIORNO` mostra i movimenti della sola data indicata; `FINO AL GIORNO` tutto il venduto fino a quella data compresa. |
| **Data** | La data a cui riferire il conteggio. |
| **Formato** | `SINTETICO` una riga per articolo, `DETTAGLIATO` anche le singole vendite. |
| **Tipo Doc.** | Quali documenti considerare: `TUTTI`, `FATTURE`, `ORDINI` o `ALTRI`. |

!!! tip "I tasti + e − cambiano il formato"

    Il **+** del tastierino passa a `DETTAGLIATO`, il **−** torna a `SINTETICO`:
    è più rapido che andare sulla casella.

### La griglia

Ogni riga è un articolo della partita, e racconta l'intero giro:

| Colonna | Che cosa dice |
|---|---|
| **Deposito**, **Codice**, **Descrizione**, **Misura** | Di quale articolo si tratta. |
| **Colli** e **Q.tà caricata**, **Prezzo di carico** | Quanto è entrato e a che valore. |
| **Imballaggio** | L'imballo con cui è arrivato. |
| **Giacenza** | Quanto ne resta: nella partita intera con `TUTTI`, nel deposito scelto altrimenti. |
| **Trasferiti** | Solo con un deposito scelto in **Deposito**: i colli entrati in quel deposito con un trasferimento, meno quelli usciti. |
| **Colli** e **Q.tà venduta**, **Prezzo di vendita**, **Totale** | Quanto è uscito e quanto ha reso. |
| **Prezzo fornitore**, **Totale fornitore** | Quanto di quel ricavo spetta al produttore. |

La differenza fra **Totale** e **Totale fornitore** è quello che resta al
grossista.

Su una riga, ++enter++ o un doppio clic aprono il **dettaglio**: le singole
vendite che compongono quel totale, con documento e cliente. Il dettaglio
segue la scelta di **Deposito**: con `TUTTI` mostra i movimenti di tutti i
depositi, e la colonna **Deposito** dice dove è stata fatta ogni vendita; con
un deposito, solo i movimenti di quel deposito.

Nel dettaglio i trasferimenti si riconoscono dalla riga azzurra, senza prezzi
né importi:

| Deposito scelto | Tipo Doc. | Cliente/Fornitore |
|---|---|---|
| `TUTTI` | `TRASFERIMENTO`, una riga sola per ogni trasferimento | da quale deposito a quale deposito |
| quello di partenza | `TRASF. USCITA` | il deposito dove è andata la merce |
| quello di arrivo | `TRASF. ENTRATA` | il deposito da cui è arrivata |

Gli altri movimenti interni, per esempio quelli di conto lavorazione, sono
anch'essi azzurri e portano `INT. USCITA` o `INT. ENTRATA`. Se un trasferimento
compare così, manca l'altra metà: il movimento nell'altro deposito non c'è o ha
quantità diverse.

In fondo ci sono i totali delle righe elencate: **VENDUTO**, meno i resi, e a
parte **TRASFERITI**, che con un deposito scelto sono gli entrati meno gli
usciti.

### La partita su più depositi

**Solo Ortofrutta.** Una partita trasferita da un deposito all'altro con un
DDT, per esempio dalla sede al mercato, resta **una partita sola**: stesso
numero, stessa etichetta, un solo conto al produttore. Come si configura il
trasferimento è spiegato in
[Trasferire merce e partite fra depositi](trasferimenti-fra-depositi.md).

La tendina **Deposito** decide come guardarla:

- con `TUTTI` si vede la partita intera: il carico, le vendite di **tutti** i
  depositi e la giacenza totale. I trasferimenti non contano, perché la merce
  che esce da un deposito entra nell'altro. È la vista da usare per il conto al
  produttore;
- con un deposito si vede quella parte della partita: il carico conta solo se
  la partita è stata caricata in quel deposito, la colonna **Trasferiti** dice
  quanti colli vi sono entrati meno quelli usciti, e venduto e giacenza sono
  quelli di quel deposito.

Il trasferimento non è mai una vendita: non compare nel venduto della partita,
né con `TUTTI` né con un deposito. I movimenti delle causali di conto
lavorazione, che sono anch'esse movimenti interni, con un deposito scelto
compaiono fra i **Trasferiti**.

Nel dettaglio, **F2 - Varia** cambia il **prezzo del fornitore** della vendita
selezionata (solo per gli amministratori). Il prezzo nuovo si scrive insieme
sul movimento e sulla riga del documento di vendita, così resta anche se il
documento viene annullato e riemesso: l'emissione prende il prezzo del
fornitore dalla riga. Se la riga del documento non si trova, Facile non
cambia niente e avvisa *Non è stata trovata la riga del documento da cui nasce
il movimento: il prezzo non è stato variato.*; se la scrittura non riesce, la
finestra resta aperta con il prezzo di prima. Sulle righe azzurre dei
trasferimenti e degli altri movimenti interni il prezzo non si varia.

### I comandi

| Pulsante | Tasto | Effetto |
|---|---|---|
| **F2 - Totali** | ++f2++ | Apre il conto della partita — spese, acconti e netto al produttore. Vedi sotto. |
| **F3 - Stampa** | ++f3++ | Stampa il riepilogo come è a video. |
| **F4 - Confronto** | ++f4++ | Produce la stampa **Situazione Partita**: le stesse righe della griglia, il caricato a fronte del venduto e della quota del produttore. |
| **F5 - Email** | ++f5++ | Fa la stessa stampa e **la spedisce per posta**, tipicamente al produttore. |
| **F6 - Partite Generate** | ++f6++ | Le partite nate da questa per lavorazione: una partita selezionata o confezionata ne genera altre. |
| **F7 - Partita Originale** | ++f7++ | Il percorso inverso: da dove viene questa partita. |

!!! note "Per l'email servono due impostazioni"

    Il mittente qui **non** è quello dell'utente ma quello della postazione. Se
    manca, Facile dice *Mittente Email non impostato !*; se non è configurato il
    server di posta della ditta, *SMTP Server non impostato !*. Si sistemano
    nelle [impostazioni della postazione](../../utility/impostazioni-postazione.md)
    e nella scheda della [ditta](../../anagrafiche/ditte.md).

### I totali della partita (F2)

È il conto della resa del conferimento, sulla partita intera: le vendite di
tutti i depositi, senza i trasferimenti.

A sinistra le spese da trattenere:

| Campo | Descrizione |
|---|---|
| **Trasporto Acquisto** | Il trasporto per portare la merce dal produttore. |
| **Trasporto Vendita** | Il trasporto per consegnarla ai clienti. |
| **Frigo - Ritorni** | Cella frigorifera e merce tornata indietro. |
| **Intermediari** | Quanto è andato ai mediatori. |
| **Provvigione** | La provvigione del grossista. |
| **Spese Imballaggi** | Il costo degli imballi. |
| **Spese Manodopera** | La manodopera di selezione e confezionamento. |

Al centro **cinque acconti**, ciascuno con il suo importo e la sua data: gli
anticipi già dati al produttore mentre la partita si vendeva.

A destra il conto:

| Voce | Che cos'è |
|---|---|
| **Ricavo Merce** | Quanto ha reso il venduto. |
| **Note Credito** | Quanto è stato stornato. |
| **Costo Merce** | Il valore della merce conferita. |
| **Spese** | La somma delle spese di sinistra. |
| **Acconti** | La somma degli acconti. |
| **Ricavo Netto** | **Quello che resta da pagare al produttore.** |

In fondo **Fine Vendita**, la data in cui la partita si è esaurita, e la casella
**Controllo Effettuato**, da spuntare quando il conto è stato verificato.

## Stampa Riepilogo Partita

È **la stessa finestra**, aperta in sola stampa: gli stessi campi e la stessa
griglia, ma l'unico comando è **F2 - Stampa**. Si usa quando si vuole il foglio
e basta, senza rischiare di toccare i totali.

## Riepilogo Partite

Guarda **più partite insieme** invece di una sola.

| Campo | Descrizione |
|---|---|
| **Dal**, **Al** | Il periodo dei conferimenti. |
| **Da Partita**, **A Partita** | L'intervallo dei numeri. |
| **Deposito** | `TUTTI`, oppure un deposito solo. Vale per i due formati **Utile da conferimento**, che allora contano le vendite di quel deposito e ripartiscono le spese in proporzione; gli altri formati riguardano sempre la partita intera: scegliendoli il campo torna a `TUTTI` e non si può cambiare. |
| **Fornitori** | Uno o più produttori; il pulsante **…** apre l'elenco da cui spuntarli. |
| **Formato** | Quale stampa produrre (vedi sotto). |

| Formato | Che cosa dà |
|---|---|
| `STANDARD` | Il riepilogo di tutte le partite del periodo. |
| `STANDARD - PARTITE APERTE` | Lo stesso, ma solo per le partite non ancora chiuse. |
| `UTILE DA CONFERIMENTO DETTAGLIATO` | Quanto ha reso ogni conferimento, riga per riga. |
| `UTILE DA CONFERIMENTO RIEPILOGO` | Lo stesso, totalizzato. |
| `PARTITE APERTE` | L'elenco di quelle ancora da finire. |
| `PARTITE CHIUSE` | L'elenco di quelle esaurite. |

## Fogli Intestazione

Stampa i **fogli su cui si segna la vendita a mano** durante la giornata di
mercato, già intestati con i dati della partita.

| Campo | Obbl. | Descrizione |
|---|:---:|---|
| **Partita** | | Il numero della partita da intestare. |
| **Numero Copie** | ● | Quanti fogli stampare. |

!!! note "Partita a zero: fogli non intestati"

    Lasciando **Partita** vuota il programma non stampa i fogli di una partita
    in particolare: prende la prima partita dell'anno solo per avere un
    riferimento e avverte il modello di stampa che non è una partita vera. Che
    cosa compaia sul foglio in quel caso lo decide il modello.

    Con **Numero Copie** a zero non si stampa: il programma emette un segnale
    acustico e riporta il cursore sul campo.

## Esportazione e Importazione Partite Aperte

Servono a **portare nel nuovo esercizio la merce ancora invenduta**.

A fine anno, dall'esercizio vecchio, **Esportazione Partite Aperte** chiede
*Confermi l' esportazione delle partite aperte ?* e scrive il file
`partiteaperte.txt` nella cartella **out** del programma. Finito, dice
*Esportazione conclusa regolarmente !*.

Nel nuovo esercizio si mette quel file nella cartella **in** e si lancia
**Importazione Partite Aperte**, che chiede *Vuoi importare le partite aperte ?*
e ricrea le partite, ciascuna con il ricordo di quella da cui viene.

!!! warning "Si importa solo l'anno immediatamente precedente"

    Il file porta scritto l'anno da cui è uscito, e l'importazione lo accetta
    **solo se è l'anno prima di quello su cui si sta lavorando**. Se non lo è,
    Facile risponde *Anno File di Interscambio non Valido!* e non importa
    niente: non si può saltare un esercizio.

**I messaggi**

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Impossibile aprire il file !* | La cartella **out** (o **in**) non esiste, o il file è aperto altrove. | Controllare la cartella e chiudere chi tiene aperto il file. |
| *File di Interscambio non Valido!* | Il file non è un file di interscambio di Facile. | Si è preso il file sbagliato. |
| *Versione File di Interscambio non Valida!* | Il file viene da una versione diversa del programma. | Esportare di nuovo con la versione in uso. |
| *Anno File di Interscambio non Valido!* | L'anno del file non è quello precedente. | Vedi l'avviso qui sopra. |
| *Formato Record Sconosciuto!* | Il file è danneggiato. | Rifare l'esportazione. |

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il movimento è un trasferimento, non una vendita: non c'è un prezzo del fornitore da variare.* | **F2 - Varia** su una riga azzurra del dettaglio, cioè un trasferimento fra depositi o un altro movimento interno. | Scegli la riga di una vendita. |
| *Non è stata trovata la riga del documento da cui nasce il movimento: il prezzo non è stato variato.* | Con **F2 - Varia** del dettaglio, la riga del documento di vendita collegata alla vendita non c'è più o è cambiata. | Controlla il documento di vendita; il prezzo non è stato toccato. |


- [Chiusura della vendita](chiusura-vendita.md)
- [Carico Merci](../../magazzino/carico-merci.md)
