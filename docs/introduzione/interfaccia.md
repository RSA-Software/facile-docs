---
title: L'interfaccia di Facile
description: Struttura di una maschera di Facile, barra dei comandi, scorciatoie da tastiera e navigazione tra i moduli.
---

# L'interfaccia di Facile

Facile è fatto di poche finestre tipo, sempre uguali a sé stesse: imparata una
scheda si sanno usare tutte. Questa pagina raccoglie quello che vale ovunque,
così le singole schede non devono ripeterlo.

---

## La finestra principale

Dall'alto in basso:

| | Che cosa contiene |
|---|---|
| **Barra del titolo** | `FACILE - 00001  NOME DITTA - Anno : 2026` — la ditta e l'anno su cui si sta lavorando. Con archivi SQL comincia con `FACILE SQL`. |
| **Menu** | Le voci dei moduli, da **Archivi** a **Utility**, più **File** e **?**. Contiene solo quello che l'utente collegato può aprire. |
| **Barre degli strumenti** | I pulsanti con l'icona, per le operazioni più frequenti. |
| **Area di lavoro** | Dove si aprono le maschere. Se ne possono tenere aperte più d'una insieme. |
| **Barra di stato** | In basso: l'**utente** con cui si è entrati, la **versione** dell'eseguibile e i tre indicatori **CAPS**, **NUM** e **SCRL**. |

Le barre degli strumenti si possono spostare, agganciare ai quattro lati o
lasciare staccate, e si nascondono da **Menu ▸ File ▸ Toolbar ▸ Barra degli
strumenti**. La loro disposizione è **per utente**: ognuno ritrova la sua al
prossimo accesso.

Quando è visibile solo la barra principale, i suoi pulsanti hanno le icone
grandi. Se accendi un'altra barra, da **Menu ▸ File ▸ Toolbar** o con il tasto
destro su una barra, tutte le barre passano alle icone piccole, così entrano
anche su uno schermo 1024×768. Quando spegni le barre aggiunte, la barra
principale torna alle icone grandi.

!!! note "Personalizzare le barre è riservato agli amministratori"

    Chi non è amministratore può spostarle e nasconderle, ma non aggiungere o
    togliere pulsanti.

### La pagina iniziale

Quando l'area di lavoro è libera, Facile mostra la pagina iniziale: le
operazioni più frequenti raccolte in riquadri, come nella home di Facile Next.

![La pagina iniziale](../assets/img/introduzione/pagina-iniziale.png)

In alto ci sono il logo, la data, il saluto con il nome dell'utente collegato
(la sua descrizione, con le iniziali maiuscole), la ditta e l'esercizio su cui
si sta lavorando. Poi la scheda **I miei preferiti** e quattro gruppi:
**Anagrafiche**, **Vendite**, **Ordini e Magazzino** e **Contabilità**. Un clic
su un riquadro apre la stessa maschera della voce di menu corrispondente.

**Cerca una funzione.** A destra nella scheda in alto c'è la casella **Cerca
una funzione... (Ctrl+K)**. Serve ad aprire una voce del menu senza sapere
dove si trova:

1. Fai clic nella casella, oppure premi ++ctrl+k++.
2. Scrivi una parte del nome, per esempio `fatt`. Puoi scrivere più parole,
   anche il nome del menu che contiene la voce: `fatture ins`.
3. Sotto la casella compaiono le prime dieci voci che corrispondono, ognuna
   con la sua icona, il nome e il percorso nel menu. Scegli con le frecce, o
   con ++page-up++ e ++page-down++.
4. Premi ++enter++ o fai clic sulla voce: si apre la stessa maschera della
   voce di menu.

++esc++ svuota la casella e chiude l'elenco. Si cercano tutte le voci del
menu che l'utente collegato vede. Quelle disabilitate per lui compaiono in
grigio, con la scritta *(non disponibile)*, e non si aprono, come nel menu.
Se nessuna voce corrisponde, l'elenco dice *Nessuna funzione trovata*.

![La ricerca di una funzione](../assets/img/introduzione/pagina-iniziale-ricerca.png)

**I preferiti.** Ogni riquadro dei quattro gruppi ha in alto a destra una
stellina: un clic la accende e il riquadro compare anche fra **I miei
preferiti**; un altro clic la spegne. Il clic sulla stellina non apre la
maschera. Con **+ Aggiungi**, in alto a destra nella scheda, si apre una copia
del menu principale: la voce scelta va fra i preferiti, qualunque sia. Le voci
già fra i preferiti hanno il segno di spunta, e sceglierle di nuovo le toglie.
Anche i riquadri dei preferiti hanno la stellina, sempre accesa: un clic toglie
il riquadro dalla lista. Con il tasto destro si sceglie **Sposta a sinistra**,
**Sposta a destra** o **Togli dai preferiti**.

Un riquadro la cui voce di menu è disabilitata per l'utente compare sbiadito e
non si apre, come la voce di menu.

I preferiti sono dell'utente e valgono in tutte le ditte. Sono salvati
nell'archivio, quindi si ritrovano su ogni PC, e la lista è la stessa della
home di Facile Next: i riquadri di questa pagina accesi in Facile Next si
vedono anche qui entro mezzo minuto, e viceversa. Le altre voci si vedono solo
dove sono state aggiunte: una voce del menu aggiunta qui non compare in
Facile Next, e una funzione aggiunta in Facile Next non compare qui. Nessuno
dei due toglie le voci dell'altro.

Compaiono solo i riquadri delle maschere che l'utente collegato può aprire:
quelli che la licenza o i permessi tolgono dal menu non ci sono, e un gruppo
senza riquadri non compare. I colori seguono il [tema](#il-tema) scelto e le
misure seguono la scala dello schermo di Windows.

La pagina sta sotto le maschere aperte: per rivederla basta chiuderle o
ridurle a icona. Anche la casella di ricerca resta sotto le maschere: si usa
quando la pagina iniziale è scoperta.

**Schermi piccoli.** Su una finestra stretta, per esempio un 1024×768, i
quattro gruppi vanno uno sotto l'altro a tutta larghezza; su una finestra bassa
i riquadri si fanno compatti, senza la riga di descrizione. La casella di
ricerca si stringe e l'elenco delle voci si allinea al suo bordo destro, così
resta dentro la finestra. Se la pagina non
entra nella finestra si scorre con la rotellina, trascinandola con il dito sugli
schermi touch o con il mouse, oppure con la barra sottile che compare a destra.
Un trascinamento non apre il riquadro su cui è cominciato.

## Il tema

Dalla versione 2027 B01.00 l'aspetto di Facile, cioè i colori di menu, barre,
maschere e caselle, si sceglie da **Menu ▸ File ▸ Tema**. Accanto al tema in
uso c'è un pallino.

![Il menu File con l'elenco dei temi](../assets/img/introduzione/tema.png)

| Tema | Aspetto |
|---|---|
| **Classico** | Quello delle versioni precedenti, nei toni dell'azzurro: lo sfondo delle maschere e delle schede sfuma dall'alto, più chiaro, verso il basso, e la pagina iniziale ha il fondo blu scuro. È il tema predefinito. |
| **Office 2019 bianco**, **Office 2019 a colori** | Nello stile di Microsoft Office 2019. |
| **Office 2024 bianco**, **Office 2024 a colori** | Nello stile di Microsoft Office 2024. |
| **Office 2024 scuro** | Barre e maschere grigio scuro. |
| **Windows 11** | Nello stile delle finestre di Windows 11. |
| **Visual Studio 2022 blu**, **Visual Studio 2026 chiaro** | Nello stile dell'ambiente di sviluppo Microsoft Visual Studio. |

Il tema vale anche per le griglie: intestazioni delle colonne, righe alternate,
riga selezionata, barre di scorrimento e linguette dei fogli, come quelle dei
clienti del banco. Le celle restano chiare anche con **Office 2024 scuro**,
come le caselle delle maschere. Nel **Classico** le griglie hanno i colori di
sempre.

Anche i messaggi, come le richieste di conferma e gli avvisi, e la finestra di
avanzamento delle operazioni lunghe hanno lo sfondo del tema. I pulsanti dei
messaggi restano quelli di Windows.

Il tema cambia subito, anche nelle maschere già aperte, nelle loro griglie e
nelle linguette delle schede. Le linguette che una maschera distingue con un
colore proprio, come **Ordini** o **Scadenze** nei clienti, lo conservano con
qualsiasi tema.

Il tema è **per utente**: ognuno ritrova il suo al prossimo accesso, e chi
entra per la prima volta parte con quello dell'ultimo utente che ha usato la
postazione. La finestra di accesso, che si apre prima di sapere chi entra, usa
il tema dell'ultimo utente.

Se nella cartella del programma mancano i file del tema scelto, Facile parte
con il **Classico** e accanto a **Classico** compare il pallino. Il tema scelto
torna da solo quando i file vengono rimessi, per esempio reinstallando il
programma.

## Le due famiglie di finestre

Quasi tutte le maschere di Facile appartengono a una di due famiglie, e ciascuna
ha i suoi tasti.

### La scheda: un record per volta

È la finestra dell'inserimento e della modifica — un cliente, un articolo, un
deposito. In basso ha la sua fila di pulsanti.

| Pulsante | Tasto | Effetto |
|---|---|---|
| **F2 - Salva** | ++f2++ | Registra. In inserimento la maschera si svuota, pronta per il record successivo. |
| **F3 - Prec.** | ++f3++ | Va al record precedente. |
| **F4 - Succ.** | ++f4++ | Va al record successivo. |
| **F5 - Cerca** | ++f5++ | Apre la finestra di ricerca. |
| **F6 - Elimina** | ++f6++ | Cancella il record, previa conferma. |
| **Ricarica** | | Rilegge il record dall'archivio e **butta via le modifiche non salvate**. |
| **Esci** | ++esc++ | Chiude la maschera. |

Un pulsante spento vuol dire che l'operazione, lì, non si può fare: in
inserimento non c'è un record precedente, a un utente senza il permesso di
cancellare manca **F6**.

### L'elenco: molti record insieme

È la griglia che si apre per scegliere o per consultare.

| Pulsante | Tasto | Effetto |
|---|---|---|
| **Seleziona** | ++f2++ oppure ++enter++ | Prende la riga su cui si è. |
| **Nuovo** | ++f3++ | Crea un record nuovo. |
| **Apri** | ++f4++ | Apre in modifica la riga su cui si è. |
| **Elimina** | ++f6++ | Cancella la riga. |
| **Stampa** | ++f7++ | Stampa l'elenco. |
| **Esci** | ++esc++ | Chiude. |

Dentro la griglia ++up++ e ++down++ cambiano riga; arrivati in fondo (o in cima)
il cursore esce dalla griglia e passa al campo seguente. Con ++shift++ premuto
si esce subito.

## I tasti che valgono dappertutto

| Comando | Tasto | Effetto |
|---|---|---|
| **Guida** | ++f1++ | Apre nel browser la pagina di questo manuale che parla della maschera aperta. |
| **Elenco dei codici** | ++f10++ o ++space++ | Su un campo che vuole un codice, apre l'elenco da cui sceglierlo. Stesso effetto del doppio clic sul campo. |
| **Consultazione** | ++f11++ | Apre la finestra **Consultazione** (vedi sotto). |
| **Calcolatrice** | ++f12++ | Apre la calcolatrice di Windows. |
| **Campo successivo** | ++enter++ | Sposta il cursore sul campo seguente. |
| **Chiusura** | ++esc++ | Chiude la finestra. |

!!! tip "Il doppio clic vale quanto F10"

    Su qualunque campo che chiede un codice — cliente, articolo, deposito,
    aliquota — un doppio clic apre l'elenco. Chi lavora col mouse non ha bisogno
    di ricordare i tasti funzione.

## La Consultazione (F11)

++f11++ apre una finestra che risponde alla domanda «quanto ne ho e quanto
costa?» **senza chiudere quello che si sta facendo**: si può consultare un
articolo mentre si compila un documento, e tornare indietro dove si era.

Mostra, per l'articolo scelto e per il deposito indicato:

- **descrizione**, **fornitore**, **codice del fornitore** e **aliquota IVA**;
- l'**esistenza**, con l'avviso **SOTTOSCORTA** quando è scesa sotto la scorta
  minima;
- **esistenza iniziale**, **quantità caricata** e **quantità scaricata**
  dell'esercizio;
- l'**ultimo prezzo di acquisto**, l'**incidenza spese** e il **totale costo**;
- una griglia con i **primi tre listini** a confronto: costo, ricarico,
  margine, prezzo imponibile, IVA, prezzo ivato, i sette sconti e i netti;
- in fondo il **costo medio**.

Si passa da un articolo all'altro con ++f3++ e ++f4++, e se ne cerca uno con
++f5++.

## I campi

I campi si compilano con ++enter++ per passare al successivo. Quando un campo è
obbligatorio e si prova a salvare lasciandolo vuoto, Facile **non dice niente**:
emette un segnale acustico e porta il cursore sul campo da riempire. È il
comportamento normale di tutto il programma — un *bip* senza messaggio vuol dire
«manca qualcosa qui».

Nelle tabelle dei campi di questo manuale la colonna **Obbl.** segna con ● i
campi che il programma pretende.

!!! info "Incollare un testo copiato da fuori"

    Un testo copiato da una pagina web, da un PDF, da Word o da Excel porta
    spesso caratteri che non si vedono: spazi non separabili, spazi a larghezza
    zero, trattini morbidi, a capo. Quando lo incolli in un campo con
    ++ctrl+v++, ++shift+insert++ o con **Incolla** del menu, Facile lo pulisce:
    a capo, tabulazioni e spazi speciali diventano spazi normali, i caratteri
    invisibili si tolgono, l'a capo che Excel aggiunge in fondo a una cella
    copiata sparisce. Lettere accentate, €, apostrofi e virgolette tipografiche
    restano come sono.

    Serve soprattutto per codici e barcode: con uno spazio invisibile in coda
    un codice sembra giusto, ma la ricerca non lo trova. La pulizia vale per il
    testo incollato e per i fogli importati nel
    [carico merci](../moduli/magazzino/carico-merci.md), non per quello già
    salvato in archivio.

### Il riquadro di testo formattato

Le note dei clienti e degli articoli, il testo delle email e altri riquadri
dello stesso tipo si scrivono come in un programma di videoscrittura. Sopra il
riquadro c'è una barra su due righe.

![La barra del riquadro di testo formattato](../assets/img/introduzione/barra-testo.png)

| Riga | Pulsanti |
|---|---|
| Prima | **Nuovo**, **Apri**, **Salva**, **Stampa** e **Anteprima di stampa**, dove la maschera li prevede; **Taglia**, **Copia**, **Incolla**; **Annulla** e **Ripeti**; **Trova**; **Inserisci tabella** e **Inserisci immagine**; **Mostra i segni di paragrafo**; **Zoom**. |
| Seconda | Il carattere e la sua dimensione; **Grassetto**, **Corsivo**, **Sottolineato**; **Colore carattere** e **Colore evidenziatore testo**; i quattro allineamenti; **Elenco numerato** ed **Elenco puntato**; **Riduci rientro** e **Aumenta rientro**. |

Passando il mouse su un pulsante ne compare il nome. I pulsanti di formato
restano premuti quando il testo su cui ti trovi ha quel formato, e quelli che
in quel momento non si possono usare sono grigi: **Taglia** e **Copia**, per
esempio, finché non selezioni del testo.

Nella casella della dimensione scegli un valore dall'elenco oppure scrivilo e
premi ++enter++.

## L'anteprima di stampa

Le stampe che passano dall'anteprima si aprono in una finestra con il foglio
impaginato e, in alto, una barra dei comandi.

![La barra dell'anteprima di stampa](../assets/img/introduzione/barra-anteprima.png)

| Comando | Cosa fa |
|---|---|
| **Stampa** | Manda la stampa alla stampante, chiedendo quale e quante copie. Con ++f2++ la stampa parte subito, senza domande, sulla stampante già scelta per quella stampa. |
| **Esporta** | Salva la stampa in un file: chiede il formato (PDF, Excel, Word e altri) e dove salvarlo. |
| **Aggiorna** | Rilegge i dati e rifà la stampa, con gli stessi filtri e le stesse intestazioni. |
| **Albero dei gruppi** | Mostra o nasconde, a sinistra, l'elenco dei gruppi della stampa, per saltare a un gruppo con un clic. |
| **Chiudi la scheda di dettaglio** | Compare solo dopo aver aperto il dettaglio di un gruppo con un doppio clic sulla stampa: chiude quella scheda e torna all'anteprima. |
| **Prima pagina**, **Pagina precedente**, **Pagina successiva**, **Ultima pagina** | Scorrono le pagine. Anche con ++home++, ++page-up++, ++page-down++ e ++end++. |
| Casella della pagina | Scrivi il numero e premi ++enter++ per andare a quella pagina. Accanto c'è il totale: finché l'anteprima non ha impaginato tutto è seguito da un **+**, per esempio «di 1+». |
| Casella dello zoom | Una percentuale dall'elenco o scritta a mano, dal 25% al 400%, oppure **Larghezza pagina** e **Pagina intera**. |
| Casella del testo e **Trova** | Scrivi il testo e premi ++enter++, o **Trova**: l'anteprima va alla prima pagina che lo contiene e lo evidenzia. Ripeti per passare al successivo. |
| **Esci** | Chiude l'anteprima. Anche con ++escape++. |

**Stampa** ed **Esporta** non compaiono nelle anteprime da cui non si
può stampare. Mentre l'anteprima sta ancora leggendo i dati i comandi sono
grigi.

## I messaggi che si incontrano ovunque

Queste risposte non appartengono a una maschera in particolare: le dà il
programma per conto di tutte. Le finestre in cui compaiono, e il pulsante per
mandare un errore a R.S.A., sono spiegati in
[Avvisi ed errori](finestra-errori.md).

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Confermi la Cancellazione....* | Conferma richiesta da **F6 - Elimina**. | **Sì** elimina. La risposta preimpostata è **No**. |
| *Non è possibile eliminare il record poiché utilizzato in alcuni record del database.* | Il record è richiamato da qualche altro archivio. | Non si cancella finché è in uso. |
| *In archivio è già presente un record con lo stesso codice.* | Il codice digitato è di un altro record. | Cambiare codice. |
| *Il record richiesto non è presente in archivio.* | Il codice cercato non esiste. | Controllare il codice, o sceglierlo dall'elenco con ++f10++. |
| *Il record è stato modificato da un altro nodo della rete.* | Un collega ha salvato lo stesso record mentre lo si modificava. | **Ricarica**, guardare che cosa è cambiato e rifare le proprie modifiche. |
| *Il record è stato cancellato da un altro nodo della rete.* | Un collega l'ha eliminato mentre lo si modificava. | La maschera si chiude: non c'è più niente da salvare. |
| *La data è esterna all' esercizio corrente.* | La data digitata non appartiene all'anno su cui si sta lavorando. | Correggere la data, oppure cambiare esercizio. |
| *Driver ODBC SQL non installato correttamente.* | Lanciando una stampa: sul computer manca il collegamento ODBC che le stampe usano per leggere gli archivi. | Chiamare l'assistenza: va configurato il collegamento ODBC SQL di Facile su quel computer. |
| *La ditta usa ancora il vecchio formato delle date: le stampe non sono disponibili finche' gli archivi non vengono convertiti.<br>Contattare l'assistenza.* | Lanciando una stampa: la ditta ha gli archivi nel formato delle date precedente all'SQL, che le stampe non sanno leggere. | Chiamare l'assistenza per la conversione degli archivi. |

I messaggi delle singole maschere stanno in fondo a ciascuna pagina, e tutti
insieme nell'[appendice dei messaggi](../appendici/messaggi-errore.md).

## La guida in linea

++f1++ apre **la pagina di questo manuale che riguarda la maschera aperta**, al
paragrafo giusto, nel browser predefinito del computer. Da **Menu ▸ ? ▸
Argomenti della Guida** si apre invece la copertina.

Le finestrelle che chiedono un dato solo — una data, un periodo, il numero di
copie, una quantità, la lettura di un terminalino — non hanno una pagina
propria, perché si aprono da tante maschere diverse. Lì ++f1++ apre la pagina
della maschera o del comando da cui la finestrella è partita.

Il manuale sta su Internet, e si aggiorna senza toccare il programma. Le
postazioni che non hanno un collegamento possono puntare a una **copia locale**:
è una impostazione della postazione, che mette l'assistenza.
