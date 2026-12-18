---
title: Nuovo ordine
description: "La schermata Nuovo ordine di FacileTS: fido ed esposizione del cliente, scaduti non incassati, note, destinazione della merce e registro, prima di creare l'ordine."
modulo: FacileTS
maschera_id: IDD_TS_NUOVO_ORDINE
---

# Nuovo ordine

Prima di creare un ordine, FacileTS mostra in una schermata sola quello che
l'operatore deve sapere del cliente e quello che deve scegliere: la situazione
del fido, gli scaduti, le note, la destinazione della merce e il registro.

!!! info "In sintesi"

    - **Percorso:** [Gestione ordini](gestione-ordini.md) ▸ **F4 - Nuovo ordine**
    - **Scorciatoia:** ++f2++ crea l'ordine, ++esc++ annulla
    - **Permessi richiesti:** nessuno

---

## A cosa serve

Raccoglie i controlli che si fanno all'apertura di un ordine. La schermata si
apre **solo se c'è qualcosa da mostrare o da scegliere**; altrimenti l'ordine
si crea subito e si passa alla [riga ordine](riga-ordine.md). Si apre quando:

- il cliente ha superato il fido e nelle [Impostazioni](impostazioni.md) è
  attivo **Blocca oltre il fido**;
- il cliente ha scadenze non incassate o note, e nella
  [ditta](../anagrafiche/ditte.md) **Controlla Scad.** non è `NO`;
- il cliente ha delle destinazioni diverse;
- nelle Impostazioni è attivo **Chiedi il registro**.

## Prerequisiti

Nessuno.

## La maschera

![Nuovo ordine](../../assets/img/facilets/nuovo-ordine.png)

Sotto il titolo il cliente, con codice e città. Poi compaiono solo i riquadri
che servono:

- **Situazione del cliente** — il **Fido** e l'**Esposizione** (le scadenze non
  pagate), con una barra verde, gialla da tre quarti del fido, rossa quando lo
  supera. Se il cliente è bloccato, sotto c'è l'avviso in rosso. Poi gli
  **scaduti non incassati**, mese per mese con i subtotali e il **Totale
  scaduto**, anche dei clienti che questo ha sostituito; infine le **Note del
  cliente**.
- **Destinazione della merce** — la **Sede del cliente**, scelta all'apertura,
  e le sue destinazioni diverse, con l'indirizzo.
- **Registro** — tre tasti grandi, **A**, **B** e **C**. È scelto quello degli
  ordini della ditta, o **A**.

## Campi

| Campo | Obbl. | Descrizione | Valori ammessi |
|---|:---:|---|---|
| **Destinazione della merce** | ● | Dove va la merce. Si tocca la voce: la **Sede del cliente** si può sempre scegliere, anche se il cliente ha delle destinazioni. | sede o destinazione del cliente |
| **Registro** | ● | Il registro su cui si numera l'ordine. | A, B, C |

## Pulsanti e comandi

| Comando | Scorciatoia | Effetto |
|---|---|---|
| **Ordini** |  | Torna a [Gestione ordini](gestione-ordini.md) senza creare l'ordine. |
| **Annulla** | ++esc++ | Come **Ordini**. |
| **F2 - Crea ordine** | ++f2++ | Crea l'ordine con la destinazione e il registro scelti e apre la [riga ordine](riga-ordine.md). È spento quando il cliente è bloccato per il fido. |

## Come si fa

### Creare un ordine con una destinazione diversa

1. In Gestione ordini scegli il cliente e tocca **F4 - Nuovo ordine**.
2. Guarda la situazione del cliente, se c'è.
3. In **Destinazione della merce** tocca la destinazione.
4. Se c'è il **Registro**, tocca la lettera.
5. Tocca **F2 - Crea ordine**: si apre la riga ordine per la prima riga.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Attenzione !<br><br>E' stato superato il Fido concesso al Cliente (€ …) per l' importo di € …<br><br>Non è possibile Continuare!* | Avviso in rosso nella situazione del cliente: con **Blocca oltre il fido** attivo l'esposizione supera il fido. Gli importi sono scritti con il punto decimale. **F2 - Crea ordine** è spento. | Torna indietro: l'ordine si potrà prendere quando il cliente avrà pagato, o dopo che in Facile gli sarà stato alzato il fido. |
| *Scaduti non incassati: € …<br>Controlla prima di prendere l'ordine.* | Avviso in rosso: il cliente ha scadenze non pagate. Non blocca nulla. | Verifica con il cliente, poi crea l'ordine. |

## Note

Con **Blocca oltre il fido** spento, il fido superato non ferma l'ordine e non
basta da solo ad aprire questa schermata, come nelle versioni precedenti.

## Vedi anche

- [Gestione ordini](gestione-ordini.md)
- [Impostazioni](impostazioni.md)
- [Ditte](../anagrafiche/ditte.md) — **Controlla Scad.**
