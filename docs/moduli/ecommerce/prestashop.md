---
title: Connettore PrestaShop
description: Come Facile manda a un negozio PrestaShop 1.6 clienti, categorie, prodotti, prezzi, giacenze e immagini, e ne importa gli ordini, attraverso FacileToWeb.
modulo: E-commerce
---

# Connettore PrestaShop

Il connettore PrestaShop collega Facile a un negozio **PrestaShop 1.6** usando
il webservice del negozio: con un'unica operazione manda al negozio tutto quello
che è cambiato, e con un'altra ne importa gli ordini.

!!! info "In sintesi"

    - **Programma:** [FacileToWeb](index.md), operazioni **900** (invio al negozio) e **901** (ordini)
    - **PrestaShop 8.2 e 9:** c'è un connettore nuovo; per passarci vedi [Passare al connettore nuovo](#passare-al-connettore-nuovo-prestashop-82-e-9)
    - **Collegamento:** il webservice di PrestaShop, con la sua chiave
    - **Licenza:** il modulo *connettore e-commerce* della [licenza digitale](../utility/gestione-licenza.md), sul PC dove gira FacileToWeb

---

!!! info "Licenza"

    Il connettore PrestaShop vuole il modulo **connettore e-commerce** della licenza digitale, sul PC dove gira
    FacileToWeb: vedi [Licenza](../utility/gestione-licenza.md).

## Il collegamento

Sul negozio va abilitato il **webservice** di PrestaShop e creata una chiave,
con i permessi sulle risorse che Facile scrive (clienti, indirizzi, gruppi,
marchi, fornitori, categorie, prodotti, giacenze, prezzi specifici, immagini) e
sugli ordini.

!!! warning "Solo collegamento non cifrato"

    Il connettore si collega al negozio in `http` sulla porta 80: non c'è modo
    di usare `https`. La chiave del webservice viaggia quindi in chiaro. Tienine
    conto nella configurazione del negozio.

## Il file di configurazione

Oltre alle sezioni comuni descritte in [E-commerce](index.md#il-file-di-configurazione):

| Sezione | Chiave | Predefinito | Descrizione |
|---|---|---|---|
| `[COMMAND]` | `interval` | 0 | Il periodo da considerare, vedi più sotto. |
| `[ECOMMERCE]` | `web_host` | — | L'indirizzo del negozio. Obbligatorio. |
| `[ECOMMERCE]` | `api_path` | — | Il percorso del webservice, di solito `api`. Obbligatorio. |
| `[ECOMMERCE]` | `token` | — | La chiave del webservice. Obbligatoria. |
| `[ECOMMERCE]` | `listino` | 1 | Il listino del prezzo base dei prodotti. |
| `[ECOMMERCE]` | `euro` | 1 | La valuta euro sul negozio. |
| `[ECOMMERCE]` | `iva_22`, `iva_10`, `iva_04` | 1, 2, 3 | La regola fiscale del negozio per ciascuna aliquota. |
| `[ECOMMERCE]` | `deposito` | il deposito attivo della ditta | Il deposito da cui si prende l'ubicazione dell'articolo. |
| `[TAXONOMIES]` | `parent_id` | 1 | La categoria del negozio sotto cui creare le tassonomie. |
| `[TAXONOMIES]` | `root` | 1 | Se le tassonomie sono categorie principali. |
| `[TAXONOMIES]` | `home_id` | 0 | Se diverso da 0, una tassonomia non ancora sul negozio viene collegata a questa categoria invece di essere creata. |
| `[TAXONOMIES]` | `category_default` | 0 | La categoria predefinita dei prodotti che non hanno tassonomie. |
| `[OPTION]` | `exp_clienti` | 0 | `1` per mandare al negozio anche clienti e indirizzi. |
| `[DEBUG]` | `log_avanzamento`, `log_xml_before`, `log_xml_after` | 0 | Per l'assistenza: avanzamento nel registro e scambi salvati nella cartella `log`. |

Dalla [ditta](../anagrafiche/ditte.md), scheda **E-Commerce**, il connettore usa
anche il registro degli ordini, la categoria economica dei clienti nuovi e il
listino.

### Il periodo considerato

Le due operazioni lavorano solo su quello che è cambiato nel periodo indicato
da `interval`:

| `interval` | Periodo |
|---|---|
| `0` | Dall'ultima esecuzione riuscita, con un'ora e dieci minuti di margine. La prima volta: tutto per l'invio, dal 1° gennaio per gli ordini. |
| `1` | Da oggi |
| `2` | Gli ultimi 7 giorni |
| `3` | Gli ultimi 31 giorni |
| `4` | Dal 1° gennaio |
| `5` | Tutto |

L'ultima esecuzione si considera riuscita solo se tutto è andato a buon fine;
altrimenti al giro dopo si riparte dalla stessa data.

## L'invio al negozio (900)

Un'unica operazione manda, in quest'ordine, tutto quello che è cambiato:

1. **Gruppi:** i listini diventano gruppi di clienti.
2. **Clienti e indirizzi**, solo con `exp_clienti = 1`. Si mandano i clienti con
   un'email valida; un cliente cessato viene disattivato. Le destinazioni
   diverse diventano indirizzi del cliente.
3. **Marchi** e **fornitori**.
4. **Categorie:** le tassonomie e i loro elementi.
5. **Prodotti**, cioè gli articoli con **Includi WEB** o già sul negozio, con la
   loro **giacenza**:
    - nome, descrizioni e meta dai testi di [Impostazione Dati Web](../anagrafiche/impostazione-dati-web.md);
    - prezzo del listino `listino`, al netto dell'IVA; prezzo d'acquisto;
      regola fiscale secondo l'aliquota;
    - codice EAN dal codice articolo o dal primo codice a barre di 8 o 13 cifre;
    - attivo e acquistabile secondo **Includi WEB**; prezzo nascosto con
      **Nascondi Prezzo WEB**;
    - *nuovo* per 60 giorni dalla creazione;
    - categorie dalle tassonomie dell'articolo;
    - quantità: la disponibilità nei depositi pubblicati, arrotondata per eccesso.
6. **Prezzi specifici:** per ogni listino, il prezzo e lo sconto rispetto al
   netto. Un prezzo con netto a zero viene tolto dal negozio.
7. **Articoli collegati**.
8. **Immagini** degli articoli pubblicati.

Nella versione di Facile con le taglie e i colori si mandano anche taglie,
colori e combinazioni.

Se un singolo elemento viene rifiutato dal negozio, il registro lo riporta e
l'elemento viene ritentato al giro successivo; un errore di altro tipo
interrompe l'invio.

## Gli ordini (901)

- **Quali ordini:** quelli modificati sul negozio nel periodo indicato, di
  qualsiasi stato, non già importati.
- **Documento:** un ordine cliente sul registro degli ordini web della ditta,
  con il riferimento *ORDINE WEB N. … (…) del …*.
- **Cliente:** si cerca quello collegato al cliente del negozio, poi per email;
  se non c'è viene creato con i dati dell'indirizzo di fatturazione e il
  listino del suo gruppo. Un indirizzo di consegna diverso diventa una
  destinazione del cliente.
- **Righe:** l'articolo si ritrova dal suo codice; se non esiste la riga entra
  come descrittiva, con il codice e l'IVA predefinita della ditta. Seguono le
  righe di sconto, spese di trasporto e confezionamento.

<!-- DA VERIFICARE: la destinazione di consegna creata dall'importazione non viene collegata all'ordine (resta quella del titolare) -->

## Passare al connettore nuovo (PrestaShop 8.2 e 9)

Per i negozi **PrestaShop 8.2 e 9** c'è un connettore nuovo, con operazioni
separate per ogni area: configurazione (**961**), abbinamento (**962**),
catalogo, immagini, giacenze, prezzi, clienti, ordini e stato degli ordini
(**963**-**969**). Il vecchio connettore (900, 901) e il nuovo **non devono
girare insieme sullo stesso negozio**.

!!! warning "Non lasciare attivo il vecchio connettore"

    I due connettori ricordano ciascuno per conto proprio che cosa hanno mandato
    al negozio. Se restano pianificati insieme, ognuno crea gli oggetti che non
    trova nei suoi collegamenti, e il negozio si riempie di **doppioni**
    (categorie, marchi, prodotti, clienti), e riscrive quelli mandati
    dall'altro (**sovrascritture** di nomi, prezzi e giacenze). Anche gli ordini
    entrerebbero due volte in Facile, una per connettore.

Chi usa il vecchio connettore passa al nuovo così:

1. Togli dalla pianificazione le operazioni **900** e **901** e controlla che
   non stiano girando.
2. Prepara i file di configurazione del connettore nuovo e lancia la
   configurazione (**961**). Se nella stessa cartella `cfg` c'è ancora un file
   del vecchio connettore per lo stesso negozio, il registro della 961 lo
   segnala: verifica che non sia più pianificato.
3. Lancia l'abbinamento (**962**) **una volta** con `abbina_vecchio = 1` nella
   sezione `[PRESTASHOP]`: i collegamenti del vecchio connettore che il
   negozio conferma vengono copiati in quelli del nuovo.
4. Rimetti `abbina_vecchio = 0` (o togli la chiave) e lancia di nuovo la
   **962**, che collega i prodotti per codice ed EAN. È la 962 di tutti i
   giorni.
5. Pianifica le operazioni **963**-**969**. Al primo giro rimandano al negozio
   tutto quello che è stato collegato al passo 3 e 4.

### Le chiavi del vecchio connettore (`abbina_vecchio`)

Il vecchio connettore scriveva in Facile, su ogni cliente, destinazione,
listino, marchio, fornitore, tassonomia, articolo, prezzo e immagine, il numero
che l'oggetto ha sul negozio. Gli stessi campi li usano anche altri connettori,
per esempio quello di [WooCommerce](woocommerce.md): un numero scritto da un
altro negozio può corrispondere per caso a un oggetto diverso di questo. Per
questo un collegamento si copia solo se l'oggetto c'è ancora sul negozio
**e** gli corrisponde:

| Oggetto | Deve corrispondere |
|---|---|
| Gruppo, colore, taglia, categoria, marchio, fornitore | Il nome, senza badare a maiuscole e spazi (per i fornitori anche la ragione sociale) |
| Cliente | L'email |
| Indirizzo di un cliente o di una destinazione | Deve appartenere all'account del negozio collegato a quel cliente |
| Prodotto | Il riferimento (*reference*) è il codice dell'articolo |
| Combinazione | È del prodotto collegato all'articolo e il riferimento o l'EAN sono quelli della taglia e del colore |
| Prezzo specifico | È del prodotto collegato all'articolo |
| Immagine | È del prodotto collegato all'articolo |

| Sezione | Chiave | Predefinito | Descrizione |
|---|---|---|---|
| `[PRESTASHOP]` | `abbina_vecchio` | 0 | `0`: i collegamenti del vecchio connettore non si copiano. `1`: si copiano **una volta sola**: quando la copia è finita per intero, Facile se lo segna e ai giri seguenti la salta, anche con la chiave a 1. `2`: si rifà la copia anche se è già stata fatta. |

Se il negozio non risponde, o non si riesce a leggere o a verificare tutto, la
copia non si considera fatta e si ripete al giro dopo. I collegamenti già
copiati restano e non si duplicano.

I collegamenti **non copiati**, con il motivo, finiscono nel file
`log\prestashop_non_abbinati.csv`, nelle righe che iniziano con `vecchio`, insieme
ai prodotti del negozio che la 962 non riesce ad abbinare per codice. La
colonna `reference` di quelle righe riporta l'oggetto di Facile: il codice, oppure
una lettera seguita dal codice (`C` cliente, `D` destinazione, `T` tassonomia,
`X` elemento di tassonomia).

## Ripartire da capo: l'operazione 899

L'operazione **899** cancella in Facile tutti i collegamenti con il negozio —
clienti, destinazioni, tassonomie, articoli, listini, immagini, marchi,
fornitori — e segna tutto come modificato. Non tocca il negozio.

!!! warning "Dopo l'899 il negozio si ripopola"

    Al primo invio successivo Facile non riconosce più niente di quello che è
    sul negozio e ricrea tutto. Si usa solo quando il negozio è stato svuotato,
    o se ne sta collegando uno nuovo.

## Messaggi del registro

| Riga del registro | Che cosa significa |
|---|---|
| `Inizio Esportazione …` / `Fine Esportazione … - POST … - PUT … - DELETE … - ERROR … - SKIP … - TOTAL …` | Inizio e riepilogo di ogni parte dell'invio: elementi creati, aggiornati, tolti, in errore e saltati. |
| `POST -> Response Status Code = …` (anche `PUT`, `DELETE`), seguita da `XML Response` | Il negozio ha rifiutato un elemento; le righe seguenti dicono quale (`Cod. Articolo : …`, `Cod. Cliente : …` e simili) e perché. |
| `Carico Ordine …` | Un ordine sta entrando. |
| `Salto Ordine … (già trovato in archivio)` | L'ordine era già stato importato. |
| `Salto Ordine … (Anno ordine diverso da anno attivo)` | L'ordine è di un altro anno. |
| `xml.FindChild("…"); return NULL pointer!` | Nella risposta del negozio manca un dato atteso. |

Messaggi del passaggio al connettore nuovo (961 e 962):

| Riga del registro | Che cosa significa |
|---|---|
| `ATTENZIONE: … e' un ini del connettore vecchio (operation …, archivio …) per lo stesso negozio (…). Se e' ancora pianificato va fermato prima di usare il connettore nuovo: i due scriverebbero gli stessi oggetti sul negozio (doppioni e sovrascritture)` | Nella cartella `cfg` c'è un file del vecchio connettore per questo negozio. Toglilo dalla pianificazione: vedi [Passare al connettore nuovo](#passare-al-connettore-nuovo-prestashop-82-e-9). |
| `Abbinamento dal connettore vecchio non richiesto ([PRESTASHOP] abbina_vecchio = 0)` | La copia dei collegamenti del vecchio connettore è spenta: è la 962 di tutti i giorni. |
| `Abbinamento dal connettore vecchio fatto: copiati … collegamenti. Non si ripete ai prossimi giri (…)` | La copia è finita per intero e non si ripeterà. |
| `Abbinamento dal connettore vecchio gia' fatto il …: non si ripete. Per rifarlo impostare [PRESTASHOP] abbina_vecchio = 2` | La copia era già stata fatta: rimetti `abbina_vecchio = 0`, o `2` se vuoi davvero rifarla. |
| `Abbinamento dal connettore vecchio ripetuto ([PRESTASHOP] abbina_vecchio = 2; fatto l'ultima volta il …)` | La copia si rifà perché la chiave vale 2. Dopo, rimettila a 0. |
| `Abbinamento dal connettore vecchio non completo (… sorgenti non lette o non verificate sul negozio): si ripete al prossimo giro` | Una parte dei collegamenti non si è potuta leggere o verificare: la copia si ripete al giro dopo. Le righe precedenti del registro dicono quale. |
| `Abbinamento dal connettore vecchio interrotto: si ripete al prossimo giro` | Il negozio ha smesso di rispondere durante la copia. |
| `Vecchio connettore, …: … con id, … gia' collegati, … copiati, … non sul negozio, … non copiati` | Il riepilogo per ogni tipo di oggetto; i non copiati sono nel file `prestashop_non_abbinati.csv` con il motivo. |
| `Non abbinati, doppioni e collegamenti del connettore vecchio non copiati, con il motivo, in …` | Dove trovare il file con i motivi. |

## Vedi anche

- [E-commerce](index.md)
- [Impostazione Dati Web](../anagrafiche/impostazione-dati-web.md)
- [Ditte](../anagrafiche/ditte.md)
