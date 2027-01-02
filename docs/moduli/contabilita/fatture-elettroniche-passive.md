---
title: Fatture elettroniche passive
description: La maschera che scarica le fatture elettroniche ricevute e le porta in contabilità e in magazzino.
modulo: Contabilità
maschera_id: IDD_CON_FATTURE_ELETTRONICHE
---

# Fatture elettroniche passive

Le fatture che i fornitori mandano per via elettronica arrivano qui: si
scaricano, si guardano, e da lì si generano la registrazione contabile e il
carico di magazzino senza ribattere nulla.

!!! info "In sintesi"

    - **Percorso:** Menu ▸ Contabilità ▸ Fatture Elettroniche Passive
    - **Scorciatoia:** ++f2++ carica, ++f3++ sincronizza, ++f4++ contabilizza, ++f5++ magazzino
    - **Permessi richiesti:** nessun profilo predefinito; la voce di menu si abilita per ogni utente da [Archivi ▸ Utenti](../anagrafiche/utenti.md); lo scarico e la ricezione richiedono anche le abilitazioni **Abilita download Fatture Passive** e **Abilita download Stati Fatture Attive** sull'utente

---

## A cosa serve

È il punto in cui la fattura elettronica ricevuta smette di essere un file e
diventa un documento contabile. La finestra si chiama *Fatture Elettroniche da
Elaborare*: elenca quello che è arrivato e non è ancora stato lavorato.

Da ogni fattura si può:

- generare la [registrazione di prima nota](registrazione-prima-nota.md);
- generare il carico di magazzino;
- leggerla impaginata, anche quando il fornitore non ha mandato il PDF;
- vedere il PDF di cortesia;
- archiviarla, quando è stata lavorata.

## Prerequisiti

Prima di usare questa maschera occorre:

- avere in archivio i [fornitori](../anagrafiche/anagrafica-fornitori.md) che
  fatturano, con la partita IVA corretta: è da quella che il programma li
  riconosce;
- avere impostato sulla [ditta](../anagrafiche/ditte.md) l'identificativo di
  nazione in due caratteri;
- avere una [causale contabile](causali-contabili.md) predefinita valida per il
  registro acquisti;
- avere **credito** sul servizio di ricezione;
- avere l'utente abilitato al download nella maschera
  [Utenti](../anagrafiche/utenti.md).

## La maschera

![Fatture elettroniche da elaborare](../../assets/img/contabilita/fatture-elettroniche-passive.png)

Si apre a tutto schermo e si ridimensiona. In alto la barra dei comandi, sotto
l'elenco delle fatture ricevute; selezionandone una, la parte bassa mostra il
dettaglio su cinque schede:

| Scheda | Cosa contiene |
|---|---|
| **Fornitore** | I dati del fornitore come stanno nella fattura. Se la fattura ha una ritenuta, in cima c'è il gruppo **Ritenute** con tipo, importo e percentuale. |
| **Dettaglio Iva** | Il riepilogo per aliquota. |
| **Dettaglio Linee** | Le righe dei beni e dei servizi. |
| **Pagamenti** | Le condizioni e le scadenze indicate in fattura. |
| **Allegati** | Gli allegati trasmessi insieme alla fattura. |

## Campi

I dati non si digitano: arrivano dalla fattura. La maschera serve a
consultarli e a decidere cosa farne.

Non applicabile.

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - Carica** | ++f2++ | Carica le fatture da uno o più file scelti a mano, e alla fine rende conto di ognuno. |
| **F3 - Sinc.** | ++f3++ | Si collega al servizio e scarica le fatture nuove. Compare solo se sull'utente è acceso **Abilita download Fatture Passive**; la stessa operazione parte anche da sola all'apertura. Durante il lavoro il pulsante diventa **Interrompi**. |
| **Filtra** | | Restringe l'elenco a un periodo. |
| **F4 - Contab.** | ++f4++ | Genera la [registrazione di prima nota](registrazione-prima-nota.md) dalla fattura selezionata. |
| **F5 - Magaz.** | ++f5++ | Genera il carico di magazzino dalle righe della fattura. |
| **F6 - Elimina** | ++f6++ | Toglie la fattura dall'elenco. |
| **F7 - Esporta** | ++f7++ | Esporta il file XML della fattura. |
| **F9 - Visualizza PDF** | ++f9++ | Apre il PDF di cortesia. Se in archivio non c'è, lo chiede al servizio di conversione e lo conserva, così resta allegato alla registrazione; se non si riesce ad averlo, mostra la fattura impaginata, come fa **Visualizza**. |
| **Visualizza** | | Mostra nel browser la fattura impaginata dal suo file XML, anche firmato `.p7m`, senza PDF e senza collegarsi a internet. Vedi [Leggere una fattura senza il PDF](#leggere-una-fattura-senza-il-pdf). |
| **Elimina PDF** | | Cancella il PDF di cortesia dall'archivio. |
| **Credito** | | Mostra il credito residuo sul servizio. |
| **Sel.**, **Desel.** | | Spuntano e despuntano tutte le righe. |
| **Archivia** | | Archivia le fatture lavorate, togliendole da quelle da elaborare. |

## Come si fa

### Scaricare e contabilizzare le fatture ricevute

1. Apri **Menu ▸ Contabilità ▸ Fatture Elettroniche Passive**.
2. Premi **F3 - Sinc.**: il programma si collega e scarica quello che è
   arrivato. Se hai il permesso, lo ha già fatto all'apertura della maschera.
   Se vuoi fermarlo, premi **Interrompi**: quello che è già stato scaricato
   resta.
3. Seleziona una fattura e controlla le schede **Fornitore**, **Dettaglio Iva**
   e **Dettaglio Linee**.
4. Premi **Visualizza** per leggere la fattura impaginata, oppure
   **F9 - Visualizza PDF** se vuoi il PDF di cortesia del fornitore e
   allegarlo alla registrazione.
5. Premi **F4 - Contab.** per generare la registrazione. Nella prima nota che
   si apre completa gli importi delle righe manuali, se la causale ne ha, e
   premi ++f2++.
6. Se la merce va caricata a magazzino, premi anche **F5 - Magaz.**.
7. Quando la fattura è lavorata, premi **Archivia**.

### Leggere una fattura senza il PDF

1. Seleziona la fattura nell'elenco.
2. Premi **Visualizza**.
3. Si apre il browser con la fattura impaginata: intestazioni, righe,
   riepilogo IVA, pagamenti e nomi degli allegati. Per stamparla usa la
   stampa del browser.

### Caricare una fattura ricevuta per altra via

1. Salva sul computer il file della fattura: l'XML, oppure il file firmato con
   estensione `.p7m`.
2. Premi **F2 - Carica** e seleziona **uno o più file** nella cartella dove li
   hai messi.
3. Leggi il riepilogo finale: dice quante fatture sono state **importate**,
   quante **scartate**, quante erano **già presenti** e quante **ignorate**.
4. Se qualcuna non è entrata, apri il resoconto indicato dal riepilogo: c'è una
   riga per ogni file, con l'esito e il motivo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Credito Esaurito!* / *E' necessario acquistare del credito per poter effettuare la ricezione dei dati.* / *Impossibile continuare.* | Il credito sul servizio è finito. | Acquista il credito; il pulsante **Credito** mostra il residuo. |
| *Credito Esaurito!* / *E' necessario acquistare del credito per poter effettuare l' invio.* | Come sopra, per l'invio. | Come sopra. |
| *Errore di comunicazione!* / *Impossibile contattare l'Authorization Server.* / *Attendere qualche minuto* | Il servizio non risponde. | Attendi e riprova; se il problema resta, contatta l'assistenza. |
| *Partita Iva Ditta non impostata!* / *Impossibile continuare.* | Senza la partita IVA della ditta il credito del servizio non si può verificare. | Impostala nella [ditta](../anagrafiche/ditte.md) e riprova. |
| *Sincronizzazione completata: …* seguito dal numero di file | Riepilogo di fine scarico. Può dire 0 file se non c'era niente di nuovo. All'apertura compare solo se c'è qualcosa da dire. | — |
| *Sincronizzati … file su …: connessione persa, i rimanenti saranno scaricati alla prossima sincronizzazione.* | La linea è caduta e le riprese automatiche non sono bastate. | Niente: il resto viene scaricato alla prossima sincronizzazione. Se si ripete, controlla la connessione. |
| *Sincronizzazione interrotta: sincronizzati … file su …, i rimanenti saranno scaricati alla prossima sincronizzazione.* | Hai premuto **Interrompi**. | Niente: il lavoro fatto resta e il resto riprende alla prossima sincronizzazione. |
| *File non scaricati per un errore: …. Restano sull'FTP e saranno riprovati alla prossima sincronizzazione.* | Alcuni file non si sono potuti scaricare. | Niente: saranno riprovati; se il numero non cala, contatta l'assistenza. |
| *Credito esaurito: le fatture passive non sono state scaricate.* | Il credito sul servizio è finito durante lo scarico. Compare nel riepilogo di fine sincronizzazione. | Acquista il credito tramite l'assistenza e ripeti la sincronizzazione. |
| *La fattura ha una ritenuta d'acconto di € 200,00, ma la causale contabile 5 non ha righe con imputazione 19 - Ritenuta d'acconto: la ritenuta non verrà registrata.*<br>*Vuoi continuare ?* | La causale scelta non prevede la ritenuta. L'importo e il numero della causale sono quelli della fattura che stai registrando. | Rispondi **No** e aggiungi le due righe alla [causale](causali-contabili.md), oppure **Sì** e registra la ritenuta a mano: in questo caso correggi anche la scadenza, che resta al lordo. |
| *La fattura ha anche trattenute previdenziali per € 85,00 (per esempio ENASARCO): vanno registrate a mano e tolte dalla scadenza del fornitore.*<br>*Vuoi continuare ?* | Oltre alla ritenuta d'acconto il fornitore ha indicato dei contributi trattenuti. | Aggiungili a mano alla registrazione e correggi l'importo della scadenza. |
| *Le scadenze indicate nella fattura sono al lordo della ritenuta: controlla gli importi dopo la registrazione.*<br>*Vuoi continuare ?* | Il fornitore ha scritto nei pagamenti il totale della fattura, senza togliere la ritenuta, e le rate sono più di una oppure la causale non registra la ritenuta. Con una rata sola e la ritenuta registrata il programma la porta al netto da sé. | Correggi le scadenze con gli importi da pagare davvero. |
| *Contropartita abituale del fornitore non applicata: la causale contabile non ha righe sul totale imponibile, oppure le ha su conti diversi.* | Il fornitore ha una contropartita abituale, ma la causale scelta non ha righe di costo, o ne ha più d'una su conti diversi: il programma non sa quale cambiare. | La registrazione usa i conti della causale: correggi a mano la riga di costo, oppure usa una causale con una sola riga sul totale imponibile. |
| *Accesso all'FTP di Digithera rifiutato: controllare le credenziali.* | Il servizio non ha accettato la password del collegamento. | Controlla il collegamento nella scheda **Fatture Elettroniche** della [ditta](../anagrafiche/ditte.md). |
| *Identificativo Nazione (ISO alpha-2) non impostato su ditta!* | Manca il codice nazione nei dati della ditta. | Impostalo nella [ditta](../anagrafiche/ditte.md). |
| *Il codice nazione impostato sulla ditta deve essere di due caratteri!* | Il codice nazione non è nel formato ISO a due lettere. | Correggilo, per esempio `IT`. |
| *Il registro della causale contabile preimpostata non e' valido!* | La causale predefinita non è del registro acquisti. | Correggi la [causale](causali-contabili.md) o indicane un'altra. |
| *Il documento non contiene righe di dettaglio dei beni/servizi!* | La fattura non ha righe da cui generare il carico. | Non si può caricare a magazzino: registrala solo in contabilità. |
| *File in PDF del documento non trovato in archivio!* | Con **F9 - Visualizza PDF**: il PDF di cortesia non c'è, il servizio di conversione non l'ha dato e nemmeno la fattura impaginata si è potuta mostrare. | Controlla che la riga sia una fattura elettronica e riprova con **Visualizza**, che dice il motivo. |
| *Il PDF del documento non è presente. Vuoi acquisirlo ora?* / *Rispondendo No, al movimento di prima nota sarà allegato solo il file XML.* | Con **F4 - Contab.**: la fattura non ha un PDF in archivio. Con **F5 - Magaz.** il testo dice *al carico* invece di *al movimento di prima nota*. | **Sì** chiede il PDF al servizio di conversione e lo allega insieme all'XML; **No** prosegue con il solo XML. In tutti e due i casi la registrazione va avanti. |
| *Il PDF non è stato acquisito: al movimento di prima nota sarà allegato solo il file XML.* | Hai risposto **Sì** alla domanda precedente, ma il servizio di conversione non ha dato il PDF. Con **F5 - Magaz.** il testo dice *al carico*. | Niente: la registrazione prosegue con l'XML, che si legge impaginato dagli allegati. Il PDF si può chiedere ancora dopo, con **F9 - Visualizza PDF**. |
| *File della fattura non trovato in archivio!* | Con **Visualizza**: il file della fattura non è più in archivio. | Ricarica la fattura con **F2 - Carica** o **F3 - Sinc.**. |
| *Il file non contiene una fattura elettronica in un formato riconosciuto!* | Con **Visualizza**: il file non è una fattura elettronica ordinaria, semplificata o verso la pubblica amministrazione. | Apri il file con **F7 - Esporta** e controllalo. |
| *Impossibile estrarre la fattura dal file firmato!* | La fattura firmata `.p7m` non si riesce ad aprire. | Chiedi al fornitore il file XML non firmato, o riscarica la fattura. |
| *Impossibile impaginare la fattura!* seguito dal motivo | Il foglio di stile manca o non è valido (*Manca il foglio di stile …*, *Il foglio di stile … non è valido: …*), oppure sul computer manca il componente MSXML 6 di Windows. | Se hai messo un foglio personalizzato, controllalo o toglilo: il programma torna a quello dell'Agenzia delle Entrate. Altrimenti segnala all'assistenza. |
| *Impossibile leggere il file:* / *Impossibile scrivere il file:* seguiti dal nome | La cartella `tmp` del programma non si può usare. | Controlla che la cartella esista e che l'utente possa scriverci. |
| *Impossibile caricare i dati del documento!* | Il file non si legge. | Verifica che sia una fattura elettronica valida. |
| *Partita iva non impostata sulla ditta!* | Manca la partita IVA nei dati della ditta. | Impostala nella [ditta](../anagrafiche/ditte.md): è quella che il programma confronta con l'intestatario della fattura. |
| *Impostare codice fiscale sulla ditta!* | Manca il codice fiscale nei dati della ditta. | Impostalo nella [ditta](../anagrafiche/ditte.md): serve per le fatture intestate al codice fiscale invece che alla partita IVA. |
| *Il file contiene una firma digitale non valida e non puo' essere aperto!* | Il file firmato `.p7m` ha una firma che il programma non riesce a verificare, e non si riesce a estrarne la fattura. | Chiedi al fornitore l'XML non firmato, oppure riscarica la fattura. Il file risulta **scartato** nel riepilogo. |
| *Impossibile caricare l'xml dal file :* seguito dal nome del file e dal motivo | Il file non è una fattura elettronica leggibile. Il motivo è scritto sotto il nome: *Manca l' elemento …* quando nella fattura non c'è un dato obbligatorio, *File xml non leggibile …* quando il file è rovinato o non è un XML. | Se manca un elemento, la fattura va richiesta di nuovo al fornitore: è incompleta. Se il file non è leggibile, riscaricalo. |
| *Partita Iva/Codice fiscale non corrispondenti per il file :* seguito dal nome del file / *Vuoi Continuare ?* | La fattura è intestata a una partita IVA o a un codice fiscale diversi da quelli della ditta su cui stai lavorando. | **No** se hai sbagliato ditta o file: il file risulta **ignorato** nel riepilogo. **Sì** solo se sai perché l'intestazione è diversa. |
| *Importati … di … files* / *Scartati … files - Presenti … files - Ignorati … files* | È il riepilogo di fine caricamento. **Presenti** sono le fatture già in archivio, che non vengono importate una seconda volta. | Se i numeri non tornano, apri il resoconto indicato sotto il riepilogo: spiega file per file. |
| *Impossibile aprire il file di log : l' importazione prosegue senza il dettaglio per file.* | Il programma non riesce a scrivere il resoconto dell'importazione. | Il caricamento funziona lo stesso, ma senza dettaglio. Segnala all'assistenza. |
| *Impossibile esportare il file!* / *Formato file non corretto.* | L'esportazione non riesce. | Verifica il file di partenza. |
| *Impossibile convertire il file!* / *Impossibile contattare il servizio di conversione!* | La conversione del file non riesce. | Riprova; se il problema resta, contatta l'assistenza. |
| *Impossibile accoppiare il file!* | Il programma non riesce ad abbinare la fattura. | Verifica che il fornitore sia in archivio con la partita IVA giusta. |
| *Impossibile inizializzare Crypt Component!* | Il componente di cifratura non si avvia. | Segnala all'assistenza. |

## Note

!!! info "Lo scarico parte da solo e si fa da qualsiasi computer"

    All'apertura della maschera, se sull'utente è acceso **Abilita download
    Fatture Passive**, le fatture nuove vengono scaricate subito, con una barra
    di avanzamento e il pulsante **Interrompi**. Se non c'è niente di nuovo e
    non ci sono problemi, non compare nessun messaggio. Con **F3 - Sinc.** si
    ripete a mano.

    Non esiste più un computer "unico" abilitato: basta il permesso
    sull'utente.

    La sincronizzazione automatica all'apertura si può disattivare su un
    singolo computer: chiedere all'assistenza.

!!! note "Se la linea cade, il lavoro riprende"

    Se la connessione si interrompe, il programma ritenta da solo qualche volta.
    Se non basta, si ferma e dice quanti file ha scaricato: i rimanenti vengono
    ripresi alla sincronizzazione successiva, senza rifare quelli già fatti.

!!! info "La fattura impaginata usa il foglio di stile dell'Agenzia delle Entrate"

    **Visualizza** impagina la fattura con i fogli di stile pubblicati
    dall'Agenzia delle Entrate, quelli che il Sistema di Interscambio usa per
    mostrare le fatture: uno per la fattura ordinaria, uno per quella verso la
    pubblica amministrazione e uno per la fattura semplificata. Il programma
    sceglie da solo quello giusto. Non serve internet e non si consuma
    credito: tutto avviene sul computer.

    I fogli sono nella cartella `template` dell'installazione, con i nomi
    `fattura_ordinaria.xsl`, `fattura_pa.xsl` e `fattura_semplificata.xsl`.
    Quando l'Agenzia ne pubblica una versione nuova basta sostituire il file.

    Chi vuole un'impaginazione diversa può modificarne una copia e metterla,
    **con lo stesso nome**, nella sottocartella di `template` che ha il nome
    dell'archivio, come si fa per il
    [logo della ditta](../anagrafiche/utenti.md): per l'archivio `ROSSI`,
    `template\ROSSI\fattura_ordinaria.xsl`. Il programma cerca prima lì, poi
    in `template`; se non trova nessuno dei due file usa il foglio che ha al
    suo interno, così la fattura si legge sempre. Gli aggiornamenti del
    programma non toccano la sottocartella dell'archivio.

!!! note "Contabilizzare e caricare sono due gesti distinti"

    **F4 - Contab.** genera la registrazione contabile, **F5 - Magaz.** il
    carico di magazzino. Per una fattura di merce servono entrambi; per una
    fattura di servizi basta il primo.

!!! info "Il credito si controlla qui, non si compra qui"

    Il pulsante **Credito** mostra tre numeri: **credito acquistato**,
    **credito utilizzato** e **credito residuo**. Se il residuo è a zero
    risponde *« Credito Esaurito! »* e non fa proseguire.

    **Acquistarlo non si fa dal programma**: il credito si ricarica tramite
    l'assistenza o dal portale del servizio — lo stesso che il
    [cruscotto delle fatture attive](../vendite/fatture-elettroniche-attive.md)
    apre con il suo pulsante.

    Il controllo ha senso **prima** di una sessione di scarico, non dopo:
    scoprire il credito esaurito a metà del lavoro costa una seconda passata.

!!! tip "Le archiviate non spariscono: si nascondono"

    **Archivia** agisce sulle **righe spuntate** — senza spunte risponde
    *« Non è stata selezionata nessuna riga per l'archiviazione! »*. Le fatture
    archiviate escono dall'elenco di lavoro, che così resta corto.

    Per rivederle si usa **Filtra**, che oltre al periodo ha la scelta di
    mostrare anche gli **archiviati**. Non c'è una seconda maschera da cercare:
    è sempre questa, con il filtro allargato.

La griglia è costruita dal programma, non dalle risorse. Ogni riga è una
fattura ricevuta e porta:

- la **spunta**, con cui si scelgono le righe su cui agire;
- due segnalini di stato: se è già andata in **prima nota** e se è già andata
  in **carico merci**;
- **numero** e **data** del documento, e la **data SDI**, cioè quella in cui il
  Sistema di Interscambio l'ha consegnata;
- **fornitore** con la sua **partita IVA**, e la **descrizione**;
- **tipo** documento, **divisa**, **imponibile**, **IVA** e **totale**;
- l'**anno** di competenza e se il file è già stato **caricato**.

!!! note "Quando una fattura risulta già in prima nota"

    Il programma cerca una registrazione sul registro acquisti, o sul registro
    acquisti CEE, con lo stesso
    **fornitore**, lo stesso **numero** di documento e la **data del documento**
    nello stesso anno della fattura. Conta l'anno della fattura, non quello in
    cui è stata registrata: una fattura di dicembre registrata a gennaio viene
    riconosciuta, e non viene scambiata con la fattura dello stesso numero che
    il fornitore emette l'anno dopo. Il numero deve essere scritto in prima
    nota come nella fattura.

!!! note "Le due date non coincidono quasi mai"

    La **data del documento** è quella che il fornitore ha messo in fattura; la
    **data SDI** è quella della consegna. È la seconda che conta per capire
    quando è arrivata, ed è su quella che lavora il filtro del periodo.

!!! info "Contabilizza registra e apre subito la prima nota"

    **F4 - Contab.** prepara la registrazione, la **salva** con le scadenze e
    gli allegati, poi apre la [prima nota](registrazione-prima-nota.md) **già
    compilata** per controllarla. Se cambi qualcosa premi ++f2++. Se la chiudi
    senza salvare, la registrazione **resta** com'era: se non la vuoi, va
    eliminata con ++f6++. Se è squadrata, prima di chiudere il programma
    [avvisa e chiede conferma](registrazione-prima-nota.md#controlli-e-messaggi).

    Prima di aprirla il programma cerca il **fornitore** — creandolo se non
    c'è — e controlla che ci sia il **PDF**: se manca chiede se acquisirlo
    subito. Con **Sì** lo chiede al servizio di conversione, come
    *F9 - Visualizza PDF*, e lo allega insieme all'XML; con **No** alla
    registrazione va il solo XML, che dagli allegati si apre comunque
    impaginato. La registrazione prosegue in tutti e due i casi. Durante la
    compilazione può chiedere la **causale contabile** e il **codice IVA**
    quando non riesce a dedurli.

    **F5 - Magaz.** fa la stessa domanda per il carico.

!!! tip "Le righe manuali della causale le completi tu"

    Se la causale ha righe con inserimento **manuale**, la prima nota le mostra
    in fondo, dopo le righe già calcolate, con il conto, Dare o Avere e
    l'importo a zero: scrivi l'importo e premi ++f2++. Quelle lasciate a zero
    non vengono registrate. Compaiono solo la prima volta, subito dopo
    **F4 - Contab.**: riaprendo la registrazione più tardi vanno aggiunte a
    mano.

!!! tip "La ritenuta d'acconto si registra da sola"

    Se la causale ha le righe con imputazione `19` —
    [come prepararla](causali-contabili.md#registrare-la-ritenuta-dacconto) —
    l'importo della ritenuta arriva dalla fattura: il debito verso il fornitore
    scende e quello verso l'Erario sale. Nella prima nota lo puoi correggere.

    La stessa causale va bene anche per le fatture **senza** ritenuta: le due
    righe restano a zero e non vengono registrate.

!!! note "Il conto di costo può venire dal fornitore"

    La causale proposta è quella del fornitore, o in mancanza quella degli
    acquisti della ditta. Se il fornitore ha una **Contropartita abituale**
    nella scheda *Impostazioni* della sua
    [anagrafica](../anagrafiche/anagrafica-fornitori.md#impostare-la-contropartita-abituale),
    le righe di costo della causale prendono quel conto al posto del loro:
    così una sola causale «Fattura acquisto» serve per l'energia elettrica, la
    cancelleria e ogni altra voce di spesa.

!!! tip "Filtra decide che cosa si vede, non che cosa si scarica"

    Apre *Seleziona Periodo Acquisizione*: due date e la scelta se mostrare
    anche gli **archiviati**. L'icona è un calendario perché il filtro è
    anzitutto sul periodo.

    Non tocca né lo scarico né l'archivio: cambia soltanto l'elenco a video. È
    il comando da usare quando una fattura « non si trova »: quasi sempre è
    fuori periodo o è stata archiviata.

    **All'apertura il periodo è già impostato sugli ultimi quindici giorni**, e
    l'elenco aggiunge quello che è stato scaricato o modificato negli ultimi
    sette. Una fattura ricevuta prima — anche se è in archivio e non è stata
    archiviata — **non compare finché non allarghi le date**. È il motivo più
    comune per cui una fattura sembra non essere mai entrata.

    **Quando il periodo lo scegli tu, l'elenco mostra solo quello**, senza
    aggiungere le ultime arrivate. Se sincronizzi con un periodo scelto, le
    fatture appena scaricate che ne restano fuori non compaiono: riapri *Filtra*
    e premi **Togli Filtro**, che riporta l'elenco com'era all'apertura.

!!! info "Il caricamento manuale rende conto di ogni file"

    **F2 - Carica** accetta anche più file in una volta, e alla fine dice
    quanti ne ha **importati**, **scartati**, trovati **già presenti** e
    **ignorati**.

    Le quattro parole non sono sinonimi:

    - **importato** — la fattura è entrata in archivio adesso;
    - **presente** — c'era già, riconosciuta dal nome del file, e non viene
      duplicata. Non è un errore: è la risposta normale quando si ricarica per
      sbaglio qualcosa di già acquisito;
    - **scartato** — il file non si è potuto leggere, o non si è potuto
      scrivere in archivio;
    - **ignorato** — il file era leggibile, ma hai risposto **No** alla domanda
      sull'intestazione diversa.

    Sotto il riepilogo il programma indica un **resoconto**, un file di testo
    nella cartella `log` del programma, con una riga per ogni file caricato:
    l'esito, e per le fatture scartate il motivo preciso. È lì che si guarda
    quando i numeri non tornano.

    !!! warning "Il nome del file è la chiave"

        Il riconoscimento di « già presente » si basa sul **nome del file**,
        non sul contenuto. Un file rinominato rientra come nuovo, e la stessa
        fattura finisce in archivio due volte.

## Vedi anche

- [Registrazione di prima nota](registrazione-prima-nota.md)
- [Anagrafica fornitori](../anagrafiche/anagrafica-fornitori.md)
- [Causali contabili](causali-contabili.md)
- [Utenti](../anagrafiche/utenti.md)
