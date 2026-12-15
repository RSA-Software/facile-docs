---
title: Analisi delle vendite
description: Le analisi interattive — vendite di un periodo, confronto fra depositi, analisi multidimensionale in Excel e analisi degli scontrini.
modulo: Analisi Dati
maschera_id: IDD_VEN_VENDITE_DAL
---

# Analisi delle vendite

Le quattro analisi che non producono un elenco ma **un quadro da guardare**: il
venduto di un periodo con i filtri a portata di mano, il confronto fra depositi
e fra periodi, i movimenti di vendita portati in Excel per girarli come si vuole
con la tabella pivot, e l'analisi degli scontrini.

!!! info "In sintesi"

    - **Percorso:**
        - Menu ▸ Analisi Dati ▸ Analisi Vendite Periodo
        - Menu ▸ Analisi Dati ▸ Analisi Vendite Multideposito
        - Menu ▸ Analisi Dati ▸ Analisi Multidimensionale
        - Menu ▸ Analisi Dati ▸ Analisi Scontrini
    - **Scorciatoia:** ++f2++ avvia; ++esc++ esce
    - **Permessi richiesti:** nessun profilo predefinito; le singole voci di menu si abilitano per ogni utente da [Archivi ▸ Utenti](../anagrafiche/utenti.md)

!!! note "Solo nella versione Evolution"

    Il menu **Analisi Dati** compare soltanto in Facile Evolution.

---

## A cosa serve

| Voce di menu | A cosa serve |
|---|---|
| **Analisi Vendite Periodo** | Il venduto di un periodo, con la scelta rapida del periodo stesso e tutti i filtri di classificazione. |
| **Analisi Vendite Multideposito** | Lo stesso, con il **raffronto**: stesso periodo dell'anno prima, stesso numero di giorni, mese precedente. È l'analisi da usare per capire se si sta andando meglio o peggio. |
| **Analisi Multidimensionale** | Esporta i movimenti di vendita in un file Excel, una riga per movimento, e lo apre: righe, colonne e totali si scelgono poi con la tabella pivot di Excel. |
| **Analisi Scontrini** | Il venduto al banco visto dal lato degli [scontrini](../vendite/scontrini.md), con il dettaglio per operatore. |

## Prerequisiti

Prima di analizzare occorre avere i
[documenti](../vendite/documento-di-vendita.md) e gli
[scontrini](../vendite/scontrini.md) del periodo, e la classificazione compilata
sugli [articoli](../anagrafiche/anagrafica-articoli.md).

Per l'analisi multidimensionale sull'anno corrente e su quello precedente
conviene aver aggiornato lo **storico dei movimenti** (vedi
[Manutenzione degli archivi](../utility/manutenzione-archivi.md)): con
l'archivio c-tree, se non si limita all'anno corrente, l'esportazione legge da
lì. Per aprire il file serve Excel, o un programma che legga i file `.xlsx`.

## La maschera

![Analisi vendite periodo](../../assets/img/analisi-dati/analisi-vendite.png)

**Analisi Vendite Periodo** e **Analisi Vendite Multideposito** sono finestre di
selezione con il periodo, un elenco di periodi predefiniti e la solita griglia
di filtri. **Analisi Multidimensionale** non ha una finestra propria: fa una
domanda sul periodo, chiede dove salvare il file e alla fine apre Excel.

## Campi

### Analisi Vendite Periodo

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Data Iniziale**, **Data Finale** | ● | Il periodo. | date |
| *(elenco dei periodi)* | | Compila da sé le due date. | `--- Seleziona Periodo ---`, `OGGI`, `IERI`, `ULTIMA SETTIMANA`, `ULTIMI 7 GIORNI`, `ULTIMO MESE`, `ULTIMI 30 GIORNI`, `DA INIZIO ANNO` |
| **Deposito** | | Restringe a un [deposito](../magazzino/depositi.md). | codice |
| **Articolo**, **Cod. Iva**, **Reparto**, **Cat. Merceol.**, **Fornitore**, **Stagione**, **Marchio**, **Gruppo Mix**, **Gruppo**, **Sottogruppo**, **Settore**, **Colore**, **Tabella 1**, **Tabella 2**, **Tabella 3** | | I filtri di classificazione. | codici |

### Analisi Vendite Multideposito

Gli stessi campi, con al posto dei periodi predefiniti l'elenco dei **raffronti**:

| Valore | Confronta il periodo scelto con |
|---|---|
| `RAFFRONTO STESSO PERIODO ANNO PRECEDENTE` | Lo stesso periodo dell'anno prima. |
| `RAFFRONTO STESSO NUMERO GIORNI PRECEDENTI` | I giorni immediatamente precedenti, in pari numero. |
| `OGGI - RAFFRONTO CON IERI` | Ieri. |
| `ULTIMA SETTIMANA - RAFFRONTO SETTIMANA PRECEDENTE` | La settimana prima. |
| `ULTIMO MESE - RAFFRONTO MESE PRECEDENTE` | Il mese prima. |

Ha inoltre i filtri **Taglie** e **Sezione**.

### Analisi Scontrini

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Dal**, **Al** | ● | Il periodo. | date |
| **Deposito** | | Restringe a un deposito. | codice |
| **Operatore** | | Restringe a un [operatore](../altre-tabelle/operatori.md). | codice |

## Pulsanti e comandi

### Analisi Vendite Periodo, Multideposito e Scontrini

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - OK** | ++f2++ | Avvia l'analisi. |
| **Esci** | ++esc++ | Chiude senza fare nulla. |
| Elenco valori | ++f10++ o ++space++ | Sui campi con il codice, apre l'elenco. |

### Analisi Multidimensionale

Non ha comandi propri. Dopo la domanda sul periodo si sceglie cartella e nome
del file nella solita finestra **Salva con nome** di Windows — Facile propone la
cartella `out` e il nome *Analisi Multidimensionale* — e alla fine il file si
apre in Excel. Filtri, ordinamenti, totali, grafici e stampa si fanno da Excel.

## Come si fa

### Vedere com'è andata la settimana

1. Apri **Menu ▸ Analisi Dati ▸ Analisi Vendite Periodo**.
2. Nell'elenco dei periodi scegli `ULTIMA SETTIMANA`: le due date si compilano
   da sole.
3. Premi **F2 - OK**.

### Capire se si sta andando meglio dell'anno scorso

1. Apri **Analisi Vendite Multideposito**.
2. Indica il periodo.
3. Scegli `RAFFRONTO STESSO PERIODO ANNO PRECEDENTE`.
4. Premi **F2 - OK**: le due colonne affiancate dicono la differenza.

### Analizzare le vendite in Excel

1. Apri **Analisi Multidimensionale**.
2. Alla domanda *Vuoi eseguire l' analisi solo sull' anno corrente ?* rispondi
   **Sì** per restare sull'anno in corso — è molto più rapido — oppure **No**
   per prendere anche l'anno precedente, sapendo che ci vorrà più tempo.
3. Scegli la cartella e il nome del file e premi **Salva**.
4. Aspetta: la finestra **Attendere...** dice prima che sta contando i
   movimenti, poi li legge con la barra di avanzamento — **Annulla** ferma
   tutto senza creare il file — e infine scrive il file. Alla fine Excel si
   apre sul foglio **Vendite**, con una riga per movimento e i filtri sulle
   intestazioni.
5. In Excel scegli **Inserisci ▸ Tabella pivot** e conferma la tabella
   **Vendite** proposta.
6. Trascina in **Righe** e in **Colonne** i campi che ti interessano — il
   reparto, il mese — e in **Valori** l'**Importo**: la tabella si ricalcola a
   ogni spostamento.

### Guardare la cassa dal lato degli scontrini

1. Apri **Analisi Scontrini**.
2. Indica **Dal** e **Al**, e l'**Operatore** se vuoi il dettaglio di una
   persona.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Hai selezionato l'intero archivio!<br>L'operazione potrebbe durare parecchi minuti.<br>Vuoi Continuare?* | Nessun filtro è stato indicato. | **Sì** procede. Conviene restringere il periodo o mettere almeno un filtro. |
| *Vuoi eseguire l' analisi solo sull' anno corrente ?<br>L' interrogazione del Database potrebbe richiedere diversi minuti.* | Inizio dell'analisi multidimensionale. | **Sì** resta sull'anno corrente, **No** aggiunge l'anno precedente, **Annulla** ferma. |
| *Nessun movimento da esportare per il periodo scelto.* | Nel periodo non ci sono movimenti di vendita, o nessuno della tua sezione. | Controlla l'anno di lavoro, oppure rilancia e rispondi **No** per includere l'anno precedente. Il file non viene creato. |
| *I movimenti superano il numero massimo di righe di un foglio Excel (1.048.575).<br>Ripeti l'esportazione solo sull'anno corrente.* | Con l'anno precedente i movimenti non stanno in un foglio Excel. | Rilancia e rispondi **Sì**. Il file non viene creato. |
| *Memoria insufficiente per preparare il file Excel.<br>Ripeti l'esportazione solo sull'anno corrente.* | I movimenti sono troppi per la memoria del computer. | Rilancia e rispondi **Sì**. Il file non viene creato. |
| *Impossibile inizializzare il file excel!* | Il componente che scrive i file Excel non è partito. | Riprova; se si ripete, chiama l'assistenza. |
| *Il file … è stato salvato, ma non è stato possibile aprirlo.<br>Verifica che Excel sia installato.* | Il file è pronto, ma sul computer non c'è un programma che apra i file `.xlsx`. | Installa Excel o un programma compatibile, oppure apri il file da un altro computer. |
| *Impossibile creare il Book!* / *Impossibile creare il Foglio di Lavoro!* | L'esportazione in Excel non è riuscita. | Chiudi qualche programma e riprova. |
| *Impossibile salvare il file!<br>Chiudere il file se aperto* | Il file di destinazione è aperto in Excel. | Chiudilo e riprova. |

## Note

!!! note "La tabella pivot la fa Excel"

    Fino alla versione 2026 l'analisi multidimensionale apriva un cubo dentro
    Facile. Ora Facile prepara i dati e la tabella pivot la costruisci in
    Excel, che fa le stesse cose — trascinare, espandere, filtrare, totalizzare
    — e in più salva il lavoro nel file. Il foglio è già una **tabella di
    Excel** di nome **Vendite**: basta sceglierla quando si inserisce la pivot.

!!! warning "Senza filtri, l'analisi legge tutto"

    Su archivi grandi un'analisi senza filtri e senza limite di periodo può
    durare molti minuti. Facile avvisa quando succede, ma il tempo lo si
    risparmia restringendo prima.

!!! info "Le colonne del file"

    Sono fisse: una riga per movimento, con queste colonne.

    **Chi ha venduto e a chi**: Agente, Cliente, Destinazione, Operatore, Zona,
    Cat. Economica.

    **Che cosa**: Articolo, Gruppo Art., Sottogruppo, Reparto, Cat.
    Merceologica, Fornitore, Marchio, Stagione, Settore, Aliquota IVA.

    **Dove e come**: Deposito, Causale, Gruppo Mov.

    **Quando**: la **Data** del movimento e, già pronti per la pivot, **Anno**,
    **Trimestre** (da T1 a T4), **Mese** (da *01 - Gennaio* a *12 - Dicembre*,
    così si ordinano da soli), **Settimana** (numerata come sul calendario, da
    lunedì a domenica) e **Giorno della settimana** (da *1 - Lunedì* a *7 -
    Domenica*).

    Nelle versioni con taglie e colori si aggiungono **Taglia** e **Colore**;
    con la gestione dei lotti attiva, **Lotto**.

    Le **misure** sono quattro: **Quantità**, **Importo**, **Costo** e
    **Margine**, che è l'importo meno il costo, in euro. Il margine e il
    ricarico in percentuale non sono colonne, perché in una pivot le
    percentuali non si sommano: si aggiungono come *campo calcolato* della
    pivot, per esempio `=(Importo-Costo)/Importo` per il margine.

!!! info "Che cosa mostra «Analisi Scontrini»"

    **Totali per deposito e per giorno**, non il dettaglio riga per riga e non
    il riepilogo per operatore — l'operatore è solo un filtro.

    Per ogni deposito e ogni giornata la stampa dà:

    | Dato | Vuol dire |
    |---|---|
    | **Quantità** | I pezzi venduti. |
    | **Importo** | Il venduto in valore. |
    | **Numero scontrini** | Quanti scontrini sono stati battuti. |
    | **Pezzi per scontrino** | Quantità diviso numero di scontrini: lo *scontrino medio* in pezzi. |
    | **Importo per scontrino** | Il valore dello scontrino medio. |
    | **Importo per pezzo** | Il prezzo medio di quello che si vende. |

    Sono i tre indicatori con cui si legge una giornata di negozio: quanta
    gente è passata, quanto ha comprato ciascuno, a che prezzo medio.

    Due avvertenze sul conteggio dei **pezzi**: valgono solo i movimenti la cui
    [causale](../magazzino/causali-magazzino.md) conta come venduto, e **non
    vengono contati gli articoli esclusi dall'inventario** — quelli con
    **Escludi da Inventario** spuntato in anagrafica. Sull'**importo** invece
    entrano tutti. È il motivo per cui, dove si vendono servizi o voci senza
    giacenza, l'importo per pezzo può risultare più alto del previsto.

!!! note "Perché i filtri non sono gli stessi di «Venduto per…»"

    Sono due strumenti diversi e si vede dai filtri.

    **Venduto per…** è una **stampa**: si decide tutto prima — periodo,
    deposito, articolo, reparto, categoria, fornitore, marchio, stagione, le
    tre tabelle libere, gruppo, sottogruppo, sezione, tipo di vendita — si
    preme **F2 - OK** e si ottiene un foglio già raggruppato. Per cambiare
    taglio si torna indietro e si rilancia.

    **Analisi Multidimensionale** porta i movimenti in Excel: non ci sono
    filtri davanti, perché il resto si fa dopo, nella tabella pivot,
    trascinando i campi. Un filtro in meno qui non è una mancanza: è una
    scelta che si fa in Excel invece che prima.

    In pratica: se si sa già che cosa si vuole vedere, *Venduto per…* è più
    rapido; se si sta cercando, la tabella pivot è l'unica che permette di
    cambiare idea senza ricominciare.

## Vedi anche

- [Venduto per…](venduto-per.md)
- [Venduto incrociato](venduto-incrociato.md)
- [Grafici e report personalizzati](grafici-e-report.md)
- [Scontrini](../vendite/scontrini.md)
