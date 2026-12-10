---
title: Connettore WooCommerce
description: Come Facile scambia ordini, stato degli ordini, giacenze, prezzi, prezzi all'ingrosso, prodotti e immagini con un negozio WooCommerce attraverso FacileToWeb.
modulo: E-commerce
---

# Connettore WooCommerce

Il connettore WooCommerce collega Facile a un negozio **WooCommerce**
(WordPress): manda al negozio categorie, attributi, prodotti, immagini,
giacenze e prezzi, porta in Facile gli ordini dei clienti del sito e comunica
al negozio quali ordini sono stati spediti o annullati, con il numero di
spedizione.

!!! info "In sintesi"

    - **Programma:** [FacileToWeb](index.md), operazioni **930**-**939**
    - **Collegamento:** il sistema di scambio dati REST di WooCommerce, con le chiavi *consumer key* e *consumer secret*
    - **Licenza:** il modulo *connettore e-commerce* della [licenza digitale](../utility/gestione-licenza.md), sul PC dove gira FacileToWeb

---

!!! info "Licenza"

    Il connettore WooCommerce vuole il modulo **connettore e-commerce** della licenza digitale, sul PC dove gira
    FacileToWeb: vedi [Licenza](../utility/gestione-licenza.md).

## Le operazioni

| Numero | Operazione | Direzione | Che cosa fa |
|---|---|---|---|
| 934 | Prodotti | Facile ▸ negozio | Crea categorie e attributi mancanti, crea gli articoli nuovi e aggiorna quelli cambiati. |
| 935 | Immagini | Facile ▸ negozio | Carica nella libreria di WordPress le immagini nuove o cambiate. |
| 932 | Giacenze | Facile ▸ negozio | Manda le disponibilità cambiate. |
| 933 | Prezzi | Facile ▸ negozio | Manda prezzi e promozioni cambiati. |
| 936 | Prezzi all'ingrosso | Facile ▸ negozio | Manda i prezzi del listino ingrosso ai gruppi di clienti professionali. |
| 931 | Azzeramento giacenze | Facile ▸ negozio | Mette a zero e *non disponibile* gli articoli pubblicati che nei depositi indicati non hanno contatori nell'anno. |
| 930 | Ordini | negozio ▸ Facile | Importa gli ordini come ordini cliente. |
| 937 | Stato degli ordini | Facile ▸ negozio | Porta a *completato* gli ordini evasi e ad *annullato* quelli annullati, con il numero di spedizione. |
| 939 | Abbinamento | negozio ▸ Facile | Collega agli articoli i prodotti e le varianti che ci sono già sul negozio: vedi [Il catalogo già sul negozio](#il-catalogo-gia-sul-negozio-939). |
| 938 | Esecuzione continua | — | Fa le operazioni scelte una dopo l'altra, a giri, senza fermarsi: vedi [L'esecuzione continua](#lesecuzione-continua-938). |

Ogni operazione ha il suo file di configurazione con il numero in `operation`,
e si pianifica come descritto in [E-commerce](index.md#come-si-avvia).

## Il collegamento

Sul negozio va creata una **chiave del sistema di scambio dati** di
WooCommerce, con permessi di lettura e scrittura: *consumer key* e *consumer
secret* vanno nelle chiavi `api_key` e `api_secret`. Il percorso è di solito
`wp-json/wc/v3`.

- Le **immagini** si caricano nella libreria di WordPress (`wp-json/wp/v2`):
  servono un utente di WordPress con i permessi sui media e una sua *password
  applicazione* (in WordPress: *Utenti ▸ Profilo ▸ Password applicazione*).
  WordPress la consente solo su un sito in https. Si indicano con `api_path_media`,
  `utente_media` e `password_media`, oppure, in un file usato solo per la 935,
  con `api_path`, `api_key` e `api_secret`.
- I **prezzi all'ingrosso** usano il percorso `wp-json/wholesale/v1` di
  un'estensione per la vendita all'ingrosso, che va installata sul negozio.

<!-- DA VERIFICARE: quale estensione del negozio espone wp-json/wholesale/v1 -->

## Il file di configurazione

Un file di esempio completo, commentato riga per riga e pronto per
l'[esecuzione continua](#lesecuzione-continua-938), si scarica qui:
per una sola operazione basta cambiare `operation`.

[:material-download: Scarica woocommerce.ini](../../assets/modelli/woocommerce.ini){ .md-button download="woocommerce.ini" }

Oltre alle sezioni comuni descritte in [E-commerce](index.md#il-file-di-configurazione):

| Sezione | Chiave | Predefinito | Usata da | Descrizione |
|---|---|---|---|---|
| `[ECOMMERCE]` | `web_host` | — | tutte | L'indirizzo del negozio. |
| `[ECOMMERCE]` | `api_path` | — | tutte | Il percorso del sistema di scambio dati, di solito `wp-json/wc/v3`. |
| `[ECOMMERCE]` | `api_key`, `api_secret` | — | tutte | *Consumer key* e *consumer secret*. |
| `[ECOMMERCE]` | `port` | 80 | tutte | La porta del negozio. |
| `[ECOMMERCE]` | `ssl` | 0 | tutte | `1` per il collegamento cifrato (https). |
| `[ECOMMERCE]` | `chiamate_minuto` | 0 | tutte | Il numero massimo di chiamate al minuto verso il negozio; `0` = nessun limite. Vedi [Limitare le chiamate al negozio](index.md#limitare-le-chiamate-al-negozio). |
| `[ECOMMERCE]` | `api_path_media` | il valore di `api_path` | 935 | Il percorso della libreria di WordPress per le immagini, di solito `wp-json/wp/v2`. Con questa chiave e le due seguenti lo stesso file serve anche alle altre operazioni, per esempio nell'[esecuzione continua](#lesecuzione-continua-938). |
| `[ECOMMERCE]` | `utente_media`, `password_media` | i valori di `api_key` e `api_secret` | 935 | L'utente WordPress e la sua *password applicazione* per caricare le immagini. |
| `[ECOMMERCE]` | `on_url` | 0 | 931-937 | `1` per passare le chiavi nell'indirizzo invece che con la firma della richiesta (solo con `https`). |
| `[ECOMMERCE]` | `depositi_disp` | 1 | 931, 932 | I depositi sommati per la disponibilità, separati da virgole. |
| `[ECOMMERCE]` | `listino_uff` | 1 | 933, 934 | Il listino del prezzo pieno. |
| `[ECOMMERCE]` | `listino_web` | 1 | 933 | Il listino del prezzo di vendita. |
| `[ECOMMERCE]` | `listino_ing` | 1 | 936 | Il listino all'ingrosso. |
| `[ECOMMERCE]` | `b2b_id` | 0 | 933 | Il gruppo di clienti di un'estensione B2B: con un valore diverso da 0 i prezzi vanno a quel gruppo. |
| `[ECOMMERCE]` | `deposito` | il deposito attivo della ditta | 930, 933 | Il deposito delle righe degli ordini e delle promozioni. |
| `[ECOMMERCE]` | `registro` | vuoto | 930 | Il registro degli ordini importati. |
| `[ECOMMERCE]` | `pagamento`, `cateco` | 0 | 930 | Pagamento e categoria economica dei clienti **nuovi**. Quelli che ci sono già li tengono. |
| `[ECOMMERCE]` | `valuta` | `EUR` | 930 | La valuta degli ordini da importare. Un ordine in un'altra valuta non entra e va inserito a mano. |
| `[ARTICOLI]` | `cod_buono_sco`, `cod_spese_tra` | — | 930 | Gli articoli delle righe di sconto e commissioni e di quelle delle spese di trasporto. Se mancano si usano gli articoli `SCONTO` e `TRASPORTO`. |
| `[ARTICOLI]` | `cod_spese` | — | 930 | L'articolo delle spese e commissioni di pagamento **in positivo**, per esempio il contributo PayPal o il supplemento del contrassegno. Se manca si usa l'articolo `SPESE`, poi `cod_contanti`, poi l'articolo dello sconto. |
| `[ARTICOLI]` | `cod_contanti` | — | 930 | Come `cod_spese`, che lo sostituisce: vale solo se non ci sono né `cod_spese` né l'articolo `SPESE`. |
| `[CICLO]` | `pausa`, `exit` e una chiave per operazione | — | 938 | Vedi [L'esecuzione continua](#lesecuzione-continua-938). |
| `[STATO]` | `ultimo_import` | — | 930 | Data e ora dell'ultima importazione riuscita. **La scrive Facile**: serve a `interval = 0`. |
| `[OPTIONS]` | `GRUPPO_0000` … `GRUPPO_0099` | — | 936 | I nomi dei gruppi all'ingrosso sul negozio. |
| `[OPTIONS]` | `tags` | 0 | 934 | Diverso da 0: le stagioni diventano tag del prodotto. |
| `[OPTIONS]` | `backorders` | `no` | 934 | Se accettare ordini di articoli esauriti: `yes`, `notify` o `no`. |
| `[STATI]` | *stato dell'ordine* | 0 | 930 | `1` per importare gli ordini in quello stato (per esempio `processing = 1`). |
| `[PAGAMENTI]` | `pag_` + *metodo di pagamento* | 0 | 930 | Il pagamento di Facile per quel metodo, per esempio `pag_bacs`. |
| `[COMMAND]` | `interval` | 0 | 930 | Il periodo degli ordini da rileggere, vedi più sotto. |
| `[STATO_ORDINI]` | `evaso`, `annullato` | 0 | 937 | `1` per comunicare al negozio gli ordini evasi, e gli ordini annullati. |
| `[STATO_ORDINI]` | `stato_evaso`, `stato_annullato` | `completed`, `cancelled` | 937 | Lo stato da dare sul negozio all'ordine evaso e a quello annullato. |
| `[STATO_ORDINI]` | `nota_spedizione` | *Il tuo ordine è stato spedito. Numero di spedizione: {numero}* | 937 | Il testo della nota per il cliente con il numero di spedizione; `{numero}` diventa il numero. Con la chiave vuota la nota non si manda. |
| `[STATO_ORDINI]` | `meta_numero` | vuoto | 937 | I nomi dei campi aggiuntivi dell'ordine in cui scrivere anche il numero di spedizione, separati da virgole. |
| `[STATO_ORDINI]` | `giorni_numero_spedizione` | 30 | 937 | Per quanti giorni, dopo la spedizione, si cerca ancora il numero se non c'era (0 = non si aspetta). |
| `[STATO_ORDINI]` | `ordini_dal` | vuoto | 937 | Una data `AAAA-MM-GG`: si comunicano anche gli ordini evasi o annullati prima del primo avvio, purché abbiano la data da quel giorno in poi. |
| `[DEBUG]` | `log_json`, `log_json_orders`, `log_json_order` | 0 | — | Per l'assistenza: salvano nella cartella `log` le richieste e le risposte. |

## Prodotti, categorie e immagini

- **Categorie e attributi (934):** le tassonomie e i loro elementi diventano
  categorie; marchi, stagioni, reparti e le tabelle aggiuntive diventano
  attributi del prodotto, creati sul negozio se mancano. Se sul negozio c'è già
  una categoria o un valore con lo stesso nome, Facile si collega a quello
  invece di crearne un altro. Una categoria nasce dopo la sua categoria
  superiore, anche quando i codici sono in un altro ordine.
- **Articoli nuovi (934):** si creano gli articoli con **Includi WEB** non
  ancora collegati, con nome, codice, prezzo del listino `listino_uff`, peso in
  chilogrammi e descrizioni, inizialmente *non disponibili*: la quantità arriva
  con l'operazione giacenze. Un articolo senza prezzo nel listino nasce senza
  prezzo, quindi non acquistabile, invece che a 0,00. Se un prodotto con lo
  stesso codice esiste già sul negozio, l'articolo viene collegato a quello e
  riceve i dati di Facile; se il codice è di una variante, l'articolo non si
  collega e il registro lo segnala.
- **Prodotti cancellati sul negozio:** se un prodotto o una variante collegati
  non ci sono più sul negozio, Facile toglie il collegamento e li ricrea al
  successivo invio dei prodotti. Un negozio che non risponde, o che ha
  WooCommerce spento, non fa togliere nessun collegamento.
- **Articoli cambiati (934):** si aggiornano nome, descrizioni, prezzo, peso,
  categorie con tutti i livelli superiori, attributi, codici a barre, articoli
  collegati e alternativi, immagini già caricate. Un articolo che perde
  **Includi WEB** passa in bozza e non disponibile, senza essere cancellato.
- **Immagini (935):** si caricano le immagini a grandezza piena, ridimensionate
  a 1024 pixel e convertite in JPEG. L'aggancio al prodotto lo fa la successiva
  operazione prodotti. Un'immagine cambiata viene tolta dal negozio e ricaricata
  nello stesso giro. Un'immagine che non si riesce a leggere viene saltata e
  segnalata nel registro, e le altre partono lo stesso.

Lo stesso archivio può alimentare anche un negozio Shopify: i due connettori
ricordano ciascuno per conto proprio che cosa hanno inviato, e una modifica in
Facile arriva su tutti e due. Vedi
[Shopify e WooCommerce sullo stesso archivio](shopify/prodotti-e-immagini.md#shopify-e-woocommerce-sullo-stesso-archivio).

## Giacenze e prezzi

- **Giacenze (932):** per gli articoli pubblicati, la somma di
  *esistenza − ordinato clienti − impegnato* nei depositi `depositi_disp`,
  arrotondata per difetto: con 2,6 pezzi il negozio ne vende 2. Si manda solo
  se è diversa da quella del negozio; un prodotto che sul negozio non ha la
  giacenza gestita la riceve da Facile. Con meno di una unità, con
  **Includi WEB** spento o con un [marchio](../magazzino/marchi.md) che ha
  **Stock Ecommerce** impostato a non esporre le giacenze, il prodotto risulta
  non disponibile.
- **Prezzi (933):** il prezzo pieno è il maggiore fra il listino `listino_uff`
  e il listino web. Il prezzo scontato è quello della promozione attiva, con le
  sue date, altrimenti quello del listino web. Un articolo con **Nascondi Prezzo
  WEB** viene mandato senza prezzi. Gli articoli in promozione vengono rimandati
  ogni giorno.
- **Prezzi all'ingrosso (936):** il prezzo del listino `listino_ing`, lo stesso
  per tutti i gruppi elencati in `[OPTIONS]`.

## Gli ordini

| `interval` | Ordini riletti |
|---|---|
| `0` | Modificati dall'ultima importazione riuscita, con un'ora e dieci minuti di margine; la prima volta dal 1° gennaio dell'esercizio |
| `1` | Modificati oggi |
| `2` | Modificati negli ultimi 7 giorni |
| `3` | Modificati negli ultimi 31 giorni |
| `4` | Modificati dal 1° gennaio dell'esercizio |
| `5` | Tutti |

Il periodo guarda l'**ultima modifica** dell'ordine, non la data in cui è
stato fatto. Così entra anche un ordine fatto prima ma passato dopo a uno stato
da importare, per esempio un bonifico pagato il giorno dopo. Gli ordini già in
Facile si riconoscono e si saltano.

Il negozio restituisce gli ordini a pagine di cento: Facile le legge tutte.
Un ordine che non entra non ferma gli altri. In quel caso l'importazione non
si considera riuscita, e con `interval = 0` il giro dopo riparte dalla stessa
data, così l'ordine si riprova.

- **Quali ordini:** quelli negli stati accesi in `[STATI]`, nella valuta di
  `valuta` e non già importati.
- **Anno:** l'ordine va nell'esercizio del suo anno, anche se non è quello
  aperto. Se quell'esercizio non c'è, un ordine di un anno passato va inserito
  a mano. Uno di un anno successivo, quando l'esercizio non è ancora stato
  aperto, si riprova finché l'esercizio non c'è.
- **Tutto o niente:** testata e righe dell'ordine si scrivono insieme. Se
  qualcosa va storto, in Facile non resta un ordine a metà.
- **Cliente:** si cerca il cliente collegato al cliente del negozio, poi per
  email; se non c'è viene creato dai dati di **fatturazione**, come persona
  giuridica se c'è l'azienda. Se esiste, si aggiornano indirizzo, telefono ed
  email, ma restano quelli di Facile il **pagamento**, la **categoria
  economica**, la **ragione sociale di un'azienda** quando l'ordine non la
  riporta, e il collegamento al cliente del negozio quando l'ordine è di un
  ospite. Tutto in maiuscolo.
- **Destinazione:** dall'indirizzo di spedizione; da quello di fatturazione se
  la spedizione è vuota. Se il cliente ha già una destinazione uguale, si usa
  quella.
- **Righe:** l'articolo si ritrova dal codice (SKU); se non esiste la riga entra
  come descrittiva, con lo SKU e l'IVA predefinita della ditta. Il prezzo è
  quello **prima dello sconto**, e lo sconto che il negozio ha applicato
  all'articolo resta **sulla riga**, come sconto in valore: l'importo della
  riga è quello pagato.
- **Sconto:** una riga in negativo sull'articolo `cod_buono_sco` solo per la
  parte dello sconto dell'ordine che il negozio non ha ripartito sugli
  articoli; di norma non c'è. Le commissioni del negozio in negativo entrano
  sullo stesso articolo, ciascuna con il suo nome.
- **Spese di pagamento:** le commissioni in positivo, come il contributo PayPal
  o il supplemento del contrassegno, vanno sull'articolo `cod_spese`, ciascuna
  con il suo nome.
- **Spese di trasporto:** una riga sull'articolo `cod_spese_tra`. Con i prezzi
  IVA esclusa la riga è netta e l'IVA la calcola Facile.

Se nella sezione `[ARTICOLI]` mancano `cod_buono_sco`, `cod_spese_tra` o
`cod_spese`, si usano gli articoli **`SCONTO`**, **`TRASPORTO`** e **`SPESE`**; se
non esistono nemmeno quelli, la riga entra descrittiva con l'IVA predefinita
della ditta, così il totale dell'ordine torna comunque, e il registro lo dice
ordine per ordine. Se le righe non arrivano al totale del negozio, il
registro lo segnala.

!!! warning "Imposta gli articoli di trasporto, sconto e spese prima di importare"

    Una riga descrittiva, cioè senza articolo, resta sull'ordine ma **non passa
    in fattura né nello scontrino**: quando richiami l'ordine con **F6 - Dati**
    dalla [vendita al banco](../vendite/vendita-al-banco.md#fatturare-quello-che-e-sul-banco),
    sul banco arrivano solo le righe con un articolo. Le spese di spedizione
    resterebbero fuori dal documento, e il richiamo lo segnala con
    *«2 righe del documento richiamato non hanno il codice articolo e non sono
    state prese»*.

    Per evitarlo:

    1. In [Anagrafica articoli](../anagrafiche/anagrafica-articoli.md) crea un
       articolo per le spese di trasporto, con l'aliquota IVA con cui le fatturi.
       Se lo chiami `TRASPORTO` non serve altro.
    2. Se preferisci un altro codice, scrivilo nel file `.ini` dell'operazione
       **930**, nella cartella `cfg`:

        ```ini
        [ARTICOLI]
        cod_spese_tra = CODICE_ARTICOLO
        ```

    3. Fai lo stesso per gli sconti, con l'articolo `SCONTO` o con
       `cod_buono_sco`, e per le spese di pagamento come il contributo PayPal,
       con l'articolo `SPESE` o con `cod_spese`.
    4. Al giro successivo controlla il registro dell'operazione: non devono più
       comparire le righe *Per le spese di trasporto non c'e' un articolo…* e
       simili.

    L'impostazione vale per gli ordini importati da quel momento. Sugli ordini
    già in archivio la riga delle spese resta descrittiva: aggiungi le spese
    sul banco a mano, con l'articolo appena creato, prima di emettere la
    fattura o lo scontrino.

## Lo stato degli ordini (937)

L'operazione **937** comunica al negozio che cosa è successo in Facile agli
ordini importati con la **930**:

- un ordine **evaso** passa sul negozio allo stato *completato* (`stato_evaso`),
  con `evaso = 1`;
- un ordine **annullato** passa allo stato *annullato* (`stato_annullato`), con
  `annullato = 1`. WooCommerce rimette la merce in giacenza.

Le email al cliente le manda il negozio, secondo le impostazioni di
WooCommerce (*Impostazioni ▸ Email*): per esempio quella di ordine completato.

**Il numero di spedizione.** È quello scritto nel campo **N. Spedizione** del
piede del [documento](../vendite/documento-di-vendita.md#il-numero-di-spedizione) che evade l'ordine
(DDT, DDT consegnato da terzi, bolla o fattura accompagnatoria); se nessuno lo
ha, quello scritto sull'ordine. Va al negozio:

- in una **nota per il cliente** con il testo di `nota_spedizione`, mandata
  prima dello stato: WooCommerce la invia al cliente per email;
- nei **campi aggiuntivi** dell'ordine indicati in `meta_numero`, se ci sono.
  Servono alle estensioni di tracciamento che leggono un campo di testo: il
  nome del campo lo dà l'estensione installata.

Se l'ordine viene spedito quando il numero non c'è ancora, lo stato parte lo
stesso; il numero si manda ai giri seguenti, appena compare sul documento, per
i giorni di `giorni_numero_spedizione`. Il documento che evade si ritrova dal
riferimento all'ordine che l'evasione scrive sulla sua testata: se la ditta
**salta il riferimento all'ordine cliente**, vale solo il numero scritto
sull'ordine.

**Una volta sola.** Ogni ordine si comunica una volta; un ordine già
completato o annullato sul negozio, per esempio a mano dal pannello, viene
segnato e non si tocca.

**Il primo avvio.** Al primo giro si comunicano solo gli ordini evasi o
annullati **da quel momento in poi**, perché il negozio non riceva in blocco lo
stato degli ordini vecchi. Per comunicare anche quelli di prima, indica in
`ordini_dal` la data da cui partire.

**Ordini da controllare.** Prima di scrivere, Facile rilegge l'ordine sul
negozio e controlla che sia proprio quello importato, con il codice dell'ordine
(*order key*). Se l'ordine di Facile non si può legare con certezza a un ordine
del sito — il riferimento non è il numero di un ordine del negozio, o il
negozio ha sotto quel numero un ordine diverso — non si manda nulla e il
registro lo segnala con una riga che comincia con **ATTENZIONE**: controlla
l'ordine in Facile e, se serve, aggiorna il negozio a mano.

L'operazione guarda gli ordini dell'esercizio aperto e di quello precedente.

## Il catalogo già sul negozio (939)

Se il negozio ha già i suoi prodotti, per esempio caricati a mano o da un altro
programma, lancia l'abbinamento **prima** del primo invio dei prodotti.
Altrimenti la **934** li creerebbe una seconda volta.

L'operazione **939** legge tutti i prodotti del negozio, anche le bozze, e
collega ogni prodotto all'articolo che ha come codice il suo **SKU**, oppure a
quello che ha lo SKU tra i suoi **codici a barre**. Un articolo collegato si
segna da rimandare: al giro successivo la **934** gli manda nome, descrizioni,
categorie, attributi e immagini di Facile, la **932** la giacenza e la **933**
i prezzi.

Con le taglie e i colori collega anche le **varianti**: lo SKU di una
variante è il codice dell'articolo, di 6 cifre, seguito da taglia e colore, con
o senza la cifra di controllo finale.

Prima dei prodotti collega **per nome** anche le categorie e i valori degli
attributi che ci sono già sul negozio, così il primo invio non li crea una
seconda volta. Il confronto non bada a maiuscole, accenti e spazi doppi.

| In Facile | Sul negozio |
|---|---|
| Tassonomie | Categorie di primo livello |
| Elementi delle tassonomie | Categorie sotto la categoria collegata all'elemento superiore (o alla tassonomia) |
| Marchi, stagioni, reparti | Valori degli attributi *Marchi*, *Stagioni*, *Reparti* |
| Tabelle aggiuntive | Valori dell'attributo con il nome della tabella |
| Colori | Valori dell'attributo *Colori* |
| Scale taglie | Un attributo con il nome della scala, e le sue misure come valori |

Un attributo rinominato sul negozio si riconosce anche dal nome tecnico con cui
è nato (per esempio `pa_marchi`). Se sul negozio ci sono più voci con lo stesso
nome, o la voce è già collegata a un'altra riga di Facile, non si collega
niente e il registro lo segnala: correggi i doppioni sul negozio e rilancia
l'abbinamento.

Non si collega, e il registro dice perché:

- un prodotto senza SKU, o con uno SKU che non è un articolo di Facile;
- un articolo che corrisponde a più prodotti del negozio;
- un articolo già collegato a un altro prodotto che c'è ancora sul negozio;
- un prodotto già collegato a un altro articolo;
- un articolo senza **Includi WEB**.

L'abbinamento non crea e non cancella nulla sul negozio, e si può ripetere:
quello che è già collegato resta com'è. Decide solo dopo aver letto tutto il
negozio: se la lettura si interrompe, non cambia nessun collegamento.

!!! info "Le immagini del negozio"

    Le immagini che Facile aveva già caricato si riconoscono dal nome del file,
    che è il codice dell'articolo seguito dal numero dell'immagine (per esempio
    `000123_0.jpg`). L'abbinamento le collega e le considera già inviate: la
    **935** non le carica una seconda volta e manda solo quelle che mancano o
    che in Facile cambiano dopo. Si riconoscono solo le immagini che il
    prodotto mostra; quelle rimaste solo nella libreria di WordPress si caricano
    di nuovo.

    Le altre immagini che il prodotto aveva sul negozio restano nella libreria
    di WordPress, ma il prodotto mostra quelle di Facile. Se un articolo in
    Facile non ha immagini, il prodotto tiene le sue.

## L'esecuzione continua (938)

L'operazione **938** fa a giri le operazioni scelte, una dopo l'altra, come
l'[esecuzione continua di Shopify](shopify/ciclo.md): un solo file `.ini`, la
sezione `[CICLO]` con `pausa`, `exit` e una chiave per ogni operazione, lo
stesso modo di fermarla. Ogni chiave vale `0` (spenta), `1` (a ogni giro) o un
numero di secondi (al massimo una volta ogni tanti secondi).

| Chiave | Operazione |
|---|---|
| `abbina` | L'[abbinamento](#il-catalogo-gia-sul-negozio-939) (939). Normalmente `0`, oppure una volta al giorno. |
| `ordini` | L'importazione degli [ordini](#gli-ordini) (930). Il periodo lo dice `interval` nella sezione `[COMMAND]`. |
| `prodotti` | Categorie, attributi e [prodotti](#prodotti-categorie-e-immagini) (934). |
| `giacenze` | Le [giacenze](#giacenze-e-prezzi) (932). |
| `giacenze_azzera` | L'azzeramento delle giacenze senza contatori (931). |
| `prezzi` | I [prezzi](#giacenze-e-prezzi) (933). |
| `ingrosso` | I prezzi all'ingrosso (936). |
| `stato_ordini` | Lo [stato degli ordini](#lo-stato-degli-ordini-937) verso il negozio (937). |
| `immagini` | Le [immagini](#prodotti-categorie-e-immagini) (935). |

L'ordine è fisso: gli ordini prima delle giacenze, perché la disponibilità
tiene conto dell'ordinato dei clienti, e le immagini per ultime. Il file `.ini`
del ciclo deve contenere le chiavi di tutte le operazioni accese, sezione per
sezione. Per le immagini servono `api_path_media`, `utente_media` e
`password_media`, perché vanno a WordPress con credenziali diverse. Il
[file di esempio](../../assets/modelli/woocommerce.ini) è già impostato così. Le righe del registro cominciano con *Ciclo WooCommerce*.

```ini
[COMMAND]
operation = 938
interval  = 0

[CICLO]
pausa        = 300
ordini       = 1
prodotti     = 3600
giacenze     = 1
prezzi       = 3600
stato_ordini = 1
immagini     = 86400
```

## Messaggi del registro

| Riga del registro | Che cosa significa |
|---|---|
| `Salto Ordine … (già trovato in archivio)` | L'ordine era già stato importato. |
| `Ordine … del … importato come ordine …/… dell'anno … - cliente …` | L'ordine è entrato in Facile ed è stato emesso. |
| `Ordine … non importato: manca la chiave dell'ordine (order_key)` | Il negozio ha mandato un ordine senza il suo identificativo. Gli altri ordini entrano lo stesso; questo si riprova al giro dopo. |
| `Ordine … NON importabile: e' in … e non in … ([ECOMMERCE] valuta); va inserito a mano` | L'ordine è in un'altra valuta: inseriscilo a mano. |
| `Ordine … del … NON importato: l'esercizio … non c'e' in questo archivio (o non e' aggiornato a questa versione); va inserito a mano` | L'ordine è di un anno passato che in questo archivio non c'è. |
| `Ordine … del … non importato: l'esercizio … non e' ancora aperto; si riprova alla prossima importazione` | L'ordine è dell'anno nuovo: entra quando apri l'esercizio. |
| `Ordine …: l'ordine … dell'anno … era rimasto salvato, emesso ora` | Un giro precedente aveva scritto l'ordine senza emetterlo: ora è emesso. |
| `Ordine …: in Facile c'e' l'ordine … dell'anno … salvato e con il totale … invece di …: e' rimasto a meta', va controllato e completato a mano` | Un ordine rimasto a metà da un'importazione fatta con una versione precedente di Facile: controllalo e completalo, oppure cancellalo e rilancia l'importazione. |
| `Ordine … non importato: errore del database - …` | La scrittura in Facile non è riuscita, per esempio per un record bloccato. Si riprova al giro dopo. |
| `… ordini non importati: si riprovano alla prossima importazione` | Il riepilogo degli ordini non entrati. |
| `Ordine … : le righe differiscono dal totale del negozio di …` | Le righe importate non arrivano al totale dell'ordine sul negozio, per arrotondamenti o per voci che Facile non conosce: controlla l'ordine in Facile. |
| `Per le spese di trasporto non c'e' un articolo: ne' [ARTICOLI] cod_spese_tra ne' l'articolo TRASPORTO in archivio. …` (e gli analoghi per sconti e spese di pagamento) | Non c'è un articolo per quelle righe: entrano descrittive e non passano in fattura. Crea l'articolo o indicalo nella sezione `[ARTICOLI]`: vedi [Gli ordini](#gli-ordini). |
| `[ARTICOLI] … = …: l'articolo non c'e' in archivio, per … si usa l'articolo … se c'e'` | Il codice scritto nella sezione `[ARTICOLI]` non corrisponde a un articolo: correggi il codice o crea l'articolo. |
| `Ordine …: la riga '…' (…) entra senza articolo e il richiamo nei documenti la salta: …` | Quella riga dell'ordine è entrata descrittiva: in fattura va aggiunta a mano. Per gli ordini seguenti imposta l'articolo. |
| `Articolo … : Nessuna risposta dal server` | Il negozio non ha risposto. |
| `Impossibile aggiornare Art. … : …` | Il negozio ha rifiutato l'aggiornamento di un prodotto; segue il motivo che ha dato il negozio, per esempio `"code":"rest_invalid_json"`. |
| `Impossibile aggiornare Art. … - Disp. …` / `Impossibile aggiornare Art. … - Prezzo …` | Il negozio ha rifiutato la disponibilità o il prezzo. |
| `Errore Tassonomia … : …`, `Errore Marchio … : …` e simili | Il negozio ha rifiutato una categoria o un attributo. |
| `Categoria: c'era gia' sul negozio con lo stesso nome, collegato all'id …` (e gli analoghi per marchio, stagione, reparto, tabella, taglia e colore) | Sul negozio c'era già: Facile si è collegato a quella. |
| `Categoria … non creata: la categoria padre non e' sul negozio` | La categoria superiore non è sul negozio, per esempio perché è disattivata in Facile. |
| `Articolo … : c'era gia' sul negozio con lo stesso SKU, collegato al prodotto …` | Il prodotto c'era già: l'articolo è collegato a quello e riceve i dati di Facile. |
| `Articolo … : lo SKU e' gia' usato sul negozio da …, che non e' un prodotto (una variante?): non collegato` | Il codice dell'articolo è lo SKU di una variante del negozio: correggi lo SKU sul negozio. |
| `… : il prodotto … non c'e' piu' sul negozio, scollegato (si ricrea …)` | Il prodotto è stato cancellato sul negozio: lo ricrea il prossimo invio dei prodotti. Lo stesso per le varianti. |
| `Variante … : c'era gia' sul negozio, collegata alla variante …` | La variante c'era già con lo stesso SKU. |
| `… : immagine … di tipo sconosciuto, saltata` / `… : immagine … non leggibile` | Un'immagine dell'articolo non si riesce a leggere: è saltata, le altre partono. Ricaricala in Facile. |
| `[ECOMMERCE] depositi_disp = '…' non valido (numeri separati da virgole): si usa il deposito 1` | Correggi la chiave nel file `.ini`. |

Messaggi dello stato degli ordini (937):

| Riga del registro | Che cosa significa |
|---|---|
| `Nessuno stato da comunicare: impostare [STATO_ORDINI] evaso e/o annullato` | Nel file `.ini` sono spenti tutti e due gli stati. |
| `WooCommerce non configurato: indicare in [ECOMMERCE] web_host, api_path, api_key e api_secret` | Manca una chiave del collegamento: l'operazione non parte. |
| `[STATO_ORDINI] ordini_dal = … non e' una data (AAAA-MM-GG): operazione non eseguita` | Correggi la data. |
| `[STATO_ORDINI] nota_spedizione vuota e meta_numero vuota: il numero di spedizione non si manda al negozio` | Gli stati vanno al negozio, il numero di spedizione no. |
| `Primo avvio dello stato ordini WooCommerce: si comunicano gli ordini evasi o annullati da adesso (…)` | Il primo giro: vedi [Lo stato degli ordini](#lo-stato-degli-ordini-937), *Il primo avvio*. |
| `Ordine … evaso in Facile: ordine … sul negozio nello stato '…' - numero di spedizione …` | Lo stato e il numero sono sul negozio. |
| `Ordine … evaso in Facile: ordine … sul negozio nello stato '…' - nessun numero di spedizione sui documenti dell'ordine: si cerca ai prossimi giri` | Lo stato è sul negozio; il numero si manderà quando sarà scritto sul documento. |
| `Ordine …: numero di spedizione … mandato all'ordine … del negozio (lo stato era gia' stato comunicato)` | Il numero, arrivato dopo, è sul negozio. |
| `Ordine …: dopo … giorni nessun numero di spedizione sui documenti dell'ordine, non si cerca piu' …` | Il numero non è arrivato in tempo: se serve, scrivilo a mano sul negozio. |
| `Ordine … annullato in Facile: ordine … sul negozio nello stato '…'` | L'ordine è annullato sul negozio. |
| `Ordine … (evaso in Facile): l'ordine … sul negozio e' gia' nello stato '…', niente da comunicare` | Sul negozio l'ordine era già completato o annullato: non si tocca. |
| `Ordine …: l'ordine … non c'e' sul negozio, niente da comunicare` | L'ordine è stato cancellato dal negozio. |
| `ATTENZIONE: ordine … : in Facile ha la chiave '…', l'ordine … del sito '…': non e' lo stesso ordine, nulla trasmesso` | Sotto quel numero il negozio ha un altro ordine: non si manda nulla. Controlla l'ordine in Facile. |
| `ATTENZIONE: ordine … : ha la chiave dell'ordine WooCommerce '…' ma il riferimento '…' non e' il numero di un ordine del sito: non si puo' legare all'ordine del sito, nulla trasmesso` | Il riferimento dell'ordine in Facile è stato cambiato: non si manda nulla. |
| `ATTENZIONE: … ordini evasi o annullati non si possono legare con certezza a un ordine del sito: vedere le righe ATTENZIONE qui sopra` | Il riepilogo degli ordini non trasmessi. |
| `Ordine … del negozio: … non scritto - …` / `… note non leggibili - …` | Il negozio ha rifiutato la modifica; segue il motivo. L'ordine si riprova al giro dopo. |
| `Stato ordini verso WooCommerce fermato da un errore di collegamento con il negozio (…): si riprende al prossimo giro` | Il negozio non risponde o rifiuta le chiavi. |
| `Esercizio … non disponibile: i suoi ordini non si guardano` | L'esercizio precedente non c'è o non è aggiornato a questa versione di Facile. |
| `Fine stato ordini verso WooCommerce - scritture sul negozio: …` | Il riepilogo: quante modifiche sono state mandate al negozio. |

Messaggi dell'abbinamento (939):

| Riga del registro | Che cosa significa |
|---|---|
| `Abbinamento WooCommerce: … prodotti sul negozio` | Quanti prodotti sono stati letti. |
| `Articolo … collegato al prodotto … (per codice)` / `(per codice a barre)` | Il collegamento nuovo. |
| `Prodotto … non abbinato: …` / `Articolo … non abbinato: …` | Il prodotto o l'articolo non si collega; segue il motivo. |
| `Abbinamento WooCommerce: lettura dei prodotti non riuscita (…): nessun collegamento cambiato` | Il negozio non ha risposto: rilancia l'abbinamento. |
| `Categoria … (…) collegato alla voce … del negozio` (e gli analoghi per marchio, stagione, reparto, tabella, colore) | Una categoria o un valore che c'era già è collegato. |
| `Taglie … (…) collegate all'attributo … del negozio` | La scala taglie è collegata all'attributo con lo stesso nome. |
| `… non abbinato: sul negozio ci sono piu' voci con questo nome` | Ci sono doppioni sul negozio: correggili e rilancia. |
| `… non abbinato: la voce … del negozio e' gia' collegata a un'altra riga di Facile` | Due righe di Facile hanno lo stesso nome: una sola si collega. |
| `Abbinamento WooCommerce: categorie e valori degli attributi collegati …, con piu' voci dello stesso nome o gia' usate …` | Il riepilogo di categorie e attributi. |
| `Abbinamento WooCommerce: immagini collegate … (segnate come gia' inviate), dei prodotti collegati ma non trovate sul negozio …` | Le immagini già caricate da Facile che sono state riconosciute; quelle non trovate le manda la 935. |
| `Articolo … immagine …: collegamento all'immagine … non scritto - …` | Il collegamento dell'immagine non è stato salvato in Facile: rilancia l'abbinamento. |
| `Abbinamento WooCommerce: fine; prodotti collegati …, gia' collegati …, …` | Il riepilogo. |

## Vedi anche

- [E-commerce](index.md)
- [Impostazione Dati Web](../anagrafiche/impostazione-dati-web.md)
- [Marchi](../magazzino/marchi.md)
