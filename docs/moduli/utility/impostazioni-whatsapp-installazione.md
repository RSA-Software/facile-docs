---
title: Installazione del servizio WhatsApp
description: "Cosa deve predisporre chi installa Facile Green perché WhatsApp funzioni: prenotazione dell'indirizzo di ricezione, regola Cloudflare, regola d'ingresso del tunnel e indirizzo pubblico, protezione del file dei segreti e del registro di Windows, messaggi del registro del servizio."
modulo: Utility
---

# Installazione del servizio WhatsApp

Questa pagina è per **chi installa e mantiene il servizio di Facile Green**,
non per chi usa la schermata
[Impostazioni WhatsApp](impostazioni-whatsapp.md). Dice cosa va predisposto sul
server una volta, prima di collegare WhatsApp, e cosa controllare quando la
voce **Ricezione dei messaggi** della diagnostica dice «non attiva».

!!! info "In sintesi"

    - **Da fare una volta, da amministratore del server:** prenotare l'indirizzo di ricezione, poi riavviare il servizio
    - **Da fare una volta per installazione, a mano:** la regola d'ingresso del tunnel per il percorso dei messaggi, e comunicare l'indirizzo pubblico a chi collega WhatsApp
    - **Da fare una volta per tutti i tunnel, da R.S.A.:** la regola Cloudflare sulla zona
    - **Da proteggere:** il file `cfg\whatsapp.json` e il registro degli errori di Windows
    - **Account del servizio:** meglio un account dedicato che LocalSystem

---

## Come arrivano i messaggi

Meta consegna i messaggi dei clienti a un indirizzo Internet segreto, della forma
`https://<tunnel>/api/v1/whatsapp/webhook/<segreto>`. Un tunnel Cloudflare porta
quelle richieste solo fino a una porta del server su cui il servizio di Facile
Green è in ascolto: la porta è **4065**, se non l'hai cambiata nel file di
configurazione. A quella porta il tunnel porta **solo** il percorso dei
messaggi, con una regola apposita (passo 3); le altre richieste allo stesso
nome host continuano a seguire la regola generale del servizio, come prima.

Perché funzioni occorrono quattro cose:

1. il servizio deve poter ascoltare su quella porta (prenotazione dell'indirizzo);
2. Cloudflare deve lasciar passare solo Meta (regola sulla zona);
3. il tunnel dell'installazione deve inoltrare il percorso dei messaggi verso
   la porta (regola d'ingresso del tunnel, **da creare a mano** in questa
   versione);
4. il servizio deve conoscere il proprio indirizzo pubblico, cioè il nome del
   tunnel (per esempio `rossi.rsasoftware.cloud`): si scrive nella schermata
   [Impostazioni WhatsApp](impostazioni-whatsapp.md), al collegamento o con
   **Salva indirizzo**.

## 1. Prenota l'indirizzo di ricezione

Windows permette di ascoltare su un indirizzo solo agli account a cui è stato
dato il permesso. Senza questo passo la voce **Ricezione dei messaggi** della
diagnostica dice «non attiva: Accesso negato alla porta 4065: manca la
prenotazione dell'indirizzo» e nessun messaggio arriva.

1. Apri un prompt dei comandi **come amministratore** sul server.
2. Scrivi il comando, con la porta e l'account con cui gira il servizio di
   Windows:

        netsh http add urlacl url=http://127.0.0.1:<porta>/ user=<account del servizio>

   La `<porta>` è quella del file di configurazione WhatsApp (predefinita
   4065). L'account è quello indicato nelle proprietà del servizio, per
   esempio `DOMINIO\svc-facile`. Esempio con la porta predefinita e l'account
   di sistema:

        netsh http add urlacl url=http://127.0.0.1:4065/ user="NT AUTHORITY\SYSTEM"

3. Verifica con:

        netsh http show urlacl url=http://127.0.0.1:4065/

   Deve comparire l'account che hai indicato.
4. **Riavvia il servizio di Facile Green.** Il servizio riprova ad aprire
   l'indirizzo solo quando parte o quando premi **Collega**: dopo la
   prenotazione serve un riavvio.
5. Nella schermata, **Ricezione dei messaggi** deve dire «attiva (porta 4065)».

Se cambi la porta, ripeti il comando con la nuova.

!!! warning "Meglio un account di servizio dedicato"

    Il file dei segreti si cifra per l'account con cui gira il servizio. Con
    LocalSystem significa «chiunque esegua come sistema»: funziona, ma è il
    compromesso meno sicuro. Se cambi l'account del servizio, il file non si
    decifra più e WhatsApp va ricollegato.

## 2. La regola Cloudflare sulla zona

Questa regola la crea **R.S.A.** una sola volta per tutti i tunnel, sull'account
Cloudflare di R.S.A.: serve a far arrivare ai server dei clienti solo le
richieste di Meta. La regola è questa:

1. Nel pannello Cloudflare, **Security ▸ WAF ▸ Custom rules ▸ Create rule**.
2. Nome: `WhatsApp: webhook solo da Meta`.
3. Espressione:

        (starts_with(http.request.uri.path, "/api/v1/whatsapp/webhook/") and ip.src.asnum ne 32934)

   Con il generatore: *URI Path* «starts with» quel percorso **AND** *AS Num*
   «does not equal» 32934 (la rete di Meta).
4. Azione **Block**, **Deploy**, in cima all'elenco. **Non** mettere un limite
   di richieste per indirizzo su quel percorso.
5. Prova: dal browser dell'ufficio la richiesta deve essere bloccata; dal
   pannello di Meta (**Test**, campo `messages`) l'evento deve arrivare.
   I blocchi si vedono in **Security ▸ Events**.

L'accesso all'account Cloudflare di R.S.A. è riservato alle persone incaricate e
con autenticazione a due fattori, perché i pannelli di analisi mostrano il
percorso delle richieste e quindi il segreto.

## 3. Crea la regola d'ingresso del tunnel

In questa versione la regola che porta i messaggi di Meta dal tunnel al servizio
**si crea a mano**, una volta per ogni installazione, sul tunnel Cloudflare del
cliente. Senza, Meta non riesce a raggiungere il servizio e il collegamento
resta su **Accesso a Meta completato**.

La regola ha tre elementi:

- **nome host**: lo stesso del servizio, cioè l'indirizzo pubblico
  dell'installazione (per esempio `rossi.rsasoftware.cloud`);
- **percorso**: `^/api/v1/whatsapp/webhook/`;
- **servizio**: `http://localhost:<porta>`, con la porta di ricezione (predefinita
  4065; la schermata la mostra in **Porta di ricezione**).

Deve stare **prima** della regola generale del servizio sullo stesso nome host:
le regole d'ingresso valgono nell'ordine, e la regola generale prenderebbe
anche i messaggi di Meta.

1. Nel pannello Cloudflare Zero Trust apri il tunnel dell'installazione e la
   sua lista dei nomi host pubblici.
2. Aggiungi un nome host con il nome dell'installazione, il percorso
   `^/api/v1/whatsapp/webhook/` e il servizio HTTP `localhost:<porta>`.
3. Porta la nuova regola sopra quella generale del servizio.
4. Salva.

<!-- DA VERIFICARE: nomi esatti dei menu del pannello Cloudflare Zero Trust per i nomi host pubblici del tunnel e per cambiarne l'ordine. -->

Se il tunnel è configurato con il file di `cloudflared`, la stessa regola si
scrive così, prima della regola generale; l'elenco chiude, come richiede
`cloudflared`, con la regola finale senza nome host:

    ingress:
      - hostname: rossi.rsasoftware.cloud
        path: ^/api/v1/whatsapp/webhook/
        service: http://localhost:4065
      - hostname: rossi.rsasoftware.cloud
        service: <regola generale del servizio>
      - service: http_status:404

Poi:

1. comunica l'indirizzo pubblico a chi collega WhatsApp, o scrivilo tu nel campo
   **Indirizzo pubblico del servizio (nome del tunnel)** della schermata;
2. se WhatsApp è già collegato e l'indirizzo cambia, premi **Salva indirizzo**:
   il nuovo indirizzo viene impostato presso Meta su ogni numero.

## 4. Proteggi il file dei segreti

Il file `cfg\whatsapp.json` contiene l'autorizzazione di Meta e il segreto
dell'indirizzo, cifrati per l'account del servizio.

- Limita i permessi del file (e della cartella `cfg`) all'account del servizio e
  agli amministratori.
- Se lo includi nelle copie di sicurezza, tieni la copia con lo stesso accesso
  limitato.
- Il recupero dopo un cambio di server o di account è **sempre il
  ricollegamento**: il file di un altro computer o di un altro account non si
  decifra.

## 5. Proteggi il registro degli errori di Windows

Windows scrive le richieste che respinge prima che arrivino al programma
(connessioni cadute, richieste incomplete o malformate) nei file
`httperr*.log` della cartella `%SystemRoot%\System32\LogFiles\HTTPERR`. In
quelle righe compare l'indirizzo completo della richiesta: per i messaggi di
Meta **contiene il segreto dell'indirizzo**.

- Lascia l'accesso a quei file solo agli amministratori, come per il file dei
  segreti.
- Se li ripulisci o li mandi a qualcuno, togli prima le righe del percorso
  `/api/v1/whatsapp/webhook/`.
- Se pensi che il segreto sia uscito (per esempio un registro è stato spedito
  intero), premi **Ruota segreto** nella schermata: il segreto cambia, quello
  vecchio smette di valere dopo 24 ore.

Il servizio non scrive mai quel percorso nel suo registro: nei suoi messaggi
compaiono solo il metodo della richiesta, l'esito e il numero di eventi.

## Cosa controllare quando qualcosa non va

| Sintomo | Controllo |
|---|---|
| **Ricezione dei messaggi** «non attiva: Accesso negato...» | Manca la prenotazione dell'indirizzo, o è stata fatta con un account diverso da quello del servizio: ripeti il passo 1 e riavvia il servizio. |
| **Ricezione dei messaggi** «non attiva: La porta ... è già occupata da un altro programma» | Un altro programma usa la porta: cambia la porta del file di configurazione WhatsApp (e ripeti la prenotazione) oppure ferma l'altro programma. |
| I messaggi non arrivano ma la ricezione è «attiva» | Controlla la regola d'ingresso del tunnel (passo 3) e la regola Cloudflare (passo 2). Poi premi **Riafferma** nella schermata. |
| Il collegamento resta su **Accesso a Meta completato** | Manca l'indirizzo pubblico del servizio (la schermata lo dice: scrivilo e premi **Salva indirizzo**) oppure manca la regola d'ingresso del tunnel o non porta alla porta giusta (passo 3). |
| **Da ricollegare** dopo un cambio di server | Il file dei segreti manca sul server nuovo o non si decifra: premi **Collega** (con l'indirizzo pubblico nel campo) e, se richiesto, conferma la ricreazione. Il collegamento riprende la stessa installazione presso R.S.A., quindi il numero non risulta già collegato altrove. Rifai anche il passo 1 sul server nuovo. Se il servizio del server vecchio è ancora acceso sullo stesso archivio, **Collega** chiede conferma: prima ferma il servizio vecchio, poi conferma con **Collega da qui**. |
| La schermata risponde «Questo servizio non ha il file dei segreti di WhatsApp...» | WhatsApp è collegato da un altro servizio di Facile Green sullo stesso archivio, e la schermata è servita da un servizio che non ha il file dei segreti: per non rovinare il collegamento dell'altro, non cambia nulla. Usa la schermata del servizio che ha collegato WhatsApp; se quel servizio è stato dismesso, fai premere **Collega** da qui. |
| Il passo successivo dice che il file dei segreti è di un'altra installazione | Il servizio ha il file dei segreti di un'altra installazione rispetto all'archivio a cui è collegato: non elabora i messaggi, per non toccare il collegamento altrui. Chiama R.S.A. |

## Messaggi del registro del servizio

Questi messaggi non compaiono nella schermata ma nel registro del servizio
di Facile Green.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *WhatsApp: webhook non avviato: ...* | L'ascolto dei messaggi non si è aperto. Dopo i due punti c'è il motivo, lo stesso che la diagnostica mostra accanto a **Ricezione dei messaggi**. | Vedi i passi 1 e 4 di questa pagina. |
| *WhatsApp: collegamento rifiutato, l'archivio e' gia' collegato a un altro WABA* | L'archivio era già collegato a un altro account WhatsApp Business: il secondo collegamento viene respinto, il nuovo permesso non viene conservato e il servizio libera presso R.S.A. installazione e numero. La schermata lo mostra in **Ultimo errore del collegamento**. | Un archivio resta legato al suo account anche dopo **Scollega**: per cambiare account serve l'intervento di R.S.A. |
| *WhatsApp: collegamento rifiutato, il server RSA non ha indicato il WABA* | Il server di R.S.A. ha consegnato l'autorizzazione senza dire quale account: non si salva nulla e si libera l'installazione presso R.S.A. | Ripeti il collegamento; se si ripete chiama R.S.A. |
| *WhatsApp: il server RSA non ha liberato l'installazione dopo il rifiuto del collegamento (...)* | Dopo uno dei due rifiuti qui sopra, il server di R.S.A. non ha risposto alla richiesta di liberare installazione e numero. | Chiama R.S.A., che libera il numero dal suo lato. |
| *WhatsApp: token ricevuto ma non salvato nel file dei segreti (...)* | L'autorizzazione è arrivata ma il file `cfg\whatsapp.json` non si è potuto scrivere (permessi, disco). | Controlla i permessi della cartella `cfg` per l'account del servizio, poi fai ripetere il collegamento. |
| *WhatsApp: token ricevuto ma l'archivio non si e' aggiornato (...)* | L'autorizzazione è arrivata ma il database non ha risposto. | Controlla il database, poi fai ripetere il collegamento. |
| *WhatsApp: manca l'indirizzo pubblico del servizio (o il segreto) nel file dei segreti: indirizzo del webhook non impostato* | Il servizio non conosce il proprio indirizzo pubblico. | Scrivi l'indirizzo nella schermata e premi **Salva indirizzo**. |
| *WhatsApp: indirizzo pubblico del servizio cambiato* | Qualcuno ha premuto **Salva indirizzo** con un indirizzo diverso. | Niente; se l'indirizzo è nuovo, controlla la regola d'ingresso del tunnel (passo 3). |
| *WhatsApp: servizio WhatsApp non avviato: Il file dei segreti di WhatsApp non si decifra: il collegamento va rifatto* | All'avvio il file dei segreti non si legge: questo servizio non elabora i messaggi e non tocca lo stato del collegamento. | Fai premere **Collega** e confermare la ricreazione del file. |
| *WhatsApp: il file dei segreti di questo servizio e' di un'altra installazione: i worker non girano su questo archivio* | Il file dei segreti non è dell'installazione di questo archivio. | Chiama R.S.A. |
| *OutboxWorker: Meta ha rifiutato il token: il collegamento va rifatto, i messaggi restano in coda* | Durante un invio Meta ha rifiutato l'autorizzazione: lo stato passa a **Da ricollegare** e gli invii si fermano senza perdere i messaggi. | Fai ripetere il collegamento: dopo, i messaggi in coda partono. |
| *WhatsApp: codice di collegamento scaduto senza token: avviare di nuovo il collegamento* | Sono passati 15 minuti dalla richiesta senza che la procedura di Meta sia finita. | Premi **Riapri il collegamento** nella schermata. |
| *WhatsApp: collegamento non riuscito: ...* | Il servizio non è riuscito a completare il collegamento; dopo i due punti il motivo dato dal server di R.S.A. | Leggi il motivo; se resta oscuro chiama R.S.A. |
| *WhatsApp: ritiro del token non riuscito (...)* | Il servizio non ha potuto contattare il server di R.S.A. per ritirare l'autorizzazione. Riprova da solo. | Controlla la connessione a Internet del server. |
| *WhatsApp: verifica del canone non riuscita (...)* | Il controllo del contratto di assistenza non è andato a buon fine. Riprova da solo entro pochi minuti. | Controlla la connessione a Internet del server. |
| *WhatsApp: riaffermazione non riuscita (...)* | Il controllo orario dell'iscrizione e degli indirizzi presso Meta non è riuscito. Riprova da solo dopo cinque minuti circa, come quando l'indirizzo non si imposta su tutti i numeri o Meta non risponde. | Se si ripete, premi **Riafferma**. |
| *WhatsApp: identificativo d'installazione troppo lungo per il server RSA: se ne genera uno nuovo* | Il file dei segreti era stato creato da una versione precedente con un identificativo che il server di R.S.A. non accetta; nessun collegamento era mai riuscito con quello. Al **Collega** il servizio lo sostituisce. | Niente. |
| *WhatsApp: segreto dell'indirizzo del webhook ruotato* | Qualcuno ha premuto **Ruota segreto**. | Niente. |

## Vedi anche

- [Impostazioni WhatsApp](impostazioni-whatsapp.md)
- [Licenza](gestione-licenza.md)
