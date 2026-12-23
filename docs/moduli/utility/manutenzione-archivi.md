---
title: Manutenzione degli archivi
description: I ricalcoli che rimettono a posto saldi ed esistenze, lo storico dei movimenti, il catalogo dati, la rinumerazione degli scontrini e le importazioni di servizio.
modulo: Utility
maschera_id: IDD_MAG_RICALCOLO_MAG
---

# Manutenzione degli archivi

Quando i saldi contabili non tornano con le schede, o l'esistenza di un articolo
non corrisponde ai suoi movimenti, il rimedio non è correggere il numero: è
**rifare il calcolo**. Queste voci ricostruiscono i totali a partire dai
movimenti, che restano l'unica verità.

!!! info "In sintesi"

    - **Percorso:**
        - Menu ▸ Utility ▸ Ricalcolo Saldi Contabili
        - Menu ▸ Utility ▸ Riporto Esistenze Magazzino Anno Precedente
        - Menu ▸ Utility ▸ Ricalcolo Movimenti di Magazzino
        - Menu ▸ Utility ▸ Valorizzazione Costi Movimenti
        - Menu ▸ Utility ▸ Aggiorna Catalogo Dati
        - Menu ▸ Utility ▸ Aggiungi Movimenti dell' Anno allo Storico
        - Menu ▸ Utility ▸ Rimuovi Movimenti dell' Anno dallo Storico
        - Menu ▸ Utility ▸ Rinumerazione Scontrini
        - Menu ▸ Utility ▸ Importa
        - Menu ▸ Utility ▸ Importa Foto
        - Menu ▸ Utility ▸ Installazione Software su PocketPC
    - **Scorciatoia:** ++f2++ avvia, ++esc++ esce
    - **Permessi richiesti:** nessun profilo predefinito; le singole voci di menu si abilitano per ogni utente da [Archivi ▸ Utenti](../anagrafiche/utenti.md)

---

## A cosa serve

| Voce di menu | A cosa serve |
|---|---|
| **Ricalcolo Saldi Contabili** | Rifà i saldi dei conti e i totali dei codici IVA dell'anno di lavoro a partire dai movimenti di [prima nota](../contabilita/registrazione-prima-nota.md). Il ricalcolo è un'operazione unica: se si interrompe, restano i saldi di prima. I totali IVA dell'anno precedente non si toccano. |
| **Riporto Esistenze Magazzino Anno Precedente** | Porta nell'anno in corso le esistenze finali dell'anno prima. La finestra si chiama *Riporto esistenze magazzino anno precedente*. |
| **Ricalcolo Movimenti di Magazzino** | Ricostruisce esistenze e progressivi a partire dai [movimenti](../magazzino/movimenti-magazzino.md). |
| **Valorizzazione Costi Movimenti** | Attribuisce ai movimenti il costo secondo il metodo scelto. |
| **Aggiorna Catalogo Dati** | Rifà il catalogo che permette di interrogare gli archivi come se fossero tabelle SQL, su tutte le tabelle o solo su quelle cambiate. È il passo che alcune procedure di assistenza richiedono prima di poter partire. |
| **Aggiungi Movimenti dell' Anno allo Storico** | Porta i movimenti dell'anno nello storico, da cui pescano le statistiche pluriennali. |
| **Rimuovi Movimenti dell' Anno dallo Storico** | Li toglie. |
| **Rinumerazione Scontrini** | Rinumera un intervallo di [scontrini](../vendite/scontrini.md). |
| **Importa** | Carica gli archivi da **fogli Excel**, uno alla volta: clienti, fornitori, articoli, listini e altri diciotto. Serve nel primo popolamento di un'installazione nuova. |
| **Importa Foto** | Carica le fotografie degli articoli da una cartella. **Solo Calzature.** |
| **Installazione Software su PocketPC** | Installa il programma sul palmare collegato. |

## Prerequisiti

Prima di lanciare un ricalcolo occorre:

- **una copia di sicurezza degli archivi**;
- che **nessun altro stia usando il programma**: i ricalcoli riscrivono totali
  su tutto l'archivio;
- del tempo: su archivi grandi durano parecchio e non si interrompono a metà
  senza conseguenze.

Per l'installazione su palmare serve ActiveSync installato sulla postazione.

## La maschera

![Ricalcolo movimenti di magazzino](../../assets/img/utility/manutenzione-archivi.png)

Sono finestre di selezione piccole, con il periodo e il deposito. Alcune voci
non hanno maschera: chiedono conferma e lavorano mostrando l'avanzamento.

## Campi

### Ricalcolo Movimenti di Magazzino

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Deposito** | | Il [deposito](../magazzino/depositi.md) da ricalcolare. Vuoto significa tutti. | codice |
| **Da Data**, **A Data** | ● | Il periodo dei movimenti da rileggere. | date |

### Valorizzazione Costi Movimenti

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Data Iniziale**, **Data Finale** | ● | Il periodo. | date |
| **Deposito** | | Restringe a un deposito. | codice |
| **Metodo** | ● | Come attribuire il costo. | `COSTO MEDIO PONDERATO`, `METODO LIFO`, `METODO FIFO`, `ULTIMO PREZZO ACQUISTO` |

### Riporto esistenze magazzino anno precedente

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Deposito** | | Il deposito su cui riportare le esistenze. | codice |

### Rinumerazione Scontrini

![Finestra Rinumerazione Scontrini](../../assets/img/utility/rinumerazione-scontrini.png)

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Dal Numero**, **Al Numero** | ● | L'intervallo di scontrini da rinumerare. | numeri |
| **Nuovo Numero Iniziale** | ● | Il numero da cui ripartire. | numero |

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - OK** | ++f2++ | Avvia l'elaborazione. |
| **Esci** | ++esc++ | Chiude senza fare nulla. |
| Elenco valori | ++f10++ o ++space++ | Sul **Deposito**, apre l'elenco. |

## Come si fa

### Rimettere a posto un'esistenza che non torna

1. Controlla prima **perché** non torna: il
   [giornale di magazzino](../magazzino/stampe-movimenti-magazzino.md)
   dell'articolo dice quali movimenti ci sono. Se manca un movimento, il
   ricalcolo non lo inventa.
2. **Fai una copia di sicurezza degli archivi.**
3. Apri **Menu ▸ Utility ▸ Ricalcolo Movimenti di Magazzino**.
4. Indica il **Deposito** e il periodo, e premi **F2 - OK**.

### Rimettere a posto un saldo contabile

1. Controlla la [scheda contabile](../contabilita/schede-contabili.md) del
   conto.
2. Fai la copia di sicurezza e lancia **Ricalcolo Saldi Contabili**.

### Valorizzare il magazzino con un metodo diverso

1. Apri **Valorizzazione Costi Movimenti**.
2. Indica il periodo e scegli il **Metodo**.
3. Premi **F2 - OK**: i movimenti del periodo prendono il costo secondo quel
   criterio, e con esso cambia il valore del magazzino.

### Alimentare le statistiche pluriennali

1. Apri **Aggiungi Movimenti dell' Anno allo Storico**.
2. Alla domanda rispondi **Sì**: la procedura prima toglie l'anno dallo storico
   e poi lo rimette, quindi si può rilanciare senza creare doppioni.

### Importare clienti o fornitori da un foglio Excel

1. Prepara il foglio: nella **prima riga** le intestazioni delle colonne,
   scritte come nella tabella qui sotto (maiuscole o minuscole non contano),
   dalla seconda riga in giù un cliente o un fornitore per riga. Si legge solo
   il **primo foglio** del file; l'ordine delle colonne è libero e quelle che
   non servono si possono omettere.
2. Lancia **Importa** e rispondi **Sì** a *Vuoi importare i clienti da un
   foglio EXCEL ?* (o a *Vuoi importare i Fornitori da un foglio Excel ?*),
   **No** agli altri archivi.
3. Scegli il file: va bene sia `.xlsx` sia `.xls`.
4. Rispondi **Sì** a *Vuoi procedere con l' importazione dei Clienti ?* (o
   *dei Fornitori*). Alla fine le anagrafiche sono in archivio.

Una riga con un **CODICE** che esiste già **aggiorna** quel cliente o quel
fornitore; un codice nuovo lo crea. Le righe senza **DESCRIZIONE** (per i
clienti, anche senza **DESCRIZIONE2**) si saltano.

| Colonna | Archivio | Contenuto |
|---|---|---|
| `CODICE` | tutti e due | Il codice. Se la colonna manca, il programma chiede se assegnare i codici da sé. |
| `DESCRIZIONE`, `DESCRIZIONE2` | tutti e due | La ragione sociale, su due righe. `DESCRIZIONE` è obbligatoria. |
| `INDIRIZZO`, `CAP`, `CITTA`, `PROV` | tutti e due | L'indirizzo. |
| `NAZIONE` | tutti e due | La nazione: il codice dell'archivio nazioni oppure la descrizione, come `ITALIA`. Se non si trova, il campo resta com'era. |
| `PIVA`, `CODFIS` | tutti e due | Partita IVA e codice fiscale. |
| `LISTINO`, `SCONTO` | tutti e due | Il listino e lo sconto. |
| `PAGAMENTO` | tutti e due | La descrizione del pagamento: si prende il pagamento che comincia così, e se non c'è viene creato, a rimessa diretta. |
| `CODPAG` | tutti e due | Il codice di un pagamento che esiste già; vince su `PAGAMENTO`. |
| `BANCA`, `CODBAN`, `IBAN` | tutti e due | La banca d'appoggio: per descrizione (creata se non c'è), per codice, o per IBAN. |
| `RIFERIMENTO` | tutti e due | La persona o l'ufficio da contattare. |
| `TEL1`, `TEL2`, `TEL3`, `CELL`, `FAX`, `MAIL`, `PEC`, `WEB` | tutti e due | Telefoni, email, posta certificata e sito. |
| `NOTE` | tutti e due | Le note dell'anagrafica. |
| `CODECO` | tutti e due | La categoria economica, per codice; se non esiste viene creata. |
| `CODAGE` | clienti | Il codice dell'agente, se esiste. |
| `SDI` | clienti | Il codice destinatario per la fattura elettronica. |
| `FIDO` | clienti | Il **Max. Fido** della scheda *Totali*. |
| `FIDELITY` | clienti | Il numero della tessera fedeltà. |
| `SESSO`, `DATANAS` | clienti | Per le persone fisiche: `M` o `U` per maschio, `F` o `D` per femmina, e la data di nascita. |
| `ACQUISIZIONE` | clienti | La data di acquisizione del cliente. |
| `AGE_DESCRIZIONE`, `AGE_INDIRIZZO`, `AGE_CAP`, `AGE_CITTA`, `AGE_PROV`, `AGE_TEL1`, `AGE_CELL`, `AGE_NOTE` | fornitori | I dati dell'agente del fornitore. |
| `COMMISSIONE`, `COMMISSIONE2` | fornitori | Le percentuali di **%Provvig. 1** e **%Provvig. 2** dell'[anagrafica fornitori](../anagrafiche/anagrafica-fornitori.md); il decimale si può scrivere con la virgola o con il punto. |
| `REGIME` | fornitori | Il **Regime Fiscale**, con il numero del codice della fattura elettronica: `1` per RF01 ordinario, `19` per RF19 forfetario. |

Le date si possono scrivere come date di Excel oppure come testo, nella forma
giorno/mese/anno (`25/12/1980`); con qualsiasi separatore e con l'anno anche a
due cifre. Una data scritta mese/giorno/anno viene riconosciuta quando il
giorno supera 12 (`12/25/1980`); se è ambigua (`03/04/1980`) vale giorno/mese.
Una data non valida viene lasciata vuota.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La procedura permette l' acquisizione dei dati dell' anno allo storico dei movimenti.<br>Per essere eseguita puo' essere necessario parecchio tempo.<br>Vuoi Continuare ?* | Hai avviato l'aggiornamento dello storico. | **Sì** procede. La risposta preimpostata è **No**. |
| *Il campo "ute_crm_prom_freq" è stato aggiunto in questa versione del programma, ma il catalogo dati dell'archivio non è ancora aggiornato.<br>Fai uscire gli altri utenti dal programma ed esegui «Aggiorna Catalogo Dati» dal menu Utility.* | Archivi c-tree: il programma usa un campo nuovo che il catalogo dati dell'archivio non ha ancora. Il nome del campo è d'esempio. | Fai uscire gli altri utenti, poi lancia **Aggiorna Catalogo Dati** e rispondi **No** alla domanda sulla ricostruzione completa. |
| *La procedura permette la rimozioni dei dati dell' anno dallo storico dei movimenti.<br>Per essere eseguita puo' essere necessario parecchio tempo.<br>Vuoi Continuare ?* | Hai avviato la rimozione dallo storico. | **Sì** procede. |
| *Impossibile Caricare RAPI.DLL !<br>Controllare presenza installazione ActiveSync.* | Manca ActiveSync per parlare con il palmare. | Installalo sulla postazione. |
| *Vuoi ricostruire il catalogo dati di tutte le tabelle?<br><br>Sì: si rifanno tutte le tabelle, anche quelle già a posto. Serve a riparare il catalogo e su una linea lenta può richiedere ore.<br><br>No: si aggiornano solo le tabelle cambiate o che mancano dal catalogo SQL.* | Hai lanciato **Aggiorna Catalogo Dati**. | **No**, la risposta preimpostata, aggiorna solo le tabelle che ne hanno bisogno: è la scelta normale. **Sì** rifà tutto, e serve quando le stampe o i programmi collegati vedono campi o tabelle sbagliati anche dopo un aggiornamento normale. **Annulla** non fa niente. |
| *Altri computer stanno usando gli archivi:<br> - ADMIN su MARIO (376 file aperti)<br>Se continui, le tabelle che hanno aperte verranno bloccate per il tempo dell'aggiornamento: chi sta lavorando può ricevere errori e perdere quello che sta salvando.<br>Vuoi continuare?* | Hai lanciato **Aggiorna Catalogo Dati** con altri computer collegati. Utente, computer e numero di file sono d'esempio. | Fai uscire gli altri utenti e rispondi **Sì**, oppure rispondi **Sì** subito: le tabelle in uso vengono bloccate per il tempo che serve e aggiornate lo stesso. La risposta preimpostata è **No**. |
| *Aggiornamento degli archivi non completato: 12 tabelle sono aperte su altri computer e non sono state aggiornate:<br> - monteleo\dit00001\misure<br> - ...<br>Verranno aggiornate al prossimo avvio del programma.<br>Collegati in questo momento:<br> - ADMIN su MARIO (376 file aperti)* | Alcune tabelle erano aperte su altri computer e non si sono potute né liberare né bloccare. Compare anche dopo un aggiornamento degli archivi all'avvio. | Nessuna azione: il programma le riprende al prossimo avvio. Per farlo subito, fai uscire gli altri utenti e rilancia **Aggiorna Catalogo Dati**. |

A questi si aggiungono i messaggi dei singoli ricalcoli:

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Con questa procedura vengono azzerati e ricalcolati tutti i saldi contabili.<br>Si raccomanda di fare una copia degli archivi prima di procedere e di lavorare con un  solo terminale collegato al programma per tutta la durata dell' operazione.<br><br> Scegliere Si per Continuare.* | Conferma richiesta dal **Ricalcolo Saldi Contabili**. | Fai davvero la copia. La risposta preimpostata è **No**. |
| *Errore su Movimento N. n* | Una registrazione di prima nota non si riesce a rileggere. | È un archivio danneggiato: chiama l'assistenza. |
| *Errore su Movimento N. n !<br><br>Correggere il movimento e ricalcolare i saldi.<br><br>Vuoi Continuare ?* | Una registrazione non si riesce a riscrivere. | Prendi nota del numero. **Sì** va avanti con le altre, **No** si ferma. In ogni caso quel movimento va sistemato e il ricalcolo rifatto. |
| *Vuoi effettuare il ricalcolo per deposito ?<br><br>Consigliata per archivi di grandi dimensioni.* | Il **Ricalcolo Movimenti di Magazzino** su più depositi. | **Sì** lavora un deposito per volta, più lento ma più leggero; **No** li fa tutti insieme. |
| *Ricalcolo Magazzino Concluso Regolarmente.* | Il ricalcolo del magazzino è finito. | Nessuna azione. |
| *Vuoi importare i clienti da un foglio EXCEL ?* e le domande analoghe | **Importa**: una domanda per ciascun archivio. | **Sì** apre la scelta del file, **No** passa all'archivio seguente. |
| *Formato file non compatibile!* | Il foglio Excel scelto non ha le colonne attese. Non compare per clienti e fornitori. | Controlla il tracciato con l'assistenza. |
| *Impossibile Creare la tabella* | Non si riesce a leggere il foglio. Non compare per clienti e fornitori. | Verifica che il file non sia aperto in Excel. |
| *Impossibile aprire il file excel!<br><br>…* | **Importa**, clienti o fornitori: il file scelto non si legge. Sotto il messaggio c'è il motivo. | Se il file è aperto in Excel chiudilo, se è stato spostato sceglilo di nuovo, poi riprova. |
| *Impossibile inizializzare il file excel!* | **Importa**, clienti o fornitori: il programma non riesce ad avviare la lettura del foglio. | Riprova; se si ripete, chiama l'assistenza. |
| *Colonna CODICE non trovata nel documento !<br><br>Vuoi proseguire con l' attribuzione automatica ?* | **Importa**, clienti o fornitori: la prima riga del foglio non ha la colonna `CODICE`. | **Sì** importa e assegna i codici da sé; **No**, la risposta preimpostata, non importa niente. |
| *Colonna DESCRIZIONE non trovata nel documento !* | **Importa**, clienti o fornitori: la prima riga del foglio non ha la colonna `DESCRIZIONE`. | Aggiungi la colonna, o correggi l'intestazione, e rilancia. |
| *Vuoi procedere con l' importazione dei Clienti ?* / *Vuoi procedere con l' importazione dei Fornitori ?* | Il foglio è stato letto e le colonne indispensabili ci sono. | **Sì** importa. |
| *Impossibile caricare le DLL di Imagekit!* | **Importa Foto** non trova i componenti per leggere le immagini. | Chiama l'assistenza: manca un pezzo dell'installazione. |

## Note

!!! warning "Un ricalcolo non si interrompe"

    Fermare a metà un ricalcolo lascia gli archivi in uno stato peggiore di
    quello di partenza. Lanciali quando c'è il tempo di aspettare, con gli altri
    utenti fuori dal programma.

!!! note "Il ricalcolo ricostruisce, non corregge"

    Rifà i totali **a partire dai movimenti**. Se il problema è un movimento
    sbagliato o mancante, il ricalcolo lo conferma invece di risolverlo: prima
    si sistema il movimento, poi si ricalcola.

!!! info "Che cosa fa «Aggiorna Catalogo Dati»"

    **Non tocca i dati.** Riscrive la descrizione di tabelle e campi che
    accompagna ogni archivio — il *catalogo* — e ricollega le tabelle al
    database SQL con cui Crystal, le stampe e i programmi collegati (servizi,
    app) interrogano gli archivi. Lavora sulle tabelle della ditta e dell'anno
    aperti: per gli anni passati va lanciato aprendo ciascun anno.

    Prima di cominciare chiede se rifare **tutte** le tabelle o **solo quelle
    cambiate**. Nel secondo caso confronta campi e indici di ogni tabella con
    quelli che conosce il catalogo SQL e rifà solo le tabelle diverse o che
    mancano: di solito bastano pochi minuti. Rifare tutto serve a riparare un
    catalogo rovinato, ma ogni tabella va ricollegata da capo e su una linea
    lenta, come una ADSL verso il server, si arriva a qualche ora.

    Il programma fa lo stesso lavoro da sé, ma solo dove serve, quando gli
    archivi vengono aggiornati a una versione nuova, quando crea una tabella
    nuova e al primo accesso a un altro archivio. Alla creazione di un
    [nuovo esercizio](esercizi-e-chiusure.md) lo fa invece su **tutte** le
    tabelle dell'anno nuovo, senza chiedere niente.

    I file `FDATI001.DB`, `F2025001.DB` e simili che si trovano nella cartella
    del programma servivano al vecchio collegamento ODBC senza SQL, che non si
    usa più: il programma non li scrive più e si possono cancellare.

    Serve **solo con gli archivi c-tree**: su PostgreSQL la voce non fa niente,
    perché il catalogo lo tiene il server.

!!! note "Con altri computer collegati"

    Per aggiornare il catalogo di una tabella il programma deve averla tutta
    per sé. Se altri computer stanno usando questo archivio, Facile li elenca
    prima di cominciare (utente, computer e numero di file aperti) e chiede se
    continuare. Chi lavora su un altro archivio dello stesso server non compare.

    Se continui, le tabelle che non si liberano entro qualche secondo **vengono
    bloccate** per il tempo che serve ad aggiornarle: chi le sta usando può
    ricevere un errore e perdere quello che sta salvando. Se puoi, fai uscire
    prima gli altri utenti.

    Se una tabella non si può bloccare viene saltata: alla fine un solo
    messaggio dice quali sono, e il programma le riprende da sé al prossimo
    avvio, senza bloccare nessuno, finché non riesce ad aggiornarle tutte.

!!! info "Come «Importa Foto» trova le fotografie"

    È una funzione della **versione Calzature**: nelle altre la voce c'è nel
    menu ma non fa niente.

    Le immagini si mettono tutte in **una cartella sola**. La prima volta il
    programma la chiede con un selettore intitolato *Percorso Foto* e poi se la
    ricorda; in sessione remota usa la cartella `in` dell'utente.

    L'abbinamento è **per nome del file**, non per codice articolo. Il nome si
    compone di tre pezzi, tutti minuscoli e senza spazi:

    1. i **primi cinque caratteri del sottogruppo** dell'articolo;
    2. il **codice fornitore** dell'articolo **senza le ultime cinque cifre**;
    3. l'**ultimo carattere** del codice fornitore.

    Il tutto con estensione `.jpg`. Per lo stesso articolo si possono mettere
    fino a **quindici immagini**, aggiungendo al nome `_01`, `_02` e così via
    fino a `_14`.

    Vengono guardati solo gli articoli che hanno almeno un movimento nello
    storico. Di quello che è stato caricato resta il registro in `log\foto.txt`.

!!! warning "«Importa» non importa più da GESA"

    Il nome tradisce l'origine, ma il pezzo che leggeva gli archivi GESA **non
    è più nel programma**: resta nel sorgente disattivato e non viene nemmeno
    compilato.

    Quello che la voce fa davvero è una **catena di importazioni da fogli
    Excel**. Il programma chiede, uno dopo l'altro: clienti, punti fidelity,
    fornitori, scadenze, marchi, stagioni, reparti, categorie merceologiche,
    gruppi, sottogruppi, articoli, codici a barre, esistenze, codici IVA,
    listino, banchi, note degli articoli e ubicazioni.

    A ogni domanda si risponde **No** per saltare quell'archivio, oppure **Sì**
    e si sceglie il file `.xls`; per clienti e fornitori va bene anche
    `.xlsx`. È una sequenza lunga: per caricare un solo
    archivio bisogna rispondere No a tutti gli altri.

    **Ogni foglio deve avere il tracciato che il programma si aspetta**, ed è
    diverso per ciascun archivio. Quello di clienti e fornitori è qui sopra,
    in [Importare clienti o fornitori da un foglio Excel](#importare-clienti-o-fornitori-da-un-foglio-excel);
    per gli altri archivi fatti dare i tracciati dall'assistenza.

## Vedi anche

- [Esercizi, ditte e chiusure contabili](esercizi-e-chiusure.md)
- [Assistenza](assistenza.md)
- [Movimenti di magazzino](../magazzino/movimenti-magazzino.md)
- [Schede contabili](../contabilita/schede-contabili.md)
