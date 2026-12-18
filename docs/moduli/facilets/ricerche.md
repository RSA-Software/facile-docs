---
title: Ricerche, tastiera e ultimi prezzi
description: "Le maschere comuni di FacileTS: la tastiera a schermo, la ricerca che parte da sola dal terzo carattere, Cerca articolo, Cerca cliente e gli ultimi prezzi praticati."
modulo: FacileTS
maschera_id: IDD_TS_ARTICOLI
---

# Ricerche, tastiera e ultimi prezzi

Le maschere che si aprono da più schermate di FacileTS: la tastiera a schermo
per scrivere senza tastiera vera, le ricerche di articoli e clienti e gli
ultimi prezzi praticati per un articolo.

!!! info "In sintesi"

    - **Percorso:** il tasto con l'icona della tastiera accanto alle ricerche; **Cerca** di [Input veloce](input-veloce.md); **Ultimi prezzi** della [riga ordine](riga-ordine.md) e dell'[Inserimento ordini](inserimento-ordini.md)
    - **Scorciatoia:** ++f2++ sceglie, ++esc++ annulla
    - **Permessi richiesti:** nessuno

---

## A cosa serve

Sulle postazioni touch non c'è una tastiera: per cercare un cliente o un
articolo si usa la tastiera a schermo, e la ricerca parte da sola mentre si
scrive. Le stesse regole valgono in tutte le schermate.

## Prerequisiti

Nessuno.

## La maschera

### La tastiera a schermo

![Tastiera a schermo](../../assets/img/facilets/tastiera.png)

Si apre toccando il tasto con l'icona della tastiera accanto a un campo di
ricerca, o all'**Ubicazione** della [pesatura](pesatura.md). È una tastiera
QWERTY a tasti grandi: cifre, lettere, **Spazio**, **Canc** (toglie l'ultimo
carattere), **Annulla** e **OK**. In alto mostra il testo del campo, che si può
continuare a scrivere. Le lettere sono sempre maiuscole, come nei campi del
programma. Il testo va nel campo solo con **OK**, e la ricerca parte subito;
**Annulla** lascia il campo com'era.

### La ricerca automatica

Nelle ricerche dei clienti e degli articoli — [Gestione ordini](gestione-ordini.md),
[riga ordine](riga-ordine.md), passo 4 dell'[Inserimento ordini](inserimento-ordini.md),
**Cerca cliente** e **Cerca articolo** — non serve premere niente: la ricerca
parte da sola **dal terzo carattere**, appena smetti di scrivere per un attimo.
Con uno o due caratteri non cerca, per non leggere migliaia di righe a ogni
tasto. ++enter++ cerca subito, qualunque sia la lunghezza del testo; cancellato
tutto il testo, torna l'elenco di partenza. Funziona anche incollando il testo
con ++ctrl+v++.

Nelle ricerche di [Carico ordini](carico-ordini.md), di
[Ordini in lavorazione](ordini-in-lavorazione.md) e dei fornitori
dell'Inserimento ordini l'elenco è già tutto a video, e si restringe a ogni
lettera.

Gli elenchi mostrano al massimo 500 voci: oltre, sopra l'elenco compare un
avviso, e si restringe la ricerca.

### Cerca articolo

![Cerca articolo](../../assets/img/facilets/cerca-articolo.png)

Si apre da **Cerca** dell'Input veloce. A tutto schermo: la ricerca, il tasto
**F3 - Solo con partite aperte** (all'apertura spento) e l'elenco degli
articoli, con codice e deposito sotto la descrizione. Si tocca un articolo e
**F2 - Scegli**, oppure lo si tocca due volte.

### Cerca cliente

![Cerca cliente](../../assets/img/facilets/cerca-cliente.png)

Si apre da **Cerca** dell'Input veloce, partendo dal cliente già scritto. La
ricerca trova il testo in qualunque punto del nome; se è un numero, anche il
cliente con quel codice. Sotto il nome codice e città; i clienti cessati sono in
rosso. Si tocca un cliente e **F2 - Scegli**, oppure lo si tocca due volte.

### Ultimi prezzi

![Ultimi prezzi](../../assets/img/facilets/ultimi-prezzi.png)

Una finestra al centro dello schermo con i prezzi a cui l'articolo è stato
venduto ai clienti nell'anno, nel deposito della riga: dal più recente, al
netto degli sconti, ciascuno una volta sola, al massimo dieci. Il prezzo scelto
diventa quello della riga.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| Ricerca |  | Il testo da cercare: per gli articoli una parte della descrizione, del codice o del codice del fornitore; per i clienti una parte del nome, o il codice. | testo |

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Indietro** | ++esc++ | **Cerca articolo** e **Cerca cliente**: torna senza scegliere. |
| **F2 - Scegli** | ++f2++ | Sceglie la voce evidenziata. Anche il doppio tocco sulla voce. |
| **F3 - Solo con partite aperte** | ++f3++ | **Cerca articolo**: solo gli articoli con almeno una partita aperta. |
| **OK** | ++enter++ | **Tastiera a schermo**: scrive il testo nel campo e cerca. |
| **Annulla** | ++esc++ | **Tastiera a schermo** e **Ultimi prezzi**: chiude senza cambiare nulla. |

## Come si fa

### Cercare un cliente senza tastiera

1. Tocca il tasto con l'icona della tastiera accanto alla ricerca.
2. Tocca le prime lettere del nome, per esempio `R`, `O`, `S`.
3. Tocca **OK**: l'elenco mostra i clienti che contengono `ROS` nel nome.

### Riprendere un prezzo già praticato

1. Nella riga d'ordine, scelto l'articolo, tocca **Ultimi prezzi**.
2. Tocca il prezzo e poi **F2 - Scegli**: il prezzo passa nel campo **Prezzo**
   della riga.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Mostrati 500 di …: scrivi nella ricerca per trovare gli altri* | Avviso sopra l'elenco: le voci che rispondono sono più di 500 e se ne vedono le prime. | Scrivi qualche lettera in più nella ricerca. |
| *Nessun prezzo* | Negli **Ultimi prezzi**: l'articolo non è stato venduto ai clienti nell'anno. | Scrivi il prezzo a mano. |

## Note

La tastiera a schermo di FacileTS è la sua, a tasti grandi: non è più quella
che si apriva da sola sui campi nelle versioni precedenti.

## Vedi anche

- [Gestione ordini](gestione-ordini.md)
- [Riga ordine](riga-ordine.md)
- [Input veloce](input-veloce.md)
