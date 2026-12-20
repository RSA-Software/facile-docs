---
title: Impostazioni di FacileTS
description: "Le impostazioni della postazione FacileTS: la funzione da aprire all'avvio, la scelta del registro, il blocco oltre il fido, i prezzi a zero e gli avvisi sulle quantità."
modulo: FacileTS
maschera_id: IDD_IMPOSTAZIONI
---

# Impostazioni

Le scelte che valgono per **questa postazione**: cosa si apre all'avvio di
FacileTS e come si comportano gli ordini.

!!! info "In sintesi"

    - **Percorso:** Pagina iniziale ▸ Postazione ▸ Impostazioni
    - **Scorciatoia:** ++f2++ salva, ++esc++ esce senza salvare
    - **Permessi richiesti:** nessuno

---

## A cosa serve

Si apre una volta, quando si prepara la postazione, o quando cambia il modo di
lavorare: per esempio un banco che prende solo ordini può aprire subito
**Ordini touch**, una postazione in magazzino **Carico ordini**.

## Prerequisiti

Nessuno.

## La maschera

![Impostazioni](../../assets/img/facilets/impostazioni.png)

Due riquadri: a sinistra **All'avvio apri**, con le tre funzioni fra cui
scegliere; a destra **Ordini**, con quattro caselle. Sotto ogni voce una riga
grigia dice a cosa serve.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **All'avvio apri** | ● | La funzione che si apre da sola quando parte FacileTS. **Pagina iniziale**: i riquadri con tutte le funzioni. **Ordini touch**: [Gestione ordini](gestione-ordini.md). **Carico ordini**: [Carico ordini](carico-ordini.md). Chiudendo la funzione si torna comunque alla pagina iniziale. | una delle tre voci |
| **Chiedi il registro** |  | Su ogni nuovo ordine si sceglie il registro **A**, **B** o **C** nella schermata [Nuovo ordine](nuovo-ordine.md); nell'[Inserimento ordini](inserimento-ordini.md) compare la scelta del registro al passo del cliente. Spenta, i nuovi ordini di Gestione ordini prendono il registro dell'utente, se ne ha uno, altrimenti quello indicato nel file di configurazione della postazione, o quello proposto dal programma. | attiva/spenta |
| **Blocca oltre il fido** |  | Non si prendono ordini se il cliente supera il fido: la schermata **Nuovo ordine** spiega perché e non crea l'ordine. Spenta, il fido superato non ferma nulla. | attiva/spenta |
| **Accetta prezzi a zero** |  | Permette righe senza prezzo nell'[Inserimento ordini](inserimento-ordini.md). Spenta, una riga con prezzo zero non si salva: il programma suona e torna sul prezzo. | attiva/spenta |
| **Niente avvisi sulle quantità** |  | Nell'Inserimento ordini non compare più l'avviso *Q.ta difforme dalla media !*, che segnala una quantità lontana dal peso dei colli indicati. | attiva/spenta |

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Inizio** | ++esc++ | Torna alla pagina iniziale senza salvare. |
| **F2 - Salva** | ++f2++ | Salva le scelte e torna alla pagina iniziale. |

++enter++ non salva e non chiude la maschera.

## Come si fa

### Far partire la postazione direttamente sugli ordini

1. Dalla pagina iniziale tocca **Impostazioni**.
2. In **All'avvio apri** tocca **Ordini touch**.
3. Tocca **F2 - Salva**: sulla pagina iniziale il riquadro **Ordini touch** porta
   l'etichetta **All'avvio**, e dal prossimo avvio si apre da solo.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Impossibile scrivere il file di configurazione.<br><br>La scelta di cosa aprire all'avvio non è stata salvata.* | Salvando: FacileTS non riesce a scrivere nel file di configurazione della postazione, per esempio perché la cartella è di sola lettura. Le quattro caselle degli ordini sono già salvate; la maschera resta aperta. | Fai dare il permesso di scrittura sulla cartella `cfg` del programma, oppure scrivi a mano `newtouch=` nel file: vedi [Avvio e file di configurazione](avvio.md#la-funzione-davvio). |

## Note

La funzione d'avvio si scrive nel file di configurazione indicato all'avvio
con `-ini`, e senza `-ini` in `cfg\FacileTS.ini` nella cartella del programma.
Le quattro caselle degli ordini, invece, si ricordano su questo computer per
l'utente di Windows. Sono le stesse delle versioni precedenti: chi aggiorna
FacileTS le ritrova come le aveva lasciate.

Le tendine **Stampante** e **SmartCard** delle versioni precedenti non ci sono
più: il programma non le usava. Le stampanti delle etichette si indicano nel
[file di configurazione](avvio.md#il-file-di-configurazione).

## Vedi anche

- [Avvio e file di configurazione](avvio.md)
- [Pagina iniziale](pagina-iniziale.md)
