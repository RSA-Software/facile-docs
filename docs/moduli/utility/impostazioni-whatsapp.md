---
title: Impostazioni WhatsApp
description: "La schermata di Facile Green che collega WhatsApp Business all'installazione: collegamento passo passo, numeri e depositi, diagnostica, messaggio di prova e blocco per canone di assistenza."
modulo: Utility
maschera_id: ImpostazioniWhatsApp (Facile Green)
---

# Impostazioni WhatsApp

Da questa schermata di Facile Green colleghi l'installazione a **WhatsApp
Business**, associ ogni numero aziendale a un deposito e controlli che il
collegamento funzioni. Serve a chi amministra Facile: si fa una volta, poi la
schermata resta per controllare lo stato e per le rare azioni di ripristino.

!!! info "In sintesi"

    - **Percorso:** Facile Green ▸ Utility ▸ Impostazioni WhatsApp
    - **Scorciatoia:** nessuna
    - **Permessi richiesti:** le schermate **COLLEGAMENTO WHATSAPP** (modifica, per collegare e scollegare) e **DIAGNOSTICA WHATSAPP** (lettura per vedere lo stato; l'azione speciale 1 per le azioni e il messaggio di prova). Il gruppo AMMINISTRAZIONE le riceve da solo.
    - **Servizio:** richiede il contratto di assistenza attivo

<!-- DA VERIFICARE: i permessi delle due schermate si assegnano da Archivi ▸ Utenti come le altre voci del menu web? -->

---

## A cosa serve

WhatsApp Business ha bisogno di un accordo con Meta (la società di
WhatsApp): un account aziendale, uno o più numeri di telefono, un metodo di
pagamento. Questa schermata ti accompagna nel collegamento di quell'account a
Facile e poi ti dice in ogni momento se il collegamento è sano.

Con il collegamento attivo, Facile riceve i messaggi che i clienti scrivono ai
numeri aziendali. In questa versione la schermata è
l'unica parte di WhatsApp che si vede: la casella dei messaggi, i modelli di
messaggio e l'invio dei documenti **non ci sono ancora** e arriveranno con le
prossime versioni.

## Prerequisiti

Prima di cominciare occorre:

- **il contratto di assistenza attivo**: senza, il servizio WhatsApp è sospeso
  (vedi [Blocco per canone](#blocco-per-canone-non-in-regola));
- **un account Meta** con cui accedere alla pagina di collegamento: durante la
  procedura potrai scegliere o creare l'account WhatsApp Business, scegliere il
  numero e indicare il metodo di pagamento;
- **il numero di telefono aziendale** da collegare, che deve poter ricevere
  una verifica da Meta;
- **i depositi** già presenti in Facile, perché ogni numero si associa a un
  deposito;
- **l'indirizzo pubblico del servizio**, cioè il nome del tunnel con cui il
  servizio di Facile Green si raggiunge da Internet (per esempio
  `rossi.rsasoftware.cloud`): te lo dà chi ha installato Facile Green, e lo
  scrivi nella schermata prima di premere **Collega**;
- **la ricezione già predisposta** da chi ha installato Facile Green: se la voce
  **Ricezione dei messaggi** della diagnostica dice «non attiva», chiama chi ha
  fatto l'installazione (vedi
  [Installazione del servizio WhatsApp](impostazioni-whatsapp-installazione.md)).

## La maschera

![Impostazioni WhatsApp](../../assets/img/utility/impostazioni-whatsapp.png)

La schermata ha quattro blocchi, uno sotto l'altro:

1. **Collegamento**: lo stato e il passo successivo da fare, l'ultimo errore del
   collegamento se ce n'è uno, il campo dell'indirizzo pubblico del servizio con
   il pulsante **Salva indirizzo**, e i pulsanti **Collega** (o **Riapri il
   collegamento**) e **Scollega**.
2. **Numeri e depositi**: l'elenco dei numeri arrivati da Meta, con il deposito
   di ciascuno e il numero principale, e il pulsante **Conferma numeri**.
3. **Diagnostica**: lo stato di salute del servizio, in parole semplici.
4. **Azioni**: i pulsanti di ripristino e il messaggio di prova.

In alto a destra il pulsante **Aggiorna** rilegge lo stato. Mentre il
collegamento avanza da solo (stati *Collegamento richiesto*, *Accesso a Meta
completato* e *Indirizzo impostato presso Meta*) la schermata si aggiorna da
sola ogni 15 secondi.

Se il tuo profilo può collegare WhatsApp ma non può leggere la diagnostica,
vedi solo il campo dell'indirizzo pubblico, i pulsanti **Salva indirizzo**,
**Collega** e **Scollega** e un avviso (vedi *Controlli e
messaggi*): per vedere anche lo stato serve la lettura di **DIAGNOSTICA
WHATSAPP**.

## Campi

### Collegamento

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Stato** |  | Dove si trova il collegamento. Si legge soltanto. | Non collegato; Collegamento richiesto; Accesso a Meta completato; Indirizzo impostato presso Meta; Numeri associati; Modelli installati; Attivo; Da ricollegare; Scollegato |
| **Passo successivo** |  | Cosa devi fare adesso, o cosa sta facendo il servizio. Con gli stati *Collegamento richiesto*, *Accesso a Meta completato* e *Indirizzo impostato presso Meta* aggiunge «(aggiornamento ogni 15 secondi)». | Testo di aiuto |
| **Account WhatsApp Business** |  | Il codice dell'account aziendale presso Meta. | «non ancora collegato» finché manca |
| **Indirizzo pubblico del servizio** |  | L'indirizzo pubblico salvato nel servizio, su cui Meta consegna i messaggi a questa installazione. | «non impostato» finché manca |
| **Porta di ricezione** |  | La porta del server su cui il servizio ascolta i messaggi di Meta: serve a chi installa per la regola del tunnel. | Un numero; «non nota» se il file dei segreti non si legge |
| **Autorizzazione di Meta** |  | Dice se Facile ha ricevuto da Meta il permesso di usare l'account. Il permesso in sé non si vede mai. | presente; non presente |
| **Ultimo errore del collegamento** |  | Riquadro rosso che compare solo quando il collegamento si è fermato per un motivo da sistemare (per esempio un secondo account, il codice scaduto, l'indirizzo pubblico mancante), con la data e l'ora. Sparisce quando il collegamento fa un passo avanti. | Vedi *Controlli e messaggi* |
| **Indirizzo pubblico del servizio (nome del tunnel)** | ✓ | Il nome con cui il servizio si raggiunge da Internet, da scrivere senza `https://` e senza percorso. È obbligatorio per collegare, se il servizio non lo ha già; dopo il collegamento si cambia con **Salva indirizzo**. Mostra quello salvato finché non lo modifichi. | Lettere, cifre, punti e trattini, con almeno un punto; ogni parte fra i punti da 1 a 63 caratteri, senza trattino all'inizio o alla fine; non un indirizzo IP; al massimo 253 caratteri (per esempio `rossi.rsasoftware.cloud`) |

I nove stati, nell'ordine in cui di solito si susseguono:

| Stato | Cosa significa | Cosa fare |
|---|---|---|
| **Non collegato** | WhatsApp non è mai stato collegato. | Premi **Collega**. |
| **Collegamento richiesto** | Hai avviato il collegamento e Facile aspetta che tu finisca sulla pagina di Meta. Il codice vale 15 minuti. | Completa la procedura nella pagina che si è aperta. |
| **Accesso a Meta completato** | Meta ha dato l'autorizzazione e il servizio sta impostando l'indirizzo. | Aspetta: passa da solo. Se resta qui, manca l'indirizzo pubblico del servizio oppure la regola del tunnel: la schermata lo dice in un avviso. |
| **Indirizzo impostato presso Meta** | L'indirizzo è a posto e i numeri sono arrivati. | Associa i numeri ai depositi e premi **Conferma numeri**. |
| **Numeri associati** | I depositi sono scelti ma l'attivazione non è conclusa. | Premi **Conferma numeri**. |
| **Modelli installati** | Passaggio di chiusura dell'attivazione. | Aspetta: passa da solo. |
| **Attivo** | WhatsApp funziona. | Niente. |
| **Da ricollegare** | Meta ha rifiutato l'autorizzazione, oppure il file dei segreti manca su questo server o non si decifra (di solito dopo un cambio di server). Gli invii sono fermi: i messaggi da inviare restano in coda, anche durante il nuovo collegamento, e partono quando lo stato torna **Attivo**. | Premi **Collega** per rifare il collegamento. |
| **Scollegato** | Hai scollegato WhatsApp. | Premi **Collega** per ricollegarlo. |

### Numeri e depositi

Ogni riga è un numero aziendale arrivato da Meta.

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Numero** |  | Il numero, con le ultime cifre in chiaro e le altre nascoste (per esempio +39 333 ***4567). | Si legge soltanto |
| **Nome** |  | Il nome che il numero ha presso Meta. | Si legge soltanto |
| **Stato** |  | Se il numero è utilizzabile. Un numero che Meta non restituisce più (per esempio perché è passato a un altro account) risulta non disponibile. | Si legge soltanto |
| **Qualità** |  | Il giudizio di Meta sulla qualità dei messaggi inviati da quel numero. | Si legge soltanto |
| **Deposito** |  | Il deposito a cui il numero appartiene. In questa versione si registra soltanto: la divisione dei numeri per deposito fra gli utenti arriverà con la casella dei messaggi. | I depositi di Facile; **Nessun deposito** per un numero non legato a un deposito |
| **Principale** |  | Il numero da cui partono i messaggi che non indicano un numero. Ce n'è uno solo. | Una sola scelta, fra i numeri attivi |

Finché non ci sono numeri la tabella dice «Nessun numero ancora: compare dopo
il collegamento.»

### Diagnostica

| Voce | Cosa dice |
|---|---|
| **Canone di assistenza** | Se il contratto di assistenza è in regola e quando è stato controllato l'ultima volta: «Non ancora verificato», «In assistenza» o «Non in assistenza». |
| **Invio dei messaggi** | «Invio consentito», oppure «Invio bloccato» seguito dal motivo (per esempio il canone sospeso, o il collegamento da rifare). |
| **Ultimo evento ricevuto** | Quando Meta ha mandato l'ultima notizia (un messaggio, un esito di consegna). «nessuno» se non è ancora arrivato niente. |
| **Iscrizione dell'app** | Se l'applicazione di Facile risulta iscritta all'account presso Meta, e da quando è stato verificato. |
| **Ricezione dei messaggi** | «attiva» se Facile è in ascolto dei messaggi di Meta; «non attiva» con il motivo se non lo è. |
| **Turno di elaborazione** | Quale servizio sta lavorando sui messaggi. Serve solo all'assistenza. |
| **Eventi ricevuti** | Le notizie arrivate da Meta: **In coda** (da elaborare), **In elaborazione**, **Elaborati**, **In errore**. Gli **In errore** compaiono in rosso: sono notizie che Facile non è riuscito a elaborare. |
| **Messaggi in uscita** | I messaggi che Facile ha inviato o deve inviare, per stato (per esempio in coda, inviato, consegnato, letto, fallito) e per priorità. Sotto la tabella la schermata spiega le priorità: *Alta* sono i messaggi scritti da un utente e quelli di prova, che partono per primi; *Normale* quelli automatici; *Bassa* le campagne, che partono quando non c'è altro da inviare. |
| **Contatori** | Conteggi per l'assistenza: errori, eventi di tipo sconosciuto, **Stati di messaggi sconosciuti** (esiti di consegna arrivati per messaggi che Facile non conosce), contatti da unificare, ed **Eventi in errore cancellati (conservati 30 giorni)**. |
| **Ultimo giro dei processi** | Quando ogni attività di fondo ha girato per l'ultima volta. Se una è ferma da molto, avvisa l'assistenza. |
| **Ultimo messaggio di prova** | L'esito dell'ultimo messaggio di prova, con l'errore se è fallito. |

Il numero dei messaggi in uscita comprende tutti quelli inviati dall'inizio,
anche consegnati e letti: cresce nel tempo.

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Aggiorna** |  | Rilegge lo stato. |
| **Salva indirizzo** |  | Salva l'indirizzo pubblico scritto nel campo. Con il collegamento avviato o attivo lo imposta subito presso Meta su ogni numero e dice com'è andata. Si può usare solo dopo il primo collegamento: prima l'indirizzo si manda con **Collega**. |
| **Collega** |  | Avvia il collegamento, con l'indirizzo pubblico scritto nel campo, e apre in una nuova scheda la pagina di Meta. Si può premere con lo stato *Non collegato*, *Scollegato*, *Da ricollegare* o *Collegamento richiesto*. |
| **Riapri il collegamento** |  | È il nome che **Collega** prende mentre il collegamento è già richiesto: riparte con un codice nuovo e riapre la pagina di Meta, per esempio se hai chiuso la scheda per sbaglio. |
| **Scollega** |  | Interrompe il collegamento dopo una conferma. Disattivato con lo stato *Non collegato* o *Scollegato*, e quando il file dei segreti del servizio è di un'altra installazione. |
| **Conferma numeri** |  | Salva il deposito di ogni numero e il numero principale. Con lo stato *Indirizzo impostato presso Meta* o *Numeri associati* attiva WhatsApp; con WhatsApp già attivo cambia soltanto depositi e principale. |
| **Riafferma** |  | Reimposta presso Meta l'indirizzo di ogni numero e verifica l'iscrizione dell'app all'account (la verifica soltanto: se manca, serve R.S.A.). |
| **Ruota segreto** |  | Cambia il segreto dell'indirizzo su cui Meta consegna i messaggi, dopo una conferma. |
| **Rielabora eventi** |  | Rimette in coda le notizie finite in errore, dopo una conferma, perché Facile ci riprovi. |
| **Messaggio di prova** |  | Manda un messaggio di prova al numero scritto nel campo **Numero a cui mandare il messaggio di prova**. |

## Come si fa

### Collegare WhatsApp

1. Apri **Utility ▸ Impostazioni WhatsApp** e controlla che lo stato sia
   **Non collegato** (o **Scollegato**).
2. Nel campo **Indirizzo pubblico del servizio (nome del tunnel)** scrivi
   l'indirizzo che ti ha dato chi ha installato Facile Green, per esempio
   `rossi.rsasoftware.cloud`. Se il campo lo mostra già, lascialo com'è.
3. Premi **Collega**.
4. Si apre una nuova scheda con la pagina di collegamento. Se il browser la
   blocca, compare sotto il titolo l'avviso «Se la pagina di collegamento non
   si è aperta, aprila da qui (il codice vale 15 minuti).»: premi il
   collegamento **aprila da qui**.
5. Nella pagina premi **Collega WhatsApp** e segui la procedura di Meta: accedi,
   scegli o crea l'account WhatsApp Business, scegli il numero e indica il
   metodo di pagamento.
6. Alla fine la pagina dice «Collegamento riuscito: puoi chiudere questa
   pagina e tornare al gestionale.» Chiudila.
7. Torna alla schermata e aspetta: lo stato passa da solo da **Collegamento
   richiesto** ad **Accesso a Meta completato** e poi a **Indirizzo impostato
   presso Meta**.
8. Nella tabella **Numeri e depositi** scegli il **Deposito** di ogni numero e
   assicurati che sia segnato il numero **Principale**.
9. Premi **Conferma numeri**.
10. Compare «Numeri confermati: WhatsApp è attivo.» e lo stato diventa **Attivo**.

!!! note "Se il collegamento non avanza"

    Se il collegamento si ferma per un motivo da sistemare, sotto lo stato
    compare il riquadro rosso **Ultimo errore del collegamento** con il motivo
    e cosa fare (vedi *Controlli e messaggi*): per esempio il codice scaduto
    (vale 15 minuti), che si risolve con **Riapri il collegamento**. Se lo
    stato resta **Accesso a Meta completato**, un avviso dice se manca
    l'indirizzo pubblico (scrivilo e premi **Salva indirizzo**) o se va
    controllata la regola del tunnel (chiama chi ha installato il servizio).

### Scollegare WhatsApp

1. Premi **Scollega**.
2. Leggi la domanda di conferma e premi **Scollega**; **Annulla** lascia tutto com'è.
3. Lo stato diventa **Scollegato**: Facile non invia e non riceve più messaggi
   e i numeri vengono liberati. Per riattivare il servizio si rifà il
   collegamento.

Se il server di R.S.A. non risponde o rifiuta, compare l'errore e non cambia
nulla: WhatsApp resta collegato e continua a ricevere i messaggi. Riprova più
tardi.

### Cambiare l'indirizzo pubblico del servizio

Serve quando chi gestisce l'installazione cambia il tunnel, o quando lo stato
resta **Accesso a Meta completato** perché l'indirizzo manca.

1. Scrivi il nuovo indirizzo nel campo **Indirizzo pubblico del servizio (nome
   del tunnel)**, senza `https://` e senza percorso.
2. Premi **Salva indirizzo**.
3. Compare l'esito: con il collegamento avviato o attivo l'indirizzo viene
   impostato subito presso Meta su ogni numero; se Meta non risponde, o un
   numero non riesce, il servizio riprova da solo dopo cinque minuti circa,
   finché l'indirizzo non è impostato su tutti i numeri.

### Cambiare deposito o numero principale

1. Con WhatsApp **Attivo**, scegli il nuovo **Deposito** di un numero, oppure il
   nuovo **Principale**.
2. Premi **Conferma numeri**.
3. Compare «Numeri confermati: WhatsApp è attivo.»

Mentre modifichi la tabella la schermata non la riscrive: le tue scelte non
vengono perse dall'aggiornamento automatico.

### Mandare un messaggio di prova

1. Nel blocco **Azioni** scrivi il numero nel campo **Numero a cui mandare il
   messaggio di prova**, con il prefisso internazionale (per esempio +39 333
   1234567).
2. Premi **Messaggio di prova**.
3. Compare il messaggio del servizio: il messaggio di prova è in coda. Il suo
   esito si legge in **Ultimo messaggio di prova**.

Il messaggio parte dal numero principale e dice «Messaggio di prova da
Facile».

!!! warning "Il messaggio di prova arriva solo se quel numero ha scritto prima"

    Il messaggio di prova arriva solo se quel numero ha scritto al numero
    aziendale nelle ultime 24 ore: fuori da questa finestra Meta lo rifiuta e
    nella diagnostica comparirà come fallito. Per provare, scrivi dal telefono
    di prova al numero aziendale e poi premi **Messaggio di prova**.

### Capire cosa non va

1. Leggi **Stato** e **Passo successivo**: spesso dicono già cosa fare.
2. Se lo stato è **Attivo** ma i messaggi non arrivano, guarda **Ricezione dei
   messaggi**: se è «non attiva» chiama chi ha installato il servizio.
3. Se **Invio dei messaggi** dice «Invio bloccato», leggi il motivo: se è il
   contratto di assistenza, vedi
   [Blocco per canone](#blocco-per-canone-non-in-regola).
4. Se **In errore** negli eventi ricevuti è maggiore di zero, premi **Rielabora
   eventi**.
5. Se il problema dura, premi **Riafferma**; se pensi che l'indirizzo di
   ricezione sia stato conosciuto da qualcuno che non doveva, premi **Ruota segreto**.

### Le azioni di ripristino

| Azione | Quando si usa | Cosa succede |
|---|---|---|
| **Riafferma** | Dopo un cambio di indirizzo o di server; oppure se Meta non consegna più i messaggi. | Facile reimposta presso Meta l'indirizzo di ogni numero e verifica l'iscrizione dell'app all'account. L'iscrizione non la modifica: se risulta mancante, chiama R.S.A. Il servizio fa lo stesso da solo a ogni avvio e ogni ora, e reimposta l'indirizzo anche dove un cambio precedente non era riuscito; se l'indirizzo non si imposta su tutti i numeri, o Meta non risponde, riprova dopo cinque minuti circa. |
| **Ruota segreto** | Se l'indirizzo di ricezione può essere stato visto da altri. | Il segreto cambia e il nuovo indirizzo viene impostato su ogni numero attivo. Il segreto vecchio resta valido per 24 ore, perché i messaggi già in viaggio non si perdano. Se il nuovo indirizzo non si imposta su tutti i numeri il messaggio lo dice, e il servizio riprova da solo ogni cinque minuti circa. |
| **Rielabora eventi** | Quando **In errore** non è zero. | Le notizie in errore tornano in coda e vengono riprovate. Il messaggio dice quante sono state rimesse in coda. |

## Blocco per canone non in regola

Il servizio WhatsApp fa parte del contratto di assistenza. Se il contratto non
è attivo, **le funzioni di valore aggiunto si fermano e i dati restano a
disposizione**:

| Funzione | Con il canone non in regola |
|---|---|
| Ricezione dei messaggi | continua |
| Invio di messaggi | **fermo** |
| Messaggio di prova | **fermo** |
| Nuovo collegamento | **fermo** |

La consultazione dello storico e l'esportazione dei dati non ci sono ancora:
quando arriveranno, resteranno disponibili anche con il canone non in regola.

Il messaggio che compare è «Servizio WhatsApp sospeso: contratto di assistenza
non attivo». Nella diagnostica, **Invio dei messaggi** dice «Invio bloccato:
Servizio WhatsApp sospeso: contratto di assistenza non attivo».

Facile controlla il contratto ogni ora. Se il server di R.S.A. non risponde,
vale l'ultima risposta positiva per un massimo di 72 ore; passate quelle, senza
una risposta positiva l'invio si ferma anche se il contratto è in regola. Per
**Canone di assistenza**, «Non ancora verificato» significa che il server di
R.S.A. non ha mai risposto.

Quando il contratto torna in regola l'invio riparte da solo al controllo
successivo, entro cinque minuti circa se l'ultimo controllo non era riuscito,
altrimenti entro un'ora. Per regolarizzare il contratto contatta R.S.A.

## Il file dei segreti e la copia di sicurezza

L'autorizzazione di Meta e gli altri segreti del collegamento sono scritti in un
file protetto del servizio, `cfg\whatsapp.json`. Il file è cifrato **per il
computer e per l'account** con cui gira il servizio: copiato altrove non si
legge.

- **Fai la copia di sicurezza di questo file** insieme al resto della cartella
  `cfg`, e custodiscila con accesso limitato agli amministratori: contiene le
  chiavi del collegamento.
- **Il recupero è sempre il ricollegamento.** Se cambi server o l'account con cui
  gira il servizio, il file non si decifra più, oppure sul server nuovo non c'è
  proprio: lo stato vale **Da ricollegare** e gli invii si fermano (i messaggi
  restano in coda). Con il file che non si decifra il passo successivo dice «Il
  file dei segreti di WhatsApp non si decifra (di solito dopo un cambio di server
  o dell'account del servizio): premi «Collega» e conferma la ricreazione del
  file.» Premi **Collega** (con l'indirizzo pubblico nel campo): se serve la
  schermata chiede di ricreare il file (vedi *Controlli e messaggi*) e, dopo la
  conferma, ripete il collegamento. Il collegamento riprende la stessa
  installazione di prima presso R.S.A., quindi i numeri non risultano già
  collegati a un'altra installazione.
- **Ripristinando un vecchio backup** del file sullo stesso server il
  collegamento si riallinea da solo: il servizio reimposta l'indirizzo di ogni
  numero e verifica l'iscrizione all'avvio. I messaggi arrivati nel frattempo
  dipendono dalla riconsegna di Meta.
- **Un file dei segreti di un'altra installazione** (per esempio copiato da un
  altro cliente, o un servizio puntato per errore sull'archivio sbagliato) non
  lavora su questo archivio: il passo successivo lo dice, quel servizio non
  elabora i messaggi e **Collega**, **Salva indirizzo**, **Conferma numeri**,
  **Ruota segreto**, **Riafferma** e **Scollega** rispondono senza cambiare
  nulla (**Scollega** è anche disattivato). Serve l'intervento di R.S.A.
- **Due servizi sullo stesso archivio.** Se la schermata è servita da un
  servizio che non ha il file dei segreti, mentre WhatsApp è collegato da un
  altro servizio che lavora sullo stesso archivio, **Salva indirizzo**,
  **Conferma numeri**, **Ruota segreto** e **Riafferma** rispondono «Questo
  servizio non ha il file dei segreti di WhatsApp...» senza cambiare nulla: si
  usano dalla schermata del servizio che ha collegato WhatsApp. **Collega**,
  se quell'altro servizio è acceso, chiede conferma prima di collegare da qui
  (vedi *Domande di conferma*).

## Controlli e messaggi

### Nella schermata

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il tuo profilo può collegare WhatsApp ma non vedere lo stato del collegamento: serve anche la lettura della schermata «Diagnostica WhatsApp».* | Hai il permesso di collegare ma non quello di leggere la diagnostica. | Chiedi all'amministratore di darti anche la lettura di **DIAGNOSTICA WHATSAPP**. |
| *Premi «Collega»: si apre la pagina di accesso a WhatsApp Business.* | Passo successivo con lo stato *Non collegato*. | Premi **Collega**. |
| *Completa il collegamento nella pagina che si è aperta: questa pagina si aggiorna da sola.* | Passo successivo con lo stato *Collegamento richiesto*. | Finisci la procedura nella pagina di Meta; se l'hai persa, **Riapri il collegamento**. |
| *Attendi: il servizio sta impostando l'indirizzo presso Meta.* | Passo successivo con lo stato *Accesso a Meta completato*. | Aspetta qualche secondo. |
| *Associa i numeri ai depositi e premi «Conferma numeri».* | Passo successivo con lo stato *Indirizzo impostato presso Meta*. | Scegli i depositi e premi **Conferma numeri**. |
| *Premi «Conferma numeri» per attivare WhatsApp.* | Passo successivo con lo stato *Numeri associati*. | Premi **Conferma numeri**. |
| *Attendi: il servizio sta completando l'attivazione.* | Passo successivo con lo stato *Modelli installati*. | Aspetta qualche secondo. |
| *Nessuno: WhatsApp è attivo.* | Passo successivo con lo stato *Attivo*. | Niente. |
| *Premi «Collega» per rifare il collegamento.* | Passo successivo con lo stato *Da ricollegare*. | Premi **Collega**. |
| *Premi «Collega» per collegare di nuovo WhatsApp.* | Passo successivo con lo stato *Scollegato*. | Premi **Collega**. |
| *Il file dei segreti di WhatsApp non si decifra (di solito dopo un cambio di server o dell'account del servizio): premi «Collega» e conferma la ricreazione del file.* | Il file protetto non si legge più: è cambiato il server o l'account del servizio. Gli invii sono fermi e i messaggi restano in coda. | Premi **Collega** e conferma la ricreazione: il collegamento riprende la stessa installazione. Vedi nella scheda Impostazioni WhatsApp la sezione «Il file dei segreti e la copia di sicurezza». |
| *Il file dei segreti di WhatsApp di questo servizio è di un'altra installazione: questo servizio non elabora i messaggi di WhatsApp. Per sistemare serve l'intervento di R.S.A.* | Il servizio che risponde alla schermata ha il file dei segreti di un'altra installazione, non di questo archivio. | Chiama R.S.A. |
| *Il collegamento resta su «Accesso a Meta completato» finché manca l'indirizzo pubblico del servizio: scrivilo qui sotto e premi «Salva indirizzo».* | Avviso con lo stato *Accesso a Meta completato*: il servizio non sa ancora a quale indirizzo Meta deve consegnare i messaggi. | Scrivi l'indirizzo pubblico e premi **Salva indirizzo**. |
| *Se il collegamento resta su «Accesso a Meta completato», controlla che la regola del tunnel porti l'indirizzo pubblico alla porta di ricezione indicata qui sotto (vedi il manuale di installazione).* | Avviso con lo stato *Accesso a Meta completato*, con l'indirizzo pubblico già salvato. Di solito passa da solo in pochi istanti. | Se non passa, chiama chi ha installato il servizio: vedi [Installazione del servizio WhatsApp](impostazioni-whatsapp-installazione.md). |
| *Scrivi solo il nome dell'indirizzo pubblico, per esempio rossi.rsasoftware.cloud, senza https:// né percorso.* | Premendo **Collega** o **Salva indirizzo**, l'indirizzo scritto non è un nome valido. | Correggilo: solo lettere, cifre, punti e trattini, con almeno un punto. |
| *Ultimo errore del collegamento (gg/mm/aaaa hh:mm:ss): L'archivio è già collegato a un altro account WhatsApp: per cambiare account serve l'intervento di R.S.A.* | Nella procedura di Meta è stato scelto un account WhatsApp Business diverso da quello già collegato a questo archivio. Il collegamento è stato respinto e liberato presso R.S.A. | Ripeti il collegamento scegliendo l'account di prima; per cambiare account chiama R.S.A. |
| *Ultimo errore del collegamento (...): Il codice di collegamento è scaduto (vale 15 minuti) prima che l'accesso a Meta fosse completato: avviare di nuovo il collegamento.* | Sono passati 15 minuti senza che la procedura di Meta fosse completata. | Premi **Riapri il collegamento** e completa la procedura. |
| *Ultimo errore del collegamento (...): Il server RSA ha già consegnato l'autorizzazione di questo collegamento e non la consegna una seconda volta: avviare di nuovo il collegamento.* | Il server di R.S.A. dice di aver già consegnato l'autorizzazione di questo collegamento, ma il servizio non l'ha conservata: di solito la risposta si è persa per strada (per esempio la rete è caduta proprio in quel momento). Non compare mentre stai ancora completando la procedura di Meta, nemmeno quando ricolleghi un WhatsApp che era attivo: quell'attesa è normale. | Premi **Riapri il collegamento**. |
| *Ultimo errore del collegamento (...): Il server RSA non ha indicato l'account WhatsApp del collegamento: avviare di nuovo il collegamento.* | Il server di R.S.A. non ha detto quale account è stato collegato: non si salva nulla. | Premi **Riapri il collegamento**; se si ripete chiama R.S.A. |
| *Ultimo errore del collegamento (...): L'autorizzazione di Meta è arrivata ma il file dei segreti non si è potuto scrivere: avviare di nuovo il collegamento.* | Il servizio non ha potuto scrivere il file protetto (permessi della cartella, disco pieno). | Fai controllare la cartella del servizio a chi l'ha installato, poi **Riapri il collegamento**. |
| *Ultimo errore del collegamento (...): L'autorizzazione di Meta è arrivata ma l'archivio non si è potuto aggiornare: avviare di nuovo il collegamento.* | Il database non ha risposto proprio mentre arrivava l'autorizzazione. | Premi **Riapri il collegamento**. |
| *Ultimo errore del collegamento (...): Manca l'indirizzo pubblico del servizio (il nome del tunnel, ad esempio rossi.rsasoftware.cloud): indicarlo in Impostazioni WhatsApp.* | Il servizio non ha l'indirizzo pubblico, quindi non può dire a Meta dove consegnare i messaggi. | Scrivi l'indirizzo nel campo e premi **Salva indirizzo**. |
| *Nessun numero ancora: compare dopo il collegamento.* | Meta non ha ancora consegnato i numeri. | Completa il collegamento. |
| *Nessun messaggio in uscita.* | Facile non ha ancora inviato né accodato messaggi. | Niente. |
| *N messaggi con esito incerto: Meta non ha confermato se sono partiti.* | Per N messaggi Facile non sa se Meta li ha inviati e, per non mandarli due volte, non li rimanda. | Verifica con il cliente se il messaggio è arrivato; se serve, rimandalo a mano. |
| *Se la pagina di collegamento non si è aperta, aprila da qui (il codice vale 15 minuti).* | Il browser ha bloccato la nuova scheda. | Premi **aprila da qui**. |
| *Scrivi il numero col prefisso internazionale, per esempio +39 333 1234567.* | Il numero di prova è vuoto o non comincia con + o 00. | Scrivilo con il prefisso, per esempio +39. |
| *Il numero deve avere da 8 a 15 cifre, senza lettere.* | Il numero di prova ha troppe o poche cifre, o lettere. | Correggilo; spazi e trattini si possono lasciare. |
| *Numeri confermati: WhatsApp è attivo.* | La conferma è riuscita. | Niente. |
| *Numeri confermati. Invio bloccato: Servizio WhatsApp sospeso: contratto di assistenza non attivo.* | I numeri sono a posto ma il contratto di assistenza non è in regola. | Vedi nella scheda Impostazioni WhatsApp la sezione «Blocco per canone non in regola». |
| *Nessun evento da rielaborare.* | Non c'erano eventi in errore. | Niente. |
| *1 evento rimesso in coda.* | Un evento in errore è stato rimesso in coda. | Aspetta e controlla che **In errore** torni a zero. |
| *N eventi rimessi in coda.* | N eventi in errore sono stati rimessi in coda. | Come sopra. |
| *Configurazione riaffermata presso Meta.* | **Riafferma** è riuscita. | Niente. |
| *Configurazione verificata, ma l'indirizzo del webhook non è stato impostato su tutti i numeri: si riprova alla prossima riaffermazione. Il motivo è nel registro del servizio.* | Meta ha risposto, ma per almeno un numero l'indirizzo non è stato accettato, oppure manca l'indirizzo pubblico. | Controlla l'indirizzo pubblico; se il messaggio si ripete chiama l'assistenza. |
| *Segreto cambiato, ma il nuovo indirizzo non è stato impostato su tutti i numeri: si riprova a ogni riaffermazione. Il vecchio indirizzo vale ancora per 24 ore.* | Il segreto è cambiato, ma per almeno un numero Meta non ha accettato il nuovo indirizzo. | Niente nell'immediato: il servizio riprova da solo ogni cinque minuti circa. Se dopo qualche ora il problema resta, premi **Riafferma** e, se non basta, chiama l'assistenza. |
| *Indirizzo pubblico salvato e impostato presso Meta su tutti i numeri.* | **Salva indirizzo** è riuscito. | Niente. |
| *Indirizzo pubblico salvato, ma Meta non ha risposto: si imposta alla prossima riaffermazione.* | L'indirizzo è salvato, ma Meta non ha risposto in quel momento. | Niente: il servizio riprova da solo; oppure premi **Riafferma** fra qualche minuto. |
| *Indirizzo pubblico salvato, ma non è stato impostato su tutti i numeri: si riprova alla prossima riaffermazione.* | Per almeno un numero Meta non ha accettato l'indirizzo. | Come sopra. |
| *Indirizzo pubblico salvato: si imposta presso Meta quando il collegamento è completo.* | Hai salvato l'indirizzo senza un collegamento avviato. | Collega WhatsApp. |
| *Salvataggio dell'indirizzo non riuscito.* | Il servizio non ha salvato l'indirizzo e non ha spiegato perché. | Riprova; se si ripete chiama l'assistenza. |
| *Segreto cambiato e nuovo indirizzo impostato su tutti i numeri. Il vecchio indirizzo vale ancora per 24 ore.* | **Ruota segreto** è riuscita. | Niente: il vecchio segreto smette di valere da solo. |
| *Segreto cambiato, ma Meta non ha risposto: il nuovo indirizzo si imposta alla prossima riaffermazione. Il vecchio indirizzo vale ancora per 24 ore.* | Il segreto è cambiato, ma Meta non ha risposto in quel momento. | Dopo qualche minuto premi **Riafferma**. |
| *Segreto cambiato: il nuovo indirizzo si imposta quando il collegamento è completo. Il vecchio indirizzo vale ancora per 24 ore.* | Hai ruotato il segreto prima di aver completato il collegamento. | Completa il collegamento: il nuovo indirizzo viene impostato allora. |
| *Messaggio di prova messo in coda. Arriva solo se quel numero ha scritto al numero aziendale nelle ultime 24 ore; lo stato si vede nella diagnostica.* | Il messaggio di prova è stato accodato. | Guarda **Ultimo messaggio di prova**; se è fallito, fai prima scrivere il telefono di prova al numero aziendale. |

### Domande di conferma

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il file dei segreti di WhatsApp non si decifra (di solito dopo un cambio di server o dell'account del servizio). Per collegare WhatsApp va ricreato e i segreti attuali andranno persi. Ricreare il file e collegare?* | Premendo **Collega** il file protetto non si legge. Titolo: «Collega WhatsApp». | **Ricrea e collega** per ripartire con un file nuovo (i segreti vecchi non servono più, perché non si leggono); **Annulla** per fermarti. |
| *WhatsApp è collegato da un altro servizio acceso che lavora su questo stesso archivio, e questo servizio non ha il suo file dei segreti. Collegare WhatsApp da qui ha senso solo se quell'altro servizio va dismesso: deve essere fermato, altrimenti i due servizi lavorano insieme sugli stessi messaggi. Collegare da questo servizio?* | Premendo **Collega**: WhatsApp risulta collegato e in questo momento un altro servizio di Facile Green acceso sullo stesso archivio lo sta gestendo (per esempio il server vecchio dopo un trasloco). Titolo: «Collega WhatsApp». | Se l'altro servizio va dismesso, fallo fermare e premi **Collega da qui**: il collegamento riprende la stessa installazione. Altrimenti **Annulla** e usa la schermata del servizio che ha collegato WhatsApp. |
| *Scollegando WhatsApp questa installazione non potrà più inviare né ricevere messaggi. I numeri verranno liberati e per riattivare il servizio bisognerà rifare il collegamento. Scollegare?* | Hai premuto **Scollega**. Titolo: «Scollega WhatsApp». | **Scollega** per confermare, **Annulla** per fermarti. |
| *Si cambia il segreto dell'indirizzo su cui Meta consegna i messaggi e lo si reimposta su ogni numero attivo. Il segreto vecchio resta valido per 24 ore. Ruotare il segreto?* | Hai premuto **Ruota segreto**. Titolo: «Ruota segreto». | **Ruota** per confermare, **Annulla** per fermarti. |
| *N eventi in errore verranno rimessi in coda e rielaborati. Procedere?* | Hai premuto **Rielabora eventi**; con un solo evento il testo dice «1 evento in errore verrà rimesso in coda e rielaborato. Procedere?». Titolo: «Rielabora eventi». | **Rielabora** per confermare, **Annulla** per fermarti. |
| *Nessun evento è in errore: non c'è nulla da rielaborare. Rielaborare lo stesso?* | Hai premuto **Rielabora eventi** ma gli eventi in errore sono zero. | **Annulla**, a meno che l'assistenza ti abbia chiesto di rielaborare lo stesso. |

### Errori che arrivano dal servizio

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Servizio WhatsApp sospeso: contratto di assistenza non attivo* | Il contratto di assistenza non è in regola (premendo **Collega** lo dice il server di R.S.A.), o non è stato verificato nelle ultime 72 ore. Compare premendo **Collega** o **Messaggio di prova**. | Vedi nella scheda Impostazioni WhatsApp la sezione «Blocco per canone non in regola». |
| *Non hai il permesso di collegare WhatsApp.* | Il profilo non può modificare **COLLEGAMENTO WHATSAPP**. | Chiedi il permesso all'amministratore. |
| *Non hai il permesso di vedere la diagnostica di WhatsApp.* | Il profilo non può leggere **DIAGNOSTICA WHATSAPP**. | Chiedi il permesso all'amministratore. |
| *Non hai il permesso di eseguire le azioni di diagnostica di WhatsApp.* | Il profilo non ha l'azione speciale 1 su **DIAGNOSTICA WHATSAPP**. | Chiedi il permesso all'amministratore. |
| *Permessi non verificabili* | Il servizio non riesce a leggere i permessi. | Riprova tra qualche istante; se si ripete chiama l'assistenza. |
| *Il collegamento di WhatsApp è già avviato o attivo* | Hai premuto **Collega** ma il collegamento era già avviato da un'altra postazione o era diventato attivo. | Premi **Aggiorna** e guarda lo stato. |
| *Server RSA non raggiungibile* | Il servizio non riesce a collegarsi al server di R.S.A. | Controlla la connessione a Internet del server e riprova. |
| *Il servizio non risponde. Controlla la connessione e riprova.* | La schermata non riceve risposta dal servizio di Facile Green. | Controlla la connessione e che il servizio sia acceso. |
| *Errore interno: l'operazione su WhatsApp non è riuscita.* | Guasto imprevisto del servizio. | Riprova; se si ripete chiama l'assistenza. |
| *Il file dei segreti di WhatsApp non è leggibile: il collegamento va rifatto.* | Il file protetto non si legge (cambio di server o dell'account del servizio). | Premi **Collega** e conferma la ricreazione del file: il collegamento riprende la stessa installazione. |
| *Manca l'indirizzo pubblico del servizio (il nome del tunnel, ad esempio rossi.rsasoftware.cloud): indicarlo in Impostazioni WhatsApp.* | Hai premuto **Collega** con il campo dell'indirizzo pubblico vuoto, e il servizio non lo ha ancora. | Scrivi l'indirizzo nel campo e premi di nuovo **Collega**. |
| *L'indirizzo pubblico del servizio non è valido: indicare solo il nome, ad esempio rossi.rsasoftware.cloud, senza https:// né percorso.* | L'indirizzo scritto non è un nome valido. | Correggilo e riprova. |
| *WhatsApp non è mai stato collegato: l'indirizzo pubblico si indica al momento del collegamento.* | Hai premuto **Salva indirizzo** prima del primo collegamento. | Scrivi l'indirizzo e premi **Collega**. |
| *Il file dei segreti di questo servizio appartiene a un'altra installazione: contattare R.S.A.* | Hai premuto **Collega**, **Salva indirizzo**, **Conferma numeri**, **Ruota segreto**, **Riafferma** o **Scollega**, ma il file dei segreti del servizio è di un'altra installazione, non di questo archivio. Non è cambiato nulla. | Chiama R.S.A. |
| *Questo servizio non ha il file dei segreti di WhatsApp: l'operazione va fatta dal servizio che ha collegato WhatsApp su questo archivio; se il file è andato perso, rifare il collegamento con «Collega».* | Hai premuto **Salva indirizzo**, **Conferma numeri**, **Ruota segreto** o **Riafferma** su un servizio che non ha il file dei segreti, mentre WhatsApp risulta collegato. Di solito WhatsApp è gestito da un altro servizio sullo stesso archivio. Non è cambiato nulla. | Usa la schermata del servizio che ha collegato WhatsApp. Se quel servizio non c'è più (per esempio dopo un cambio di server), premi **Collega** per rifare il collegamento da qui. |
| *Meta ha rifiutato il token o il file dei segreti non è valido: ricollegare WhatsApp.* | Meta ha ritirato l'autorizzazione (per esempio perché è stata revocata dall'account) o il file è guasto. Lo stato diventa **Da ricollegare**. | Premi **Collega** e rifai il collegamento. |
| *Non c'è nulla da riaffermare: WhatsApp non è collegato.* | Hai premuto **Riafferma** senza un collegamento. | Collega prima WhatsApp. |
| *Meta non risponde: riprovare tra qualche minuto.* | Meta non ha risposto alla richiesta. | Riprova fra qualche minuto. |
| *I dati dell'account WhatsApp non sono ancora arrivati: riprovare più tardi.* | Hai premuto **Riafferma** mentre il collegamento non era ancora finito. | Aspetta che lo stato avanzi e riprova. |
| *WhatsApp non è collegato: non c'è nessun indirizzo del webhook da cambiare.* | Hai premuto **Ruota segreto** senza un collegamento. | Collega prima WhatsApp. |
| *I numeri si assegnano dopo la configurazione dell'indirizzo del webhook: il collegamento non è a questo punto.* | Hai premuto **Conferma numeri** prima che il collegamento arrivasse a *Indirizzo impostato presso Meta*. | Aspetta che lo stato avanzi. |
| *Il collegamento di WhatsApp è cambiato nel frattempo: riprovare.* | Mentre confermavi i numeri lo stato è cambiato (per esempio da un'altra postazione). | Premi **Aggiorna** e riprova. |
| *Il numero principale non è disponibile.* | Hai scelto come principale un numero non attivo. | Scegli un numero attivo. |
| *Nessun numero attivo da usare come principale.* | Non c'è nessun numero attivo da segnare come principale. | Controlla lo stato dei numeri; se sono tutti non disponibili, rifai il collegamento. |
| *Nessun numero WhatsApp attivo: completare prima il collegamento.* | Messaggio di prova senza numeri attivi. | Completa il collegamento. |
| *WhatsApp deve essere ricollegato* | Messaggio di prova con lo stato **Da ricollegare** (anche quando il file dei segreti manca su questo server). | Premi **Collega**. |
| *Il collegamento di WhatsApp non è ancora completato* | Messaggio di prova prima che lo stato sia **Attivo**. | Completa il collegamento. |
| *WhatsApp non è collegato* | Messaggio di prova senza collegamento. | Collega prima WhatsApp. |
| *Collegamento non riuscito.* | Il collegamento non è partito e il servizio non ha spiegato perché. | Riprova; se si ripete chiama l'assistenza. |
| *Scollegamento non riuscito.* | Come sopra, premendo **Scollega**. Non è cambiato nulla: WhatsApp resta collegato e continua a ricevere i messaggi. | Riprova più tardi. |
| *Conferma dei numeri non riuscita.* | Come sopra, premendo **Conferma numeri**. | Riprova; se si ripete chiama l'assistenza. |
| *Riaffermazione non riuscita.* | Come sopra, premendo **Riafferma**. | Riprova fra qualche minuto. |
| *Rotazione del segreto non riuscita.* | Come sopra, premendo **Ruota segreto**. | Riprova fra qualche minuto. |
| *Rielaborazione non riuscita.* | Come sopra, premendo **Rielabora eventi**. | Riprova. |
| *Messaggio di prova non riuscito.* | Come sopra, premendo **Messaggio di prova**. | Riprova; controlla il numero. |
| *Lettura dello stato non riuscita.* | La schermata non ha potuto leggere lo stato. | Premi **Aggiorna**; se si ripete chiama l'assistenza. |

### Accanto a «Ricezione dei messaggi»

Quando la ricezione non è attiva, la voce **Ricezione dei messaggi** dice «non
attiva» e, dopo i due punti, il motivo. Sono problemi dell'installazione, che
risolve chi ha installato il servizio.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Accesso negato alla porta 4065: manca la prenotazione dell'indirizzo (netsh http add urlacl url=http://127.0.0.1:4065/ user=&lt;account del servizio&gt;)* | Il computer non ha ancora dato al servizio il permesso di ascoltare su quell'indirizzo. Il numero della porta può essere diverso da 4065. | Chiama chi ha installato il servizio: vedi [Installazione del servizio WhatsApp](impostazioni-whatsapp-installazione.md). |
| *La porta 4065 è già occupata da un altro programma* | Un altro programma del server usa la porta riservata ai messaggi di Meta. Il numero della porta può essere diverso da 4065. | Chiama chi ha installato il servizio. |
| *Il file dei segreti di WhatsApp non si decifra: il collegamento va rifatto* | All'avvio il file protetto non si è potuto leggere: questo servizio non riceve e non elabora i messaggi di WhatsApp finché il file non viene ricreato. | Premi **Collega** e conferma la ricreazione del file: il collegamento riprende la stessa installazione. |

### Nella pagina di collegamento di Meta

Questi messaggi compaiono nella pagina che si apre con **Collega**, non nella
schermata di Facile.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Collegamento riuscito: puoi chiudere questa pagina e tornare al gestionale.* | La procedura di Meta è finita bene. | Chiudi la pagina e torna alla schermata. |
| *Procedura annullata.* | Hai chiuso o interrotto la finestra di Meta. | Premi di nuovo **Collega WhatsApp** nella stessa pagina. |
| *Collegamento non riuscito.* | Il collegamento non è andato a buon fine e non ci sono dettagli. | Riprova; se si ripete chiama l'assistenza. |
| *Collegamento non riuscito: riprova.* | La pagina non ha raggiunto il servizio di R.S.A. | Controlla la connessione e riprova. |
| *Il codice di collegamento non è valido o è scaduto: avvia di nuovo il collegamento dal gestionale.* | Il codice vale 15 minuti ed è scaduto, o è già stato usato. | Torna a Facile e premi **Riapri il collegamento**. |
| *Codice di collegamento non valido o scaduto* | Come sopra, a procedura già avviata. | Come sopra. |
| *Il numero e' gia' collegato a un'altra installazione* | Quel numero di telefono è già collegato a un'altra installazione di Facile. Un numero si collega a una sola installazione. | Usa un altro numero, oppure scollega il numero dall'altra installazione e riprova. |
| *Il numero indicato non appartiene all'account WhatsApp collegato* | Il numero scelto nella procedura non fa parte dell'account WhatsApp Business scelto. | Riprova scegliendo un numero dell'account. |
| *Account o numero WhatsApp non validi* | Meta non ha indicato l'account o il numero. | Ripeti la procedura fino in fondo. |
| *Meta non ha confermato il collegamento: riprovare dal gestionale* | Meta non ha confermato l'autorizzazione. | Premi **Riapri il collegamento** e ripeti. |
| *Meta non ha accettato l'iscrizione dell'app all'account: riprovare dal gestionale* | Meta ha rifiutato l'iscrizione dell'applicazione all'account. | Premi **Riapri il collegamento** e ripeti; se persiste chiama l'assistenza. |
| *Un'altra operazione sullo stesso account WhatsApp e' in corso: riprovare* | Un'altra installazione sta collegando o scollegando lo stesso account in questo momento. | Aspetta un minuto e ripeti. |
| *Il collegamento e' stato riavviato nel frattempo: riprovare dal gestionale* | Nel frattempo hai premuto di nuovo **Collega** o **Riapri il collegamento**. | Usa la pagina aperta per ultima. |
| *Sessione di collegamento non valida* | La pagina è rimasta aperta troppo a lungo o è stata riaperta da un vecchio collegamento. | Torna a Facile e premi **Riapri il collegamento**. |
| *Errore interno: riprovare più tardi.* | Guasto imprevisto del server di R.S.A. | Riprova più tardi. |

## Note

!!! warning "Un solo account WhatsApp Business per archivio"

    Un archivio si collega a un solo account WhatsApp Business, anche dopo
    **Scollega**. Se nella procedura di Meta scegli un altro account, il
    collegamento viene rifiutato, lo stato resta **Collegamento richiesto** e
    il riquadro **Ultimo errore del collegamento** dice «L'archivio è già
    collegato a un altro account WhatsApp: per cambiare account serve
    l'intervento di R.S.A.». Per cambiare account chiama R.S.A.: **Scollega** e
    **Collega** da soli non bastano.

- Più installazioni possono condividere lo stesso account WhatsApp Business,
  ognuna con i suoi numeri: un numero, però, si collega a una sola installazione.
- Dopo **Scollega** il numero resta presso Meta ma non è più collegato a Facile.
- Il messaggio di prova arriva dal numero principale; se questo non è
  disponibile, dal primo numero attivo.
- La casella dei messaggi, i modelli di messaggio, le campagne e l'invio dei
  documenti non sono ancora presenti: arriveranno con le prossime versioni.

## Vedi anche

- [Installazione del servizio WhatsApp](impostazioni-whatsapp-installazione.md)
- [Impostazioni della postazione](impostazioni-postazione.md)
- [Licenza](gestione-licenza.md)
- [Menu Utility](menu-utility.md)
