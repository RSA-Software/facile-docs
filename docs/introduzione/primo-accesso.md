---
title: Primo accesso
description: Come avviare Facile la prima volta, effettuare il login e selezionare l'azienda di lavoro.
---

# Primo accesso

Questa pagina racconta che cosa succede dal momento in cui si fa doppio clic
sull'icona di Facile a quando si è davanti al menu, pronti a lavorare.

!!! info "In sintesi"

    - **Si apre:** all'avvio del programma, e da Menu ▸ Utility ▸ Seleziona Archivio
    - **Scorciatoia:** ++f2++ entra, ++esc++ chiude il programma
    - **Tentativi:** tre, poi Facile si chiude da solo

---

## Prima di cominciare

L'installazione la fa l'assistenza R.S.A.: sistema il programma, gli archivi e
— se si lavora in rete — il server dei dati. All'utente resta da avere:

- una [licenza](../moduli/utility/gestione-licenza.md) attiva;
- un [utente](../moduli/anagrafiche/utenti.md) con il suo nome e la sua
  password;
- almeno una [ditta](../moduli/anagrafiche/ditte.md) negli archivi.

## La finestra di accesso

All'avvio compare la finestra **Accesso a Facile**, divisa in due. A sinistra,
su fondo blu, ci sono il logo o il nome del prodotto — *Facile*, *Facile
Light*, *Facile Hotel*, *Facile CRM* secondo la versione installata —, la
versione del programma e il riquadro **Novità di questa versione**: un clic
apre in questo manuale l'elenco delle [novità](../novita/index.md). In basso
c'è il collegamento al sito di R.S.A., **www.rsaweb.com**. A destra ci sono i
campi per entrare.

![La finestra di accesso](../assets/img/introduzione/accesso.png)

| Campo | Descrizione |
|---|---|
| **Nome utente** | Il nome con cui si è registrati in Facile — è la **UserID** della scheda utente, non la descrizione. |
| **Password** | La password dell'utente. L'occhio a destra del campo la mostra in chiaro; un altro clic la nasconde di nuovo. Se il Bloc Maiusc è attivo, sotto il campo compare *Bloc Maiusc attivo*. |

### La connessione

Sotto la password una riga dice a quale archivio ci si collega, su quale
computer e con quale database, per esempio **COMEDIL su 192.168.1.101 ·
PostgreSQL**. Di solito non c'è niente da cambiare: **Cambia** apre i campi del
collegamento, **Nascondi** li richiude.

![La connessione aperta, con la scelta del database](../assets/img/introduzione/accesso-connessione.png)

| Campo | Descrizione |
|---|---|
| **Database** | Il tipo di database degli archivi: **FairCom c-tree** o **PostgreSQL**. Il pulsante scelto è pieno. La scelta si ricorda su questo computer, per il tuo utente di Windows, quando l'accesso riesce: le volte successive Facile parte già con quella. |
| **Server** | Il nome del server FairCom c-tree. In una installazione nuova è proposto `FAIRCOMS`. Con **PostgreSQL** il campo non c'è: bastano **Host** e **Archivio**. Ricompare solo quando si importano gli archivi da c-tree a PostgreSQL, con l'etichetta **Server c-tree da importare**. |
| **Host** | Il computer su cui il server gira: `LOCALHOST` se è lo stesso, altrimenti il nome o l'indirizzo di rete. |
| **Archivio** | La cartella degli archivi sul server. In una installazione nuova è proposta `ARCHIVI`. |
| **Crea struttura directory** | Riservata all'installazione: crea le cartelle di lavoro. Su archivi SQL l'etichetta diventa **Crea/Aggiorna Database**. |

I campi si aprono da soli quando manca il server, l'host o l'archivio, quando
il database non è mai stato scelto su questo computer, e quando premi ++f2++
senza server o senza archivio.

!!! note "Il database si sceglie all'ingresso"

    Facile, Facile CRM e Facile Hotel sono lo stesso programma per FairCom
    c-tree e per PostgreSQL. Finché non hai mai scelto, Facile guarda da solo:
    se sul computer indicato in **Host** risponde PostgreSQL e contiene
    l'archivio, propone **PostgreSQL**; altrimenti propone **FairCom c-tree**.
    La ricerca dura un paio di secondi e si fa solo la prima volta.
    Se la connessione non riesce, dopo il messaggio di errore la finestra si
    ripresenta con i campi della connessione aperti: puoi correggerli o
    passare all'altro database. Una scelta che non ha portato dentro non viene
    ricordata. Una volta dentro il tipo non si cambia più: in
    **Seleziona Archivio** la riga lo mostra ma non lo fa scegliere; per
    cambiarlo esci e rientra.

!!! note "La connessione non sempre si vede"

    Quando Facile lavora su archivi locali, o quando il collegamento è già
    stato fatto, la riga della connessione **non compare** e restano solo
    **Nome utente** e **Password**: non è un malfunzionamento, è la stessa
    finestra che si presenta più corta.

    Per lo stesso motivo la finestra può comparire **due volte**: la prima per
    entrare nel server dei dati, la seconda — senza la connessione — per
    riconoscere l'utente fra quelli registrati in Facile. Se la seconda non
    compare, vuol dire che il nome e la password del server sono andati bene
    anche per il programma.

### Tasti

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Accedi (F2)** | ++f2++ | Entra. |
| **Esci (Esc)** | ++esc++ | Chiude il programma senza entrare. |
| Entra dalla password | ++enter++ | Nel campo **Password** entra, come **Accedi**. |
| Campo successivo | ++enter++ oppure ++down++ | Negli altri campi passa al campo seguente. |
| Campo precedente | ++up++ | Torna al campo precedente. |
| **Guida (F1)** | ++f1++ | Apre questa pagina del manuale; fa lo stesso il pulsante **?** in alto a destra, accanto a «Bentornato». |

### Che cosa Facile si ricorda

Server, host e archivio vengono **registrati al primo accesso riuscito** e
riproposti le volte successive: normalmente si digitano una sola volta, il
giorno dell'installazione.

Il nome utente e la password **non si ricordano**: vanno scritti ogni volta.

!!! warning "Tre tentativi e il programma si chiude"

    Se il nome utente non esiste Facile dice *Nome Utente non Valido.*; se la
    password non corrisponde, *Password non Valida.* Dopo il terzo tentativo
    andato male il programma **si chiude**: bisogna riaprirlo.

    Se invece premendo ++f2++ **si sente solo un segnale acustico** e non
    compare nessun messaggio, manca un campo obbligatorio — server, archivio o
    nome utente: il cursore si posiziona su quello da riempire, e per il server
    e l'archivio si aprono i campi della connessione.

!!! note "Chi ha dimenticato la password"

    Le password degli utenti si cambiano dalla scheda
    [Utenti](../moduli/anagrafiche/utenti.md), che però è accessibile solo a chi
    amministra il programma. Se la password persa è proprio quella
    dell'amministratore, l'unica strada è l'[assistenza
    R.S.A.](../moduli/utility/assistenza.md), che dispone di una propria chiave
    di servizio: non è una password impostabile dal programma e non viene
    comunicata.

!!! tip "Durante la prova la password si vede"

    Nei primi dieci giorni di una installazione dimostrativa la password è
    mostrata in chiaro invece che ad asterischi; con l'occhio la puoi
    nascondere. È voluto — serve a non restare fuori mentre si sta provando il
    programma — e smette da sé quando l'installazione diventa definitiva.

## Scegliere la ditta

Entrati, Facile deve sapere **su quale azienda** si lavora.

- Se in archivio c'è **una ditta sola**, la prende e non chiede niente.
- Se ce n'è **più d'una**, apre l'elenco delle ditte: si sceglie con un doppio
  clic, con ++enter++ o con **F2 - OK**. Scrivendo l'inizio della
  **Descrizione** restano solo le ditte che cominciano così; con il **Codice**
  ci si sposta sulla ditta. Da qui le ditte non si inseriscono e non si
  modificano: si fa dal programma aperto, con
  [Archivi ▸ Ditte](../moduli/anagrafiche/ditte.md).

Fatta la scelta, il nome della ditta e l'anno finiscono **nella barra del
titolo**, in alto:

```
FACILE - 00001  MARIO ROSSI S.R.L. - Anno : 2026
```

Con gli archivi SQL la scritta comincia con `FACILE SQL`. È il modo più rapido
per accorgersi di stare lavorando sulla ditta o sull'anno sbagliato.

Per cambiare ditta senza uscire dal programma: **Menu ▸ Utility ▸ Cambio
Ditta**. Chiudendo l'elenco senza scegliere si resta sulla ditta di prima.
Due risposte possibili al posto dell'elenco:

| Messaggio | Che cosa vuol dire |
|---|---|
| *Una sola ditta e' presente in archivio!* | Non c'è niente fra cui scegliere. |
| *Per lavorare su un altro archivio chiudi Facile e riaprilo, scegliendo l'archivio nella maschera di accesso.* | Hai scelto **Seleziona Archivio** con PostgreSQL. Non è cambiato niente: chiudi Facile, riaprilo e indica l'altro **Archivio** nella maschera di accesso. |
| *Cambio ditta non permesso!* | Facile è stato avviato su una ditta fissa (vedi sotto): per cambiarla si chiude e si riapre. |

Ogni ditta ha la sua versione degli archivi: anche nel cambio ditta Facile fa
lo stesso controllo dell'avvio, descritto
[qui sotto](#programma-e-archivi-di-versioni-diverse). Se non accetti
l'aggiornamento proposto, resti sulla ditta di prima.

Per cambiare **anno** si usa invece Menu ▸ Utility ▸
[Esercizi](../moduli/utility/esercizi-e-chiusure.md).

## Che cosa cambia da un utente all'altro

Facile non mostra a tutti lo stesso menu: quello che si vede dipende dai
permessi dell'[utente](../moduli/anagrafiche/utenti.md) con cui si è entrati.
Le voci non concesse **non compaiono affatto** — non sono spente, non ci sono —
e i menu che restano vuoti spariscono insieme alle loro voci.

Chi non è amministratore, in più:

- non vede **Utenti**, **Nuovo Esercizio** e le voci di Facile Cloud;
- non può **personalizzare le barre degli strumenti**.

Le barre degli strumenti sono **per utente**: ognuno se le dispone come vuole e
le ritrova al prossimo accesso, senza disturbare i colleghi.

## Programma e archivi di versioni diverse

Gli archivi ricordano con quale versione di Facile sono stati aggiornati
l'ultima volta, e il programma confronta quella versione con la propria a ogni
avvio e ogni volta che apre altri archivi: cambio ditta,
[cambio anno e Seleziona Archivio](../moduli/utility/esercizi-e-chiusure.md).
Ogni ditta e — sugli archivi non SQL — ogni anno passato hanno la loro
versione. La versione si legge nella forma **2026 B09.01**: l'anno, il numero
dopo la **B** e, dopo il punto, la **build**.

Per lavorare insieme sugli stessi archivi contano **l'anno e il numero dopo la
B**. La build no: in rete possono convivere computer con build diverse della
stessa versione — una 2026 B09.01 e una 2026 B09.03, per esempio — senza che
nessuno sia costretto ad aggiornare: ai computer rimasti indietro Facile
propone la build del server, e si può rimandare. Quando invece cambiano l'anno o il numero dopo la B,
gli archivi vanno adeguati e tutti i computer devono passare alla versione
nuova.

| Situazione | Che cosa succede |
|---|---|
| Stesso anno e stesso numero dopo la B | Si entra senza domande, qualunque sia la build. |
| Il programma è più nuovo degli archivi | Gli archivi si aggiornano all'avvio. Con gli archivi SQL l'aggiornamento parte da solo, con una finestra di avanzamento; con gli altri archivi Facile chiede prima conferma, perché durante l'aggiornamento **nessun altro computer** deve avere il programma aperto. |
| Gli archivi sono più nuovi del programma | Facile propone di installare l'[aggiornamento](aggiornamenti.md), nella stessa versione del server. Senza installarlo si entra solo con la password di servizio dell'[assistenza R.S.A.](../moduli/utility/assistenza.md), che non è una password impostabile dal programma. |

!!! warning "Con gli archivi SQL l'aggiornamento non aspetta all'infinito"

    Se un altro computer sta usando una tabella che l'aggiornamento deve
    modificare, Facile aspetta qualche secondo e poi si ferma, senza
    segnare gli archivi come aggiornati. Basta chiudere il programma sugli
    altri computer e riaprirlo: l'aggiornamento riprende da dove si era
    fermato, senza rifare il lavoro già fatto.

### Se altri computer restano collegati

Con gli archivi **non SQL**, quando rispondi **Sì** alla domanda *Vuoi
Aggiornare gli Archivi?* l'aggiornamento non si ferma se qualcuno è ancora
collegato, se arriva una richiesta da Facile Next o se parte un lavoro
automatico. Facile aspetta qualche secondo che la tabella si liberi; se non si
libera, la **blocca** per il tempo che serve ad aggiornarla e poi la restituisce.

Nel frattempo chi sta usando quella tabella può ricevere un errore, e **quello
che stava salvando può andare perso**. Per questo conviene comunque far uscire
tutti prima. I messaggi che vede chi è collegato sono spiegati in
[Avvisi ed errori](finestra-errori.md#se-un-altro-computer-sta-aggiornando-gli-archivi).

Se una tabella non si può bloccare, viene saltata: un messaggio finale dice
quale, e il programma la riprende da sé al prossimo avvio. Questi nuovi
tentativi, che partono senza chiedere niente, **non bloccano nessuno**.

Se due computer aggiornano gli stessi archivi insieme, il secondo aspetta che il
primo abbia finito con la tabella e poi prosegue. Se dopo due minuti la tabella è
ancora bloccata, il programma si chiude con il messaggio *Un altro computer sta
aggiornando gli archivi*: basta riavviarlo quando l'altro ha finito.

## Avviare Facile in un modo particolare

Chi installa può creare collegamenti che avviano Facile già indirizzato, senza
domande. Si aggiungono al collegamento uno o più di questi parametri:

| Parametro | Effetto |
|---|---|
| `/ditta<numero>` | Apre direttamente quella ditta e vieta il cambio ditta. Esempio: `/ditta3`. |
| `/server<nome>` `/host<nome>` `/arc<nome>` | Server, computer e archivio, senza chiederli. Con PostgreSQL `/server` non serve. |
| `/usr<nome>` `/pwd<password>` | Nome utente e password. |
| `/db<tipo>` | Il database: `/dbFAIRCOM` o `/dbPOSTGRESQL`. Vale al posto della scelta ricordata dal login, che non cambia. Serve ai collegamenti e ai lavori pianificati che girano con un altro utente di Windows; nei file dei comandi lo stesso si scrive `database=` nella sezione `[COMMAND]`. Un valore diverso da questi non vale: nel registro del lavoro pianificato compare la riga *Tipo di database non riconosciuto* e si usa la scelta ricordata. Senza nessuna indicazione il lavoro cerca PostgreSQL sul server, come il login, e lo scrive nel suo registro. |
| `/ini<percorso>` | Usa un file di impostazioni diverso da quello predefinito. |
| `/x<n>` `/y<n>` `/w<n>` `/h<n>` | Posizione e dimensioni della finestra all'apertura. |

!!! danger "La password nel collegamento è in chiaro"

    `/pwd` scrive la password **leggibile** nelle proprietà del collegamento:
    chiunque si sieda a quel computer può vederla con un clic destro. Si usa
    solo su postazioni dedicate e fisicamente sicure — una cassa, un terminale
    di magazzino — mai su un computer condiviso.

Esistono altri parametri, riservati a lavorazioni specifiche e a singole
installazioni: li imposta l'assistenza e non vanno aggiunti a mano.

## Su Terminal Server

Quando Facile gira in sessione remota (Terminal Server, desktop remoto) le
impostazioni e le cartelle di lavoro sono **per utente Windows**, non per
computer: ciascuno ha le sue e non le vede quelle degli altri. Non c'è niente
da impostare, succede da sé.

## Controlli e messaggi

I numeri di versione nei messaggi sono d'esempio: a video compaiono quelli
degli archivi e del programma in uso.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nell'archivio non c'è nessuna ditta.<br><br>Controlla il nome dell'archivio nella maschera di accesso o contatta l'assistenza.* | L'archivio indicato esiste ma è vuoto: di solito il nome in **Archivio** è sbagliato. | Riapri Facile e correggi **Archivio**. Se il nome è giusto, chiama l'assistenza. |
| *Impossibile collegarsi al Server !<br><br>Password non Valida.<br><br>Se la password è stata cambiata da Facile Next, il server ha ancora quella precedente:<br>un amministratore deve aprire l'utente da Archivi > Utenti > Modifica e salvarlo.* | Archivi FairCom c-tree: il server non accetta la password. O è scritta male, o è stata cambiata da Facile Next: il cambio dal web non arriva al server FairCom, e l'utente entra dal web ma non da Facile. | Controlla la password, maiuscole e minuscole comprese. Se è quella che usi in Facile Next, chiedi a un amministratore di aprire il tuo utente dalla scheda [Utenti](../moduli/anagrafiche/utenti.md) e di salvarlo, anche senza cambiare nulla: da quel momento vale la stessa password. |
| *Attenzione !<br>Gli archivi sono contrassegnati dalla Versione 2026 B10.00<br>Il software in uso e' la Versione 2026 B09.01<br>E' necessario aggiornare il programma.<br>Vuoi installare l'aggiornamento?* | Gli archivi sono stati aggiornati da una versione più recente, con un anno o un numero dopo la B più alto. | **Sì** scarica e installa la versione del server (vedi [Aggiornamenti](aggiornamenti.md)); sui computer con la vecchia installazione dice di farlo a mano. **No** apre la finestra **Service Password**, con la password dell'assistenza R.S.A.: senza, all'avvio e in **Seleziona Archivio** il programma si chiude, nel cambio ditta o d'anno resti dove eri. |
| *Attenzione !<br>Gli archivi sono contrassegnati dalla Versione 2026 B09.01<br>Il software in uso e' la Versione 2026 B10.00<br>Prima di Continuare con l'esecuzione assicurarsi che nessun altro utente abbia il software avviato.<br>Collegati in questo momento:<br> - ADMIN su MARIO (376 file aperti)<br>Se continui, le tabelle che hanno aperte verranno bloccate per il tempo dell'aggiornamento: chi sta lavorando può ricevere errori e perdere quello che sta salvando.<br>Vuoi Aggiornare gli Archivi?* | Il programma è più nuovo degli archivi, che non sono SQL. L'elenco dei collegati, con l'avviso che lo segue, compare solo se altri computer stanno usando **questo** archivio: chi lavora su un altro archivio dello stesso server non viene elencato. | Fai chiudere il programma sugli altri computer, poi rispondi **Sì**. Se qualcuno resta collegato l'aggiornamento va avanti lo stesso: vedi [Se altri computer restano collegati](#se-altri-computer-restano-collegati). **No** non tocca niente: all'avvio e in **Seleziona Archivio** chiude il programma, nel cambio ditta o d'anno resti dove eri. |
| *Aggiornamento degli archivi non completato: una tabella e' in uso su un altro computer.<br>Chiudere il programma sugli altri computer e riavviarlo: l'aggiornamento riprende da dove si e' fermato.* | Con gli archivi SQL l'aggiornamento non ha potuto modificare una tabella aperta su un altro computer. Il programma si chiude e gli archivi restano da aggiornare. | Chiudi Facile sugli altri computer e riavvialo. |
| *La tabella e' stata aggiornata da una versione piu' recente del programma (record da 900 byte, questo programma ne gestisce 850).<br>La tabella non e' stata toccata. E' necessario aggiornare il programma.* | Il messaggio si apre con il percorso della tabella. Una tabella ha una struttura più recente di quella che il programma conosce: di solito si è entrati con la password di servizio su archivi più nuovi. | Installa l'aggiornamento del programma. La tabella non viene modificata. |
| *Il campo "ute_crm_prom_freq" è stato aggiunto in questa versione del programma, ma il database non è ancora aggiornato.<br>Chiudi il programma e accedi di nuovo spuntando «Crea/Aggiorna Database».* | Archivi PostgreSQL: il programma usa un campo nuovo che il database non ha ancora, perché dopo l'installazione nessuno ha fatto l'accesso con **Crea/Aggiorna Database**. Il nome del campo è d'esempio. Può comparire all'accesso o in una maschera; dopo **OK**, all'accesso, il programma si chiude. | Rientra spuntando **Crea/Aggiorna Database** (si apre con **Cambia**): il database si aggiorna e il programma parte. |
