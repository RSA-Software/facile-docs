---
title: FacileTS
description: "FacileTS, il programma a tocco della versione Ortofrutta: ordini dei clienti al banco, carico e pesatura della merce in arrivo, su schermi touch da 1024×768."
modulo: FacileTS
maschera_id: nessuna dialog propria
---

# FacileTS

**FacileTS** è il programma a tocco della versione **Ortofrutta** di Facile. Si
usa al banco e in magazzino, su schermi touch: con lui gli operatori prendono
gli **ordini dei clienti** e ricevono la **merce dei fornitori**, pesandola e
caricandola in magazzino. Lavora sugli stessi archivi di Facile, FairCom c-tree
o PostgreSQL.

!!! info "In sintesi"

    - **Programma:** `FacileTS.exe`, con la sua cartella `cfg` per i file di configurazione
    - **Schermo:** touch, almeno 1024×768; le schermate occupano tutto lo schermo
    - **Database:** FairCom c-tree o PostgreSQL, come Facile
    - **Configurazione:** un file `.ini` per postazione — vedi [Avvio e file di configurazione](avvio.md)

---

## Come è fatto

Tutto parte dalla [pagina iniziale](pagina-iniziale.md), a riquadri: un tocco
apre la funzione, e chiudendola si torna lì. Le schermate sono pensate per il
dito: tasti grandi, un **tastierino numerico** accanto a colli, quantità e
prezzi, e una [tastiera a schermo](ricerche.md#la-tastiera-a-schermo) per le
ricerche, così non serve una tastiera vera. Chi ce l'ha può comunque usarla: i
comandi delle barre in alto hanno il tasto funzione nel nome (**F2 - Salva
riga**), ++esc++ torna indietro e ++enter++ conferma.

Le funzioni sono raccolte in tre aree:

| Area | Funzione | A cosa serve |
|---|---|---|
| Ordini dei clienti | [Gestione ordini](gestione-ordini.md) | Clienti, ordini e righe in una schermata: si crea l'ordine e si aggiungono le righe, con la partita. |
| | [Inserimento ordini](inserimento-ordini.md) | La strada al contrario: si parte dal fornitore e dalla partita e si arriva al cliente, in cinque passi. |
| | [Ordini in lavorazione](ordini-in-lavorazione.md) | Gli ordini salvati o emessi dell'anno, per correggerne o toglierne le righe. |
| | [Input veloce](input-veloce.md) | Righe senza partita, una dopo l'altra, nell'ordine di oggi del cliente. |
| Merce in arrivo | [Carico ordini](carico-ordini.md) | Gli ordini ai fornitori da ricevere; da lì si apre la [pesatura](pesatura.md). |
| Postazione | [Impostazioni](impostazioni.md) | Cosa aprire all'avvio e le opzioni degli ordini. |

Le maschere che si aprono da più funzioni — la tastiera a schermo, la ricerca
degli articoli e dei clienti, gli ultimi prezzi — sono descritte in
[Ricerche, tastiera e ultimi prezzi](ricerche.md).

## Le partite

Come nel resto della [versione Ortofrutta](../versioni/ortofrutta/index.md), la
merce arriva dai fornitori a **partite**: ogni partita è un carico, con il suo
numero. Una riga d'ordine può indicare la partita da cui prendere la merce;
FacileTS mostra le partite aperte di un articolo con i colli ancora disponibili,
e avvisa quando un ordine ne chiede più di quanti ce ne sono.

## Vedi anche

- [Ortofrutta](../versioni/ortofrutta/index.md) — il ramo di menu di Facile per la stessa versione
- [Primo accesso](../../introduzione/primo-accesso.md) — la finestra di accesso, la stessa di Facile
