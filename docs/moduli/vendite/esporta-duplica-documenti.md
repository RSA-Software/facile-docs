---
title: Esportazione, duplicazione e ricezione dei documenti
description: Come si esporta un documento, se ne crea una copia e si ricevono i documenti dai palmari o dal server FTP.
modulo: Vendite
maschera_id: IDD_VEN_DUPLICA_DOC
---

# Esportazione, duplicazione e ricezione dei documenti

Tre gruppi di voci che si ripetono su quasi tutti i tipi di documento:
**Esporta** manda il documento fuori da Facile, **Duplica** ne fa una copia,
**Ricezione** porta dentro i documenti compilati altrove.

!!! info "In sintesi"

    - **Percorso:**
        - Menu ▸ Vendite ▸ *(un tipo di documento)* ▸ Esporta
        - Menu ▸ Vendite ▸ *(un tipo di documento)* ▸ Duplica
        - Menu ▸ Vendite ▸ Fatture ▸ Ricezione Fatture da Palmare *(oppure* dal Server FTP*)*
        - Menu ▸ Vendite ▸ Doc. di Trasporto ▸ Riezione D.D.T. da Palmare *(oppure* Ricezione D.D.T. dal Server FTP*)*
    - **Scorciatoia:** ++f2++ avvia, ++esc++ esce
    - **Permessi richiesti:** nessun profilo predefinito; le singole voci di menu si abilitano per ogni utente da [Archivi ▸ Utenti](../anagrafiche/utenti.md)

---

## A cosa serve

**Duplica** è la scorciatoia più usata: si riparte da un documento già fatto
invece di ricompilarlo. La copia è un documento nuovo, con numero proprio, che
si può poi correggere.

**Esporta** produce il file del documento per chi lo deve ricevere in forma
elettronica.

**Ricezione da Palmare** e **Ricezione dal Server FTP** portano in archivio i
documenti compilati fuori sede — dall'agente in giro o dal furgone — e li
rendono documenti di Facile a tutti gli effetti.

## Prerequisiti

Per la duplicazione serve solo il documento di partenza. Per la ricezione
occorre che i palmari o il server FTP siano configurati.

## La maschera

![Duplica documento](../../assets/img/vendite/esporta-duplica-documenti.png)

**Duplica** è una finestrella con il documento di partenza, quello di arrivo e
il deposito. **Esporta** è una finestrella con il documento da esportare e il
formato. Le **Ricezioni** non hanno una maschera propria: fanno una domanda e
poi lavorano da sole.

Il titolo della finestra dice sempre su quale documento si sta lavorando —
*Duplicazione Fatture*, *Esporta Ordine Cliente*, e così via.

## Campi

### Duplica

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Numero Riferimento** | ● | Anno, numero e registro del documento da copiare. | anno, numero, lettera |
| **Nuovo Numero** | ● | Anno, numero e registro da dare alla copia. **Lo scegli tu**: il programma non propone il primo libero. | anno, numero, lettera |
| **Deposito Nuovo Doc.** | | Il [deposito](../magazzino/depositi.md) su cui mettere la copia. Lasciato a zero si legge `DEPOSITO DOCUMENTO ORIGINALE` e la copia resta sul deposito di partenza. | codice |
| **Rimuovi Documento di Riferimento** | | **Cancella l'originale** dopo aver creato la copia, previa conferma. | attivo/non attivo |

I due campi **Registro** spariscono se la [ditta](../anagrafiche/ditte.md) è
impostata a registro unico.

### Esporta

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Registro** | ● | Il registro del documento. Arriva già impostato su quello della ditta per quel tipo di documento. | da `A` a `Z` |
| **Numero** | ● | Il numero del documento da esportare. | numero |
| **Formato** | ● | Il tracciato con cui scrivere il file. | vedi sotto |
| **Nazione** | | Sigla del paese del destinatario. Serve alla fattura elettronica. | sigla |
| **Cod. Fiscale** | | Codice fiscale o partita IVA del destinatario. | testo |
| **Destinatario** | | Il codice destinatario. Per la fattura verso la Pubblica Amministrazione dev'essere di **6 caratteri**. | testo |
| **PEC** | | L'indirizzo PEC del destinatario. | indirizzo |

Le voci dell'elenco **Formato** cambiano secondo il documento:

| Documento | Formati offerti |
|---|---|
| Fattura | `FACILE`, `EXCEL`, `XML-PA SDI`, `XML-PR SDI`, `CHEF EXPRESS DESADV` |
| Autofattura / integrazione | `FACILE`, `EXCEL`, `XML-PA SDI`, `XML-PR SDI` |
| Documento di trasporto | `FACILE`, `EXCEL`, `CHEF EXPRESS DESADV` |
| Bolla, buono, ordine cliente, ordine a fornitore, richiesta offerta, pro forma | `FACILE`, `EXCEL` |

Sulle fatture il formato arriva già scelto: `XML-PA SDI` se il cliente o la
destinazione portano un codice IPA, `XML-PR SDI` negli altri casi.

### Ricezione

Non ci sono campi. Il programma chiede *«Vuoi Collegarti al server FTP ?»*:

- rispondendo **Sì**, fa tutto da solo (vedi le note);
- rispondendo **No**, apre una finestra per scegliere a mano il file da
  caricare — un `.rsa` o uno `.zip` — partendo dalla cartella `in` dell'utente.
## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - OK** | ++f2++ | Crea la copia, oppure avvia l'esportazione o la ricezione. |
| **Esci** | ++esc++ | Chiude senza fare nulla. |
| Elenco di scelta | ++f10++ o ++space++ | Sul campo con il codice, apre l'elenco da cui scegliere. |

## Come si fa

### Rifare un documento simile a uno già emesso

1. Apri **Menu ▸ Vendite ▸ Fatture ▸ Duplica**.
2. In **Numero Riferimento** indica la fattura da copiare.
3. Scegli il **Registro** su cui creare la copia.
4. Premi **F2 - OK**, poi apri la copia dalla
   [gestione documenti](gestione-documenti.md) e correggila.

### Trasformare un documento in un altro tipo

Il tipo di arrivo **non si sceglie nella finestra**: lo decide la voce di menu
da cui si entra, e le voci che cambiano tipo sono due sole.

1. Per fare una fattura da una pro forma, apri
   **Menu ▸ Vendite ▸ Fatture Pro Forma ▸ Emissione Fattura da Pro Forma**.
2. Per fare un ordine da una richiesta di offerta, apri
   **Menu ▸ Ordini ▸ Richieste Offerta ▸ Genera Ordine a Fornitore**.

In tutti gli altri casi **Duplica** fa una copia dello **stesso tipo** del
documento di partenza.

### Ricevere i documenti degli agenti

1. Apri **Menu ▸ Vendite ▸ Fatture ▸ Ricezione Fatture dal Server FTP** —
   oppure **da Palmare** se il dispositivo è collegato al computer.
2. Alla domanda *«Vuoi Collegarti al server FTP ?»* rispondi **Sì**.
3. Aspetta: il programma passa in rassegna tutti gli agenti, uno per uno, e la
   finestra di avanzamento dice a chi è arrivato.
4. Controlla i documenti arrivati dalla
   [gestione documenti](gestione-documenti.md) prima di stamparli.

### Caricare a mano un file che l'agente ha mandato per posta

1. Apri la stessa voce **Ricezione ... dal Server FTP**.
2. Alla domanda sul collegamento rispondi **No**.
3. Scegli il file `.rsa` o `.zip` che ti è arrivato.

### Quando un documento non entra

Ogni documento entra **tutto o niente**: se una riga non si può salvare, del
documento non resta traccia in archivio, e gli altri dello stesso file entrano
lo stesso. Il file che ha avuto errori non va perso: il programma lo sposta
nella cartella `in\errori`, con la data e l'ora davanti al nome. Se lo avevi
scelto a mano da un'altra cartella, resta dov'è.

1. Leggi nel riepilogo quale documento non è entrato e perché. Il dettaglio
   completo è nel file indicato all'ultima riga.
2. Correggi la causa, per esempio inserendo l'articolo che manca.
3. Apri **Ricezione ... dal Server FTP**, rispondi **No** e scegli il file da
   `in\errori`: i documenti già entrati vengono scartati, entra solo quello
   che mancava.
4. Quando il file entra senza errori il programma lo cancella. Se invece non ti
   serve più, toglilo tu da `in\errori`: finché c'è, il riepilogo lo ricorda.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il documento non è ancora stato emesso !<br>Confermi L' esportazione ?* | Si sta esportando un documento ancora in stato *salvato*. | **Sì** esporta lo stesso. Conviene però emetterlo prima: quello che esce non è ancora definitivo. |
| *Il documento risulta annullato!<br>Confermi L' esportazione ?* | Si sta esportando un documento annullato. | **Sì** esporta lo stesso, ma quasi sempre non è quello che si vuole. |
| *Funzione Esportazione Documento non impostata!* | Per questa installazione non è configurato alcun formato di esportazione. | Chiedi all'assistenza quale tracciato attivare. |
| *Impossibile esportare il documento … del ….<br><br>Non è presente in archivio ….<br><br>Cosa fare: …* | Un codice usato dal documento non esiste più nella sua tabella. Il messaggio dice quale: cliente, destinatario, fornitore, pagamento, banca, codice IVA, unità di misura, vettore, causale di trasporto, aspetto merci o aggancio. Per le righe riporta anche il numero della riga e l'articolo. Lo stesso messaggio esce se non esiste il documento indicato. | Segui l'indicazione in fondo al messaggio. Di solito: reinserisci il codice indicato nella sua tabella, oppure correggilo sul documento, e ripeti l'esportazione. Se manca **la ditta** di un anno passato, esci da Facile, rientra e riapri quell'anno con [Scegli Esercizio](../utility/esercizi-e-chiusure.md); se il messaggio resta, chiama l'assistenza. |
| *Il documento richiesto non esiste in archivio!* | Il **Numero Riferimento** non corrisponde a nessun documento. | Controlla anno, numero e registro. |
| *Il documento indicato è già presente in archivio!* | Il **Nuovo Numero** è già di un altro documento. | Scegli un numero libero. |
| *Duplicazione Documento Conclusa regolarmente!* | La copia è stata creata. | Nessuna azione. |
| *Confermi la rimozione del documento di riferimento ?* | Era attiva **Rimuovi Documento di Riferimento**. | **Sì** cancella l'originale. La risposta preimpostata è **No**. |
| *Emissione Fattura da Pro Forma Conclusa regolarmente!* | La fattura è stata generata dalla pro forma. | Nessuna azione. |
| *La stampa della Fattura comporterà una doppia<br>movimentazione degli articoli e un raddoppio delle scadenze.<br><br>Assicurarsi di annullare la Fattura Pro Forma!* | La ditta è impostata perché anche le pro forma movimentino il magazzino. | **Annulla la pro forma** prima di stampare la fattura, altrimenti merce e scadenze risultano il doppio. |
| *Ordine a Fornitore generato regolarmente!* | L'ordine è stato generato dalla richiesta di offerta. | Nessuna azione. |
| *Livello Importazioni non Valido!* | Il livello di importazione configurato per la ditta è fuori dai valori previsti. | Chiedi all'assistenza di sistemarlo: senza, la ricezione non parte. |
| *Ricezione … terminata.<br><br>Ricevuti: …   Scartati: …   Con errori: …* seguito dall'elenco e da *Dettaglio in …* | La ricezione è finita. L'elenco riporta prima gli errori, poi gli avvisi e i documenti scartati, fino a dieci righe; oltre, *... e altri …*. L'ultima riga dice dov'è il file con il dettaglio completo. | Se **Con errori** è zero non c'è altro da fare. Altrimenti segui [Quando un documento non entra](#quando-un-documento-non-entra). |
| *File da controllare in in\errori: …* | Nella cartella `in\errori` ci sono file non entrati del tutto, di questa ricezione o di una precedente. | Segui [Quando un documento non entra](#quando-un-documento-non-entra). |
| *…: articolo … non trovato* | Una riga del documento usa un articolo che non c'è in archivio. Il documento non è entrato. | Inserisci l'articolo, poi ripeti la ricezione del file. |
| *…: l'anno del documento non è quello della ditta aperta (…)* | Il documento è di un altro esercizio e non è entrato. | Apri l'esercizio giusto con [Scegli Esercizio](../utility/esercizi-e-chiusure.md) e ripeti la ricezione del file. |
| *File …: File di Interscambio non Valido!* | Il file non è stato preparato da Facile, o non contiene documenti. | Controlla di aver preso il file giusto. |
| *File …: Versione File di Interscambio non Valido!* | Il file viene da una versione di Facile non compatibile. | Allinea le versioni e fai rifare il file. |
| *File …: File incompleto o danneggiato*, *File …: Formato record sconosciuto: …* oppure *File …: Righe o testate dei documenti fuori posto* | Il file è arrivato a metà o è rovinato. Non ne è entrato niente. | Fattelo rimandare. |
| *File …: rimasto da una ricezione precedente* | Nella cartella `in` c'era ancora il file di una ricezione interrotta. Prima di scaricare quelli nuovi il programma lo ha spostato in `in\errori`. | Segui [Quando un documento non entra](#quando-un-documento-non-entra): i documenti già entrati vengono scartati. |
| *Impossibile spostare in in\errori il file …* | Il file è aperto in un altro programma, oppure manca il permesso di scrivere nella cartella. Il giro degli agenti si ferma, per non coprire quel file con il successivo. | Chiudi il programma che usa il file, spostalo a mano in `in\errori` e ripeti la ricezione. |
| *File …: impossibile estrarre il file zip* | Il file `.zip` è rovinato. | Fattelo rimandare. |
| *Scrittura non riuscita in …* | Una scheda arrivata insieme ai documenti (cliente, articolo, pagamento e così via) non si è potuta salvare. I documenti che non ne dipendono entrano lo stesso. | Apri il file indicato in *Dettaglio in* per il motivo, sistema la scheda a mano e ripeti la ricezione del file. |
| *…: il documento resta salvato, la ditta blocca l'emissione dei documenti* | Il documento è entrato, ma non è stato emesso perché la ditta ha l'emissione bloccata. | Emettilo dalla [gestione documenti](../vendite/gestione-documenti.md) quando l'emissione è di nuovo possibile. |
| *…: documento già presente, scartato* | In archivio c'è già un documento con lo stesso anno, tipo, numero e registro. Quello in archivio non viene toccato. | Nessuna azione: di solito è un file ricevuto due volte. |
| *…: Ricezione interrotta: archivio occupato o collegamento caduto* | Un altro computer teneva occupato il documento per più di un minuto, oppure si è perso il collegamento con il database. Il documento non è entrato. | Chiudi il documento sugli altri computer, prendi il file da `in\errori` e ripeti la ricezione a mano. |
| *Ricezione interrotta dall'operatore* | Hai annullato dalla finestra di avanzamento. I documenti già entrati restano. | Per completare, ripeti la ricezione del file da `in\errori`: i documenti già entrati vengono scartati. |
| *Impossibile Caricare RAPI.DLL !<br><br>Controllare presenza installazione ActiveSync.* | La ricezione **da palmare** non trova ActiveSync sul computer. | Installa ActiveSync, o usa la ricezione dal server FTP. |
| *Cliente …: il cliente precedente … non esiste, il collegamento non è stato fatto.* | **Ricezione**: il file porta un cliente, il primo codice, che indica come **Cliente Precedente** il secondo codice, che non c'è né in archivio né nello stesso file. Il cliente e i documenti vengono ricevuti lo stesso: se il cliente è nuovo resta senza precedente, se c'era già tiene quello che aveva. | Quando arriva un file con tutti e due i clienti il collegamento si fa da solo; altrimenti impostalo a mano in **Cliente Precedente**, nella scheda *Totali* dell'[anagrafica del cliente](../anagrafiche/anagrafica-clienti.md#collegare-un-cliente-che-ha-cambiato-partita-iva). |
| *Cliente …: il cliente precedente … è già collegato a questo cliente, il collegamento non è stato fatto.* | Come sopra, ma il precedente esiste e, risalendo i suoi collegamenti, porta al cliente ricevuto: il collegamento chiuderebbe un giro. Il cliente e i documenti vengono ricevuti, il cliente con il precedente che aveva (nessuno, se è nuovo). | Controlla i collegamenti dei due clienti nella scheda *Totali* dell'[anagrafica dei clienti](../anagrafiche/anagrafica-clienti.md#collegare-un-cliente-che-ha-cambiato-partita-iva) e correggi quello sbagliato. |
| *(nessun messaggio, solo un segnale acustico)* | Manca il **Numero Riferimento**, il **Nuovo Numero** o uno dei due anni. | Compila il campo su cui si è posizionato il cursore. |

## Note

!!! note "La copia è un documento nuovo"

    **Duplica** non modifica l'originale: crea un documento con il numero e il
    registro che gli hai indicato. È il modo più rapido per emettere un
    documento simile a uno già fatto.

    Si può copiare anche **da un anno all'altro**: i due campi dell'anno sono
    indipendenti e arrivano tutti e due sull'anno di lavoro.

!!! warning "«Rimuovi Documento di Riferimento» cancella l'originale"

    Non lo archivia e non lo annulla: **lo elimina**. Il programma chiede
    conferma, e la risposta preimpostata è **No**.

    Serve quando si rifà un documento sbagliato, non quando se ne vuole uno
    simile: in quel caso la casella va lasciata spenta.

!!! note "Dove finisce il file dell'esportazione"

    **Esporta** scrive nella cartella `out` del programma, creandola se non
    c'è. Il **formato** dipende da come è configurata l'installazione: il
    tracciato documenti di Facile, un foglio Excel, un file XML, o uno dei
    tracciati concordati con il destinatario. Se non ne è stato impostato
    nessuno, il programma lo dice.

    Per i tracciati delle centrali e dei grandi fornitori la strada è un'altra:
    [Trasferimenti ▸ Esportazione per tracciato](../trasferimenti/esportazione-documenti.md).

!!! note "La duplicazione copia tutto il documento"

    Non solo la testata: **Duplica** ricopia anche **tutte le righe del corpo**
    nell'ordine in cui stanno, e le integrazioni collegate al documento. Quello
    che cambia è il numero, il registro e la data; il resto arriva identico e si
    corregge dopo.

!!! note "La copia scarica sempre il magazzino"

    Alcune righe non scaricano il magazzino perché lo ha già fatto un altro
    documento: per esempio le righe di una fattura nata da un DDT, o da uno
    scontrino. La copia quell'altro documento non ce l'ha, quindi le sue righe
    **scaricano il magazzino** come quelle battute a mano. Fa eccezione la
    **fattura da pro forma**, che non è una copia ma prende il posto della pro
    forma: le sue righe si comportano come quelle della pro forma.

!!! note "«Riezione D.D.T. da Palmare» è scritto così davvero"

    Il refuso è nella voce di menu del programma, in tutte le versioni: si legge
    *Riezione* invece di *Ricezione*. Non è un errore di questo manuale.

!!! info "Come funziona la ricezione dal server FTP"

    I parametri del collegamento stanno nella scheda della
    [ditta](../anagrafiche/ditte.md): indirizzo del server, utente, password,
    modo passivo e registrazione del log. Se il collegamento non è abilitato, la
    voce di menu non chiede niente e passa diritta alla scelta del file a mano.

    Quando invece è abilitato, il programma scorre **tutti gli
    [agenti](../anagrafiche/anagrafica-agenti.md) in archivio** e per ciascuno:

    1. si collega al server;
    2. entra nella cartella dell'agente, che porta il suo codice — `age00007`
       per l'agente 7 — e la crea se non c'è;
    3. scarica il file dei documenti della ditta, `dof00001.rsa` per la ditta 1,
       o in mancanza il corrispondente `.zip`;
    4. **cancella il file dal server** e lo carica in archivio.

    Il riepilogo è uno solo, alla fine, per tutti gli agenti. Se l'archivio è
    occupato o cade il collegamento, il giro si ferma e i file degli agenti
    che mancano restano sul server.

    L'agente che sulla sua scheda ha spuntato **Escludi da ricezione ordini**
    viene saltato.

    Il file scaricato passa dalla cartella `in` dell'installazione e viene
    cancellato quando è entrato senza errori; altrimenti finisce in
    `in\errori` (vedi [Quando un documento non entra](#quando-un-documento-non-entra)).

!!! info "Come funziona la ricezione da palmare"

    Il palmare dev'essere un dispositivo **Windows Mobile** collegato al
    computer con **ActiveSync**: il programma usa quel collegamento per prendere
    il file `dof00001.rsa` — il numero è quello della ditta — dalla memoria del
    palmare e portarlo nella cartella `in`, poi lo carica.

    Se ActiveSync non è installato arriva il messaggio su `RAPI.DLL` e non
    succede altro. È una strada legata a dispositivi ormai vecchi: sui palmari
    di oggi si usa il server FTP.

## Vedi anche

- [Gestione documenti](gestione-documenti.md)
- [Documento di vendita](documento-di-vendita.md)
