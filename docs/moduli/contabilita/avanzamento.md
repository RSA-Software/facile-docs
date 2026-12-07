---
title: Avanzamento lavori (Milestone / SAL)
description: La finestra con cui si registra un avanzamento di un contratto di commessa e gli si collegano le fatture emesse al cliente.
modulo: Archivi
maschera_id: IDD_TCN_AVANZAMENTI
---

# Avanzamento lavori

Registra **un avanzamento di un contratto della commessa** — una milestone o
uno stato avanzamento lavori — e gli collega le **fatture emesse al cliente**
che lo fatturano. Si apre dalla scheda *Milestone/SAL* della commessa.

!!! info "In sintesi"

    - **Percorso:** Menu ▸ Archivi ▸ Commesse di Contabilità Analitica ▸ scheda **Milestone/SAL** ▸ **Nuovo** *(oppure* **Modifica***)*
    - **Scorciatoia:** ++f2++ salva, ++esc++ esce
    - **Permessi richiesti:** quelli della [commessa](commesse.md) da cui si apre; non ha un profilo suo

---

## A cosa serve

È il lato ricavi della commessa, speculare ai [SAL del
subappaltatore](sal-subappaltatore.md): lì si annota quanto ti fattura chi
lavora per te, qui quanto fatturi tu al committente.

Ogni avanzamento appartiene a **un contratto**, quello scelto nella tendina in
cima alla scheda. Gli importi non si digitano: si ricavano dalle fatture
collegate, e da lì alimentano la **% Fatturato** della commessa.

## Prerequisiti

Prima di usare questa maschera occorre:

- avere almeno un [contratto](contratto.md) registrato sulla commessa, perché
  l'avanzamento appartiene a un contratto e la tendina va scelta prima;
- per collegare le fatture, averle **emesse e registrate in prima nota**
  sul cliente della commessa.

## La maschera

![Avanzamento lavori](../../assets/img/contabilita/avanzamento.png)

Una finestra sola. In alto i dati dell'avanzamento — numero, percentuale,
descrizione, ritenuta e i totali; al centro le **fatture collegate**, in basso
quelle che hanno **una parte ancora da assegnare**, e fra i due elenchi i
comandi per spostare una fattura dall'uno all'altro.

Il titolo e il nome del primo campo cambiano con il tipo del contratto:
*Milestone* per un contratto a milestone, *SAL* per un contratto a stati
avanzamento.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Codice** | | **Sola lettura.** Lo assegna il programma. | Numero |
| **Milestone** / **SAL** | ● | Come chiami questo avanzamento. L'etichetta è *Milestone* o *SAL* secondo il tipo del contratto. | Fino a 15 caratteri |
| **Percentuale** | | Quanta parte del contratto rappresenta questo avanzamento. **Compare solo sui contratti a milestone**; su quelli a SAL non c'è. | Numero con decimali |
| **Descrizione** | | Che cosa comprende l'avanzamento. È un campo **su più righe**. | Fino a 512 caratteri |
| **% Ritenuta** | | La percentuale di ritenuta a garanzia da trattenere. È l'**unico** dei campi importo che si digita. | Numero con decimali |
| **Importo Ritenuta** | | **Sola lettura**, in evidenza. È l'importo fatturato per la percentuale di ritenuta. | Calcolato |
| **Imp. Fatturato** | | **Sola lettura**. La somma degli imponibili assegnati a questo avanzamento dalle fatture collegate: di ogni fattura conta la parte che gli hai attribuito, non l'intero documento. | Calcolato |
| **IVA** | | **Sola lettura**. L'IVA che corrisponde alle parti assegnate. | Calcolato |
| **Totale Fatt.** | | **Sola lettura**, in evidenza. Imponibile più IVA, meno la ritenuta. | Calcolato |
| **Movimenti collegati (fatture emesse)** | | Le fatture attribuite a questo avanzamento: **N. Doc.**, **Data**, **Cliente**, **Imponibile**, **IVA**, **Totale**. Gli importi sono **la parte della fattura assegnata a questo avanzamento**. | Elenco |
| **Fatture con una parte ancora da assegnare** | | Le fatture emesse della commessa che non sono ancora state assegnate per intero e che non sono già collegate a questo avanzamento. Imponibile, IVA e Totale sono quelli del documento; la colonna **Da assegnare** dice quanto imponibile resta libero. | Elenco |

La colonna **Obbl.** segna con ● i campi che il programma richiede per
salvare: qui è **solo il numero**.

Nei due elenchi, una riga il cui **Totale** è negativo — una nota di credito —
viene scritta in **rosso**.

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **F2 - Salva** | ++f2++ | Registra l'avanzamento. Se lo stai creando, la finestra **resta aperta** e passa in modifica, così puoi collegare subito le fatture. |
| **Esci** | ++esc++ | Chiude la finestra. I collegamenti già fatti restano: non dipendono dal salvataggio. |
| **Collega** | doppio clic sulla riga dell'elenco in basso | Apre la finestra **Importo da assegnare** e, alla conferma, attribuisce a questo avanzamento la parte indicata della fattura selezionata. Gli importi si ricalcolano. |
| **Scollega** | doppio clic sulla riga dell'elenco in alto | Chiede *Confermi la Cancellazione...*; con **Sì** toglie il collegamento: la parte che era assegnata torna libera, la fattura ricompare nell'elenco in basso e gli importi si ricalcolano. |
| **PDF** | | Apre il primo PDF allegato alla registrazione selezionata, ciascuno per il proprio elenco. |
| Guida | ++f1++ | Apre questa pagina. |
| Consultazione | ++f11++ | Apre la finestra **Consultazione**. |
| Calcolatrice | ++f12++ | Apre la calcolatrice. |

## Come si fa

### Registrare un avanzamento e fatturarlo

1. Apri la commessa e vai sulla scheda **Milestone/SAL**.
2. In cima alla scheda scegli il **Contratto**: l'elenco sotto mostra solo i
   suoi avanzamenti, e il nuovo apparterrà a quello.
3. Premi **Nuovo**.
4. Scrivi il numero dell'avanzamento e, su un contratto a milestone, la
   **Percentuale**. Compila la **Descrizione** e la **% Ritenuta** se prevista.
5. Premi **F2 - Salva**. La finestra **non si chiude**: cambia titolo e
   accende i due elenchi.
6. Nell'elenco **Fatture con una parte ancora da assegnare** seleziona la
   fattura emessa e premi **Collega**, oppure falle doppio clic.
7. Nella finestra **Importo da assegnare** controlla l'**Importo** e premi **F2 - OK**. La fattura sale nell'elenco di sopra con
   l'importo assegnato e i quattro importi in alto si aggiornano.
8. Premi **F2 - Salva**: la finestra si chiude e la riga è aggiornata
   nell'elenco della scheda.

### Dividere una fattura fra più milestone o SAL

Serve quando una sola fattura copre due o più avanzamenti, per esempio due
milestone raggiunte insieme.

![Importo da assegnare](../../assets/img/contabilita/avanzamento-importo.png)

1. Apri il primo avanzamento con **Modifica** e, nell'elenco in basso, fai
   doppio clic sulla fattura.
2. Nella finestra **Importo da assegnare** leggi **Imponibile fattura** e
   **Da assegnare**, e in **Importo** lascia l'importo proposto
   oppure scrivi la parte di imponibile che spetta a questo avanzamento. Su
   una milestone il programma propone quanto le resta da fatturare rispetto
   al suo importo previsto; se la fattura è più piccola, o su un SAL, propone
   tutta la parte libera.
3. Premi **F2 - OK**, poi **Esci**.
4. Apri il secondo avanzamento: la stessa fattura è ancora nell'elenco in
   basso, con in **Da assegnare** la parte rimasta.
5. Collegala anche qui. Lasciando l'importo proposto assegni tutto quello
   che resta: imponibile e IVA delle due parti danno esattamente quelli
   della fattura, e la fattura esce dall'elenco in basso.

### Correggere un collegamento sbagliato

1. Apri l'avanzamento con **Modifica**.
2. Seleziona la fattura nell'elenco **Movimenti collegati** e premi
   **Scollega**, oppure falle doppio clic.
3. Alla domanda *Confermi la Cancellazione...* rispondi **Sì**.
4. La fattura torna disponibile e gli importi si riducono di conseguenza.

Anche per **cambiare l'importo assegnato** si fa così: si scollega la fattura
e la si ricollega con l'importo giusto.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare l'importo da assegnare.* | Nella finestra **Importo da assegnare** hai premuto **F2 - OK** con l'importo a zero. | Scrivi la parte di imponibile da attribuire all'avanzamento, oppure esci con **Esci**. |
| *L'importo supera quanto previsto per questa milestone. Collegare lo stesso?* | Con l'importo indicato il fatturato della milestone supera il suo importo previsto, cioè l'importo del contratto per la **Percentuale** della milestone. È una domanda, non un blocco. | **Sì** per collegare lo stesso; **No** per tornare all'avanzamento senza collegare. |
| *L'importo supera la parte della fattura ancora da assegnare.* | Nella finestra **Importo da assegnare** l'importo è più alto di quanto resta libero della fattura (**Da assegnare**). Il controllo viene prima della domanda sul previsto della milestone. Può comparire anche dopo la conferma, se nel frattempo un altro operatore ha assegnato una parte della stessa fattura. | Correggi l'**Importo** senza superare la parte libera e premi di nuovo **F2 - OK**. Se compare dopo la conferma, collega di nuovo la fattura: la finestra propone la parte libera aggiornata. |
| *L'importo deve avere lo stesso segno dell'imponibile della fattura.* | Nella finestra **Importo da assegnare** hai scritto un importo positivo per una nota di credito, o negativo per una fattura. | Scrivi l'importo con il segno del documento: negativo per le note di credito. |
| *La fattura è già stata assegnata per intero ad altri SAL.* | Mentre avevi la finestra aperta, un altro operatore ha assegnato il resto della fattura; oppure la fattura è stata ridotta in prima nota sotto quanto già assegnato. | Esci e riapri l'avanzamento: l'elenco in basso si aggiorna. |
| *La fattura è già collegata a questo SAL.* | La stessa fattura è già fra i movimenti collegati di questo avanzamento. | Per cambiarne l'importo, scollegala e ricollegala. |
| *Confermi la Cancellazione...* | Hai premuto **Scollega**, o hai fatto doppio clic su una fattura dell'elenco **Movimenti collegati**. È una domanda, non un errore. | **Sì** per togliere il collegamento; **No** per lasciarlo com'è. |
| *Nessun PDF allegato a questa registrazione.* | Hai premuto **PDF** su una fattura che in prima nota non ha allegati in formato PDF. | Nessun rimedio dalla maschera: l'allegato va aggiunto alla registrazione di prima nota. |

## Note

!!! warning "Collega e Scollega agiscono subito"

    I due comandi **non aspettano il salvataggio**: il collegamento viene
    registrato nel momento in cui lo fai, ed **Esci** non lo annulla. Per
    tornare indietro devi usare **Scollega**.

!!! note "Gli importi si costruiscono, non si scrivono"

    Di tutti i campi importo se ne digita **uno solo**, la **% Ritenuta**.
    Gli altri tre vengono dalle fatture collegate, per la parte assegnata a
    questo avanzamento:

    - **Imp. Fatturato** è la somma degli imponibili assegnati;
    - **Importo Ritenuta** è l'imponibile per la percentuale di ritenuta;
    - **Totale Fatt.** è imponibile più IVA, meno la ritenuta.

    Un avanzamento senza fatture collegate vale zero, anche se il lavoro è
    stato consegnato.

!!! note "Prima si salva, poi si collega"

    Finché l'avanzamento non è registrato, i due elenchi sono spenti e al
    posto dell'intestazione si legge *Salva il SAL/Milestone per collegare i
    movimenti di prima nota*. Dopo **F2 - Salva** la finestra resta aperta e
    gli elenchi si accendono: non serve chiuderla e riaprirla.

!!! note "Senza numero il salvataggio non avviene, e non lo dice"

    Premendo **F2 - Salva** con il numero vuoto, il programma emette un
    **segnale acustico** e riporta il cursore su quel campo: non compare
    nessun messaggio. Lo stesso accade premendo **Collega**, **Scollega** o
    **PDF** senza aver selezionato una riga.

!!! note "Una fattura può stare su più avanzamenti, ma una volta sola su ciascuno"

    La stessa fattura si può dividere fra più milestone o SAL, ciascuno con la
    sua parte di imponibile; la somma delle parti non può superare
    l'imponibile del documento. L'IVA segue l'imponibile in proporzione, e
    l'ultima parte prende il resto, così il totale torna al centesimo. Le
    fatture collegate prima della versione 2026 B12 restano assegnate per
    intero al loro avanzamento.

## Vedi anche

- [Commesse di Contabilità Analitica](commesse.md)
- [Contratto](contratto.md)
- [SAL Subappaltatore](sal-subappaltatore.md)
