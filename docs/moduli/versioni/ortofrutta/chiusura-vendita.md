---
title: Chiusura della vendita
description: La chiusura giornaliera della vendita nel modulo Ortofrutta, le stampe che produce e come annullarla.
modulo: Ortofrutta
maschera_id: IDD_ORT_CHIUSURA_VENDITA
---

# Chiusura della vendita

A fine giornata si **chiude la vendita**: Facile stampa il quadro del giorno,
segna le partite che si sono esaurite e registra la data. È l'operazione che
scandisce il lavoro del modulo, e va fatta **tutti i giorni**.

!!! info "In sintesi"

    - **Percorso:** Menu ▸ Ortofrutta ▸ Chiusura Vendita
    - **Scorciatoia:** ++f2++ avvia, ++esc++ esce
    - **Si annulla:** sì, ma solo l'ultima — vedi in fondo

---

## La maschera

| Campo | Descrizione |
|---|---|
| **Ultima Chiusura** | La data dell'ultima chiusura fatta. Non si scrive: la mostra il programma. |
| **Data Chiusura** | Il giorno da chiudere. |
| **Stampa** | Cinque caselle: **Cassa**, **Banca**, **Saldi Clienti**, **Saldi Fornitori**, **Partite Chiuse**. |
| **Formato Stampa Partite Chiuse** | `SINTETICO` o `DETTAGLIATO`, per l'ultima delle cinque. |
| **Partita**, **Fornitore** | Restringono la stampa delle partite chiuse a una sola partita o a un solo produttore. |

Sotto, la griglia mostra le partite interessate dalla chiusura.

## Che cosa fa, nell'ordine

1. **Ripulisce** la data scelta da una eventuale chiusura precedente dello
   stesso giorno, così rifarla non raddoppia niente.
2. Stampa il **bilancino** — è l'unica stampa che fa sempre, senza casella.
3. Stampa, se le caselle sono spuntate, **movimenti di cassa**, **movimenti di
   banca**, **saldi clienti**, **saldi fornitori** e **partite chiuse**.
4. Registra la data come **ultima chiusura eseguita**.

### Le partite su più depositi

La chiusura è **una sola per la ditta**, anche quando la merce è divisa fra
più depositi, per esempio la sede e il mercato. Nel conto di ogni partita
entrano le vendite di **tutti i depositi**, e i
[trasferimenti](trasferimenti-fra-depositi.md) fra un deposito e l'altro non
contano. Una partita si chiude quando è esaurita **nel totale**, cioè quando
non ne resta in nessun deposito.

Può succedere che il totale sia a zero ma un deposito abbia venduto più di
quanto gli è arrivato, e un altro abbia ancora merce. La partita si chiude lo
stesso, ma alla fine Facile elenca queste partite: di solito manca un
trasferimento, o una vendita è stata registrata sul deposito sbagliato.

Alla fine dice *Operazioni di chiusura eseguite con successo !*. Se qualcosa si
è fermato per strada, *Operazioni di chiusura interrotte !* — e in quel caso la
data **non** viene registrata: la chiusura è da rifare.

!!! warning "Le chiusure si fanno in fila, giorno per giorno"

    Prima di partire Facile guarda **ogni giorno fra l'ultima chiusura e quello
    scelto**, esclusi tutti e due: movimenti di magazzino, movimenti di prima
    nota, scadenze e documenti. Se uno di quei giorni ne ha, si ferma:

    *Nei giorni trascorsi dall' ultima chiusura ci sono movimenti ! Devono
    essere eseguite le chiusure dei giorni precedenti.*

    Sugli archivi c-tree ogni anno ha il suo archivio: se l'ultima chiusura è
    dell'anno prima, i movimenti dei giorni saltati di quell'anno non si vedono
    da quello nuovo. A cavallo d'anno conviene chiudere l'ultimo giorno
    dell'anno vecchio prima di passare al nuovo.

    I giorni **senza movimenti** (la domenica, un giorno di chiusura del
    magazzino) si possono saltare: non serve chiuderli uno per uno. Un giorno
    con movimenti invece va chiuso prima, perché le stampe di chiusura sono la
    storia della giornata e saltarlo lascerebbe quei movimenti fuori da ogni
    bilancino. Si recuperano chiudendo i giorni arretrati uno alla volta, in
    ordine.

## Dopo la chiusura la cassa è ferma

Chiuso un giorno, i **movimenti di cassa** di quel giorno e dei giorni prima
non si toccano più: non se ne registrano di nuovi, e quelli che ci sono non si
modificano, non si cancellano e non si spostano a un'altra data. Vale per
qualunque movimento di prima nota con una riga sul conto della cassa, anche
quando nasce o sparisce con un documento, e vale anche per le registrazioni
fatte da Facile Next e dalle app. Il tentativo si ferma con:

*Non è possibile movimentare la cassa dopo aver effettuato la chiusura.*

Possono farlo solo gli utenti con la casella **Abilita Movimentazione Cassa
dopo Chiusure** nella scheda [utenti](../../anagrafiche/utenti.md). I movimenti
di banca e i documenti senza movimenti di cassa non sono bloccati.

Per correggere un giorno già chiuso si annulla la chiusura (vedi sotto), si
corregge e si richiude.

!!! note "Lo sbilancio non blocca, ma avvisa"

    Se il bilancino non torna, Facile chiede:

    *E' stato rilevato uno sbilancio ! Vuoi mostrare l' anteprima ed
    interrompere l' elaborazione ?*

    Rispondendo **Sì** si vede l'anteprima e la chiusura si ferma, così si può
    cercare l'errore prima di andare avanti. Rispondendo **No** la chiusura
    prosegue e lo sbilancio resta — segnalato sulla stampa, ma resta.

## Annulla Ultima Chiusura

Rimette le cose come stavano prima dell'ultima chiusura: le partite tornano
aperte e la data di fine vendita viene tolta.

Chiede due conferme, entrambe con **No** già selezionato:

> *Vuoi annullare la chiusura del 19/09/2026 ?*
>
> *Confermi l' annullamento della chiusura ?*

La data nella prima domanda è quella dell'ultima chiusura registrata: **è
l'unica che si può annullare**. Per tornare più indietro bisogna annullare una
chiusura alla volta, a ritroso.

!!! warning "Le stampe non si annullano"

    L'annullamento tocca gli archivi, non la carta: i fogli già stampati —
    bilancino, saldi, partite chiuse — restano quelli, e dopo l'annullamento
    non corrispondono più. Conviene rifare la chiusura e buttare i fogli
    vecchi, per non ritrovarsi due versioni dello stesso giorno.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Nei giorni trascorsi dall' ultima chiusura ci sono movimenti ! Devono essere eseguite le chiusure dei giorni precedenti.* | Fra l'ultima chiusura e il giorno scelto c'è un giorno con movimenti non ancora chiuso. | Chiudi prima quel giorno, poi gli altri in ordine: **F2 - OK** resta attivo, basta cambiare la data. |
| *E' stato rilevato uno sbilancio ! Vuoi mostrare l' anteprima ed interrompere l' elaborazione ?* | Il bilancino del giorno non quadra. | **Sì** mostra l'anteprima e ferma la chiusura; **No** prosegue. |
| *Operazioni di chiusura interrotte !* | Una delle stampe è stata interrotta. | La data non è registrata: rifai la chiusura. |
| *Partite chiuse con le giacenze per deposito che non tornano (un deposito ha venduto più di quanto gli è arrivato):<br><br>…<br><br>Controllare i trasferimenti fra depositi di queste partite.* | Alla fine della chiusura con **Partite Chiuse** spuntata: le partite elencate (al posto dei puntini, i loro numeri) si sono chiuse perché esaurite nel totale, ma in un deposito la giacenza è sotto zero. | Apri la [Scheda Riepilogo Partita](partite.md#la-partita-su-piu-depositi) di ogni partita elencata, deposito per deposito, e controlla i DDT di trasferimento: di solito ne manca uno, o una riga è sul deposito sbagliato. |
| *Non è possibile movimentare la cassa dopo aver effettuato la chiusura.* | Si è provato a registrare, modificare, cancellare o spostare di data un movimento di cassa di un giorno già chiuso. | Annulla la chiusura, correggi e richiudi, oppure fallo fare a un utente abilitato. |


- [Partite](partite.md)
- [Trasferire merce e partite fra depositi](trasferimenti-fra-depositi.md)
- [Esercizi, ditte e chiusure](../../utility/esercizi-e-chiusure.md)
