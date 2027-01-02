---
title: Ricezione dati
description: Come entrano in Facile i dati che arrivano da fuori — listini aggiornati, anagrafiche e promozioni delle centrali, dati degli agenti, DDT di terzi e commesse.
modulo: Trasferimenti
maschera_id: IDD_IMPORTAZIONE_DOCUMENTI
---

# Ricezione dati

Il rovescio dell'esportazione: qui i dati entrano. Chi lavora con una centrale
riceve periodicamente listini, anagrafiche e promozioni già pronti, e non li
ribatte a mano — li carica da qui.

!!! info "In sintesi"

    - **Percorso:** Menu ▸ Trasferimenti ▸ Ricezione Dati ▸ *(una delle voci)*
    - **Scorciatoia:** ++f2++ avvia, ++esc++ esce
    - **Permessi richiesti:** nessun profilo predefinito; le singole voci di menu si abilitano per ogni utente da [Archivi ▸ Utenti](../anagrafiche/utenti.md)

---

## A cosa serve

| Voce di menu | Cosa carica |
|---|---|
| **Aggiornamento Listino** | Il listino aggiornato mandato dalla centrale, in formato Facile. |
| **Ricezione DDT Consegnati da Terzi Formato FACILE** | I documenti di trasporto emessi da un concessionario per conto tuo. La finestra si chiama *Importazione D.D.T. Consegnati da Terzi*. |
| **Ricezione Movimenti di Vendita** | I movimenti di vendita, i documenti e i carichi provenienti da un'altra installazione. |
| **Aggiornamento Dati Agenti** | I dati che tornano dal programma degli agenti. |
| **Acquisizione Variazioni DIMEGLIO** | Le variazioni di anagrafica e listino nel tracciato DI MEGLIO. La finestra si chiama *Importazione Aggiornamenti Argon*. |
| **Acquisizione Variazioni ERGON** | Le stesse, nel tracciato ERGON: è la medesima maschera. |
| **Acquisizione Variazioni NEW FDM s.p.a.** | Le variazioni articoli nel tracciato Day Discount. |
| **Acquisizione Variazioni SIDA** | Articoli **e** promozioni SIDA, in due passaggi consecutivi. |
| **Importazione Listino da Foglio Excel 2003** | Un listino da un foglio Excel con la colonna `CODICE`. |
| **Importazione Commessa da WinWork** | Una commessa prodotta da WinWork. La finestra si chiama *Importazione Dati da WinWork*. |
| **Acquisizione Variazioni GDA Retail s.p.a.** | Le variazioni nel tracciato GDA Retail. |
| **Acquisizione Dati Diamante s.p.a.** | I dati Diamante. La finestra si chiama *Ricezione Dati da Diamante S.p.a.* |
| **Acquisizione Dati Farmadati** | L'anagrafica del farmaco. |
| **Importazione Anagrafica CRAI Calabria** | L'anagrafica articoli CRAI Calabria. |
| **Importazione Anagrafica Meridi s.r.l.** | L'anagrafica Meridi. |
| **Importazione Anagrafica CRAI Sicilia - Evision** | L'anagrafica CRAI Sicilia. |
| **Importazione Anagrafica Metel** | I listini nel tracciato Metel, standard del settore elettrico. |
| **Importazione Promozione CDS s.p.a.** | Le promozioni CDS. |
| **Importazione Promozione Aster** | Le promozioni Aster. |

## Prerequisiti

Prima di ricevere occorre:

- avere **il file**, nella cartella e con il nome che la procedura si aspetta:
  ogni tracciato ha il suo — `ANA*.TXT` per le anagrafiche SIDA, `off*.TXT` per
  le promozioni SIDA, e così via;
- avere il **livello di importazione** configurato: se non è valido, il
  caricamento dei listini si ferma subito;
- avere il **deposito principale** impostato nei
  [parametri della ditta](../anagrafiche/ditte.md) per l'importazione da Excel;
- **una copia di sicurezza degli archivi**: una ricezione sbagliata riscrive
  prezzi e anagrafiche su tutto il magazzino.

## La maschera

![Importazione D.D.T. consegnati da terzi](../../assets/img/trasferimenti/ricezione-dati.png)

Quasi tutte le voci non hanno maschera: chiedono conferma, aprono la finestra
di scelta del file e lavorano mostrando l'avanzamento. Hanno una finestra
propria **Ricezione DDT Consegnati da Terzi** (un campo, *Cliente Concess.*),
**Acquisizione Variazioni DIMEGLIO / ERGON** (una griglia di confronto),
**Importazione Commessa da WinWork** e **Acquisizione Dati Diamante s.p.a.**

## Campi

### Importazione D.D.T. Consegnati da Terzi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Cliente Concess.** | ● | Il concessionario che ha emesso i documenti. | codice |

### Importazione Aggiornamenti Argon

Non ha campi di testata: si lavora nella griglia, che mette a confronto quello
che c'è e quello che arriva. Le colonne sono **Sel.**, **Codice**,
**Descrizione**, **1° Listino**, **2 ° Listino**, **3° Listino**, **Diff. |
Lis. 1 - 2**, **Ult. Prezzo Acq.**, **1° Listino %Mar.**, **1° Listino %Ric.**,
**2° Listino %Mar.**, **2° Listino %Ric.** e **Decorrenza**.

Si spuntano le righe da accettare: quello che non è spuntato non entra.

### Importazione comanda da WinWork

*Nessun campo.* La voce apre direttamente la scelta del file: cerca un
**archivio WinWork `.mag`** e parte dalla cartella `in` dell'utente.

### Acquisizione dati Diamante S.p.A.

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Fornitore** | ● | Il [fornitore](../anagrafiche/anagrafica-fornitori.md) a cui riferire i dati che arrivano. | codice |

Non si sceglie nessun file: i file li cerca il programma dove è previsto
(vedi le note).

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - OK** | ++f2++ | Avvia la ricezione. |
| **Esci** | ++esc++ | Chiude senza fare nulla. |
| Elenco valori | ++f10++ o ++space++ | Sui campi con il codice, apre l'elenco. |

## Come si fa

### Caricare il listino mandato dalla centrale

1. **Fai una copia di sicurezza degli archivi.**
2. Metti il file ricevuto nella cartella concordata.
3. Apri **Menu ▸ Trasferimenti ▸ Ricezione Dati ▸ Aggiornamento Listino**.
4. Alla domanda *Sono presenti Listini Aggiornati!<br>Vuoi Caricarli?* rispondi
   **Sì**.
5. Controlla i prezzi nuovi dalla
   [gestione listini](../listini-vendita/gestione-listini.md) prima di mandarli
   a [casse e bilance](../casse-bilance/casse.md).

### Accettare solo una parte delle variazioni

1. Apri **Acquisizione Variazioni ERGON** — o **DIMEGLIO**, è la stessa
   maschera.
2. Nella griglia confronta i prezzi attuali con quelli proposti: le colonne dei
   margini e dei ricarichi dicono se il prezzo di vendita regge.
3. Spunta **solo** le righe che vuoi accettare.
4. Conferma.

### Importare un listino da Excel

1. Prepara il foglio con almeno la colonna `CODICE`.
2. Apri **Importazione Listino da Foglio Excel 2003** e rispondi **Sì** alla
   domanda.
3. Scegli il file.
4. Alla domanda *Vuoi procedere con l' importazione del listino ?* rispondi
   **Sì** dopo aver controllato quello che è stato letto.

### Caricare articoli e promozioni SIDA

**Acquisizione Variazioni SIDA** fa due cose di seguito: prima gli articoli dai
file `ANA*.TXT`, poi le promozioni dai file `off*.TXT`, chiedendo conferma per
ciascuna. Se una delle due non serve, rispondi **No** alla sua domanda.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La funzione scambio dati FTP non è abilitata su questo PC. Per abilitarla rivolgiti a R.S.A. Software: rsa@rsaweb.com, tel. 0941 563653.* | **Ricezione Movimenti di Vendita** e **Aggiornamento Listino** dal server FTP della ditta (senza *Abilita tabacchi*): ognuna richiede il modulo a pagamento *scambio dati FTP* su questo PC. | Contatta R.S.A.; se il modulo è già acquistato, richiedilo dalla finestra [Licenza](../utility/gestione-licenza.md). |
| *Non sei più abilitato allo scarico del listino aggiornato. Rivolgiti a R.S.A. Software: rsa@rsaweb.com, tel. 0941 563653.* | **Aggiornamento Listino** con *Abilita tabacchi* sulla ditta: il canone di assistenza della licenza non è in regola, oppure il programma è in prova. | Contatta R.S.A. per il rinnovo del canone; in prova attiva prima la [licenza](../utility/gestione-licenza.md). |
| *Il server delle licenze non risponde: riprova più tardi.* | **Aggiornamento Listino** con *Abilita tabacchi*: il controllo del canone non ha raggiunto il server delle licenze. | Verifica il collegamento a Internet e riprova più tardi. |
| *Livello Importazioni non Valido!* | Il livello di importazione configurato non è ammesso. | Chiama l'assistenza: è un parametro di configurazione. |
| *Sono presenti Listini Aggiornati!<br>Vuoi Caricarli?* — oppure *E' presente un Listino Aggiornato!<br>Vuoi Caricarlo?* | Facile ha trovato uno o più listini da caricare. | **Sì** procede. |
| *Vuoi rimuovere il primo listino ?* | Ci sono più listini in coda. | **Sì** scarta il più vecchio. La risposta preimpostata è **No**. |
| *Nessun file ANA\*.TXT da importare !* | Manca il file delle anagrafiche SIDA. | Controlla che il file sia nella cartella giusta. |
| *Nessun file off\*.TXT da importare !* | Manca il file delle promozioni SIDA. | Come sopra. |
| *Confermi l' acquisizione delle variazioni ?* | Conferma prima di caricare le anagrafiche. | **Sì** procede. |
| *Confermi l' acquisizione delle promozioni ?* | Conferma prima di caricare le promozioni. | **Sì** procede. |
| *Deposito principale non impostato o non valido !* | L'importazione da Excel non sa dove mettere i dati. | Impostalo nei [parametri della ditta](../anagrafiche/ditte.md). |
| *Colonna CODICE non trovata nel documento !* | Il foglio Excel non ha la colonna attesa. | Correggi le intestazioni. |
| *Formato file non compatibile!* | Il foglio non è nel formato atteso. | Salvalo come Excel 2003 (`.xls`). |
| *File utilizzato da un' altra applicazione o formato file non compatibile!* | Il file è aperto in Excel. | Chiudilo e riprova. |
| *Impossibile Creare la tabella* | La lettura del foglio non è riuscita. | Riprova; se insiste, segnala all'assistenza. |
| *File di Interscambio non Valido!* | Il file degli agenti non ha la struttura attesa. | Controlla di aver preso il file giusto. |
| *Versione File di Interscambio non Valido!* | Il file viene da una versione diversa del programma. | Allinea le versioni fra sede e agenti. |
| *Anno File di Interscambio non Valido!* | Il file è di un altro anno di gestione. | Cambia anno di lavoro o rigenera il file. |
| *Sono presenti dati aggiornati!<br>Vuoi Caricarli?* | Ci sono dati degli agenti da caricare. | **Sì** procede. |
| *Nessun file di movimenti presente sul server* | Non c'è niente da ricevere. | Controlla che il file sia stato depositato. |
| *Ricezione … terminata.<br><br>Ricevuti: …   Scartati: …   Con errori: …* seguito dall'elenco e da *Dettaglio in …* | La ricezione è finita. L'elenco riporta prima gli errori, poi gli avvisi e i documenti scartati, fino a dieci righe; oltre, *... e altri …*. L'ultima riga dice dov'è il file con il dettaglio completo. | Se **Con errori** è zero non c'è altro da fare. Altrimenti segui [Quando un documento non entra](../vendite/esporta-duplica-documenti.md#quando-un-documento-non-entra). |
| *File da controllare in in\errori: …* | Nella cartella `in\errori` ci sono file non entrati del tutto, di questa ricezione o di una precedente. | Segui [Quando un documento non entra](../vendite/esporta-duplica-documenti.md#quando-un-documento-non-entra). |
| *…: articolo … non trovato* | Una riga del documento usa un articolo che non c'è in archivio. Il documento non è entrato. | Inserisci l'articolo, poi ripeti la ricezione del file. |
| *…: l'anno del documento non è quello della ditta aperta (…), documento scartato* | **Ricezione Movimenti di Vendita**: il file contiene anche documenti di un altro esercizio, che qui non entrano. Gli altri entrano regolarmente. | Se il documento ti serve, fattelo mandare con l'esportazione fatta dal suo esercizio, e ricevilo dopo averlo aperto con [Scegli Esercizio](../utility/esercizi-e-chiusure.md). |
| *…: incompleto nel file, non ricevuto* | Il documento è stato scritto a metà da chi ha preparato il file. Gli altri documenti dello stesso file sono entrati. | Fatti rimandare quel documento. |
| *File …: File di Interscambio non Valido!* | Il file non è stato preparato da Facile, o non contiene documenti. | Controlla di aver preso il file giusto. |
| *File …: Versione File di Interscambio non Valido!* | Il file viene da una versione di Facile non compatibile. | Allinea le versioni e fai rifare il file. |
| *File …: File incompleto o danneggiato*, *File …: Formato record sconosciuto: …* oppure *File …: Righe o testate dei documenti fuori posto* | Il file è arrivato a metà o è rovinato. Non ne è entrato niente. | Fattelo rimandare. |
| *File …: impossibile estrarre il file zip* | Il file `.zip` è rovinato. | Fattelo rimandare. |
| *Scrittura non riuscita in …* | Una scheda arrivata insieme ai documenti (cliente, articolo, pagamento e così via) non si è potuta salvare. I documenti che non ne dipendono entrano lo stesso. | Apri il file indicato in *Dettaglio in* per il motivo, sistema la scheda a mano e ripeti la ricezione del file. |
| *…: il documento resta salvato, la ditta blocca l'emissione dei documenti* | Il documento è entrato, ma non è stato emesso perché la ditta ha l'emissione bloccata. | Emettilo dalla [gestione documenti](../vendite/gestione-documenti.md) quando l'emissione è di nuovo possibile. |
| *…: registro locale, documento scartato* | **Ricezione Movimenti di Vendita**: il documento ha il registro che questa installazione usa per i propri documenti. | Nessuna azione: il programma protegge i documenti fatti qui. Se il documento doveva entrare, chi lo manda deve usare un altro registro. |
| *…: documento bloccato in ricezione, scartato* | **Ricezione Movimenti di Vendita**: il documento in archivio è segnato come non modificabile dalla ricezione. | Nessuna azione: resta quello in archivio. |
| *…: documento già in lavorazione, scartato* | **Ricezione Movimenti di Vendita**: la ditta è impostata per non sostituire i documenti già emessi, e questo lo è. | Nessuna azione: resta quello in archivio. |
| *…: Ricezione interrotta: archivio occupato o collegamento caduto* | Un altro computer teneva occupato il documento, o una scheda arrivata con lui, per più di un minuto, oppure si è perso il collegamento con il database. Il documento non è entrato. | Chiudi il documento sugli altri computer e ripeti la ricezione: il file è rimasto nella cartella `in`, con quelli che vengono dopo. |
| *Nessun aggiornamento Rilevato...* | Nella cartella `in` non c'è nessun file di movimenti della ditta e dell'anno aperti. | Controlla che il file sia arrivato. |
| *Impossibile aprire il file* | Facile non riesce a leggere il file. | Controlla percorso e permessi. |
| *Cliente …: il cliente precedente … non esiste, il collegamento non è stato fatto.* | Una ricezione che porta anche dei clienti (**Ricezione Movimenti di Vendita**, **Aggiornamento Listino**, **Aggiornamento Dati Agenti**) contiene un cliente, il primo codice, che indica come **Cliente Precedente** il secondo codice, che non c'è né in archivio né nello stesso file. Il cliente viene ricevuto lo stesso: se è nuovo resta senza precedente, se c'era già tiene quello che aveva. | Quando arriva un file con tutti e due i clienti il collegamento si fa da solo; altrimenti impostalo a mano in **Cliente Precedente**, nella scheda *Totali* dell'[anagrafica del cliente](../anagrafiche/anagrafica-clienti.md#collegare-un-cliente-che-ha-cambiato-partita-iva). |
| *Cliente …: il cliente precedente … è già collegato a questo cliente, il collegamento non è stato fatto.* | Come sopra, ma il precedente esiste e, risalendo i suoi collegamenti, porta al cliente ricevuto: il collegamento chiuderebbe un giro. Il cliente viene ricevuto lo stesso, con il precedente che aveva (nessuno, se è nuovo). | Controlla i collegamenti dei due clienti nella scheda *Totali* dell'[anagrafica dei clienti](../anagrafiche/anagrafica-clienti.md#collegare-un-cliente-che-ha-cambiato-partita-iva) e correggi quello sbagliato. |

## Note

!!! warning "Una ricezione riscrive gli archivi"

    Listini, anagrafiche e promozioni ricevuti **sovrascrivono** quello che c'è.
    Non esiste un annullamento: l'unico modo per tornare indietro è ripristinare
    la copia degli archivi. Falla sempre prima.

!!! note "Ricezione Movimenti di Vendita: file con errori"

    Il programma controlla il file **prima** di cominciare: se è incompleto o
    rovinato lo mette in `in\errori` e l'archivio resta com'era, compresi i
    movimenti già ricevuti per quel periodo. Se invece è solo un documento a non
    poter entrare, entrano tutti gli altri, il documento che c'era in archivio
    resta com'era e il file va in `in\errori`.

    Per riprovare correggi la causa, riporta il file nella cartella `in`
    togliendo la data e l'ora davanti al nome, e ripeti la ricezione.

!!! warning "Un file vecchio rimesso in ricezione riscrive i documenti"

    **Ricezione Movimenti di Vendita** sostituisce i documenti che trova già in
    archivio con quelli del file. Se nel frattempo è arrivato un file più
    recente con gli stessi documenti, non rimettere in `in` quello vecchio:
    fattene mandare uno nuovo.

!!! note "Le variazioni si possono accettare a metà"

    Le maschere a griglia — DIMEGLIO ed ERGON — permettono di scegliere riga per
    riga. Le altre caricano tutto quello che trovano nel file: se una parte non
    va bene, va corretta dopo, a mano.

!!! note "SIDA e CDS sono due voci per la stessa procedura, ed è voluto"

    **Importazione Promozione CDS s.p.a.** usa la stessa funzione delle
    promozioni SIDA, e cerca quindi gli stessi file `off*.TXT`. Le due voci sono
    tenute distinte apposta, perché ciascuno trovi a menù il nome del proprio
    fornitore: scegli la tua e non sbagli.

!!! info "Dove ogni procedura cerca il suo file"

    Sono due comportamenti diversi, e conviene sapere quale è quale.

    **Quelle che chiedono il file** aprono la scelta partendo dalla cartella
    `in` dell'utente: basta indicare dove sta. È il caso dell'importazione da
    WinWork, che cerca un file `.mag`.

    **Quelle che non chiedono niente** vanno a colpo sicuro nella cartella
    **`in`** dell'installazione e cercano un nome fisso: la ricezione Diamante
    legge `anagr.txt` per le anagrafiche e `listifr.txt` per i listini, e
    l'aggiornamento dati agenti cerca `datNNNNN.zip`, con il numero della
    ditta. Se il file non c'è, la procedura si ferma senza fare niente.

    Il file letto viene poi **cancellato**, così non viene ricaricato per
    sbaglio la volta dopo.

!!! info "Che cos'è «Aggiornamento Dati Agenti»"

    È il verso **di ritorno** del lavoro degli agenti, e va letto al contrario
    di come suona: non manda dati agli agenti, **li porta dentro**.

    Il programma chiede *«Vuoi collegarti al Server FTP ?»*; rispondendo **Sì**
    scarica dal server il file compresso `datNNNNN.zip` — il numero è quello
    della ditta — lo mette nella cartella `in`, lo apre e ne carica il
    contenuto negli archivi. Rispondendo **No**, lavora sul file che è già
    lì.

    Prima di caricare chiede conferma: *«Sono presenti dati aggiornati!  Vuoi
    Caricarli?»*. È l'ultima occasione per fermarsi.

    La voce esiste **solo nella versione per agenti**: nelle altre non compare
    nel menu.

## Vedi anche

- [Esportazione documenti per tracciato](esportazione-documenti.md)
- [Esportazioni con maschera propria](esportazioni-specifiche.md)
- [Gestione listini](../listini-vendita/gestione-listini.md)
- [Promozioni](../vendite/promozioni.md)
