---
title: Trasferire merce e partite fra depositi
description: "Come si configura Facile per spostare la merce fra due depositi della stessa ditta con un DDT, per esempio fra la sede e il mercato, e come la partita la segue tenendo numero ed etichetta."
modulo: Ortofrutta
maschera_id: nessuna dialog propria
---

# Trasferire merce e partite fra depositi

Questa pagina spiega come spostare la merce da un deposito all'altro della
stessa ditta con un **documento di trasporto**, e come le partite della
versione Ortofrutta seguono la merce. Il caso tipico è una ditta con la
**sede** e un banco al **mercato** sullo stesso archivio: la merce va e viene
fra i due, e ogni partita deve restare una sola, con il suo numero, la sua
etichetta e un solo conto al produttore.

!!! info "In sintesi"

    - **Percorso:** Menu ▸ Vendite ▸ Doc. di Trasporto ▸ Inserimento, dopo la configurazione descritta qui sotto
    - **Scorciatoia:** nessuna; è un modo di usare maschere che esistono già
    - **Permessi richiesti:** quelli delle maschere coinvolte: causali, clienti, utenti e documenti di trasporto

---

## A cosa serve

Senza questa configurazione un DDT fra due depositi sposta il magazzino ma non
la partita: la merce trasferita al mercato non risulta arrivata, la partita
resta «in giacenza» in sede e le vendite del mercato non compaiono nei suoi
riepiloghi. Con la configurazione:

- il DDT di trasferimento scarica la merce dal deposito di partenza e la
  carica in quello di arrivo, **con la stessa partita**;
- il trasferimento **non è una vendita**: non entra nel venduto della
  partita, nelle statistiche di vendita, nelle provvigioni, e non finisce in
  fattura;
- al mercato la partita si vende come in sede, con lo stesso numero;
- i riepiloghi mostrano la partita **intera** (tutti i depositi insieme)
  oppure **un deposito alla volta**;
- la partita si chiude quando è esaurita **in tutti i depositi**.

Il meccanismo di causali, destinazioni e controlli vale **in tutte le
versioni** di Facile: chiunque abbia più depositi può trasferire la merce con un
DDT così. Il seguito della partita sui due depositi (riepiloghi, chiusura,
rimanenze) è invece **solo della versione Ortofrutta**.

## Prerequisiti

- Due [depositi](../../magazzino/depositi.md): quello della sede, che di solito
  c'è già, e quello del mercato.
- Il permesso di inserire causali di magazzino, causali di trasporto, clienti e
  utenti.

## La maschera

Non c'è una maschera propria: il trasferimento si fa con il
[documento di trasporto](../../vendite/documento-di-vendita.md#emettere-un-documento-di-trasporto),
e la configurazione si fa una volta nelle tabelle elencate qui sotto.

## Campi

### La configurazione da spuntare

Si fa una volta sola. I nomi delle causali sono d'esempio: conta come sono
impostate.

1. ☐ **Il deposito del mercato.** Da
   [Menu ▸ Archivi ▸ Magazzino ▸ Depositi ▸ Inserimento](../../magazzino/depositi.md),
   per esempio `MERCATO`.
2. ☐ **La causale di carico «CARICO DA TRASFERIMENTO».** In
   [Causali Magazzino](../../magazzino/causali-magazzino.md): **Tipo
   Movimento** `CARICO`, **+** su **Esistenza** e nessun segno su
   venduto, reso o acquistato; **Causale** a zero; **Movimentazione
   Interna** spuntata. È la causale con cui la merce entra nel deposito di
   arrivo: il deposito lo decide la causale di scarico.
3. ☐ **La causale «TRASFERIMENTO SEDE - MERCATO».** **Tipo Movimento**
   `SCARICO`, **Relazione** `CLIENTE`, **--** su **Esistenza** e nessun
   segno su venduto, reso o acquistato; **Al Deposito** = il deposito del
   **mercato**; **Causale** = «CARICO DA TRASFERIMENTO»; **Movimentazione
   Interna** spuntata.
4. ☐ **La causale «TRASFERIMENTO MERCATO - SEDE».** Come la precedente, ma
   con **Al Deposito** = il deposito della **sede**. La causale collegata è
   la stessa, «CARICO DA TRASFERIMENTO».
5. ☐ **La causale di trasporto «TRASFERIMENTO TRA SEDI».** In
   [Causali Trasporto Merci](../../altre-tabelle/note-aspetto-trasporto.md),
   con **Escludi da Fatturazione Differita** spuntata.
6. ☐ **Un cliente con i dati della società stessa.** In
   [Anagrafica clienti](../../anagrafiche/anagrafica-clienti.md): la
   ragione sociale, la partita IVA e il codice fiscale della ditta, perché
   il DDT è intestato alla società, e **Escludi Stat. Fatturato -
   Vendite** spuntata.
7. ☐ **Due destinazioni di quel cliente**, nella scheda *Destinazioni
   Diverse*: «Mercato», con l'indirizzo del mercato e **Causale Magaz.
   DDT** = «TRASFERIMENTO SEDE - MERCATO»; «Sede», con l'indirizzo della
   sede e **Causale Magaz. DDT** = «TRASFERIMENTO MERCATO - SEDE». Vedi
   [Destinazioni diverse](../../anagrafiche/destinazioni-diverse.md).
8. ☐ **Un utente di Facile per il mercato.** In
   [Utenti](../../anagrafiche/utenti.md), con **Deposito** = il deposito
   del mercato e, se il mercato ha un suo registro, **Registro** = quel
   registro. Chi lavora al mercato entra con questo utente: le righe nuove
   dei suoi documenti nascono sul deposito del mercato.

!!! warning "Movimentazione Interna va spuntata su tutte e tre le causali di magazzino"

    È la casella che dice a Facile che il movimento è un **trasferimento** e
    non una vendita o un reso. Se manca:

    - la partita non riconosce il trasferimento: al mercato la merce **non
      risulta arrivata**, e le giacenze della partita per deposito sono
      sbagliate;
    - il controllo all'emissione del DDT non scatta, e il DDT di
      trasferimento può finire nella fattura differita;
    - senza la casella sulla causale di carico, l'arrivo della merce non si
      distingue da un reso del cliente.

    Salvando una causale con **Al Deposito** e **Causale** compilati,
    Facile avvisa se la casella manca su di lei o sulla causale collegata, e
    nel secondo caso propone di spuntarla: vedi
    [Causali magazzino](../../magazzino/causali-magazzino.md#controlli-e-messaggi).

## Pulsanti e comandi

Non applicabile: si usano i comandi del
[documento di vendita](../../vendite/documento-di-vendita.md#pulsanti-e-comandi).

## Come si fa

### Trasferire la merce dalla sede al mercato

1. Apri **Menu ▸ Vendite ▸ Doc. di Trasporto ▸ Inserimento**.
2. In **Intestatario** indica il cliente con i dati della società.
3. In **Destinatario** indica la destinazione «Mercato». **Cau. Magazzino**
   diventa da sola «TRASFERIMENTO SEDE - MERCATO».
4. Premi **F8 - Corpo** e scrivi le righe con la partita, come per una
   vendita. Il **Deposito** della riga è quello **da cui parte** la merce:
   Facile propone quello dell'utente, o quello della ditta se l'utente non ne
   ha uno; controllalo, perché lo decidi tu.
5. Scrivi sempre i **Colli** di ogni riga: la giacenza della partita in colli
   si sposta solo con quelli.
6. Apri il **Piede** e in **Caus. Trasporto** indica «TRASFERIMENTO TRA SEDI».
7. Premi **F7 - Stampa**. Il DDT diventa emesso: ogni riga scarica la merce
   dal deposito di partenza e la carica nel deposito del mercato, con la stessa
   partita.

Il ritorno dal mercato alla sede è identico, con la destinazione «Sede» e la
causale «TRASFERIMENTO MERCATO - SEDE». Anche le righe degli imballaggi che il
documento aggiunge da sé si trasferiscono allo stesso modo.

### Vendere al mercato la merce trasferita

1. Entra in Facile con l'utente del mercato.
2. Emetti il documento o la vendita al banco come sempre, indicando la
   partita.
3. Le righe nascono sul deposito del mercato, e la partita è accettata perché
   lì è arrivata con il trasferimento.

Una partita che nel deposito della riga non è stata né caricata né trasferita
la vendita al banco continua a segnalarla con *Articolo inesistente nella
partita non indicata !*: vedi
[Vendita al banco](../../vendite/vendita-al-banco.md#controlli-e-messaggi).

### Vedere la partita nei riepiloghi

- **[Scheda Riepilogo Partita](partite.md#scheda-riepilogo-partita):** la
  tendina **Deposito** in alto. Con `TUTTI` si vede la partita intera, sede e
  mercato insieme, e i trasferimenti non contano; scegliendo un deposito si
  vedono il venduto e la giacenza di quel deposito, con la colonna
  **Trasferiti**.
- **[Chiusura Vendita](chiusura-vendita.md):** conta le vendite di tutti i
  depositi e chiude la partita quando è esaurita nel totale.
- **[Schede Rimanenze](estratti-e-schede.md#schede-rimanenze):** per una
  partita trasferita scrive una rimanenza per ogni deposito che ha ancora
  merce.

### Perché il DDT di trasferimento non va in fattura

Il DDT è intestato alla società stessa, che non può fatturare a sé stessa. Lo
tengono fuori dalla fattura tre cose insieme:

- la causale di trasporto con **Escludi da Fatturazione Differita**: la
  [fatturazione differita](../../vendite/emissione-fatture-da-documenti.md)
  non raccoglie i DDT emessi con lei;
- il controllo all'emissione: un DDT con una causale di magazzino a
  **Movimentazione Interna** si emette **solo** con una causale di trasporto
  esclusa dalla fatturazione differita, quindi non si può dimenticarla;
- **Escludi Stat. Fatturato - Vendite** sul cliente, che lo tiene fuori dalle
  statistiche di fatturato.

## Controlli e messaggi

I messaggi che si incontrano nel trasferimento sono descritti nelle pagine
delle maschere che li mostrano:

- al salvataggio delle causali, nelle
  [Causali magazzino](../../magazzino/causali-magazzino.md#controlli-e-messaggi);
- sulle righe e all'emissione del DDT, nel
  [Documento di vendita](../../vendite/documento-di-vendita.md#quando-si-salva-si-stampa-o-si-invia);
- alla fine della chiusura, nella [Chiusura della vendita](chiusura-vendita.md#controlli-e-messaggi).

## Note

!!! note "Una partita che si chiude con i depositi che non tornano"

    La partita si chiude quando la giacenza **totale** è zero, anche se deposito
    per deposito non torna: per esempio il mercato ha venduto 5 colli più di
    quelli che gli sono arrivati e in sede ne restano 5. La vendita non si
    blocca, ma la Chiusura Vendita elenca queste partite alla fine: di solito
    manca un trasferimento, o una riga è stata scritta sul deposito sbagliato.

!!! note "Il conto lavorazione"

    Anche le causali del conto lavorazione sono di solito a **Movimentazione
    Interna**. Nella Scheda Riepilogo Partita con un deposito scelto i loro
    movimenti compaiono fra i **Trasferiti**; con `TUTTI` non cambiano niente.
    Anche i loro DDT, da questa versione, si emettono solo con una causale di
    trasporto esclusa dalla fatturazione differita.

!!! note "Le stampe"

    I trasferimenti non sono vendite: non compaiono nell'[Estratto Vendita](estratti-e-schede.md#estratto-vendita)
    e non maturano provvigione nella [Scheda Provvigioni Periodo](estratti-e-schede.md#scheda-provvigioni-periodo).
    Estratti vendite, Schede Rimanenze e Utile da conferimento si possono
    stampare per un deposito solo con il campo **Deposito**.

## Vedi anche

- [Partite](partite.md)
- [Chiusura della vendita](chiusura-vendita.md)
- [Causali magazzino](../../magazzino/causali-magazzino.md)
- [Destinazioni diverse](../../anagrafiche/destinazioni-diverse.md)
- [Utenti](../../anagrafiche/utenti.md)
- [Note, aspetto e causali di trasporto](../../altre-tabelle/note-aspetto-trasporto.md)
