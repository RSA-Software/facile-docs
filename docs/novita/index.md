---
title: Novità
description: "Cosa cambia in Facile versione per versione: funzioni nuove, miglioramenti e correzioni dalla 2026 B07 in avanti."
---

# Novità

--8<-- "includes/versione-facile.md"

Qui trovi, versione per versione, quello che cambia per chi usa Facile: le
funzioni nuove, i miglioramenti e le correzioni. Le voci che valgono solo per
una versione specifica del programma lo dicono in apertura, per esempio
**Solo Ortofrutta.** I nomi delle versioni sono spiegati nelle
[convenzioni](../introduzione/convenzioni.md).

Non sono elencate le modifiche interne, che non cambiano nulla a video, e
quelle dei prodotti che hanno un manuale proprio, come Hotel e RistoFacile.

## Versione 2027 B01.00

In preparazione.

### Nuove funzioni

**[Ritenuta d'acconto sulle fatture passive](../moduli/contabilita/causali-contabili.md#registrare-la-ritenuta-dacconto).**
Contabilizzando una fattura elettronica passiva con ritenuta, l'importo va da
solo in prima nota: basta avere nella causale le righe con la nuova imputazione
`19`. Se mancano, il programma avvisa prima di registrare. La scadenza del
fornitore viene al netto della ritenuta, che si vede anche nella scheda
**Fornitore** delle fatture passive.

**[Aggiornamenti automatici](../introduzione/aggiornamenti.md).**
Facile scarica da solo le versioni nuove e le propone all'avvio: con un **Sì**
si chiude, si aggiorna e si riapre, senza bisogno dei diritti di
amministratore. Il server prende l'ultima versione, con il contratto di
manutenzione attivo; gli altri computer si allineano a quella del server. Di
norma una versione nuova viene proposta dopo 15 giorni di prova; con
**Menu ▸ ? ▸ Controlla aggiornamenti…** si prende subito, e con **Sospendi
aggiornamenti…** un amministratore li ferma sul server per 1, 3 o 6 mesi. Il
passaggio alla 2027 B01.00 si fa ancora a mano.

**[Avvisi ed errori: finestra nuova e invio a R.S.A.](../introduzione/finestra-errori.md)**
Gli avvisi compaiono in una finestra con la fascia ambra, gli errori in una con
la fascia rossa, che dice in italiano che cosa è successo e tiene chiusi i
dettagli tecnici. Con **Invia a RSA** l'errore arriva all'assistenza insieme a
ditta, versione, punto del programma e query, e alla spiegazione di che cosa
stavi facendo; **Vedi cosa viene inviato** mostra prima il testo completo.
Niente parte senza premere il pulsante.

**[Il tema dell'interfaccia](../introduzione/interfaccia.md#il-tema).**
Da **Menu ▸ File ▸ Tema** si sceglie l'aspetto di Facile fra nove temi: il
**Classico**, che riprende l'aspetto delle versioni precedenti, compresi lo
sfondo azzurro sfumato delle maschere e il blu scuro dell'area di lavoro, e otto temi moderni nello stile di Office 2019, Office 2024, Windows 11 e Visual Studio. Il
predefinito è il **Classico**. Il tema colora anche i messaggi, la finestra di
avanzamento e le griglie
(intestazioni, righe alternate, selezione, barre di scorrimento e fogli). Il
cambio è immediato, anche nelle maschere aperte, e ogni utente ritrova il suo
tema al prossimo accesso.

**[La pagina iniziale](../introduzione/interfaccia.md#la-pagina-iniziale).**
Al posto del logo al centro, l'area di lavoro mostra la pagina iniziale: la
data, il saluto con il nome dell'utente, la ditta e l'esercizio, e le
operazioni più frequenti in riquadri divisi per area (anagrafiche, vendite,
ordini e magazzino, contabilità), come in Facile Next. Un clic su un riquadro apre la maschera.
Ci sono solo le maschere che l'utente può aprire; i colori seguono il tema.
Con la stellina, o con **+ Aggiungi** per una voce qualunque del menu, si
sceglie cosa mettere fra **I miei preferiti**, che si riordinano col tasto
destro, valgono in tutte le ditte e si condividono con Facile Next. Le voci
disabilitate per l'utente compaiono sbiadite e non si aprono. Sugli schermi
piccoli e sui touch i gruppi vanno uno sotto l'altro, i riquadri si fanno
compatti e la pagina si scorre con la rotellina, col dito o con la barra.

**[Cerca una funzione](../introduzione/interfaccia.md#la-pagina-iniziale).**
A destra nella scheda in alto della pagina iniziale c'è la casella **Cerca una
funzione... (Ctrl+K)**: scrivi una parte del nome di una voce del menu, anche
più parole (`fatture ins`), e sotto compaiono le voci che corrispondono, con
l'icona e il percorso nel menu. ++enter++ o un clic apre la maschera, ++esc++
chiude l'elenco. Le voci disabilitate per l'utente compaiono in grigio e non si
aprono.

**[Barra principale con le icone grandi](../introduzione/interfaccia.md#la-finestra-principale).**
Quando è visibile solo la barra principale, i suoi pulsanti hanno le icone
grandi. Se accendi un'altra barra da **Menu ▸ File ▸ Toolbar**, tutte tornano
alle icone piccole, così entrano anche su uno schermo 1024×768.

**[Icone nuove](../introduzione/interfaccia.md#la-finestra-principale).**
Le icone della barra principale, dei menu, della pagina iniziale e delle barre
delle maschere sono state ridisegnate in uno stile unico, lo stesso di Facile
Next, con un colore per significato: verde per inserire, rosso per eliminare,
blu per cercare e salvare. Restano nitide anche sugli schermi ingranditi.

**[La finestra di accesso](../introduzione/primo-accesso.md#la-finestra-di-accesso).**
La finestra di accesso è nuova: a sinistra il logo del prodotto, la versione
e il riquadro **Novità di questa versione**, a destra **Nome utente** e
**Password**. Un occhio mostra la password in chiaro e la nasconde, e un
avviso segnala il Bloc Maiusc attivo. Server, host e archivio stanno in una
riga che dice a quale archivio ci si collega: **Cambia** apre i campi, che
si aprono da soli quando manca qualcosa. ++enter++ sulla password entra
subito, come ++f2++. Il pulsante **?** in alto a destra apre la pagina del
manuale, come ++f1++; in basso a sinistra c'è il collegamento al sito di
R.S.A.

**[Il database si sceglie all'ingresso](../introduzione/primo-accesso.md#la-connessione).**
Facile, Facile CRM e Facile Hotel sono ora un solo programma per FairCom
c-tree e per PostgreSQL. Nella connessione della finestra di accesso si sceglie
**FairCom c-tree** o **PostgreSQL**; la scelta si ricorda su quel computer per
quell'utente. Chi non ha mai scelto trova già proposto PostgreSQL, se sul
server risponde e contiene l'archivio, altrimenti FairCom. Se la connessione non
riesce, la finestra si ripresenta e si può passare all'altro database. Per i
collegamenti e i lavori pianificati c'è il parametro `/dbFAIRCOM` o
`/dbPOSTGRESQL` (nei file dei comandi `database=`). Con PostgreSQL il campo
**Server** non c'è più, perché non serve, e i lavori pianificati non lo
chiedono; Facile Hotel su PostgreSQL non ha più bisogno del server c-tree
acceso.

**[Facile TS nella versione Ortofrutta](../moduli/facilets/avvio.md#il-tipo-di-database).**
Facile TS, il programma a tocco per gli ordini e i carichi, ha la stessa
finestra di accesso di Facile, con la scelta fra **FairCom c-tree** e
**PostgreSQL**, e prende il tema scelto dall'utente. Su PostgreSQL utente e
password si controllano nell'archivio, senza bisogno del server c-tree, e il
collegamento è lo stesso di Facile. Il database si può indicare anche con
`/dbFAIRCOM` o `/dbPOSTGRESQL`, oppure con `database=` nella sezione `[LOGIN]`
del file di configurazione.

**[FacileTS: interfaccia nuova, a tocco, e archivi SQL](../moduli/facilets/index.md).**
**Solo Ortofrutta.** FacileTS è rifatto da capo per gli schermi touch da
1024×768 in su, e lavora in SQL: oltre che su FairCom c-tree gira anche sugli
archivi **PostgreSQL**. Si parte da una
[pagina iniziale](../moduli/facilets/pagina-iniziale.md) a riquadri, nello
stile della pagina iniziale di Facile, da cui si apre ogni funzione e a cui si
torna chiudendola; il programma si chiude solo con **Fine lavoro**. Le
schermate occupano tutto lo schermo, con tasti grandi, un tastierino accanto a
colli, quantità e prezzi e i colori del tema di Facile. Il manuale ha ora una
[sezione per FacileTS](../moduli/facilets/index.md), con il
[file di configurazione di esempio](../moduli/facilets/avvio.md#il-file-di-configurazione)
da scaricare. Cosa cambia per chi già lo usava:

- **Una schermata dove prima ce n'erano diverse.**
  [Gestione ordini](../moduli/facilets/gestione-ordini.md) mostra clienti,
  ordini e righe insieme; [Nuovo ordine](../moduli/facilets/nuovo-ordine.md)
  raccoglie fido, scaduti, note, destinazione e registro;
  [Carico ordini](../moduli/facilets/carico-ordini.md) mostra ordini e righe con
  il ricevuto sull'ordinato; la [pesatura](../moduli/facilets/pesatura.md) ha le
  pesate, i totali e le etichette accanto alla bilancia; l'[Inserimento
  ordini](../moduli/facilets/inserimento-ordini.md) è una procedura sola in
  cinque passi, con la barra dei passi in alto.
- **La funzione d'avvio si sceglie nelle
  [Impostazioni](../moduli/facilets/impostazioni.md)**: pagina iniziale, Ordini
  touch o Carico ordini, scritta come `newtouch=` nel file di configurazione
  della postazione. Il vecchio parametro `-of` vale ancora se `newtouch=` manca.
  Dalle Impostazioni spariscono le tendine **Stampante** e **SmartCard**, che il
  programma non usava.
- **[Tastiera a schermo](../moduli/facilets/ricerche.md#la-tastiera-a-schermo)
  nuova**, a tasti grandi, che si apre dal tasto accanto alle ricerche al posto
  della tastiera virtuale di prima.
- **La ricerca parte da sola dal terzo carattere**, appena si smette di
  scrivere, nelle ricerche di clienti e articoli; ++enter++ cerca subito.
- **Non si leggono più** `width` e `height` né i colori `color_r`, `color_g`,
  `color_b` del file di configurazione, e nemmeno i parametri `-w` e `-h`: le
  schermate sono a tutto schermo nei colori del tema. Si possono togliere dai
  file delle postazioni.
- **Nuovo ordine:** fra le destinazioni c'è sempre la **Sede del cliente**,
  anche quando il cliente ha delle destinazioni; i registri si scelgono fra
  **A**, **B** e **C**.
- **Ultimi prezzi** è un tasto, nella riga ordine e nell'Inserimento ordini;
  prima era un doppio clic nascosto. La colonna si chiama **Prezzo**.
- **La ricerca dell'origine ha righe alte, comode col tocco**, alte quanto i
  tasti, e barre di scorrimento larghe, nella
  [riga ordine](../moduli/facilets/riga-ordine.md), nell'Inserimento ordini e
  nella pesatura; prima, nella riga ordine e nell'Inserimento, erano quelle
  piccole di Facile.
- **Pesatura:** origine e imballo mancanti sono in rosso e un messaggio dice
  cosa manca, al posto del solo segnale acustico; i tasti **Pallet** e
  **Colli** stampano le etichette della pesata scelta o di tutte; uscendo con
  pesate non confermate il programma chiede conferma anche con ++esc++. Pesi e
  quantità arrivano a 99.999,999.
- **Il blocco delle cancellazioni** della scheda dell'utente vale anche in
  FacileTS, come in Facile: un utente bloccato non toglie righe con
  **Elimina** di [Gestione ordini](../moduli/facilets/gestione-ordini.md) né
  con **Elimina riga** di [Ordini in
  lavorazione](../moduli/facilets/ordini-in-lavorazione.md). Il blocco segue
  l'utente collegato, anche dopo **Cambia operatore**.

Corretti, insieme, i difetti che si vedevano a video:

- **Inserimento ordini:** la riga va nell'ordine aperto del cliente anche quando
  è già emesso: l'ordine si riapre e si riemette, invece di aprirne uno nuovo.
- **Inserimento ordini:** l'avviso *Q.ta difforme dalla media !* confronta la
  quantità con **colli × peso medio di un collo**; prima la confrontava con il
  peso di un collo solo.
- **Inserimento ordini:** le partite del fornitore sono solo quelle dell'anno
  di lavoro, come gli articoli; le foto degli articoli della partita si vedono;
  l'origine presa dalla terza classificazione dell'articolo è quella giusta.
- **Riga ordine:** l'origine scelta si salva come origine; prima su c-tree
  finiva su un'altra tabella e su PostgreSQL si perdeva.
- **Input veloce:** premendo ++f2++ subito dopo aver scritto l'articolo si
  salvava una riga senza articolo. Ora l'articolo si controlla sempre, e un
  codice che non esiste dà *Attenzione! Articolo Inesistente*.
- **Pesatura:** la tara di un imballo pesato in grammi era moltiplicata per
  mille invece che divisa, e anche ettogrammi, quintali e tonnellate davano una
  tara sbagliata: ora 1 hg è 0,1 kg, 1 quintale 100 kg e 1 tonnellata 1.000 kg; il carico confermato riportava il numero dell'ordine
  al posto della sua data; uscendo senza confermare restava un carico vuoto.
- **Carico ordini:** il rosso e il grassetto delle righe ricevute in parte
  finivano sull'ultima riga dell'elenco; ora sono sulla riga giusta. Un ordine
  ricevuto per intero, o anche di più, è **Ricevuto** e non **In parte**.
- **Ordini in lavorazione:** dopo aver tolto una riga, i colori delle righe
  rimaste erano quelli della riga tolta. Ora sono i loro.
- **Gli ordini dei clienti restano sempre emessi, e la giacenza cala sempre.**
  L'[Input veloce](../moduli/facilets/input-veloce.md) lasciava salvato
  l'ordine del giorno se era salvato; **F4 - Nuovo ordine** di [Gestione
  ordini](../moduli/facilets/gestione-ordini.md), uscendo senza righe,
  lasciava un ordine vuoto, che ora si cancella (come l'ordine nuovo la cui
  prima riga non si salva); togliendo una riga, una riga non più trovata o un
  errore a metà potevano lasciare salvato un ordine emesso, cioè senza scalare
  la giacenza. Ora un ordine riaperto da FacileTS torna sempre **Emesso**; un
  ordine salvato, magari in modifica in Facile, non si emette uscendo senza
  salvare. In
  Gestione ordini e in [Ordini in
  lavorazione](../moduli/facilets/ordini-in-lavorazione.md) l'ordine resta
  emesso mentre la riga è aperta e si riapre solo al salvataggio. Se
  l'emissione non riesce, l'avviso *L'ordine n. …/… non è stato emesso: la
  giacenza non è aggiornata* lo dice.
- **Un doppio tocco non ripete più il comando.** Su **F4 - Pallet** e **F5 -
  Colli** della [pesatura](../moduli/facilets/pesatura.md) stampava due volte
  le etichette, su **F2 - Pesa e carica** poteva aprire due pesature della
  stessa riga, su un riquadro della pagina iniziale due funzioni una sopra
  l'altra. Ora i tasti che aprono una finestra, stampano o registrano
  ignorano il secondo tocco finché il primo non ha finito.

**[Barra nuova nei riquadri di testo formattato](../introduzione/interfaccia.md#il-riquadro-di-testo-formattato).**
Le note, il testo delle email e gli altri riquadri di scrittura hanno una
barra dei comandi nuova, con le stesse icone e gli stessi colori del resto
del programma, leggibile anche sugli schermi ingranditi. In più rispetto a
prima ci sono **Inserisci tabella** e **Inserisci immagine**; non ci sono più
la casella degli stili e i pulsanti di data e numero di pagina.

**[Barra nuova nell'anteprima di stampa](../introduzione/interfaccia.md#lanteprima-di-stampa).**
L'anteprima di stampa ha una barra dei comandi nuova, con le stesse icone e
gli stessi colori del resto del programma e leggibile sugli schermi
ingranditi: **Stampa**, **Esporta**, **Aggiorna**, albero dei gruppi,
pagine con «pagina n di m», zoom, ricerca del testo ed **Esci**. **Aggiorna**
ora conserva le intestazioni della stampa (ditta, agente e gli altri testi
che dipendono dalle scelte fatte), che prima sparivano dopo l'aggiornamento.

**[Trasferire merce e partite fra depositi](../moduli/versioni/ortofrutta/trasferimenti-fra-depositi.md).**
La merce si sposta da un deposito all'altro della ditta, per esempio fra la
sede e il mercato, con un DDT intestato alla società stessa: la destinazione
del DDT porta la causale di trasferimento, il DDT scarica il deposito di
partenza e carica quello di arrivo, e non va in fattura. La pagina nuova
spiega la configurazione come un elenco da spuntare: il deposito, le tre
causali di magazzino con **Movimentazione Interna**, la causale di trasporto
esclusa dalla fatturazione differita, il cliente con le due destinazioni e
l'utente del mercato. **Solo Ortofrutta**, la partita segue la merce: tiene il
numero e l'etichetta, si vende al mercato come in sede (la vendita al banco
accetta la partita arrivata con il trasferimento), e la
[Scheda Riepilogo Partita](../moduli/versioni/ortofrutta/partite.md#la-partita-su-piu-depositi)
ha la tendina **Deposito**: con `TUTTI` la partita intera, con un deposito
solo quella parte, con la colonna **Trasferiti**. Il dettaglio della partita
segue la tendina e mostra ogni trasferimento su una riga azzurra, senza prezzi,
con il deposito di partenza e quello di arrivo; con `TUTTI` ha la colonna
**Deposito**, e in fondo i totali **VENDUTO** e **TRASFERITI**. I totali della
partita contano le vendite di tutti i depositi. La [Chiusura Vendita](../moduli/versioni/ortofrutta/chiusura-vendita.md#le-partite-su-piu-depositi)
conta le vendite di tutti i depositi, chiude la partita quando è finita
ovunque e alla fine elenca le partite chiuse con un deposito in negativo. Nella
scheda **Partite** dell'articolo una partita trasferita compare una volta sola,
e **Valorizza** del carico merci conta le vendite di tutti i depositi.

**[La causale di magazzino sulle destinazioni](../moduli/anagrafiche/destinazioni-diverse.md#dare-a-una-destinazione-la-sua-causale-di-magazzino).**
Le destinazioni dei clienti hanno il campo **Causale Magaz. DDT**, con la
ricerca su ++f10++, barra spaziatrice e doppio clic. Sui DDT la causale di magazzino è quella della
destinazione, se ne ha una, poi quella del cliente, poi quella delle vendite
della ditta; cambiando la destinazione sul documento la causale si aggiorna.
Vale nei documenti di vendita e nei DDT della vendita al banco. Una causale
usata da una destinazione non si può cancellare: il messaggio dice quale
destinazione la usa.

**[Clienti e fornitori da Excel .xlsx](../moduli/utility/manutenzione-archivi.md#importare-clienti-o-fornitori-da-un-foglio-excel).**
**Utility ▸ Importa** legge clienti e fornitori sia dai file `.xlsx` sia dai
`.xls`. Ci sono colonne nuove: `NAZIONE` (il codice o la descrizione della
nazione) per tutti e due, `COMMISSIONE`, `COMMISSIONE2` e `REGIME` per i
fornitori. Le date (nascita e acquisizione dei clienti) si leggono anche
scritte come testo giorno/mese/anno. Il manuale ha ora la tabella delle
colonne di questi due archivi.

### Miglioramenti

**[Ricezione di fatture, D.D.T. e ordini da file](../moduli/vendite/esporta-duplica-documenti.md#quando-un-documento-non-entra).**
La ricezione dei documenti dal server FTP, da file e da un'altra installazione
funziona ora anche sugli archivi **PostgreSQL**. Ogni documento entra per intero
o non entra affatto: se uno ha un errore gli altri entrano lo stesso, e il file
non va perso ma passa nella cartella `in\errori`, da cui si riprova. Alla fine
un riepilogo dice quanti documenti sono stati ricevuti, quali no e perché. Un
file incompleto o rovinato viene riconosciuto prima di toccare l'archivio. Le
matricole dei documenti già emessi, che prima andavano perse, ora entrano.

**Vuoti: la griglia mostra più righe.** **Solo Bevande e Ortofrutta.** La
maschera dove si scrivono i vuoti consegnati e resi è più alta: si vedono
circa 20 contenitori invece di 12, senza scorrere.

**[Scelta della ditta](../introduzione/primo-accesso.md).** All'avvio, in
**Cambio Ditta** e in **Seleziona Archivio** l'elenco delle ditte serve solo a
scegliere: si cerca per codice o per inizio della descrizione. Per inserire o
modificare una ditta si usa [Archivi ▸ Ditte](../moduli/anagrafiche/ditte.md).
In una sessione di importazione da c-tree il Cambio Ditta non è disponibile:
un'altra ditta si importa riavviando Facile.

**[Assistenza: un articolo con dati errati non ferma più le procedure](../moduli/utility/assistenza.md#controlli-e-messaggi).**
Inversione della modalità IVA, gruppi e sottogruppi da tabella, troncamento
delle descrizioni e azzeramento della commissione proseguono con gli altri
articoli. Alla fine dicono quanti record non sono stati aggiornati e il motivo
del primo.

**[Installazione: quasi mai il riavvio del computer](../introduzione/aggiornamenti.md#installare-a-mano).**
Prima di sostituire i file il programma di installazione dice quali programmi
vanno chiusi e chi li ha aperti, e riprende da solo appena sono chiusi. Poi
ferma i servizi di Facile, mostrando l'attesa, e alla fine li riavvia, anche se
annulli.

**[Installazione: schermate nuove](../introduzione/aggiornamenti.md#installare-a-mano).**
Il programma di installazione ha i colori e il logo della finestra di accesso e
testi più semplici. La prima schermata dice se Facile viene installato o
aggiornato, e da quale versione a quale; durante l'installazione si legge quale
componente o file è in corso; l'ultima riporta la versione installata
e, con **Apri Facile**, apre subito il programma.

**[Logo di Facile più leggibile](../introduzione/primo-accesso.md#la-finestra-di-accesso).**
Nella finestra di accesso e nella pagina iniziale il logo è blu: quello di prima
sfumava verso il bianco e sul fondo chiaro si vedeva poco.

**[Aggiornamento degli archivi: arriva in fondo anche con altri computer collegati](../introduzione/primo-accesso.md#se-altri-computer-restano-collegati).**
**Solo archivi non SQL.** Bastava un utente rimasto collegato, una richiesta da
Facile Next o un lavoro automatico perché alcune tabelle restassero da
aggiornare. Ora, quando confermi l'aggiornamento o lanci **Aggiorna Catalogo
Dati**, le tabelle occupate vengono bloccate per il tempo che serve e aggiornate
lo stesso. Chi è collegato può ricevere un errore e perdere ciò che sta salvando:
Facile lo dice prima di cominciare. I nuovi tentativi automatici all'avvio non
bloccano nessuno.

**[Messaggi chiari durante l'aggiornamento degli archivi](../introduzione/finestra-errori.md#se-un-altro-computer-sta-aggiornando-gli-archivi).**
Chi sta lavorando mentre un altro computer aggiorna gli archivi non vede più un
errore tecnico: Facile e Facile Next spiegano che cosa succede e se l'ultima
operazione va controllata o ripetuta.

**Facile Tabacchi su PostgreSQL: l'archivio nuovo parte già pronto.**
**Solo Tabacchi.** Creando un archivio nuovo su PostgreSQL, Facile Tabacchi
lo riempie con le stesse tabelle dell'archivio di partenza su FairCom:
articoli dei tabacchi con codici a barre e listini, il fornitore, le
causali, il piano dei conti e la ditta con **Abilita tabacchi** già acceso.
Prima su PostgreSQL l'archivio nuovo partiva con le sole tabelle di base
dello standard.

**Facile Hospitality su PostgreSQL: l'archivio nuovo parte già pronto.**
**Solo Hospitality.** Creando un archivio nuovo su PostgreSQL si trovano già
camere, tipologie, trattamenti, addebiti, stagionalità e un listino di
esempio, da adattare al proprio albergo.

**[Stampe delle partite per deposito](../moduli/versioni/ortofrutta/estratti-e-schede.md).**
**Solo Ortofrutta.** Estratto Vendita, Estratto Vendita Fornitore, Schede
Rimanenze e Utile da conferimento hanno il campo **Deposito**; i trasferimenti
fra depositi non compaiono più fra le vendite dell'Estratto Vendita e non
maturano provvigione nella Scheda Provvigioni Periodo.

**[Unità di misura: kg e pezzi per i report](../moduli/magazzino/unita-di-misura.md#campi).**
**Solo Ortofrutta.** Due campi nuovi, **Kg per Unità** e **Conta nei Pezzi**,
permettono ai report dei documenti di riportare il totale dei kg netti e dei
pezzi della sola merce, senza pedane e imballi.

**[FacileTS lavora sul deposito e sul registro dell'utente](../moduli/facilets/avvio.md#il-file-di-configurazione).**
FacileTS usa il **Deposito** e il **Registro** dell'utente di Facile con cui
entra la postazione, come Facile; senza, quelli della ditta. Gli articoli e le
partite mostrano i colli disponibili nel deposito dell'operatore, comprese le
partite arrivate con un trasferimento, e le righe degli ordini nascono su quel
deposito. Corretto anche il conteggio dei colli delle partite nella riga
ordine, che contava come carico le causali che non muovono la giacenza.

**[Clienti](../moduli/anagrafiche/anagrafica-clienti.md#ritrovare-e-modificare-un-cliente) e [Fornitori](../moduli/anagrafiche/anagrafica-fornitori.md#ritrovare-e-modificare-un-fornitore): Modifica parte dall'elenco.**
Come per gli articoli, **Archivi ▸ Clienti ▸ Modifica** e **Archivi ▸
Fornitori ▸ Modifica** aprono prima l'elenco di ricerca, grande quasi quanto
la finestra di Facile, invece della scheda dell'ultimo inserito. Da lì
**F2 - OK** carica nella scheda il cliente o il fornitore scelto, **F3 -
Nuovo** ne inserisce uno nuovo e **F4 - Modifica** apre quello della riga
senza chiudere l'elenco. Lo stesso vale per i riquadri **Clienti** e
**Fornitori** della pagina iniziale.

**Campo nuovo e archivio non aggiornato: un messaggio che dice cosa fare.** Se il
programma usa un campo aggiunto in questa versione e l'archivio non lo ha ancora,
al posto dell'errore tecnico «Field ... not found» compare un avviso con il nome
del campo. Sugli archivi PostgreSQL chiede di accedere di nuovo spuntando
**[Crea/Aggiorna Database](../introduzione/primo-accesso.md#controlli-e-messaggi)**;
sugli archivi c-tree di eseguire **[Aggiorna Catalogo Dati](../moduli/utility/manutenzione-archivi.md#controlli-e-messaggi)**
con gli altri utenti fuori dal programma. L'errore tecnico resta nel registro
degli errori per l'assistenza.

**Righe delle griglie più alte.** Le griglie che avevano le righe più basse
di quella standard ora la raggiungono, così il testo non resta schiacciato:
gli elenchi di clienti e fornitori, per esempio, sono più leggibili.

**[Analisi Multidimensionale in Excel](../moduli/analisi-dati/analisi-vendite.md#analizzare-le-vendite-in-excel).**
**Menu ▸ Analisi Dati ▸ Analisi Multidimensionale** non apre più il cubo dentro
Facile: esporta i movimenti di vendita in un file Excel, una riga per
movimento, e lo apre. Il foglio è già una tabella di Excel, pronta per
**Inserisci ▸ Tabella pivot**, con le stesse dimensioni di prima, la data
divisa in anno, trimestre, mese, settimana e giorno, e le misure quantità,
importo, costo e il nuovo **margine** in euro. La domanda sull'anno resta
la stessa: **Sì** l'anno corrente, **No** anche quello precedente.

**[Vendita al banco: le foto riempiono i tasti articolo](../moduli/vendite/vendita-al-banco.md#la-maschera).**
Nel POS touchscreen la foto dell'articolo occupa tutto il tasto, senza
deformarsi, e la descrizione le sta sopra in bianco su una fascia sfumata, al
massimo su due righe, come nella cassa di RistoFacile. Le immagini PNG con
parti trasparenti lasciano vedere il colore del tasto.

**[Energy: le maschere lavorano in SQL](../moduli/versioni/energy/index.md).**
**Solo Energy.** Le maschere del modulo Energy (le tabelle e i loro elenchi di
ricerca, i movimenti, i flussi per l'Agenzia delle Dogane, i riepiloghi di
accise, crediti e ravvedimenti, il controllo delle giacenze, la variazione del
codice prodotto e i corrispettivi in XML) leggono e scrivono l'archivio in SQL,
come il resto di Facile, e funzionano anche sugli archivi PostgreSQL. I file
dei flussi restano quelli di prima, carattere per carattere. Le
[importazioni dai fogli dell'Agenzia](../moduli/versioni/energy/tabelle.md#come-funziona-limportazione)
leggono direttamente i file `.xlsx`, che la finestra di scelta propone per
primi.

**[Ricalcolo Saldi Contabili più veloce](../moduli/utility/manutenzione-archivi.md).**
**Utility ▸ Ricalcolo Saldi Contabili** non riscrive più i movimenti uno per uno:
somma le righe e le testate di prima nota dell'anno e scrive una sola volta
ogni saldo. Su un anno di circa 7.600 movimenti è passato da quasi un'ora a meno
di quattro minuti. Il ricalcolo è un'operazione unica: se si interrompe,
restano i saldi di prima. Nella versione Studio gli avvisi sui movimenti che
non si possono aggiornare non fermano più l'elaborazione, ma si vedono tutti
insieme alla fine.

**[Importazione degli archivi da c-tree a PostgreSQL più veloce](../introduzione/primo-accesso.md).**
L'importazione scrive le righe in modo più diretto e, nelle tabelle più grandi,
prepara una volta sola la scrittura di ogni tabella invece di rifarla a ogni
riga: movimenti di magazzino, documenti e loro righe, prima nota con le righe
IVA, articoli con contatori, barcode, ubicazioni, assortimenti, codici fornitore
e listini fornitori, clienti, fornitori, destinazioni, comuni, tabelle, listini
e variazioni di listino, scadenze, distinte di incasso e di pagamento, totali
dei conti, dell'IVA e degli agenti, provvigioni, scontrini, righe delle
promozioni, picking. Su un archivio di prova di circa 365.000 righe è passata da
22 a 13 minuti. I dati importati e le righe scartate sono gli stessi di prima.
Durante l'importazione di queste tabelle la finestra di attesa mostra quante
righe sono state importate sul totale, per esempio «Importazione Articoli
[ 52.000 di 105.874 ]...», e quante sono state scartate, se ce ne sono.

**[Studio: le procedure personali lavorano in SQL](../moduli/versioni/procedure-personali/titoli-e-analisi.md).**
**Solo Studio.** Titoli e gestione dei titoli scaduti, sospesi e anticipazioni
varie, incassi e rettifiche di clienti e fornitori, incassi con emissione
fattura, analisi cassa e banche con il riepilogo del giorno, registrazione dei
crediti, addebiti mensili, generazione e rimozione dei sottoconti annuali,
riporti annuali dei clienti, variazione dei sottoconti e stampa selettiva dei
clienti leggono e scrivono l'archivio in SQL, come il resto di Facile, e
funzionano anche sugli archivi PostgreSQL. Gli importi che **Analisi Cassa e
Banche** ripropone (saldo accantonamenti e debito TFR) restano quelli
dell'ultima analisi della ditta e dell'anno, anche dopo l'aggiornamento.

**Ricerca articoli dai documenti: descrizione, fornitore ed elenchi lunghi.**
Nella ricerca che si apre col comando **Articoli** di un
[documento](../moduli/vendite/documento-di-vendita.md), e da carichi e
promozioni, la **Descrizione** scritta senza caratteri jolly trova gli articoli
che *cominciano* con quel testo: prima trovava solo quelli con la descrizione
identica (`COCA` non trovava `COCA COLA`). Sugli archivi PostgreSQL la
**Descrizione** trova invece le parole in qualunque punto delle due righe,
ignorando punti, spazi e simboli (`rochas edt` trova
`MADAME ROCHAS EDT 100 ML VAPO`), e lo stesso vale per la descrizione del
**Fornitore**. **Solo Articoli con Esistenza Positiva** è molto più veloce sugli
archivi grandi. Quando gli articoli che rispondono alla ricerca sono più di
2.000, si vedono i primi 2.000 in ordine di descrizione e sotto l'elenco compare
*Mostrati i primi 2.000 articoli: restringi la ricerca per vederli tutti.*

**Cerca Clienti, [Cerca articoli](../moduli/anagrafiche/cerca-articoli.md#scorrere-lelenco)
e Cerca Fornitori veloci anche sugli archivi grandi.** I tre elenchi non leggono
più tutto l'archivio: leggono le righe vicine a quella che guardi e aggiungono
le altre mentre scorri, così si aprono e si muovono subito anche con centinaia
di migliaia di clienti o articoli, su c-tree come su PostgreSQL. Su un archivio
c-tree di 160.000 articoli, **Archivi ▸ Articoli ▸ Modifica** impiegava alcuni
minuti prima di aprire l'elenco: ora si apre subito. La barra di
scorrimento indica a che punto dell'archivio sei e, trascinata, porta a quel
punto; il numero di ogni riga è la sua posizione nell'elenco, stimata (con una
tilde davanti) dopo un salto a metà di un archivio grande; ++ctrl+home++ e ++ctrl+end++ vanno
al primo e all'ultimo record. Ogni campo di ricerca ora restringe l'elenco
anche sugli archivi c-tree (il **Codice** si posiziona e basta), e dopo
**F3 - Nuovo** o **F4 - Modifica** l'elenco torna completo sul record inserito o
modificato. Sugli archivi PostgreSQL la **Descrizione** di clienti, articoli e
fornitori trova le parole in qualunque punto e in qualunque ordine, ignorando
punti, spazi e simboli: `comedil` trova `CO.M.EDIL SRL`, `rsa capizzi` trova
`R.S.A. S.A.S. DI CAPIZZI`, `termique kera` trova
`KERA CHROMA ABSOLU TERMIQUE REGENERANT`. La casella
**Ricerca Clienti, Articoli e Fornitori Classica** delle
[Impostazioni Postazione](../moduli/utility/impostazioni-postazione.md) riporta
gli elenchi a come erano prima.

**[Ditte](../moduli/anagrafiche/ditte.md#controlli-e-messaggi): avviso su «Prezzi Ivati».**
Un archivio è tutto a prezzi ivati o tutto a prezzi netti: gli articoli nuovi
prendono l'impostazione della ditta. Cambiando **Prezzi Ivati** in una ditta
che ha già articoli, ora il programma avvisa che i prezzi già registrati
(articoli, listini e movimenti) non vengono convertiti e chiede conferma; la
risposta preimpostata è **No**, che lascia il valore di prima. L'avviso c'è
anche in Facile Next.

**Elenchi e ricerche di Facile Next più leggeri.** Aprire un elenco o una
maschera di ricerca mandava al server due o tre richieste uguali, e alcune
ricerche chiuse (sottogruppi, carichi, fatture, DDT, preventivi, pro forma,
prima nota) leggevano i dati anche senza essere aperte, a ogni apertura della
scheda che le contiene. Gli elenchi rimasti aperti in un'altra linguetta
rileggevano a ogni cambio della pagina. Ora ogni apertura fa una lettura sola,
e le ricerche e le linguette nascoste leggono solo quando tornano a vista.

**[DDT con una causale interna: si emettono solo esclusi dalla fatturazione](../moduli/vendite/documento-di-vendita.md#quando-si-salva-si-stampa-o-si-invia).**
Un DDT la cui causale di magazzino ha **Movimentazione Interna** non è una
vendita: ora si emette solo se la **Caus. Trasporto** del piede ha **Escludi
da Fatturazione Differita**; altrimenti resta salvato e il messaggio *La
causale di magazzino è un movimento interno: il DDT si emette solo con una
causale di trasporto esclusa dalla fatturazione differita.* dice cosa fare.
Vale in tutte le versioni e **anche per i DDT di conto lavorazione già in
uso**: chi li emette con una causale di trasporto qualunque deve prepararne
una con **Escludi da Fatturazione Differita** (vedi
[Note, aspetto e causali di trasporto](../moduli/altre-tabelle/note-aspetto-trasporto.md)).
Sulle righe di un DDT di trasferimento Facile avvisa se il deposito della riga
è quello di arrivo e, **solo Ortofrutta**, se mancano i colli.

**[Causali di magazzino: avvisi sui trasferimenti](../moduli/magazzino/causali-magazzino.md#controlli-e-messaggi).**
**Solo Ortofrutta.** Salvando una causale con deposito di arrivo e causale collegata senza
**Movimentazione Interna**, Facile avvisa che le partite non riconosceranno il
trasferimento e chiede se salvarla lo stesso (preimpostato **No**); se manca
sulla causale collegata, propone di spuntarla. La pagina spiega ora che cosa
fa la casella e corregge la procedura per creare le causali di trasferimento.

**[Il deposito dell'utente vale per tutte le righe nuove dei documenti](../moduli/anagrafiche/utenti.md#come-lavora).**
Il **Deposito** della scheda dell'utente era proposto solo sulle righe
scritte a mano; le righe prese con **F7 - Dati** (lettori, palmari, fogli
Excel, ricerca articoli, fattura XML), la ricerca dell'articolo nella riga e
il DDT dagli ordini usavano il deposito della ditta. Ora usano tutte quello
dell'utente, se ne ha uno. Chi ha già un deposito sull'utente vede cambiare il
deposito proposto in questi casi.

**[Schede Rimanenze per deposito](../moduli/versioni/ortofrutta/estratti-e-schede.md#schede-rimanenze).**
**Solo Ortofrutta.** Le rimanenze contano le vendite di tutti i depositi, e
per una partita trasferita il ricalcolo scrive una rimanenza per ogni deposito
che ha ancora merce.

**[Bilance Zenith: ingredienti su righe da 50 caratteri](../moduli/casse-bilance/bilance.md#note).**
Gli ingredienti arrivano alla bilancia divisi in righe di al massimo 50
caratteri, con l'a capo fra una parola e l'altra e rispettando gli a capo
scritti in anagrafica. Le righe sono fino a nove, mentre prima il testo si
fermava a 192 caratteri; se non basta, a fine invio Facile elenca gli articoli
da accorciare. Per stamparle tutte, le nove righe vanno previste in Zenith
System e nel formato dell'etichetta: la pagina riporta le posizioni. Il primo
invio delle variazioni dopo l'aggiornamento rimanda gli articoli con
ingredienti.

### Correzioni

**PostgreSQL: il programma non resta più fermo su un record occupato.** Solo con
archivi **PostgreSQL**. Se un altro posto di lavoro teneva occupato un record, chi
salvava poteva restare in attesa senza limite, con il programma che sembrava
bloccato. Ora dopo circa un minuto il salvataggio si ferma con il messaggio *«E'
stato riscontrato un errore di deadlock!»* e si può ripetere, come già succedeva
con gli archivi c-tree.

**[Contabilizza in Facile Hotel: proposto tutto l'anno](../moduli/vendite/contabilizzazione-documenti.md).** **Solo Hotel.**
In **Contabilizza** le due date proponevano entrambe il giorno dell'ultimo
documento, e confermando restavano fuori quelli precedenti. Ora vanno dal primo
all'ultimo documento dell'anno, come nelle altre versioni.

**[Note di debito dei fornitori: scadenze con il segno giusto](../moduli/contabilita/fatture-elettroniche-passive.md).**
Contabilizzando una nota di debito elettronica (TD05), le scadenze indicate nel
documento venivano scritte in negativo, come per una nota di credito. Ora sono
positive, come l'importo da pagare.

**[Enasarco: il contributo si ferma al massimale](../moduli/anagrafiche/ditte.md).**
La fattura che superava il massimale Enasarco tratteneva il contributo per
intero, senza contare quello già maturato nell'anno. Ora trattiene solo quanto
manca al massimale e non serve più dividerla in due.

**[Fatture elettroniche: il filtro rispetta il periodo](../moduli/contabilita/fatture-elettroniche-passive.md).**
Scegliendo un periodo con **Filtra**, nelle fatture elettroniche passive e
attive, l'elenco aggiungeva comunque quelle scaricate negli ultimi sette giorni.
Ora mostra solo il periodo scelto. All'apertura non cambia nulla: ultimi
quindici giorni più le ultime arrivate. Il pulsante nuovo **Togli Filtro**, nella
stessa finestra, riporta l'elenco com'era all'apertura.

**[Fatture elettroniche dell'anno passato](../moduli/utility/esercizi-e-chiusure.md).** **Solo FairCom c-tree.**
Creato il nuovo esercizio, tornando sull'anno precedente l'esportazione della
fattura elettronica si fermava con *Il record richiesto non è presente in
archivio.*, e lo stesso poteva succedere con altre operazioni che leggono i dati
della ditta. Ora Facile se ne accorge quando apri l'anno passato e sistema il
catalogo da solo.

**[Esportazione dei documenti: il messaggio dice cosa manca](../moduli/vendite/esporta-duplica-documenti.md#controlli-e-messaggi).**
Se un codice del documento non esiste più in archivio, l'esportazione non dice
più solo *Il record richiesto non è presente in archivio.*: indica quale codice
manca, in quale documento e, per le righe, il numero della riga e l'articolo. In fondo
spiega cosa fare.

**[Reso vuoti: la fattura proposta](../moduli/versioni/cauzioni-vuoti.md).** **Solo Bevande e Ortofrutta.** Dopo un
reso registrato su una fattura vecchia, la maschera **Reso Vuoti** riproponeva
quella e non l'ultima emessa al cliente. Ora propone sempre la più recente; se
la elimini o la annulli, propone la precedente. I clienti che hanno già la
fattura sbagliata tornano a posto con il primo documento nuovo che contiene
quei vuoti.

**[Vuoti: annullare una fattura con un reso](../moduli/versioni/cauzioni-vuoti.md).** **Solo Bevande e Ortofrutta.**
Annullando o eliminando una fattura su cui era registrato un reso, il reso
restava fra i movimenti dei vuoti: quella fattura poteva essere riproposta e,
riemettendola, i conti dei vuoti potevano non tornare. Ora il movimento si
toglie per intero. Se riemetti la fattura, il programma avvisa che ha già
dei resi e chiede se riportarli nel saldo o emetterla senza. Le fatture
duplicate non si portano più dietro i resi dell'originale, e i loro totali
sono già quelli giusti.

**[Ultimo pulsante tagliato nella barra dei documenti](../moduli/vendite/documento-di-vendita.md).**
Con i lotti attivi e lo schermo al 100%, in modifica di fatture e DDT il
pulsante **Annulla**, l'ultimo della barra, usciva in parte dal bordo della
maschera. Ora la maschera si allarga di quel poco che serve. La correzione vale
per tutte le maschere con la barra dei comandi.

**[Copia delle impostazioni in una ditta nuova](../moduli/anagrafiche/ditte.md).**
**Solo FairCom c-tree.** Alla fine della copia, o rinunciando, compariva
*Errore n. 125 - C-Tree Plus gia inizializzato*. Non succede più.

**Operazioni automatiche.** **Solo PostgreSQL.** Con una ditta che non esiste
Facile si chiudeva con un errore di Windows. Ora scrive il motivo nel registro
dell'operazione.

**[Seleziona Archivio](../moduli/utility/esercizi-e-chiusure.md).** **Solo
PostgreSQL.** Il comando chiudeva gli archivi e poi non riusciva a riaprirli.
Ora dice di chiudere Facile e scegliere l'archivio nella maschera di accesso.

**[Operatore dell'utente](../moduli/anagrafiche/utenti.md).** **Solo
PostgreSQL.** Aprendo il Pos Touchscreen, l'operatore indicato nella scheda
dell'utente non veniva riconosciuto. Ora viene preso da solo, come con FairCom
c-tree.

**[Bilancio di Verifica](../moduli/contabilita/stampe-contabili.md#bilancio-di-verifica).**
Un utente legato a una sezione poteva stampare il bilancio di tutte. Ora trova
la sua sezione già compilata e bloccata, come nelle altre stampe contabili.

**[Assortimento Depositi](../moduli/anagrafiche/scorte-e-assortimento.md#assortimento-depositi).**
Dopo aver aperto un articolo dalla griglia, la sua riga spariva dall'elenco. Ora
resta al suo posto e si aggiorna con le modifiche fatte.

**[Movimenti di Magazzino](../moduli/magazzino/movimenti-magazzino.md).** Digitando
il codice dell'articolo, i campi *Listino 2* e *Listino 3* mostravano il prezzo
del listino 1, che veniva anche proposto come prezzo ai clienti con quei
listini. Ora ogni listino mostra e propone il suo prezzo.

**Bordo dei campi.** Con lo schermo ingrandito alcuni campi, come il codice e la
descrizione dell'articolo nei movimenti, avevano un bordo diverso dagli altri.

**[Movimenti di Magazzino](../moduli/magazzino/movimenti-magazzino.md).** Con
*Prec.* e *Succ.* si scorre l'elenco più velocemente, soprattutto per agente,
numero documento, numero fattura, causale, cliente e fornitore. Su PostgreSQL,
nell'ordine per agente, si saltavano i movimenti senza agente: ora ci sono tutti.
Arrivati al primo o all'ultimo movimento la maschera non si chiude più: un segnale
acustico avvisa che l'elenco è finito e la scheda resta sul movimento in vista.

**[Clienti](../moduli/anagrafiche/anagrafica-clienti.md).** Anche qui *Prec.* sul
primo cliente e *Succ.* sull'ultimo non chiudono più la maschera: un segnale
acustico avvisa che l'elenco è finito e la scheda resta aperta.

**[Articoli](../moduli/anagrafiche/anagrafica-articoli.md).** Su PostgreSQL *Prec.* e *Succ.* saltavano gli articoli senza
valore quando si scorreva per stagione, marchio, fornitore o categoria. Ora si
vedono tutti.

**[Vendita al banco](../moduli/vendite/vendita-al-banco.md).** Nell'elenco dei
premi le frecce su e giù scorrono correttamente gli articoli.

**[Documento di vendita](../moduli/vendite/documento-di-vendita.md).** I documenti
si aprono in modifica anche quando il registro predefinito dell'utente non ne ha
ancora nessuno.

**[Impostazione Dati Web](../moduli/anagrafiche/impostazione-dati-web.md).** Se si
annulla la scelta del deposito, la maschera non si apre (prima si apriva senza deposito). *Prec.* e *Succ.*
seguono lo stesso ordine su tutti gli archivi e passano solo sugli articoli che
l'utente può vedere.

**[Acquisizione Variazioni GDA Retail](../moduli/trasferimenti/ricezione-dati.md).**
L'acquisizione si fermava sempre con il messaggio *Deposito attivo non impostato
o non valido !*, anche con il deposito impostato correttamente.

**[Esportazioni per tracciato](../moduli/trasferimenti/esportazione-documenti.md).**
Le esportazioni di documenti, sellout, inventari e anagrafiche per centrali e
fornitori sono state riscritte e i sellout su molti movimenti sono più rapidi.
Nel farlo sono stati corretti alcuni tracciati:

- **Flormar - Proserpina**: il sellout diceva sempre che non c'erano vendite da
  esportare, e l'inventario non riportava il codice a barre dell'articolo;
- **Canon Context**: nell'inventario mancava il marchio dell'articolo;
- **Mantua**: alcune posizioni che dovevano restare vuote contenevano caratteri
  casuali;
- **Kraft**, **Mauri**, **Sicily Food** e **Granarolo**: il file restava
  occupato finché non si chiudeva Facile;
- **Excel Italstudio**: l'avviso sui dati fiscali mancanti compare solo quando
  il cliente non ha né il codice fiscale né la partita IVA.

**[Invio di ordini e incassi al server](../moduli/ordini/scambio-ordini.md).**
Con gli incassi selezionati, le distinte non venivano lette correttamente. Ora
vengono mandate con le loro righe.

**[Sottoconto della banca](../moduli/contabilita/banche.md).** La maschera Banche
mostrava sempre zero nel sottoconto e, registrando una modifica, lo cancellava.
Ora il sottoconto viene letto e conservato. Conviene controllare le banche
modificate di recente e reinserire il sottoconto dove manca.

**[Password cambiata da Facile Next](../introduzione/primo-accesso.md#controlli-e-messaggi).**
Con gli archivi FairCom c-tree, chi cambia la password da Facile Next può non
riuscire più a entrare in Facile, perché il server conserva quella precedente.
Ora il messaggio *Password non Valida.* lo spiega e dice come rimediare: basta
che un amministratore apra l'utente e lo salvi.

**[Documenti con totale negativo in prima nota](../moduli/contabilita/causali-contabili.md).**
Una ricevuta o una fattura con il totale sotto zero veniva contabilizzata come
se fosse positiva: il credito aumentava invece di diminuire. Ora gli importi con
il segno contrario a quello del documento passano dal dare all'avere, o
viceversa, anche quando è negativa una sola aliquota. Le registrazioni già fatte
restano come sono.

**[IVA in reverse charge su più righe](../moduli/contabilita/causali-contabili.md).**
Nella contabilizzazione di un documento con più aliquote in reverse charge
veniva sommata sempre l'imposta della prima riga. Ora ogni riga conta con la
sua.

**[Incassa, Paga e Contabilizza Effetti](../moduli/scadenze/gestione-scadenze.md).**
Chiudendo con **Esci** la richiesta della data, la scadenza risultava pagata
senza la registrazione di prima nota: ora resta da pagare. Con una causale a più
casse l'importo finiva su tutte e la registrazione non quadrava: ora va su un
conto solo per parte. La registrazione, poi, prende la sezione della scadenza e
non sempre la 1.

**[Eliminare un carico con righe su PostgreSQL](../moduli/magazzino/carico-merci.md#note).**
Con gli archivi PostgreSQL l'eliminazione di un carico merci con delle righe si
fermava con un errore del database. Ora il carico si elimina, insieme alle
matricole caricate con quelle righe.

**[Matricole](../moduli/magazzino/carico-merci.md#note) caricate o vendute da Facile Next.**
Le matricole registrate dal programma web avevano quantità zero e non
risultavano in magazzino. Ora contano come quelle registrate da Facile. I
movimenti già registrati dal web restano come sono.

**[Maturato dell'agente: una quota per ogni incasso](../moduli/anagrafiche/anagrafica-agenti.md#far-maturare-la-provvigione-solo-sullincassato).**
Nelle schede *Mat.* dell'agente un documento a più rate maturava la provvigione
intera a ogni rata incassata, e con **Calcola maturato al saldo** risultava
saldato già alla prima. Ora ogni incasso matura la sua quota (90,00 su tre rate
uguali sono 30,00 a rata), e al saldo la provvigione matura solo quando sono
pagate tutte le scadenze. Con il saldo, poi, si leggono anche le provvigioni dei
documenti diversi dalle fatture, e un incasso o uno scontrino del primo giorno
del mese non compare più anche nel mese prima. Le schede si ricalcolano a ogni
apertura: riaprendo un periodo già liquidato le cifre possono essere più basse.

**[Ricevute fiscali: l'incasso chiude il loro credito](../moduli/scadenze/distinte-incasso-pagamento.md).**
Una ricevuta contabilizzata sui crediti da ricevute, incassata con una distinta,
con **F7 - Incassa** o con **Contabilizza Effetti**, andava in avere al cliente:
restavano aperti il credito da una parte e l'avere dall'altra. Ora si chiude il
conto su cui la ricevuta è contabilizzata. Fatture e registrazioni già fatte non
cambiano. Se la ricevuta è di un altro anno e il suo archivio non si legge, un
avviso dice che l'incasso è andato sul conto del cliente.

**[Computer collegati: solo quelli di questo archivio](../moduli/utility/manutenzione-archivi.md).**
**Solo archivi non SQL.** Prima di aggiornare gli archivi Facile elencava anche
chi lavorava su un altro archivio dello stesso server. Ora compare solo chi sta
usando l'archivio da aggiornare, con il numero dei file aperti in quello.
All'avvio del programma, poi, l'elenco non compariva affatto nella domanda *Vuoi
Aggiornare gli Archivi?*: ora c'è, con l'avviso per chi è collegato.

**[Ordini clienti: barra dei comandi sopra i campi](../moduli/vendite/ordini-clienti.md).**
Sugli schermi con la scala di Windows al 100% e con la gestione dei lotti
attiva, in **Modifica Ordine Cliente** la barra dei comandi andava su tre righe
e copriva l'**Intestatario**. Ora i campi scendono e la maschera si allunga
quanto serve. Vale anche per le altre maschere di dimensione fissa senza
griglia, quando i comandi non stanno nello spazio previsto.

**[Anagrafica articoli: barra dei comandi sopra i campi](../moduli/anagrafiche/anagrafica-articoli.md).**
Sugli schermi con la scala di Windows al 100% la barra dei comandi di
**Modifica Articoli** andava su due righe e copriva **Deposito** e **Codice**.
Ora la maschera è più larga e i comandi stanno tutti su una riga; se dovessero
andare a capo, i campi scendono invece di restare coperti. Le schede **Immagini**
e **Tassonomie**, che in basso restavano tagliate, ora si vedono per intero.

**[Tassonomie: l'elenco si apre subito](../moduli/anagrafiche/anagrafica-articoli.md).**
Con molte tassonomie la scheda **Tassonomie** degli articoli restava ferma per
diversi secondi prima di mostrare l'elenco. Ora si apre subito, e così
**Attribuzione tassonomie** e **Impostazione dati Web**. Sugli archivi
PostgreSQL, inoltre, **Attribuzione tassonomie** mostrava solo una parte degli
elementi: ora ci sono tutti. In tutte e tre le maschere sono tornate visibili le
caselle con cui si collega l'articolo a un elemento o lo si scollega. Nella scheda
**Tassonomie** la spunta dei rami superiori si aggiorna subito.

**[Pagina iniziale: togliere un preferito](../introduzione/interfaccia.md#la-pagina-iniziale).**
Se fra **I miei preferiti** c'era una voce presa dal menu con **+ Aggiungi**, il
tasto destro su un preferito chiudeva il programma, e non si riusciva a toglierlo.
Ora il menu si apre regolarmente. I preferiti hanno inoltre la stellina: un clic
li toglie dalla lista.

**[Fatture e altri documenti: doppio clic su Stampa](../moduli/vendite/documento-di-vendita.md).**
Con due clic ravvicinati su **F7 - Stampa** la stampa partiva due volte e alla
fine compariva l'errore *DBMS API client not set*. Ora, finché la stampa è in
preparazione, la maschera ignora gli altri comandi.

**[Fatture elettroniche: già contabilizzata con lo stesso numero di un altro anno](../moduli/contabilita/fatture-elettroniche-passive.md).**
Una fattura risultava già in prima nota quando lo stesso fornitore ne aveva
una con lo stesso numero dell'anno prima, registrata nell'anno nuovo (per
esempio una fattura del 31 dicembre registrata a gennaio): la riga compariva
come contabilizzata e apriva il movimento dell'altra fattura. Per la stessa
ragione la fattura di dicembre registrata a gennaio non risultava
contabilizzata. Ora il confronto è sull'anno della data del documento. Vale
anche per le fatture elettroniche attive e per l'avviso «E' gia' stato
registrato un documento con lo stesso numero» di **F4 - Contab.** Inoltre
le fatture registrate sul registro acquisti CEE (o, per le attive, sul
registro fatture emesse CEE) non risultavano mai contabilizzate: ora sono
riconosciute.

**[Stampe Ortofrutta su PostgreSQL](../moduli/versioni/ortofrutta/estratti-e-schede.md).**
**Solo Ortofrutta.** Con l'archivio su PostgreSQL Estratto Vendita, Estratto
Vendita Fornitore, Scheda Provvigioni Periodo, Movimentazione Imballaggi e le
note della Scheda Riepilogo Partita potevano mescolare partite e movimenti di
anni diversi con lo stesso numero: ora prendono solo l'anno di lavoro. Le
Schede Rimanenze stampavano anche le rimanenze calcolate in un altro anno alla
stessa data, e il ricalcolo le azzerava: ora restano separate per anno.

**[Scheda Provvigioni Periodo](../moduli/versioni/ortofrutta/estratti-e-schede.md#scheda-provvigioni-periodo).**
**Solo Ortofrutta.** La stampa si interrompeva con «Errore CrystalReport» e non
produceva nulla: ora si stampa di nuovo, con le note di credito delle partite.

- **[Nuovo Esercizio: catalogo dati dell'anno nuovo sempre completo](../moduli/utility/esercizi-e-chiusure.md#note).**
  Sugli archivi non SQL, a fine creazione dell'anno compariva la domanda di
  **Aggiorna Catalogo Dati** («Vuoi ricostruire il catalogo dati di tutte le
  tabelle?»), con **No** preimpostato: così si aggiornavano solo le tabelle
  cambiate, e con **Annulla** nessuna. Ora la domanda non compare e il catalogo
  dell'anno nuovo si rifà su tutte le tabelle. Vale anche per Hotel.

- **[Fattura con un prodotto fiscale preso da un carico dell'anno prima](../moduli/vendite/documento-di-vendita.md).**
  **Solo Fiscali.** Con gli archivi in SQL una fattura che scaricava i fogli da un
  carico fiscale di un anno precedente non si emetteva: il carico si cercava con
  l'anno della fattura e il programma rispondeva «Il record richiesto non è
  presente in archivio.». Ora si
  cerca con l'anno del carico.
- **[Modifica Carichi Fiscali](../moduli/magazzino/carico-merci.md): scorrimento ed eliminazione.**
  **Solo Fiscali.** **F4 - Succ.** passava al carico successivo in ordine di
  codice articolo invece che di anno e numero, saltando carichi; dopo
  **F6 - Elimina** del primo carico la maschera mostrava l'ultimo. Ora i carichi
  si scorrono in ordine di anno e numero e, eliminato il primo, si passa al
  successivo.
- **Importazione su PostgreSQL dei carichi fiscali degli anni prima del 2011.**
  **Solo Fiscali.** L'importazione dall'archivio c-tree scartava tutti i carichi
  fiscali degli anni prima del 2011, anche quelli con fogli ancora da scaricare.
  Ora entrano tutti. Nello stesso database, inoltre, la seconda ditta importata
  poteva vedersi rifiutare i carichi senza titolare, delegato o fornitore.
- **[Acquisizione Incassi Agente](../moduli/scadenze/distinte-incasso-pagamento.md#registrare-gli-incassi-raccolti-dallagente) su PostgreSQL.**
  Confermando una distinta di incasso pagata con un assegno postdatato, cioè
  con la data dell'assegno, la conferma non veniva salvata: la distinta restava
  nell'elenco di quelle da confermare e non passava nel credito circolante. Ora
  si conferma come sugli archivi c-tree.
- **[Nuovo esercizio](../moduli/utility/esercizi-e-chiusure.md#aprire-lanno-nuovo) su PostgreSQL.**
  L'apertura dell'anno nuovo si fermava con l'errore «nessuna partizione della
  relazione "artcount" trovata per la riga»: le tabelle divise per anno non
  avevano ancora lo spazio per l'anno nuovo quando Facile vi copiava i dati
  degli articoli. Ora lo crea prima della copia.
- **Finestra di Facile che non si riusciva a ingrandire.** Facile riapre la
  finestra dove era stata chiusa. Se nel frattempo era stato scollegato uno
  schermo, era cambiata la risoluzione o si lavorava da desktop remoto, la
  finestra restava fuori vista: si vedeva il pulsante nella barra di Windows,
  ma non si riusciva a portarla sullo schermo. Ora, se la posizione salvata
  non è più raggiungibile, la finestra si apre al centro dello schermo
  principale; se era stata chiusa ridotta a icona, si riapre normale.
- **Menu del tasto destro sui campi.** Le voci erano tradotte male («Taglio»,
  «Ricevuto» al posto di Copia, «Pasta» al posto di Incolla, «Seleziona
  Tutti»). Ora sono **Annulla**, **Taglia**, **Copia**, **Incolla**, **Elimina**
  e **Seleziona tutto**, con accanto le scorciatoie da tastiera.
- **Interrogazione Articolo su archivi PostgreSQL.** La finestra si apriva con
  l'errore «storico1 not found»: cercava i movimenti sul server c-tree anche
  quando l'archivio è su PostgreSQL. Ora usa l'archivio in uso; il server
  remoto resta quello indicato nella configurazione. Senza movimenti la
  **Data Finale** non resta più vuota, e una data lasciata vuota non blocca
  più il calcolo. Vedi [Interrogazione Articolo](../moduli/magazzino/stampe-movimenti-magazzino.md#interrogazione-articolo).
- **Suggerimento del pulsante F7 - Allegati della Prima Nota.** Passandoci
  sopra con il mouse parlava ancora dell'«immagine del documento», una
  funzione tolta da anni. Ora dice che il pulsante allega documenti alla
  registrazione e apre quelli già allegati. Vedi [Registrazione di prima nota](../moduli/contabilita/registrazione-prima-nota.md#pulsanti-e-comandi).
- **Energy: ricerca dei flussi per codice.** **Solo Energy.** In
  **Flussi ▸ Modifica**, **F5 - Cerca** per codice portava sempre all'ultimo
  flusso invece che a quello indicato. Vedi [Flussi e riepiloghi](../moduli/versioni/energy/flussi-e-riepiloghi.md#flussi).
- **Energy: duplicazione dei movimenti di un flusso.** **Solo Energy.**
  **F9 - Duplica** dava ai movimenti copiati un codice molto più alto del primo
  libero. Ora prendono il primo codice libero dell'anno di lavoro.
- **Energy: cancellazione di un fornitore.** **Solo Energy.** L'eliminazione
  di un fornitore si fermava con un errore SQL al controllo dei movimenti dei
  prodotti energetici. Ora il controllo funziona e blocca solo i fornitori che
  hanno movimenti.
- **Energy: importazione degli Uffici Agenzia Dogane.** **Solo Energy.** Se
  nel foglio mancava la colonna della descrizione, il messaggio parlava della
  colonna NAZIONE. Ora dice *Colonna DESCRIZIONE non trovata nel documento !*.
- **Energy: vettore del DAS.** **Solo Energy.** Il salvataggio di un DAS
  cercava il vettore fra le destinazioni diverse invece che fra i vettori: un
  vettore il cui codice non esisteva anche fra le destinazioni veniva rifiutato
  come non valido. Vedi [Documenti accompagnatori semplificati](../moduli/vendite/documenti-accompagnatori-semplificati.md).
- **Energy: movimenti di un altro anno nel flusso.** **Solo Energy.** Nella
  griglia di un flusso, il doppio clic su un movimento registrato in un anno
  diverso da quello di lavoro non lo apriva, o ne apriva un altro con lo stesso
  numero. Ora apre il movimento giusto; lo stesso vale per **F9 - Duplica** e per
  l'eliminazione dei movimenti da controllare.
- **Inserimento di un agente.** Dalla versione 2026 B12, il salvataggio di un
  agente nuovo si fermava con un errore SQL. La causa erano le due percentuali
  di riserva per gli articoli senza tabella, aggiunte alla scheda in quella
  versione. Per lo stesso motivo, l'importazione degli archivi da c-tree a
  PostgreSQL scartava tutti gli agenti e, a cascata, i loro clienti, con le
  destinazioni, le scadenze e i documenti di quei clienti. Ora l'agente si salva
  e si importa. Vedi [Anagrafica agenti](../moduli/anagrafiche/anagrafica-agenti.md).
- **Importazione degli archivi da c-tree a PostgreSQL interrotta.** Su alcuni
  archivi l'importazione si fermava con «Errore irrecuperabile sul Database»
  (errore 48) arrivata a una tabella vuota, per esempio quella dei Riferimenti.
  Ora le tabelle vuote si saltano e l'importazione prosegue.
- **Energy: schede che si chiudevano scorrendo.** **Solo Energy.** Nelle
  schede delle tabelle, dei movimenti e dei flussi, **F3 - Prec.** sul primo
  record e **F4 - Succ.** sull'ultimo chiudevano la maschera. Ora la scheda
  resta sul record in vista. Anche dopo l'eliminazione dell'ultimo record la
  maschera passa al precedente, e si chiude solo se non ne resta nessuno.
  Vedi [Le tabelle](../moduli/versioni/energy/tabelle.md#scorrere-le-schede).
- **Oreficerie su PostgreSQL.** **Solo Oreficerie.** Con il database
  PostgreSQL, l'accesso con **Crea/Aggiorna** si fermava con un errore SQL alla
  creazione dell'archivio dei carichi di oro usato, e la versione Oreficerie non
  si poteva usare. Ora l'archivio si crea. Nello stesso archivio il luogo di
  nascita del cedente sarebbe stato sostituito dalla sua provincia: ora si
  registra come è stato scritto.
- **Oreficerie: carico di oro usato (vecchio).** **Solo Oreficerie.** In
  **Oreficerie ▸ Modifica Carico Oro Usato (Vecchio)**, l'eliminazione di un
  carico lasciava in magazzino il movimento che il carico aveva generato, e la
  modifica del peso o del prezzo toglieva il movimento senza rifarlo. Ora il
  movimento segue sempre il carico. Su PostgreSQL, inoltre, la stampa del buono
  di consegna includeva anche i buoni degli anni precedenti con lo stesso
  numero: ora stampa solo quello dell'anno.
- **Oreficerie: scorrimento delle valenze.** **Solo Oreficerie.** In
  **Oreficerie ▸ Modifica Valenze di Lavorazione** la maschera si apriva
  sull'ultimo codice ma **F3 - Prec.** e **F4 - Succ.** scorrevano in ordine di
  descrizione, saltando da una valenza all'altra. Ora scorrono in ordine di
  codice. Vedi [Valenze di lavorazione](../moduli/versioni/oreficerie-valenze.md#scorrere-le-valenze).
- **Articoli: F4 - Succ. negli ordinamenti per statistica, marca, fornitore
  abituale e peso.** Nella scheda articolo e nella consultazione, dopo aver
  scelto nell'elenco uno di questi ordinamenti, **F4 - Succ.** non andava oltre
  gli articoli con lo stesso valore. Ora passa al valore successivo. Il peso
  vale solo per la versione Oreficerie. Vedi [Anagrafica articoli](../moduli/anagrafiche/anagrafica-articoli.md#pulsanti-e-comandi).
- **Oreficerie: articolo dell'oro usato nelle impostazioni.** **Solo
  Oreficerie.** Il carico di oro usato (vecchio) registra il movimento di
  magazzino su un articolo indicato nelle impostazioni della ditta, ma quel campo
  non compariva in nessuna maschera, e su una ditta nuova il carico non si
  salvava (*Il codice dell' articolo non è valido o disponibile.*). Ora si
  imposta in **Archivi ▸ Ditte ▸ Modifica**, scheda **Parametri Magazzino**,
  campo **Articolo Oro Usato**. Vedi [Ditte](../moduli/anagrafiche/ditte.md#scheda-parametri-magazzino).
- **Oreficerie: totali del carico oro.** **Solo Oreficerie.** In **Carico Oro
  Nuovo** e **Carico Argento**, dopo il salvataggio o **F3 - Azzera** la griglia
  si svuotava ma **PesoTot.** e **TOTALE** restavano quelli del carico
  precedente. Ora tornano a zero.
- **Oreficerie: stampa delle valenze.** **Solo Oreficerie.** **Stampa Valenze
  di Lavorazione** mostrava l'importo sotto l'intestazione *Descrizione*, e la
  descrizione non c'era. Ora stampa codice, descrizione e importo. Vedi
  [Valenze di lavorazione](../moduli/versioni/oreficerie-valenze.md).
- **Elenco articoli su PostgreSQL.** Quando qualche articolo aveva un codice
  nelle tabelle libere, l'elenco degli articoli mostrava righe doppie. Scrivendo
  un codice la riga evidenziata non era quella dell'articolo cercato, **F4 -
  Modifica** apriva un altro articolo e gli ultimi articoli in ordine non
  comparivano. Ora ogni articolo compare una volta, e le colonne delle tabelle
  libere mostrano la descrizione giusta. Vedi [Cerca articoli](../moduli/anagrafiche/cerca-articoli.md).
- **Elenco delle categorie merceologiche.** La colonna **Abbr.** mostrava
  *0,00* invece dell'abbreviativo. Vedi [Categorie merceologiche](../moduli/magazzino/categorie-merceologiche.md).
- **Importazione dei listini fornitori.** In
  [Gestione listini fornitori](../moduli/listini-fornitori/gestione-listini-fornitori.md),
  **F8 - Importa** creava di nuovo, a ogni importazione, i marchi, i gruppi e i
  sottogruppi del foglio già presenti in archivio. Ora li ritrova e li riusa.
- **Documenti dell'articolo con un fornitore.** Nelle schede della scheda
  articolo che elencano i documenti, le righe intestate a un fornitore non
  mostravano il suo nome. Ora lo mostrano.
- **Riordino articoli: ordini in file Sisa, Moderna, Ingross Levante e Gisa.**
  Il file dell'ordine non prendeva il codice dell'articolo dal listino del
  fornitore né il codice a barre. Ora li prende.
- **Emissione Note di Credito Concessionari.** Le righe dei documenti di
  partenza non venivano lette. Ora la nota riporta le righe.
- **Ortofrutta: inserimento della partita in un ordine.** **Solo Ortofrutta.**
  Il controllo che l'articolo fosse presente nella partita non funzionava, e
  compariva sempre *L'articolo non è presente nella partita indicata!*. Ora
  il controllo guarda i movimenti della partita.
- **Esportazione delle fatture con data di inizio.** L'esportazione si fermava
  con un errore SQL. Ora estrae le fatture modificate nel periodo.

- **[Ditte](../moduli/anagrafiche/ditte.md#note): ditta nuova senza tabelle su PostgreSQL.**
  Entrando in una ditta appena inserita le sue tabelle non venivano create, e
  comparivano errori finché non si completava la copia delle impostazioni. Ora
  si creano al primo ingresso.
- **[Ditte](../moduli/anagrafiche/ditte.md#note): copia delle impostazioni in una ditta nuova.**
  La copia riportava nella ditta nuova anche dati dell'altra: CAP, provincia,
  PEC, capitale sociale, REA, legale rappresentante, caselle email, accessi ai
  servizi e progressivi. Ora questi restano quelli della ditta nuova.
- **[Ditte](../moduli/anagrafiche/ditte.md#pulsanti-e-comandi): F3 - Prec. e F4 - Succ.**
  Con più esercizi in archivio i due comandi potevano aprire la stessa ditta in
  un anno precedente, e **F2 - Salva** modificava quello. Ora passano da una
  ditta all'altra, sempre sull'ultimo anno; un altro anno si apre da
  **F5 - Cerca**.
- **[Ditte](../moduli/anagrafiche/ditte.md#controlli-e-messaggi): lunghezza del codice articolo da contatore.**
  Il controllo contava due volte il suffisso e mai il prefisso: poteva accettare
  un codice troppo lungo o rifiutarne uno giusto.
- **Accesso a un archivio PostgreSQL senza la ditta 1.** Se nell'archivio la
  prima ditta non era la numero 1, l'accesso si fermava con *Il record
  richiesto non è presente in archivio.* e la finestra di accesso si
  ripresentava. Ora il programma passa alla prima ditta presente.
- **Studio su PostgreSQL: accesso.** **Solo Studio.** Con il database
  PostgreSQL l'accesso si fermava sempre con *Diritti Insufficienti per
  Eseguire il Programma!*: il controllo guardava il gruppo dell'utente del
  server c-tree, che con PostgreSQL non c'è. Ora sugli archivi PostgreSQL
  l'accesso lo regolano solo gli utenti di Facile.
- **Studio su PostgreSQL: archivio dei clienti.** **Solo Studio.** Con il
  database PostgreSQL l'accesso con **Crea/Aggiorna** si fermava con un errore
  SQL alla creazione dell'archivio dei clienti, che inoltre sarebbe nato senza
  i campi aggiunti negli ultimi anni. Ora l'archivio si crea completo. Anche
  l'importazione da un archivio c-tree non copiava i clienti, pur dicendo di
  averli importati senza errori, e di conseguenza scartava i dati annuali dei
  clienti e i movimenti di prima nota che li riguardano: ora li copia tutti.
- **Studio: causale della registrazione crediti.** **Solo Studio.** In
  **Registrazione Crediti** e **Registrazione Debiti** il programma controllava
  la causale **Registraz. Crediti** dei parametri contabili, ma il movimento di
  prima nota usciva con la prima causale dell'archivio. Ora usa la causale
  indicata. Vedi [Crediti e incassi](../moduli/versioni/procedure-personali/crediti-e-incassi.md#registrazione-crediti).
- **Ricalcolo Saldi Contabili: IVA ventilata e anno precedente.** Il ricalcolo
  non azzerava imponibile e imposta dell'IVA ventilata prima di risommarli, e a
  ogni ricalcolo li raddoppiava. Inoltre risommava sui totali IVA dell'anno
  precedente i movimenti di gennaio con l'IVA di competenza di dicembre, senza
  averli azzerati. Ora entrambi i totali tornano giusti.
- **Studio: Ricalcolo Saldi Contabili su PostgreSQL.** **Solo Studio.** La
  versione Studio usava ancora il vecchio ricalcolo, che con PostgreSQL non
  funzionava. Ora usa quello di tutte le altre versioni.
- **Studio: F7 - Resp nei titoli.** **Solo Studio.** In **Titoli ▸ Modifica**
  il pulsante **F7 - Resp** della barra non faceva nulla: funzionava solo il
  tasto ++f7++. Ora funzionano tutti e due. Vedi [Titoli](../moduli/contabilita/titoli.md#pulsanti-e-comandi).
- **Studio: scorrimento di titoli e sospesi.** **Solo Studio.** Nei titoli e
  nei sospesi **F3 - Prec.** e **F4 - Succ.** sul primo o sull'ultimo record
  chiudevano la maschera; ora emettono un segnale e la lasciano aperta. Dopo
  **F6 - Elimina** si passa al record seguente, o al precedente se era
  l'ultimo. Vedi [Titoli](../moduli/contabilita/titoli.md#pulsanti-e-comandi).
- **Studio: Gestione Titoli Attivi.** **Solo Studio.** I titoli ancora in corso
  finivano tutti sulla stessa riga della griglia, e se ne vedeva solo l'ultimo
  (il saldo in basso invece li contava tutti). Ora ognuno ha la sua riga.
- **Studio: riepilogo del giorno.** **Solo Studio.** Se nelle
  [impostazioni della postazione](../moduli/utility/impostazioni-postazione.md#impostazione-stampanti)
  non erano indicate le **Righe** della stampante testo, il riepilogo di
  **Analisi Cassa e Banche** si bloccava. Ora usa 66 righe, come le altre
  stampe in modalità testo.
- **Aggiornamento degli archivi c-tree di un anno precedente.** Entrando in un
  anno di prima della 2026 B07 (per esempio il 2025), l'aggiornamento degli
  archivi mostrava un errore SQL -20005 sulla tabella dei collegamenti tra
  fatture e SAL, che in quell'anno non c'era ancora. Ora quel passo si salta:
  in un anno così non ci sono collegamenti da sistemare.
- **[Cerca Clienti](../moduli/anagrafiche/anagrafica-clienti.md#ritrovare-e-modificare-un-cliente): saldi, clienti cessati e filtro.**
  Sugli archivi PostgreSQL, e su quelli c-tree fino a 50.000 clienti, l'elenco
  mostrava **Dare**, **Avere** e **Saldo** senza i centesimi; i clienti cessati
  comparivano in rosso, e sui touch le righe si allargavano, solo quando
  l'elenco mostrava anche i saldi. Con l'elenco in ordine di codice, inoltre,
  il filtro **TUTTI** / **ATTIVI** / **CESSATI** non aggiornava l'elenco. Ora i
  saldi hanno i centesimi, i cessati sono sempre in rosso e il filtro si
  applica anche in ordine di codice, restando sul cliente evidenziato.
- **[Cerca Fornitori](../moduli/anagrafiche/anagrafica-fornitori.md#ritrovare-e-modificare-un-fornitore): saldi senza centesimi.**
  Quando l'elenco dei fornitori mostra **Dare**, **Avere** e **Saldo** (per
  esempio cercando un fornitore dalla prima nota), gli importi comparivano
  senza i centesimi. Ora li hanno, come in Cerca Clienti.
- **[Cerca articoli](../moduli/anagrafiche/cerca-articoli.md#i-caratteri-jolly-nella-descrizione): il punto interrogativo sugli archivi c-tree.**
  Il carattere jolly `?` nella **Descrizione** non trovava nulla, perché veniva
  cercato come un punto interrogativo vero. Ora vale un carattere qualsiasi,
  come sugli archivi PostgreSQL.
- **[Cerca articoli](../moduli/anagrafiche/cerca-articoli.md#colonne-dellelenco): il prezzo in rosso nelle installazioni DGC.**
  Sugli archivi PostgreSQL, nelle installazioni avviate con il parametro
  **DGC**, il prezzo in rosso degli articoli con modifiche da trasferire
  compariva su righe a caso. Ora compare sugli articoli giusti.
- **Ricerca articoli dai documenti: esistenza, articoli fuori assortimento e
  clessidra.** Nella ricerca che si apre col comando **Articoli** di un
  [documento](../moduli/vendite/documento-di-vendita.md), e da carichi e
  promozioni, l'esistenza era quella del deposito della ditta anche quando la
  ricerca lavorava su un altro deposito; ora è quella del deposito indicato
  nella ricerca, e anche **Solo Articoli con Esistenza Positiva** guarda quel
  deposito. Il rosso degli articoli fuori assortimento finiva sulla riga
  evidenziata invece che su quella dell'articolo. Premendo **F5 - Cerca** senza
  aver cambiato nulla, infine, il puntatore restava a clessidra.

- **Articoli con il peso in ettogrammi.** Quando Facile portava in chili il peso
  di un articolo indicato in ettogrammi (**Hg.**), lo divideva per cento invece
  che per dieci: il peso risultava dieci volte più piccolo. Ora un ettogrammo
  vale un decimo di chilo dappertutto, come già nei collegamenti con i negozi
  online. Erano sbagliati, per questi articoli:
    - negli [ordini tabacchi](../moduli/ordini/ordini-tabacchi.md) il peso della
      stecca, le scorte minima e massima, l'esistenza in chili, il controllo
      delle quantità ordinabili e il foglio Excel dell'ordine;
    - negli ordini e nei carichi delle tabaccherie il passaggio fra chili e
      pezzi: quantità, prezzo e ordinato al fornitore, anche quando l'ordine
      diventa carico o fattura e quando si carica il file del fornitore;
    - la provvigione calcolata con la
      [competenza al chilo](../moduli/anagrafiche/agganci-trasferimento-documenti.md)
      dell'agente e la commissione a peso, dieci volte più basse;
    - il peso sulle etichette di tracciabilità commerciale stampate dal
      documento, che invece era cento volte più grande;
    - nella versione Ortofrutta, il peso degli imballaggi e dei componenti nelle
      lavorazioni.
- **Unità di peso dei documenti sugli archivi PostgreSQL.** Sugli archivi
  PostgreSQL l'unità di peso delle righe e del piede dei
  [documenti](../moduli/vendite/documento-di-vendita.md) veniva salvata in
  maiuscolo (**KG.**, **GR.**) e, riaprendo il documento, Facile non la
  riconosceva più. Il peso totale del documento non contava le righe in grammi,
  ettogrammi e chili; negli ordini e nei carichi delle tabaccherie il passaggio
  fra chili e pezzi non scattava; la casella dell'unità di peso restava vuota
  nella riga, e nel piede del documento mostrava **Gr.** al posto di **Hg.** e
  **Kg.**. Ora l'unità si salva come si sceglie (**Gr.**, **Hg.**, **Kg.**), e
  quella dei documenti già salvati in maiuscolo viene riconosciuta lo stesso.
- **Altre conversioni dell'unità di peso.** Correggendo gli ettogrammi sono
  venuti fuori altri errori nelle conversioni del peso:
    - sulle etichette di tracciabilità commerciale stampate dal
      [documento](../moduli/vendite/documento-di-vendita.md), il peso degli
      articoli in grammi era un milione di volte più grande, quello in quintali
      circa cento volte più piccolo e quello in tonnellate un milione di volte
      più piccolo: ora tutti i pesi sono portati in chili;
    - nella commissione a peso, calcolata con la
      [competenza al chilo](../moduli/anagrafiche/agganci-trasferimento-documenti.md),
      un articolo pesato in grammi (**Gr.**) contava ogni grammo come un chilo,
      e la commissione risultava mille volte più alta;
    - nelle vendite ricevute dalle [bilance](../moduli/casse-bilance/bilance.md)
      Dibal ed Elga e nello
      [scontrino della bilancia passato in cassa](../moduli/vendite/vendita-al-banco.md#passare-in-cassa-lo-scontrino-di-una-bilancia)
      dalle bilance Dibal, la quantità degli articoli pesati in grammi poteva
      risultare mille volte più piccola. La bilancia manda il peso in grammi, e
      ora per questi articoli resta così.
- **Ortofrutta: totali della partita creata da una
  [richiesta offerta](../moduli/ordini/richieste-offerta.md).** **Solo Ortofrutta.**
  Salvando la richiesta offerta, il [carico merci](../moduli/magazzino/carico-merci.md)
  della partita veniva creato o aggiornato con i totali (imponibile, IVA, totale,
  quantità e colli) vuoti oppure ancora quelli di prima: tornavano giusti solo
  risalvando il carico. Ora i totali si calcolano sulle righe appena caricate,
  come quando si salva il carico dalla sua maschera.
- **Ortofrutta: [Valorizza](../moduli/magazzino/carico-merci.md) nel carico merci.**
  **Solo Ortofrutta.** Dopo **Valorizza**, quantità e prezzi cambiati non
  venivano salvati se la commissione del fornitore non cambiava. Ora le righe
  valorizzate si salvano sempre.
- **Ortofrutta: [assegnazione della partita](../moduli/versioni/ortofrutta/ordini-e-imballaggi.md#gestione-ordini-cumulativi)
  agli ordini cumulativi.** **Solo Ortofrutta.** Se la riemissione di un
  documento non riusciva (per esempio perché era aperto in modifica altrove) il
  documento restava salvato, senza scarico di magazzino e senza vendita sulla
  partita; con più righe dello stesso documento lo si annullava e riemetteva una
  volta per riga. Ora ogni documento si annulla, si aggiorna e si riemette una
  volta sola e tutto insieme: se qualcosa non va resta emesso e intatto, e alla
  fine Facile elenca i documenti non aggiornati.
- **Ortofrutta: [prezzo del fornitore](../moduli/versioni/ortofrutta/partite.md#la-griglia)
  variato dal dettaglio della partita.** **Solo Ortofrutta.** Il prezzo cambiava
  solo sul movimento: alla riemissione del documento il movimento rinasceva con
  il prezzo di vendita e la variazione si perdeva senza avviso. Ora movimento e
  riga cambiano insieme, e l'emissione del documento prende il prezzo del
  fornitore dalla riga (anche quello scritto a mano nella riga del documento);
  se la riga non si trova Facile lo dice e non cambia niente.
- **Ortofrutta: [Chiusura vendita](../moduli/versioni/ortofrutta/chiusura-vendita.md)
  sugli archivi c-tree.** **Solo Ortofrutta.** Stampando il bilancino e poi le
  partite chiuse, ogni partita dava un errore e le stampe delle partite chiuse
  non uscivano (le partite però si chiudevano); lo stesso nella
  [Scheda Riepilogo Partita](../moduli/versioni/ortofrutta/partite.md) passando
  da **F3 - Stampa** a **F4 - Confronto** senza uscire. Ora ogni stampa ha la sua
  tabella di appoggio, separata anche fra le sessioni dello stesso terminal
  server.
- **Ortofrutta: giorni saltati nella
  [Chiusura vendita](../moduli/versioni/ortofrutta/chiusura-vendita.md).**
  **Solo Ortofrutta.** Il controllo dei giorni fra l'ultima chiusura e quella
  nuova guardava solo il giorno da chiudere: un giorno saltato con movimenti
  passava, e chiudendo dopo un giorno vuoto la chiusura veniva rifiutata. Ora si
  controlla ogni giorno in mezzo, e i giorni senza movimenti si possono saltare.
  Dopo il messaggio dei giorni con movimenti, inoltre, **F2 - OK** restava
  disattivato e per riprovare con un'altra data bisognava uscire: ora resta
  attivo.
- **Ortofrutta: scheda Partite di
  [Modifica Articoli](../moduli/anagrafiche/anagrafica-articoli.md#la-maschera).**
  **Solo Ortofrutta.** La scheda rileggeva le partite dell'articolo a ogni
  aggiornamento della maschera, anche senza cambiare articolo. Ora le rilegge
  solo quando cambia l'articolo o il deposito.
- **Ortofrutta: [cassa ferma dopo la chiusura](../moduli/versioni/ortofrutta/chiusura-vendita.md#dopo-la-chiusura-la-cassa-e-ferma).**
  **Solo Ortofrutta.** Dopo la chiusura di un giorno si potevano ancora
  cancellare i suoi movimenti di cassa, spostarli in un giorno aperto o
  togliere loro la riga di cassa, e da Facile Next e dalle app anche
  registrarne di nuovi. Ora tutte queste operazioni si fermano con *Non è
  possibile movimentare la cassa dopo aver effettuato la chiusura.*, salvo per
  gli utenti abilitati.
- **Ortofrutta: [ricalcolo delle rimanenze](../moduli/versioni/ortofrutta/estratti-e-schede.md).**
  **Solo Ortofrutta.** Un ricalcolo interrotto o fallito a metà lasciava a zero
  le rimanenze delle partite non ancora riscritte, e la stampa usciva con gli
  zeri. Ora le rimanenze si scrivono tutte insieme alla fine: se il ricalcolo
  si interrompe restano quelle di prima.
- **Ortofrutta: origine delle merci assegnata in automatico.** **Solo
  Ortofrutta.** La procedura di servizio che assegna l'origine delle merci alle
  righe dei documenti, sugli archivi c-tree, non segnava le righe come
  modificate, e le sincronizzazioni non le vedevano. Ora sì.
- **Ortofrutta: giacenza in quantità nella
  [Stampa Riepilogo Partita](../moduli/versioni/ortofrutta/partite.md#stampa-riepilogo-partita).**
  **Solo Ortofrutta.** La quantità rimasta della partita usciva vuota; nella
  stampa delle partite chiuse della Chiusura vendita era la quantità caricata
  più quella venduta invece che meno. Ora è la quantità caricata meno quella
  venduta, anche sulle righe del formato dettagliato.
- **Ortofrutta: data della partita nel
  [Riepilogo Partite](../moduli/versioni/ortofrutta/partite.md#riepilogo-partite).**
  **Solo Ortofrutta.** Nei formati `STANDARD` e `STANDARD - PARTITE APERTE` la
  colonna **Data** accanto al numero della partita mostrava la data di uno dei
  suoi movimenti, non sempre l'ultimo. Ora è la data della partita, la stessa su
  cui lavorano i campi **Dal** e **Al**.
- **Ortofrutta: costo dei conferimenti nella scheda
  [Margine Vendite](../moduli/anagrafiche/anagrafica-clienti.md#la-maschera) del cliente.**
  **Solo Ortofrutta.** Per la merce venduta da una partita di conferimento il
  costo non era calcolato sul prezzo al netto della commissione del
  produttore ma sul carico: il margine mostrato era sbagliato. Ora il
  conferimento si riconosce dalla causale del carico e il costo è il prezzo
  del fornitore meno la commissione.
- **[Carico Merci](../moduli/magazzino/carico-merci.md#note) in Facile Next con la ditta a prezzi ivati.**
  Dopo **Salva** dei dati del documento la griglia mostrava le righe due volte e
  i prezzi scorporati due volte (14,27 diventava 13,7212). I movimenti
  registrati erano giusti, ma correggendo o eliminando una di quelle righe
  potevano comparire «Il record è stato eliminato da un altro nodo della rete.»
  o «Il record è stato modificato da un altro nodo della rete.», e una riga
  corretta da lì veniva salvata con il prezzo sbagliato. Ora dopo il
  salvataggio le righe si rileggono dall'archivio. Nella scheda della riga lo
  sconto di testata è proposto già sulla prima riga nuova (prima partiva da 0%
  e il totale a video non era quello salvato), il **Totale** sta dopo
  **%Sconto 7** e la descrizione del deposito è più larga. Il centro di costo
  della testata non prende più il posto di quello indicato sulla riga.
- **Carico Merci in Facile Next: elenco e carico nuovo dopo un ricaricamento della pagina.**
  Ricaricando la pagina, l'elenco dei carichi poteva restare vuoto («Nessun
  dato da visualizzare») anche se i carichi c'erano: ora compaiono sempre. E
  dopo il primo **Salva** di un carico nuovo, ricaricando la pagina si apriva
  un altro carico vuoto invece di quello appena salvato: ora si riapre il
  carico salvato. La correzione dell'elenco vale per tutti gli elenchi di
  Facile Next che si aprono già filtrati.
- **[Mesi esclusi](../moduli/contabilita/tipi-di-pagamento.md) nelle scadenze di Facile Next.**
  Con più di un mese escluso nel tipo di pagamento, le scadenze proposte in
  prima nota e quelle nate da uno scontrino tenevano conto solo del primo: ora
  di tutti e tre. In prima nota, poi, ogni scadenza era proposta un periodo
  dopo il dovuto (a 30 giorni, un mese più tardi): ora le date sono quelle del
  pagamento. Le scadenze già registrate non cambiano: conviene ricontrollarle.
- **[Sottoconti](../moduli/contabilita/sottoconti.md) in Facile Next: eliminazione.**
  **Elimina** dava sempre un errore di rete e il sottoconto restava in
  archivio. Ora il sottoconto si elimina, se non è usato altrove.
- **Eliminare un [documento con incassi](../moduli/vendite/gestione-documenti.md#note) in Facile Next.**
  Dagli elenchi di fatture, ricevute e degli altri documenti, **Elimina**
  cancellava anche un documento già incassato senza dirlo. Ora compare una
  seconda domanda con l'importo degli incassi, e il documento si elimina solo
  con **Elimina comunque**.
- **Liquidazione IVA in Facile Next: conferma prima di eliminare.**
  **Elimina** cancellava subito la liquidazione salvata, con i valori scritti a
  mano. Ora chiede conferma.
- **Conferme mostrate anche dopo un errore in Facile Next.**
  Se il salvataggio non riusciva, dopo l'errore compariva lo stesso il
  messaggio di riuscita. Succedeva nella liquidazione IVA, nella rinumerazione
  dei protocolli, nell'annullamento della ventilazione, nell'eliminazione del
  PDF delle fatture elettroniche attive e passive, nella scheda del fornitore e
  nelle finestre dei cointestatari e dei corrispettivi della prima nota. Ora la
  conferma compare solo se l'operazione è riuscita, e in quelle due finestre le
  righe non salvate restano a video.
- **Profilo utente in Facile Next: email annullata.**
  Un indirizzo scritto in **Cambia Email** e poi annullato veniva registrato
  con il **Salva** successivo dei dati personali. Ora l'annullamento vale.
- **Invio massivo delle fatture in Facile Next: niente doppi invii.**
  Se una fattura selezionata risulta già trasmessa, anche da un altro
  computer e con l'elenco non aggiornato, l'invio si ferma e lo segnala,
  distinguendo la fattura già consegnata da quella in attesa di esito.
  **Salta** passa alla successiva, **Invia comunque** la trasmette di nuovo.
- **Accesso a Facile Next e a Facile CRM web: si capisce perché non si entra.**
  Se all'indirizzo aperto non risponde nessun servizio, il pulsante **Accedi**
  spariva senza spiegazioni. Ora un avviso dice che cosa controllare e
  **Riprova** ripete il collegamento.
- **Registro delle fatture emesse CEE: titolo corretto.**
  Il titolo stampato è ora *Registro Fatture Emesse CEE*, in Facile e in
  Facile Next.
- **Spiegazioni di Facile Next più chiare.**
  Nelle stampe contabili, nelle stampe dello scadenziario, nelle note e nella
  scheda utente i testi dicono che cosa fa il comando, senza rimandare al
  programma per Windows.
- **Rate e trimestre in Facile Next.**
  In **Dettaglio Scadenze** della prima nota si potevano salvare rate con una
  somma diversa dal totale. Ora compare *Il Totale delle scadenze non
  corrisponde al Totale previsto.* e la finestra resta aperta. Per le ditte
  con IVA trimestrale le stampe contabili propongono il trimestre giusto: ad
  aprile, luglio, agosto e da ottobre a dicembre era quello precedente.
- **Totali del [Carico Merci](../moduli/magazzino/carico-merci.md#note) in Facile Next come in Facile.**
  L'IVA di ogni aliquota è l'imponibile per l'aliquota, arrotondata al
  centesimo. Con la ditta a prezzi ivati era la differenza fra ivato e
  imponibile, e il totale del documento poteva differire di un centesimo da
  quello di Facile.
- **[Anagrafica articoli](../moduli/anagrafiche/anagrafica-articoli.md#la-maschera): la finestra si allarga e le schede la seguono.**
  La maschera di modifica degli articoli aveva la misura fissa e, anche quando
  la finestra cambiava misura, le schede e le loro griglie restavano grandi
  come all'apertura, con un'area vuota a destra e in basso. Ora la finestra si
  allarga trascinandone il bordo o con il pulsante **Ingrandisci**, e le schede
  la seguono con le griglie che contengono. La finestra non si stringe sotto
  la misura con cui si apre. In tutte le schede le colonne delle griglie
  restano della loro larghezza, anche all'apertura: si allarga la griglia, non
  le colonne. Dove le colonne non entrano, in basso c'è la barra di
  scorrimento orizzontale; dove alcune colonne sono nascoste, per esempio i
  prezzi per tipo di vendita nei **Listini**, a destra può restare uno spazio
  vuoto. Anche nella scheda **Taglie** (**solo Taglie e Colori**) le colonne
  non si allargano più per riempire la griglia.
- **[Anagrafica articoli](../moduli/anagrafiche/anagrafica-articoli.md#schede-di-consultazione): scheda Progressivi vuota.**
  Se fra i movimenti dell'anno di lavoro ce n'erano con la data di un anno
  diverso, per esempio quelli di fine dicembre dell'anno prima, aprendo la
  scheda **Progressivi** compariva un messaggio d'errore senza testo e la
  griglia restava senza quantità. Ora quei movimenti si saltano, come prima del
  passaggio degli archivi in SQL: la griglia ha una riga per ogni giorno
  dell'anno e mostra le quantità dei movimenti datati nell'anno. Anche le date
  proposte in **Data Iniziale** e **Data Finale** restano dentro l'anno di
  lavoro.

**[Password delle caselle di posta con lettere accentate](../moduli/anagrafiche/ditte.md).**
Una password con una lettera accentata (per esempio `è` o `ù`) scritta nella
scheda della ditta non veniva salvata e il campo restava vuoto, senza nessun
messaggio. Ora si salva come le altre.

**[Password degli utenti con lettere accentate](../moduli/anagrafiche/utenti.md).**
Con gli archivi su PostgreSQL, un utente con una lettera accentata nella
password (per esempio `CITTÀ`) entrava in Facile ma non nei programmi web, e in
alcuni casi non entrava più dopo una modifica alla sua scheda. Ora la stessa
password vale dappertutto. Chi ne ha già una accentata continua a entrare in
Facile come prima; se il programma web la rifiuta, basta riscriverla in
**Password** e **Conf. Password** e salvare.

**[Fatture elettroniche passive: righe manuali della causale](../moduli/contabilita/fatture-elettroniche-passive.md).**
Contabilizzando una fattura con **F4 - Contab.**, le righe della causale
contabile con inserimento manuale non comparivano nella prima nota e andavano
riscritte. Ora si trovano in fondo, con il conto già indicato e l'importo a
zero, pronte da completare.

**[Prima nota: avviso se manca il pagamento](../moduli/contabilita/registrazione-prima-nota.md#controlli-e-messaggi).**
Salvando il movimento di un fornitore senza il codice pagamento il programma
emetteva solo un suono e portava il cursore sul campo: si poteva uscire
credendo di aver salvato. Ora un messaggio dice che il movimento **non** è
stato salvato e che cosa manca.

**[Prima nota: avviso se si esce con il movimento squadrato](../moduli/contabilita/registrazione-prima-nota.md#controlli-e-messaggi).**
**Contabilizza**, nelle fatture elettroniche, registra il movimento prima di
aprirlo: uscendo senza salvare poteva restare squadrato in archivio senza che
nessuno se ne accorgesse. Ora il programma avvisa e chiede conferma.

**[Fatture elettroniche: scheda del fornitore con i colori del tema](../moduli/contabilita/fatture-elettroniche-passive.md).**
La scheda **Fornitore** delle fatture passive, e quella del cliente nelle
attive, restavano grigie con qualunque tema. Ora hanno gli stessi colori delle
altre griglie.

**[Ristampa dei documenti](../moduli/vendite/ristampa-documenti.md).** Indicando
**Da Numero** e **A Numero** veniva ristampato anche il documento successivo:
chiedendo da 1 a 2 usciva anche il 3. Ora la ristampa si ferma al numero
indicato in **A Numero**, sia per le fatture sia per gli ordini.

### Voci tolte

**Intestazione per Fatturazione.** Nella barra delle
[ditte](../moduli/anagrafiche/ditte.md) non c'è più **F8 - Intestaz. Doc.**: le
sue dieci righe non venivano stampate su nessun documento di Facile.

**Memorizza Coordinate.** Nelle impostazioni protette delle
[ditte](../moduli/anagrafiche/ditte.md) non c'è più questa casella: il servizio
che calcolava le coordinate dall'indirizzo non esiste più. Il pulsante
**Mappa** di [clienti](../moduli/anagrafiche/anagrafica-clienti.md) e
[fornitori](../moduli/anagrafiche/anagrafica-fornitori.md) resta e apre Google
Maps sull'indirizzo.

**Tastiera virtuale.** In **[Impostazioni postazione](../moduli/utility/impostazioni-postazione.md)**
non c'è più **Abilita Tastiera Virtuale**: la tastiera a video di Facile non
si apre più, né con il doppio clic sulle maschere, né con il tasto ++f24++, né
con il clic su **FACILE POS** nella [vendita al banco](../moduli/vendite/vendita-al-banco.md).
Sui monitor senza tastiera si usa la tastiera a sfioramento di Windows.

**Lettore Datalogic Formula 734.** Il terminale non si produce più e il suo
supporto è stato tolto: non ci sono più la voce **Esistenze da Lettore Formula
734** del menu Magazzino, le voci **Lettore Formula 734** e **Terminale Formula
734** nei menu dei lettori portatili ([documento di vendita](../moduli/vendite/documento-di-vendita.md),
carico merci, [frontalini](../moduli/casse-bilance/frontalini.md)) e l'origine
`DATALOGIC FORMULA 734` nell'[acquisizione delle letture](../moduli/inventario/acquisizione-letture.md).
Gli altri lettori restano come prima.

## Versione 2026 B12.00

### Nuove funzioni

**[Una fattura su più milestone o SAL della commessa](../moduli/contabilita/avanzamento.md#dividere-una-fattura-fra-piu-milestone-o-sal).**
Una fattura emessa che copre più avanzamenti si può dividere fra loro: al
collegamento la finestra **Importo da assegnare** chiede quanta parte
dell'imponibile va all'avanzamento, e per le milestone propone quanto resta
da fatturare rispetto all'importo previsto. L'elenco delle fatture mostra la
colonna **Da assegnare**, e gli importi dell'avanzamento sommano le parti
assegnate invece delle fatture intere. Le fatture già collegate restano
assegnate per intero.

**[Lotto e scadenza dal foglio Excel, e righe aggiornate invece che duplicate](../moduli/vendite/documento-di-vendita.md#importare-le-righe-da-un-foglio-excel).**
L'importazione da **F7 - Dati ▸ Foglio Excel** nel corpo del documento legge
due colonne nuove, `LOTTO` e `SCADENZA`: il lotto va sulla riga come se lo
avessi scritto a mano, e se manca la scadenza si prende quella del lotto in
archivio. Prima di scrivere, Facile controlla tutto il foglio e mostra le
anomalie: articoli non trovati, righe senza quantità, lotti che non sono in
archivio, scadenze diverse da quelle dei lotti o non leggibili. Puoi vederne
l'elenco e fermarti senza che il documento cambi, oppure importare lo stesso:
in quel caso i lotti che mancano vengono creati subito in archivio, con la
scadenza del foglio.
Se il documento ha già delle righe, Facile chiede se aggiornarle: con
**Sì** ogni riga del foglio completa la riga dello stesso articolo con
quantità, colli, lotto e scadenza, e tiene il suo prezzo; un articolo uscito
con più lotti occupa una riga per lotto. È il caso di un ordine scaricato da
Facile Mobile e completato in magazzino con i pezzi, i chili reali e i lotti:
si reimporta nello stesso ordine, e da lì i lotti passano nel DDT e nella
fattura. Il [modello del foglio](../assets/modelli/documento-righe-importazione.xlsx)
ha le due colonne nuove. **Solo Ortofrutta:** la colonna `LOTTO` resta la
partita di carico, come prima.

**[Il documento di una scadenza, dalla distinta](../moduli/scadenze/distinte-incasso-pagamento.md#vedere-il-documento-di-una-scadenza).**
Nelle distinte di incasso e di pagamento il pulsante **F8 - Documento** apre
l'anteprima del documento che ha generato la scadenza selezionata: si vedono
gli articoli della fattura senza uscire dalla distinta e senza cambiare anno,
anche quando la fattura è di un esercizio precedente. Per le scadenze inserite
a mano, nate da una registrazione di prima nota o da uno scontrino, Facile
spiega con un messaggio perché non c'è un documento da mostrare.

**[Chiusura dei lotti in blocco](../moduli/anagrafiche/chiusura-lotti.md).**
La voce nuova **Archivi ▸ Articoli ▸ Chiusura Lotti**, presente con la
gestione dei lotti attiva, chiude in un colpo i lotti finiti: si scelgono per
periodo di inizio vendita, reparto, categoria e fornitore, con una soglia sulla
giacenza in quantità o in percentuale sul caricato, e si controllano in griglia
prima di chiudere. Con **Azzera il residuo** la chiusura scrive anche il
movimento che toglie il calo peso di salumi e formaggi, con la causale delle
rettifiche d'inventario. **Riapri** annulla una chiusura fatta per sbaglio,
movimenti di azzeramento compresi. La domanda *Vuoi chiudere tutti i lotti
aperti prima di una data di riferimento ?*, che in alcune installazioni
compariva creando un lotto nuovo, non c'è più.
Cambia anche la regola dei lotti chiusi, ora uguale dappertutto: un lotto è
chiuso dal giorno della sua **Fine Vendita**, compreso. Una **Fine Vendita**
messa a oggi lo toglie subito dai lotti che si possono scegliere, nei documenti
e nella [produzione](../moduli/magazzino/produzione.md); una futura lo lascia
vendibile fino al giorno prima, mentre prima la produzione lo rifiutava
subito. Nei documenti conta la data del documento. Seguono la stessa regola
gli stati `APERTI` e `CHIUSI` di
[Analisi Lotti](../moduli/analisi-dati/analisi-lotti.md) e la
[Stampa Lotti in Scadenza](../moduli/anagrafiche/stampe-lotti-e-barcode.md),
che ora elenca anche i lotti con una chiusura programmata. Nella versione
Ortofrutta i lotti restano come prima.

**[Estratti conto e solleciti via PEC](../moduli/scadenze/controllo-crediti.md#mandare-gli-estratti-conto-via-pec).**
In **Calcolo e Invio Estratti Conto** il comando **Invia PEC** manda il
sollecito in PDF per posta certificata, all'indirizzo PEC del cliente, dalla
casella PEC della ditta. La casella si imposta nella nuova sezione **P E C**
della scheda **Comunicazioni** della [ditta](../moduli/anagrafiche/ditte.md), e
il comando è attivo solo per gli utenti con il permesso **Può inviare PEC**
([Utenti](../moduli/anagrafiche/utenti.md)): dopo l'aggiornamento il permesso
è spento per tutti, amministratori compresi, e va attivato a mano; chi lo
riceve mentre lavora deve uscire da Facile e rientrare. La griglia mostra la colonna
**PEC** e la colonna **Ultimo invio**, con data e mezzo dell'ultimo estratto
conto arrivato; prima di mandare di nuovo a chi l'ha già ricevuto in giornata
il programma lo chiede. Il comando **Invii** elenca gli invii fatti al
cliente, riusciti e non, con l'utente che li ha fatti. Le stesse funzioni ci
sono in Facile Next.

**Elaborazioni in background in Facile Next.**
Le procedure lunghe non tengono più ferma la scheda. In alto a destra l'icona
**Elaborazioni** gira finché hai un lavoro in coda o in corso, e un numero
conta quelli conclusi che non hai ancora guardato. Dal suo menu segui
l'avanzamento, mandi in background o annulli un lavoro, scarichi il file che
ha prodotto, riapri il risultato con **Vedi** e rilanci con **Riprova** quelli
che non si sono completati. Il lavoro continua sul server anche se chiudi la
scheda o il browser. Le procedure che funzionano così:

- **Ricalcolo Saldi Contabili**, **Valorizzazione Costi Movimenti**,
  **Aggiungi Movimenti dell'Anno allo Storico**, **Rimuovi Movimenti dell'Anno
  dallo Storico** e **Bilancio di Verifica** partono subito in background: la
  finestra «Elaborazione avviata» chiede se chiudere la scheda, con i pulsanti
  **Chiudi la scheda** e **Resta qui**. Il bilancio arriva come PDF da
  scaricare dal menu **Elaborazioni**, con **Scarica**.
- **Ricalcolo Movimenti di Magazzino**, **Riporto Esistenze Magazzino Anno
  Precedente** e **Rinumerazione Scontrini** mostrano a video fase e
  avanzamento; con **Manda in background** proseguono per conto loro. Il
  ricalcolo del magazzino e il riporto non si possono annullare.

Finché una di queste procedure è in corso, la maschera lo dice in una fascia e
il comando per lanciarla resta spento. Lanciata una seconda volta risponde
«L'elaborazione è già in corso: la trovi nell'icona Elaborazioni in alto.»;
se l'ha lanciata un altro utente, «Elaborazione già in corso, lanciata da»
seguito dal suo nome. Se annulli durante un passo che il database non sa
interrompere, compare «Annullamento in corso: si fermerà al termine del passo
attuale». La domanda di **Annulla** dice cosa resta se il lavoro si ferma a
metà: i saldi e i progressivi IVA restano parziali finché non ripeti il
ricalcolo; i costi già aggiornati e gli scontrini già rinumerati restano
come sono; lo storico torna com'era. I risultati restano disponibili per 7 giorni; dopo, **Vedi**
risponde «Il risultato non è più disponibile: rilancia l'elaborazione».
L'icona **Elaborazioni** c'è anche nella versione web di Facile CRM. Accanto
compare la campanella degli avvisi, solo quando c'è un avviso per te.

**Chat interna in Facile Next e in Facile CRM web.**
Gli utenti abilitati all'accesso web si scrivono fra loro senza uscire dal
programma. L'icona della chat, in alto a destra, mostra il numero dei messaggi
non letti e apre un pannello laterale da qualunque pagina; con il pulsante di
espansione la chat si apre a pagina intera. Ci sono le chat a due, i gruppi e
il canale **Tutti**, dove scrivono e leggono tutti gli utenti web. Solo chi
partecipa a una chat può leggerla: non c'è un accesso dell'amministratore.

- **Messaggi.** **Invio** manda, **Maiusc+Invio** va a capo. Un messaggio può
  contenere emoji (il pulsante con la faccina apre il selettore per
  categorie), rispondere a un altro citandolo, avere reazioni (quelle rapide
  o, con **+**, una qualunque emoji), essere inoltrato in un'altra chat. Il proprio messaggio si modifica entro 15 minuti
  e si elimina sempre: resta la scritta «Messaggio eliminato». Oltre i 10.000
  caratteri compare «Il messaggio supera i 10.000 caratteri: accorcialo o
  invialo come allegato».
- **Allegati.** Fino a 10 MB per file (il limite si cambia nella
  configurazione del servizio); oltre, «Il file «…» supera i 10 MB
  consentiti e non è stato allegato». Le immagini si vedono in anteprima.
- **Chi c'è e chi ha letto.** Accanto al collega si vede se è in linea o
  quando è stato visto l'ultima volta, e «sta scrivendo…» mentre scrive. Sui
  propri messaggi le spunte dicono inviato, consegnato e letto; nei gruppi
  **Letto da** elenca chi ha letto. Nel canale **Tutti** non ci sono spunte.
- **Gruppi.** Qualunque partecipante aggiunge colleghi e rinomina il gruppo;
  solo il responsabile, cioè chi l'ha creato, toglie un partecipante: agli
  altri compare «Solo il responsabile del gruppo può togliere un
  partecipante». Se il responsabile esce o non è più un utente web, il compito
  passa al partecipante presente da più tempo e nel gruppo compare
  «… è ora il responsabile del gruppo». Chi esce o viene tolto continua
  a leggere i messaggi scritti fino a quel momento, non i successivi.
- **Fuori dalla chat.** All'arrivo di un messaggio compaiono un avviso a
  video, il numero nel titolo della scheda del browser, un suono e, a scheda
  nascosta, una notifica di Windows. Ogni chat si può silenziare: i suoi
  messaggi non letti non entrano più nel numero sull'icona; dalle
  impostazioni si spegne il suono o si attiva **Non disturbare** per un'ora o
  fino al mattino dopo.
- **Ricerca.** La casella sopra l'elenco cerca nei messaggi delle proprie chat
  e nei nomi degli allegati. Se la ricerca è troppo estesa risponde «Ricerca
  troppo ampia, aggiungi una parola».
- Una chat a due appena aperta compare al collega solo dal primo messaggio.
- **Elimina chat** toglie la chat solo dal proprio elenco: ricompare al primo
  messaggio nuovo, o quando la si riapre da **Nuova chat**.

Nella scheda dell'utente di Facile Next, fra i permessi di accesso, la casella
**Può fissare i messaggi nella chat Tutti** consente di tenere in alto un
avviso nel canale comune. Il permesso vale dal prossimo accesso, o
ricaricando la pagina. La chat non c'è nel programma per Windows.

**[Il numero di spedizione del vettore nel piede](../moduli/vendite/documento-di-vendita.md#il-numero-di-spedizione).**
Nel piede di ordini clienti, ordini a fornitore, documenti di trasporto e
fatture accompagnatorie c'è il campo **N. Spedizione**, fino a 64 caratteri,
per la lettera di vettura o il codice di tracciamento del corriere. Si può
scrivere anche quando il documento è già emesso e il resto del piede è
bloccato: **F2 - Salva** registra solo lui. Gli ordini arrivati da PrestaShop e
da [Shopify](../moduli/ecommerce/shopify/ordini.md#comunicare-a-shopify-gli-ordini-evasi-o-annullati)
lo ricevono quando vengono comunicati come spediti: si prende dal documento di
trasporto o dalla fattura accompagnatoria che ha evaso l'ordine, altrimenti
dall'ordine stesso. Il campo c'è anche in Facile Next.

**[La fattura elettronica impaginata, senza PDF](../moduli/contabilita/fatture-elettroniche-passive.md#leggere-una-fattura-senza-il-pdf).**
Nelle fatture elettroniche passive e attive il pulsante **Visualizza**
mostra nel browser la fattura impaginata dal suo file XML, anche firmato
`.p7m`, con il foglio di stile dell'Agenzia delle Entrate: niente internet e
niente credito. Lo stesso accade aprendo la fattura dagli allegati della
[prima nota](../moduli/contabilita/gestione-prima-nota.md#note), dove prima
si vedeva il testo del file o serviva un programma per le firme digitali.
**F9 - Visualizza PDF**, quando il PDF non c'è e il servizio di conversione
non lo dà, mostra la fattura impaginata invece del messaggio di errore. Alla
contabilizzazione e al carico di magazzino la mancanza del PDF non ferma più
il lavoro: Facile chiede se acquisirlo subito e, se rispondi **No** o il PDF
non arriva, allega il solo XML. Il foglio si può personalizzare per archivio,
come il logo della ditta.
In Facile Next le fatture elettroniche passive e attive hanno lo stesso
pulsante **Visualizza**, e **Vedi PDF** mostra la fattura impaginata quando il
PDF non è stato acquisito; negli allegati della prima nota i file XML e
`.p7m` hanno il comando **Visualizza** accanto al download. La pagina si può
stampare o scaricare dalla finestra in cui si apre.

**[Il connettore PrestaShop nuovo, per PrestaShop 8.2 e 9](../moduli/ecommerce/prestashop.md).**
FacileToWeb collega Facile a un negozio PrestaShop 8.2 o 9 attraverso il
Webservice del negozio, con le operazioni **961**-**969**:

- **al negozio:** categorie, marchi, fornitori e prodotti, con le taglie e i
  colori come combinazioni, poi immagini, giacenze, prezzi e clienti;
- **da PrestaShop:** gli ordini del sito, ciascuno nell'esercizio del suo anno;
- **ordini spediti o annullati:** il negozio li riceve con il numero di
  spedizione.

Il prezzo pieno viene dal listino `listino_uff` e quello di vendita sul sito
dal listino web, come con Shopify e WooCommerce. L'abbinamento (**962**)
collega i prodotti che ci sono già sul negozio, per codice o EAN, e ritrova per
nome categorie, marchi e fornitori, senza badare a maiuscole e accenti.
L'esecuzione continua (**960**) fa le operazioni scelte a giri, come quella di
Shopify. Ogni operazione manda solo quello che è cambiato, e prima di creare un
oggetto lo cerca sul negozio, per non fare doppioni. Prende il posto del
vecchio connettore per PrestaShop 1.6 (vedi **Voci tolte**): chi lo usava passa
al nuovo come spiegato in
[Passare dal vecchio connettore](../moduli/ecommerce/prestashop.md#passare-dal-vecchio-connettore).

**[WooCommerce: esecuzione continua, abbinamento e stato degli ordini](../moduli/ecommerce/woocommerce.md).**
Il connettore WooCommerce ha tre operazioni nuove:

- **[938 - Esecuzione continua](../moduli/ecommerce/woocommerce.md#lesecuzione-continua-938):**
  fa a giri ordini, prodotti, giacenze, prezzi, stato degli ordini e
  immagini, come quella di Shopify.
- **[939 - Abbinamento](../moduli/ecommerce/woocommerce.md#il-catalogo-gia-sul-negozio-939):**
  collega i prodotti che ci sono già sul negozio, per codice o per codice a
  barre, prima del primo invio. Così i prodotti non vengono creati una seconda
  volta. Ritrova per nome anche categorie, marchi, stagioni, reparti, tabelle,
  colori e taglie, e riconosce le immagini già caricate da Facile, che non si
  ricaricano.
- **[937 - Stato degli ordini](../moduli/ecommerce/woocommerce.md#lo-stato-degli-ordini-937):**
  porta sul negozio a *completato* gli ordini evasi, con il numero di
  spedizione, e ad *annullato* quelli annullati.

**[Provvigioni per sconto](../moduli/magazzino/provvigioni-per-sconto.md).**
La voce nuova **Archivi ▸ Magazzino ▸ Provvigioni per sconto** crea le
tabelle provvigioni: fino a dieci fasce di sconto, ognuna con la provvigione
dell'agente e quella del capo area. Più sconto fa l'agente, meno provvigione
prende. La tabella si assegna all'articolo, nel campo **Tabella provvigioni**
della scheda *Contatori*, e vale per gli agenti che in **Calcolo Provvigione
Da** hanno la voce nuova **TABELLA PROVVIGIONI**.

- **Sulla riga:** Facile guarda lo sconto effettivo e mette le due
  percentuali, che non si scrivono più a mano. Lo sconto effettivo comprende
  gli sconti in cascata, lo sconto merce, lo sconto a valore e quello di
  testata. Oltre l'ultima fascia la provvigione è zero.
- **Articoli senza tabella:** prendono le percentuali di riserva scritte
  sull'agente, **% Senza tabella** e **% Capo area senza tabella**.
- **All'emissione:** le percentuali si fermano. Una tabella cambiata dopo non
  tocca i documenti già emessi, finché non si cambia lo sconto della riga.
- **Cambio d'agente:** le percentuali della tabella si tolgono e la
  provvigione resta solo al nuovo agente.
- **Attribuzioni:** l'*Attribuzione automatica provvigioni mancanti* non dà
  mai a questi agenti la provvigione del listino; se trova righe a zero che la
  tabella coprirebbe, chiede se attribuirle. L'*Attribuzione provvigioni per
  cliente* lascia fuori i loro documenti.

Nell'[anagrafica dell'agente](../moduli/anagrafiche/anagrafica-agenti.md#scheda-generale)
il riquadro delle quindici percentuali ora si chiama **% SCAGLIONI
PROVVIGIONI**, per non confonderlo con la voce nuova. Verso i punti vendita le
tabelle partono prima degli articoli che le usano. Le stesse funzioni ci sono
in Facile Next, anche nella vendita al banco.

**[Il cliente che ha cambiato partita IVA](../moduli/anagrafiche/anagrafica-clienti.md#collegare-un-cliente-che-ha-cambiato-partita-iva).**
Nella scheda *Totali* del cliente il campo nuovo **Cliente Precedente** collega
la nuova anagrafica a quella vecchia. Lo imposta solo un amministratore, e i
collegamenti si concatenano all'indietro. Da quel momento scaduto, note e fido
seguono tutta la catena:

- le [partite scadute](../moduli/vendite/vendita-al-banco.md#le-partite-scadute)
  mostrano le scadenze di ogni cliente della catena con il suo **Subtotale**,
  e il **TOTALE** in fondo; le note dei precedenti seguono quelle del cliente
  scelto;
- il controllo del fido conta anche quello che i precedenti devono ancora
  pagare, e lo dice con *«L'esposizione comprende i clienti precedenti.»*;
- scegliendo il cliente vecchio nella **Vendita** al banco o in un documento
  nuovo compare *«Il cliente è stato sostituito dal cliente … - ….»*;
- un cliente indicato come precedente di un altro non si può eliminare, e il
  collegamento arriva anche con le ricezioni che portano i clienti.

**Controlla Scad.**, nella scheda *Parametri Magazzino* della
[ditta](../moduli/anagrafiche/ditte.md#scheda-parametri-magazzino), ha ora tre
voci: `NO`, `BANCO` (il vecchio `SI`) e `BANCO+DOC.`. Con `BANCO+DOC.` le
partite scadute si aprono, in sola consultazione, anche quando scegli il
cliente in un [documento di vendita](../moduli/vendite/documento-di-vendita.md#quando-si-indica-il-cliente)
nuovo. La finestra delle partite scadute è più larga: note a sinistra,
scadenze a destra, ragioni sociali per intero. Le stesse funzioni ci sono in
Facile Next.

**[Contropartita abituale del fornitore](../moduli/anagrafiche/anagrafica-fornitori.md#impostare-la-contropartita-abituale).**
Nella scheda *Impostazioni* del fornitore il campo nuovo **Contropartita
abituale** (mastro, conto e sottoconto) indica il conto di costo delle sue
fatture, per esempio *Energia elettrica* o *Cancelleria*. Quando una fattura
del fornitore si contabilizza, dalle fatture elettroniche passive, dal
**Controllo Merci in Entrata** o dal **Carico Merci**, le righe di costo della
causale prendono quel conto: basta così una sola causale di acquisto per tutti
i fornitori. Se la causale ha le righe di costo su conti diversi compare
*«Contropartita abituale del fornitore non applicata: la causale contabile non
ha righe sul totale imponibile, oppure le ha su conti diversi.»* e restano i
conti della causale. Un sottoconto usato come contropartita non si può
cancellare. Il campo c'è anche in Facile Next.

**[Esiti delle fatture elettroniche da qualsiasi computer](../moduli/vendite/fatture-elettroniche-attive.md#aggiornare-gli-esiti).**
Il **Cruscotto Fatture Elettroniche** scarica gli esiti da solo all'apertura,
con una barra di avanzamento e il pulsante **Interrompi**; **F2 -
Sincronizza** li riscarica quando si vuole. Basta che sull'utente sia acceso
**Abilita download Stati Fatture Attive**: non serve più un computer abilitato
sulla ditta.

- **Da dove arrivano:** oltre che dall'FTP, gli stati arrivano anche dal web
  service di Digithera, per le fatture inviate via FTP e con le API, per le
  autofatture e per le integrazioni.
- **Linea che cade:** Facile ritenta da solo, e alla sincronizzazione
  successiva riprende da dove era arrivato senza rifare i file già scaricati.
- **Stato della fattura:** è quello dell'ultimo invio e dell'esito più
  significativo; un secondo invio scartato come duplicato non cancella la
  consegna del primo.
- **Controllo annuale:** la prima volta in un anno, su ogni computer, Facile
  propone un controllo che riabbina le notifiche alle fatture. Prima di
  cominciare chiede *«Vuoi eseguire adesso il controllo degli esiti del …?»*,
  con **Esegui adesso**, **Più tardi** e **Non eseguire e non chiedere più**.

In Facile Next il cruscotto e le fatture elettroniche passive hanno il
pulsante **Sincronizza**, che fa lo stesso lavoro.

**[Il cruscotto delle fatture elettroniche rinnovato](../moduli/vendite/fatture-elettroniche-attive.md#la-maschera).**
Il cruscotto mostra insieme fatture e autofatture.

- **Colonne nuove:** **Tipo**, il tipo documento della fattura elettronica
  (TD01, TD04, TD17…), e **Intestatario**, che per le autofatture è il
  fornitore.
- **Filtri:** **Tipo Doc.** sceglie fra `TUTTE`, `FATTURE`, `AUTOFATTURE` e
  `INTEGRAZIONI`. **Filtra** ha una voce per ogni stato, con i nomi della
  legenda, più `DA CONTROLLARE` per scarti, rifiuti, mancate consegne e
  impossibilità di recapito.
- **Icone:** una busta con un tondo colorato, azzurro in viaggio, verde
  arrivata, giallo da guardare, rosso respinta, grigio in attesa. Lo stato che
  prima era *Firmata* ora si chiama *Inviata allo SdI*, e la conservazione
  *Inviata in conservazione*.
- **Esiti:** nella griglia ogni riga dice a parole cosa è successo, per
  esempio *Consegnata al cliente*. Il doppio clic o **F8 - Visualizza Esito**
  apre il file dell'esito, **F7 - Salva Esito** lo salva. Gli stessi comandi
  ci sono nella finestra **Controlla Esiti** del documento, anche per le
  autofatture.

In Facile Next il cruscotto ha le stesse colonne, gli stessi filtri e le
stesse icone, con **Visualizza Esito** e **Salva Esito**; l'esito si legge in
una finestra della pagina, la stessa delle ricevute RENTRI. Anche l'XML delle
autofatture si può esportare.

**[I controlli del Sistema di Interscambio prima dell'invio](../moduli/vendite/fatture-elettroniche-attive.md#note).**
Generando il file della fattura, Facile rifà gli stessi controlli che il
Sistema di Interscambio applica alla ricezione, con le stesse tolleranze:
struttura del file, natura e aliquota IVA, riepiloghi, calcoli di righe,
imponibile e imposta, date, ritenuta, scissione dei pagamenti, codice
destinatario, autofatture e integrazioni. Se un controllo non passa compare
*«Il Sistema di Interscambio scarterebbe questa fattura: …»*, con quello che
non va e il codice del controllo. Con **No** si corregge il documento, con
**Sì** il file viene salvato ma la fattura non parte. Così uno scarto si
scopre subito, non il giorno dopo. Restano al Sistema di Interscambio solo i
controlli sulle sue banche dati, come l'esistenza della partita IVA. Gli
stessi controlli valgono quando la fattura si genera da Facile Next.

**[Registratori Edit con il protocollo nativo (versione beta)](../moduli/casse-bilance/registratori/index.md#i-modelli-in-elenco).**
In **Stampante Fiscale** c'è la voce nuova `EDIT E.D.It NATIVO (9600,N,8,1)`,
per i registratori Edit collegati in seriale con il loro protocollo E.D.It. Il
registratore risponde a ogni comando: un comando rifiutato si ferma con il
messaggio della cassa, e uno scontrino interrotto viene annullato sul
registratore. Facile legge dalla macchina matricola, numero dello scontrino e
azzeramento, e li registra sullo scontrino. Vanno al registratore anche resi,
annulli, versamenti e prelievi, il codice fiscale e il codice lotteria. Va
provato sulla cassa del cliente prima di usarlo tutti i giorni.

**[Cassa automatica Cashmatic attraverso il FacileWebApiService](../moduli/casse-bilance/casse-automatiche/index.md#i-modelli-in-elenco).**
In **Cassa Automatica** c'è la voce nuova `CASHMATIC API`, per la Cashmatic
SelfPay pilotata dal FacileWebApiService, come la
[PagAmico](../moduli/casse-bilance/casse-automatiche/pagamico.md): Facile non
parla con la macchina, chiede al servizio incassi, erogazioni e prelievi. Si
usa come la PagAmico, dal **Pos Touchscreen**, con ++f6++ **Rendiresto** in
vendita e da **Funzioni ▸ Cassa Automatica**. La macchina si dichiara nella
configurazione del servizio; in `cfg\cashmatic.ini` la chiave `id_cassa` dice
quale usare (`0` è la predefinita). La voce `CASHMATIC`, che scambia file con
il programma della Cashmatic, resta com'era.

### Miglioramenti

- **[Vendite in trasfert fuori dal Flusso MOV](../moduli/vendite/flusso-mov.md#cosa-entra-nel-file).**
  Il file MOV per il Ministero non comprende più i documenti con **Tipo
  Vendita** `T` (trasfert), resi compresi: al reso di merce venduta in
  trasfert va dato lo stesso tipo vendita. Se un documento in trasfert era già
  stato comunicato, alla prossima generazione parte la sua cancellazione. Vale
  anche in Facile Next.
- **[Password della posta salvata cifrata](../moduli/anagrafiche/ditte.md).**
  La password del server di posta in uscita, sia quella della ditta sia quella
  personale dell'utente, in archivio non è più leggibile: viene cifrata al
  salvataggio. Al primo avvio dopo l'aggiornamento Facile cifra da solo le
  password già presenti; l'invio delle email continua a funzionare come prima
  e non c'è niente da reinserire. In Facile Next il campo della password si
  presenta vuoto: si scrive solo quando la si vuole cambiare.
- **[Codice Minsan nella stampa dell'anagrafica articoli](../moduli/anagrafiche/stampe-articoli.md).**
  Nella **Stampa Anagrafica** degli articoli, per i medicinali che hanno il
  **Cod. Minsan** il codice esce su una seconda riga sotto la descrizione,
  preceduto dalla parola «Minsan». Gli articoli senza codice si stampano come
  prima.
- **[Fatture elettroniche a cavallo d'anno](../moduli/utility/esercizi-e-chiusure.md).**
  **Nuovo Esercizio** fa partire l'anno nuovo con il numero dei file delle
  fatture elettroniche 200 più avanti di quello del vecchio. Le fatture emesse
  ancora sul vecchio anno dopo il passaggio non prendono più il nome di file di
  quelle del nuovo, e il Sistema di Interscambio non le scarta come doppioni.
- **[Scheda Comunicazioni della ditta](../moduli/anagrafiche/ditte.md).** Il
  riquadro della posta si chiama **E M A I L**, tutti i riquadri hanno la stessa
  larghezza e le etichette hanno il carattere del resto della finestra. Le
  impostazioni del centralino (**P B X**) non ci sono più: il centralino
  Voispeed non si usa più, e con lui spariscono dalla
  [Rubrica](../moduli/anagrafiche/rubrica.md) i pulsanti **Chiama** e **Chiudi**.
- **[Estratti conto](../moduli/scadenze/controllo-crediti.md).** Le colonne
  **Scaduto** e **Da Scadere** mostrano i decimali, e l'esportazione in Excel
  riporta anche la PEC dei clienti.
- **[Aggiorna Catalogo Dati solo sulle tabelle cambiate](../moduli/utility/manutenzione-archivi.md#controlli-e-messaggi).**
  Prima di cominciare la procedura chiede se rifare tutte le tabelle o solo
  quelle cambiate. Con **No**, la risposta preimpostata, confronta campi e
  indici di ogni tabella con il catalogo SQL e ricollega solo quelle diverse o
  che mancano: su una linea ADSL verso il server si passa da qualche ora a
  pochi minuti. Lo stesso confronto lo fa l'aggiornamento automatico degli
  archivi a una versione nuova, che così si accorge anche degli indici
  cambiati. L'archivio delle ditte, poi, non viene più ricollegato a ogni
  aggiornamento senza motivo.

- **[Limitare le chiamate al negozio](../moduli/ecommerce/index.md#limitare-le-chiamate-al-negozio).**
  Con Shopify, WooCommerce e PrestaShop la chiave `chiamate_minuto` del file
  di configurazione fissa quante richieste al minuto riceve il negozio al
  massimo. Serve con gli hosting economici, che dopo molte richieste
  ravvicinate rispondono con una pagina antibot o rifiutano. Con `0`, o senza
  la chiave, non c'è limite, come prima. La chiave `user_agent` cambia il
  nome con cui FacileToWeb si presenta al negozio, per gli hosting che lo
  chiedono.
- **[Il registro dice quanto manca](../moduli/ecommerce/index.md#il-registro-delle-operazioni).**
  Le operazioni lunghe dei connettori scrivono all'inizio quante cose hanno da
  fare e poi, una volta al minuto, a che punto sono e una stima del tempo che
  manca, per esempio *«Giacenze: fatte 2209 di 7211 (30%), mancano 5002,
  circa 53 minuti»*.
- **[WooCommerce: ordini](../moduli/ecommerce/woocommerce.md#gli-ordini).**
  - **Anno:** ogni ordine va nell'esercizio del suo anno, e testata e righe si
    scrivono insieme, quindi in Facile non resta mai un ordine a metà.
  - **Ordini rimasti indietro:** un ordine che non entra si riprova al giro
    dopo.
  - **Cliente già in Facile:** l'ordine non cambia più il pagamento, la
    categoria economica e la ragione sociale.
  - **Valuta:** nuova chiave `valuta`, la valuta degli ordini da importare.
  - **Spese di pagamento:** il contributo PayPal, il supplemento del contrassegno
    e le altre spese in positivo vanno sull'articolo della nuova chiave
    `cod_spese`, o sull'articolo `SPESE`, invece che su quello dello sconto.
  - **Righe senza articolo:** se manca l'articolo di trasporto, sconto o spese,
    il registro lo dice all'avvio e per ogni ordine. Prima ce se ne accorgeva
    solo richiamando l'ordine in fattura.
- **WooCommerce: prodotti cancellati sul negozio.** Un prodotto cancellato a
  mano sul negozio viene scollegato e ricreato al giro dopo. Quando il negozio
  rifiuta un aggiornamento, il registro riporta anche il motivo che ha dato.
- **[Shopify: collezioni già sul negozio](../moduli/ecommerce/shopify/prodotti-e-immagini.md#le-collezioni).**
  Prima di creare una collezione, Facile cerca sul negozio quella con lo stesso
  titolo e la collega, invece di farne una seconda.

- **[Regime fiscale RF21 e descrizioni del formato 1.5](../moduli/anagrafiche/ditte.md#scheda-generale).**
  Nel **Regime Fiscale** di ditta, clienti e fornitori c'è la voce nuova
  `REGIME FORFETARIO DEL TERZO SETTORE`, che il Sistema di Interscambio accetta
  dall'11/01/2027: prima di quella data la fattura non si genera e compare
  *«Regime Fiscale RF21 impostato su Ditta: il Sistema di Interscambio lo
  accetta solo dall'11/01/2027. …»*. Tutte le voci riportano gli articoli di
  legge del formato 1.5, con il riferimento precedente fra parentesi. Anche
  in Facile Next.
- **[Caratteri ammessi nella fattura elettronica](../moduli/vendite/fatture-elettroniche-attive.md#note).**
  Il controllo dei caratteri segue il tracciato su tutti i campi di testo:
  codici e numeri (CUP, CIG, numero d'ordine, contratto, DDT, REA, telefono,
  unità di misura) solo con caratteri semplici, il testo libero anche con le
  lettere accentate. Un `N° 12` viene scritto `N. 12` senza segnalazioni; le
  virgolette curve, i trattini lunghi e gli altri caratteri di un incolla da
  Word diventano quelli semplici, e i caratteri invisibili si tolgono. Gli
  altri casi danno *«… contiene un carattere non valido (…) alla posizione
  …»* con il nome del campo da correggere.
- **[Avviso prima di rimandare una fattura già inviata](../moduli/vendite/fatture-elettroniche-attive.md#rimandare-una-fattura-gia-inviata).**
  Se la fattura ha già un esito compare *«La fattura risulta già consegnata:
  un nuovo invio sarà scartato come duplicato. …»*; se è partita ma l'esito
  non è arrivato, *«La fattura è già stata inviata e l'esito non è ancora
  arrivato: …»*. L'avviso non blocca: **Annulla** rinuncia, **OK** manda lo
  stesso. Non compare nell'invio massivo. Lo stesso avviso c'è in Facile Next.
- **[Fatture elettroniche passive da qualsiasi computer](../moduli/contabilita/fatture-elettroniche-passive.md#note).**
  All'apertura della maschera le fatture nuove si scaricano da sole, con la
  barra di avanzamento e **Interrompi**; basta il permesso **Abilita download
  Fatture Passive** sull'utente. Se la linea cade lo scarico riprende alla
  volta dopo senza rifare i file già presi, e un file già in archivio non
  consuma credito. Se il credito finisce a metà, il riepilogo lo dice con
  *«Credito esaurito: le fatture passive non sono state scaricate.»*
- **[La richiesta di licenza si stampa](../moduli/utility/gestione-licenza.md#richiedere-la-licenza).**
  Nella finestra **Licenza** di un PC ancora senza licenza, **Richiedi
  licenza...** apre il modulo con i dati della ditta da comunicare a R.S.A.
  Ragione sociale, partita IVA, email e telefono sono obbligatori, e il
  programma ne controlla la forma. **F7 - Stampa** prepara il foglio, da
  stampare o salvare in PDF; se l'archivio è già configurato i dati sono già
  compilati.
- **[Scadenziario clienti: filtro per gruppo aziende](../moduli/scadenze/stampe-scadenze.md#stampare-le-scadenze-di-un-gruppo-di-aziende).**
  La stampa, i solleciti e la sintesi dello scadenziario clienti hanno il
  campo **Gruppo Azi.**, con **Escludi** accanto. Con il raggruppamento
  `TIPO PAGAMENTO`, i filtri su categoria economica e zona davano *«Nome di
  campo sconosciuto»*: ora funzionano. Anche in Facile Next.
- **[Stampe magazzino clienti: filtro per canale di vendita](../moduli/magazzino/stampe-magazzino-clienti.md#campi).**
  Il campo **Canale** restringe le stampe ai clienti di un canale di vendita,
  quello che il cliente ha oggi in anagrafica. C'è in tutte le stampe del
  sottomenu tranne il giornale dei prodotti fiscali, anche nel **Confronto
  Vendite - Sostituzioni** e nella **Sintesi Movimenti per Articolo con
  Dettaglio Promozioni**. Anche in Facile Next.
- **[Logo dei documenti per archivio](../moduli/anagrafiche/utenti.md#note).**
  Facile cerca il logo della ditta prima nella sottocartella di `template`
  con il nome dell'archivio, per esempio `template\ROSSI\dit00001.bmp`; se lì
  non c'è, usa quello in `template` come prima. Serve quando sulla stessa
  installazione più aziende, ognuna col suo archivio, hanno ditte con lo
  stesso codice. Vale anche per le stampe di Facile Next.
- **[Prelievo e versamento con i registratori Micrelec](../moduli/casse-bilance/registratori/micrelec.md).**
  Con `MICRELEC G100` e `MICRELEC` il prelievo e il versamento di cassa
  arrivano al registratore, che li stampa. Prima restavano solo in Facile.
- **Ethos: esportazioni più veloci.** L'esportazione dell'anagrafica GDS e
  quella delle vendite leggono l'archivio in un quarto del tempo di prima: 2
  minuti e mezzo invece di quasi 10 per 17.000 righe di anagrafica.
- **Facile Next: ricerche, date e schede.**
  - Nella fascia blu delle ricerche, accanto a **Cerca**, ci sono
    **Aggiungi**, **Scheda**, **Modifica**, **Seleziona** e **Annulla**:
    **Aggiungi** crea un record nuovo senza lasciare la ricerca, **Scheda**
    mostra in sola lettura le linguette della riga scelta, **Modifica** la
    apre. La ricerca degli articoli ha i filtri del programma per Windows:
    deposito, **Solo Articoli con Esistenza Positiva**, **Includi Fuori
    Assortimento** e classificazione.
  - Le date si scrivono con le sole cifre e si completano uscendo dal campo:
    `12` è il 12 del mese in corso, `1212` il 12 dicembre, `121226` e
    `12122026` il 12/12/2026; nei campi con l'ora, dopo uno spazio si scrive
    l'ora.
  - **Invio** passa al campo successivo, saltando quelli in sola lettura; nei
    campi su più righe va a capo.
  - Salvando un record nuovo la scheda resta aperta in modifica; la fascia
    delle linguette è azzurra; i campi evidenziati, come totali e saldi, hanno
    lo stile del programma per Windows, con il saldo negativo in rosso. La
    pagina iniziale ha anche **Commesse** e **Preventivi**.
- **Facile Next: fatture.** In ogni riga dell'elenco delle fatture il tastino
  **Scadenze** mostra in sola lettura le scadenze del documento. Nell'invio
  massivo delle fatture elettroniche la casella **Visualizza anche quelle
  inviate** sta accanto al registro, gli stati sono **Tutte**, **Stampate** e
  **Contabilizzate** con il numero dei documenti, e le fatture già trasmesse
  sono sempre in rosso, quelle con il solo file generato in blu.
- **[Facile Next: Duplica negli articoli](../moduli/anagrafiche/manutenzione-articoli.md#duplicare-un-articolo).**
  Nell'elenco degli articoli il comando **Duplica** crea un articolo nuovo
  copiando quello selezionato, anagrafica e listini, con il codice e la
  descrizione che scrivi, come **Archivi ▸ Articoli ▸ Duplica** di Facile.
- **Facile Next: Excel della contabilità.** Il comando **Esp. Excel** c'è in
  **Gestione Prima Nota** (con tutti i movimenti scelti, non solo la pagina a
  video), nelle schede contabili di clienti, fornitori e conti, nelle
  **Stampe Contabili** (Brogliaccio, Libro Giornale, Libro Mastro, Registri
  IVA, Elenchi IVA, Bilancio di Verifica) e nelle statistiche e liquidazioni.
  Il file ha il nome della schermata, date e importi come valori veri, i
  totali per gruppo e il totale generale.

### Correzioni

- **Solo Bevande. Fatture con più vuoti resi che merce venduta.** Quando la
  cauzione dei vuoti resi supera il venduto, il totale da pagare è negativo e
  la fattura non generava nessuna scadenza: il credito del cliente non
  compariva nello scadenzario. Ora la fattura genera una sola scadenza con
  l'importo negativo, alla prima data prevista dal pagamento. Vedi
  [Tabella vuoti](../moduli/versioni/cauzioni-vuoti.md).
- **SMS con OpenAPI.** I numeri si possono scrivere anche con spazi, punti,
  trattini o con lo `00` davanti al prefisso estero: Facile li porta nel
  formato che il servizio accetta, che prima scartava i numeri scritti in modo
  diverso. Se alcuni destinatari non sono validi, il messaggio parte agli altri
  e Facile elenca quelli scartati; se non ne resta nessuno, lo dice. Sugli
  errori si legge la spiegazione del servizio invece del testo tecnico della
  risposta. Con tutti i servizi, il punto e virgola separa i numeri come la
  virgola, e i numeri scritti con il `+` davanti non si saldano più con il
  successivo né perdono l'ultima cifra. Vedi
  [SMS](../introduzione/menu-file-e-guida.md#sms).
- **Registratori RCH: la ricevuta del POS annullava lo scontrino.** Una riga
  della ricevuta con la parola *Totale* faceva rifiutare lo scontrino al
  registratore con *E05 VOCE TOTALE NON AMMESSA*: Facile la cambiava solo se
  era scritta tutta in maiuscolo, e con lo XON/XOFF non la cambiava affatto.
  Ora diventa *TOT.* in qualunque modo sia scritta, con tutti i collegamenti
  RCH; il simbolo dell'euro della ricevuta si stampa come *EUR* invece che
  con caratteri strani. Vedi
  [La ricevuta del POS](../moduli/casse-bilance/registratori/rch.md#la-ricevuta-del-pos).
- **Registratori Custom con lo XON/XOFF: comandi allineati al manuale del
  costruttore.** Il pagamento con Bancomat lasciava lo scontrino aperto: ora
  esce come pagamento elettronico, come la carta di credito. Facile non
  aspetta più dal registratore una risposta che non arriva, e che dava
  *Cassa OFF-LINE !* a scontrino aperto. Sono stati corretti anche la chiusura
  giornaliera, la lettura dei reparti, l'omaggio e il pagamento con più buoni
  pasto; le lettere accentate e le virgolette nelle descrizioni e nella
  ricevuta del POS non spezzano più i comandi; reso e annullo di uno
  scontrino dello stesso registratore non riportano più la matricola, e per
  l'annullo di uno scontrino di un'altra cassa Facile manda le sue vendite
  prese dall'archivio. La velocità della seriale si imposta nel file nuovo
  `Custom_XonXoff.ini`. Vedi
  [Protocollo XON/XOFF](../moduli/casse-bilance/registratori/custom.md#xon-xoff).
- **Registratori Custom con il protocollo Custom: comandi allineati al manuale
  5.00 del costruttore.** L'annullo di uno scontrino si chiude sul
  registratore; per uno scontrino di un'altra cassa Facile manda le sue
  vendite prese dall'archivio. Il reso non manda più la conferma due volte, e
  un annullo o un reso rifiutato non lascia il documento aperto né si
  registra. Il numero dello scontrino si registra di nuovo dopo ogni vendita.
  Il codice fiscale del cliente entra nel documento come dato
  dell'acquirente; la parola *TOTALE* nelle descrizioni non fa più rifiutare la
  vendita; **Correzione** annulla l'ultima operazione; lo sconto in
  percentuale sul totale della finestra Vendite arriva con il suo importo; i
  punti fedeltà e la ricevuta del POS escono in fondo allo scontrino; il
  display cliente accetta le lettere accentate; nel preconto restano virgole
  e apostrofi; nei resi dalla finestra Vendite il pagamento è in contanti. La
  domanda sull'azzeramento dei reparti compare dopo la chiusura giornaliera
  riuscita, e i codici d'errore hanno la spiegazione del manuale nuovo (per
  esempio *ERR 16 - Fine carta*). Vedi
  [Protocollo Custom](../moduli/casse-bilance/registratori/custom.md#protocollo-custom).
- **Codice lotteria, codice fiscale e punti fedeltà bloccavano il POS.** Se la
  cassa rifiutava uno di questi comandi durante il pagamento, il Pos
  Touchscreen lo rimandava senza fine e restava bloccato, con qualunque cassa.
  Ora compare il messaggio della cassa con **Riprova**, **Annulla** e
  **Ignora**, come per gli altri comandi.
- **Il PDF del sollecito restava nella cartella `tmp`.** Dopo l'invio di un
  estratto conto per email il file temporaneo non veniva cancellato; ora sì.
  Vedi [Controllo crediti](../moduli/scadenze/controllo-crediti.md).

- **WooCommerce: lettere accentate.**
  - Nei nomi e nelle descrizioni dei prodotti le lettere accentate si
    perdevano, insieme ai caratteri che le seguivano: *«Servizio caffè 3
    pezzi»* arrivava come *«Servizio caff3 pezzi»*. In qualche caso il negozio
    rifiutava del tutto il prodotto.
  - Negli ordini importati i nomi dei clienti con gli accenti arrivavano in
    Facile con caratteri strani, e le maiuscole lasciavano minuscola la lettera
    accentata.

  Ora testi e nomi arrivano come sono scritti, per esempio *«DELL'ETÀ»*.
  Vedi [WooCommerce](../moduli/ecommerce/woocommerce.md).
- **WooCommerce e Magento su PostgreSQL: tutto rimandato a ogni giro.**
  Prezzi, giacenze e prodotti già mandati non restavano segnati come inviati,
  e ogni giro li rimandava tutti, con ore di lavoro inutile. Ora si manda solo
  quello che è cambiato.
- **WooCommerce e Magento: invio delle immagini con cataloghi grandi.**
  - Su PostgreSQL, con molte immagini l'invio si fermava subito per memoria
    insufficiente.
  - Con WooCommerce si poteva anche chiudere FacileToWeb.
  - Per le immagini di WooCommerce le nuove chiavi `api_path_media`,
    `utente_media` e `password_media` consentono di usare lo stesso file anche
    nell'esecuzione continua. Vedi
    [WooCommerce](../moduli/ecommerce/woocommerce.md#il-file-di-configurazione).

- **Fatture elettroniche: allegati che restavano dopo la cancellazione.**
  Cancellando un'autofattura restavano in archivio il file inviato, gli esiti
  e le notifiche; per le fatture inviate con le API restava la risposta
  dell'invio. Ora se ne vanno insieme al documento, anche da Facile Next. Vedi
  [Documento di vendita](../moduli/vendite/documento-di-vendita.md#pulsanti-e-comandi).
- **Rate delle scadenze al centesimo.** Il totale da dividere si porta al
  centesimo prima del calcolo, e prima e ultima rata sono arrotondate: le rate
  sommano esattamente al totale del documento. Prima un totale di un centesimo
  poteva non generare la scadenza, e l'ultima rata poteva avere una frazione
  di centesimo. In Facile Next una scadenza così bloccava il salvataggio della
  distinta di incasso con *«Scadenza n. …: importo selezionato maggiore
  dell'importo della scadenza!»*. Vedi
  [Gestione scadenze](../moduli/scadenze/gestione-scadenze.md#note).
- **[Stampa scadenze](../moduli/scadenze/stampe-scadenze.md#campi): elenco
  delle zone.** Il doppio clic o ++f10++ sul campo **Zona** apriva l'elenco
  posizionato sul codice della **Cat. Economica**: ora si apre sulla zona.
- **[Commesse](../moduli/contabilita/commesse.md#scheda-milestonesal) e
  [SAL del subappaltatore](../moduli/contabilita/sal-subappaltatore.md#lelenco-dei-sal):
  avanzamenti nell'ordine di inserimento.** Gli elenchi ordinavano il numero
  del SAL come testo, e *SAL 10* finiva prima di *SAL 2*. Ora elenchi e piano
  di fatturazione seguono l'ordine di inserimento. Anche in Facile Next.
- **Lotti senza codice.** I lotti vuoti, senza codice e senza date, creati in
  passato dal salvataggio dei documenti, comparivano come ultima riga vuota
  dell'elenco dei lotti dell'articolo, che si apriva posizionato lì; in
  Facile Next comparivano come lotti aperti senza nome. Ora sono esclusi,
  tranne nella versione Ortofrutta. In Facile Next i lotti in vendita senza
  scadenza vanno in fondo all'elenco.
- **[Anagrafica clienti](../moduli/anagrafiche/anagrafica-clienti.md#scheda-totali):
  Ricarica.** Ricaricando lo stesso cliente la scheda *Totali* non veniva
  riletta, e restavano a video **Max. Fido**, **Anticipo** e **Fatturato
  Previsto** modificati e non salvati.
- **[Fido superato](../moduli/vendite/documento-di-vendita.md#quando-si-indica-il-cliente).**
  Nel messaggio gli importi hanno il punto delle migliaia e due decimali, per
  esempio *16.285,35*, e il simbolo dell'euro non compare più come punto
  interrogativo.
- **[Messaggi sugli archivi](../moduli/utility/manutenzione-archivi.md#controlli-e-messaggi)
  al centro della finestra principale.** La domanda di aggiornamento degli
  archivi, l'avviso sugli archivi più nuovi del programma, quello di
  **Aggiorna Catalogo Dati** sugli altri computer e quello delle tabelle
  rimaste aperte comparivano sopra la finestra che li apriva, per esempio in
  alto a sinistra da **Scegli Esercizio**. Ora si centrano sulla finestra
  principale.
- **[Registratori 3i](../moduli/casse-bilance/registratori/index.md#le-casse-3i):
  comandi rivisti sul manuale del costruttore.**
  - Facile si accorge quando la cassa rifiuta una riga o un pagamento, che
    prima passavano per riusciti: compare *«La cassa ha rifiutato il comando …
    (XOFF). …»*, o con la cassa in rete *«La cassa ha chiuso la connessione
    dopo il comando …: comando rifiutato.»*.
  - Prima di un annullo o di un reso Facile chiede alla cassa se li accetta;
    se no si ferma con *«La cassa non accetta l'annullo del documento …: …»*.
    Nel **Pos Touchscreen** un annullo rifiutato non si registra. Dopo un
    annullo Facile rilegge dalla cassa il numero del documento di annullo.
  - Il non riscosso generico arriva al registratore; il codice fiscale non ha
    più spazi in coda; il display mostra due righe di 38 caratteri; nella
    ricevuta del POS non ci sono più righe vuote, che la cassa rifiutava.
- **[Registratori Ditron](../moduli/casse-bilance/registratori/index.md#i-modelli-in-elenco):
  comandi rivisti sulla documentazione per i registratori telematici.**
  - Il pagamento con carta di credito arrivava all'Agenzia delle Entrate come
    contanti: ora va come pagamento elettronico. Il buono multiuso non viene
    più registrato come buono pasto.
  - L'annullo si chiude sul registratore con le righe dello scontrino
    originale; prima mandava una vendita sola sul reparto 1, che poteva
    bloccare la cassa. Il reso usa il documento di reso del registratore.
  - Codice fiscale e lotteria partono prima delle vendite; gli importi vanno
    in euro con il punto, e acconto, omaggio e buono monouso non arrivano più
    con un importo sbagliato. Con lo spooler, dopo una riga rifiutata lo
    scontrino non viene più chiuso.
- **[Registratori Edit](../moduli/casse-bilance/registratori/index.md#i-modelli-in-elenco)
  in XON/XOFF: comandi rivisti sul manuale XML7 rev. 3.0.** Il Bancomat
  arriva come pagamento elettronico anche su Zero Top e Seven Top; codice
  fiscale e lotteria partono prima delle vendite; il non riscosso con fattura
  a seguire esce come «segue fattura»; il display scrive le due righe
  separate; l'annullo di uno scontrino di un'altra cassa manda le vendite
  prese dall'archivio.
- **Ethos.** Gli articoli con una promozione scaduta da non più di sette
  giorni arrivavano a Ethos con prezzo di vendita e d'acquisto a zero: ora
  hanno il prezzo di listino. Nell'esportazione delle vendite il primo codice
  a barre non usciva mai. Su PostgreSQL gli scontrini del giorno di partenza
  non venivano esportati. L'importazione degli scontrini scrive ogni scontrino
  tutto insieme: se si interrompe, i file restano per il giro successivo e il
  registro dice a quale scontrino e con quale causale si è fermata.
- **[Genera Dati per Facile Mobile](../moduli/trasferimenti/esportazioni-specifiche.md#preparare-i-dati-per-gli-agenti).**
  Un filtro di un agente che non si può applicare fa saltare quell'agente con
  un messaggio, invece di mandargli dati non suoi. Codici a barre, lotti,
  listini e righe riguardano solo gli articoli e i documenti esportati. I
  file di un agente non finiscono più nello zip del successivo, e le immagini
  già mandate non si rimandano.
- **Operazioni di FacileToWeb su PostgreSQL.**
  [nopCommerce](../moduli/ecommerce/nopcommerce.md#il-periodo-riletto) e la
  sincronizzazione dei listini ripartivano sempre dall'inizio; con più coppie
  di listini le date si spostavano a vicenda, ora ogni coppia ha la sua. I
  fornitori dell'importazione Fenapro non si aggiornavano. L'esportazione
  [DDT - SAMMONTANA](../moduli/trasferimenti/esportazione-documenti.md#ddt-verso-i-fornitori)
  leggeva l'archivio c-tree. Le operazioni lanciate da riga di comando non
  partivano, con *«Ditta 1 non trovata»*. Su tutti gli archivi: l'esportazione
  delle email dei clienti, senza server FTP, lascia il file nella cartella
  `out`; Lasersoft Geri esporta tutti gli articoli, non più i primi 1000.
- **Archivi PostgreSQL.**
  - Molte stampe davano un errore o riportavano i dati di un altro archivio,
    fra cui Elenco Lotti, fatturato e statistiche mensili, scadenze,
    etichette e movimenti dell'articolo; altre non trovavano i dati, come
    Produzione per lotto, Movimenti Articolo, Compleanni e la **Sintesi
    Movimenti per Articolo con Dettaglio Promozioni**.
  - [**Escludi** e i filtri «senza»](../moduli/scadenze/stampe-scadenze.md#note)
    toglievano anche le righe in cui il dato manca, o non le trovavano: nelle
    scadenze e nei solleciti, nella **Stampa Vendite con Ricavo - Margine -
    Ricarico**, nelle schede contabili senza mastro, nella stampa dei banchi.
    Lo stesso in Facile Next.
  - Si fermavano con un errore, fra le altre: **Fabbisogno di Produzione**,
    **Esportazione Movimenti per TeamSystem**, le esportazioni DDT FRONERI e
    GLOBE NESTLE', la ricerca per matricola, le letture dal palmare Android,
    l'incasso dell'assegno nel **Credito Circolante**, la **Stampa Ordini per
    Articolo**.
  - Il [riepilogo delle fatture](../moduli/vendite/riepiloghi-e-statistiche.md#riepilogo)
    raggruppato per **GIORNO E ALIQUOTA IVA** si fermava; su tutti gli
    archivi, poi, due righe uguali di aliquote diverse ne lasciavano una sola.
  - Sugli archivi già in uso nessun utente si salvava, e il lotto scelto
    dall'elenco in fattura si perdeva.
- **Facile Next.**
  - Con l'agente su **CATEG. MERCEOLOGICA** ogni riga con uno sconto prendeva
    provvigione zero.
  - Emettendo, annullando o cancellando una fattura con ENASARCO, i totali
    ENASARCO della ditta si aggiornavano su tutti gli esercizi.
  - [Aliquote IVA](../moduli/contabilita/aliquote-iva.md#scheda-generale): il
    campo **Natura** restava vuoto aprendo un'aliquota dopo un'altra, e al
    salvataggio si scriveva la prima natura dell'elenco.
  - Le [descrizioni degli articoli](../moduli/anagrafiche/anagrafica-articoli.md#scheda-generale)
    si fermavano a 45 caratteri: ora arrivano a 127, come nel programma per
    Windows.
  - La tendina **Regime Fiscale** del fornitore era ferma a RF19, con le
    descrizioni vecchie: ora è quella di ditta e clienti.
  - La [ricerca delle causali di magazzino](../moduli/magazzino/causali-magazzino.md#lelenco-delle-causali)
    indicava carico al posto di scarico e viceversa; la casella **Cerca** dello
    scadenziario non trovava le scadenze per numero.
  - **Controlla Esiti** non faceva niente, e il pulsante **Portale Fatture**
    non apriva il portale: ora funzionano.
  - Le note scritte dal programma per Windows comparivano con una riga vuota
    dopo ogni riga.
  - La [Valorizzazione Costi Movimenti](../moduli/utility/manutenzione-archivi.md#valorizzazione-costi-movimenti)
    su PostgreSQL si fermava sui movimenti senza orario.

### Voci tolte

Il vecchio connettore per **PrestaShop 1.6**, con le operazioni **900** e
**901** di FacileToWeb, non c'è più. Al suo posto c'è il
[connettore PrestaShop](../moduli/ecommerce/prestashop.md) nuovo, con le
operazioni 960-969, che funziona con PrestaShop 8.2 e 9. Un file del vecchio
connettore rimasto pianificato non fa più niente e lo scrive nel registro.

!!! warning "Chi ha ancora il negozio su PrestaShop 1.6"

    Con questa versione il negozio non riceve più catalogo, giacenze e prezzi
    e non manda più gli ordini. Prima di aggiornare Facile va aggiornato il
    negozio a PrestaShop 8.2 o 9; poi si passa al connettore nuovo come
    spiegato in [Passare dal vecchio connettore](../moduli/ecommerce/prestashop.md#passare-dal-vecchio-connettore).

Dalla scheda **Fatture Elettroniche** della [ditta](../moduli/anagrafiche/ditte.md#scheda-fatture-elettroniche)
sono tolti **Computer abilitato download Stati Fatture Attive** e **Computer
abilitato download Fatture Passive**, anche in Facile Next: esiti e fatture
ricevute si scaricano da qualsiasi computer, con il permesso sull'utente.

Le operazioni **908** e **909** di FacileToWeb, chiusura e controllo dei
documenti con merce in transito, non ci sono più. Il comando **Rimozione flag
Merce in Transito per Bolle e DDT** del menu resta.

**Genera Dati per Facile Mobile** esporta solo nel formato JSON: il formato
CSV/TXT non c'è più.

## Versione 2026 B11.00

### Nuove funzioni

**[Registratori RCH con il web service](../moduli/casse-bilance/registratori/rch.md#web-service).**
In **Stampante Fiscale** c'è la voce nuova `RCH WEB SERVICE`, per i Print!F RT
collegati in rete: Facile parla direttamente con il registratore, senza
programmi da installare, e il registratore risponde a ogni comando. Facile sa
se lo scontrino è uscito prima di registrare la vendita, mostra l'errore della
cassa con il suo codice e la sua descrizione, annulla da solo un documento
rimasto aperto, e registra su ogni scontrino il numero, l'azzeramento e la
matricola letti dalla macchina. Sul registratore servono il Protocollo PC su
STANDARD e la risposta estesa del web service; indirizzo e forme di pagamento
stanno nel file `RCH_WebService.ini`. Il manuale dice
[con quali modelli](../moduli/casse-bilance/registratori/rch.md#quali-modelli)
si può usare.

**[Registratori Custom con il web service (versione beta)](../moduli/casse-bilance/registratori/custom.md#web-service).**
In **Stampante Fiscale** c'è la voce nuova `CUSTOM WEB SERVICE`, per i
registratori Custom di terza generazione collegati in rete (K3, Q3X, P3-N,
JSmart, Big Plus, KubeX, VKP80III, Fusion, Edge): Facile manda al registratore
lo scontrino intero, senza programmi da installare, e il registratore
risponde. Facile sa se lo scontrino è uscito prima di registrare la vendita,
mostra l'errore della cassa con il suo codice e la sua descrizione, annulla da
solo un documento rimasto aperto, e registra su ogni scontrino il numero,
l'azzeramento e la matricola letti dalla macchina. Indirizzo e forme di
pagamento stanno nel file
[Custom_WebService.ini](../assets/modelli/Custom_WebService.ini), che si scarica
dal manuale. Il collegamento è in **versione beta**: è scritto sul manuale del
costruttore e va collaudato sul registratore prima dell'uso.

### Miglioramenti

- **Pos Touchscreen, matricola del registratore.** All'apertura il Pos chiede
  la matricola al registratore, con la stessa regola per tutte le casse. Se il
  registratore la comunica ed è diversa da quella delle
  [Impostazioni Postazione](../moduli/utility/impostazioni-postazione.md),
  Facile mostra le due matricole e chiede se aggiornare quella impostata: con
  **Sì** la salva e prosegue, con **No** il Pos non si apre. Se il registratore
  non la comunica, vale quella delle impostazioni; se manca anche quella, il Pos
  non si apre. Su una postazione nuova, con una cassa che comunica la matricola,
  non serve più scriverla a mano.
- **Vendita al banco, documenti richiamati.** Quando con **F6 - Dati** si
  richiamano righe senza codice articolo da un ordine, un preventivo o un DDT,
  il programma avvisa e ne elenca descrizione e importo. Prima quelle righe,
  per esempio le spese di spedizione di un ordine WooCommerce senza l'articolo
  del trasporto, restavano fuori dal banco senza avviso e la fattura o lo
  scontrino uscivano con un totale più basso dell'ordine. Vedi
  [Vendita al banco e POS](../moduli/vendite/vendita-al-banco.md#fatturare-quello-che-e-sul-banco).

### Correzioni

**Casse e Bilance**

- [Registratori telematici RCH](../moduli/casse-bilance/registratori/rch.md),
  voci `RCH XON / XOFF (9600,N,8,1)` e `RCH XON / XOFF LAN`, riviste sui
  manuali del Print!F RT e del Print! 3.0 RT: acconto, omaggio e buono
  monouso arrivano al registratore nella forma che si aspetta, con il reparto;
  i buoni pasto in quantità portano il totale e il numero dei buoni; nelle
  vendite con quantità la quantità precede la descrizione; il codice fiscale
  del cliente arriva senza spazi in coda. La
  lettura e l'azzeramento dei reparti, che il registratore non prevede, ora
  danno un messaggio invece di mandare un comando ignorato.
- [Registratori telematici RCH](../moduli/casse-bilance/registratori/rch.md#multidriver-di-rch),
  voce `RCH MULTIDRIVER SERVER`, rivista sul manuale del protocollo RCH: il
  documento di reso ora si apre correttamente e le righe da rendere arrivano
  nella forma prevista per i registratori telematici; reso e annullo di un
  documento emesso da un altro registratore riportano la sua matricola
  invece di essere registrati come documenti di un altro apparecchio; i buoni
  pasto che chiudono a saldo portano il numero dei buoni; nelle righe dei
  documenti gestionali e della ricevuta del POS la barra, le parentesi tonde
  e la parola TOTALE, che il registratore rifiuta, vengono sostituite.
- [Registratori telematici RCH](../moduli/casse-bilance/registratori/rch.md#punti-fidelity-codice-a-barre-e-buoni-sconto),
  tutte le voci: i punti fidelity escono dentro lo scontrino; il codice a
  barre dello scontrino esce in fondo allo scontrino se sulla cassa è accesa
  l'opzione FIDELITY, altrimenti su un documento non fiscale subito dopo; il
  buono sconto resta su un documento non fiscale, ora con il codice a barre
  anche con il Multidriver. Ai codici a barre viene aggiunta la cifra di
  controllo, senza la quale il registratore non li stampava. Con lo XON/XOFF e
  con il Multidriver l'opzione si dichiara con la nuova chiave `fidelity` di
  `rch.ini` e di `RCH_Multidriver.ini`, che deve corrispondere alla cassa.
- [Registratori telematici RCH](../moduli/casse-bilance/registratori/rch.md),
  voce `RCH WEB SERVICE`: la lettura e l'azzeramento dei reparti, che il web
  service non prevede, ora danno un messaggio chiaro invece dell'errore 101
  della cassa; gli errori 101 e 103 del registratore hanno la loro
  descrizione. Con tutte le voci RCH il riepilogo stampato del prelievo e del
  versamento di cassa esce con le colonne allineate.
- **Prelievo e versamento di cassa:** nella finestra dei tagli di banconote e
  monete i pulsanti e i campi si vedono subito, senza doverci passare sopra con
  il mouse.

- [Registratori telematici Custom](../moduli/casse-bilance/registratori/custom.md),
  voci `CUSTOM XON / XOFF (19200,N,8,1)` e `CUSTOM PROTOCOL`: il non riscosso
  generico ora arriva al registratore (prima lo scontrino restava aperto); il
  versamento e il prelievo di cassa vengono mandati al registratore; i buoni
  pasto con più buoni portano l'importo totale; con `CUSTOM PROTOCOL` lo
  scontrino si registra con il numero e l'azzeramento letti dal registratore;
  la ricevuta del POS bancario sulle casse collegate in seriale non viene più
  mandata a un collegamento di rete che non c'è.

**Vendite**

- Fattura elettronica: l'IBAN della banca nei dati di pagamento veniva
  riportato solo se aveva almeno 27 caratteri, la misura degli IBAN italiani.
  Gli IBAN esteri più corti, per esempio quelli lituani di Revolut da 20
  caratteri, restavano fuori. Ora passa qualunque IBAN che abbia la forma
  prevista dal tracciato della fattura elettronica; quelli italiani devono
  avere esattamente 27 caratteri. Un IBAN con degli spazi non viene più
  inserito dopo l'avviso, perché il Sistema di Interscambio lo scarterebbe. Vedi
  [Banche](../moduli/contabilita/banche.md#note).

**Trasferimenti**

- [Esportazione Sellout - U.DI.AL](../moduli/trasferimenti/esportazione-documenti.md#note):
  le righe date in omaggio venivano contate due volte, nella riga degli omaggi
  e anche fra le vendite dello stesso articolo e canale; ora stanno solo nella
  riga degli omaggi. Il totale delle vendite in euro non cambia, le quantità
  vendute sì. Una vendita più piccola di una confezione usciva con quantità 0
  accanto al suo importo: ora esce con quantità 1. Il codice a barre non
  veniva mai riportato: ora esce l'ultimo EAN a 13 cifre dell'articolo, se
  c'è. Sugli archivi PostgreSQL l'esportazione si fermava con un errore: ora
  funziona.

## Versione 2026 B10.00

### Nuove funzioni

**[Buoni sconto](../moduli/vendite/buoni-sconto.md).** Le regole del buono che
esce in cassa a fine scontrino ora stanno in un file di testo per ditta,
`buoni_sconto_<codice ditta a 5 cifre>.ini` nella cartella **cfg** (oppure
`buoni_sconto.ini` per tutte le ditte). Si possono stabilire fino a cinque
fasce di spesa, un periodo di emissione, la validità del buono, fissa o
relativa, e le righe in testa e in coda. Nel [manuale](../moduli/vendite/buoni-sconto.md)
c'è un modello da scaricare.

- **Buono in percentuale.** Il buono può valere una percentuale del totale dello
  scontrino, per esempio il 10% per chi spende almeno 50 euro. La percentuale
  serve solo a calcolare il buono al momento dell'emissione, arrotondato al
  centesimo: esce sempre un buono solo, a valore, e si usa al banco come gli
  altri.
- **Formato di stampa 3, personalizzato da file.** Il **Formato Stampa** della
  [ditta](../moduli/anagrafiche/ditte.md#scheda-fidelity-buoni-sconto) accetta
  anche il numero 3: il buono contiene solo le righe di testa, il codice a
  barre e le righe in coda scritte nel file. I formati 0, 1 e 2 sono come prima.

### Miglioramenti

- **Buoni sconto**: il buono esce anche quando il totale dello scontrino è
  **uguale** alla spesa della fascia (prima serviva un totale maggiore).
- **Buoni sconto**: se il file non c'è, è sbagliato o è salvato in UTF-8
  con BOM, il buono non esce e il motivo è scritto nel file degli errori
  `sqlerr.txt` della cartella `log`, invece di non uscire senza spiegazioni. La
  vendita non si ferma. Un file in UTF-8 senza BOM, invece, viene letto, ma le
  lettere accentate escono sbagliate: va salvato in ANSI.
- **Buoni sconto**: nelle righe di testa e di coda `{DAL}` e `{AL}` stampano
  la data con il trattino (`09-12-2026`) e `{VALORE}` l'importo con il punto
  (`5.73 EURO`). Sulle casse diverse da Epson e dai registratori 3i la barra
  `/` e la virgola `,` scritte nelle righe del file escono come spazi: nel tuo
  testo usa `-` e `.`.
- **Buoni sconto** con le stampanti Epson e i registratori `MICRELEC G100`: se
  la cassa rifiuta un comando mentre stampa il buono, la stampa si ferma al
  primo errore invece di continuare riga per riga, che sull'Epson voleva dire
  una finestra per ogni riga. Il buono resta registrato, gli altri buoni dello
  stesso scontrino non si emettono e il motivo va nel file degli errori. Il
  buono registrato ma non stampato non si può ristampare. Vedi
  [Quando la cassa non stampa il buono](../moduli/vendite/buoni-sconto.md#quando-la-cassa-non-stampa-il-buono).
- **Buoni sconto**: su tutte le casse le lettere accentate delle righe del
  buono, e delle altre righe stampate fuori dallo scontrino fiscale, escono
  senza accento (`CAFFÈ` diventa `CAFFE`) invece che come spazi.
- [Micrelec G100](../moduli/casse-bilance/registratori/micrelec.md#lo-scontrino):
  se i pagamenti non coprono il totale del registratore, per esempio per un
  centesimo di arrotondamento, Facile chiude lo scontrino saldando il residuo
  in contanti. Se la cassa non lo chiude, compare un avviso con **Riprova** e
  **Annulla**, e con **Annulla** la vendita non viene registrata.
- **Buoni sconto** con i [registratori 3i](../moduli/casse-bilance/registratori/index.md#buoni-sconto-e-codice-a-barre-dei-resi):
  le righe del buono non superano i 38 caratteri che la cassa stampa (il
  formato 0 si stringe, con la sua cornice), la virgola e la barra restano, e
  con la cassa irraggiungibile la stampa del buono si ferma al primo comando
  non partito invece di aspettare riga per riga; il motivo va nel file degli
  errori.
- [Registratori 3i](../moduli/casse-bilance/registratori/index.md#le-casse-3i):
  il codice a barre dei resi esce con 13 cifre, come vuole il manuale della
  cassa; gli sconti e le maggiorazioni in percentuale arrivano alla cassa con
  al massimo due decimali. Il **Pos Touchscreen** si apre anche con una 3i che
  non risponde alla richiesta di matricola e azzeramento, come le più vecchie:
  compare un avviso e gli scontrini si registrano senza numero di azzeramento.
  Con la voce `3I XON / XOFF LAN` e il log della comunicazione attivo, il file
  `socket_log.txt` riporta anche la risposta della cassa alla richiesta del
  numero dello scontrino.
- **Buoni sconto** con le [casse DTR](../moduli/casse-bilance/registratori/index.md#buoni-sconto)
  in rete: con la cassa irraggiungibile la stampa del buono si ferma al primo
  comando non partito invece di aspettare riga per riga; il motivo va nel file
  degli errori. Su tutte e due le voci DTR la parola `TOTALE` delle righe del
  buono esce come `TOT.`: la DTR, nel documento gestionale, non stampa la riga
  che la contiene.
- [Casse DTR](../moduli/casse-bilance/registratori/index.md#le-casse-dtr): la
  matricola letta dal registratore si registra negli scontrini ed è quella
  proposta nel documento di reso, al posto di quella delle Impostazioni
  Postazione. Dopo il pagamento Facile controlla che lo scontrino sia chiuso
  e, se è rimasto aperto, lo chiude saldando il residuo in contanti; se non ci
  riesce compare un avviso con **Riprova** e **Annulla**. Nelle descrizioni
  degli articoli le lettere accentate escono senza accento invece che come
  spazi, e la parola `TOTALE` diventa `TOT.`. Con la voce `DTR XON / XOFF LAN`
  e il log della comunicazione attivo, il file `socket_log.txt` riporta la
  risposta della cassa alla richiesta di stato.
- [Micrelec](../moduli/casse-bilance/registratori/micrelec.md), con
  `MICRELEC` e `MICRELEC G100`: la maggiorazione a valore sulla riga esce
  sullo scontrino come `MAGGIORAZIO` invece che come `SCONTO`.

### Correzioni

**Casse e Bilance**

- Stampanti fiscali Epson programmate perché il pagamento non chiuda lo
  scontrino: lo scontrino restava aperto, la vendita successiva lo annullava
  sulla stampante, e intanto Facile lo registrava come incassato; anche il
  buono sconto, rifiutato dalla stampante, non usciva. Ora Facile chiude lo
  scontrino dopo il pagamento. Se non ci riesce lo dice, con **Riprova** e
  **Annulla**, e con **Annulla** la vendita non viene registrata: vedi i
  [messaggi della chiusura dello scontrino](../moduli/vendite/vendita-al-banco.md#quando-si-chiude-lo-scontrino).
  Con la programmazione usuale, in cui il pagamento chiude lo scontrino, non
  cambia nulla.
- [Micrelec](../moduli/casse-bilance/registratori/micrelec.md#collegamento-con-il-programma-di-micrelec-micrelec),
  voce `MICRELEC`: il codice a barre del buono sconto esce in formato EAN-13,
  come con `MICRELEC G100`, mentre prima poteva non uscire; il codice fiscale o
  la partita IVA del cliente arrivano al registratore come dato del documento
  invece che come riga di commento; nelle descrizioni la parola TOTALE, che il
  registratore rifiuta, diventa `TOT.`, la barra `/` diventa uno spazio e le
  lettere accentate escono senza accento.
- [Registratori 3i](../moduli/casse-bilance/registratori/index.md#numero-dello-scontrino-e-azzeramento):
  Facile chiedeva il numero dello scontrino anche dopo la chiusura, mentre la
  cassa stampava. Se la cassa non rispondeva restava fermo una decina di
  secondi senza avvisare e registrava lo scontrino **con numero 0**, buttando
  il numero giusto letto al pagamento. Ora il numero si legge una volta sola,
  al pagamento; se la cassa non risponde o rifiuta la richiesta il pagamento
  parte lo stesso, invece di fermarsi, e il motivo va nel file degli errori. In
  **Vendita** anche il numero di azzeramento si legge prima dello scontrino e
  non dopo. La casella **Disabilita Numerazione Scontrini** delle
  [Impostazioni Postazione](../moduli/utility/impostazioni-postazione.md) ora
  toglie tutte le richieste del numero, anche in **Vendita**.
- Registratori 3i nel **Pos Touchscreen**: sul pagamento non arrivato alla
  cassa la finestra d'errore proponeva **Ignora**, che registrava la vendita
  con lo scontrino ancora aperto sulla cassa. Ora ci sono solo **Riprova** e
  **Annulla**: vedi [il pagamento non riuscito](../moduli/casse-bilance/registratori/index.md#il-pagamento-non-riuscito).
- Registratori 3i in **Vendita**, con il codice a barre dei resi: il buono
  sconto usciva in mezzo all'appendice dello scontrino annunciata alla cassa;
  ora esce dopo, come nel **Pos Touchscreen**.
- [Casse DTR](../moduli/casse-bilance/registratori/index.md#matricola-numero-dello-scontrino-e-azzeramento)
  in rete: con la funzione ECHO della cassa accesa Facile non riusciva a
  leggere la risposta alla richiesta di stato, e il **Pos Touchscreen** non si
  apriva; a scontrino aperto, poi, il numero dello scontrino letto era più
  basso di due, e la richiesta fatta prima di ogni pagamento, se non riusciva,
  fermava il pagamento. Ora matricola, numero e azzeramento si leggono con
  l'ECHO acceso o spento, una volta sola, subito dopo il pagamento, e il
  pagamento non si ferma più.
- Casse DTR nel **Pos Touchscreen**: sul pagamento non arrivato alla cassa la
  finestra d'errore proponeva **Ignora**, che registrava la vendita con lo
  scontrino ancora aperto. Ora ci sono solo **Riprova** e **Annulla**, come con
  le 3i.
- Casse DTR seriali: Facile non leggeva dalla cassa né il numero dello
  scontrino né l'azzeramento, e registrava numero 0 e azzeramento 1; i
  **buoni pasto** si pagavano moltiplicati per il loro numero (due ticket da 7
  euro per 28 euro); il codice fiscale del cliente usciva come riga di testo e
  non come dato del documento. Ora numero, azzeramento e matricola si leggono,
  i buoni pasto valgono il loro taglio e il codice fiscale arriva alla cassa
  come quello del cliente.
- Casse DTR in rete: la partita IVA del cliente arrivava alla cassa allungata
  con degli spazi fino a 16 caratteri, e la cassa non la riconosceva come
  partita IVA. Ora arriva con le sue 11 cifre. Il versamento e il prelievo di
  cassa restavano aperti sul registratore, in pagamento: ora si chiudono come
  con la voce seriale.
- [Casse DTR](../moduli/casse-bilance/registratori/index.md#la-cassa-in-errore-dopo-il-pagamento):
  se la cassa rifiutava un comando della vendita — per esempio la riga di un
  reso con un prezzo diverso da quello dello scontrino d'origine — andava in
  errore e non emetteva lo scontrino, ma Facile registrava la vendita lo
  stesso, senza avvisare. Ora compare un messaggio con il codice d'errore della
  cassa, con **Riprova** e **Annulla**, e con **Annulla** la vendita non viene
  registrata; lo stesso con la carta finita.
- [Casse DTR, annullo](../moduli/casse-bilance/registratori/index.md#lannullo-di-un-documento-commerciale):
  dal **Pos Touchscreen** un annullo rifiutato dalla cassa — per esempio di
  uno scontrino che sulla cassa non c'è — si registrava lo stesso, e un annullo
  riuscito si registrava con il numero dell'ultima vendita. Ora Facile rilegge
  lo stato della cassa dopo l'annullo: se la cassa lo rifiuta compare un
  messaggio con il codice d'errore, e con **Annulla** l'annullo non si
  registra; se lo esegue, si registra con il numero del documento di annullo.
- [Pos Touchscreen](../moduli/vendite/vendita-al-banco.md#quando-si-chiude-lo-scontrino):
  dopo **Annulla** su un errore della cassa alla chiusura dello scontrino la
  schermata restava quella della vendita chiusa, con il resto e lo sfondo
  verde, come se fosse registrata. Ora mostra **VENDITA NON REGISTRATA** con
  lo sfondo rosso, con tutte le casse.
- Casse DTR: nel file degli errori `sqlerr.txt` una cassa in errore dopo il
  pagamento risultava come *stato della cassa non letto*, e da **Vendita**,
  dopo un errore nel Pos, la riga non compariva. Ora la riga dice l'errore e
  il momento, per esempio *Cassa DTR: la cassa segnala l'errore 33 dopo il
  pagamento: scontrino non emesso*.

### Voci tolte

Dalla scheda **Fidelity - Buoni Sconto** della ditta sono spariti i campi
**Soglia Erogazione Buono**, **Inizio Validità (Giorni)**, **Durata (Giorni)**,
i quattro **Valore** per listino e i sette moltiplicatori del valore, uno per
giorno della settimana.

!!! warning "Chi usava quei campi deve scrivere il file"

    I valori che erano nella ditta **non sono stati travasati** nel file. Chi
    emetteva buoni sconto deve scrivere il file di configurazione, partendo dal
    [modello](../moduli/vendite/buoni-sconto.md): finché il file non c'è, con
    l'emissione attiva **non esce nessun buono** e il motivo è annotato nel
    file degli errori.

!!! warning "Se nella cartella cfg c'è già un buoni_sconto.ini"

    Da questa versione il file `buoni_sconto.ini` della cartella **cfg** vale
    anche per la vendita al banco e POS, che prima non lo leggeva. Se il file
    c'è già, con l'emissione attiva nella ditta la cassa comincia a emettere i
    buoni con le fasce e la validità scritte lì: **controllale prima di
    aggiornare**, e se il file non serve più toglilo o rinominalo. I dettagli
    sono nel [manuale dei buoni sconto](../moduli/vendite/buoni-sconto.md#note).

## Versione 2026 B09.00

### Nuove funzioni

**[Licenza digitale](../moduli/utility/gestione-licenza.md).** Facile si
attiva con un seriale, uguale per tutte le postazioni della licenza, dalla
nuova finestra **Utility ▸ Licenza...**; senza Internet si attiva scambiando
due file con R.S.A. Sui PC già attivati con la licenza precedente il
passaggio avviene da solo al primo avvio con Internet, con la stessa edizione
e gli stessi moduli. I moduli a pagamento — connettore e-commerce, casse
automatiche, scambio dati FTP ed etichette elettroniche — valgono per la
postazione a cui sono assegnati: senza il modulo la funzione non parte e
avvisa di rivolgersi a R.S.A. Software, anche nelle operazioni automatiche
dello scambio con i punti vendita e di Spree. Lo scarico del listino aggiornato dei
tabacchi richiede il canone di assistenza in regola e non è disponibile in
prova.

**[Gestione farmaceutica](../moduli/anagrafiche/ditte.md#attivare-la-gestione-farmaceutica).**
Per chi distribuisce medicinali, una nuova casella delle **Impostazioni
Protette** della ditta, **Usa Gestione Farmaceutica**, aggiunge alle maschere i
dati che servono per la tracciabilità del farmaco presso il Ministero della
Salute:

- sugli [articoli](../moduli/anagrafiche/anagrafica-articoli.md), il **Cod.
  Minsan** e la casella **Soggetto a Tracciabilità**. Il codice si controlla al
  salvataggio: 9 cifre, oppure la lettera E seguita da 8 cifre;
- sui [clienti](../moduli/anagrafiche/anagrafica-clienti.md), nella scheda
  **Impostazioni**, il tipo e il codice ministeriale del destinatario, del
  committente e dell'intestatario della fattura;
- sulle [destinazioni](../moduli/anagrafiche/destinazioni-diverse.md) dei
  clienti, il tipo e il codice ministeriale del destinatario;
- sui [depositi](../moduli/magazzino/depositi.md), il **Cod. Sito NSIS**;
- sulle [causali di magazzino](../moduli/magazzino/causali-magazzino.md), il
  **Tipo Mov. Ministero**, con i 29 tipi previsti.

Con la casella spenta non cambia nulla: i campi nuovi non compaiono.

**[Dato Vendita Fornitori](../moduli/vendite/dato-vendita-fornitori.md).**
Nel nuovo menu **Vendite ▸ Gestione Farmaceutica**, che compare solo con la
gestione farmaceutica attiva, il report mensile per i fornitori in conto
deposito: i pezzi usciti con i DDT trasfert del mese, meno i resi dei clienti,
per località e articolo, con una colonna per deposito. Scrive un file Excel per
fornitore nella cartella **out**, nel formato concordato con i fornitori, e
prima elenca gli articoli senza Minsan e i clienti senza CAP.

**[Flusso MOV](../moduli/vendite/flusso-mov.md) e [Registro Trasmissioni MOV](../moduli/vendite/registro-trasmissioni-mov.md).**
Nello stesso menu, il file MOV della tracciabilità del farmaco per il
Ministero della Salute. Dai documenti di merce a clienti e fornitori, con le
causali che hanno il tipo movimento e gli articoli soggetti a tracciabilità,
il programma prepara un'anteprima con i primi invii, le rettifiche e le
cancellazioni, ferma i documenti con dati mancanti e scrive il file XML
controllato contro lo schema del Ministero. Il registro tiene tutto quello che
è partito, con l'ID di caricamento del portale NSIS e gli scarti da
rimandare. All'avvio, se nell'ultimo mese ci sono movimenti non ancora
comunicati, un promemoria propone di aprire il Flusso MOV. Per i rientri ai fornitori, l'[anagrafica fornitori](../moduli/anagrafiche/anagrafica-fornitori.md)
ha ora anche tipo e codice ministeriale, e la riga ministeriale vale anche
per le destinazioni dei fornitori.

**[DDT trasfert di un solo fornitore](../moduli/vendite/documento-di-vendita.md#emettere-un-ddt-trasfert).**
Un DDT con **Tipo Vendita** `T` si emette solo se gli articoli hanno un
fornitore in comune, come fornitore abituale o come alternativo. Il programma
avvisa già mentre si scrivono le righe, quando si passa il tipo vendita a `T`
e quando la vendita al banco registra il DDT; alla stampa un DDT senza
fornitore comune resta salvato, e il messaggio dice quale articolo o quali
fornitori correggere. Il fornitore comune viene registrato sul DDT a ogni
salvataggio, e il riepilogo delle competenze per fornitore lo trova anche sui
DDT emessi senza nota del fornitore.

!!! warning "Vale per tutti i DDT trasfert"

    Il controllo non dipende dalla gestione farmaceutica. Chi oggi emette DDT
    trasfert con articoli di fornitori diversi, o con articoli senza
    fornitore, dopo l'aggiornamento non riuscirà più a stamparli finché non
    completa i fornitori in anagrafica o divide il DDT.

**[Registratori Micrelec G100 in rete](../moduli/casse-bilance/registratori/micrelec.md).**
Nuova voce `MICRELEC G100` della **Stampante Fiscale**: i registratori Axon
Micrelec della serie G100 si collegano direttamente in rete, senza il
programma di Micrelec. Facile manda le righe mentre batte lo scontrino e
riceve l'esito di ognuna: un errore compare sulla riga che l'ha causato, e uno
scontrino interrotto a metà viene annullato sulla cassa. Numero dello
scontrino, ultimo azzeramento e matricola si leggono dalla cassa, e c'è il
display cliente `MICRELEC G100`. La voce `MICRELEC` resta com'era.

### Miglioramenti

- [Versioni in rete](../introduzione/primo-accesso.md#programma-e-archivi-di-versioni-diverse):
  i computer con build diverse della stessa versione — per esempio 2026 B09.01
  e 2026 B09.03 — lavorano insieme sugli stessi archivi, senza dover
  aggiornare tutti. L'aggiornamento serve solo quando cambiano l'anno o il
  numero dopo la B. Con gli archivi SQL l'aggiornamento degli archivi parte da
  solo, senza domanda; se una tabella è in uso su un altro computer si ferma
  dopo qualche secondo e riprende al riavvio, invece di bloccare la rete.
- [Cambio ditta](../introduzione/primo-accesso.md#scegliere-la-ditta): chiudendo
  l'elenco senza scegliere si resta sulla ditta di prima, invece di chiudere il
  programma. La versione degli archivi della ditta scelta si controlla come
  all'avvio, e chi non accetta l'aggiornamento resta sulla ditta di prima. Con
  gli archivi SQL ora compaiono anche *Una sola ditta e' presente in archivio!*
  e, con Facile avviato su una ditta fissa, *Cambio ditta non permesso!*.
- [Scegli Esercizio e Seleziona Archivio](../moduli/utility/esercizi-e-chiusure.md):
  anche qui la versione degli archivi si controlla come all'avvio. Un anno
  passato da aggiornare chiede conferma sugli archivi non SQL; chi non accetta
  resta sull'anno di prima.
- [Aggiorna Catalogo Dati](../moduli/utility/manutenzione-archivi.md#controlli-e-messaggi)
  e aggiornamento degli archivi non SQL all'avvio: con altri computer collegati
  non si fermano più. Prima di cominciare Facile dice chi sta usando gli
  archivi (utente, computer, file aperti); le tabelle che gli altri tengono
  aperte vengono saltate, elencate in un solo messaggio alla fine e riprese da
  sole al prossimo avvio. Prima bastava una tabella occupata per annullare
  tutto l'aggiornamento con *Errore Database N. -8*. In più l'aggiornamento
  aggiunge al catalogo SQL anche le tabelle che ci mancavano.
- Le stampe usano sempre il collegamento ODBC SQL. Il vecchio collegamento
  ODBC senza SQL non c'è più: il programma non scrive più i file
  `FDATI001.DB`, `F2025001.DB` e simili, e non ripassa più il catalogo a ogni
  apertura degli archivi ma solo quando serve. Vedi
  [Manutenzione archivi](../moduli/utility/manutenzione-archivi.md) e i
  [messaggi delle stampe](../introduzione/interfaccia.md#i-messaggi-che-si-incontrano-ovunque).
- [FacileToWeb](../moduli/ecommerce/index.md#controlli-e-messaggi): con
  archivi di un'altra versione non parte e lo scrive nel registro, invece di
  lavorarci sopra.
- [Destinazioni diverse](../moduli/anagrafiche/destinazioni-diverse.md): la
  finestra è più larga e i dati di nascita del titolare non sono più chiusi
  in un riquadro.
- [Depositi](../moduli/magazzino/depositi.md): **Cod. P.Vendita** della
  versione Megastore sta ora sopra le caselle **Escludi**, accanto al sito
  NSIS.
- [Anagrafica clienti](../moduli/anagrafiche/anagrafica-clienti.md): la nuova
  casella **Aggiungi a preferiti** nella scheda **Generale** mette il cliente
  fra i preferiti delle app FacileSmart e Facile Mobile, per sceglierlo
  velocemente durante la vendita.

### Correzioni

**Casse e Bilance**

- [Bilance Zenith](../moduli/casse-bilance/bilance.md#note):
  **Invio Variazioni Articoli** mandava ogni volta tutti gli articoli, come
  l'invio completo. Ora manda solo gli articoli nuovi o cambiati dall'ultimo
  invio, e se non è cambiato niente avvisa *Nessun articolo variato
  dall'ultimo invio alle bilance.* Il primo invio dopo l'aggiornamento manda
  ancora tutto.

**Magazzino**

- [Causali magazzino](../moduli/magazzino/causali-magazzino.md): salvando una
  causale raggiunta con **F3 - Prec.**, **F4 - Succ.**, **F5 - Cerca** o
  **Ricarica**, il programma poteva avvisare *Hai cambiato il modo in cui
  questa causale muove i contatori di magazzino…* anche se i contatori non
  erano stati toccati: li confrontava con quelli della prima causale aperta.
  Ora l'avviso compare solo quando i contatori cambiano davvero.

**E-commerce**

- [WooCommerce](../moduli/ecommerce/woocommerce.md), importazione degli
  ordini: dalla B08.01 lo sconto di un articolo entrava come riga **SCONTO**
  a parte, con l'articolo a prezzo pieno. Ora resta sulla riga dell'articolo,
  come sconto in valore, e la riga a parte compare solo per uno sconto
  dell'ordine che il negozio non ha ripartito sugli articoli.
- [Shopify](../moduli/ecommerce/shopify/ordini.md), importazione degli
  ordini: lo stesso. Lo sconto, compresa la parte di un codice sconto
  dell'ordine che Shopify attribuisce a ogni articolo, resta sulla riga come
  sconto in valore invece di entrare tutto come riga a parte.

### Voci tolte dal menu

- **Utility ▸ Gestione Licenza**, con **Attivazione Licenza**, **Rimozione
  Licenza** e **Trasferimento Licenza**: al loro posto c'è la voce
  **Utility ▸ Licenza...** della licenza digitale.

## Versione 2026 B08.01

In distribuzione dal 12 ottobre 2026.

### Nuove funzioni

**[Cassa automatica PagAmico](../moduli/casse-bilance/casse-automatiche/pagamico.md).**
Il banco incassa con il rendiresto PagAmico di PayPrint attraverso il
FacileWebApiService: il cliente paga alla macchina, che rende il resto, e
Facile chiude lo scontrino con il contante incassato, gestendo pagamenti
parziali, resti non erogati e incassi rimasti aperti. Le casse automatiche
hanno ora una sezione propria nel manuale,
[Casse automatiche](../moduli/casse-bilance/casse-automatiche/index.md).

**[Registratori telematici RCH](../moduli/casse-bilance/registratori/rch.md).**
In **Stampante Fiscale** ci sono due voci nuove, `RCH XON / XOFF (9600,N,8,1)`
e `RCH XON / XOFF LAN`, per i Print!F RT e Print! 3.0 RT collegati in seriale o
in rete. Le forme di pagamento del registratore, le colonne e l'indirizzo si
impostano in un file di configurazione, perché la tabella dei pagamenti cambia
da cassa a cassa. Con la voce `RCH MULTIDRIVER SERVER` Facile ora legge l'esito
di ogni scontrino: se il registratore segnala un errore o il fine carta,
l'operatore viene avvisato invece di trovarsi in archivio uno scontrino mai
stampato. I registratori hanno ora una sezione propria nel manuale,
[Registratori telematici](../moduli/casse-bilance/registratori/index.md).

**[Connettore Shopify](../moduli/ecommerce/shopify/index.md).** Un nuovo
collegamento con i negozi Shopify, descritto nella nuova sezione
[E-commerce](../moduli/ecommerce/index.md). Pubblica gli articoli con
**Includi WEB**, con fotografie, collezioni dalle tassonomie e, nella
versione taglie e colori, una variante per ogni combinazione; aggiorna
giacenze, prezzi e promozioni, e il listino ingrosso per i clienti
professionali; importa gli ordini del sito come ordini cliente e può
comunicare al negozio quelli evasi o annullati. Ogni giro manda solo
quello che è cambiato. Tutte le operazioni possono girare da un solo file
di configurazione, in [esecuzione continua](../moduli/ecommerce/shopify/ciclo.md),
e si fermano con il flag `exit`. Un prodotto cancellato a mano sul negozio
viene ricreato, mentre i dati aggiunti sul negozio — collezioni manuali,
tag, fotografie — restano. Per i negozi che dopo il caricamento gestiscono i
prodotti a mano, l'operazione
[solo prodotti nuovi](../moduli/ecommerce/shopify/prodotti-e-immagini.md#solo-i-prodotti-nuovi-978)
crea gli articoli non ancora sul negozio, con collezioni e fotografie, e poi
non li tocca più.

**[Scontrini delle bilance Zenith in cassa](../moduli/vendite/vendita-al-banco.md#passare-in-cassa-lo-scontrino-di-una-bilancia).**
Sul **Pos Touchscreen** si legge il codice a barre in fondo allo scontrino di
una bilancia Zenith e le sue righe entrano sul banco con il peso, i pezzi e i
prezzi della bilancia, come già succedeva per Bizerba, Macchi e Dibal. Lo
sconto fatto sulla bilancia entra come riga **SCONTO VAL.**, così il totale è
quello stampato dalla bilancia. Le righe che non si possono inserire vengono
elencate in un avviso, e uno scontrino già passato non si ripassa.

### Miglioramenti

- [Documento di vendita](../moduli/vendite/documento-di-vendita.md): la
  maschera lavora sempre sull'archivio attraverso il motore SQL, su tutte le
  installazioni, e in fondo al titolo compare **[SQL]**. È un'indicazione per
  l'assistenza. Lo stesso vale per i documenti aperti o eliminati dal CRM e
  per i [preventivi](../moduli/vendite/preventivi.md), che già lavoravano in
  SQL e ora lo dicono nel titolo.
- Documento di vendita: ++f1++ apre la guida anche dalle finestre che si
  aprono dal documento — corpo, riga, piede con le sue schede, totali,
  ricerca, integrazioni della fattura elettronica, riassortimento da vendite,
  scelta dello scontrino e del carico, etichette dei colli — ognuna alla sua
  sezione, che il manuale ora descrive con le schermate.
- Vendita al banco: il **TOTALE** in basso a destra si adatta al campo. Con lo
  schermo ingrandito o ad alta risoluzione restava piccolo e in alto; ora il
  numero riempie il campo, centrato, e si rimpicciolisce solo se un importo
  lungo non ci starebbe.
- [Vendita al banco](../moduli/vendite/vendita-al-banco.md): ++f1++ apre la
  guida anche dalle finestre che si aprono dal banco — riga, chiusura dello
  scontrino, scelta e dati del documento, controllo con un ordine, partite
  scadute, compleanno del cliente — e dal dettaglio di uno
  [scontrino](../moduli/vendite/scontrini.md#il-dettaglio-di-uno-scontrino).
  Il manuale le descrive ora con le schermate, e spiega passo per passo il
  reso a partire dallo scontrino.
- **Solo Ortofrutta.** ++f1++ apre la guida anche dalla riga della vendita al
  banco, e il manuale descrive ora le righe di questa versione — al banco e
  nel [documento di vendita](../moduli/vendite/documento-di-vendita.md#la-riga-del-documento)
  — e la voce **F7 - Dati ▸ File Listino Prezzi Excel** degli ordini clienti.
- **Solo Taglie e Colori.** Il manuale descrive ora la finestra della riga
  per taglie e colori del documento di vendita, le voci di **F7 - Dati** di
  questa versione e della variante Calzature, e le differenze della riga e
  della chiusura dello scontrino al banco.
- Documento di vendita, preventivi e righe: le etichette dei campi usano lo
  stesso carattere del resto della finestra, e non escono più tagliate.
  Lo stesso vale per la [vendita al banco](../moduli/vendite/vendita-al-banco.md)
  e le finestre che apre — riga, emissione dello scontrino, tipo e dati del
  documento, controllo dell'ordine, partite scadute — e per il dettaglio
  degli [scontrini](../moduli/vendite/scontrini.md).
- Clienti: lo stesso carattere uniforme arriva in tutte le finestre dei
  clienti — [anagrafica](../moduli/anagrafiche/anagrafica-clienti.md) con le
  sue schede e la ricerca, [stampe](../moduli/anagrafiche/stampe-clienti.md),
  [associazione gruppi e giri](../moduli/anagrafiche/associazioni.md),
  [gestione compleanni](../moduli/anagrafiche/gestione-compleanni.md),
  [gestori buoni pasto](../moduli/anagrafiche/gestori-buoni-pasto.md), filtro
  della [mailing list](../moduli/anagrafiche/mailing-list.md), tessere
  fidelity e prodotti dei clienti.
- Clienti: ++f1++ apre la guida anche da **Altri Dati Cliente**, dalla
  finestra **Tessera Fidelity**, dalla ricerca per parole, dai **Dati
  Trasmissione Agenzia Dogane** (versione Energy), dal filtro della mailing
  list e dall'elenco dei gestori di buoni pasto. Il manuale descrive ora i
  pulsanti della [scheda Fidelity](../moduli/anagrafiche/anagrafica-clienti.md#schede-di-consultazione).
- Articoli: lo stesso carattere uniforme arriva in tutte le finestre degli
  articoli — [anagrafica](../moduli/anagrafiche/anagrafica-articoli.md) con le
  sue schede e le finestre di **F7 - Altri**,
  [ricerca](../moduli/anagrafiche/cerca-articoli.md),
  [stampe](../moduli/anagrafiche/stampe-articoli.md),
  [modifica da griglia](../moduli/anagrafiche/modifica-da-griglia.md),
  [scorte e assortimento](../moduli/anagrafiche/scorte-e-assortimento.md),
  [gestione](../moduli/listini-vendita/gestione-listini.md),
  [stampa](../moduli/listini-vendita/stampa-listini.md) e
  [controllo](../moduli/listini-vendita/controllo-listini.md) dei listini,
  [riordino](../moduli/ordini/riordino-articoli.md),
  [frontalini](../moduli/casse-bilance/frontalini.md) ed
  [etichette barcode](../moduli/utility/etichette-barcode.md). Qualche
  etichetta che col carattere nuovo avrebbe perso le ultime lettere (per
  esempio **Coef. Convers.** e **Arrotondamento**) è stata allargata.
- Contabilità e scadenze: lo stesso vale per la
  [prima nota](../moduli/contabilita/registrazione-prima-nota.md) e la sua
  [gestione](../moduli/contabilita/gestione-prima-nota.md),
  [liquidazione IVA](../moduli/contabilita/liquidazione-iva.md),
  [registri IVA](../moduli/contabilita/registri-iva.md),
  [schede contabili](../moduli/contabilita/schede-contabili.md),
  [stampe contabili](../moduli/contabilita/stampe-contabili.md),
  [comunicazioni IVA](../moduli/contabilita/comunicazioni-iva.md),
  [corrispettivi e cointestatari](../moduli/contabilita/corrispettivi-speciali-cointestatari.md)
  e per lo scadenzario —
  [gestione](../moduli/scadenze/gestione-scadenze.md),
  [stampe](../moduli/scadenze/stampe-scadenze.md),
  [distinte](../moduli/scadenze/distinte-incasso-pagamento.md),
  [effetti](../moduli/scadenze/effetti-e-riba.md) e
  [controllo crediti](../moduli/scadenze/controllo-crediti.md).
- Articoli: ++f1++ apre la guida anche dalle finestre che si aprono
  dall'anagrafica (andamento, riepilogo dei depositi, competenze, codici
  articolo dei fornitori, codici a barre, listino del fornitore, componenti),
  dalla ricerca (codice a barre, articoli alternativi e collegati), dalla
  modifica da griglia, dall'impostazione dei dati web, dalle regole della
  scorta ottimale, dall'inserimento dei frontalini, dalle finestre del
  riordino e del controllo listini e dalle stampe articoli che non avevano una
  sezione loro. Dall'anagrafica in modifica la guida si apre ora su
  [Ritrovare e modificare un articolo](../moduli/anagrafiche/anagrafica-articoli.md#ritrovare-e-modificare-un-articolo)
  invece che sull'inserimento.
- Contabilità: ++f1++ apre la guida anche dalle finestre della prima nota
  (competenza, centri di costo, integrazioni spesometro, ricerca), dalla
  ricerca delle aggregazioni e delle operazioni speciali, dall'inserimento
  dei cointestatari e delle integrazioni dei corrispettivi, dall'associazione
  degli articoli delle fatture elettroniche passive, dall'aggiornamento dei
  progressivi del libro giornale e dalla ricerca delle distinte.
- Le finestrelle che si aprono da più punti del programma — ricerca
  articoli, ultime vendite e acquisti, ricarico, listini, ricerca della
  matricola, immagini dell'articolo, allegati della prima nota, stampa della
  liquidazione IVA, invio telematico — aprono con ++f1++ la pagina della
  finestra da cui sono state aperte.

### Correzioni

**In tutto il programma**

- Arrotondamenti: un importo che cade esattamente sul mezzo centesimo veniva
  a volte arrotondato per difetto. Per esempio 0,250 kg a 19,90 €/kg, cioè
  4,975, diventava 4,97 invece di 4,98, e lo scontrino della bilancia non
  tornava con quello della cassa. Ora il mezzo centesimo segue sempre la
  stessa regola, per eccesso (4,98), nella cassa come nei documenti.

**Clienti**

- [Gestori buoni pasto](../moduli/anagrafiche/gestori-buoni-pasto.md): il
  titolo **TAGLIO TICKETS** usciva su un rettangolo di colore diverso dallo
  sfondo della finestra. Ora è trasparente come gli altri titoli.

**Listini e articoli**

- [Analisi fornitore](../moduli/listini-fornitori/analisi-fornitore.md): il
  titolo della finestra era scritto «Aanalisi Fornitore».
- **Solo Taglie e Colori.** [Anagrafica articoli](../moduli/anagrafiche/anagrafica-articoli.md#schede-di-consultazione),
  scheda **Taglie**: aprendo la scheda le colonne erano così strette da non
  leggere le quantità, e si allargavano solo passando a un altro articolo con
  **F3 - Prec.** o **F4 - Succ.**, tranne la prima. Ora la griglia viene
  uguale all'apertura e a ogni cambio di articolo, e mostra solo le taglie
  del gruppo dell'articolo, senza le colonne vuote a destra.

**Vendite**

- [Vendita al banco](../moduli/vendite/vendita-al-banco.md#la-scelta-del-documento),
  **F4 - Documenti**: il foglio si svuotava solo dopo la chiusura del
  documento emesso e, per il DDT, del suo piede. Se nel frattempo si tornava
  sul banco per il cliente successivo, le righe appena emesse finivano anche
  nel documento seguente; e se si era passati a un altro foglio, a svuotarsi
  era quello. Ora il foglio si svuota appena il documento è emesso.
- Vendita al banco, **F8 - Contr.Ordine**: indicando un ordine già evaso
  compariva *Ordine annullato!*; ora il messaggio è *Ordine già evaso!*.
- **Solo Taglie e Colori.** Nella riga per taglie e colori del documento,
  il nome della terza tabella libera usciva tagliato (*Tipo Tomai* invece di
  *Tipo Tomaia*).
- Vendita al banco, **Buon Compleanno!**: con lo schermo ingrandito
  l'immagine di auguri copriva solo una parte della finestra; ora la riempie.
- Documento di vendita, corpo, **F7 - Dati ▸ Scontrino Facile**: uscendo con
  **Esci** compariva *SQL Error*; e se lo scontrino non esisteva, dopo il
  messaggio la fattura proseguiva con uno scontrino vuoto. Ora **Esci** chiude
  e basta, e il numero dello scontrino viene richiesto di nuovo.
- **Integrazioni Fatture**: **F2 - Aggiungi**, **F3 - Modifica** e **F6 -
  Elimina** rispondevano al rilascio del tasto invece che alla pressione.
- Integrazioni: con il tipo `RIF.TO AMMINISTRAZIONE` e la descrizione vuota
  l'integrazione veniva salvata lo stesso; ora il programma si ferma sulla
  descrizione. Sulle integrazioni di riga, cambiando tipo restavano le
  etichette di **ALTRI DATI GESTIONALI**, e venendo da `DOC. DI TRASPORTO`
  **Tipo Dato** e **Rif. Testo** restavano nascosti.
- Documento di vendita, **F5 - Cerca**: cercando per **Data** il documento
  proposto era il primo per numero fra quelli di quella data o successivi, non
  il primo per data; cercando per **Intestatario** su bolle e documenti di
  trasporto la scelta fra cliente e fornitore non contava.
- Riga del documento: **F3 - Integraz.** e **F3 - Acq. Peso** avevano la
  stessa scorciatoia e il tasto apriva sempre le integrazioni. La lettura del
  peso ora è **Maiusc+F3 - Acq. Peso**, e legge anche le bilance BIZERBA, come
  già faceva la vendita al banco; con una OMEGA CHECKOUT, che la riga non sa
  leggere, compare un avviso invece di una quantità zero.
- Autofattura da carico merci: la data adeguata a quella del carico non veniva
  registrata sugli archivi che lavorano in SQL.
- Documento di vendita, corpo, **F7 - Dati**: tolta la voce **Scontrino MTX
  F3.0**, che leggeva gli scontrini da un sistema di cassa non più in uso.

- [Documento di vendita](../moduli/vendite/documento-di-vendita.md): se il
  salvataggio non riesce, **F7 - Stampa** non stampa più. Prima, dopo un
  messaggio come *Il Record è stato modificato da un altro processo.*, il
  documento veniva stampato lo stesso ma restava solo salvato: il magazzino
  non si muoveva e le scadenze non nascevano. Ora il documento viene riletto
  com'è in archivio e la stampa si ripete con un nuovo ++f7++. Lo stesso vale
  per **Anteprima**, **F8 - Corpo**, **Totali** e **Piede**.
- Documento di vendita: in alcune installazioni certi errori di salvataggio
  non comparivano a video e il documento sembrava salvato. Ora il messaggio
  compare sempre.
- Documento di vendita: il programma controlla di scrivere proprio il
  documento aperto a video. Se si accorge che stava per scriverne un altro,
  si ferma con *Il Record è stato modificato da un altro processo.* invece di
  sovrascriverlo.
- **Vendite ▸ Doc. di Trasporto Consegne Terzi ▸ Modifica** apre l'ultimo
  documento registrato; prima proponeva un documento nuovo.
- Righe dei documenti: con Facile aperto per molte ore, o dopo l'emissione di
  molti documenti di seguito, le righe potevano non essere più registrate
  (il documento restava senza righe) oppure il salvataggio poteva non
  terminare. Ora l'ordine delle righe segue l'orologio e resta sempre valido.
- [Vendita al banco](../moduli/vendite/vendita-al-banco.md): i dati presi da
  un ordine, un preventivo o un DDT con **F6 - Dati** — numero e data del
  documento d'origine, pagamento, destinatario, agente — restano sul foglio
  su cui sono stati presi. Prima passavano al documento emesso da un altro
  foglio, cioè a un altro cliente.
- Vendita al banco: se sul foglio si cambia il cliente dopo aver richiamato un
  documento, i riferimenti a quel documento si tolgono e il programma avvisa.
- Vendita al banco: alla domanda *Vuoi accorpare gli ordini ?* (e *Vuoi
  accorpare i buoni ?*) la risposta proposta è ora **No**. Con **Sì**
  proposto, un ++enter++ di troppo aggiungeva le righe a un ordine già aperto.
- Vendita al banco: se l'emissione di un documento si interrompe dopo averne
  registrato la testata, il programma indica il numero del documento rimasto
  incompleto, da controllare prima di riemetterlo.
- Documento di vendita: se con **F3 - Prec.**, **F4 - Succ.** o **F5 -
  Cerca** il documento cercato non si poteva leggere (per esempio *Record di
  un archivio relazionato non trovato!*), a video restava il documento di
  prima ma il programma teneva in memoria quello cercato: salvando, il
  documento a video prendeva stato, totali e dati del piede dell'altro. Ora
  resta in memoria il documento a video. Lo stesso quando la preparazione di
  un documento nuovo si interrompe.
- Documento di vendita: se due postazioni modificano lo stesso documento,
  chi salva per secondo riceve di nuovo *Il record è stato modificato da un
  altro nodo della rete.* invece di sovrascrivere senza avviso le modifiche
  dell'altro.
- Documento di vendita, **Ricarica**: rileggeva il documento ma lasciava a
  video i campi modificati, che il salvataggio successivo registrava. Ora
  riporta davvero il documento com'è in archivio.
- Documento di vendita, **F8 - Corpo**: dopo i dati dello scontrino, i dati
  del carico o il cambio di listino, su un documento di un anno diverso da
  quello aperto la testata veniva riletta da quell'anno, cioè da un altro
  documento con lo stesso numero.
- Documento di vendita, **Shift+F1** (recupero dell'ordine): su un ordine
  nuovo non ancora salvato non fa più nulla. Con un numero scritto a mano,
  riscriveva l'ordine esistente con quel numero.
- Documento di vendita: l'importazione di un ordine da file non si blocca più
  se il numero proposto è già usato.
- Preventivi: se il salvataggio non riesce, **F8 - Corpo**, **Totali**,
  **Piede**, **Anteprima** e **F7 - Stampa** si fermano. Prima proseguivano,
  e con due postazioni sul numero nuovo le righe di una finivano nel
  preventivo dell'altra.
- Vendita al banco, accorpamento degli ordini: il messaggio dice quale ordine
  (numero e data), e vengono proposti solo ordini salvati e non ancora
  emessi. Prima l'ordine poteva essere uno qualsiasi degli ultimi 30 giorni,
  anche già emesso, che veniva riaperto.
- Vendita al banco, **F8 - Contr.Ordine** ▸ **F2 - Conferma Evasione**: non
  evadeva mai le quantità dell'ordine e poteva segnare come evaso un ordine
  diverso da quello controllato (di un altro cliente, o con il numero
  cambiato senza ricaricarlo). Ora evade l'ordine caricato in griglia.
- Pos Touchscreen, scontrini delle bilance Bizerba, Macchi e Dibal: indicando
  il cliente o la tessera dopo averli letti, le righe tornavano al prezzo di
  listino. Ora tengono il prezzo della bilancia.

**Contabilità**

- [Fatture elettroniche passive](../moduli/contabilita/fatture-elettroniche-passive.md):
  riportando la finestra a una dimensione più piccola dello schermo intero, la
  barra dei pulsanti andava su due righe e copriva le intestazioni delle
  colonne. Ora l'elenco comincia sotto la barra, qualunque sia la larghezza
  della finestra.

**Casse e Bilance**

- [Bilance](../moduli/casse-bilance/bilance.md) Zenith, **Ricezione Scontrini
  da Bilance** e **da File**: le quantità venivano lette male, l'importo della
  riga veniva preso per il prezzo unitario, e gli articoli si cercavano solo
  per codice a barre. Ora le righe si riconoscono da bancone e PLU, e il
  movimento riporta il peso o i pezzi venduti e l'importo al netto degli
  sconti.
- [PagAmico](../moduli/casse-bilance/casse-automatiche/pagamico.md): dopo la
  richiesta di chiusura di un incasso o della ricarica, **Annulla** non faceva
  più niente e l'attesa non finiva se la macchina rifiutava la chiusura. Ora
  chiede se ripetere la richiesta, continuare ad attendere o smettere. Un
  annullo rifiutato dalla macchina non viene più preso per un incasso annullato.
- [CashDro](../moduli/casse-bilance/casse-automatiche/cashdro.md): il resto
  non erogato ora viene segnalato; l'attesa del pagamento si può interrompere,
  anche quando un'operazione rimasta a metà bloccava la cartella condivisa;
  `sleep_time` e `max_iter` mancanti valgono 500 e 60; la chiave `ssl` di
  `cashdro_ws.ini` viene letta. Con un reso o una vincita Facile dice
  l'importo da dare a mano.
- [Cashmatic](../moduli/casse-bilance/casse-automatiche/cashmatic.md): resi e
  vincite dal Pos Touchscreen ora vengono erogati dalla macchina;
  **Svuotamento Totale Monete** faceva uno svuotamento parziale; se il
  programma della macchina non risponde Facile non aspetta più all'infinito.
- [Virtuo VNE](../moduli/casse-bilance/casse-automatiche/vne.md): resi e
  vincite dal Pos Touchscreen ora vengono erogati dalla macchina; reset,
  apertura della porta, riavvio e spegnimento rifiutati dalla macchina ora lo
  dicono, e così il rendiresto ++f6++ della Vendita; il riepilogo della
  **Chiusura Cassa** mostrava la data al contrario e poteva chiudere il
  programma.
- [Cashlogy](../moduli/casse-bilance/casse-automatiche/cashlogy.md) e
  Cashmatic: i risultati delle operazioni riuscite uscivano con l'icona di
  errore.

**E-commerce**

- [WooCommerce](../moduli/ecommerce/woocommerce.md), importazione degli
  ordini: si leggevano solo i primi dieci ordini del periodo; `interval` 0 e 5
  valevano un giorno; sconti e spese di trasporto sparivano senza gli articoli
  `SCONTO` e `TRASPORTO`, e lo sconto veniva sommato invece che sottratto; la
  destinazione era presa dall'indirizzo di fatturazione; con i prezzi IVA
  esclusa le spese di trasporto entravano con l'IVA. Ora `cod_buono_sco` e
  `cod_spese_tra` vengono usati davvero.
- WooCommerce, invio dei prodotti: un codice già presente sul negozio veniva
  riconosciuto solo con il negozio in italiano; con `tags = 1` le stagioni
  come tag e come attributo si sovrascrivevano a vicenda.
- [Magento](../moduli/ecommerce/magento.md): un livello superiore di
  tassonomia cancellato bloccava l'invio dei prodotti; l'aggiornamento di
  giacenze e prezzi riscriveva in Facile il vecchio collegamento del prodotto.
- [nopCommerce](../moduli/ecommerce/nopcommerce.md): gli ordini entravano
  senza la loro data e senza il riferimento all'ordine web, e ognuno creava una
  destinazione nuova anche con lo stesso indirizzo.

## Versione 2026 B08

In distribuzione dal 31 luglio 2026.

### Nuove funzioni

**Guida in linea.** Il tasto ++f1++ non apre più il vecchio file di guida: apre
nel browser la pagina di questo manuale dedicata alla maschera in cui ti
trovi. Funziona anche in maschere che prima non avevano guida, e non compare
più il messaggio *Impossibile aprire la Guida.*

**[Esportazione DDT - CENTRALE LATTE SALERNO](../moduli/trasferimenti/esportazione-ddt-centrale-latte-salerno.md).**
Il nuovo tracciato manda alla Centrale del Latte di Salerno i DDT trasfert del
periodo, con i punti vendita, gli articoli venduti e quelli resi. Il file
porta nel nome il codice concessionario e la data, quindi non sovrascrive
l'invio del giorno prima. Un DDT a cui manca un dato, per esempio un aggancio
o un codice fornitore, viene lasciato fuori per intero, con un messaggio che
dice cosa manca.

**[Commesse](../moduli/contabilita/commesse.md)**

- Nella scheda dei **Centri di Costo** il doppio clic su una riga apre
  l'elenco dei movimenti di prima nota che formano quell'importo, nello stesso
  periodo; da lì un altro doppio clic apre la registrazione. La stampa resta
  sul suo pulsante.
- Sempre nei **Centri di Costo**, il nuovo pulsante **Excel** esporta la
  scheda in un foglio con ditta, commessa e periodo in testa e il totale dei
  costi diretti in fondo.
- La scheda **Ordini a Fornitore** ha i filtri **Dal**, **Al** e **Centro di
  Costo**.
- Il totale dei **Claims** è separato da quello delle **Varianti**: prima
  venivano sommati insieme, contando come acquisito anche quello che è ancora
  in trattativa.

**[Banche](../moduli/contabilita/banche.md).** Al salvataggio l'**IBAN** viene
controllato con il calcolo previsto dallo standard. Se non torna, il programma
avvisa, ma si può salvare lo stesso: il controllo non deve impedire di
registrare una banca estera. Nella fattura elettronica un IBAN troppo corto
non sparisce più in silenzio: viene segnalato.

**[Rinumerazione protocolli](../moduli/contabilita/rinumerazione-protocolli.md).**
Prima di rinumerare il programma chiede conferma, e se uno dei registri scelti
è già stato stampato in bollato lo dice, con la data della stampa. In quel
caso chiede anche se azzerare le date dei bollati. Su entrambe le domande la
risposta proposta è **No**.

**[Fatture elettroniche passive](../moduli/contabilita/fatture-elettroniche-passive.md).**
L'importazione scrive, file per file, cosa è successo — importato, già
presente, scartato con il motivo, ignorato — in un diario nella cartella
`log` del programma. Il riepilogo finale rimanda a quel file.

**[Causali di magazzino](../moduli/magazzino/causali-magazzino.md).** Al
salvataggio il programma avvisa se le impostazioni si contraddicono, per
esempio un carico che sottrae dall'esistenza. Se cambi i contatori di una
causale già usata, ricorda di eseguire il ricalcolo dei movimenti di
magazzino. In entrambi i casi puoi salvare lo stesso.

**Ordini.** Le voci **Cancellazione Ordini Evasi** (ordini dei clienti) e
**Cancellazione Ordini Ricevuti** (ordini a fornitore) chiedono il periodo,
dicono quanti ordini verranno cancellati e chiedono conferma. Rispettano il
divieto di cancellazione impostato sull'utente.

**Inventario.** La voce **Esporta Dati Acquisiti in File Excel** non faceva
nulla: ora esporta.

**[Distribuzione automatica scorte e riordino](../moduli/anagrafiche/scorte-e-assortimento.md).**
La quantità da ordinare tiene conto di quanto è già impegnato dai clienti e
già ordinato ai fornitori, e la stampa degli articoli da ordinare elenca
esattamente le righe che finiranno negli ordini. Il fornitore abituale resta
in gara con gli altri: vince il prezzo più basso. **Ordini Selezione Depositi
da Cumulare** prima non inseriva nessuna riga, ora funziona. Il messaggio
finale dice quante righe erano già coperte da ordini aperti o erano senza
fornitore.

**Casse 3i.** Il programma legge dalla cassa il numero dello scontrino
fiscale, il numero gestionale, la matricola e il numero di azzeramento, e li
registra sullo scontrino. Prima restavano a zero.

**Conversione degli archivi c-tree.** Quando un archivio cambia tracciato, la
conversione ora parte anche sugli archivi di grandi dimensioni, che il server
divide in più parti. Prima di toccare qualsiasi cosa il programma chiede il
consenso in due passaggi, e annota tutto nel file `conversioni.txt` della
cartella `log`.

### Miglioramenti

- **[Cerca articoli](../moduli/anagrafiche/cerca-articoli.md)**: le
  descrizioni che vanno a capo si leggono per intero su due righe. L'elenco si
  apre nell'ordine scelto con **Preval. Ricerca Codice** anche sugli archivi
  PostgreSQL. La ricerca per codice si ferma sull'articolo scritto.
- **Campi obbligatori** in [Clienti](../moduli/anagrafiche/anagrafica-clienti.md)
  e [Articoli](../moduli/anagrafiche/anagrafica-articoli.md): quando ne manca
  uno, il programma dice quale — *Il campo … e' obbligatorio.* — invece di
  emettere solo un segnale acustico.
- **Elenchi**: le voci con la stessa descrizione escono sempre nello stesso
  ordine, per codice. Sugli archivi PostgreSQL, scorrendo elenchi lunghi, non
  capita più di vedere una voce due volte e di perderne un'altra.
- **Griglie nelle schede**: le griglie seguono la finestra quando la
  ingrandisci, e le colonne si ridistribuiscono. Vale fra le altre per
  Commesse, Movimenti del cliente, Destinazioni e Progressivi della ditta,
  Totali IVA.
- **Errori del database**: il messaggio dice da dove viene l'errore e ne
  riporta il codice, e ogni errore viene anche annotato, con data e ora, nel
  file `sqlerr.txt` della cartella `log`.
- **Campi data**: la data è centrata nel campo, in tutte le maschere.
- **Copia e incolla**: ++ctrl+c++ copia il testo selezionato nel campo. Prima,
  in molte maschere, metteva negli appunti il titolo della finestra.
- **[Gestione listini di vendita](../moduli/listini-vendita/gestione-listini.md)**:
  l'esportazione produce un foglio Excel formattato, e il caricamento
  dell'elenco è più veloce.
- **[Rubrica](../moduli/anagrafiche/rubrica.md)**: i pulsanti **Chiama** e
  **Chiudi** compaiono solo se è configurato un centralino, e ++space++ o
  ++f10++ su un numero di telefono non avviano più una chiamata.
- **[Clienti](../moduli/anagrafiche/anagrafica-clienti.md)**: la scheda si
  apre e scorre più in fretta sugli archivi PostgreSQL. Arrivati in fondo
  all'elenco, **Prec.** e **Succ.** chiudono la scheda come già facevano su
  c-tree.
- **Amministratori**: conta come amministratore chiunque abbia la casella
  nella propria scheda utente, non più solo l'utente ADMIN. Vale per le voci
  **Utenti** e **Nuovo Esercizio**, per la password nella scheda cliente e
  per i comandi riservati dei [dati dell'azienda](../moduli/anagrafiche/ditte.md).
- **Finestra di accesso**: non mostra più server e archivio quando la
  connessione è già aperta.
- **Terminali di pagamento Dojo**: un pagamento annullato sul terminale viene
  riconosciuto, e dopo due minuti senza esito la transazione viene annullata
  invece di lasciare il programma in attesa. Riaprendo le impostazioni, il
  terminale salvato risulta selezionato.
- **Bilance Zenith**: il PLU può arrivare fino a 9999.
- **[Promozioni](../moduli/vendite/promozioni.md)**: l'importazione da Excel
  legge anche i file `.xlsx`. Un articolo ripetuto nel foglio, o presente con
  due codici a barre diversi, non ferma più l'importazione: entra la prima
  riga, le altre vengono scartate. Anche gli articoli non trovati non
  interrompono più il lavoro con un messaggio per ciascuno. Alla fine un
  riepilogo dice quante righe sono entrate, e l'elenco delle righe scartate,
  con il motivo, si apre in un file di testo. Una percentuale scritta in una
  cella con formato percentuale vale quella che si vede: `20%` è uno sconto
  del venti per cento. Una riga senza offerta né sconto viene scartata:
  prima, in un foglio con entrambe le colonne, l'articolo entrava con uno
  sconto pari all'intero prezzo. Il manuale spiega come preparare il foglio e
  mette a disposizione un modello.

### Correzioni

**Contabilità**

- Contabilizzando le fatture, le scadenze non vengono più duplicate. Il
  difetto era comparso con la gestione delle scadenze sulle causali della
  B07.
- In prima nota, scegliendo la causale dall'elenco, la gestione delle
  scadenze si imposta secondo la causale.
- Sugli archivi PostgreSQL la cancellazione di un conto non azzera più i
  totali di un altro conto.
- La prima nota generata contabilizzando una fattura elettronica ha le
  scadenze attive, salvo che la causale le escluda.

**Vendite e magazzino**

- [Vendita al banco](../moduli/vendite/vendita-al-banco.md): lavorando con il
  secondo cliente o con uno dei successivi, i documenti emessi con **F4 -
  Documenti** potevano avere righe che non scaricavano il magazzino. Il difetto
  era comparso nella B07. Ora, se il segno di una riga ha un valore non valido,
  il programma lo azzera e lo dice.
- Evadendo un ordine (dalla fatturazione degli ordini, dagli ordini in
  lavorazione o dal banco) e recuperando un ordine da file, le righe non
  ereditano più dall'ordine il segno «già movimentato»: il documento che ne
  nasce scarica il magazzino come deve.
- [Fatturazione differita](../moduli/vendite/emissione-fatture-da-documenti.md)
  delle pro forma (**Fatture Pro Forma ▸ Emissione Fatture**): se la ditta non
  fa movimentare le pro forma, la fattura ora scarica il magazzino. Prima non
  lo scaricava né la pro forma né la fattura.
- [Fatturazione differita](../moduli/vendite/emissione-fatture-da-documenti.md)
  con il raggruppamento per articoli: due righe dello stesso articolo restano
  separate se una scarica il magazzino e l'altra no (per esempio una presa da
  un DDT conto vendita e una battuta a mano). Prima si fondevano, e la
  quantità dell'una scaricava il magazzino come l'altra.
- [Duplica](../moduli/vendite/esporta-duplica-documenti.md): la copia scarica
  il magazzino anche quando l'originale non lo faceva, per esempio duplicando
  una fattura nata da un DDT. La fattura da pro forma resta com'era.
- [Vendita al banco](../moduli/vendite/vendita-al-banco.md): le righe prese da
  un DDT conto vendita si possono emettere solo in fattura, fattura
  accompagnatoria, ricevuta fiscale o pro forma.
- Sugli archivi c-tree il salvataggio degli scontrini non viene più
  rifiutato.
- **Valorizza Doc. Trasfert e Concessionario**: il costo medio del mese entra
  finalmente nel calcolo.
- Gli ordini a fornitore generati dagli ordini dei clienti e con l'analisi
  prezzi danno un esito più chiaro.
- **Controllo merci in entrata**: gli stati *RESO RIPARAZIONE* e
  *SOSTITUZIONE* vengono salvati.
- Sei messaggi del [carico merci](../moduli/magazzino/carico-merci.md) avevano
  le lettere accentate storpiate.
- **Distinta di produzione**, comando Duplica: controlla tutte le righe e non
  solo la prima.
- Il divieto di cancellazione dell'utente ora vale anche per carichi merci,
  produzione, promozioni sellin e frontalini.

**Listini e articoli**

- [Gestione listini di vendita](../moduli/listini-vendita/gestione-listini.md),
  importazione da Excel: prezzi, sconti, minimo e scorta non perdono più i
  decimali (12,50 diventava 12).
- [Listini fornitori](../moduli/listini-fornitori/gestione-listini-fornitori.md):
  sugli archivi PostgreSQL, eliminando una riga dopo averne cambiato il codice
  non si cancella più la riga sbagliata. La seconda conferma della
  cancellazione massiva non è più invertita.
- **Conferma listini**: il secondo fornitore migliore non ricopia più il
  primo.
- Contratti con i fornitori: le percentuali di ribasso delle righe dalla 2
  alla 8 non prendono più il valore della prima.
- Le stampe degli articoli senza codici a barre, fuori assortimento e con
  variazioni attive, e diverse esportazioni in Excel, funzionano sugli archivi
  PostgreSQL.
- Marchio e stagione non si confondono più nel fatturato mensile per marchio,
  nell'analisi multidimensionale e nell'esportazione degli articoli.

**Archivi e utenti**

- Salvando un utente sugli archivi c-tree la password non si rovina più, e
  uscendo dal programma dopo il salvataggio non compare più un errore.
- Mailing list, panieri, ubicazioni, descrizioni in lingua e immagini della
  prima nota si salvano e si cancellano correttamente sugli archivi
  PostgreSQL.
- Cancellando un cliente mentre si scorre per numero di tessera non compare
  più un errore.
- Passando da un archivio c-tree a PostgreSQL, i record scartati
  dall'importazione di contratti e SAL delle commesse e degli abbinamenti con
  Shopify non fanno più comparire un messaggio a video per ciascuno: come per
  le altre tabelle, finiscono nel registro della tabella nella cartella `log`,
  che resta solo se qualcosa è stato scartato.

**Trasferimenti e altro**

- Esportazione **Customers Globe / Froneri**: il codice del canale di vendita
  del cliente veniva preso dal canale sbagliato.
- **Bilance BIZERBA**, ricezione dei totali delle vendite, e **Stampa
  Registro Sostanze Zuccherine** davano sempre errore: ora funzionano.
- **Attribuzione Automatica Provvigioni Mancanti** non faceva nulla sugli
  archivi PostgreSQL: ora funziona.
- **Solo Ortofrutta.** La chiusura vendita con stampa delle partite chiuse e
  le schede rimanenze non danno più errore.
- **Solo CRM.** La maschera **Tipi Prodotti** si apre di nuovo.

### Voci tolte dal menu

Sono sparite alcune voci che non facevano nulla:

- **Utility ▸ Assistenza ▸ Cancellazione Articoli Inesistenti**;
- **Archivi ▸ Contabilità ▸ Titoli** e **Utility ▸ Assistenza ▸ Variazione
  Sottoconti**, fuori dalla versione Studio.

### Testi a video

Sono stati corretti circa 250 refusi fra voci di menu, titoli, etichette e
messaggi. Fra i più visibili: *Riassortimento Punti Vendita da Vendite*,
*Cruscotto Finanziario*, *Ricezione D.D.T. da Palmare*, *Anagrafica Clienti -
FRONERI*, *Estratti Conto Scadenze*, *Stampa Portafoglio Effetti Attivi*, la
scheda *Alternativi* degli articoli, *Sfrido* nella produzione, *Imputazione*
nella contabilizzazione delle fatture. I puntini di sospensione e la parola
«file» sono ora scritti allo stesso modo in tutti i messaggi.

## Versione 2026 B07

In distribuzione dal 1° luglio 2026.

### Nuove funzioni

**[Commesse](../moduli/contabilita/commesse.md)** — la gestione è stata
ampliata in modo sostanziale:

- una commessa può avere **più contratti**, ciascuno con importo, tipo di
  pagamento (milestone o SAL) e termini di pagamento. Il contratto principale
  nasce da solo, e il valore della commessa è la somma dei contratti;
- il **piano di fatturazione** a milestone o a SAL non si compila più a mano:
  si collegano le fatture emesse già registrate in prima nota, e imponibile,
  IVA, ritenuta e totale si calcolano da quelle. Il pulsante **PDF** apre la
  fattura allegata;
- i **[subappaltatori](../moduli/contabilita/subappaltatore.md)** hanno i
  propri [SAL](../moduli/contabilita/sal-subappaltatore.md), collegati alle
  fatture passive del fornitore;
- il **budget per centro di costo**, e un **Gruppo** sui centri di costo
  (Fatture, Manodopera, Altro);
- le schede **Ordini a Fornitore** e **Carichi**, con il doppio clic che apre
  il documento;
- i campi **CUP**, **Tecnico**, **Contatto Email** e la **% Fatturato**;
- i pulsanti **Piano Fatt.** e **Monitoraggio** producono i fogli Excel del
  piano di fatturazione e del monitoraggio di costi e ricavi.

**[Conto vendita](../moduli/vendite/vendita-al-banco.md).** Dalla vendita si
richiamano i DDT del cliente emessi con una causale di trasporto esclusa dalla
fatturazione differita, e si fattura solo quanto è stato venduto. Le righe
riprese dal DDT non muovono di nuovo il magazzino, e sul DDT compare la
quantità già fatturata.

**[Causali contabili](../moduli/contabilita/causali-contabili.md).** La nuova
casella **Disabilita Gestione Scadenze** esclude la causale dallo
scadenzario: la prima nota non lo propone e l'importazione delle fatture
passive non genera scadenze. Lo scadenzario della prima nota viene ora
proposto anche per i clienti.

**[Invio massivo delle fatture elettroniche](../moduli/vendite/fatture-elettroniche-attive.md).**
Una nuova colonna mostra con un semaforo i termini di trasmissione allo SdI:
verde nei termini, giallo a tre giorni o meno dalla scadenza, rosso a termine
superato, azzurro per i documenti inviati in attesa di esito.

**Ricarico articoli.** La finestra ha il campo **Scorta Max**, accanto alla
scorta minima.

### Miglioramenti

- **Vendita al banco**: con l'arrotondamento ai 5 centesimi attivo, vale anche
  per gli incassi fatti dal preconto. Con **Chiudi Scontrino** del preconto
  attivo, la domanda di chiusura offre tre risposte: chiudere scaricando gli
  articoli, chiudere senza scaricarli, annullare.
- **Casse Custom** di terza generazione: la matricola fiscale si legge per
  intero.
- **Campi numerici**: ++ctrl+c++, ++ctrl+v++ e ++ctrl+x++ funzionano anche da
  tastiera.
- **Solo Studio.** Il confronto fra due esercizi legge i movimenti dall'anno
  richiesto, e non compare più il messaggio che lo limitava all'anno
  corrente.
- **Solo Ortofrutta.** Le stampe della scheda anomalie articoli, della
  chiusura vendita, del riepilogo partita e dei movimenti del cliente non si
  disturbano più se lanciate insieme da due postazioni.

### Correzioni

- **Fattura elettronica**: nel file XML le lettere accentate di ragioni
  sociali, indirizzi e descrizioni vengono convertite correttamente, e la
  provincia viene controllata (due lettere maiuscole).
- **Magazzino**: annullando o modificando il movimento di un articolo che ha
  un articolo associato, vengono stornate anche le quantità dell'associato.
- **Bollo automatico** sulle operazioni esenti: si applica solo a fatture,
  fatture accompagnatorie e ricevute fiscali.
- Caricando in fattura una **fattura elettronica XML**, il cliente
  identificato dal solo codice fiscale viene riconosciuto.
- **Allegati**: aprendo un allegato si vede sempre il file giusto, anche se
  nella cartella temporanea ce n'era già uno con lo stesso nome.
- **Gestione documenti**: rispondendo **No** all'avviso sul numero di record
  da estrarre non compare più un errore.
- Nelle caselle di spunta il testo non si scurisce e non si sovrappone più al
  passaggio del mouse.
