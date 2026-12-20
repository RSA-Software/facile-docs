---
title: Avvio e file di configurazione di FacileTS
description: "Come si avvia FacileTS: i parametri del collegamento, il file .ini della postazione con archivio, tipo di database, funzione d'avvio, stampanti delle etichette e bilancia."
modulo: FacileTS
maschera_id: nessuna dialog propria
---

# Avvio e file di configurazione

Questa pagina è per chi installa FacileTS su una postazione: come si scrive il
collegamento, cosa va nel file di configurazione e come il programma sceglie il
database e la funzione da aprire all'avvio.

!!! info "In sintesi"

    - **Programma:** `FacileTS.exe`
    - **Configurazione:** `cfg\<nome>.ini`, indicato con `-ini<nome>.ini`
    - **Database:** `-db<tipo>` o `database=` in `[LOGIN]`; altrimenti si sceglie nella finestra di accesso
    - **Funzione d'avvio:** `newtouch=` in `[OPTIONS]`, che si cambia anche dalle [Impostazioni](impostazioni.md)

---

## Il collegamento

Ogni postazione ha il suo collegamento a `FacileTS.exe`. Il collegamento deve
partire dalla **cartella del programma** (il campo *Da* delle proprietà del
collegamento): è lì che FacileTS cerca la cartella `cfg` con i file di
configurazione, e lì crea le sue cartelle di lavoro (`tmp`, `out`, `log` e le
altre). Un esempio:

```
FacileTS.exe -iniBANCO1.ini
```

I parametri si scrivono attaccati al loro valore, senza spazio, e possono
cominciare con `-` o con `/`.

| Parametro | Cosa fa |
|---|---|
| `-ini<nome>` | Il file di configurazione della postazione, nella cartella `cfg`: `-iniBANCO1.ini` legge `cfg\BANCO1.ini`. Si indica solo il nome del file. |
| `-db<tipo>` | Il database: `-dbFAIRCOM` o `-dbPOSTGRESQL`. Vale più di `database=` del file `.ini`. I valori accettati sono gli stessi di `database=`, qui sotto. |
| `-ditta<n>` | La ditta su cui lavorare. Senza, la ditta 1. |
| `-server<nome>` `-host<nome>` `-arc<nome>` | Server, computer e archivio, come le stesse voci di `[LOGIN]`. Se il file `.ini` le contiene, valgono quelle del file. |
| `-x<n>` `-y<n>` | Il punto dello schermo, in pixel, in cui si apre la finestra: serve a scegliere il **monitor** quando la postazione ne ha più d'uno. Sul monitor scelto FacileTS occupa poi tutto lo schermo. Nel file `.ini` lo stesso si scrive con `left=` e `top=`. |
| `-of` | Apre **Ordini touch** all'avvio, ma solo se il file `.ini` non ha `newtouch=`. Resta per i collegamenti già fatti: per le postazioni nuove si usa `newtouch=`. |

!!! note "Senza `-ini`"

    Senza `-ini` FacileTS non legge nessun file per collegarsi: server, archivio,
    utente e password si scrivono nella finestra di accesso. La sola scelta
    della funzione d'avvio si ricorda in `cfg\FacileTS.ini`, nella cartella del
    programma, che le [Impostazioni](impostazioni.md) creano al primo
    salvataggio.

## Il file di configurazione

Il file della postazione è un normale file `.ini`, diviso in sezioni. Un
esempio completo, commentato riga per riga, si scarica qui: va copiato nella
cartella `cfg` con il nome che si vuole e completato con i dati della
postazione.

[:material-download: Scarica facilets.ini](../../assets/modelli/facilets.ini){ .md-button download="facilets.ini" }

| Sezione | Chiave | Predefinito | Descrizione |
|---|---|---|---|
| `[LOGIN]` | `server` | — | Il nome del server FairCom c-tree. Con PostgreSQL non serve. |
| `[LOGIN]` | `host` | — | Il computer su cui gira il database. |
| `[LOGIN]` | `arc` | — | L'archivio. Con PostgreSQL va scritto **con le stesse maiuscole e minuscole** del database: `ORTOFRUT` e `ortofrut` sono due archivi diversi, e con il nome sbagliato PostgreSQL risponde che il database non esiste. |
| `[LOGIN]` | `usr`, `pwd` | — | Utente e password di Facile. Se ci sono tutti e due (e, con c-tree, anche `server`), FacileTS entra senza mostrare la finestra di accesso. Il **Deposito** e il **Registro** dell'[utente](../anagrafiche/utenti.md) sono quelli su cui lavora la postazione: per una postazione del mercato si indica un utente con il deposito del mercato (vedi [Trasferimenti fra depositi](../versioni/ortofrutta/trasferimenti-fra-depositi.md)). Senza, valgono quelli della ditta. |
| `[LOGIN]` | `database` | — | Il tipo di database, vedi sotto. |
| `[LOGIN]` | `port` | 6597 | La porta del motore SQL di FairCom. |
| `[LOGIN]` | `pg_port` | 5432 | La porta di PostgreSQL. |
| `[OPTIONS]` | `newtouch` | 0 | La funzione che si apre all'avvio, vedi sotto. |
| `[OPTIONS]` | `left`, `top` | 0 | Come `-x` e `-y`: il punto in cui si apre la finestra, per scegliere il monitor. |
| `[OPTIONS]` | `registro_vendite` | — | Il registro dei nuovi ordini creati da [Gestione ordini](gestione-ordini.md) quando **Chiedi il registro** è spento e l'utente non ha un registro suo. Senza, il registro proposto dal programma. |
| `[PRINTER]` | `eti_pallet` | — | La stampante delle etichette dei pallet, con il nome che ha in Windows. Senza, la [pesatura](pesatura.md) non stampa le etichette. |
| `[PRINTER]` | `eti_colli` | — | La stampante delle etichette dei colli, come sopra. |
| `[WEIGTH]` | `com_port` | 1 | La porta seriale della bilancia: `3` vuol dire COM3. La sezione si scrive proprio così, `WEIGTH`. |
| `[WEIGTH]` | `marchio` | — | `WUNDER` per le bilance Wunder; con qualunque altro valore, o senza, FacileTS chiede il peso con il comando `READ`. La porta lavora a 9600 baud, 8 bit, nessuna parità, 1 bit di stop. |

### Il tipo di database

FacileTS lavora su FairCom c-tree e su PostgreSQL, come Facile. Il tipo si
decide all'avvio, in quest'ordine:

1. il parametro `-db<tipo>` del collegamento;
2. la chiave `database=` della sezione `[LOGIN]`;
3. l'ultima scelta fatta nella finestra di accesso su quel computer, per
   quell'utente di Windows;
4. se nessuno l'ha mai indicato: PostgreSQL, se sul computer di `host` risponde
   e contiene l'archivio; altrimenti FairCom c-tree.

I valori accettati, in maiuscolo o minuscolo:

| Valore | Database |
|---|---|
| `FAIRCOM`, `CTREE`, `C-TREE` | FairCom c-tree |
| `POSTGRESQL`, `POSTGRES`, `PG`, `SQL` | PostgreSQL |

Un valore diverso da questi non vale, e si passa al punto successivo. La
scelta fatta nella finestra di accesso si ricorda solo se il tipo non è già
indicato da `-db` o dal file `.ini`. Il database in uso si legge in fondo alla
[pagina iniziale](pagina-iniziale.md), accanto alla versione.

Con PostgreSQL utente e password sono quelli degli utenti di Facile e si
controllano nell'archivio: il server c-tree non serve. La finestra di accesso è
la stessa di Facile, descritta in [Primo accesso](../../introduzione/primo-accesso.md).

### La funzione d'avvio

`newtouch=` nella sezione `[OPTIONS]` dice cosa si apre all'avvio:

| Valore | All'avvio si apre |
|---|---|
| `0` | La [pagina iniziale](pagina-iniziale.md). È anche il valore che vale per qualunque numero diverso da `1` e `2`. |
| `1` | [Gestione ordini](gestione-ordini.md) (il riquadro **Ordini touch**). |
| `2` | [Carico ordini](carico-ordini.md). |

In tutti i casi la pagina iniziale c'è: chiudendo la funzione aperta all'avvio
si torna lì, e il riquadro di quella funzione porta l'etichetta **All'avvio**.
Il valore si cambia a mano nel file o dalle [Impostazioni](impostazioni.md),
che lo scrivono nel file indicato con `-ini`. Se `newtouch=` non c'è, vale il
vecchio parametro `-of`.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Impossibile Trovare il Server sull' Host indicato !<br><br>Verificare :<br>- Server attivo su macchina Host<br>- Correttezza dati immessi nella maschera di Login* | FairCom c-tree: sul computer indicato in `host` non risponde il server indicato in `server`. | Controlla che il server sia acceso e che `server` e `host` siano giusti. La finestra di accesso si ripresenta per altri due tentativi. |
| *Impossibile collegarsi al Server !<br><br>Nome Utente non Valido.* | FairCom c-tree: l'utente non esiste sul server. | Correggi l'utente nella finestra di accesso o in `usr`. |
| *Impossibile collegarsi al Server !<br><br>Password non Valida.* | FairCom c-tree: la password non è quella dell'utente. La password distingue le maiuscole dalle minuscole. | Correggi la password nella finestra di accesso o in `pwd`. |
| *Impossibile collegarsi al Server !<br><br>Versione server non supportata.* | FairCom c-tree: il server è di una versione che FacileTS non sa usare. | Rivolgiti all'assistenza. |
| *Impossibile accedere!<br><br>Nome utente o password errati.* | PostgreSQL: nell'archivio non c'è un utente di Facile con quel nome (o quell'email) e quella password. FacileTS si chiude. | Controlla `usr` e `pwd`, o l'utente in Facile, e riavvia. |
| *Impossibile recuperare la directory di lavoro.* | Windows non ha dato a FacileTS la cartella da cui parte. | Controlla il campo *Da* del collegamento. |

## Vedi anche

- [Pagina iniziale](pagina-iniziale.md)
- [Impostazioni](impostazioni.md)
- [Primo accesso](../../introduzione/primo-accesso.md) — la finestra di accesso e la scelta del database
