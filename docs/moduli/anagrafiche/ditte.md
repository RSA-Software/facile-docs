---
title: Ditte
description: L'anagrafica delle aziende gestite da Facile e tutte le impostazioni che ne governano il funzionamento — scheda per scheda, dai progressivi alla fatturazione elettronica.
modulo: Archivi
maschera_id: IDD_DIT_DITTE
---

# Ditte

La scheda dell'azienda: i suoi dati fiscali, i progressivi dei documenti, i
parametri di magazzino e di contabilità, la modulistica, la fatturazione
elettronica. È la maschera che decide **come si comporta il programma** per
quella ditta. Da qui si passa anche da un'azienda all'altra.

!!! info "In sintesi"

    - **Percorso:** Menu ▸ Archivi ▸ Ditte ▸ Inserimento *(oppure* Modifica *o* Cambio Ditta*)*
    - **Scorciatoia:** ++f2++ salva, ++f3++ precedente, ++f4++ successiva, ++f5++ cerca, ++f6++ elimina
    - **Permessi richiesti:** l'inserimento chiede una password di amministrazione; la voce di menu si abilita per ogni utente da [Archivi ▸ Utenti](utenti.md). Il comando **F7** compare **solo agli amministratori**

---

## A cosa serve

Facile può gestire più aziende nello stesso programma, ciascuna con i suoi
archivi e le sue impostazioni. Questa maschera è dove quelle impostazioni si
scrivono.

È anche la risposta a molte domande che nascono altrove nel manuale: quando una
scheda dice *«dipende dalle impostazioni della ditta»* — il deposito attivo,
l'aliquota IVA predefinita, il listino principale, i registri, le causali di
servizio, le tre tabelle di classificazione libere — l'impostazione si trova
qui.

**Cambio Ditta** non modifica nulla: serve solo a spostarsi sull'azienda con cui
si vuole lavorare.

## Prerequisiti

Per creare una ditta nuova serve la password di amministrazione. Per lavorare
davvero con l'azienda appena creata occorrerà poi popolare le tabelle di base:
[aliquote IVA](../contabilita/aliquote-iva.md),
[depositi](../magazzino/depositi.md),
[causali di magazzino](../magazzino/causali-magazzino.md),
[causali contabili](../contabilita/causali-contabili.md) e il
[piano dei conti](../contabilita/conti.md). Il programma lo ricorda alla fine
dell'inserimento.

## La maschera

![Ditte](../../assets/img/anagrafiche/ditte.png)

La finestra si chiama **Inserimento Ditte**. In alto ci sono i tre campi che
identificano l'azienda, sotto una fila di schede, una per famiglia di
impostazioni:

| Scheda | Cosa contiene |
|---|---|
| **Generale** | Dati anagrafici e fiscali dell'azienda, regime fiscale e IVA. |
| **Progressivi** | I numeratori dei registri IVA, del libro giornale e degli altri bollati. |
| **Date Bollati** | L'ultima data stampata su ciascun registro bollato. |
| **Parametri Magazzino** | Deposito attivo, listino, aliquote di servizio e le causali con cui il programma movimenta da solo. |
| **Codici Articoli** | Come sono fatti i codici a barre generati dal programma. |
| **Parametri Contabili** | I sottoconti e le causali con cui Facile scrive in contabilità. |
| **Modulistica** | Quale modulo di stampa e quale registro usare per ciascun documento. |
| **Bolli - Spese** | Scaglioni dei bolli su RI.BA. e tratte, spese addebitate, interessi di mora, Enasarco. |
| **Destinazioni** | Le destinazioni merce dell'azienda. |
| **Fidelity - Buoni Sconto** | Raccolta punti e buoni sconto. |
| **Fatture Elettroniche** | Il collegamento al servizio di trasmissione. |
| **Comunicazioni** | FTP, posta elettronica, posta certificata (PEC) e SMS. |
| **Domicilio - Titolare** | Domicilio fiscale, dati camerali e dati del titolare. |
| **Rivendita Tabacchi** | Parametri della rivendita di generi di monopolio. |
| **E-Commerce** | Collegamento al negozio online. |
| **Parametri Ristorazione** | Le stampanti delle comande. |
| **Parametri Hotel** | Parametri della gestione alberghiera. |
| **CRM** | Parametri del modulo CRM. |

!!! note "Non tutte le schede ci sono sempre"

    Le ultime tre dipendono da come è stata compilata la copia in uso:
    **Parametri Ristorazione** e **Parametri Hotel** compaiono nelle versioni che
    comprendono quei moduli, **CRM** solo dove il modulo CRM è attivo. Se non le
    vedi, la tua versione non li ha.

## Campi

### Testata

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Codice** | ● | Identificativo dell'azienda. Non è modificabile dopo l'inserimento. | numero |
| **Rag. Soc./ Cognome** | ● | Ragione sociale, oppure il cognome se l'azienda è una ditta individuale. | testo |
| **Rag. Soc./ Nome** | | Seconda riga della ragione sociale, oppure il nome. | testo |

### Scheda Generale

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Persona** | ● | Se l'azienda è una persona fisica o giuridica. | `FISICA`, `GIURIDICA` |
| **Cod.Nazione (ISO)** | ● | La sigla ISO della nazione. | 2 lettere |
| **Indirizzo**, **Città**, **Cap**, **Prov.** | ● | La sede. | testo |
| **Codice Fiscale** | ● | Il codice fiscale. | codice |
| **Part. IVA** | ● | La partita IVA. | 11 cifre |
| **Telefono** *(due campi)*, **Fax** | | I recapiti. | testo |
| **Attività** | | Il codice dell'attività esercitata. | codice |
| **Natura Giuridica** | | La forma giuridica dell'azienda. | codice |
| **Regime Fiscale** | ● | Il regime fiscale, nella codifica usata dalla fattura elettronica: `ORDINARIO`, `CONTRIBUENTI MINIMI`, `REGIME FORFETARIO`, `PRODUTTORI AGRICOLI; ATTIVITA' AGRICOLE CONNESSE`, `VENDITA SALI E TABACCHI`, `EDITORIA`, `AGENZIE DI VIAGGIO E TURISMO`, `AGRITURISMO`, `IVA PER CASSA`, `REGIME TRANSFRONTALIERO DI FRANCHIGIA IVA`, `REGIME FORFETARIO DEL TERZO SETTORE`, `ALTRO` e gli altri previsti dalla norma. Le voci riportano gli articoli del Testo Unico IVA, con il riferimento precedente fra parentesi. L'ultima, `REGIME FORFETARIO DEL TERZO SETTORE`, è accettata dal Sistema di Interscambio solo dall'11/01/2027: prima di quella data una fattura elettronica che la riporta non viene generata. | voce dell'elenco |
| **Anno** | ● | L'anno di gestione. | anno |
| **Regime Iva** | ● | Periodicità della liquidazione IVA. | `M - MENSILE`, `T - TRIMESTRALE` |
| **Limite Contanti** | | La soglia oltre la quale il programma segnala il pagamento in contanti. | importo |
| **Iva D.L.83/2012** | | Se l'azienda applica l'IVA per cassa. Attivandola il programma chiede la data di inizio. | `NO`, `SI` |
| **In Liquidazione** | | L'azienda è in liquidazione. | attivo/non attivo |

### Scheda Progressivi

La scheda è una griglia con una riga per registro — colonne **Codice**,
**Descrizione**, **PROGRESSIVI IVA** e **PROGRESSIVI PAGINE**, con i
sottotitoli **ACQ.**, **VEN.**, **COR.**, **SOS.**, **A. CEE**, **V. CEE** — e
sotto i progressivi degli altri bollati:

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Progressivi Libro Giornale** — **PAGINA**, **RIGO** | | A che pagina e a che riga è arrivata la stampa del libro giornale. | numeri |
| **Progressivi Sostanze Zuccherine** — **CARICO**, **SCARICO** | | I progressivi del registro delle sostanze zuccherine. | numeri |
| **Progressivi Registri Articoli Fiscali** | | I progressivi dei registri degli articoli fiscali. **Solo nella versione Fiscali.** | numeri |

### Scheda Date Bollati

Una data per ciascun registro: l'ultima stampata in forma definitiva. Serve al
programma per sapere da dove ripartire e per impedire di ristampare un periodo
già bollato.

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Libro Giornale** | | Ultima data stampata sul [libro giornale](../contabilita/stampe-contabili.md). | data |
| **Registro Acquisti** | | Ultima data sul [registro acquisti](../contabilita/registri-iva.md). | data |
| **Registro Fatture Emesse** | | Ultima data sul registro delle fatture emesse. | data |
| **Registro Corrispettivi** | | Ultima data sul registro dei corrispettivi. | data |
| **Registro Fatture In Sospensione** | | Ultima data sul registro delle fatture in sospensione. | data |
| **Registro Acquisti CEE**, **Registro fatture Emesse CEE** | | I due registri intracomunitari. | date |
| **Registro Sostanze Zuccherine** | | Ultima data sul registro delle sostanze zuccherine. | data |

### Scheda Parametri Magazzino

È la scheda che decide come Facile movimenta il magazzino da solo. La prima
parte sono i riferimenti fissi:

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Deposito Principale** | ● | Il [deposito](../magazzino/depositi.md) su cui il programma lavora quando non ne viene indicato un altro. | codice |
| **Listino Principale** | ● | Il [listino](../listini-vendita/gestione-listini.md) di vendita predefinito. | codice |
| **Listino Trasfert** | | Il listino usato per i documenti in trasfert. | codice |
| **Codice Iva** | ● | L'aliquota IVA proposta sugli articoli nuovi. | codice |
| **IVA Sconto in Merce** | | L'aliquota da usare sugli sconti in merce. | codice |
| **IVA Esente Art.15** | | L'aliquota delle somme escluse ex art. 15. | codice |
| **IVA Somministr. Pubblico** | | L'aliquota della somministrazione al pubblico. | codice |
| **Unità di Misura** | | L'unità di misura proposta sugli articoli nuovi. | codice |
| **Deposito CE.DI.** | | Il deposito centrale, usato dal [riordino articoli](../ordini/riordino-articoli.md) e dalle procedure di gruppo. | codice |
| **Sezione Fatture Pro Forma** | | La [sezione](../contabilita/sezioni.md) delle pro forma. | codice |
| **Max Righe su Carico** | | Quante righe può avere al massimo un [carico merci](../magazzino/carico-merci.md). | numero |
| **Quotazione Attuale** | | La quotazione corrente, per chi lavora a quotazione. | importo |
| **% Incidenza Costi Fissi** | | La percentuale di costi fissi da caricare sul costo. | percentuale |
| **Articolo Oro Usato** | | **Solo Oreficerie.** L'articolo su cui il [carico di oro usato (vecchio)](../versioni/index.md) registra il movimento di magazzino. Accanto compare la sua descrizione. Senza questo articolo il carico non si salva. | codice articolo |

La seconda parte è il gruppo **C A U S A L I**: per ciascuna operazione
automatica si indica quale [causale di magazzino](../magazzino/causali-magazzino.md)
usare.

| Campo | Descrizione |
|---|---|
| **Vendite** | La causale con cui si scarica una vendita. La usano anche [casse e bilance](../casse-bilance/casse.md) nella fine giornata. |
| **Vendite Senza Documenti** | Vendite che non generano documento. |
| **Resi da Cliente** | Rientro della merce dal cliente. |
| **Acquisti**, **Acquisti Senza Documenti** | Carico da fornitore. |
| **Carico su Palmari**, **Cau. Trasp. Carico Palmari** | Carichi provenienti dai palmari. |
| **Inventario da Lettore** | La causale delle rettifiche di [inventario](../inventario/menu-inventario.md). |
| **Rifatturazione** | La rifatturazione. |
| **Carico da Produzione**, **Scarico da Produzione**, **Scarico Sfrido di Produzione**, **Impegno di Produzione**, **Avvio Produzione** | Le cinque causali della [produzione](../magazzino/produzione.md). |
| **Trasferimento Tra Depositi**, **Causale Trasporto**, **Cau. Trasp. Rimanenze** | I trasferimenti fra depositi e i documenti che li accompagnano. |
| **Riporto Esistenze Anno Prec.** | La causale del [riporto esistenze](../utility/manutenzione-archivi.md). |
| **Rimanenze Magazzino** | Le rimanenze. |
| **Resi Polymer** | Resi nel circuito Polymer. |

Infine le scelte di comportamento:

| Campo | Descrizione | Valori ammessi |
|---|---|---|
| **Sconti Carico** | Se il carico gestisce gli sconti. | `NO`, `SI` |
| **Prezzi Ivati** | Se i prezzi degli articoli si intendono IVA inclusa. Vale per tutto l'archivio: gli articoli nuovi prendono questa impostazione, e se ci sono già articoli il cambio chiede conferma. | `NO`, `SI` |
| **Scontrino Parlante Auto.** | Se lo scontrino parlante viene proposto da solo. | `NO`, `SI` |
| **Conferma Dati** | Se il programma chiede conferma prima di salvare. | `NO`, `SI` |
| **Controlla Scad.** | Se, indicando il cliente in una vendita, il programma mostra le [partite scadute non incassate](../vendite/vendita-al-banco.md#le-partite-scadute): `NO` mai; `BANCO` solo nella vendita al banco e al POS (è quello che prima si chiamava `SI`: chi aveva `SI` trova `BANCO`, e non cambia nulla); `BANCO+DOC.` anche quando si sceglie il cliente in un [documento di vendita](../vendite/documento-di-vendita.md#quando-si-indica-il-cliente) nuovo, dove la finestra è di sola consultazione. | `NO`, `BANCO`, `BANCO+DOC.` |
| **Preval. Ricerca Codice** | Se l'elenco [Cerca articoli](cerca-articoli.md) si apre in ordine di codice (`SI`) o di descrizione (`NO`), e da quale articolo parte **Archivi ▸ Articoli ▸ Modifica**. | `NO`, `SI` |

### Scheda Codici Articoli

Governa i codici a barre che Facile genera per gli articoli nuovi.

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Formato Codice** | ● | Come costruire il codice. | `NESSUN CODICE`, `EAN`, `SERIALE DA ARTICOLI`, `SERIALE DA CONTATORE` |
| **Prefisso Nazione** | | Nel formato EAN, il prefisso di nazione (`80` per l'Italia). | cifre |
| **Codice Produttore** | | Nel formato EAN, il codice assegnato all'azienda. | cifre |
| **Prefisso**, **Cifre**, **Suffisso** | | Nel formato seriale da contatore: cosa mettere prima, quante cifre e cosa mettere dopo. | testo, numero |
| **Cod. Iniziale**, **Cod. Finale** | | L'intervallo entro cui il contatore si muove. | numeri |

### Scheda Parametri Contabili

I sottoconti su cui Facile registra da solo, e le causali con cui lo fa.

| Campo | Descrizione |
|---|---|
| **Conto Ricavi Vendite** | Il conto dei ricavi. |
| **Conto Acconti Clienti** | Gli [acconti](../vendite/acconti.md) ricevuti. |
| **Conto Abbuoni Attivi**, **Conto Abbuoni Passivi** | Gli abbuoni. |
| **Codice Aggancio Mastro Clienti**, **Codice Aggancio Mastro Fornitori**, **Codice Aggancio Ditta** | Come clienti, fornitori e ditta si agganciano al [piano dei conti](../contabilita/conti.md). |

Il gruppo **C A U S A L I C O N T A B I L I** indica quale
[causale](../contabilita/causali-contabili.md) usare per ciascuna
registrazione automatica: **Fatturazione**, **Ric. Fiscali**, **Iva Fatture
Cassa**, **Autofatture**, **Contabilizzazione Effetti**, **Iva Fatture Banca**,
**Pagamenti per Cassa**, **Pagamenti per Banca**, **Invio Titoli**, **Incassi
per Cassa**, **Incassi per Banca**, **Titoli Insoluti**, **Rettifiche
Fornitori**, **Rettifiche Clienti**, **Titoli non Accettati**, **Titoli
Rinnovati**, **Registraz. Crediti**, **Note Credito Clienti**, **Vendite Senza
Doc.**, **Acquisti**, **Movimenti Cassa del Giorno**, **Registrazione
Corrispettivi**, **Ric. Fiscali Corrispettivo Non Pagato**, **Incassi Ricevute
Fiscali**, **Fatturazione Ricevute Fiscali CNP**, **Contabilizzazione Anomalie
Carichi**.

E le scelte di comportamento:

| Campo | Descrizione | Valori ammessi |
|---|---|---|
| **Riporto su Schede Descriz. Conti** | Se riportare la descrizione del conto sulle schede. | `NO`, `SI` |
| **Ventilazione Corrispettivi** | Se i corrispettivi vanno ventilati. | `NO`, `SI` |
| **Più Esercizi in Linea** | Se tenere più esercizi aperti insieme. | `NO`, `SI` |
| **Contabilizzazione Immediata Docum.** | Se il documento va in contabilità appena emesso, senza passare dalla [contabilizzazione](../vendite/contabilizzazione-documenti.md). | `NO`, `SI` |
| **Nota Split Payment** | Il testo da riportare sui documenti in split payment. | testo |

### Scheda Modulistica

Per ogni tipo di documento, il **modulo di stampa** e il **Registro** di
numerazione: **Fatture**, **Fatture Accompagnatorie**, **Documenti di
Trasporto**, **Bolle Accompagnamento**, **Preventivi**, **Ricevute Fiscali**,
**Autofatture**, **Buoni Consegna**, **Fatture Proforma**. Più i moduli senza
registro: **Battenti**, **RI.BA.**, **Comodato Banchi**, **Solleciti di
Pagamento**, **Etichette**, **Tracciabilità (L/C)**, **Preconti**, **Resi da
Clienti**.

Il riquadro *Fatture Elettroniche - Pubblica Amministrazione / Privati*
contiene:

| Campo | Descrizione |
|---|---|
| **Registro Fatture PA**, **Causale Contabile Fatture PA** | Registro e causale delle fatture verso la pubblica amministrazione. |
| **Registro Note Credito PA**, **Causale Contabile Note Credito PA** | Gli stessi per le note di credito. |
| **Cod. Abilitazione Invio** | Il codice che abilita la trasmissione. |
| **Cod. Destinatario** | Il codice destinatario dell'azienda. |

E infine **Suffisso Documenti**, che decide cosa aggiungere al numero del
documento — per esempio `/REGISTRO`.

### Scheda Bolli - Spese

La parte alta sono gli **S c a g l i o n i**: cinque fasce (`---------- 1
-----------` … `---------- 5 -----------`) con **Importo** e **Bolli** per le
**R I . B A .** e per le **T R A T T E**, e gli importi delle **SPESE DI
TRASPORTO**. Sotto:

| Campo | Descrizione |
|---|---|
| **Cod. Iva Esenz.Bolli RI.BA.**, **Cod. Iva Esenzi. Bolli Tratte** | Le aliquote di esenzione dei bolli. |
| **Spese RI.BA.**, **Spese Tratte**, **Spese Richiesta Versam.**, **Spese Fatturazione**, **Spese DDT**, **Spese Trasporto** | Le spese addebitate in fattura. |
| **Cod. IVA Spese** | L'aliquota delle spese. |
| **% Bolli Tratte**, **% Ricarico Spese**, **%Magg. Carico/Rifat.** | Le percentuali. |
| **Bollo Prest. > € 77,47**, **Autoriz. Bollo Virtuale** | Il bollo sulle prestazioni e l'autorizzazione al bollo virtuale. |
| **% Interessi di Mora** | Il tasso usato dalla [stampa degli interessi di mora](../scadenze/stampe-scadenze.md). |
| **Codice Banca Ditta**, **Codice SIA Banca** | La [banca](../contabilita/banche-ditta.md) di presentazione e il suo codice SIA, usati dal [file di flusso RI.BA.](../scadenze/effetti-e-riba.md) |
| **Massimale Enasarco**, **% Enasarco**, **Totale Enasarco** | Il contributo Enasarco trattenuto sulle fatture, in due riquadri: l'anno in corso e quello precedente. Ogni riquadro ha fino a quattro massimali, ciascuno con la sua percentuale, e il totale maturato. |

!!! note "Come si ferma il contributo Enasarco"

    **Totale Enasarco** è il contributo maturato nell'anno: sale quando emetti
    una fattura, scende se la annulli. I **massimali sono importi di
    contributo**, non di provvigioni.

    La fattura che arriva al massimale trattiene **solo quello che manca**: con
    un massimale di 1.000 euro e 950 già maturati, su una fattura il cui
    contributo sarebbe 85 se ne trattengono 50. Da quella dopo, zero.

    Una fattura già emessa conserva il contributo di quando l'hai emessa,
    anche se poi il totale maturato cambia.

    **Nota di credito a massimale già raggiunto:** non storna nessun
    contributo. Se devi restituirne una parte, correggi a mano **Totale
    Enasarco**.

    Se cominci a usare Facile ad anno iniziato, scrivi qui il contributo già
    versato altrove: altrimenti il conto riparte da zero.

### Scheda Destinazioni

Una griglia con le destinazioni merce dell'azienda — colonne **Codice**,
**Ragione Sociale**, **Città** e **Indirizzo** — e quattro pulsanti: **Nuovo**,
**Modifica**, **Canc.** e **Stampa**. Nuovo e Modifica aprono la maschera
[Destinazioni diverse](destinazioni-diverse.md).

### Scheda Fidelity - Buoni Sconto

![La scheda Fidelity - Buoni Sconto della maschera Modifica Ditte](../../assets/img/anagrafiche/ditte-fidelity.png)

Due riquadri. **FIDELITY**:

| Campo | Descrizione |
|---|---|
| **Soglia Erogazione Bollino** | Ogni quanto spende il cliente si eroga un bollino. |
| **Valore Bollino** | Quanto vale un bollino. |
| **Minimo Bollini per Premio** | Quanti bollini servono per un premio. |
| **Moltiplicatore Num. Bollini Erogati** — **DOM**, **LUN**, **MAR**, **MER**, **GIO**, **VEN**, **SAB** | Un moltiplicatore per giorno della settimana: è il modo di fare la giornata a punti doppi. |
| **Bollini Giorno Compleanno** | Cosa fare il giorno del compleanno del cliente. | `MOLTIPLICA`, `SOMMA` |

**BUONI SCONTO**:

| Campo | Descrizione |
|---|---|
| **Abilita Emissione Buoni Sconto** | Fa uscire il buono in cassa a fine scontrino. Con la casella spenta non esce nessun buono. Quanto vale, da quale spesa, per quanto tempo e con quali scritte non si imposta qui: sta in un [file di configurazione](../vendite/buoni-sconto.md) per ogni ditta. Con la casella attiva e senza il file, il buono non esce. |
| **Formato Stampa** | Il modulo del buono, un numero da 0 a 3: **0** buono largo 45 colonne, **1** largo 32 colonne, **2** largo 35 colonne, ottimizzato per le stampanti 3I, **3** personalizzato da file (solo le righe scritte nel file, il codice a barre e le righe in coda). Il campo non accetta numeri oltre il 3. |
| **Codice Organizzazione**, **Codice Punto Vendita** | I codici del circuito. |
| **Num Buoni Emessi** | Il contatore dei buoni. |
| **Abilita Circolarità** | Rende i buoni spendibili in tutti i punti vendita del circuito. |

!!! warning "Campi tolti nella versione 2026 B10"

    Non ci sono più **Soglia Erogazione Buono**, **Inizio Validità (Giorni)**,
    **Durata (Giorni)**, i valori per listino e i moltiplicatori per giorno:
    ora si scrivono nel [file dei buoni sconto](../vendite/buoni-sconto.md). I
    valori già presenti non sono stati travasati nel file.

### Scheda Fatture Elettroniche

Il collegamento al servizio di trasmissione, nel riquadro *F T P D I G I T H U B*:

| Campo | Descrizione |
|---|---|
| **Indirizzo Server**, **Porta**, **Password** | Il collegamento. |
| **Usa FTP Passive Mode**, **Abilita Log FTP**, **Usa TLS** | Le opzioni di connessione. |

### Scheda Comunicazioni

Quattro riquadri, uno per canale.

**F T P** — **Server FTP**, **User**, **Password**, e le opzioni **Usa FTP
Passive Mode**, **Abilita Log FTP**, **Usa Server FTP**. È il server usato
dalle [ricezioni e dagli invii](../ordini/scambio-ordini.md).

**E M A I L** — **Server SMTP**, **Porta**, **User**, **Password**, **Email
Notifica**, **Email Reply**, **Email Report**, e le opzioni **Abilita Log
SMTP**, **Abilita Connessione SSL**, **Abilita Connessione TLS**, **Notifica al
mittente**. È la casella da cui partono le email ordinarie.

**P E C** — **Server PEC**, **Porta**, **Utente**, **Password**, e le opzioni
**Abilita Connessione SSL** e **Abilita Connessione TLS**. È la casella di posta
certificata da cui partono gli estratti conto e i solleciti con **Invia PEC**
([Calcolo e Invio Estratti Conto](../scadenze/controllo-crediti.md)). Il
mittente è l'indirizzo scritto nel campo **PEC** della scheda **Generale**, e
deve essere lo stesso della casella: i gestori rifiutano i messaggi con un
mittente diverso. Con la PEC Aruba i dati sono **Server PEC**
`smtps.pec.aruba.it`, **Porta** `465`, **Abilita Connessione SSL** attivo, e
come **Utente** l'indirizzo PEC completo.

**S M S** — **Provider SMS** (`SMS HOSTING (www.smshosting.it)`, `R&D
COMMUNICATION (www.rdcom.it)`, `Leader Mobile (www.leadermobile.it)`,
`OpenAPI (www.openapi.it)`), **EMail Provider**, **EMail Sender**,
**Password** e **Gateway** (`INTERNAZIONALE`, `MEDIA QUALITA'`, `ALTA
QUALITA'`, `ALTA QUALITA' + NOTIFICA`).

I campi cambiano nome secondo il provider scelto:

| Provider | Campi |
|---|---|
| SMS Hosting | **EMail Provider**, **EMail Mittente** |
| R&D Communication | **Utente**, **Mittente**, **Password**, **Gateway** |
| Leader Mobile | **Utente**, **Mittente**, **Password** |
| OpenAPI | **Token**, **Mittente** |

Con OpenAPI, nel campo **Token** si incolla il token creato nel proprio
account OpenAPI, abilitato al servizio SMS. Password e gateway non servono.

Le password delle caselle si salvano cifrate e non si rileggono: a video
compaiono solo gli asterischi, e si riscrivono soltanto per cambiarle. La
**Password** del riquadro **P E C** accetta fino a 31 caratteri.

!!! note "Se la PEC ha la verifica in due passaggi"

    Quando sulla casella PEC è attiva la verifica in due passaggi (per esempio
    l'accesso alla webmail con il QR code), la password normale della casella
    non vale per i programmi: va generata dal pannello del gestore una
    **password per i programmi di posta** e scritta qui. Con Aruba questa
    password scade periodicamente; quando scade l'invio non riesce e va
    rigenerata.

### Scheda Domicilio - Titolare

| Riquadro | Campi |
|---|---|
| **D o m i c i l i o F i s c a l e** | **Indirizzo**, **Città**, **Cap**, **Prov.**, **Naz.**, **Tribunale**, **CCIAA**, **Capitale Sociale**, **Provincia U.R.I.**, **Numero REA**, **Non Iscritta REA** |
| **T i t o l a r e / L e g a l e R a p p r e s e n t a n t e** e il suo domicilio | I dati della persona fisica che rappresenta l'azienda |

Più due campi che riguardano le ritenute: **Causale Pag. Rit. Acconto e Tipo** e
**Tipo Cassa Prev.**, quest'ultimo con l'elenco completo delle casse
previdenziali previste dalla fattura elettronica — ENASARCO, ENPACL, ENPAM,
ENPAF, ENPAV, ENPAIA, INPGI, ONAOSI, CASAGIT, EPPI, EPAP, le casse di avvocati,
commercialisti, geometri, ingegneri e architetti, notai, ragionieri — oppure
`NESSUNA`.

### Scheda Rivendita Tabacchi

| Campo | Descrizione |
|---|---|
| **Cognome Titolare**, **Nome Titolare** | Il titolare della rivendita. |
| **Deposito Fiscale** | Il deposito fiscale di riferimento. |
| **Comune Rivendita** | Il comune della rivendita. |
| **Codice Cliente** | Il codice con cui il deposito conosce la rivendita. |
| **Numero Rivendita** | Il numero della rivendita. |
| **Fido Ordine Tabacchi** | Il limite di spesa per gli [ordini tabacchi](../ordini/ordini-tabacchi.md). |

### Scheda E-Commerce

| Campo | Descrizione |
|---|---|
| **Server**, **User**, **Password**, **SSH port**, **Token** | Il collegamento al negozio online. |
| **Path documenti** | La cartella in cui scambiare i documenti. |
| **Cod. Deposito**, **Cod. Listino** | Quale deposito e quale listino pubblicare. |
| **Cat. Eco. Clienti** | La [categoria economica](categorie-economiche.md) da attribuire ai clienti del sito. |
| **Registro Ordini** | Il registro su cui numerare gli ordini che arrivano dal sito. |
| **Max Dimensione Immagini** | Il limite di dimensione delle immagini caricate. |
| **Applica sconti listino** | Se applicare gli sconti del listino. |
| **Esporta Cat. Merc.**, **Esporta Reparti**, **Esporta Settori**, **Esporta Marchi**, **Esporta Stagioni** | Quali classificazioni pubblicare sul sito. |

### Scheda Parametri Ristorazione

Le stampanti delle comande: **Comanda Cassa**, **Comanda Bar**, **Comanda
Cucina**, **Comanda Pizzeria**, **Comanda Pasticceria** e cinque **Comanda
Opzionale-1** … **-5**, più **Modulo Preconto** e **% Maggioraz. Servizio**.

!!! warning "La scheda CRM non esiste"

    Nel programma **non c'è nessuna scheda CRM** nella maschera delle ditte:
    era stata preparata e poi disattivata, e quello che resta nel sorgente è
    escluso dalla compilazione. Se la si cercava, non si trova perché non c'è.

!!! info "La scheda Parametri Hotel"

    Compare **solo nella versione alberghiera**. Raccoglie i valori
    predefiniti della struttura e i moduli di stampa che le servono.

    **La struttura**

    | Campo | Descrizione |
    |---|---|
    | **Tipologia Struttura**, **Codice Struttura** | Come la struttura è classificata e con che codice è registrata. |
    | **Stelle** | La classificazione alberghiera. |
    | **Settore Base** | `VILLAGGIO`, `HOTEL`, `CAMEGGIO` o `TUTTI`. |

    **I valori proposti**

    | Campo | Descrizione |
    |---|---|
    | **Cod. IVA Clienti**, **Cod. IVA Agenzie** | Le due [aliquote](../contabilita/aliquote-iva.md) di partenza. |
    | **Trattamento** | Il trattamento proposto — pensione completa, mezza pensione e così via. |
    | **Listino** | Il listino di partenza. |
    | **Stagionalità** | La stagionalità di riferimento. |
    | **Banca** | La [banca](../contabilita/banche.md) proposta. |

    **Modulistica** — i modelli di stampa di **Voucher**, **Estratto Conto**,
    **Mod. ISTAT** e **Schedine P.S.**, ciascuno con il suo numero di modello,
    più le due caselle **Stampa Modulo Schedine** e **Stampa Dati Schedine**.

    **ISTAT e pubblica sicurezza**

    | Campo | Descrizione |
    |---|---|
    | **Istat Telematico** | Il modulo per l'invio telematico. |
    | **Ultimo ISTAT Stampato** | Il segno dell'ultima emissione. |
    | **Agenzia da Isolare nel Frazionamento Pax** | L'agenzia da tenere fuori dal frazionamento. |
    | **Numerazione Unica Registro P.S.** | Un solo progressivo per il registro di pubblica sicurezza. |
    | **Disabilita Automatismi Schedine P.S.** | Toglie la compilazione automatica delle schedine. |
    | **Emissione modello ISTAT senza Raggruppamento** | Stampa il modello riga per riga. |

    **Comportamento del conto**

    | Campo | Descrizione |
    |---|---|
    | **Emissione Automatica Addebiti** | Gli addebiti nascono da soli. |
    | **Disabiita Prelievo Automatico Addebiti** | Toglie il prelievo automatico. L'etichetta è scritta così nel programma. |
    | **Prelievo importo da Prenotazioni per Ric. Fiscali** | Prende l'importo dalla prenotazione. |
    | **Ragguppa Addebiti per Reparto su Conto** | Raggruppa gli addebiti per reparto. Anche qui l'etichetta è scritta così. |
    | **Nascondi Arrivi con Checkout sul Tableau** | Toglie dal tableau gli arrivi già partiti. |
    | **Imposta di Soggiorno — Dal … Al** | Il periodo in cui l'imposta si applica. |

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - Salva** | ++f2++ | Registra le impostazioni. |
| **F3 - Prec.** | ++f3++ | Passa alla ditta precedente, sempre sul suo ultimo anno. |
| **F4 - Succ.** | ++f4++ | Passa alla ditta successiva, sempre sul suo ultimo anno. |
| **F5 - Cerca** | ++f5++ | Apre l'elenco delle ditte, con **Codice**, **Descrizione** e **Anno**. È l'unico modo di aprire le impostazioni di un anno precedente. |
| **F6 - Elimina** | ++f6++ | Cancella la ditta, previa conferma. È riservato all'assistenza: di norma è spento, e lo è sempre sulla ditta in cui si sta lavorando. |
| **Ricarica** | | Rilegge la ditta dall'archivio, abbandonando le modifiche non salvate. |
| **F7 - Impo. Prot.** | ++f7++ | Apre le **Impostazioni Protette**. Compare **solo agli amministratori** e chiede una password. |
| **Consultazione** | ++f11++ | Apre la consultazione. |
| **Calcolatrice** | ++f12++ | Apre la calcolatrice. |

### Impostazioni Protette

Dietro **F7** c'è una finestra a sé, *Impostazioni Protette*, che si apre solo
dopo la password e dopo un avviso esplicito. Contiene i parametri più delicati:

| Campo | Descrizione |
|---|---|
| **Tabella 1**, **Tabella 2**, **Tabella 3** | **A cosa servono le tre tabelle di classificazione libere**: si sceglie qui che cosa rappresentano — `COLORI`, `SETTORI`, `FAMIGLIE`, `CALIBRI`, `BANCONI`, `CATEGORIE FISCALI`, `AUTORI`, `CASE EDITRICI`, `TIPI DI TESSUTO`, `TIPI CONTENITORE`, `TIPI INVOLUCRO`, `MATERIALE`, `ORIGINE MERCI`, `UM. MISURA ALTERNATIVA`, `PERIODO` e altre. È da qui che prendono il nome che si legge nei menu e nelle [analisi](../analisi-dati/venduto-per.md). |
| **Codice Agente** | L'agente della postazione. |
| **Livello Import.** | Il livello di importazione: se non è valido, le [ricezioni](../trasferimenti/ricezione-dati.md) si fermano. |
| **N. Postazione** | L'identificativo della postazione, richiesto dall'[esportazione movimenti](../trasferimenti/esportazioni-specifiche.md). |
| **Pref. Tessere** | Il prefisso delle tessere fedeltà. |
| **Numero Ecr** | Il numero del registratore di cassa. |
| **Clienti Dal / Al**, **Fornitori Dal / Al**, **Articoli / Al** | Gli intervalli di codice riservati a questa postazione: è così che più installazioni non si sovrappongono. |
| **Reparto Cassa**, **Cod. Taglie Col.**, **Codici Bilancia** | Codifiche degli apparecchi collegati. |
| **Key SmartCard**, **Pin**, **Utilizzo SmartC.** | La smart card. |
| **Ultima Fattura su Cassa**, **Ultima Scontrino Emesso** | Gli ultimi numeri emessi. |
| **Categoria Premi** | La categoria dei premi fidelity. |
| **Usa Gestione Farmaceutica** | Accende la gestione dei medicinali: il codice Minsan e la tracciabilità sugli [articoli](anagrafica-articoli.md), i codici ministeriali su [clienti](anagrafica-clienti.md), [fornitori](anagrafica-fornitori.md) e [destinazioni](destinazioni-diverse.md), il sito NSIS sui [depositi](../magazzino/depositi.md), il tipo di movimento sulle [causali di magazzino](../magazzino/causali-magazzino.md) e il menu **Vendite ▸ Gestione Farmaceutica**. Spenta, quei campi e quel menu non compaiono da nessuna parte. |

## Come si fa

### Passare a un'altra azienda

1. Apri **Menu ▸ Archivi ▸ Ditte ▸ Cambio Ditta**.
2. Scegli l'azienda dall'elenco.
3. Il programma chiude gli archivi, apre quelli della ditta scelta e ne scrive
   il nome nella barra del titolo. Se gli archivi vanno aggiornati alla
   versione corrente, lo chiede prima di procedere.

### Correggere un'impostazione della ditta

1. Apri **Menu ▸ Archivi ▸ Ditte ▸ Modifica**.
2. Scegli la scheda che contiene l'impostazione.
3. Correggila e premi **F2 - Salva**.

### Decidere cosa rappresentano le tre tabelle libere

1. Entra come amministratore.
2. Apri la ditta e premi **F7 - Impo. Prot.**, poi inserisci la password.
3. In **Tabella 1**, **Tabella 2** e **Tabella 3** scegli cosa devono
   rappresentare.
4. Da quel momento i menu e le analisi useranno quei nomi.

Va deciso **prima** di popolare gli archivi: cambiare idea dopo significa avere
articoli classificati secondo un significato che non c'è più.

### Attivare la gestione farmaceutica

1. Entra come amministratore e apri **Menu ▸ Archivi ▸ Ditte ▸ Modifica**.
2. Premi **F7 - Impo. Prot.**, inserisci la password e conferma l'avviso.
3. Spunta **Usa Gestione Farmaceutica**.
4. Premi **F2 - Salva** e rispondi **Sì** a *Sei Sicuro di voler continuare?*.
5. Premi **Esci**, poi chiudi la maschera delle ditte.
6. Da quel momento le maschere di articoli, clienti, fornitori, destinazioni,
   depositi e causali di magazzino mostrano i campi della gestione farmaceutica, e nel
   menu compare **Vendite ▸ Gestione Farmaceutica**. Una maschera che era già
   aperta li mostra dopo averla chiusa e riaperta.

### Attivare l'IVA per cassa

1. Nella scheda **Generale**, metti **Iva D.L.83/2012** su `SI`.
2. Il programma chiede la data di inizio: l'opzione decorre dal 1° gennaio
   dell'anno in cui si esercita, o dalla data di inizio attività.
3. Salvando, ricorda che l'opzione vincola per almeno un triennio.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nell'archivio ci sono già degli articoli. Cambiando «Prezzi Ivati» i prezzi già registrati (articoli, listini e movimenti) non vengono convertiti, e l'archivio avrebbe prezzi in due modalità diverse. Confermi la modifica?* | Hai cambiato **Prezzi Ivati** e nell'archivio ci sono già articoli: i loro prezzi restano nella modalità di prima. La risposta preimpostata è **No**. Lo stesso avviso c'è in Facile Next. | Rispondi **No** per lasciare il valore di prima. Per cambiare modalità a un archivio già avviato chiedi all'assistenza: articoli, listini e movimenti vanno convertiti insieme. |
| *Una sola ditta e' presente in archivio!* | Si è chiesto il cambio ditta ma l'azienda gestita è una sola. | Non c'è nulla da fare: si sta già lavorando sull'unica azienda. |
| *Regime Fiscale RF21 impostato su Ditta: il Sistema di Interscambio lo accetta solo dall'11/01/2027.<br><br>Prima di quella data la fattura verrebbe scartata.<br>Impossibile continuare.* | Generando o inviando una fattura elettronica prima dell'11/01/2027: il **Regime Fiscale** della ditta è `REGIME FORFETARIO DEL TERZO SETTORE`, che il Sistema di Interscambio non accetta ancora. Lo stesso messaggio, con *Fornitore* o *Cliente* al posto di *Ditta*, compare per le autofatture quando il regime è quello del fornitore o del cliente. | Fino al 10/01/2027 lascia il regime che la ditta (o il fornitore, o il cliente) usava prima; dall'11/01/2027 la fattura parte senza altri interventi. |
| *Cambio ditta non permesso!* | Il cambio ditta è stato bloccato per questa installazione. | Se serve, chiedi all'assistenza di abilitarlo. |
| *Durante l'importazione da c-tree il cambio ditta non è disponibile.<br><br>Per passare a un'altra ditta chiudi il programma e riaprilo.* | Facile è stato avviato per importare gli archivi da c-tree: in quella sessione si lavora su una ditta sola. | Chiudi Facile e riaprilo, scegliendo l'altra ditta all'avvio. |
| *Attenzione!<br>La variazione di queste impostazioni può provocare il blocco del funzionamento del programma.<br>Eseguire l'operazione solo dopo aver contattato l'assistenza al numero 0941/563653.* | Si stanno aprendo le **Impostazioni Protette**. | Chiama prima l'assistenza, come dice il messaggio. |
| *Sei Sicuro di voler continuare?* | Conferma richiesta da **F2 - Salva** nelle **Impostazioni Protette**. La risposta preimpostata è **No**. | Rispondi **Sì** per registrare. La finestra resta aperta: chiudila con **Esci**. |
| *Il numero delle cifre non può essere pari a 0!* | Nel formato seriale da contatore manca il numero di cifre. | Compila **Cifre**. |
| *La lunghezza del prefisso + le cifre + la lunghezza del suffisso non può superare … caratteri!* | Nel formato seriale da contatore il codice che ne risulterebbe è più lungo del codice articolo. | Accorcia **Prefisso** o **Suffisso**, o riduci **Cifre**. |
| *Il codice finale non può avere valore pari a 0!* | Manca il codice finale del contatore. | Compila **Cod. Finale**. |
| *Il codice finale non può avere valore inferiore o pari al valore iniziale!* | L'intervallo del contatore è a rovescio. | Metti **Cod. Finale** maggiore di **Cod. Iniziale**. |
| *Indicare la data di inizio di applicazione del regime Iva per Cassa. …* | È stata attivata l'IVA per cassa senza indicare la decorrenza. | Indica la data. |
| *Attenzione !<br>La data può essere differente dal 1° Gennaio solo in caso di inizio attività in corso d' anno.* | La decorrenza indicata non è il 1° gennaio. | Conferma solo se l'attività è iniziata in corso d'anno. |
| *Attenzione !<br>Si ricorda che l' opzione è vincolante per almeno un triennio, salvo che venga superata in corso d' anno la soglia di fatturato di 2 milioni di euro.* | Si sta disattivando o attivando l'IVA per cassa. | Conferma solo se sei sicuro. |
| *Se il mittente è un numero di telefono, deve iniziare con il prefisso internazionale (es. +39 Italia)* | Il mittente SMS è un numero senza prefisso. | Aggiungi `+39`. |
| *La lunghezza massima del mittente è di 16 caratteri* / *…di 11 caratteri* | Il mittente SMS è troppo lungo: 16 se numerico, 11 se alfanumerico. | Accorcialo. |
| *Controllare Totali RIBA!* / *Controllare Totali TRATTE!* / *Controllare Totali SPESE!* | Gli scaglioni dei bolli non quadrano. | Rivedi gli importi nella scheda **Bolli - Spese**. |
| *Il codice dell' articolo non è valido o disponibile.* | Nel campo **Articolo Oro Usato** (solo Oreficerie) c'è un codice che non corrisponde a nessun articolo. Il campo si svuota. | Scrivi il codice di un articolo esistente. |
| *Per completare la configurazione accedi alla Ditta appena creata !* | La ditta nuova è stata creata. | Fai **Cambio Ditta** sulla nuova azienda e completa le tabelle di base. |

## Note

!!! warning "Queste impostazioni cambiano il comportamento del programma per tutti"

    Un deposito attivo, un'aliquota IVA predefinita o una causale di servizio
    sbagliati si ripercuotono su documenti, movimenti, importazioni e stampe, e
    su tutti gli utenti. Modificale con la stessa cautela con cui si tocca un
    archivio, e con una copia di sicurezza fatta.

!!! danger "Le Impostazioni Protette vanno toccate con l'assistenza"

    Il programma lo dice apertamente prima di aprirle: *«La variazione di queste
    impostazioni può provocare il blocco del funzionamento del programma»*.
    Contengono gli intervalli di codice riservati alla postazione e il
    significato delle tabelle libere: cambiarli su un archivio già popolato
    genera collisioni di codici difficili da districare.

!!! note "F7 esiste solo per gli amministratori"

    Il comando compare nella barra soltanto per un utente amministratore:
    o quello che si chiama `ADMIN`, o uno con il permesso di amministratore
    spuntato in [Archivi ▸ Utenti](utenti.md). Con un altro utente non è
    disabilitato: **non c'è proprio**. Se un collega dice di vederlo e tu
    no, è questo il motivo.

!!! note "Il cambio ditta chiude e riapre gli archivi"

    Chiudi prima ogni maschera aperta e assicurati che nessuna registrazione sia
    a metà.

!!! note "Le tre tabelle libere prendono nome da qui"

    Quando il manuale parla di *Tabella 1*, *Tabella 2* e *Tabella 3* — nei menu
    delle [tabelle di classificazione](../magazzino/tabelle-di-classificazione.md),
    nei filtri degli articoli, nelle [analisi](../analisi-dati/venduto-per.md) —
    il nome vero è quello scelto nelle Impostazioni Protette.

!!! warning "La password delle Impostazioni Protette è dell'assistenza"

    Premendo **F7 - Impo. Prot.** si apre una finestra intitolata *Service
    Password*. Non è la password dell'utente e non è la password della
    ditta: è **la chiave dell'assistenza R.S.A.**, che non si imposta e non
    si cambia dal programma.

    Sbagliandola compare *Password non Valida!* e la finestra si chiude
    senza un secondo tentativo. Indovinata, prima di entrare il programma
    ricorda che **cambiare quelle impostazioni può bloccare il
    funzionamento del programma** e invita a chiamare l'assistenza.

    Quel comando compare del resto solo a chi ha i **privilegi di
    amministratore**: due sbarramenti in fila.

    **Inserire una ditta nuova invece non chiede nessuna password**: basta
    avere la voce di menu abilitata. La password sul salvataggio esiste
    solo in una versione particolare del programma.

!!! info "Che cosa propone di copiare una ditta appena creata"

    La ditta nasce **vuota**: senza piano dei conti, senza causali, senza
    aliquote. La prima volta che ci si entra, il programma se ne accorge e
    apre da sé la finestra della **copia degli archivi**.

    In alto si sceglie da quale **ditta esistente** copiare; sotto ci sono
    le caselle di quello che si vuole portare: piano dei conti, causali
    contabili e di magazzino, aliquote IVA, tipi di pagamento, tabelle di
    base, categorie economiche e merceologiche, unità di misura, reparti,
    stagioni, marchi, e anche archivi più pesanti come articoli, clienti e
    fornitori.

    Si spunta quello che serve e si conferma: gli archivi scelti vengono
    **copiati** nella ditta nuova, quelli non spuntati restano vuoti. Alla
    fine compare *La procedura di impostazione della Ditta è stata conclusa
    regolarmente!*.

    **Sugli archivi PostgreSQL** le caselle sono spente: dalla ditta
    esistente si copiano solo le **impostazioni**, non gli archivi. Le
    tabelle della ditta nuova si creano al primo ingresso, prima che la
    finestra si apra: può volerci qualche decina di secondi.

    I dati propri della ditta nuova **non vengono toccati**: anagrafe, CAP,
    provincia, PEC, partita IVA, capitale sociale e REA, regime fiscale,
    legale rappresentante, domicilio fiscale, codice destinatario, codici
    della rivendita e della struttura ricettiva, progressivi. Restano da
    compilare anche le **caselle email e PEC**, gli **SMS**, l'**FTP**, il
    **negozio online** e la password del servizio di **fatturazione
    elettronica**: vanno impostati per ogni ditta.

    Per non copiare niente premi **Esci**, oppure ++esc++: la ditta resta
    com'è stata inserita ed è subito utilizzabile.

    La finestra si presenta **una volta sola**: è legata al fatto che la
    ditta sia appena nata. Dopo, per portare altri archivi, bisogna
    chiamare l'assistenza.

!!! note "I moduli di stampa si scrivono a numero"

    Nella scheda *Modulistica* non c'è nessun elenco da cui scegliere: ogni
    tipo di documento ha una casella in cui si scrive **il numero del
    modulo**.

    Quel numero corrisponde a un file di stampa installato insieme al
    programma: cambiarlo significa far uscire il documento con un altro
    impaginato. Scrivendo un numero a cui non corrisponde nessun modulo, la
    stampa non esce.

    I moduli disponibili dipendono dall'installazione: l'elenco lo dà
    l'assistenza, che è anche chi ne prepara di nuovi.

## Vedi anche

- [Utenti](utenti.md)
- [Depositi](../magazzino/depositi.md)
- [Causali di magazzino](../magazzino/causali-magazzino.md)
- [Causali contabili](../contabilita/causali-contabili.md)
- [Aliquote IVA](../contabilita/aliquote-iva.md)
- [Tabelle di classificazione](../magazzino/tabelle-di-classificazione.md)
- [Impostazioni della postazione](../utility/impostazioni-postazione.md)
