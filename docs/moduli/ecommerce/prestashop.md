---
title: Connettore PrestaShop
description: Come Facile manda a un negozio PrestaShop 8.2 o 9 catalogo, taglie e colori, immagini, giacenze, prezzi e clienti, ne importa gli ordini e gli comunica quelli evasi, attraverso FacileToWeb.
modulo: E-commerce
---

# Connettore PrestaShop

Il connettore PrestaShop collega Facile a un negozio **PrestaShop 8.2 o 9**
attraverso il Webservice del negozio. Manda al negozio categorie, marchi,
fornitori, prodotti con le loro taglie e i loro colori, immagini, giacenze,
prezzi e dati dei clienti; porta in Facile gli ordini del sito e comunica al
negozio quali ordini sono stati spediti o annullati, con il numero di
spedizione.

!!! info "In sintesi"

    - **Programma:** [FacileToWeb](index.md), operazioni **960**-**969**
    - **Collegamento:** il Webservice di PrestaShop, con la sua chiave
    - **Licenza:** il modulo *connettore e-commerce* della [licenza digitale](../utility/gestione-licenza.md), sul PC dove gira FacileToWeb

---

!!! info "Licenza"

    Il connettore PrestaShop vuole il modulo **connettore e-commerce** della licenza digitale, sul PC dove gira
    FacileToWeb: vedi [Licenza](../utility/gestione-licenza.md).

!!! warning "Il vecchio connettore (900 e 901) non c'è più"

    Il connettore per PrestaShop 1.6, con le operazioni **900** e **901**, è stato
    tolto. Un file di configurazione rimasto pianificato scrive nel registro
    *«Il vecchio connettore PrestaShop (operazioni 900 e 901) non c'e' piu'…»* e
    non fa nulla. Per passare al connettore nuovo vedi
    [Passare dal vecchio connettore](#passare-dal-vecchio-connettore).

## Le operazioni

| Numero | Operazione | Direzione | Che cosa fa |
|---|---|---|---|
| 961 | Configurazione | negozio ▸ Facile | Legge dal negozio versione, lingue, regole IVA, categoria radice, gruppi di taglie e colori e stati degli ordini, e controlla i permessi della chiave. Si lancia all'installazione e quando cambia qualcosa sul negozio. |
| 962 | Abbinamento | negozio ▸ Facile | Collega agli articoli i prodotti e le combinazioni che ci sono già sul negozio, per codice o EAN. |
| 963 | Catalogo | Facile ▸ negozio | Categorie, marchi, fornitori, prodotti, accessori e, con le taglie e i colori, le combinazioni. |
| 964 | Immagini | Facile ▸ negozio | Le immagini dei prodotti, nell'ordine di Facile; la prima è la copertina. |
| 965 | Giacenze | Facile ▸ negozio | La disponibilità dei prodotti e delle combinazioni. |
| 966 | Prezzi | Facile ▸ negozio | Prezzo base, listini per gruppo di clienti e promozioni. |
| 967 | Clienti | Facile ▸ negozio | Dati, gruppo e indirizzi dei clienti già collegati al negozio. |
| 968 | Ordini | negozio ▸ Facile | Importa gli ordini come ordini cliente. |
| 969 | Stato degli ordini | Facile ▸ negozio | Porta a *spedito* gli ordini evasi, con il numero di spedizione, e ad *annullato* quelli annullati. |
| 960 | Esecuzione continua | — | Fa le operazioni scelte una dopo l'altra, a giri: vedi [L'esecuzione continua](#lesecuzione-continua-960). |

Ogni operazione manda solo quello che è cambiato dall'ultimo invio riuscito, e
prima di creare un oggetto lo cerca sul negozio: un collegamento perso non fa
doppioni. Il connettore non cancella mai categorie, marchi, prodotti o clienti
dal negozio.

## Il collegamento

Sul negozio, in *Parametri avanzati ▸ Webservice*, va abilitato il Webservice e
creata una chiave per Facile, con i permessi di lettura e scrittura sulle
risorse che il connettore usa. La configurazione (**961**) li controlla tutti e
scrive nel registro quelli che mancano.

!!! danger "Escludi il Webservice dalla cache del sito"

    Alcuni hosting tengono davanti al sito una cache che conserva le pagine e
    le ridà uguali a chi le chiede di nuovo. Se la cache conserva anche le
    risposte del Webservice (l'indirizzo `/api` del negozio), le dà a
    **chiunque** chieda lo stesso indirizzo, anche **senza la chiave**: elenchi
    di clienti, indirizzi e ordini compresi. Fai escludere `/api` dalla cache,
    dal pannello dell'hosting o con il supporto dell'hosting. Facile legge
    comunque sempre i dati aggiornati, anche con la cache attiva, ma non può
    impedire che le risposte conservate restino raggiungibili.

    Su **SiteGround** la cache dinamica non ha un elenco di indirizzi da
    escludere per i siti PrestaShop: si aggiunge nel file `.htaccess` del sito
    una regola che marca come private le risposte di `/api`, **prima** della
    riga `# ~~start~~` (PrestaShop riscrive solo quello che sta fra
    `# ~~start~~` e `# ~~end~~`), e poi si svuota la cache una volta da
    *Site Tools ▸ Velocità ▸ Caching ▸ Cache dinamica*:

    ```apache
    <IfModule mod_headers.c>
      <If "%{THE_REQUEST} =~ m#^[A-Z]+ /api[/? ]#">
        Header always set Cache-Control "private, no-store"
      </If>
    </IfModule>
    ```

!!! warning "Protezione antibot dell'hosting"

    Alcuni hosting, soprattutto quelli economici come SiteGround, hanno una
    protezione antibot: dopo molte richieste ravvicinate dallo stesso computer
    rispondono con una pagina di verifica (captcha) invece che con i dati. Le
    operazioni lo riconoscono: aspettano che il blocco passi (cinque minuti) e
    riprendono la stessa richiesta, rallentando. Se il blocco torna più di tre
    volte nello stesso giro si fermano, lo scrivono nel registro con la riga
    *«il sito ha risposto con una pagina web (verifica antibot o captcha
    dell'hosting) invece che con i dati del Webservice»* e riprendono al giro
    successivo.

    Per non far scattare il blocco, soprattutto al primo giro che manda tutto il
    catalogo, limita le chiamate al negozio con `chiamate_minuto` nella sezione
    `[ECOMMERCE]` (vedi [E-commerce](index.md#il-file-di-configurazione)); per
    esempio `100`. La soluzione migliore resta far autorizzare dall'hosting
    l'indirizzo IP del computer dove gira FacileToWeb, o escludere `/api` dalla
    protezione.

## Il file di configurazione

Oltre alle sezioni comuni descritte in [E-commerce](index.md#il-file-di-configurazione):

| Sezione | Chiave | Predefinito | Usata da | Descrizione |
|---|---|---|---|---|
| `[PRESTASHOP]` | `url` | — | tutte | L'indirizzo del negozio, per esempio `https://www.negozio.it`. |
| `[PRESTASHOP]` | `chiave` | — | tutte | La chiave del Webservice. |
| `[PRESTASHOP]` | `pagina` | 100 | tutte | Quanti oggetti leggere dal negozio per volta. |
| `[PRESTASHOP]` | `categoria_radice` | 0 | 961 | La categoria del negozio sotto cui mettere quelle di Facile; `0` = la Home. |
| `[PRESTASHOP]` | `gruppo_taglie`, `gruppo_colori` | — | 961 | Il nome (o il numero) dei gruppi di attributi delle taglie e dei colori; se mancano sul negozio la 961 li crea. |
| `[PRESTASHOP]` | `listino_web` | 1 | 966 | Il listino del prezzo base. |
| `[PRESTASHOP]` | `listini_gruppo` | — | 966 | I listini da mandare come prezzi per gruppo di clienti, separati da virgole. Senza la chiave, quelli che hanno già un gruppo collegato. |
| `[PRESTASHOP]` | `ordini_dal` | — | 968 | Al primo avvio, la data (`AAAA-MM-GG`) da cui importare gli ordini. Senza, dall'ora del primo avvio. |
| `[PRESTASHOP]` | `verifica_spariti` | 1 | 963 | Con `1` il catalogo controlla che gli oggetti collegati ci siano ancora sul negozio e ricrea quelli cancellati a mano. |
| `[PRESTASHOP]` | `abbina_vecchio` | 0 | 962 | La copia dei collegamenti del vecchio connettore: vedi [Le chiavi del vecchio connettore](#le-chiavi-del-vecchio-connettore-abbina_vecchio). |
| `[PRESTASHOP]` | `attesa_antibot_sec` | 300 | tutte | Secondi di attesa quando il negozio risponde con la pagina dell'antibot; poi si riprova con il doppio della pausa. |
| `[PRESTASHOP]` | `tentativi_antibot` | 3 | tutte | Quante volte, nello stesso giro, si aspetta e si riprova dopo la pagina dell'antibot prima di fermarsi. |
| `[IVA]` | *aliquota* `=` *gruppo* | — | 963, 966 | Il gruppo di regole IVA del negozio per un'aliquota di Facile, per esempio `22 = 1`. Senza la riga vale quello che la configurazione (961) ha trovato sul negozio per quell'aliquota; un prodotto con un'aliquota che non ha né l'una né l'altro non si manda. |
| `[ECOMMERCE]` | `depositi_disp` | 1 | 963, 965 | I depositi sommati per la disponibilità, separati da virgole. |
| `[ECOMMERCE]` | `nazione` | — | 963 | La nazione dei testi web da mandare nella lingua predefinita del negozio. |
| `[ECOMMERCE]` | `iva_inclusa` | come la ditta | 966 | Se i prezzi dei listini sono IVA inclusa. |
| `[ECOMMERCE]` | `registro`, `deposito`, `pagamento`, `cateco` | — | 968 | Registro e deposito degli ordini importati, pagamento e categoria economica dei clienti nuovi. |
| `[ARTICOLI]` | `cod_spese_tra`, `cod_buono_sco`, `cod_confezione` | — | 968 | Gli articoli delle righe di spese di trasporto, sconto e confezione regalo. |
| `[ORDINI]` | `iva_esente` | 0 | 968 | Il codice IVA di esenzione per le righe degli ordini senza IVA. |
| `[PAGAMENTI]` | `pag_` + *modulo di pagamento* | — | 968 | Il pagamento di Facile per quel modulo del negozio, per esempio `pag_ps_wirepayment`. Senza, quello del cliente. |
| `[STATI_ORDINE]` | `accettati`, `spedito`, `annullato` | quelli del negozio | 961 | Gli stati del negozio (nome o numero) degli ordini da importare, e quelli da dare agli ordini evasi e annullati. Senza: *pagamento accettato*, *preparazione in corso* e *pagamento remoto accettato* per gli ordini da importare, e gli stati di spedito e annullato del negozio. |
| `[STATO_ORDINI]` | `evaso`, `annullato` | 0 | 969 | `1` per comunicare al negozio gli ordini evasi, e quelli annullati. |
| `[CLIENTI]` | `crea_indirizzi` | 0 | 967 | Con `1` gli indirizzi dei clienti che mancano sul negozio si creano. |
| `[CICLO]` | `pausa`, `exit` e una chiave per operazione | — | 960 | Vedi [L'esecuzione continua](#lesecuzione-continua-960). |

## Che cosa fa ogni operazione

- **Configurazione (961):** legge dal negozio quello che serve alle altre
  operazioni e controlla i permessi della chiave. Non cambia niente sul
  negozio, salvo creare i gruppi di taglie e colori se mancano.
- **Abbinamento (962):** collega i prodotti del negozio agli articoli che hanno
  come codice la loro *reference*, o come codice a barre il loro EAN, e con le
  taglie e i colori anche le combinazioni. I prodotti che non si possono
  collegare, e il motivo, finiscono nel file `log\prestashop_non_abbinati.csv`.
- **Catalogo (963):** prima di creare una categoria, un marchio, un fornitore o
  un valore di taglia o colore lo cerca sul negozio per nome, senza badare a
  maiuscole, accenti e spazi doppi; un prodotto lo cerca per codice. Se lo
  trova, e non è già collegato ad altro, lo collega invece di crearne un altro:
  il registro lo dice con la riga *«… trovato sul negozio (id …), si collega»*.
  Manda solo i campi che Facile possiede: le categorie e gli accessori del
  prodotto si uniscono a quelli del negozio, i testi delle lingue che Facile non
  gestisce restano quelli del negozio. Con le taglie e i colori, ogni taglia e
  colore movimentati diventano una combinazione, con il codice EAN della
  variante; una combinazione che non è più in Facile non si cancella ma va a
  quantità zero.
- **Immagini (964):** le immagini vanno nell'ordine di Facile e la prima è la
  copertina. Le immagini caricate a mano sul negozio non si toccano. Un prodotto
  che c'era già sul negozio, collegato dall'abbinamento o ritrovato per codice
  dal catalogo, al primo giro usa le immagini che ha già al posto di quelle di
  Facile, nell'ordine in cui sono sul negozio, e ne sostituisce il file: non se
  le ritrova doppie. Se sul negozio ce ne sono più che in Facile, quelle in più
  restano come sono.
- **Giacenze (965):** *esistenza − ordinato clienti − impegnato* nei depositi
  `depositi_disp`, per prodotto o per combinazione; zero se l'articolo non è
  web o il suo marchio non espone le giacenze. Si manda solo quando cambia.
- **Prezzi (966):** il prezzo base dal listino `listino_web`, senza IVA; i
  listini per gruppo diventano gruppi di clienti con il loro prezzo specifico;
  le promozioni diventano prezzi specifici con le loro date, e il negozio le
  accende e le spegne da solo. I prezzi specifici messi a mano sul negozio non
  si toccano.
- **Clienti (967):** solo i clienti già collegati, cioè nati da un ordine del
  negozio o trovati per email. Facile non crea account, non manda password e
  non cambia l'email.
- **Ordini (968):** gli ordini cambiati dall'ultimo giro, negli stati
  accettati, diventano ordini cliente di Facile **per intero o per niente**:
  cliente, destinazione, testata e righe insieme. Un ordine che non entra resta
  in sospeso e si riprova a ogni giro; uno di un altro anno va nell'esercizio
  del suo anno. Un ordine in una valuta diversa da quella predefinita del
  negozio non entra e va inserito a mano.
- **Stato degli ordini (969):** un ordine evaso in Facile passa sul negozio
  allo stato *spedito*, con il numero di spedizione del documento che lo evade;
  uno annullato passa ad *annullato*. Un ordine già spedito o annullato a mano
  sul negozio non si tocca.

## L'esecuzione continua (960)

Invece di pianificare una per una le operazioni **961**-**969**, puoi farle
girare tutte con l'operazione **960**, che le fa a giri una dopo l'altra come
l'[esecuzione continua di Shopify](shopify/ciclo.md). Usa un solo file `.ini`,
con la sezione `[CICLO]`, e si ferma allo stesso modo. Ogni chiave vale `0`
(spenta), `1` (a ogni giro) o un numero di secondi (al massimo una volta ogni
tanti secondi).

| Chiave | Operazione |
|---|---|
| `setup` | La configurazione (961). Normalmente `0`: si lancia a mano all'installazione. |
| `abbina` | L'abbinamento (962). Normalmente `0`, oppure una volta al giorno. |
| `ordini` | L'importazione degli ordini (968). |
| `catalogo` | Categorie, marchi, fornitori, prodotti, combinazioni e accessori (963). |
| `giacenze` | Le giacenze (965). |
| `prezzi` | I prezzi (966). |
| `clienti` | I dati dei clienti (967). |
| `stato_ordini` | Lo stato degli ordini verso il negozio (969). |
| `immagini` | Le immagini (964). |

L'ordine è fisso: gli ordini prima delle giacenze, il catalogo prima di
giacenze e prezzi, le immagini per ultime. Il file `.ini` deve contenere tutte
le chiavi del collegamento (`[PRESTASHOP]`, `[IVA]`, `[ORDINI]` e le altre)
delle operazioni accese. Le righe del registro cominciano con
*Ciclo PrestaShop*.

```ini
[COMMAND]
operation = 960

[CICLO]
pausa        = 300
ordini       = 1
catalogo     = 3600
giacenze     = 1
prezzi       = 3600
clienti      = 86400
stato_ordini = 1
immagini     = 86400
```

## Passare dal vecchio connettore

Chi usava il vecchio connettore per PrestaShop 1.6 (900 e 901) e ha aggiornato
il negozio a PrestaShop 8.2 o 9 passa al nuovo così:

1. Togli dalla pianificazione le operazioni **900** e **901**.
2. Prepara i file di configurazione del connettore nuovo e lancia la
   configurazione (**961**). Se nella stessa cartella `cfg` c'è ancora un file
   del vecchio connettore per lo stesso negozio, il registro della 961 lo
   segnala.
3. Lancia l'abbinamento (**962**) **una volta** con `abbina_vecchio = 1` nella
   sezione `[PRESTASHOP]`: i collegamenti del vecchio connettore che il
   negozio conferma vengono copiati in quelli del nuovo.
4. Rimetti `abbina_vecchio = 0` (o togli la chiave) e lancia di nuovo la
   **962**, che collega i prodotti per codice ed EAN. È la 962 di tutti i
   giorni.
5. Pianifica le operazioni **963**-**969**, o l'esecuzione continua **960**. Al
   primo giro rimandano al negozio tutto quello che è stato collegato al passo
   3 e 4.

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
| Gruppo, colore, taglia, categoria, marchio, fornitore | Il nome, senza badare a maiuscole, accenti e spazi (per i fornitori anche la ragione sociale) |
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

## Messaggi del registro

| Riga del registro | Che cosa significa |
|---|---|
| `Il vecchio connettore PrestaShop (operazioni 900 e 901) non c'e' piu': usa il connettore nuovo, operazioni 960-969 (vedi il manuale, Connettore PrestaShop)` | È stato lanciato un file del vecchio connettore: toglilo dalla pianificazione e passa al nuovo, vedi [Passare dal vecchio connettore](#passare-dal-vecchio-connettore). |
| `Permessi della chiave: … mancanti. Abilitarli nel back office del negozio (Parametri avanzati > Webservice, chiave di Facile)` | La chiave del Webservice non ha tutti i permessi: le righe precedenti dicono quali. |
| `… trovato sul negozio (id …), si collega` | L'oggetto c'era già sul negozio: Facile si collega a quello invece di crearne un altro. |
| `… sul negozio ci sono … oggetti con la stessa chiave (…): non si crea, sistemare a mano` | Sul negozio ci sono doppioni: Facile non sa quale usare. Togli i doppioni sul negozio. |
| `PrestaShop …: … il sito ha risposto con una pagina web (verifica antibot o captcha dell'hosting) invece che con i dati del Webservice …` | L'antibot dell'hosting ha bloccato le chiamate: vedi *Protezione antibot dell'hosting* più sopra. |
| `Articolo … (prodotto …): sul negozio non ha ancora immagini (il negozio risponde 404, non e' un errore): si caricano quelle di Facile` | Il prodotto non aveva immagini sul negozio, per esempio perché è stato appena creato: le immagini di Facile si caricano. Non è un errore. |
| `Ordine PrestaShop … del … importato come ordine …/… dell'anno … - cliente … - totale …` | L'ordine è entrato in Facile. |
| `Ordine PrestaShop … NON importato: …` | L'ordine non è entrato; segue il motivo. Si riprova al giro dopo. |
| `Ordine PrestaShop … NON importabile: e' nella valuta … del negozio, non in quella predefinita (…). Non entra in Facile (va inserito a mano) e non si riprova` | L'ordine è in un'altra valuta: inseriscilo a mano. |
| `[ORDINI] iva_esente = …: il codice IVA non esiste in Facile: ordini non importati` | Correggi la chiave nel file `.ini`. |
| `[PRESTASHOP] ordini_dal = … non e' una data (AAAA-MM-GG oppure AAAA-MM-GG hh:mm:ss): ordini non importati` | Correggi la data. |

Messaggi del passaggio dal vecchio connettore (961 e 962):

| Riga del registro | Che cosa significa |
|---|---|
| `ATTENZIONE: … e' un ini del connettore vecchio (operation …, archivio …) per lo stesso negozio (…). Se e' ancora pianificato va fermato prima di usare il connettore nuovo: i due scriverebbero gli stessi oggetti sul negozio (doppioni e sovrascritture)` | Nella cartella `cfg` c'è un file del vecchio connettore per questo negozio. Toglilo dalla pianificazione: vedi [Passare al connettore nuovo](#passare-dal-vecchio-connettore). |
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
