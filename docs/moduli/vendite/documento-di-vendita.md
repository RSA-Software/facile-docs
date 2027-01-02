---
title: Documento di vendita
description: La maschera con cui si compilano fatture, DDT, bolle, buoni di consegna, ricevute fiscali, autofatture e ordini — testata, corpo, piede e totali.
modulo: Vendite
maschera_id: IDD_VEN_FATTURE
---

# Documento di vendita

Tutte le voci **Inserimento** e **Modifica** del menu Vendite aprono **la stessa
maschera**: cambia il tipo di documento che si sta compilando, non il modo di
compilarlo. Fattura, documento di trasporto, bolla, buono di consegna, ricevuta
fiscale, autofattura e ordine si scrivono qui.

!!! info "In sintesi"

    - **Percorso:** Menu ▸ Vendite ▸ *(un tipo di documento)* ▸ Inserimento *(oppure* Modifica*)*, o **F2 - Nuovo** dalla [gestione documenti](gestione-documenti.md)
    - **Scorciatoia:** ++f2++ salva, ++f5++ cerca, ++f7++ stampa, ++f8++ corpo, ++f9++ email
    - **Permessi richiesti:** nessun profilo predefinito; le singole voci di menu si abilitano per ogni utente da [Archivi ▸ Utenti](../anagrafiche/utenti.md)

---

## A cosa serve

È il documento di vendita in tutte le sue forme. Si indica a chi va, cosa
contiene e a quali condizioni; il programma calcola gli importi, scarica il
magazzino e — a seconda del tipo — prepara le scadenze e la fattura
elettronica.

## Prerequisiti

Prima di usare questa maschera occorre:

- avere in archivio i [clienti](../anagrafiche/anagrafica-clienti.md) con le
  loro condizioni;
- avere gli [articoli](../anagrafiche/anagrafica-articoli.md) con i
  [listini](../listini-vendita/gestione-listini.md) valorizzati;
- avere le [aliquote IVA](../contabilita/aliquote-iva.md), i
  [tipi di pagamento](../contabilita/tipi-di-pagamento.md) e le
  [causali contabili](../contabilita/causali-contabili.md);
- avere impostato registri e numeratori nella
  [ditta](../anagrafiche/ditte.md).

## La maschera

![Documento di vendita](../../assets/img/vendite/documento-di-vendita.png)

La finestra è organizzata in tre parti, che si raggiungono dai pulsanti in
basso:

1. la **testata** — chi, che tipo di documento, a quali condizioni;
2. il **corpo** (**F8 - Corpo**) — le righe di merce;
3. il **piede** e i **totali** — spese, sconti finali, riepilogo IVA.

In fondo al titolo della finestra compare **[SQL]** — per esempio
*Inserimento Ordine Cliente [SQL]*: dalla versione B08.01 la maschera lavora
sempre sull'archivio attraverso il motore SQL, su tutte le installazioni. Per
chi usa la maschera non cambia nulla: è un'indicazione utile all'assistenza,
da riferire insieme al testo di un eventuale messaggio d'errore.

## Campi

### Testata

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Intestatario** | ● | Il [cliente](../anagrafiche/anagrafica-clienti.md) a cui il documento è intestato. Un elenco a fianco sceglie se è un cliente o un fornitore. | codice |
| **Destinatario** | | La destinazione della merce, se diversa dall'intestatario. | codice |
| **Tipo Documento** | ● | Il tipo ai fini della fattura elettronica. | `TD01 - FATTURA`, `TD04 - NOTA CREDITO`, `TD02 - FATTURA ACCONTO`, `TD05 - NOTA DI DEBITO`, `TD06 - PARCELLA`, `TD24 - FATTURA DIFFERITA…` e gli altri codici TD previsti |
| **Operatore** | | Chi sta emettendo il documento. | codice |
| **Gruppo** | | Il gruppo del cliente. | codice |
| **Pagamento** | ● | Il [tipo di pagamento](../contabilita/tipi-di-pagamento.md): da qui nascono le scadenze. Proposto dal cliente. | codice |
| **Data Diversa** | | Una data da cui far decorrere le scadenze, diversa da quella del documento. | data |
| **Banca** | | La [banca](../contabilita/banche.md) di appoggio. | codice |
| **Agente** | | L'[agente](../anagrafiche/anagrafica-agenti.md) su cui matura la provvigione. Proposto dal cliente. | codice |
| **Cau. Magazzino** | | La [causale di magazzino](../magazzino/causali-magazzino.md) con cui la merce viene movimentata. Sui DDT intestati a un cliente la propone la destinazione, se ha una sua causale, altrimenti il cliente, altrimenti la ditta; cambiando la destinazione la causale si aggiorna: vedi [Destinazioni diverse](../anagrafiche/destinazioni-diverse.md#dare-a-una-destinazione-la-sua-causale-di-magazzino). | codice |
| **Tipo Vendita** | | Il genere di vendita: decide quale delle quattro percentuali di provvigione si applica. Un DDT con `T` si emette solo se gli articoli hanno un fornitore in comune: vedi [Emettere un DDT trasfert](#emettere-un-ddt-trasfert). | `N` normale, `T` trasferta, `C` e `D` centro servizi |
| **Cau. Contabile** | | La [causale](../contabilita/causali-contabili.md) con cui il documento sarà contabilizzato. | codice |
| **Registro** | ● | Il registro IVA e il numeratore da usare. | voce dell'elenco |
| **Num. Fattura**, **Data Fattura** | | Numero e data del documento. | numero e data |
| **Num. Ordine**, **Data Ordine** | | Il riferimento all'ordine del cliente. | numero e data |
| **Num. Documento**, **Data Fattura** | | Il riferimento al documento da cui questo deriva. | numero e data |
| **% Sconto** | | Lo sconto generale del documento. | percentuale |
| **Sezione** | | La [sezione](../contabilita/sezioni.md) contabile. | codice |
| **Commessa** | | La [commessa](../contabilita/commesse.md) a cui imputare. | codice |
| **Cen. Costo/Ricavo** | | Il [centro di costo o ricavo](../contabilita/centri-di-costo.md). | codice |
| **Addebito Bolli** | | Se addebitare il bollo al cliente, sommandolo al totale. Con `NO` il bollo resta a tuo carico: quando è dovuto la fattura elettronica lo riporta lo stesso. È dovuto oltre 77,47 euro di importi esenti o non soggetti, comprese le operazioni di natura N2.1 in inversione contabile. | `NO`, `SI` |
| **Add. Spese** | | Se addebitare le spese al cliente. | `NO`, `SI` |
| **Ric. Fiscale** | | Se il documento va raggruppato nella fatturazione differita. L'etichetta cambia con il tipo di documento: sui DDT, sulle bolle e sui DDT da terzi diventa **Raggruppa**, sui buoni di consegna **Pagato**, e su ricevute fiscali e autofatture sparisce del tutto. | `NO`, `SI` |
| **Consegna** | | La data di consegna. Compare **solo sugli ordini**, clienti e fornitori. | data |
| **Totale Documento** | | Il totale. Lo calcola il programma. | Sola lettura |

### Corpo

Il corpo si apre con **F8 - Corpo** ed è la griglia delle righe. Il titolo
della finestra riporta numero e data del documento, l'intestatario e il listino
in uso.

![Corpo del documento](../../assets/img/vendite/documento-di-vendita-corpo.png)

| Colonna | Contenuto |
|---|---|
| **Codice** | Il codice dell'articolo. |
| **Col.**, **Tag.** | Colore e taglia, nella versione Taglie e Colori. |
| **Descrizione** | La descrizione, proposta dall'articolo e correggibile. |
| **Mis.** | L'[unità di misura](../magazzino/unita-di-misura.md). |
| **Quantità** | Quanto se ne vende. |
| **Q.tà Evasa** | Quanto è già stato consegnato, sugli ordini. |
| **Esistenza**, **Disponibilità** | Quanto ce n'è e quanto è libero da impegni. |
| **Data Ord. For.**, **Data Consegna** | Le date dell'ordine al fornitore e della consegna. |
| **Colli**, **Prel.** | I colli e la quantità prelevata. |
| **Prezzo Unit.** | Il prezzo, proposto dal listino del cliente. |
| **Sconto**, **Sc.Merce** | Lo sconto in percentuale e lo sconto merce. |
| **Importo** | Il totale della riga. |
| **C.Iva** | L'[aliquota IVA](../contabilita/aliquote-iva.md) della riga. |
| **Ordinare** | Segna la riga da ordinare al fornitore. |
| **Dep** | Il [deposito](../magazzino/depositi.md) da cui scaricare. |

La barra del corpo:

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - Nuova** | ++f2++ | Aggiunge una riga: si apre la [finestra della riga](#la-riga-del-documento). |
| **F3 - Modifica** | ++f3++ | Apre la riga selezionata. A documento già stampato il pulsante si chiama **F3 - Vedi** e la riga si guarda soltanto. |
| **F6 - Elimina** | ++f6++ | Toglie la riga selezionata. |
| **F7 - Dati** | ++f7++ | Prende le righe da fuori: da un lettore, da un file, da uno scontrino, dal venduto. Le voci sono [più sotto](#le-voci-di-f7-dati). Spento sui documenti dei tabacchi. |
| **F8 - Etichette** | ++f8++ | Stampa le etichette degli articoli delle righe. Alla domanda *Vuoi confermare le etichette ?* **Sì** apre la finestra di ogni etichetta, da confermare una per una; **No** le stampa direttamente; **Annulla** non stampa niente. |
| **F9 - Varia Lis.** | ++f9++ | Rifà i prezzi di tutte le righe con un altro listino: vedi [Cambiare il listino di un documento](#cambiare-il-listino-di-un-documento). Negli ordini a fornitore il pulsante si chiama **F9 - Listini** e aggiorna invece i listini degli articoli. |
| **Da Ordinare** | | Segna o toglie il segno *da ordinare* sulla riga selezionata. Compare solo sugli ordini clienti non ancora evasi del tutto. |
| **Ricarica** | | Rilegge le righe dall'archivio. |
| **Trova** | | Cerca un testo nella griglia. |

A documento stampato **F2 - Nuova**, **F6 - Elimina**, **F7 - Dati** e **F9**
restano spenti: le righe di un documento emesso non si toccano.

#### Le voci di F7 - Dati

Le voci cambiano con il tipo di documento:

| Voce | Documento | Cosa fa |
|---|---|---|
| **Palmare Android**, **Lettore Meteor Eco 486**, **Lettore Meteor PT10**, **Lettore Unitech PT630D**, **Lettore Zebex 2030**, **Lettore Eia Thunder**, **Lettore BCP8000 - ET8000**, **Lettore DENSO N661** | tutti | Scaricano le letture di un terminale portatile o di un lettore di codici a barre. |
| **Foglio Excel** | tutti | Prende le righe da un foglio Excel: vedi [Importare le righe da un foglio Excel](#importare-le-righe-da-un-foglio-excel), con il [modello da scaricare](../../assets/modelli/documento-righe-importazione.xlsx). |
| **Articoli** | tutti | Apre la [ricerca articoli](../anagrafiche/cerca-articoli.md) per scegliere gli articoli da mettere nel documento. |
| **Ordine C.S.R.S.**, **Ordine EspriNet** | ordini a fornitore | Leggono l'ordine dal file del fornitore. |
| **Riassortimento da Vendite** | ordini clienti | Mette nell'ordine il venduto di un periodo: vedi [Prendere le righe dal venduto](#prendere-le-righe-dal-venduto). |
| **Fatturazione Vendite** | fatture | La stessa cosa, per fatturare il venduto di un periodo. |
| **Scontrino SysPC**, **Scontrino Ditron**, **Scontrino Facile** | fatture | Fatturano uno scontrino: vedi [Fatturare uno scontrino](#fatturare-uno-scontrino). |
| **Buoni Pasto** | fatture | Chiede un periodo da cui prendere i buoni pasto. |
| **Fattura XML/P7M** | fatture | Legge le righe da un file di fattura elettronica. |
| **Esistenza Deposito** | documenti di trasporto | Mette nel documento la giacenza di un deposito. |
| **Carico Merci** | autofatture | Prende le righe da un carico: vedi [Autofattura da un carico merci](#autofattura-da-un-carico-merci). |
| **File Listino Prezzi Excel** | ordini clienti, solo Ortofrutta | Mette nell'ordine le righe di un listino prezzi in Excel: vedi sotto. |
| **Movimento GESA** | tutti, solo Taglie e Colori - Calzature | Importa le righe di un movimento del programma GESA: chiede numero e data del movimento, poi il deposito, e se importare anche i prezzi di vendita. |
| **Assegna Prezzo** | tutti, solo Taglie e Colori - Calzature | Mette lo stesso prezzo su tutte le righe del documento, dopo due conferme. |

Nella versione **Taglie e Colori** non ci sono **Riassortimento da Vendite**,
**Fatturazione Vendite**, **Fattura XML/P7M**, **Esistenza Deposito** e
**Foglio Excel**.

**File Listino Prezzi Excel** (**solo Ortofrutta**) chiede conferma e poi il
file, e ne legge il primo foglio dalla riga 11 in giù: codice dell'articolo
nella colonna C, descrizione in D, prezzo in F, quantità di un collo in H,
colli in J. Ogni riga con codice e colli diventa una riga dell'ordine, con
quel prezzo, quei colli e una quantità pari ai colli per la quantità del
collo (1 se manca). Le righe con un articolo che non esiste le segnala una per
una, e restano fuori.
<!-- DA VERIFICARE: con la quantita' scritta come numero il programma la legge dalla colonna G e non dalla H (difetto segnalato, non corretto) -->

<!-- DA VERIFICARE: cosa fanno esattamente Buoni Pasto e Fattura XML/P7M dopo la scelta -->


### La riga del documento

Si apre dal corpo con **F2 - Nuova** o **F3 - Modifica**. Il titolo dice cosa
si sta facendo e su quale documento: *Inserimento Righe Fattura*, *Modifica
Righe Ordine Cliente.* e così via.

![Riga del documento](../../assets/img/vendite/documento-di-vendita-riga.png)

| Campo | Descrizione |
|---|---|
| **Deposito** | Il [deposito](../magazzino/depositi.md) da cui esce la merce. Sulle righe nuove è proposto il **Deposito** dell'[utente](../anagrafiche/utenti.md), se ne ha uno, altrimenti quello della ditta; lo stesso vale per le righe prese con **F7 - Dati** e per la ricerca dell'articolo. |
| **Articolo** | Il codice dell'[articolo](../anagrafiche/anagrafica-articoli.md). Accanto, la descrizione: proposta dall'articolo, si può correggere e allungare su più righe. |
| **Ultime vendite** | Le ultime quattro vendite dell'articolo, con data e prezzo. Sugli ordini a fornitore il riquadro si chiama **Ultimi Acquisti**. |
| **Pezzi x Conf.**, **Esistenza** | Quanti pezzi ha una confezione e quanti ce ne sono in magazzino. |
| **Commessa**, **Cen. Costo/Ricavo** | La [commessa](../contabilita/commesse.md) e il [centro di costo](../contabilita/centri-di-costo.md) della riga. Compaiono solo se la causale di magazzino del documento li gestisce. |
| **Cod. Iva** | L'[aliquota IVA](../contabilita/aliquote-iva.md) della riga. Obbligatoria. |
| **Un. Mis.** | L'[unità di misura](../magazzino/unita-di-misura.md). |
| **Quantità**, **Prezzo** | Quanto e a che prezzo. Il prezzo arriva dal listino del documento. |
| **%Sconto** | Fino a sette sconti in cascata. |
| **Sc.Valore**, **Spese** | Uno sconto in euro e una spesa da aggiungere alla riga. |
| **Sc.Merce** | La quantità data in sconto merce. |
| **Importo** | Il totale della riga. Lo calcola il programma. |
| **Colli**, **Peso Un.**, **Peso** | I colli, il peso di un pezzo con la sua unità, e il peso totale, calcolato. |
| **%Provvig.** | La provvigione dell'agente e quella del capo area. Non c'è sugli ordini a fornitore e sui documenti intestati a un fornitore. |
| **Note** | Una nota sulla riga. |
| **Iva Inclusa** | Dice se il prezzo è IVA compresa, come stabilito nell'articolo. Si legge soltanto. |
| **Già Movimentato** | La riga non muove il magazzino, perché la merce è già uscita: lo segnano le righe prese da uno scontrino o da un carico merci. |
| **Sostituzione** | Merce data in sostituzione: non matura provvigione. |

Alcuni campi compaiono solo in certi casi:

- **Q.ta Evasa** sugli ordini clienti, **Q.ta Ricev.** sugli ordini a
  fornitore: quanto è già stato consegnato o ricevuto. Si legge soltanto;
- **F8 - Ordini** e **F7 - Carichi**, in rosso in alto, sugli ordini a
  fornitore: ricordano i due tasti che mostrano gli ordini ancora aperti e i
  carichi dell'articolo;
- **Lotto**, **SSCC**, **GTIN** e **Scadenza** con la gestione dei lotti attiva
  nella [ditta](../anagrafiche/ditte.md);
- **Coef. Mol.** con l'impostazione **Usa Coefficenti Moltiplicativi** della
  ditta.

La barra ha **F2 - Salva**, che registra la riga e prepara la successiva, e
due pulsanti:

- **F3 - Integraz.** apre le [integrazioni](#le-integrazioni-della-fattura-elettronica)
  della riga. C'è solo su fatture, fatture accompagnatorie e autofatture, e
  solo su una riga già registrata;
- **Maiusc+F3 - Acq. Peso** (++shift+f3++) legge il peso dalla bilancia
  collegata alla postazione e lo mette nella **Quantità**. C'è solo se la
  bilancia è impostata, e legge le bilance DIBAL, NONIS, BIZERBA e WUNDER.
  Alla BIZERBA il programma manda anche il **Prezzo** della riga.

Sul documento già stampato la riga si apre soltanto in lettura e **F2 - Salva**
resta spento.

Tasti utili mentre si scrive la riga:

| Tasto | Dove | Effetto |
|---|---|---|
| ++f4++ | | Apre i listini dell'articolo. |
| ++f6++ | **Prezzo** | Toglie l'IVA dal prezzo. |
| ++f9++ | **Quantità** | Moltiplica la quantità per i pezzi della confezione. |
| ++f9++ | **Prezzo** | Divide il prezzo per la quantità. |
| ++f10++ | **Quantità** | Arrotonda alla confezione intera successiva. |
| ++f10++ | **Prezzo** | Mette o toglie l'IVA dal prezzo. |
| ++f7++, ++f8++ | ordini a fornitore | Mostrano i carichi dell'articolo e gli ordini ancora aperti, da cui si prendono prezzo e sconti. |
| barra spaziatrice, doppio clic | un codice | Apre l'elenco da cui sceglierlo. |

Alcune versioni e alcuni documenti hanno una finestra della riga diversa: la
versione Taglie e Colori, gli ordini dei tabacchi e alcune installazioni
personalizzate.
<!-- DA VERIFICARE: documentare le finestre della riga delle altre versioni (Tabacchi, CO.M.EDIL) -->

**Solo Taglie e Colori.** **F2 - Nuova** e **F3 - Modifica** aprono una
finestra che scrive in una volta tutte le taglie e tutti i colori di un
articolo. Tenendo premuto ++ctrl++ si apre invece la riga normale.

![Riga del documento, versione Taglie e Colori](../../assets/img/vendite/documento-di-vendita-riga-taglie.png)

- In alto l'**Articolo**, con il deposito e la descrizione, e le sue
  classificazioni: **Taglie** (il gruppo di taglie), **Cat. Merc.**, **Cod.
  Iva**, **Reparto**, **Stagione**, **Settore**, **Marchio**, le tre tabelle
  libere della ditta — nell'esempio **Colore For.**, **Tipo Fondo** e **Tipo
  Tomaia** —, **Art. For.**, **Gruppo** e **Sottogrup.**. Il codice
  dell'articolo è di sei cifre; se non esiste, il programma propone di crearlo
  con questi dati.
- Al centro la griglia: una riga per colore, con **Codice** e **Descrizione
  Colore** — la barra spaziatrice o il doppio clic sul codice aprono l'elenco
  dei colori —, e una colonna per ogni taglia del gruppo, in cui si scrivono
  le quantità.
- In basso **Quantità**, che somma la griglia, **Prezzo Un.**, quattro
  **%Sco.** e il **Totale**.

Sulla griglia ++f9++ — lo ricorda la scritta **F9 - Copia Quantità** —
copia nella riga del colore le quantità della riga sopra. Su **Prezzo Un.**
++f9++ divide il prezzo per la quantità e ++f10++ toglie l'IVA. **F2 - Salva**
registra le righe, **Esci** chiude senza salvare.

**Solo Ortofrutta.** La riga ha alcuni campi in più, per la merce venduta a
peso e in casse, e non ha **Sostituzione**:

![Riga del documento, versione Ortofrutta](../../assets/img/vendite/documento-di-vendita-riga-ortofrutta.png)

| Campo | Descrizione |
|---|---|
| **Origine** | L'origine della merce, dalla tabella delle origini. |
| **Partita** | Il numero del carico da cui viene la merce. Indicandolo, origine e imballo si prendono dal carico. |
| **Polymer** | L'imballo: l'elenco propone gli articoli del sottogruppo `IMBALLO`, più `SENZA IMBALLO`. |
| **Tara Imb.**, **Tara Altre** | La tara di un collo e le altre tare della riga. |
| **Tot. Tara** | **Tara Altre** più **Colli** per **Tara Imb.** Lo calcola il programma; l'importo si calcola sulla quantità meno la tara. |
| **Prz. Fornitore** | Il prezzo di acquisto dal fornitore. |

In questa versione ++f9++ su **Quantità** non moltiplica per i pezzi della
confezione: aggiunge alla quantità la tara — **Tara Altre** più **Colli** per
**Tara Imb.** —, così si scrive il peso netto e si ottiene il lordo.

### Piede

Si apre con il pulsante **Piede** e raccoglie i dati del trasporto e le note.
Su ricevute fiscali e autofatture quel pulsante non c'è: al suo posto
compare **Allegati**.

![Piede del documento](../../assets/img/vendite/documento-di-vendita-piede.png)

La finestra è divisa in schede:

| Scheda | Contenuto | Compare |
|---|---|---|
| **Piede** | I dati del trasporto e le righe libere, descritti nella tabella qui sotto. Sulle anomalie restano solo le quattro righe **V A R I E**. | sempre |
| **Note** | Un testo libero sul documento, su più righe, sotto l'intestazione **N O T E**. | sempre |
| **Allegati** | I file allegati al documento. | sempre |
| **Allegati DigitHub**, **Allegati SDI** | I file scambiati con l'intermediario e con il Sistema di Interscambio. | su fatture e fatture accompagnatorie |
| **Scheda Trasporto** | **Committente**, **Caricatore**, **Proprietario** della merce e **Luogo di Carico**, ciascuno con il suo indirizzo, e il **Luogo Compilazione** della scheda. | sui documenti di trasporto |

![Scheda Note del piede](../../assets/img/vendite/documento-di-vendita-note.png)

**F2 - Salva** registra quello che si è scritto in tutte le schede; **Esci**
chiude senza salvare.

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Porto** | | A carico di chi è il trasporto. | *(vuoto)*, `FRANCO`, `ASSEGNATO`, `FRANCO DEPOSITO`, `EX WORKS`, `FRANCO CON ADDEBITO IN FATTURA` |
| **Trasp. a Cura** | | Chi cura il trasporto. | `VETTORE`, `MITTENTE`, `DESTINATARIO` |
| **Inizio Trasporto** | | Data e ora di partenza della merce. | data e ora |
| **Aspetto Merci** | | L'[aspetto esteriore dei beni](../altre-tabelle/note-aspetto-trasporto.md). | codice |
| **Colli** | | Quanti colli. | numero |
| **Peso** | | Il peso e la sua unità. | numero, `Gr.` `Hg.` `Kg.` `Q.` `T.` |
| **Caus. Trasporto** | | La causale del trasporto. | codice |
| **N. Spedizione** | | Il numero che il vettore dà alla spedizione: lettera di vettura o codice di tracciamento. C'è solo su ordini clienti (anche ricorrenti), ordini a fornitore, documenti di trasporto (anche consegnati da terzi) e fatture accompagnatorie, e si può scrivere anche dopo l'emissione: vedi [il numero di spedizione](#il-numero-di-spedizione). | testo, fino a 64 caratteri |
| **Esc. Invio 730** | | Tiene il documento fuori dall'invio al Sistema Tessera Sanitaria. | attivo/non attivo |
| **Tipo Invio 730** | | Che genere di comunicazione mandare. | `INS`, `VAR`, `RIMB`, `CANC` |
| **Trasportatore** | | Il [trasportatore](../anagrafiche/trasportatori.md) incaricato. | codice |
| **Gestione Merce in Transito** | | Segna la merce come in transito. | attivo/non attivo |
| **Vettori**, **Residenza**, **Ritiro Merci** | | Due righe per il primo e il secondo vettore, con la loro residenza e data e ora del ritiro. | codici, testo, data e ora |
| **Scad. Effetti** | | Le date delle scadenze, in chiaro sul documento. | testo |
| **Annotazioni** | | Una riga di note. | testo |
| **VARIE** | | Quattro righe libere che finiscono sul documento stampato. | testo |

#### Il numero di spedizione

Il numero di spedizione arriva spesso dopo che il documento è partito, quando
il corriere ritira la merce. Per questo **N. Spedizione** resta scrivibile
anche su un documento già emesso, evaso, fatturato o contabilizzato, quando
gli altri campi del piede sono bloccati: scrivi il numero e premi
**F2 - Salva**, che in quel caso registra il numero di spedizione e nient'altro.

Il numero serve ai negozi on line collegati a Facile. Quando un ordine
arrivato da [PrestaShop](../ecommerce/prestashop.md), da
[Shopify](../ecommerce/shopify/ordini.md#comunicare-a-shopify-gli-ordini-evasi-o-annullati)
o da [WooCommerce](../ecommerce/woocommerce.md#lo-stato-degli-ordini-937)
risulta evaso, il connettore lo comunica al negozio come spedito e gli passa
il numero di spedizione, che il cliente ritrova nell'email di spedizione.
Il numero si prende dal documento di trasporto o dalla fattura
accompagnatoria che ha evaso l'ordine; se nessuno dei due lo ha, vale quello
scritto sull'ordine stesso. Se il numero non c'è ancora, il negozio riceve lo
stesso lo stato di spedito e il connettore torna a cercare il numero ai giri
successivi, per 30 giorni se non è configurato diversamente.

Lo stesso campo c'è nel piede del documento di Facile Next, con le stesse
regole.

### Totali

Si apre con il pulsante **Totali**. È il riepilogo economico del documento:
quasi tutto lo calcola il programma, e si scrivono a mano solo le voci del
piede.

![Totali del documento](../../assets/img/vendite/documento-di-vendita-totali.png)

| Campo | Si scrive | Descrizione |
|---|:---:|---|
| **Tot. Merce**, **%Sconto**, **Netto Merce** | | Il totale delle righe, lo sconto generale e quello che resta. |
| **Trasp. Imballo** | ● | Spese di trasporto e imballo da addebitare. |
| **Varie** | ● | Altre spese. |
| **Inc. Effetti** | ● | Spese di incasso degli effetti. |
| **C.Iva**, **Rip. Spese**, **Imponibile**, **% Iva o Art. Esenzione**, **Tot. Iva** | | Il castelletto IVA, fino a quattro aliquote per documento. |
| **Esente**, **Non Soggetto**, **Non. Imponibile** | | I tre totali fuori campo IVA. |
| **Imponibile**, **Totale IVA** | | I due totali generali. |
| **Spese (Art. 15 )** | ● | Le spese escluse dalla base imponibile. |
| **Bolli Effetti** | ● | I bolli sugli effetti. |
| **Abbuoni** | ● | L'abbuono concesso. |
| **Acconto** | ● | L'acconto già versato, da scalare. |
| **Omaggi** | | Il valore degli omaggi. |
| **Ritenuta Acconto** | | La ritenuta d'acconto. |
| **Cassa Previd. Prof.** | | Il contributo alla cassa di previdenza. |
| **Enasarco** | | Il contributo Enasarco. |
| **Tot. Quantità** | | La somma delle quantità. |
| **T O T A L E** | | Il totale del documento. |
| **Totale Cauzioni**, **Totale Resi** | | I due totali delle versioni che li gestiscono. |
| **Detrazioni Fiscali** | ● | L'importo che dà diritto a detrazione. |
| **Totale da Pagare** | | Quello che il cliente deve. |
| **Ricavo Lordo**, **%Ric.**, **%Mar.**, **Totale Provvigione** | | Margine e provvigione del documento. Non compaiono su richieste offerta, autofatture e ordini a fornitore. |
| **N. Pedane**, **Costo Pedane** | ● | Le pedane, dove sono gestite. |

A documento emesso le voci che si scrivono a mano diventano di sola lettura e
il pulsante **F2 - OK** sparisce: resta solo **Esci**.

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - Salva** | ++f2++ | Registra il documento. |
| **F3 - Prec.** | ++f3++ | Passa al documento precedente. |
| **F4 - Succ.** | ++f4++ | Passa al documento successivo. |
| **F5 - Cerca** | ++f5++ | Apre l'elenco dei documenti. |
| **F6 - Elimina** | ++f6++ | Cancella il documento, previa conferma. |
| **F7 - Stampa** | ++f7++ | Stampa il documento; se è ancora solo salvato, prima lo emette. Se il salvataggio non riesce, compare il messaggio con la causa e la stampa non parte. |
| **F8 - Corpo** | ++f8++ | Passa alle righe di merce. |
| **F9 - Email** | ++f9++ | Manda il documento per posta al cliente. |
| **Piede**, **Totali** | | Passano al piede e al riepilogo dei totali. |
| **Lista** | | Torna all'elenco dei documenti. |
| **Anteprima** | | Mostra l'anteprima di stampa. |
| **Etichette** | | Stampa le etichette dei colli: vedi [Stampare le etichette dei colli](#stampare-le-etichette-dei-colli). |
| **Allegati** | | Allega un file al documento. |
| **Tracc.** | | Apre un menu con **Etichette Logistiche** ed **Etichette Commerciali**. Compare solo con la gestione dei lotti attiva. |
| **Fatture Elettroniche** | | Apre la gestione della fattura elettronica del documento. Compare solo su fatture, fatture accompagnatorie e autofatture. |
| **Ricarica** | | Rilegge il documento, abbandonando le modifiche non salvate. |
| **Annulla**, **Chiudi** | ++esc++ | Abbandonano il documento. |

## Come si fa

### Emettere una fattura

1. Apri **Menu ▸ Vendite ▸ Fatture ▸ Inserimento**.
2. Indica l'**Intestatario**: il programma propone pagamento, banca, listino e
   sconti dalle condizioni del cliente.
3. Controlla **Tipo Documento** — per una fattura ordinaria `TD01 - FATTURA` —
   e il **Registro**.
4. Premi **F8 - Corpo** e scrivi le righe: **Codice** e **Quantità** bastano,
   il **Prezzo Unit.** arriva dal listino.
5. Vai su **Totali** e controlla il riepilogo IVA.
6. Premi **F2 - Salva**, poi **F7 - Stampa** o **F9 - Email**.

### Emettere una nota di credito

1. Apri **Fatture ▸ Inserimento** come sopra.
2. In **Tipo Documento** scegli `TD04 - NOTA CREDITO`.
3. In **Num. Documento** e **Data Fattura** indica gli estremi della fattura
   che stai stornando.
4. Compila il corpo con le righe da stornare.

### Emettere un documento di trasporto

1. Apri **Menu ▸ Vendite ▸ Doc. di Trasporto ▸ Inserimento**.
2. Compila testata e corpo come per la fattura.
3. Il documento resta poi disponibile per l'
   [emissione differita della fattura](emissione-fatture-da-documenti.md).

### Emettere un DDT trasfert

Un DDT con **Tipo Vendita** `T` raccoglie la merce di **un solo fornitore**: gli
articoli devono avere un fornitore in comune, come fornitore abituale o come
alternativo, secondo l'[anagrafica articoli](../anagrafiche/anagrafica-articoli.md).

1. Apri **Menu ▸ Vendite ▸ Doc. di Trasporto ▸ Inserimento** e metti
   **Tipo Vendita** su `T`.
2. Scrivi le righe. Se un articolo non ha fornitori, o non ne ha in comune con
   quelli già sul DDT, il programma avvisa subito, ma la riga resta.
3. Premi **F7 - Stampa**. Il DDT diventa emesso solo se il fornitore comune
   c'è; altrimenti resta salvato e il messaggio dice quale articolo o quali
   fornitori correggere.

Le righe senza codice articolo, come le descrizioni e le note, non contano.
Se gli articoli hanno più di un fornitore in comune, vale quello che è il
fornitore abituale del maggior numero di righe. Nella versione Taglie e Colori
il secondo fornitore dell'articolo è il **Settore**, quindi conta solo il
fornitore abituale. Il controllo vale per tutti i DDT trasfert, anche senza la
gestione farmaceutica.

### Emettere un DDT di trasferimento fra depositi

Un DDT con una causale di magazzino a **Movimentazione Interna** e un
deposito di arrivo sposta la merce da un deposito all'altro della ditta: non è
una vendita e non va in fattura. La configurazione (causali, cliente con i
dati della società, destinazioni, causale di trasporto) è in
[Trasferire merce e partite fra depositi](../versioni/ortofrutta/trasferimenti-fra-depositi.md).

1. Apri **Menu ▸ Vendite ▸ Doc. di Trasporto ▸ Inserimento** e indica il
   cliente con i dati della società.
2. In **Destinatario** scegli la destinazione di arrivo: **Cau. Magazzino**
   prende la sua causale.
3. Scrivi le righe con il **Deposito** da cui parte la merce e, nella
   versione Ortofrutta, i **Colli**.
4. Nel **Piede** indica una **Caus. Trasporto** con **Escludi da
   Fatturazione Differita**.
5. Premi **F7 - Stampa**: il DDT diventa emesso e la merce passa al deposito
   di arrivo.

Senza una causale di trasporto esclusa dalla fatturazione differita il DDT non
si emette: vale per tutti i DDT con una causale a **Movimentazione Interna**,
anche quelli di conto lavorazione.

### Cambiare il listino di un documento

Se il documento è stato compilato con il listino sbagliato, o il cliente è
passato ad altre condizioni, non serve riscrivere le righe: si cambia il
listino e il programma rifà i prezzi di tutte.

1. Apri il documento e premi **F8 - Corpo**.
2. Premi **F9 - Varia Lis.** e rispondi **Sì** a *Vuoi cambiare il listino
   applicato ?*.
3. Nella finestra **Seleziona Listino** scrivi il numero in **Listino**,
   oppure premi ++f10++, la barra spaziatrice o fai doppio clic sul campo per
   sceglierlo dall'[elenco dei listini](../listini-vendita/gestione-listini.md).
   Accanto compare la descrizione.
4. Premi **F2 - OK**: le righe vengono ricalcolate e il nuovo listino diventa
   quello del documento. **Esci** o ++esc++ chiudono senza cambiare nulla.

Il pulsante è attivo solo finché il documento è nello stato *SALVATA* o
*SALVATO*, cioè non ancora stampato.

Per ogni riga che contiene un articolo il programma:

- prende il prezzo dal listino scelto. Se l'articolo in quel listino non c'è,
  usa il **Listino Principale** della [ditta](../anagrafiche/ditte.md) — o il
  **Listino Trasfert**, per i documenti in trasfert;
- riprende dal listino anche la provvigione dell'agente e, se nella ditta è
  attivo **Sconti Articolo**, gli sconti;
- converte il prezzo quando l'articolo ha i prezzi IVA inclusa e la riga no,
  o il contrario.

Le righe senza articolo, come quelle di sola descrizione, restano come sono.

Il listino **0** vuol dire *ULTIMO PREZZO DI ACQUISTO*: le righe prendono
l'ultimo prezzo pagato al fornitore, senza sconti e senza provvigione. Lo può
scegliere solo un amministratore, oppure chiunque se il documento non aveva
ancora un listino.

!!! warning "La variazione si registra subito"

    Le righe vengono salvate una per una appena si preme **F2 - OK**:
    **Ricarica** non le riporta indietro, e i prezzi o gli sconti corretti a
    mano sulle singole righe vengono sovrascritti. Per tornare ai prezzi di
    prima si ripete l'operazione con il listino di prima.

### Cercare un documento

1. Premi **F5 - Cerca**: si apre la finestra **Cerca**, già compilata con i
   dati del documento a video.
2. Scegli come cercare: **Num. Doc.** (numero e registro), **Data** o
   **Intestatario** (cliente o fornitore, con il suo codice; la barra
   spaziatrice o il doppio clic aprono l'elenco).
3. Premi **F2 - OK**: compare il primo documento dello stesso tipo con numero,
   data o intestatario uguale o successivo a quello indicato. Se non ce n'è
   nessuno, compare l'ultimo.

![Cerca](../../assets/img/vendite/documento-di-vendita-cerca.png)

### Prendere le righe dal venduto

Mette in un ordine cliente — o in una fattura — tutto quello che è stato
venduto da un deposito in un periodo.

1. Apri il documento e premi **F8 - Corpo**.
2. Premi **F7 - Dati** e scegli **Riassortimento da Vendite** (sugli ordini) o
   **Fatturazione Vendite** (sulle fatture).
3. Nella finestra **Riassortimento da Vendite** indica **Da Data**, **A Data**
   e il **Deposito**, poi premi **F2 - OK**.

![Riassortimento da Vendite](../../assets/img/vendite/documento-di-vendita-riassortimento.png)

Il programma legge i movimenti di vendita di quel deposito nel periodo e ne fa
righe, sommando quelle uguali. Il prezzo:

- sugli **ordini** è quello del listino del documento; con il listino 0 è
  l'ultimo prezzo di acquisto, senza sconti;
- sulle **fatture** è quello della vendita, e le righe sono segnate **Già
  Movimentato**: la merce è già uscita, non va scaricata di nuovo.

### Importare le righe da un foglio Excel

Mette nel documento le righe scritte in un foglio Excel: un ordine ricevuto
per posta, un elenco preparato dal fornitore, un conteggio di magazzino.

1. Prepara il foglio come spiegato in
   [Il foglio Excel da importare](#il-foglio-excel-da-importare). Puoi partire
   dal [modello già impostato](../../assets/modelli/documento-righe-importazione.xlsx).
2. Chiudi il foglio in Excel: un file ancora aperto non si può leggere.
3. Apri il documento e premi **F8 - Corpo**.
4. Premi **F7 - Dati** e scegli **Foglio Excel**. Alla domanda *Vuoi importare
   i dati da un foglio Excel ?* rispondi **Sì**.
5. Scegli il file, `.xlsx` o `.xls`. La ricerca parte dalla cartella `in`.
6. Se il foglio non ha la colonna `PREZZO`, il programma avvisa che userà i
   prezzi del listino del documento: rispondi **Sì** per continuare.
7. Se il documento ha già delle righe, il programma chiede se aggiornarle:
   **Sì** completa le righe esistenti, come spiegato in
   [Completare un ordine con le quantità reali e i lotti](#completare-un-ordine-con-le-quantita-reali-e-i-lotti);
   **No** aggiunge le righe del foglio a quelle che ci sono; **Annulla** non
   importa niente.
8. Solo negli **ordini a fornitore**: alla domanda *Vuoi inserire eventuali
   articoli non piu' ordinabili nell'ordine?* rispondi **Sì** se vuoi ordinare
   anche gli articoli non più ordinabili, esclusi dai listini o tolti
   dall'assortimento del deposito; con **No**, già selezionato, restano fuori.
9. Il programma **controlla tutto il foglio prima di scrivere**: vedi
   [Il controllo del foglio](#il-controllo-del-foglio). Se non trova
   anomalie, passa subito all'importazione.
10. Se trova anomalie, ne mostra i conti: rispondi **Sì** per vederne
    l'elenco, con il numero di riga del foglio e il motivo. Poi, alla domanda
    *Vuoi importare lo stesso il foglio Excel?*, rispondi **No** — già
    selezionato — per correggere il foglio e riprovare: nel documento non è
    cambiato niente. Con **Sì** l'importazione continua.
11. Attendi la fine dell'importazione. La finestra di avanzamento mostra a che
    punto è; **Esci** la interrompe, e le righe già importate restano.
12. Leggi il riepilogo: quante righe sono entrate e quante righe del foglio
    sono rimaste fuori.

Le righe importate compaiono nel corpo del documento come quelle inserite a
mano, con la descrizione dell'articolo. Se al passo 7 rispondi **No**, si
**aggiungono** a quelle già presenti: ripetendo l'importazione con lo stesso
foglio, entrano tutte una seconda volta. Per recuperare le righe scartate,
correggile in un foglio a parte con le sole righe mancanti, oppure aggiungile
a mano.

#### Il controllo del foglio

Prima di scrivere una sola riga, il programma legge tutto il foglio e cerca
due tipi di anomalie.

**Righe che non entrano.** Vengono lasciate fuori comunque, anche se
confermi l'importazione:

- l'articolo non è stato trovato, con il motivo quando il codice è stato
  rovinato da Excel;
- la quantità è zero o vuota;
- solo negli ordini a fornitore, l'articolo non è più ordinabile e hai scelto
  di non ordinarlo.

**Righe che entrano come sono scritte.** Sono segnalate perché probabilmente
nel foglio c'è un errore, ma se confermi l'importazione entrano con i dati
del foglio:

- **lotto non presente in archivio**: nessun carico ha mai portato quel lotto
  per quell'articolo. Spesso è un errore di battitura. Se confermi
  l'importazione, il lotto viene **creato subito in archivio**, con la
  scadenza scritta nel foglio, così il documento si registra senza altri
  errori;
- **scadenza diversa da quella del lotto**: il lotto è in archivio con
  un'altra scadenza. L'elenco riporta tutte e due le date. Sulla riga va
  quella del foglio, e la scadenza del lotto in archivio non cambia;
- **scadenza non leggibile**: la cella non contiene una data. Vale come
  vuota, quindi si prende la scadenza del lotto, se il lotto è in archivio.

Se rispondi **No** alla domanda *Vuoi importare lo stesso il foglio Excel?*
il documento resta com'era e non viene creato nessun lotto: correggi il
foglio e ripeti l'importazione.

!!! warning "Un lotto creato dall'importazione non ha un carico"

    Il lotto creato confermando l'importazione è un lotto nuovo a tutti gli
    effetti: il documento di trasporto o la fattura lo scaricano dal
    magazzino, ma nessun carico lo ha mai portato, quindi la sua giacenza va
    sotto zero. Se era un errore di battitura, la merce risulta uscita da un
    lotto che non esiste.
    Prima di confermare, controlla nell'elenco i lotti segnalati.

#### Completare un ordine con le quantità reali e i lotti

Un ordine arrivato da Facile Mobile, o scritto a mano, si può far completare in
magazzino su un foglio Excel e poi rileggere **nello stesso ordine**, senza
duplicare le righe:

1. Prepara il foglio con le colonne `CODICE`, `QUANTITA` e, secondo il caso,
   `COLLI`, `LOTTO` e `SCADENZA`, e una riga per ogni lotto che esce. Non
   mettere la colonna `PREZZO` se vuoi tenere i prezzi dell'ordine.
2. Apri l'ordine, premi **F8 - Corpo**, poi **F7 - Dati ▸ Foglio Excel**, e
   scegli il file.
3. Alla domanda sul listino, per la colonna `PREZZO` che manca, rispondi
   **Sì**.
4. Alla domanda *Il documento contiene gia' delle righe.* rispondi **Sì**.
5. Se il [controllo del foglio](#il-controllo-del-foglio) trova anomalie,
   leggi l'elenco: lotti sconosciuti e scadenze diverse da quelle dei lotti
   sono di solito errori del foglio. Correggili e riparti dal passo 2, oppure
   conferma l'importazione.
6. Leggi il riepilogo: quante righe sono state aggiornate, quante aggiunte e
   quante righe dell'ordine sono rimaste come prima.

Ogni riga del foglio va sulla **prima riga dello stesso articolo** non ancora
aggiornata, nell'ordine in cui le righe sono state inserite, e ne sostituisce
quantità, colli (se nel foglio c'è la colonna `COLLI`), lotto e scadenza (se
scritti), e il codice IVA se è nel foglio. Prezzo e sconti restano quelli della
riga, a meno che il foglio abbia la colonna `PREZZO`. Con la colonna `CODDEP`
conta anche il deposito: la riga del foglio va solo su una riga dello stesso
deposito.

Se lo stesso articolo è nel foglio più volte, per esempio perché esce con due
lotti, la prima riga del foglio aggiorna la riga dell'ordine e le altre si
aggiungono come righe nuove, **con il prezzo e gli sconti della riga
aggiornata**. Una riga del foglio con un articolo che nell'ordine non c'è si
aggiunge come in un'importazione normale.

Non vengono toccate le righe dell'ordine senza articolo, quelle già evase
anche solo in parte, e quelle per cui il foglio non ha una riga: restano come
prima e il riepilogo le conta. Una riga del foglio con quantità zero viene
scartata e lascia la riga dell'ordine com'era.

Dall'ordine completato si fanno poi il documento di trasporto o la fattura con
[Emissione fatture da documenti](emissione-fatture-da-documenti.md): lotti e
scadenze passano sulle righe del nuovo documento, tranne quando si raggruppa
per articoli con **Accorpa Lotti** attivo.

#### Il foglio Excel da importare

Il programma legge il **primo foglio** del file. L'intestazione è la prima
riga che contiene almeno uno dei nomi di colonna qui sotto: le righe sopra,
per esempio un titolo o una data, vengono ignorate. Dalla riga successiva in
giù, un articolo per riga.

| CODICE | DESCRIZIONE | QUANTITA | PREZZO | SCO | COLLI |
|---|---|--:|--:|--:|--:|
| 000123 | PASTA DI SEMOLA 500 G | 12 | 2,35 | 10 | 1 |
| 8001234567890 | OLIO EXTRAVERGINE 1 L | 24 | 1,10 | 10 | 2 |
| ART-45 | DETERSIVO PIATTI 750 ML | 50 | 0,89 | | |

Le colonne sono riconosciute dal **nome** scritto nell'intestazione, non dalla
posizione: l'ordine non conta, e non conta se il nome è scritto in maiuscolo o
in minuscolo. Qualunque altra colonna viene ignorata.

| Colonna | Obbl. | Contenuto |
|---|:---:|---|
| `CODICE` | ● | Il codice dell'articolo, uno dei suoi codici a barre o il codice che gli dà il fornitore. |
| `QUANTITA` | ● | La quantità della riga. Va scritta **senza accento**: `QUANTITÀ` non viene riconosciuta. Una riga con quantità zero o vuota viene scartata. |
| `PREZZO` | | Il prezzo della riga. Se la colonna manca, i prezzi e gli sconti arrivano dal listino del documento. |
| `SCO`, `SCO1` … `SCO6` | | I sette **%Sconto** della riga, in cascata: `SCO` è il primo, `SCO6` il settimo. |
| `SCO_VAL` | | Lo **Sc.Valore**, lo sconto in euro della riga. |
| `SCO_MER` | | Lo **Sc.Merce**, la quantità data in sconto merce. |
| `COLLI` | | I **Colli** della riga, un numero intero. |
| `CODIVA` | | Il codice dell'[aliquota IVA](../contabilita/aliquote-iva.md). Vuota o zero, resta quella dell'articolo. |
| `CODDEP` | | Il codice del [deposito](../magazzino/depositi.md). Vuota o zero, si usa il deposito attivo della ditta. |
| `DESCRIZIONE` | | Non viene registrata: la descrizione arriva dall'articolo. Serve a te per riconoscere la riga, e compare nell'elenco delle anomalie. |
| `LOTTO` o `PARTITA` | | Il **Lotto** della riga, fino a 20 caratteri, scritto in maiuscolo. Vale come il lotto scritto a mano sulla riga: se l'articolo non ha la gestione dei lotti, la riga la prende lo stesso. Un lotto che non è in archivio viene segnalato dal [controllo del foglio](#il-controllo-del-foglio) prima di importare e, se confermi, creato in archivio. **Solo Ortofrutta**: è invece la partita di carico da cui prendere la merce; se l'articolo non è in quella partita, il dato viene lasciato vuoto. |
| `SCADENZA` | | La **Scadenza** della riga: una data di Excel, oppure un testo come `31/12/2026`. Se manca e il lotto è in archivio, si prende la scadenza del lotto; se è diversa da quella del lotto, il controllo del foglio la segnala. Non c'è nella versione **Ortofrutta**. |

● Senza `CODICE` l'importazione non parte. Senza `QUANTITA` parte solo se c'è
`COLLI`, ma fuori dalla versione **Ortofrutta** tutte le righe vengono poi
scartate perché senza quantità.

!!! warning "Con la colonna PREZZO, il listino non c'entra più"

    Se nel foglio c'è la colonna `PREZZO`, il programma prende prezzo **e
    sconti** solo dal foglio. Una cella `PREZZO` vuota dà una riga a prezzo
    zero, e gli sconti del listino non vengono applicati: valgono soltanto
    quelli scritti nelle colonne `SCO`. Se vuoi i prezzi del listino su tutte
    le righe, togli la colonna `PREZZO` dal foglio.

**Come scrivere i valori.**

- **Codici con zeri iniziali**: la colonna `CODICE` va formattata come
  **Testo** prima di scrivere i codici. Altrimenti Excel trasforma `000123` in
  `123`, e l'articolo non viene trovato. Nel modello la colonna è già
  impostata così.
- **Codici a barre**: vanno bene anche come numeri. Excel li può mostrare
  abbreviati, per esempio `8,00123E+12`, ma il numero salvato resta intero e
  viene letto bene. Un codice a barre che comincia con zero, scritto come
  numero, perde lo zero: se così non si trova, il programma lo cerca di nuovo
  completandolo a 13 cifre.
- **Codici rovinati da Excel**: in tre casi le cifre del codice sono già perse
  nel foglio, e il programma non le può recuperare:
    - la cella contiene come **testo** la forma abbreviata, per esempio
      `8,00123E+12`. Succede ai fogli passati da un file CSV;
    - il codice è un numero di **più di 15 cifre**: Excel ne conserva solo le
      prime 15;
    - il numero è stato **accorciato** e finisce con una fila di zeri, per
      esempio `8001230000000`.

    Queste righe finiscono fra gli articoli non trovati, e nell'elenco delle
    anomalie è indicato il motivo. Vanno riscritte nel foglio,
    partendo dal codice originale, in una colonna formattata come **Testo**.
- **Quantità, prezzi e sconti** devono essere numeri, non testo: una quantità
  scritta come testo vale zero, e la riga viene scartata.
- **Sconti**: scrivi `10` per il dieci per cento. Una cella in formato
  percentuale con `10%` vale `0,1` per Excel, e diventerebbe uno sconto dello
  0,1%.
- **Lotti**: un lotto fatto solo di cifre, per esempio `000457`, va scritto in
  una colonna formattata come **Testo**, come i codici: scritto come numero
  perde gli zeri iniziali. Nel modello la colonna è già impostata così.
- **Scadenze**: una data che Excel non riconosce, o un testo che non è una
  data, vale come scadenza vuota, e il controllo del foglio la segnala.
- **Righe vuote**: una riga senza codice viene saltata e non conta fra le
  scartate.

**Solo Ortofrutta.** `PREZZO` e le colonne degli sconti vengono ignorati: i
prezzi arrivano sempre dal listino del documento. Una riga entra se ha la
quantità oppure i colli.

### Fatturare uno scontrino

Una fattura può riprendere le righe di uno scontrino già battuto. Le voci di
**F7 - Dati** sono tre, una per ogni modo in cui gli scontrini arrivano a
Facile:

- **Scontrino Facile**, per gli scontrini battuti con Facile: si indicano
  **Numero** e **Registro** dello scontrino;

    ![Scontrino Facile](../../assets/img/vendite/documento-di-vendita-scontrino-facile.png)

- **Scontrino SysPC** e **Scontrino Ditron**, per quelli dei registratori di
  cassa: si indicano **Data**, **Numero** e
  **Cassa**, e il programma legge lo scontrino dal file che il registratore
  ha prodotto.

    ![Seleziona Scontrino](../../assets/img/vendite/documento-di-vendita-scontrino.png)

In tutti i casi le righe arrivano segnate **Già Movimentato** — il magazzino
l'ha già scaricato lo scontrino — e la fattura non genera scadenze, perché lo
scontrino è già stato pagato. **Numero Scontrino** e **Data Scontrino** della
testata si compilano da soli.

Se la data dello scontrino è diversa da quella della fattura il programma lo
dice e propone di allinearla.

### Autofattura da un carico merci

1. Apri l'autofattura, intestata al fornitore, e premi **F8 - Corpo**.
2. Premi **F7 - Dati** e scegli **Carico Merci**.
3. Indica il numero del carico e premi **F2 - OK**.

Le righe del carico entrano nell'autofattura segnate **Già Movimentato**. Il
carico deve essere dello stesso fornitore dell'autofattura; se ha già un
documento collegato, o una data diversa, il programma lo chiede prima di
proseguire.

### Stampare le etichette dei colli

Il pulsante **Etichette** della testata stampa un'etichetta per ogni collo,
con intestatario — o destinatario — e indirizzo. C'è su fatture, fatture pro
forma, documenti di trasporto, bolle e buoni di consegna.

1. Controlla i **Colli** nel [piede](#piede): il numero di etichette è quello.
   Il programma li calcola con i **Totali**, sommando i colli delle righe.
2. Premi **Etichette**.

Il tipo di etichetta e la stampante si scelgono nelle impostazioni delle
stampanti. Con le stampanti di etichette la stampa parte subito. Con un foglio
di etichette su stampante normale, se l'installazione non ha un modello di
etichetta proprio, si apre la finestra **Etichette Colli**, per usare un
foglio già cominciato:

| Campo | Descrizione |
|---|---|
| **N. Colonne** | Quante etichette ci sono in una riga del foglio, da 1 a 10. |
| **Riga**, **Colonna** | Da quale etichetta del foglio cominciare. Le precedenti restano bianche. |

### Le integrazioni della fattura elettronica

Le integrazioni sono i dati che la fattura elettronica porta oltre a quelli del
documento: l'ordine di acquisto o il contratto del cliente, i codici CUP e CIG
delle pubbliche amministrazioni, il documento di trasporto, lo stato di
avanzamento dei lavori e così via.

1. Nella testata della fattura premi **Fatture Elettroniche** e scegli
   **Integrazioni**. Su un documento nuovo, non ancora salvato, il pulsante
   serve invece a importare una fattura XML.
2. Si apre **Integrazioni Fatture**, con l'elenco di quelle già inserite.
   **F2 - Aggiungi** ne aggiunge una, **F3 - Modifica** (o il doppio clic)
   apre quella selezionata, **F6 - Elimina** la toglie subito, senza
   chiedere conferma.

    ![Integrazioni Fatture](../../assets/img/vendite/documento-di-vendita-integrazioni.png)

3. Nella finestra **Integrazioni** scegli il **Tipo** e compila i campi, che
   cambiano con il tipo; poi premi **F2 - Salva**.

    ![Integrazioni](../../assets/img/vendite/documento-di-vendita-integrazione.png)

| Tipo | Campi |
|---|---|
| `ORDINE ACQUISTO`, `CONTRATTO`, `CONVENZIONE`, `RICEZIONE`, `FATTURE COLLEGATE` | **Num. Documento** (obbligatorio), **Data**, **Num. Linea**, **Commessa - Convenz.**, **Codice CUP**, **Codice CIG**, e **Da Linea** / **A Linea** per riferire l'integrazione solo ad alcune righe |
| `DOC. DI TRASPORTO` | **Num. Documento** e **Data**, obbligatori; **Da Linea** / **A Linea** |
| `FATTURA PRINCIPALE` | **Num. Documento** e **Data**, obbligatori |
| `STATO AVANZ. LAVORI` | **Stato Avanzamento**, il numero del SAL |
| `NORMA DI RIFERIMENTO` | **Descrizione Norma** |
| `CAUSALE` | **Descrizione** |
| `RIF.TO AMMINISTRAZIONE` | **Descrizione**, al massimo 20 caratteri |
| `DATI VEICOLI` | **Immatricolazione** (obbligatoria) e **Km / Ore** |

Se si indicano **Da Linea** e **A Linea** vanno compilati tutti e due, e il
primo non può superare il secondo.

Le stesse integrazioni si possono dare a una **singola riga**: dalla finestra
della riga, **F3 - Integraz.** apre *Integrazione Righe Fatture*. Lì i tipi
sono quelli dell'ordine, del contratto, della convenzione, della ricezione,
delle fatture collegate e del documento di trasporto, più **ALTRI DATI
GESTIONALI**, che chiede **Tipo Dato** (fino a 10 caratteri) e almeno uno fra
**Rif. Numero**, **Rif. Testo** (fino a 60 caratteri) e **Rif. Data**.

## Controlli e messaggi

È la maschera che parla di più di tutto il programma. I messaggi sono
raccolti qui per **momento in cui si incontrano**, non in ordine alfabetico:
quasi sempre quello che serve è capire *a che punto* il documento si è
fermato.

!!! tip "Le domande importanti hanno «No» già selezionato"

    Quasi tutte le domande di questa maschera — fido superato, cliente
    cessato, righe senza lotto, scadenzario da correggere — arrivano con la
    risposta **No** preimpostata. Premere Invio per abitudine **non**
    prosegue: annulla. È voluto, ed è la ragione per cui conviene leggerle
    invece di scacciarle.

### Quando si indica il cliente

Con **Controlla Scad.** a `BANCO+DOC.` nella [ditta](../anagrafiche/ditte.md#scheda-parametri-magazzino), scegliendo il cliente in un documento **nuovo** si apre *Partite Scadute non Incassate*, la stessa finestra della [vendita al banco](vendita-al-banco.md#le-partite-scadute): le scadenze aperte del cliente e dei suoi clienti precedenti, mese per mese, e le loro note. Qui è solo di consultazione: si chiude con **F2 - Continua** e il documento prosegue. Compare quando scegli il cliente dalla ricerca e quando ne scrivi il codice, e ricompare ogni volta che il codice del cliente viene riscritto sul documento ancora nuovo. Non compare riaprendo un documento già salvato, sui documenti intestati a un fornitore, né con `NO` o `BANCO`. Se la finestra non ha nulla da mostrare — nessuna scadenza né nota, nemmeno nei precedenti — non si apre.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il cliente selezionato risulta cessato !<br>Vuoi Continuare ?* | Il cliente ha una data di cessazione nella sua [anagrafica](../anagrafiche/anagrafica-clienti.md). | **Sì** intesta lo stesso il documento. Se il cliente è tornato attivo, la strada giusta è togliere la data di cessazione. |
| *Il cliente è stato sostituito dal cliente … - ….* | Hai indicato in un documento nuovo un cliente che è stato sostituito da un altro (l'altro lo ha come **Cliente Precedente**). L'avviso compare sempre, e solo per i clienti: sui fornitori non c'è. | È un avviso: premi **OK**. Valuta se intestare il documento al cliente nuovo. |
| *Attenzione !<br>E' stato superato il Fido concesso al Cliente (€ …) per l' importo di € …<br><br>Vuoi Continuare ?* | Il documento porta l'esposizione del cliente oltre il fido. L'esposizione comprende le scadenze aperte dei suoi clienti precedenti, se ne ha. | **Sì** prosegue lo stesso. La cifra fra parentesi è il fido, l'altra lo sconfinamento. |
| *Attenzione !<br>E' stato superato il Fido concesso al Cliente (€ …) per l' importo di € …<br>L'esposizione comprende i clienti precedenti.<br><br>Vuoi Continuare ?* | Lo stesso avviso, quando il cliente ha clienti precedenti: la riga in più dice che nell'importo ci sono anche le loro scadenze. | Come sopra. |
| *Attenzione !<br>E' stato superato il Fido concesso al Cliente (€ …) per l' importo di € …<br>Impossibile continuare* | Lo stesso caso, quando a emettere il documento non è un utente amministratore. Anche qui, con clienti precedenti, compare la riga *L'esposizione comprende i clienti precedenti.* | Non si prosegue: chiedi a un amministratore, oppure incassa qualcosa o alza il fido nell'anagrafica del cliente. |
| *Attenzione !<br>E' stato superato il Fido concesso al Cliente (Euro …) per l' importo di Euro …<br><br>Vuoi Continuare ?* | **Solo installazione per l'ortofrutta**: è il messaggio del fido con la cifra scritta *Euro* invece di **€**. Come sopra, con clienti precedenti compare anche la riga *L'esposizione comprende i clienti precedenti.* prima della domanda. | **Sì** prosegue lo stesso. |
| *Attenzione !<br>E' stato superato il Fido concesso al Cliente (Euro …) per l' importo di Euro …<br>Impossibile Continuare!* | **Solo installazione per l'ortofrutta**: lo stesso caso, ma l'installazione è configurata per **non** consentire lo sconfinamento. Anche qui, con clienti precedenti, compare la riga *L'esposizione comprende i clienti precedenti.* | Non si prosegue: o si incassa qualcosa, o si alza il fido nell'anagrafica del cliente. |
| *Non e' stato inserito il destinatario !<br>Vuoi inserirlo ?* | Manca la destinazione della merce. | **Sì** apre la scelta del destinatario. |
| *Indicare il tipo di pagamento !* | Manca il [tipo di pagamento](../contabilita/tipi-di-pagamento.md). | Va indicato: da lì nascono le scadenze. |
| *Il tipo di pagamento non e' stato impostato.<br>Sara' richiesto al momento della fatturazione!* | Su un documento che diventerà fattura più avanti. | Non è un errore: il pagamento verrà chiesto all'emissione della fattura. |
| *Scadenza non indicata!<br>Vuoi Continuare ?* | Il pagamento prevede una scadenza che non è stata scritta. | **Sì** salva senza; la scadenza andrà poi messa a mano nello [scadenzario](../scadenze/gestione-scadenze.md). |

### Quando si scrivono le righe

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Attenzione!<br>Articolo Inesistente<br>Codice … Q.ta …* | Il codice digitato non è in [anagrafica](../anagrafiche/anagrafica-articoli.md). | Controllare il codice o creare l'articolo. |
| *Il codice dell' articolo deve essere composto da sei numeri !* | **Solo Taglie e Colori**, nella [riga](documento-di-vendita.md#la-riga-del-documento) per taglie e colori. | Correggi il codice. |
| *Articolo Inesistente!<br><br>Vuoi Crearlo ?* | **Solo Taglie e Colori**: il codice non è in archivio. | **Sì** crea l'articolo con i dati scritti nella finestra. |
| *Nessuna Quantità Inserita !<br><br>Vuoi Continuare ?* | **Solo Taglie e Colori**: la griglia delle taglie è vuota. | **No**, la risposta proposta, torna sulla griglia. |
| *Con questa procedura e' possibile assegnare lo stesso prezzo a tutte le righe del documento<br><br>Vuoi continuare?* / *Confermi l'assegnazione del prezzo a tutte le righe del documento?* | **Solo Taglie e Colori - Calzature**: hai scelto **F7 - Dati ▸ Assegna Prezzo**. Fra le due domande si scrive il prezzo. | **Sì** a tutte e due cambia il prezzo di tutte le righe. La risposta proposta è **No**. |
| *Codice … non corrispondente ad alcun articolo in archivio!* | Lo stesso caso, leggendo da un lettore o da un file. | Come sopra. |
| *Riga N. …<br>Esistenza non sufficiente per effettuare la vendita!* | L'esistenza dei depositi che l'utente può vedere non copre la quantità. | Controllare la giacenza: può anche essere un carico non ancora registrato. |
| *L'articolo selezionato ha superato la Scorta Max impostata!* | La riga porta l'articolo oltre la scorta massima. | È un avviso: si prosegue. |
| *Non sono ammesse quantità con decimali!* | L'articolo si vende a pezzi interi. | Correggere la quantità. |
| *Non sono ammesse quantita' con decimali nella gestione delle Matricole!<br>Articolo …* | L'articolo è gestito a matricola: ogni pezzo è un pezzo. | Come sopra. |
| *Attenzione!<br>Gestione Lotti attiva per l'articolo selezionato.<br>Vuoi Forzare?* | L'articolo vuole il [lotto](../analisi-dati/analisi-lotti.md) e non è stato indicato. | **No** torna sulla riga per indicarlo; **Sì** vende senza lotto, e la tracciabilità si perde. |
| *Lotto Mancante!<br>Vuoi Continuare ?* | Come sopra, in fase di controllo del documento. | Come sopra. |
| *Non c'è giacenza sufficiente per il lotto indicato!* | Il lotto scelto non ha abbastanza merce. | Scegliere un altro lotto o dividere la riga. |
| *GTIN Mancante!<br>Vuoi Continuare ?* | L'articolo non ha il codice a barre, richiesto da questo tipo di documento. | Conviene aggiungerlo in anagrafica. |
| *Attenzione!<br>Listino di vendita non impostato.<br>Saranno utilizzati i prezzi di acquisto.* | Il documento non ha un listino. | I prezzi proposti saranno quelli di acquisto: è quasi sempre da correggere. |
| *Vuoi cambiare il listino applicato ?* | Si è premuto **F9 - Varia Lis.** nel corpo. | **Sì** apre la scelta del listino; vedi [Cambiare il listino di un documento](documento-di-vendita.md#cambiare-il-listino-di-un-documento). |
| *Utente non abilitato all'utilizzo dei prezzi d'acquisto!* | In **Seleziona Listino** è stato scelto il listino **0** (ultimo prezzo di acquisto) da un utente che non è amministratore, su un documento che aveva già un listino. | Scegliere un listino di vendita, oppure far fare l'operazione a un amministratore. |
| *Impostare l'Aliquota Iva Predefinita prima di Continuare!* | Manca l'[aliquota](../contabilita/aliquote-iva.md) predefinita nelle impostazioni della ditta. | Va impostata una volta per tutte. |
| *Il tipo di documento selezionato non puo' contenere articoli fiscali!* | Si sta mettendo un articolo fiscale — tabacchi, valori bollati — in un documento che non li ammette. | Serve il tipo di documento giusto. |
| *Articolo non più ordinabile!<br><br>Vuoi inserirlo ugualmente nell'ordine?* | In un ordine a fornitore, l'articolo è segnato come non più ordinabile. | **No** lo lascia fuori; **Sì** lo ordina lo stesso. |
| *L'Articolo è già presente nell'ordine.<br><br>Vuoi inserirlo ugualmente?* | L'ordine a fornitore ha già una riga con quell'articolo. | Di solito conviene correggere la quantità della riga che c'è. |
| *Non c'è giacenza sufficiente per il lotto indicato!<br><br>Vuoi continuare?* | Il lotto scelto non copre la quantità. | **Sì** prosegue lo stesso. |
| *Questo DDT Trasfert non potrà essere emesso: gli articoli devono avere un fornitore in comune, abituale o alternativo.<br><br>…* | Su un DDT trasfert, la riga appena salvata — o il passaggio del **Tipo Vendita** a `T` — lascia gli articoli senza un fornitore in comune, oppure l'articolo non ha né fornitore abituale né alternativo. Il messaggio nomina l'articolo o elenca i fornitori presenti. Compare solo quando è questa operazione a creare il problema. | È un avviso: la riga resta. Per poter emettere il DDT togli o cambia la riga, oppure completa i fornitori dell'articolo in [anagrafica](../anagrafiche/anagrafica-articoli.md). |
| *Il deposito della riga è lo stesso di arrivo del trasferimento.<br><br>Vuoi salvare la riga ugualmente?* | Su un DDT con una causale di trasferimento (a **Movimentazione Interna**, con un deposito di arrivo), il **Deposito** della riga è proprio quello di arrivo: la merce non si sposterebbe. | **No**, la risposta preimpostata, non salva la riga: metti il deposito da cui parte la merce. **Sì** la salva com'è. |
| *Le righe di un trasferimento devono avere i colli: senza, la giacenza in colli della partita non si sposta.<br><br>Vuoi salvare la riga ugualmente?* | **Solo Ortofrutta.** Sullo stesso DDT di trasferimento, la riga ha i **Colli** a zero. | **No**, la risposta preimpostata, non salva la riga: scrivi i colli. **Sì** la salva com'è, e nei riepiloghi della partita per deposito i colli non si spostano. |
| *Vuoi abilitare la gestione del lotto ?* | L'articolo non ha la gestione dei lotti e si sta indicando un lotto. | **Sì** la attiva sull'articolo. |
| *Vuoi azzerare la quantità ?* | Si è chiesto di riprendere la quantità con ++f5++. | **Sì** la azzera prima. |
| *Errore comunicazione con Bilancia Checkout!* / *Impossibile comunicare con la bilancia!* | Con **Maiusc+F3 - Acq. Peso** la bilancia non risponde. | Controllare cavo, accensione e impostazione della bilancia nella postazione. |
| *Peso Instabile!<br><br>Far stabilizzare il peso prima dell'acquisizione!* | Il piatto si muove. | Aspettare e ripetere. |
| *Sovrappeso<br><br>Peso fuori dal range consentito!* / *Sottopeso<br><br>Peso fuori dal range consentito!* | Il peso è fuori dai limiti della bilancia. | Il pezzo non si pesa su quella bilancia. |
| *Bilancia non a livello!* | La bilancia non è in piano. | Va livellata. |
| *La lettura del peso non è disponibile per la bilancia impostata nella postazione.* | Con **Acq. Peso**, la bilancia della postazione è di un tipo da cui la riga del documento non sa leggere il peso (OMEGA CHECKOUT). | Scrivi la quantità a mano. |
| *Posizionare sul piatto della bilancia l'articolo da pesare e ripetere l'operazione!* | Con una bilancia BIZERBA, il peso non si è stabilizzato o il piatto è vuoto. | Appoggia l'articolo, aspetta che si fermi e ripeti. |

### Quando si stampano le etichette

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Calcolare i totali per stabilire il numero di etichette !* | Si è premuto **Etichette** su un documento non ancora stampato, con i **Colli** a zero. | Apri i **Totali**, che contano i colli, e ripeti. |
| *Non ci sono etichette da stampare !* | Il documento stampato non ha colli. | Non c'è niente da stampare. |
| *Vuoi confermare le etichette ?* | Si è premuto **F8 - Etichette** nel corpo. | **Sì** apre ogni etichetta per confermarla, **No** le stampa direttamente, **Annulla** non stampa. |
| *Tipo Stampante Barcode non Impostato.* | La stampante delle etichette è impostata, ma non il suo tipo. | Si completa nelle impostazioni delle stampanti. |

### Quando si compilano le integrazioni

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *La descrizione inserita sarà troncata a 20 caratteri!* | Nel tipo `RIF.TO AMMINISTRAZIONE` la descrizione è più lunga di 20 caratteri. | La fattura elettronica ne porta solo 20: conviene abbreviarla. |
| *Il Tipo Dato è stato troncato a 10 caratteri!* | Negli altri dati gestionali di una riga, il tipo dato è più lungo di 10 caratteri. | Controlla il testo rimasto. |
| *Il Rif. Testo è stato troncato a 60 caratteri!* | Come sopra, per il riferimento testuale. | Come sopra. |
| *Il numero deve avere 2 decimali.<br>Non ci devono essere separatori di migliaia e il separatore decimale deve essere il . (punto)!* / *Il numero deve avere al massimo 2 decimali.<br>…* | **Rif. Numero** non è scritto come lo vuole la fattura elettronica. | Scrivilo con il punto e al massimo due decimali, per esempio `1250.50`. |
| *E' obbligatorio inserire dati in almeno uno dei tre campi!* | Negli altri dati gestionali mancano **Rif. Numero**, **Rif. Testo** e **Rif. Data**. | Compilane almeno uno. |

### Quando il cliente è una pubblica amministrazione

Questa famiglia di messaggi nasce tutta dallo stesso controllo: la ditta ha
**un registro, una causale e una sezione dedicati** alle fatture e alle note
di credito verso la PA, e il documento deve usare quelli.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Il Cliente e' una pubblica amministrazione!<br>Vuoi utilizzare il registro e la causale per le Fatture PA ?* | Il cliente è marcato come PA. | **Sì** cambia registro e causale da sé: è la risposta giusta quasi sempre. |
| *Il Destinatario e' una pubblica amministrazione!<br>Vuoi utilizzare il registro e la causale per le Fatture PA ?* | Come sopra, quando è il destinatario a essere una PA. | Come sopra. |
| *Registro Documento non coincide con Registro Fatture PA impostato sulla Ditta!<br>Vuoi continuare ?* | Il documento usa un registro diverso da quello dedicato. | **No** e si corregge il registro: proseguire porta a una fattura che l'invio rifiuterà. |
| *Causale Contabile Documento non coincide con Causale Contabile Fatture PA impostata sulla Ditta!<br>Vuoi continuare ?* | Come sopra, per la causale. | Come sopra. |
| *Sezione Documento non coincide con Sezione Causale Contabile Fatture PA impostata sulla Ditta!<br>Vuoi continuare ?* | Come sopra, per la sezione. | Come sopra. |
| *Registro Fatture PA non impostato su Ditta!* | Nelle impostazioni della [ditta](../anagrafiche/ditte.md) manca il registro dedicato. | Va impostato prima di emettere fatture alla PA. |
| *Causale Contabile Fatture PA non impostata su Ditta o non valida!* | Manca la causale dedicata. | Come sopra. |
| *Sezione Fatture PA non impostata sulla Causale Contabile Fatture PA o non valida!* | La causale dedicata non ha la sezione. | Come sopra. |
| *Il documento risulta gia' inviato alla PA!<br>Vuoi continuare ?* | Si sta modificando un documento già trasmesso. | **No**. Quello che è stato inviato si corregge con una nota di credito, non riscrivendolo. |
| *Il documento non contiene righe di dettaglio dei beni/servizi!* | La fattura elettronica non ha righe. | Va compilato il corpo. |
| *Codice abilitazione per l' invio e il controllo esiti delle Fatture PA non impostato.<br>Contattare la R.S.A. … per ottenere ed impostare il codice.* | Manca il codice di abilitazione al servizio di invio. | È R.S.A. a fornirlo. |
| *Impostare codice fiscale sulla ditta!* / *Partita iva non impostata sulla ditta!* | Mancano i dati della ditta emittente. | Si completano nella scheda della ditta. |
| *Identificativo Nazione (ISO alpha-2) non impostato su ditta!* / *Il codice nazione impostato sulla ditta deve essere di due caratteri!* | Il codice nazione della ditta manca o è scritto male. | Deve essere di due lettere, per esempio `IT`. |

Le stesse identiche righe esistono per le **note di credito**, con «Note
Credito PA» al posto di «Fatture PA».

### Quando si salva, si stampa o si invia

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *IL documento e' ancora bloccato!<br>Vuoi sbloccarlo ?* | Il documento è bloccato — di solito perché aperto altrove, o lasciato aperto da una sessione caduta. | **Sì** lo sblocca, ma solo per gli utenti che ne hanno il permesso. |
| *Per poter eseguire la stampa il documento deve essere sbloccato!* | Come sopra, al momento della stampa. | Va sbloccato prima. |
| *Per il documento risultano gia' incassi per … Euro.<br>Se continui con l' operazione e non ristampi il documento, devi correggere manualmente lo scadenzario.<br>Vuoi Continuare ?* | Si sta modificando un documento su cui sono già stati registrati incassi (o pagamenti, per l'autofattura). | Leggerlo bene: proseguendo **senza ristampare**, lo scadenzario resta con i vecchi importi e va sistemato a mano. |
| *Confermi la stampa della fattura ?* | Conferma prima di stampare. | È il momento in cui il documento **diventa emesso**: magazzino, scadenze e provvigioni si muovono adesso. |
| *Un DDT Trasfert si emette solo se gli articoli hanno un fornitore in comune, abituale o alternativo.<br><br>…* | Stampando un DDT con **Tipo Vendita** `T`, gli articoli non hanno un fornitore in comune, oppure uno non ha fornitori. Sotto, il messaggio nomina l'articolo o elenca i fornitori presenti. | Il DDT resta salvato e non viene emesso. Correggi le righe o i fornitori in anagrafica e ristampa: vedi [Emettere un DDT trasfert](documento-di-vendita.md#emettere-un-ddt-trasfert). |
| *La causale di magazzino è un movimento interno: il DDT si emette solo con una causale di trasporto esclusa dalla fatturazione differita.* | Stampando un DDT la cui **Cau. Magazzino** è a **Movimentazione Interna** — un [trasferimento fra depositi](../versioni/ortofrutta/trasferimenti-fra-depositi.md), un conto lavorazione — mentre la **Caus. Trasporto** del piede manca o non ha **Escludi da Fatturazione Differita**. Senza questo controllo il DDT finirebbe nella fattura differita. | Il DDT resta salvato e non viene emesso. Apri il **Piede**, scegli una [causale di trasporto](../altre-tabelle/note-aspetto-trasporto.md) con **Escludi da Fatturazione Differita** e ristampa. |
| *Vuoi Stampare il Documento?* | Proposta di stampa dopo il salvataggio. | **No** lascia il documento salvato ma non emesso. |
| *Vuoi Contabilizzare il documento ?* | Proposta di [contabilizzazione](contabilizzazione-documenti.md). | **Sì** genera la registrazione di prima nota. |
| *Il Record è stato modificato da un altro processo.* | Mentre il documento era aperto a video, qualcuno l'ha cambiato da un'altra postazione o da un'altra maschera. Esce anche quando il programma si accorge che stava per scrivere su un documento diverso da quello a video: in quel caso blocca la scrittura e ne lascia traccia nel registro degli errori. | Il documento viene riletto com'è in archivio e il comando — stampa, corpo, totali, piede — **non prosegue**. Controlla i dati a video e ripeti il comando. |
| *Il record è stato modificato da un altro nodo della rete.* | Lo stesso, con il testo che usa il motore SQL: mentre il documento era aperto a video, un'altra postazione l'ha cambiato. | Il documento viene riletto com'è in archivio, con le modifiche dell'altra postazione, e il comando non prosegue. Rifai le tue modifiche e salva di nuovo. |
| *Record cancellato da un altro processo* | Il documento è stato eliminato da un'altra postazione mentre era aperto a video. | Il comando non prosegue: la maschera passa al documento successivo, o si chiude se era aperta su quel solo documento. |
| *Impossibile trovare il documento in archivio!* | Il documento non c'è più: qualcuno l'ha eliminato. | Ricaricare l'elenco. |
| *Il record richiesto non è presente in archivio.* | Un codice richiamato dal documento non esiste più. | Controllare i codici della testata. |
| *Record di un archivio relazionato non trovato!* | Manca una tabella collegata — pagamento, banca, aliquota, agente. Con **F3 - Prec.**, **F4 - Succ.** o **F5 - Cerca** il documento cercato non si apre e a video resta quello di prima, che si può salvare senza rischi. | Va ripristinata la voce mancante. |
| *SMTP Server non impostato !* | Si è premuto **F9 - Email** senza il server di posta configurato. | Si imposta nella scheda della [ditta](../anagrafiche/ditte.md). |
| *Mittente Email non impostato !* | Manca l'indirizzo del mittente. | Si imposta sull'[utente](../anagrafiche/utenti.md) o sulla postazione. |
| *Errore CrystalReport …* | Il modello di stampa non si apre o non trova i dati. | Riportare all'assistenza il testo completo: contiene il nome del report e il codice dell'errore. |

!!! warning "Il messaggio sugli incassi già registrati è il più costoso da ignorare"

    *Per il documento risultano gia' incassi per … Euro* significa che il
    documento che si sta cambiando ha già una vita nello scadenzario.
    Rispondendo **Sì** e non ristampando il documento, gli importi in
    scadenza restano quelli di prima: il cliente risulterà debitore della
    cifra sbagliata, e la differenza salterà fuori al primo sollecito.

### Le righe che arrivano da fuori

Quando il corpo del documento non si scrive ma si **importa** — da un foglio
Excel, da un file del fornitore, da un carico merci, da uno scontrino — i
controlli sono altri.

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Colonna CODICE non trovata nel documento !* | Il foglio Excel non ha la colonna del codice. | È obbligatoria: il foglio va sistemato. |
| *Colonna PREZZO non trovata nel documento !<br>Continuando nell'importazione saranno inseriti i prezzi del listino associato al documento.<br>Vuoi continuare?* | Manca la colonna del prezzo. | **Sì** prende i prezzi dal listino: va bene se i prezzi sono i propri, non se erano quelli del fornitore. |
| *Nessuna tra le Colonne QUANTITA o COLLI e' stata trovata nel documento !* | Manca la quantità. | Serve almeno una delle due colonne. |
| *Il documento contiene gia' delle righe.<br><br>Si': ogni riga del foglio aggiorna la riga dello stesso articolo (quantita', colli, lotto e scadenza); le righe in piu' si aggiungono.<br>No: le righe del foglio si aggiungono a quelle esistenti.<br><br>Vuoi aggiornare le righe esistenti?* | Hai scelto **F7 - Dati ▸ Foglio Excel** su un documento che ha già delle righe. | **Sì** completa le righe esistenti: vedi [Completare un ordine con le quantità reali e i lotti](#completare-un-ordine-con-le-quantita-reali-e-i-lotti). **No** aggiunge le righe del foglio, come prima. **Annulla** chiude senza importare niente. |
| *Importazione terminata.<br><br>Righe aggiornate : …<br>Righe aggiunte : …<br>Righe del documento rimaste come prima : …<br>Righe del foglio non importate : …<br>Lotti creati in archivio : …* | Fine di **F7 - Dati ▸ Foglio Excel** quando hai scelto di aggiornare le righe esistenti. Se hai interrotto l'importazione, la prima riga dice *Importazione interrotta.* e i conti si fermano lì. | *Rimaste come prima* sono le righe dell'ordine che il foglio non ha toccato: controllale, sono gli articoli che il magazzino non ha riportato. Le righe del foglio non importate sono quelle già elencate dal controllo del foglio. |
| *Vuoi inserire eventuali articoli non piu' ordinabili nell'ordine?* | In un ordine a fornitore hai scelto **F7 - Dati ▸ Foglio Excel**. | **Sì** mette nell'ordine anche gli articoli non più ordinabili, quelli esclusi dai listini e quelli tolti dall'assortimento del deposito; **No**, già selezionato, li salta e li segnala nel controllo del foglio. |
| *Controllo del foglio terminato.<br><br>Righe da importare : …<br>Articoli non trovati : …<br>di cui con il codice rovinato da Excel : …<br>Righe senza quantita' : …<br>Righe non piu' ordinabili : …<br>Lotti non presenti in archivio : …<br>Scadenze diverse da quelle dei lotti : …<br>Scadenze non leggibili : …<br><br>Le righe con l'articolo non trovato o senza quantita' non saranno importate; le altre entrano come sono scritte nel foglio.<br>I lotti non presenti in archivio saranno creati, con la scadenza scritta nel foglio.<br><br>Vuoi vedere l'elenco delle anomalie?* | **F7 - Dati ▸ Foglio Excel**: il [controllo del foglio](#il-controllo-del-foglio) ha trovato qualcosa. Nel documento non è stato ancora scritto niente. La riga dei codici rovinati c'è solo se ce ne sono; quella dei non più ordinabili solo negli ordini a fornitore; le tre dei lotti e delle scadenze solo se il foglio ha la colonna `LOTTO` o `SCADENZA`, e mai in Ortofrutta; la frase sui lotti da creare solo se ce ne sono. | **Sì** apre l'elenco, con il numero di riga del foglio, il codice, la descrizione e il motivo di ogni anomalia; per le scadenze diverse, le due date. |
| *Vuoi importare lo stesso il foglio Excel?* | Segue il riepilogo del controllo del foglio. | **No**, già selezionato, chiude senza scrivere niente: correggi il foglio e ripeti l'importazione. **Sì** importa le righe valide, con i lotti e le scadenze come sono scritti nel foglio, e crea in archivio i lotti che mancano. |
| *Controllo del foglio interrotto: non e' stato importato niente.* | Hai premuto **Esci** sulla barra di avanzamento durante il controllo del foglio. | Nulla: il documento è com'era. Ripeti l'importazione quando vuoi. |
| *Importazione terminata.<br><br>Righe importate : …<br>Righe del foglio non importate : …<br>Lotti creati in archivio : …* | Fine di **F7 - Dati ▸ Foglio Excel**. La riga dei lotti c'è solo se ne sono stati creati. Se hai interrotto l'importazione, la prima riga dice *Importazione interrotta.* e i conti si fermano lì. | Nulla: è il resoconto. Le righe non importate sono quelle già elencate dal [controllo del foglio](#il-controllo-del-foglio): correggile in un foglio a parte, o aggiungile a mano. |
| *Vuoi inserire eventuali articoli non piu' ordinabili?* | In un ordine a fornitore stai scaricando le letture del palmare o di un lettore di codici a barre. | Come sopra, ma qui il pulsante già selezionato è **Sì**. |
| *Nessun codice articolo presente per la riga n. …<br>La riga sara' scartata e dovra' essere inserita manualmente!* | Una riga del file non ha codice. | La riga **non entra**: va aggiunta a mano. |
| *Non e' possibile accoppiare l'articolo della riga n. …<br>La riga sara' scartata e dovra' essere inserita manualmente!* | Il codice della riga non si aggancia a nessun articolo. | Come sopra. |
| *Confermi l'Importazione del Movimento da GESA ?* / *Vuoi Importare i Prezzi di Vendita ?* | **Solo Taglie e Colori - Calzature**: hai scelto **F7 - Dati ▸ Movimento GESA**. | **Sì** alla prima importa il movimento; la seconda decide se prendere anche i prezzi di vendita. |
| *Vuoi importare i dati da un foglio Excel ?* | Hai scelto **F7 - Dati ▸ Foglio Excel** oppure, **solo Ortofrutta**, **File Listino Prezzi Excel**. | **Sì** chiede il file. |
| *Deposito principale non impostato o non valido !* | Hai scelto **F7 - Dati ▸ Foglio Excel**, **Articoli** oppure, **solo Ortofrutta**, **File Listino Prezzi Excel**, e il deposito da usare non è valido: quello dell'[utente](../anagrafiche/utenti.md), se ne ha uno, altrimenti quello attivo della ditta. | Correggi il **Deposito** dell'utente, o impostalo nella [ditta](../anagrafiche/ditte.md). |
| *Impossibile inizializzare il file excel!* | **F7 - Dati ▸ Foglio Excel**: il programma non riesce ad avviare la lettura del foglio. | Riprova; se si ripete, chiama l'assistenza. |
| *Riga … - articolo '… …' non trovato* | **Solo Ortofrutta**, **File Listino Prezzi Excel**: il codice di quella riga del foglio non è in archivio. | La riga non entra: crea l'articolo, o aggiungila a mano. |
| *Impossibile aprire il file …!<br><br>…* | **Solo Ortofrutta**, **File Listino Prezzi Excel**: il file non si apre; segue la spiegazione. | Chiudilo in Excel e riprova. |
| *Impossibile aprire il file excel!<br><br>…* | **F7 - Dati ▸ Foglio Excel**: il file scelto non si legge. Sotto il messaggio c'è il motivo, per esempio *No such file or directory.* se il file non è più dove l'hai scelto. | Controlla il file indicato dal motivo: se è aperto in Excel chiudilo, se è stato spostato sceglilo di nuovo, poi riprova. |
| *Impossibile accedere al foglio!<br><br>…* | Il file è aperto altrove o non è leggibile; sotto il messaggio c'è il motivo. | Chiuderlo in Excel e riprovare. |
| *In archivio non e' stato trovato nessun documento col numero e data corrispondenti al carico merci!<br>Impossibile continuare.* | Si sta generando un'autofattura da un carico che non ha documento. | Il carico va completato prima. |
| *In archivio sono stati trovati piu' documenti con stesso numero e data!<br>Impossibile continuare.* | Due documenti hanno lo stesso numero e la stessa data. | Vanno distinti prima di procedere. |
| *Il fornitore del carico non coincide con l' intestatario dell' Autofattura !* | L'autofattura è intestata a un soggetto diverso dal fornitore del carico. | Si corregge l'intestatario. |
| *La data del carico non coincide con la data dell' Autofattura !<br>Vuoi adeguare la data dell' Autofattura ?* | Le due date non coincidono. | **Sì** allinea la data. |
| *Data Documento non coincide con data scontrino!* / *La data dello scontrino non coincide con la data della Fattura !<br>Vuoi adeguare la data della Fattura ?* | Si sta emettendo una fattura da uno [scontrino](scontrini.md) di un altro giorno. | **Sì** allinea. |
| *Al carico sono gia' associati documenti fiscali!<br><br>Vuoi Continuare ?* | Il carico ha già generato un documento. | **No**, a meno di sapere perché lo si sta rifacendo. |
| *Carico Merci non trovato in archivio !* | Il numero di carico indicato non esiste nell'esercizio. | Il numero viene richiesto di nuovo. |
| *Scontrino non trovato in archivio !* | Con **Scontrino Facile**, il numero indicato non esiste nell'esercizio. | Il numero viene richiesto di nuovo. |
| *Impossibile aprire il file !<br><br>SCONTRINO.TXT* / *Impossibile aprire il file!* | Il file che il registratore di cassa doveva produrre non c'è o non si legge. | Controllare il collegamento con la cassa e ripetere. |
| *Tipo record sconosciuto !<br><br>Tipo : …   Riga : …<br><br>Vuoi continuare ?* | Il file dello scontrino contiene una riga che il programma non riconosce. | **Sì** prosegue con il resto del file; conviene segnalarlo all'assistenza. |
| *PLU … - Reparto … - Q.ta … Totale …<br> Non trovato in archivio* | Una riga dello scontrino ha un PLU che non corrisponde a nessun articolo. | Controlla la fattura con lo scontrino, e collega quel PLU all'articolo in [anagrafica](../anagrafiche/anagrafica-articoli.md). |

### Quello che il programma non dice

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *(nessun messaggio, solo un segnale acustico)* | Manca un campo obbligatorio. | Guarda dove si è posizionato il cursore: è il campo da compilare. |

!!! note "I messaggi che non trovi qui"

    Restano fuori quelli delle lavorazioni che hanno una pagina propria — la
    [fattura elettronica](fatture-elettroniche-attive.md), gli
    [scontrini](scontrini.md), i [documenti accompagnatori](documenti-accompagnatori-semplificati.md),
    le [casse e bilance](../casse-bilance/casse.md) — e quelli delle
    installazioni con gestioni particolari, come i tabacchi o l'ortofrutta.

## Note

!!! note "Una maschera per tutti i documenti"

    Fatture, DDT, bolle, buoni di consegna, ricevute fiscali, autofatture e
    ordini si compilano tutti qui: cambia il registro e cambiano alcuni campi,
    ma il modo di lavorare è lo stesso. I **preventivi** fanno eccezione e
    hanno la [loro maschera](preventivi.md).

!!! warning "Il magazzino si scarica alla stampa, non al salvataggio"

    **F2 - Salva** registra il documento e basta: la merce non si muove, le
    scadenze non nascono, le provvigioni non maturano. Il documento resta una
    bozza, in stato *salvato*.

    Tutto succede quando il documento viene **emesso**, cioè con **F7 -
    Stampa** (o con l'emissione in blocco). In quel momento, e una volta sola,
    il programma:

    - **scarica il magazzino** delle righe;
    - genera le **scadenze** secondo il tipo di pagamento;
    - calcola e registra le **provvigioni** dell'agente.

    **Annullare** il documento fa il percorso inverso: la merce torna in
    magazzino e scadenze e provvigioni vengono tolte.

    È il motivo per cui una bozza non si vede nelle giacenze e non compare nello
    scadenzario: finché non è stampata, per il resto del programma non esiste.

!!! note "Cosa cambia nella testata secondo il tipo di documento"

    I campi sono sempre gli stessi: quello che cambia sono **le etichette** e,
    in pochi casi, la sparizione di un campo.

    Le due coppie in basso si rinominano così:

    | Documento | Primo numero e data | Numero e data di riferimento |
    |---|---|---|
    | Fattura | Num. Fattura / Data Fattura | Numero Scontrino / Data Scontrino |
    | Fattura pro forma | Numero Doc. / Data Doc. | Doc. Riferimento / Data Doc. Rif. |
    | Documento di trasporto | Num. D.D.T. / Data D.D.T. | Num. Fattura / Data Fattura |
    | Bolla | Num. Bolla / Data Bolla | Num. Fattura / Data Fattura |
    | Buono di consegna | Num. Buono / Data Buono | Num. Fattura / Data Fattura |
    | Ricevuta fiscale | Num. Ricevuta / Data Ricevuta | Num. Doc. Rif. / Data Doc. Rif. |
    | Autofattura | Num. Autofat. / Data Autofat. | Num. Doc. Rif. / Data Doc. Rif. |
    | Ordine cliente e ordine ricorrente | Num. Ordine / Data Ordine | Num. Doc. Rif. / Data Doc. Rif. |
    | Ordine a fornitore | Num. Ordine / Data Ordine | Num. Doc. Rif. / Data Doc. Rif. |
    | Richiesta di offerta | Num. Richiesta / Data Rich. | V/S Offerta / Data Offerta |
    | Reso da cliente | Num. Reso / Data Reso | Numero Nota Cre. / Data Nota Cre. |
    | Anomalia | Num. Anomalia / Data Anomalia | Doc. Riferimento / Data Doc. Rif. |

    E questi campi spariscono:

    - **Consegna** c'è **solo sugli ordini**, clienti e fornitori;
    - **Ric. Fiscale / Raggruppa** non c'è su ricevute fiscali, autofatture,
      richieste di offerta e anomalie;
    - **Registro** sparisce se la [ditta](../anagrafiche/ditte.md) è impostata a
      registro unico;
    - sulle **anomalie** spariscono anche **Tipo Documento**, **Cau.
      Magazzino** e **Add. Spese**, e **Cau. Contabile** diventa *Oggetto*.


!!! note "Che cosa stampa il pulsante Tracc."

    Le **etichette di tracciabilità** delle righe del documento: aperto il
    pulsante si sceglie fra **Etichette Logistiche** ed **Etichette
    Commerciali**, e il programma usa il modello di etichetta impostato nella
    ditta.

    Vengono stampate solo le righe complete: quelle con la **gestione lotti**
    attiva sull'articolo e con **lotto**, **GTIN** e **data di scadenza**
    compilati. Una riga a cui manca uno dei tre non produce etichetta.

    Il pulsante c'è solo se nella ditta è attiva la gestione dei lotti.

## Vedi anche

- [Gestione documenti](gestione-documenti.md)
- [Preventivi](preventivi.md)
- [Emissione fatture da documenti](emissione-fatture-da-documenti.md)
- [Contabilizzazione dei documenti](contabilizzazione-documenti.md)
