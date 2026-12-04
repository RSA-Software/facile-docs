---
title: Provvigioni per sconto
description: Le tabelle provvigioni di Facile, che decidono la provvigione dell'agente e del capo area in base allo sconto praticato sulla riga.
modulo: Archivi ▸ Magazzino
maschera_id: IDD_TBM_PROVV_SCONTI
---

# Provvigioni per sconto

Da questa maschera si definiscono le **tabelle provvigioni**: per ogni fascia
di sconto dicono quale provvigione spetta all'agente e quale al capo area.
Più sconto fa l'agente, meno provvigione prende.

!!! info "In sintesi"

    - **Percorso:** Menu ▸ Archivi ▸ Magazzino ▸ Provvigioni per sconto ▸ Inserimento *(oppure* Modifica*)*
    - **Scorciatoia:** nessuna; la maschera si apre dal menu
    - **Permessi richiesti:** nessun profilo predefinito; **Inserimento** e **Modifica** si abilitano separatamente per ogni utente da [Archivi ▸ Utenti](../anagrafiche/utenti.md)

---

## A cosa serve

La tabella si assegna all'articolo, nel campo **Tabella provvigioni**. Vale per
gli agenti che in anagrafica hanno **Calcolo Provvigione Da** impostato su
**TABELLA PROVVIGIONI**: su ogni riga dei loro documenti Facile guarda lo
sconto praticato e prende dalla tabella dell'articolo la percentuale
dell'agente e quella del capo area.

Esempio, la tabella *PROVVIGIONE 10%*:

| % Sconto fino a | % Agente | % Capo area |
|---:|---:|---:|
| 3 | 10 | 3 |
| 4 | 9 | 2,50 |
| 5 | 8 | 2 |
| 6 | 7 | 1,50 |
| 7 | 6 | 1 |
| 8 | 5 | 0,50 |
| 9 | 4 | 0,50 |
| 10 | 3 | 0,25 |

- una riga senza sconto, o con sconto fino al 3%, dà 10% all'agente e 3% al capo area;
- una riga con sconto 6% dà 7% e 1,50%;
- una riga con sconto 12% supera l'ultima fascia: nessuna provvigione.

Lo sconto che conta è quello **effettivo** della riga: quanto manca all'importo
della riga rispetto al prezzo pieno. Comprende quindi gli sconti in cascata,
lo **sconto merce**, lo **sconto a valore** e lo **sconto di testata** del
documento. Due sconti del 5%, uno di riga e uno di testata, fanno 9,75%.

## Prerequisiti

*Nessuno* per creare le tabelle. Perché entrino nel calcolo servono l'articolo
con la tabella assegnata e l'agente con **TABELLA PROVVIGIONI**.

## La maschera

![Maschera Provvigioni per sconto](../../assets/img/magazzino/provvigioni-per-sconto.png)

È una maschera a finestra unica: la **barra dei comandi**, il codice, la
descrizione e le dieci fasce, su due colonne di cinque.

### L'elenco delle tabelle provvigioni

Premendo **F5 - Cerca** si apre la finestra **Cerca Tabelle Provvigioni**,
con le colonne **Codice** e **Descrizione**. La stessa finestra si apre
dall'anagrafica articoli, premendo ++f10++ (o la barra spaziatrice, o con
il doppio clic) sul campo **Tabella provvigioni**.

Dalla barra dei comandi: **F2 - OK** sceglie la tabella selezionata (vale anche
il doppio clic), **F3 - Nuova** apre la maschera per aggiungerne una, **F4 -
Modifica** apre la tabella selezionata per correggerla. In alto, **Codice** e
**Descrizione** servono a cercare come nelle altre tabelle.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| Codice | ● | Identificativo della tabella. In modifica non è modificabile. | Numero |
| Descrizione | ● | Nome della tabella, come compare nell'elenco e nell'anagrafica articoli. | Fino a 40 caratteri |
| % Sconto fino a | | Limite superiore della fascia di sconto. | Percentuale, in ordine crescente |
| % Agente | | Provvigione dell'agente per gli sconti della fascia. | Percentuale |
| % Capo area | | Provvigione del capo area per gli sconti della fascia. | Percentuale |

Le fasce si scrivono dall'alto in basso con sconti crescenti; quelle che non
servono restano a zero in fondo. Oltre l'ultima fascia la provvigione è zero,
per l'agente e per il capo area.

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - Salva** | ++f2++ | Registra la tabella. In inserimento la maschera si svuota per la successiva. |
| **F3 - Prec.** | ++f3++ | Passa alla tabella precedente. |
| **F4 - Succ.** | ++f4++ | Passa alla tabella successiva. |
| **F5 - Cerca** | ++f5++ | Apre l'elenco delle tabelle provvigioni. |
| **F6 - Elimina** | ++f6++ | Cancella la tabella, previa conferma. |
| **Ricarica** | | Rilegge la tabella dall'archivio, abbandonando le modifiche non salvate. |

## Come si fa

### Creare una tabella provvigioni

1. Apri **Menu ▸ Archivi ▸ Magazzino ▸ Provvigioni per sconto ▸ Inserimento**.
2. Digita la **Descrizione**.
3. Per ogni fascia scrivi **% Sconto fino a**, **% Agente** e **% Capo area**, partendo dallo sconto più basso.
4. Premi **F2 - Salva**: la tabella è registrata e la maschera si svuota per la successiva.

### Ritrovare e modificare una tabella provvigioni

1. Apri **Menu ▸ Archivi ▸ Magazzino ▸ Provvigioni per sconto ▸ Modifica**: la maschera mostra la prima tabella in ordine di descrizione.
2. Premi **F5 - Cerca** e scegli la tabella, oppure scorri con **F3 - Prec.** e **F4 - Succ.**.
3. Correggi le fasce e premi **F2 - Salva**.

Una tabella modificata vale per i documenti non ancora stampati. Sui documenti
già emessi le percentuali restano quelle che c'erano all'emissione; cambiano
solo se si cambia lo sconto della riga.

### Assegnare la tabella a un articolo

1. Apri l'[anagrafica dell'articolo](../anagrafiche/anagrafica-articoli.md) e vai alla scheda *Contatori*.
2. Sul campo **Tabella provvigioni** premi ++f10++ e scegli la tabella.
3. Premi **F2 - Salva**.

### Far usare le tabelle a un agente

1. Apri l'[anagrafica dell'agente](../anagrafiche/anagrafica-agenti.md).
2. In **Calcolo Provvigione Da** scegli **TABELLA PROVVIGIONI**.
3. Compaiono i campi **% Senza tabella** e **% Capo area senza tabella**: compilali con le provvigioni per gli articoli che non hanno una tabella.
4. Premi **F2 - Salva**.

Da quel momento, nelle righe dei suoi documenti le percentuali di provvigione
non si scrivono a mano: le calcola Facile mentre scrivi sconti, quantità e
prezzo, e le conferma quando il documento viene stampato.

### Cambiare l'agente di un documento

Se in un documento sostituisci un agente con **TABELLA PROVVIGIONI** con uno
che calcola la provvigione in un altro modo, le percentuali prese dalla
tabella non restano sulle righe: al ricalcolo del documento (per esempio da
**Totali**) e comunque quando lo stampi, Facile le azzera e applica la regola
del nuovo agente, per esempio quella del listino. Anche la provvigione
registrata per il vecchio agente viene tolta: resta solo quella dell'agente
del documento.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Descrizione obbligatoria.* | La **Descrizione** è vuota. | Scrivi la descrizione e salva di nuovo. |
| *Gli sconti devono essere in ordine crescente.* | Una fascia ha uno sconto uguale o più basso di quella sopra. | Riordina le fasce dallo sconto più basso al più alto; il cursore è sulla fascia da correggere. |
| *Non lasciare righe vuote fra una fascia e l'altra.* | Fra due fasce compilate c'è una riga tutta a zero. | Sposta le fasce in modo che le righe vuote restino solo in fondo. |
| *Confermi la Cancellazione...* | Conferma richiesta da **F6 - Elimina**. | Rispondi **Sì** per eliminare la tabella. |
| *La tabella è usata da uno o più articoli e non può essere eliminata.* | Almeno un articolo ha questa tabella nel campo **Tabella provvigioni**. | Togli o cambia la tabella agli articoli che la usano, poi riprova. |
| *La tabella provvigioni indicata non esiste.* | Salvando un articolo, il codice scritto in **Tabella provvigioni** non corrisponde a nessuna tabella. | Scegli la tabella dall'elenco con ++f10++. |
| *Il record è stato modificato da un altro nodo della rete.* | Un altro utente ha salvato la stessa tabella mentre la modificavi. | Premi **Ricarica**, verifica cosa è cambiato e rifai le tue modifiche. |

## Note

!!! warning "Attenzione"

    Una riga a zero perché lo sconto supera l'ultima fascia è corretta: la
    stampa *Controllo provvigioni anomale* la mostra comunque, e serve anche a
    trovare gli articoli a cui manca la tabella. L'*Attribuzione automatica
    provvigioni mancanti* non dà mai a queste righe la provvigione del
    listino; se trova righe a zero il cui articolo oggi ha una tabella, chiede
    se attribuirle. Da quella domanda restano fuori le righe di omaggio, le
    sostituzioni e le righe vendute sotto il prezzo minimo dell'agente, che
    non prendono provvigione. L'*Attribuzione provvigioni per cliente* lascia fuori i
    documenti di questi agenti: la provvigione la decide sempre la tabella.

## Vedi anche

- [Anagrafica articoli](../anagrafiche/anagrafica-articoli.md)
- [Categorie Merceologiche](categorie-merceologiche.md)
