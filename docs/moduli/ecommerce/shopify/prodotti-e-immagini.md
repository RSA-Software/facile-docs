---
title: Prodotti e immagini su Shopify
description: Quali articoli di Facile diventano prodotti Shopify, con quali dati, come nascono le collezioni dalle tassonomie e come si inviano le fotografie.
modulo: E-commerce ▸ Shopify
---

# Prodotti e immagini

L'operazione **984** crea e aggiorna sul negozio i prodotti e le collezioni;
l'operazione **985** invia le fotografie. Tutte e due mandano solo quello che
è nuovo o cambiato dall'ultimo invio. Per un negozio che, dopo la creazione,
gestisce i prodotti a mano c'è l'operazione **978**, che
[crea solo i prodotti nuovi](#solo-i-prodotti-nuovi-978) e poi non li tocca più.

!!! info "In sintesi"

    - **Operazioni:** 984 prodotti e collezioni, 985 immagini, 978 solo i
      prodotti nuovi
    - **Si pubblica:** l'articolo con **Includi WEB** attivo
    - **Si toglie dal sito:** togliendo **Includi WEB** — il prodotto passa
      in bozza, non viene cancellato

---

## Quali articoli vanno sul negozio

La 984 considera:

- gli articoli con **Includi WEB** attivo che non sono ancora sul negozio:
  li **crea**;
- gli articoli già collegati a un prodotto, che **aggiorna** quando è
  cambiato qualcosa dall'ultimo invio.

Un articolo viene rimandato quando:

- è stato modificato in Facile;
- è stata modificata la descrizione del suo **marchio**, della sua
  **stagione**, del suo **reparto** o della sua **categoria merceologica**;
- nella versione taglie e colori, ha una taglia o un colore nuovi;
- hai cambiato nel file di configurazione il modo di compilare il tipo di
  prodotto, l'elenco delle sigle o la nazione dei testi (vedi più sotto): in
  quel caso si rimandano **tutti** i prodotti, una volta.

Un articolo collegato a cui togli **Includi WEB** resta sul negozio ma passa
**in bozza**: i clienti non lo vedono più, e lo storico degli ordini non si
perde.

## Che cosa si invia

| Sul negozio | Da Facile |
|---|---|
| **Titolo** | **Web Nome**; se è vuoto, le due righe di descrizione dell'articolo. |
| **Descrizione** | **Web Des. Estesa**; se è vuota, **Web Des. Breve**; se sono vuote tutte e due, il titolo. Un testo già formattato si invia così com'è; un testo semplice mantiene gli a capo. |
| **Fornitore** | Il marchio dell'articolo. |
| **Stato** | *Attivo* con **Includi WEB**, *Bozza* senza. |
| **Tipo di prodotto** | La categoria merceologica, se lo chiedi (vedi [Tipo di prodotto](#tipo-di-prodotto)). |
| **SKU** | Il codice dell'articolo. Per le taglie e colori, un codice EAN-13 (vedi [Taglie e colori](#taglie-e-colori)). |
| **Peso** | Il peso dell'articolo, convertito in chilogrammi dalla sua unità di misura (grammi, ettogrammi, quintali, tonnellate). |
| **Giacenza** | Il prodotto viene impostato per tenere conto delle quantità; le quantità le manda l'operazione [giacenze](giacenze-e-prezzi.md). |
| **Prezzo** | Solo quando il prodotto viene **creato**. Da lì in avanti lo aggiorna l'operazione [prezzi](giacenze-e-prezzi.md#i-prezzi). |
| **Collezioni** | Le tassonomie dell'articolo (vedi [Le collezioni](#le-collezioni)). |
| Campi aggiuntivi **facile.codice**, **facile.categoria**, **facile.reparto**, **facile.stagione** | Il codice dell'articolo e le descrizioni di categoria merceologica, reparto e stagione. Il tema del negozio li può mostrare o usare nei filtri. |

### La nazione dei testi

In [Impostazione Dati Web](../../anagrafiche/impostazione-dati-web.md) nome e
descrizioni per il sito sono legati a una **nazione**, così lo stesso articolo
può avere testi diversi per ogni mercato. Sul negozio vanno i testi della
nazione indicata nella chiave `nazione`; se la chiave è vuota, quelli scritti
senza nazione. Un articolo che non ha testi per quella nazione prende come
titolo le due righe di descrizione dell'anagrafica.

### Le descrizioni in forma leggibile

In Facile categorie merceologiche, reparti e stagioni sono scritti in
maiuscolo. Sul negozio arrivano in forma leggibile:

| In Facile | Sul negozio |
|---|---|
| STRUMENTI DI SCRITTURA | Strumenti di Scrittura |
| ABBIGLIAMENTO DELL'UOMO | Abbigliamento dell'Uomo |
| T-SHIRT | T-Shirt |
| TAGLIA XL | Taglia XL |
| 25X35 | 25X35 |

Le regole:

- ogni parola comincia con la maiuscola e prosegue in minuscolo;
- articoli, preposizioni e congiunzioni (*di*, *da*, *e*, *della*, *per*…)
  restano minuscoli, salvo all'inizio;
- le sigle senza vocali (XL, PVC) e le parole con delle cifre (3D, 25X35)
  restano come sono;
- un testo che contiene già delle minuscole non viene toccato: chi l'ha
  scritto così l'ha fatto apposta.

Una sigla con delle vocali, come **USB** o **LED**, diventerebbe «Usb» o
«Led»: elencala nella chiave `sigle` del file di configurazione e resterà
maiuscola.

### Tipo di prodotto

Con `tipo_prodotto = 1` la categoria merceologica dell'articolo, in forma
leggibile, diventa anche il **tipo di prodotto** di Shopify, che il negozio
usa per filtri, ricerche e collezioni automatiche.

- Se l'articolo non ha la categoria merceologica, il tipo resta quello
  impostato sul negozio.
- Con `tipo_prodotto = 0` Facile non tocca il tipo di prodotto, che puoi
  gestire a mano sul negozio.

## Le collezioni

Le collezioni del negozio nascono dalle **tassonomie** di Facile, quelle che
si spuntano in [Impostazione Dati Web](../../anagrafiche/impostazione-dati-web.md#le-tassonomie):

- ogni tassonomia e ogni suo elemento diventano una collezione, con lo stesso
  nome;
- un prodotto entra nella collezione dell'elemento spuntato, in quelle degli
  elementi che lo contengono e in quella della tassonomia;
- una tassonomia o un elemento rinominati aggiornano la collezione;
- un elemento segnato come **Disabilitata** toglie la sua collezione dal
  negozio. La casella si trova in FacileNext, nella finestra di modifica
  dell'elemento della tassonomia; in Facile non c'è, e nemmeno per le
  tassonomie principali;
- togliere a un articolo la spunta di una tassonomia, in
  [Impostazione Dati Web](../../anagrafiche/impostazione-dati-web.md#le-tassonomie),
  lo fa uscire dalla collezione al giro successivo.

Le collezioni nuove vengono pubblicate sul canale indicato nella
configurazione, come i prodotti nuovi.

Le **collezioni create a mano** sul negozio restano: Facile aggiunge e toglie
solo le collezioni che vengono dalle sue tassonomie.

Prima di creare una collezione, Facile cerca sul negozio una collezione con lo
**stesso titolo**, senza badare alle maiuscole. Se ce n'è una sola, e non è già
collegata a un'altra tassonomia o a un altro elemento, la collega invece di
crearne un'altra. Da quel momento è una collezione di Facile: segue i
cambiamenti della tassonomia, e se l'elemento viene disabilitato viene tolta
dal negozio. Se ci sono più collezioni con lo stesso titolo, Facile ne crea una
nuova e lo scrive nel registro.

## Taglie e colori

Nella versione di Facile con le taglie e colori, un articolo a taglie
diventa **un solo prodotto con una variante per ogni combinazione** di
taglia e colore:

- si pubblicano le combinazioni che hanno movimenti nei depositi indicati in
  `depositi_disp`;
- le due opzioni del prodotto si chiamano *Taglia* e *Colore*, oppure come
  indicato nella sezione `[TAGLIECOL]`;
- lo **SKU** di ogni variante è un codice EAN-13 formato dal codice
  dell'articolo, dalla taglia e dal colore, più la cifra di controllo; per
  questo il codice dell'articolo deve essere di **6 cifre**;
- il **codice a barre** della variante è quello registrato in Facile per la
  combinazione, oppure lo stesso SKU;
- quando nasce una taglia o un colore nuovi, il prodotto viene rimandato con
  la variante in più; le combinazioni che non ci sono più vengono tolte.

Un articolo a taglie con un codice che non è di 6 cifre, o senza nessuna
combinazione pubblicabile, non viene inviato e il registro lo dice.

## Prodotti cancellati sul negozio

Con `verifica_spariti = 1` (il valore predefinito), a ogni giro la 984
controlla che prodotti e collezioni collegati esistano ancora sul negozio.
Quelli cancellati a mano vengono **ricreati**, finché in Facile l'articolo
resta pubblicabile. Il controllo costa poco, una richiesta ogni 250 oggetti.

## Le immagini

L'operazione **985** manda sul negozio le fotografie degli articoli
collegati:

- si inviano le immagini a grandezza piena dell'articolo, non le miniature;
- ogni immagine viene ridimensionata a **1024 pixel** sul lato più lungo e
  convertita in JPEG;
- quando un'immagine di un articolo cambia, la galleria del prodotto viene
  rifatta per intero, nell'ordine delle immagini di Facile;
- le fotografie aggiunte a mano sul negozio restano.

È l'operazione più lenta: conviene farla girare a intervalli lunghi, per
esempio una volta al giorno (vedi [Esecuzione continua](ciclo.md)).

## Solo i prodotti nuovi (978)

Alcuni negozi usano Facile solo per **caricare** i prodotti: una volta sul
negozio, testi, fotografie e collezioni si sistemano a mano su Shopify e
Facile non li deve più toccare. Per loro c'è l'operazione **978**, al posto
della 984 e della 985.

La 978 prende gli articoli con **Includi WEB** attivo che non sono mai stati
sul negozio e, per ciascuno:

1. crea le collezioni che gli servono e che sul negozio non ci sono ancora;
2. crea il prodotto con gli stessi dati della 984: titolo, descrizione,
   marchio, peso, collezioni, campi aggiuntivi, varianti di taglia e colore e
   prezzo iniziale;
3. invia le fotografie, come la 985.

Da lì in avanti il prodotto non viene più toccato: le modifiche all'articolo
in Facile, le immagini cambiate e le taglie o i colori nuovi non arrivano sul
negozio. Restano invece attive, se le accendi, le operazioni
[giacenze e prezzi](giacenze-e-prezzi.md): se anche i prezzi li gestisci a
mano sul negozio, lascia spenta quella dei prezzi.

Rispetto alla 984 cambiano anche questi casi:

- un **prodotto cancellato** a mano sul negozio resta cancellato: la 978 non
  lo ricrea;
- una **collezione cancellata** a mano sul negozio non viene ricreata: gli
  articoli nuovi che ne farebbero parte nascono senza, e il registro lo dice;
- le collezioni che ci sono già non vengono rinominate né tolte, nemmeno se
  in Facile l'elemento della tassonomia è stato rinominato o disabilitato.
  Un articolo nuovo non entra nella collezione di un elemento disabilitato;
- se le fotografie non arrivano, per esempio per un problema di rete, il
  prodotto resta creato e le fotografie si riprovano al lancio successivo,
  finché non vanno.

!!! warning "Non lanciare la 984 e la 985 sullo stesso negozio"

    La 984 aggiorna i prodotti già sul negozio e riscrive testi e collezioni;
    la 985 rifà le gallerie delle fotografie cambiate in Facile. Su un
    negozio gestito a mano cancellerebbero il lavoro fatto sul negozio.
    Nell'[esecuzione continua](ciclo.md) accendi `prodotti_nuovi` e lascia
    `prodotti` e `immagini` a `0`.

## Shopify e WooCommerce sullo stesso archivio

Lo stesso archivio di Facile può alimentare insieme un negozio Shopify e un
negozio [WooCommerce](../woocommerce.md). Ciascun connettore ricorda per conto
suo che cosa ha già inviato. Un articolo modificato in Facile arriva quindi su
tutti e due i negozi, qualunque dei due giri per primo.

Tieni presente che:

- la casella **Includi WEB** è una sola: un articolo pubblicato va su tutti e
  due i negozi;
- quando WooCommerce invia un articolo, un'immagine o una categoria, Shopify
  li rimanda una volta anche se non sono cambiati. Per un'immagine vuol dire
  rifare la galleria del prodotto;
- per lo stesso motivo, dopo che WooCommerce ha aggiornato un marchio, una
  stagione o un reparto, Shopify rimanda una volta i prodotti che lo usano;
- listino, depositi e pagamenti si scelgono nel file di configurazione di
  ciascun connettore, quindi possono essere diversi per i due negozi;
- per gli ordini conviene usare un **registro** diverso per ciascun negozio,
  così sai sempre da quale sito arriva un ordine;
- un cliente che compra sui due negozi con la stessa email diventa un solo
  cliente in Facile.

Il primo giro di prodotti o immagini dopo l'aggiornamento del connettore
prende nota di ciò che Shopify ha già ricevuto, e lo scrive nel registro.
Non rimanda il catalogo: parte solo ciò che era già in attesa.

## Messaggi principali

| Riga del registro | Che cosa significa |
|---|---|
| `Prodotti da inviare: N` | Quanti articoli sono nuovi o cambiati in questo giro. |
| `Fine sincronizzazione prodotti Shopify: articoli N - nuovi N - aggiornati N - errori N` | Il riepilogo del giro. |
| `Formato dei prodotti cambiato (...): N prodotti collegati da rimandare` | Hai cambiato `tipo_prodotto`, `sigle` o `nazione`: tutti i prodotti si rimandano una volta. |
| `Delta Shopify separato da WooCommerce: prodotti N, immagini N, categorie N gia' inviati` | Compare una volta sola, al primo giro dopo l'aggiornamento del connettore: quanti elementi risultavano già sul negozio e non verranno rimandati. Vedi [Shopify e WooCommerce sullo stesso archivio](#shopify-e-woocommerce-sullo-stesso-archivio). |
| `Articolo ... a taglie e colori senza combinazioni pubblicabili: non inviato` | Nessuna combinazione di taglia e colore ha movimenti nei depositi pubblicati. |
| `Articolo ...: il codice non da' uno SKU EAN-13 di variante (servono 6 cifre): non inviato` | Il codice dell'articolo a taglie non è di 6 cifre. |
| `Articolo ...: il prodotto ... non c'e' piu' su Shopify, lo si ricrea` | Il prodotto era stato cancellato sul negozio. |
| `Fine sincronizzazione immagini Shopify: articoli N - immagini N - errori N` | Il riepilogo delle immagini. |
| `Articolo ...: immagine formato N illeggibile, saltata` | Un'immagine dell'articolo è danneggiata: ricaricala in Facile. |
| `Prodotti nuovi da creare: N` | La 978: quanti articoli pubblicabili non sono ancora sul negozio. |
| `Fine creazione prodotti nuovi Shopify: articoli N - creati N - collezioni nuove N - gallerie N (immagini N) - errori N` | Il riepilogo della 978. |
| `Collezione ... cancellata sul negozio: non si ricrea, gli articoli nuovi nascono senza` | La 978 ha trovato cancellata sul negozio una collezione che serviva a un articolo nuovo. |
| `Articolo ...: il prodotto e' stato cancellato sul negozio, le immagini non si inviano` | Il prodotto è stato cancellato prima che le sue fotografie arrivassero: la 978 smette di riprovarle. |

Gli altri messaggi sono in [Messaggi del registro](messaggi.md).

## Vedi anche

- [Impostazione Dati Web](../../anagrafiche/impostazione-dati-web.md)
- [Marchi](../../magazzino/marchi.md), [Stagioni](../../magazzino/stagioni.md),
  [Reparti](../../magazzino/reparti.md),
  [Categorie merceologiche](../../magazzino/categorie-merceologiche.md)
- [Giacenze e prezzi](giacenze-e-prezzi.md)
- [Il file di configurazione](configurazione.md)
