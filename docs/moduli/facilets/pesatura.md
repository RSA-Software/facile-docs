---
title: Pesatura
description: "La pesatura di FacileTS: origine e imballo, peso lordo dalla bilancia, colli e tare, peso netto, pesate confermate, etichette di pallet e colli e conferma del carico in magazzino."
modulo: FacileTS
maschera_id: IDD_TS_PESATURA
---

# Pesatura

La schermata con cui si pesa e si carica in magazzino la merce di una riga
dell'ordine al fornitore: un pallet alla volta, con le sue tare, fino alla
conferma del carico.

!!! info "In sintesi"

    - **Percorso:** [Carico ordini](carico-ordini.md) ▸ **F2 - Pesa e carica**
    - **Scorciatoia:** ++f2++ conferma il carico, ++f3++ legge la bilancia, ++f4++ etichette pallet, ++f5++ etichette colli, ++f6++ conferma la pesata, ++f7++ foto, ++esc++ torna alle righe
    - **Permessi richiesti:** nessuno

---

## A cosa serve

La merce di una riga arriva di solito su più pallet. Ognuno si pesa sulla
bilancia, si tolgono le tare e si **conferma la pesata**; alla fine si
**conferma il carico**: il programma registra il carico in magazzino con il
peso netto di tutte le pesate e lo scala dall'ordine. Per ogni pesata si
possono stampare le etichette del pallet e dei colli.

## Prerequisiti

Prima di usare questa maschera occorre:

- una riga dell'ordine al fornitore, scelta in [Carico ordini](carico-ordini.md);
- per leggere il peso, la bilancia collegata e indicata nel
  [file di configurazione](avvio.md#il-file-di-configurazione), in `[WEIGTH]`;
- per le etichette, le stampanti in `[PRINTER]`.

## La maschera

![Pesatura](../../assets/img/facilets/pesatura.png)

Il titolo è l'articolo; sotto, l'ordine con data e fornitore, l'ordinato in
quantità e colli e quanto è già stato ricevuto.

- In alto i tasti dell'**Origine** e dell'**Imballo**: finché non sono scelti
  sono rossi, con la scritta **Origine: tocca per sceglierla** e **Imballo: da
  scegliere**.
- Il riquadro **Pesata n.** con il display del **Peso lordo (kg)**, il tasto
  **F3 - Leggi bilancia**, i campi **Colli**, **Tara bancale**, **Tara
  imballo** e **Altra tara**, ciascuno con i tasti **−** e **+**, il
  tastierino e l'**Ubicazione**. In fondo il **Peso netto**, con il calcolo
  scritto sotto: lordo − tara bancale − colli × tara imballo − altra tara.
- A destra **Pesate di questo carico**: la voce **Tutte le pesate** e una voce
  per ogni pesata confermata, con colli e netto; sotto, il tasto **Conferma
  pesata** con il numero della prossima, i totali (**Colli**, **Netto**,
  **Lordo**, **Medio collo**) e il riquadro delle **Etichette**.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Origine** | ● | Il paese d'origine della merce. Proposta dall'articolo, se ne ha una; il tasto **Origine: tocca per sceglierla** apre la tabella delle origini, con le righe alte, comode col tocco. | tabella delle origini |
| **Imballo** | ● (per il carico) | L'imballo dei colli. Il tasto apre **Scegli l'imballo**, con la **Tara collo** di ciascuno, che passa in **Tara imballo**. La tara è in kg anche se il peso dell'imballo è scritto nell'articolo in grammi, ettogrammi, quintali o tonnellate. | imballi dell'articolo |
| **Peso lordo (kg)** | ● | Il peso letto dalla bilancia o battuto sul tastierino. | fino a 99.999,999 |
| **Colli** |  | I colli del pallet. **−** e **+** tolgono e aggiungono un collo. | intero |
| **Tara bancale** |  | Il peso del bancale. **−** e **+** di 0,25 kg. | kg, tre decimali |
| **Tara imballo** |  | La tara di **un** collo: si moltiplica per i colli. **−** e **+** di 0,25 kg. | kg, tre decimali |
| **Altra tara** |  | Ogni altra tara da togliere. **−** e **+** di 0,25 kg. | kg, tre decimali |
| **Ubicazione** |  | Dove si mette la merce in magazzino, con la [tastiera a schermo](ricerche.md#la-tastiera-a-schermo). Si scrive alla prima pesata e vale per tutto il carico. | testo |
| **Peso netto** |  | Calcolato. | — |

Nei totali, **Medio collo** è il peso medio di un collo con il suo imballo.

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Righe** | ++esc++ | Torna a [Carico ordini](carico-ordini.md). Se ci sono pesate confermate e il carico non è confermato chiede conferma, anche con ++esc++. |
| **F7 - Foto** | ++f7++ | Apre la finestra **Scatta Foto**, per fotografare la merce con la telecamera collegata. |
| **F2 - Conferma carico** | ++f2++ | Registra il carico di tutte le pesate e torna alle righe. |
| **F3 - Leggi bilancia** | ++f3++ | Legge il peso dalla bilancia e lo scrive in **Peso lordo (kg)**. |
| **F6 - Conferma pesata** | ++f6++ | Aggiunge la pesata all'elenco e prepara la successiva: peso lordo e colli tornano a zero, le tare restano. |
| **F4 - Pallet** | ++f4++ | Stampa le etichette dei pallet della voce scelta nell'elenco: una pesata o **Tutte le pesate**. |
| **F5 - Colli** | ++f5++ | Stampa le etichette dei colli della voce scelta, come sopra. |

## Come si fa

### Pesare e caricare la merce di una riga

1. Controlla l'**Origine**; tocca **Imballo** e scegli l'imballo dei colli.
2. Metti il pallet sulla bilancia e tocca **F3 - Leggi bilancia**.
3. Tocca **Colli** e batti il numero dei colli; correggi le tare se serve.
4. La prima volta scrivi l'**Ubicazione**.
5. Tocca **F6 - Conferma pesata**: la pesata compare a destra.
6. Ripeti dal punto 2 per gli altri pallet.
7. Per le etichette, tocca la pesata (o **Tutte le pesate**) e poi **F4 -
   Pallet** o **F5 - Colli**.
8. Tocca **F2 - Conferma carico** e rispondi alla domanda sul costo degli
   imballaggi: la riga di Carico ordini mostra il nuovo ricevuto.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Indicare l'origine della merce.* | Conferma della pesata o del carico senza origine. | Tocca **Origine** e scegline una. |
| *Indicare l'imballo.* | Conferma del carico senza imballo. | Tocca **Imballo** e sceglilo. |
| *Vuoi applicare il costo degli imballaggi?* | Conferma del carico con un imballo che ha un suo articolo. | **Sì** aggiunge al carico il costo degli imballi, all'ultimo prezzo d'acquisto; **No** carica la sola merce. |
| *Ci sono delle pesate non memorizzate!<br><br>Vuoi veramente uscire?* | Esci con pesate confermate ma senza aver confermato il carico. La risposta proposta è **No**. | **No** per tornare e confermare il carico; **Sì** esce e le pesate si perdono. |
| *Il campo contiene già un valore!<br><br>Vuoi Continuare?* | **Leggi bilancia** con il peso lordo già scritto. La risposta proposta è **No**. | **Sì** lo sostituisce con il peso letto. |
| *Peso Instabile!<br><br>Far stabilizzare il peso prima dell'acquisizione!* | La bilancia non ha ancora un peso fermo. | Aspetta che il peso si fermi e leggi di nuovo. |
| *Sovrappeso<br><br>Peso fuori dal range consentito!* | Il peso è oltre la portata della bilancia. | Pesa meno merce per volta. |
| *Sottopeso<br><br>Peso fuori dal range consentito!* | Il peso è sotto il minimo della bilancia. | Controlla la bilancia e il pallet. |
| *Bilancia non a livello!* | La bilancia segnala di non essere in piano. | Mettila in bolla e leggi di nuovo. |
| *Impossibile comunicare con la bilancia!* | La bilancia non risponde o risponde con dati che FacileTS non riconosce. | Controlla cavo, accensione e `com_port` e `marchio` nel [file di configurazione](avvio.md#il-file-di-configurazione). |
| *Stampante Etichette pallet non impostata nel file di configurazione!* | **F4 - Pallet** senza `eti_pallet`, oppure **F5 - Colli** senza `eti_colli`, nella sezione `[PRINTER]`. Il messaggio dice *pallet* in tutti e due i casi. | Indica la stampante nel file di configurazione. |
| *Nessuna origine merci inserita.<br><br>Vuoi continuare come se fosse stata imputata ITALIA?* | **F5 - Colli** senza origine. | **Sì** stampa le etichette con origine ITALIA; **No** per sceglierla prima. |
| *Non è stata trovata nessuna telecamera!* | **F7 - Foto** su un computer senza telecamera. | Collega una telecamera, o fai a meno della foto. |
| *Impossibile aprire il device!* | **F7 - Foto**: la telecamera c'è ma non si apre, per esempio perché la usa un altro programma. | Chiudi l'altro programma e riprova. |

## Note

!!! warning "Le pesate valgono solo con la conferma del carico"

    Le pesate confermate restano nella schermata finché non si conferma il
    carico con **F2 - Conferma carico**. Uscendo senza conferma il carico non
    si registra; nemmeno in parte: il programma non lascia carichi a metà.

Uscendo con ++esc++ e pesate in sospeso il programma chiede conferma, come con
**Righe**: nelle versioni precedenti ++esc++ usciva senza chiedere.

## Vedi anche

- [Carico ordini](carico-ordini.md)
- [Avvio e file di configurazione](avvio.md) — bilancia e stampanti delle etichette
