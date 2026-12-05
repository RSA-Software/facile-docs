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

    - **Programma:** [FacileToWeb](index.md), operazioni **930**-**937**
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

Ogni operazione ha il suo file di configurazione con il numero in `operation`,
e si pianifica come descritto in [E-commerce](index.md#come-si-avvia).

## Il collegamento

Sul negozio va creata una **chiave del sistema di scambio dati** di
WooCommerce, con permessi di lettura e scrittura: *consumer key* e *consumer
secret* vanno nelle chiavi `api_key` e `api_secret`. Il percorso è di solito
`wp-json/wc/v3`.

- Le **immagini** si caricano nella libreria di WordPress (`wp-json/wp/v2`):
  servono credenziali di WordPress con i permessi sui media.
- I **prezzi all'ingrosso** usano il percorso `wp-json/wholesale/v1` di
  un'estensione per la vendita all'ingrosso, che va installata sul negozio.

<!-- DA VERIFICARE: quale estensione del negozio espone wp-json/wholesale/v1, e quali credenziali WordPress servono per le immagini -->

## Il file di configurazione

Oltre alle sezioni comuni descritte in [E-commerce](index.md#il-file-di-configurazione):

| Sezione | Chiave | Predefinito | Usata da | Descrizione |
|---|---|---|---|---|
| `[ECOMMERCE]` | `web_host` | — | tutte | L'indirizzo del negozio. |
| `[ECOMMERCE]` | `api_path` | — | tutte | Il percorso del sistema di scambio dati, di solito `wp-json/wc/v3`. |
| `[ECOMMERCE]` | `api_key`, `api_secret` | — | tutte | *Consumer key* e *consumer secret*. |
| `[ECOMMERCE]` | `port` | 80 | tutte | La porta del negozio. |
| `[ECOMMERCE]` | `ssl` | 0 | tutte | `1` per il collegamento cifrato (https). |
| `[ECOMMERCE]` | `on_url` | 0 | 931-937 | `1` per passare le chiavi nell'indirizzo invece che con la firma della richiesta (solo con `https`). |
| `[ECOMMERCE]` | `depositi_disp` | 1 | 931, 932 | I depositi sommati per la disponibilità, separati da virgole. |
| `[ECOMMERCE]` | `listino_uff` | 1 | 933, 934 | Il listino del prezzo pieno. |
| `[ECOMMERCE]` | `listino_web` | 1 | 933 | Il listino del prezzo di vendita. |
| `[ECOMMERCE]` | `listino_ing` | 1 | 936 | Il listino all'ingrosso. |
| `[ECOMMERCE]` | `b2b_id` | 0 | 933 | Il gruppo di clienti di un'estensione B2B: con un valore diverso da 0 i prezzi vanno a quel gruppo. |
| `[ECOMMERCE]` | `deposito` | il deposito attivo della ditta | 930, 933 | Il deposito delle righe degli ordini e delle promozioni. |
| `[ECOMMERCE]` | `registro` | vuoto | 930 | Il registro degli ordini importati. |
| `[ECOMMERCE]` | `pagamento`, `cateco` | 0 | 930 | Pagamento e categoria economica dei clienti. |
| `[ARTICOLI]` | `cod_buono_sco`, `cod_spese_tra` | — | 930 | Gli articoli delle righe di sconto e commissioni e di quelle delle spese di trasporto. Se mancano si usano gli articoli `SCONTO` e `TRASPORTO`. |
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
  attributi del prodotto, creati sul negozio se mancano.
- **Articoli nuovi (934):** si creano gli articoli con **Includi WEB** non
  ancora collegati, con nome, codice, prezzo del listino `listino_uff`, peso in
  chilogrammi e descrizioni, inizialmente *non disponibili*: la quantità arriva
  con l'operazione giacenze. Se un prodotto con lo stesso codice esiste già sul
  negozio, l'articolo viene collegato a quello.
- **Articoli cambiati (934):** si aggiornano nome, descrizioni, prezzo, peso,
  categorie con tutti i livelli superiori, attributi, codici a barre, articoli
  collegati e alternativi, immagini già caricate. Un articolo che perde
  **Includi WEB** passa in bozza e non disponibile, senza essere cancellato.
- **Immagini (935):** si caricano le immagini a grandezza piena, ridimensionate
  a 1024 pixel e convertite in JPEG. L'aggancio al prodotto lo fa la successiva
  operazione prodotti. Un'immagine cambiata viene tolta dal negozio e ricaricata
  al giro successivo.

Lo stesso archivio può alimentare anche un negozio Shopify: i due connettori
ricordano ciascuno per conto proprio che cosa hanno inviato, e una modifica in
Facile arriva su tutti e due. Vedi
[Shopify e WooCommerce sullo stesso archivio](shopify/prodotti-e-immagini.md#shopify-e-woocommerce-sullo-stesso-archivio).

## Giacenze e prezzi

- **Giacenze (932):** per gli articoli pubblicati, la somma di
  *esistenza − ordinato clienti − impegnato* nei depositi `depositi_disp`. Si
  manda solo se è diversa da quella del negozio. Con meno di una unità, con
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
| `0` | Dall'ultima importazione riuscita, con un'ora e dieci minuti di margine; la prima volta dal 1° gennaio dell'esercizio |
| `1` | Di oggi |
| `2` | Degli ultimi 7 giorni |
| `3` | Degli ultimi 31 giorni |
| `4` | Dal 1° gennaio dell'esercizio |
| `5` | Tutti |

Il negozio restituisce gli ordini a pagine di cento: Facile le legge tutte.
L'importazione si considera riuscita solo se tutti gli ordini sono entrati;
altrimenti con `interval = 0` il giro dopo riparte dalla stessa data.

- **Quali ordini:** quelli negli stati accesi in `[STATI]`, creati nell'anno
  dell'esercizio della ditta e non già importati.
- **Cliente:** si cerca il cliente collegato al cliente del negozio, poi per
  email; se non c'è viene creato dai dati di **fatturazione**, come persona
  giuridica se c'è l'azienda. Se esiste, i suoi dati vengono **aggiornati** con
  quelli dell'ordine. Tutto in maiuscolo.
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
  articoli; di norma non c'è. Le commissioni del negozio entrano sullo stesso
  articolo, ciascuna con il suo nome.
- **Spese di trasporto:** una riga sull'articolo `cod_spese_tra`. Con i prezzi
  IVA esclusa la riga è netta e l'IVA la calcola Facile.

Se nella sezione `[ARTICOLI]` mancano `cod_buono_sco` o `cod_spese_tra`, si
usano gli articoli **`SCONTO`** e **`TRASPORTO`**; se non esistono nemmeno quelli,
la riga entra descrittiva con l'IVA predefinita della ditta, così il totale
dell'ordine torna comunque. Se le righe non arrivano al totale del negozio, il
registro lo segnala.

!!! warning "Imposta l'articolo delle spese di trasporto prima di importare"

    Una riga descrittiva, cioè senza articolo, resta sull'ordine ma **non passa
    in fattura né nello scontrino**: quando richiami l'ordine con **F6 - Dati**
    dalla [vendita al banco](../vendite/vendita-al-banco.md#fatturare-quello-che-e-sul-banco),
    sul banco arrivano solo le righe con un articolo. Le spese di spedizione
    resterebbero fuori dal documento.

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

    3. Fai lo stesso per gli sconti e le commissioni, con l'articolo `SCONTO`
       o con `cod_buono_sco`.
    4. Al giro successivo controlla il registro dell'operazione: non devono più
       comparire le righe *Codice articolo per spese di trasporto
       (cod_spese_tra) non impostato…* o *…non trovato in archivio!*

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

## Messaggi del registro

| Riga del registro | Che cosa significa |
|---|---|
| `Salto Ordine … (anno esercizio diverso)` | L'ordine è di un altro anno. |
| `Salto Ordine … (già trovato in archivio)` | L'ordine era già stato importato. |
| `ORDER KEY - ordine non trovato` | Un ordine del negozio non ha il suo identificativo: l'importazione si ferma. |
| `Ordine … : le righe differiscono dal totale del negozio di …` | Le righe importate non arrivano al totale dell'ordine sul negozio, per arrotondamenti o per voci che Facile non conosce: controlla l'ordine in Facile. |
| `Codice articolo per spese di trasporto (cod_spese_tra) non impostato nel file di configurazione!` (e gli analoghi) | Manca una chiave della sezione `[ARTICOLI]`. Se non esiste nemmeno l'articolo `TRASPORTO` (o `SCONTO`), quelle righe entrano descrittive e non passano in fattura: vedi [Gli ordini](#gli-ordini). |
| `Codice articolo per spese di trasporto (cod_spese_tra) non trovato in archivio!` (e l'analogo per il buono sconto) | Il codice scritto nella sezione `[ARTICOLI]` non corrisponde a un articolo: correggi il codice o crea l'articolo. |
| `Articolo … : Nessuna risposta dal server` | Il negozio non ha risposto. |
| `Impossibile aggiornare Art. … : …` | Il negozio ha rifiutato l'aggiornamento di un prodotto; segue il motivo. |
| `Impossibile aggiornare Art. … - Disp. …` / `Impossibile aggiornare Art. … - Prezzo …` | Il negozio ha rifiutato la disponibilità o il prezzo. |
| `Errore Tassonomia … : …`, `Errore Marchio … : …` e simili | Il negozio ha rifiutato una categoria o un attributo. |
| `Impossibile determinare il tipo di file` | Un'immagine dell'articolo non è leggibile: l'invio delle immagini si ferma. |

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

## Vedi anche

- [E-commerce](index.md)
- [Impostazione Dati Web](../anagrafiche/impostazione-dati-web.md)
- [Marchi](../magazzino/marchi.md)
