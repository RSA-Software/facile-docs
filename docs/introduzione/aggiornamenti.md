---
title: Aggiornamenti
description: "Come si aggiorna Facile: che cosa succede sul server e sugli altri computer, il comando Controlla aggiornamenti e il significato dei messaggi."
---

# Aggiornamenti

Facile si aggiorna da solo: scarica la versione nuova, avvisa quando è il
momento e, con un **Sì**, si chiude, si aggiorna e si riapre. Non servono i
diritti di amministratore di Windows.

Vale per i computer installati con il programma di installazione della
2027 B01.00 o di una versione successiva: il primo passaggio si fa a mano, una
volta sola per ogni computer.

---

## Sul server

Il server è il computer su cui, durante l'installazione, è stato scelto
**Server**.

1. A ogni avvio Facile guarda sul sito di R.S.A. se è uscita una versione
   nuova. Lo fa mentre lavori, senza farti aspettare.
2. Se c'è, e il **contratto di manutenzione** è attivo, la scarica. Senza
   contratto non scarica niente e non compare nessun messaggio.
3. Di norma una versione nuova resta **in prova per 15 giorni**: in questo
   periodo Facile non la scarica e non la propone da solo. Poi la proposta
   compare entro altri 15 giorni, e ogni installazione ha il suo giorno: così un
   eventuale difetto si scopre prima di arrivare a tutti. Alcune versioni
   saltano la prova, e le correzioni urgenti non aspettano affatto.
4. Fra le versioni che hanno finito la prova viene proposta sempre
   **l'ultima**, anche se nel frattempo ne sono uscite più di una.

Se una novità ti serve prima, usa
[Controlla aggiornamenti](#controllare-subito): dà subito l'ultima versione
uscita, anche se è ancora in prova.

Rispondendo **No** continui a lavorare, e la domanda torna all'avvio
successivo.

!!! warning "Prima di rispondere Sì"

    Fai uscire gli altri utenti da Facile e fai una copia degli archivi. Dopo
    un aggiornamento che cambia gli archivi non si torna alla versione di
    prima.

## Sugli altri computer

I client seguono il server: quando il server è stato aggiornato, all'avvio
Facile propone la **stessa versione del server**, non una più recente. La
scarica dal sito, quindi serve il collegamento a internet.

- Se è cambiata solo la build (il numero dopo il punto) puoi rispondere **No**
  e continuare a lavorare: la domanda torna all'avvio successivo.
- Se sono cambiati l'anno o il numero dopo la **B**, per entrare bisogna
  aggiornare. Il motivo è spiegato in
  [Programma e archivi di versioni diverse](primo-accesso.md#programma-e-archivi-di-versioni-diverse).

## Che cosa succede durante l'aggiornamento

1. Facile si chiude e compare la finestra **Aggiornamento di Facile**.
2. L'installazione dura qualche minuto. Non spegnere il computer.
3. Alla fine il programma si riapre da solo.

Se su quel computer Facile è ancora aperto, per esempio in un'altra sessione di
Windows, la finestra dice da chi: fallo chiudere e premi **Riprova**.

## Installare a mano

La prima schermata dice se Facile viene installato da capo o aggiornato e, in
questo caso, da quale versione a quale. Se aggiorni, le impostazioni del
computer restano come sono: prima di continuare fai una copia degli archivi e
fai uscire gli altri utenti.

Alla prima installazione il programma chiede la cartella, se il computer è il
**server**, cioè quello con il database, o una **postazione di lavoro**,
l'edizione e il database.

Dopo **Installa** controlla che cosa è in uso su quel computer:

1. Se Facile o un altro programma che ne usa i file è aperto, anche da un altro
   utente di Windows, una finestra dice quale e, se si può sapere, da chi.
   Chiudilo: l'installazione riprende da sola.
2. I servizi di Facile accesi vengono fermati: il servizio web, usato da
   FacileNext e dalle app, e quello di sincronizzazione. Una finestra mostra da
   quanto si aspetta.
3. Alla fine i servizi fermati ripartono da soli. Se annulli, ripartono quando
   chiudi l'ultima finestra.

Durante l'installazione una riga dice il passo in corso; sotto la barra c'è il
componente che si sta scaricando o installando, o il file che si sta copiando.
Con alcuni componenti, come SAP Crystal Reports che serve alle stampe, la barra
può restare ferma qualche minuto.

L'ultima schermata riporta la versione installata. Con la casella **Apri
Facile** spuntata, **Fine** apre subito il programma.

Se hai chiuso tutto, di solito non serve riavviare il computer.

!!! note "Sul server"

    Finché dura l'installazione FacileNext e le app non funzionano: scegli un
    momento in cui non le usa nessuno.

## Controllare subito

**Menu ▸ ? ▸ Controlla aggiornamenti…** fa il controllo quando vuoi tu, senza
aspettare il giorno della proposta né la fine della prova: sul server dà sempre
l'ultima versione uscita. Se la versione nuova non è ancora sul
computer comincia a scaricarla: ripeti il comando dopo qualche minuto per
installarla.

La voce è spenta sui computer non ancora passati alla nuova installazione.

## Sospendere gli aggiornamenti

Se per un periodo non vuoi cambiare versione, per esempio durante l'inventario
o l'alta stagione, **Menu ▸ ? ▸ Sospendi aggiornamenti…** ferma scaricamenti e
proposte. La voce è attiva solo sul server e solo per un utente
amministratore (in Hotel, per l'utente **ADMIN**).

1. Scegli per quanto tempo: **1**, **3** o **6 mesi**. Sotto ogni voce c'è
   l'ultimo giorno di sospensione.
2. Premi **F2 - Scegli**.

Passato quel giorno gli aggiornamenti riprendono da soli. Per riprenderli prima
usa lo stesso comando e scegli **Riprendi gli aggiornamenti**, oppure rispondi
**Sì** a **Controlla aggiornamenti**. Per cambiare la data ripeti il comando:
vale l'ultima scelta.

Durante la sospensione:

- le **correzioni urgenti** vengono proposte lo stesso, e puoi rispondere **No**;
- i client restano alla versione del server: se uno è rimasto indietro si
  aggiorna comunque, altrimenti potrebbe non riuscire a entrare;
- la sospensione vale per tutti gli utenti e, dove c'è, anche per Hotel.

## Controlli e messaggi

I numeri di versione nei messaggi sono d'esempio.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *È disponibile l'aggiornamento 2027 B01.01.<br>Prima di installarlo fare uscire gli altri utenti da Facile e fare una copia degli archivi.<br>Installarlo ora?* | Sul server c'è una versione nuova già scaricata. | **Sì** chiude Facile e lo aggiorna. **No** rimanda all'avvio successivo. |
| *Sul server c'è la versione 2027 B01.01.<br>Installarla ora?<br>Con No verrà chiesto di nuovo al prossimo avvio.* | Il server è stato aggiornato e questo computer no. | **Sì** aggiorna questo computer. **No** ti fa lavorare con la versione attuale. |
| *La versione 2027 B01.01 installata su questo PC è l'ultima disponibile.* | Risposta di **Controlla aggiornamenti** sul server: non c'è niente di nuovo. | Niente. |
| *Questa postazione è aggiornata: ha la versione 2027 B01.01, come il server.* | Risposta di **Controlla aggiornamenti** su un client. Senza le parole *come il server* quando sul server non risulta una versione più nuova. | Niente. |
| *Gli aggiornamenti sono sospesi fino al 22/03/2027, poi riprendono da soli.<br>Le correzioni urgenti vengono proposte lo stesso.* | Conferma di **Sospendi aggiornamenti**. | Niente. |
| *Gli aggiornamenti sono sospesi fino al 22/03/2027.<br>Riprenderli ora?* | **Controlla aggiornamenti** durante la sospensione, per un amministratore. | **Sì** li riprende e fa subito il controllo. **No** li lascia sospesi. |
| *Gli aggiornamenti sono sospesi fino al 22/03/2027.<br>Può riprenderli un amministratore.* | **Controlla aggiornamenti** durante la sospensione, per un utente che non è amministratore. | Se serve la versione nuova, chiedi a un amministratore. |
| *Gli aggiornamenti sono di nuovo attivi.* | È stato scelto **Riprendi gli aggiornamenti**. | Niente: al prossimo avvio Facile guarda se c'è una versione nuova. |
| *È disponibile la correzione urgente 2027 B01.01.<br>Gli aggiornamenti sono sospesi fino al 22/03/2027, ma questa correzione è importante.<br>Prima di installarla fare uscire gli altri utenti da Facile e fare una copia degli archivi.<br>Installarla ora?* | Durante la sospensione R.S.A. ha pubblicato una correzione urgente. | **Sì** la installa; la sospensione continua. **No** rimanda all'avvio successivo. |
| *Non è possibile sospendere gli aggiornamenti: il file C:\Facile\cfg\aggiornamenti-sospesi.txt non si può scrivere.* | L'utente di Windows non può scrivere nella cartella di Facile. Lo stesso, con *riprendere* e *cancellare*, quando si riprendono. | Fallo fare a un utente di Windows che può scrivere in quella cartella, o chiama l'assistenza. |
| *Lo scaricamento dell'aggiornamento 2027 B01.01 è iniziato.<br>Per installarlo ripetere il comando fra qualche minuto.* | La versione nuova non era ancora sul computer. | Continua a lavorare e ripeti il comando più tardi. |
| *È uscita la versione 2027 B01.01.<br>L'aggiornamento è disponibile solo con il contratto di manutenzione attivo.* | Il contratto di manutenzione è scaduto, o il programma è in versione demo. | Rivolgiti a R.S.A. per il contratto. |
| *Il server delle licenze non risponde.<br>Controllare il collegamento a internet e riprovare.* | Non è stato possibile verificare il contratto di manutenzione. | Controlla la connessione e ripeti il comando. |
| *Il sito degli aggiornamenti non risponde.<br>Controllare il collegamento a internet e riprovare.* | Il computer non raggiunge il sito. | Controlla la connessione; se il resto di internet funziona, chiedi a chi gestisce la rete se il sito è bloccato. |
| *La versione 2027 B01.01 del server non è più disponibile sul sito.<br>Aggiornare prima il server.* | Il server ha una versione troppo vecchia per essere ancora sul sito. | Aggiorna il server, poi questo computer. |
| *Su questo PC gli aggiornamenti automatici non sono attivi.<br>Installare a mano l'aggiornamento alla versione 2027 B02 o successiva.* | Gli archivi sono più nuovi del programma, che è stato installato con il vecchio programma di installazione. | Installa a mano la versione nuova: dalla volta dopo si aggiorna da solo. |
| *L'aggiornamento non può partire.<br>Riprovare o chiamare l'assistenza.* | Windows non ha avviato il programma di aggiornamento. | Riprova; se si ripete, chiama l'assistenza. |
| *Facile è ancora aperto da: MARIO.<br>Chiuderlo e riprovare.* | Su questo computer il programma è aperto in un'altra finestra o in un'altra sessione. | Fallo chiudere e premi **Riprova**; **Annulla** riapre Facile senza aggiornarlo. Se al posto del nome c'è *le operazioni automatiche*, è in corso uno scambio dati pianificato: aspetta qualche minuto. |
| *La versione 2027 B01.01 è stata ritirata.<br>Se il problema si ripete, chiamare l'assistenza.* | R.S.A. ha tolto quella versione dopo che era stata scaricata. | **Riapri Facile**: verrà proposta la versione successiva. |
| *Facile è aggiornato alla 2027 B01.01.<br>Prima di usarlo riavviare il PC: alcuni file si sostituiscono al riavvio.* | Durante l'aggiornamento un altro programma teneva occupati dei file di Facile. | Riavvia il computer appena puoi, poi apri Facile. |
| *Facile è aggiornato alla 2027 B01.01.<br>Il servizio web di Facile invece non è stato aggiornato: lo scaricamento non è riuscito. FacileNext e le app usano ancora la versione di prima: chiamare l'assistenza.* | Il servizio usato da FacileNext e dalle app è rimasto alla versione di prima. | Non usare FacileNext e le app finché l'assistenza non ha installato il pacchetto del servizio web. Rilanciare il programma di installazione di Facile non basta. |
| *Per continuare, chiudi:<br>• Facile, aperto da MARIO<br>L'installazione riprende da sola appena sono chiusi.<br>Con «Continua comunque» alla fine potrebbe servire il riavvio del PC.* | Installazione a mano: su quel computer ci sono programmi che usano i file da sostituire. | Chiudili, senza premere niente. **Continua comunque** installa lo stesso; **Annulla** rinuncia e lascia la versione di prima. |
| *Sto fermando il servizio web di Facile...<br>Sta finendo i lavori in corso: può servire qualche minuto.* | Installazione a mano: il servizio chiude i lavori in corso prima di fermarsi. | Aspetta. Dopo un minuto compare **Annulla**, che rinuncia all'installazione; il servizio riparte da solo. |
| *L'installazione è finita, ma questi servizi non sono ripartiti:<br>FacileServiceManager<br>Correggi il problema (per esempio la configurazione in cfg\config.json) e avviali da Servizi di Windows.* | Un servizio che era acceso non è ripartito. | Chiama l'assistenza: fino ad allora non funziona ciò che usa quel servizio. |
| *L'aggiornamento non è ancora finito.* | Sono passati venti minuti. | **Continua ad aspettare**, oppure **Chiudi**: l'installazione prosegue lo stesso. |
| *L'aggiornamento si è interrotto.<br>Se il problema si ripete, chiamare l'assistenza.* | L'installazione si è fermata prima della fine. | **Riapri Facile** e riprova più tardi. |
