---
title: Avvisi ed errori
description: "Le due finestre con cui Facile segnala un problema: l'avviso in ambra e l'errore in rosso, e come mandare l'errore a R.S.A. con un pulsante."
---

# Avvisi ed errori

Quando un'operazione non va a buon fine Facile apre una di queste due finestre.
Il colore dice subito di che cosa si tratta.

| Finestra | Che cosa significa | Che cosa fare |
|---|---|---|
| **Attenzione**, con la fascia **ambra** | Facile ha fermato l'operazione per un motivo preciso: un codice già presente, un dato in uso, un archivio da aggiornare. | Leggi il testo, che dice il motivo, e correggi. |
| **Si è verificato un errore**, con la fascia **rossa** | Il database o il programma ha rifiutato l'operazione, che **non è stata completata**. | Premi **Invia a RSA**, o chiama l'assistenza. |

![La finestra di avviso](../assets/img/introduzione/finestra-avviso.png)

---

## La finestra dell'errore

![La finestra dell'errore con i dettagli tecnici aperti](../assets/img/introduzione/finestra-errore.png)

- **Errore** riporta il testo dato dal database.
- **Dettagli tecnici** apre e richiude il codice dell'errore, il punto del
  programma, la ditta, l'utente, il computer, la versione e la **Query**, cioè
  la richiesta fatta al database.
- **Cosa stavi facendo? (facoltativo)** è lo spazio per spiegarlo con parole
  tue. Bastano poche parole, ma aiutano molto chi deve cercare il difetto.
- **Copia** mette tutto il testo negli appunti, per incollarlo in un'email o in
  un messaggio.
- **Chiudi**, o ++esc++, chiude la finestra.

## Mandare l'errore a R.S.A.

1. Se vuoi, scrivi in **Cosa stavi facendo? (facoltativo)** che cosa stavi
   facendo.
2. Premi **Invia a RSA**.
3. Compare *Segnalazione n. … inviata a RSA.*: il numero serve se poi chiami
   l'assistenza.

L'errore arriva agli operatori dell'assistenza già collegato alla tua azienda.
Se la stessa azienda manda lo stesso errore più volte, il numero resta quello
della prima segnalazione finché è aperta.

Non parte niente da solo: senza premere **Invia a RSA** l'errore resta sul tuo
computer. Servono il collegamento a internet e una licenza attivata su quel
computer.

!!! warning "La query può contenere dati"

    Oltre ai dettagli tecnici viene inviata la query intera, che può contenere
    dati degli archivi, per esempio il nome di un cliente cercato. Prima di
    inviare, **Vedi cosa viene inviato** mostra il testo completo.

In Hotel e in FacileCRM la finestra è la stessa, senza **Invia a RSA**: usa
**Copia**.

## Se un altro computer sta aggiornando gli archivi

Con gli archivi non SQL, l'aggiornamento può togliere per qualche istante le
tabelle a chi le sta usando (vedi
[Se altri computer restano collegati](primo-accesso.md#se-altri-computer-restano-collegati)).
Chi è collegato riceve allora uno dei messaggi *Un altro computer sta aggiornando
gli archivi*, *Il salvataggio è stato annullato* o *Una tabella non è presente nel
catalogo dati* della tabella [Controlli e messaggi](#controlli-e-messaggi): non è
un guasto, basta aspettare la fine dell'aggiornamento e **controllare l'ultima
operazione**.

## Controlli e messaggi

| Messaggio | Causa | Cosa fare |
|---|---|---|
| *Un altro computer sta aggiornando gli archivi (Err. 798).<br>Il programma verrà chiuso. Attendi la fine dell'aggiornamento, riavvialo e controlla l'ultima operazione: potrebbe non essere stata registrata.* | La tabella che il programma stava usando è bloccata da un aggiornamento degli archivi. Il numero può essere anche 799 o 590. | Aspetta che l'aggiornamento finisca, riavvia Facile e controlla l'ultima operazione. |
| *Il salvataggio è stato annullato (Err. 71).<br>Di solito succede quando un altro computer sta aggiornando gli archivi.<br>Il programma verrà chiuso. Attendi la fine dell'aggiornamento, riavvialo e ripeti l'ultima operazione: non è stata registrata.* | L'aggiornamento degli archivi ha interrotto un salvataggio a metà. | Riavvia Facile a fine aggiornamento e ripeti l'operazione. |
| *Un altro computer sta aggiornando gli archivi e i dati richiesti non sono disponibili.<br>L'operazione non è stata completata: attendi qualche minuto e ripetila.* | Come sopra, durante una ricerca, una stampa o una lettura. Compare anche in Facile Next. | Attendi e ripeti l'operazione: il programma resta aperto. |
| *Una tabella non è presente nel catalogo dati dell'archivio.<br>Se un altro computer sta aggiornando gli archivi, attendi qualche minuto e ripeti l'operazione. Se il messaggio resta, esegui «Aggiorna Catalogo Dati» dal menu Utility.* | La tabella manca dal catalogo: per un istante, mentre viene aggiornata, oppure perché non è mai stata aggiunta. | Attendi e riprova; se il messaggio resta, lancia [Aggiorna Catalogo Dati](../moduli/utility/manutenzione-archivi.md). |
| *Una tabella non è presente nel catalogo dati dell'archivio. Se è in corso l'aggiornamento degli archivi, attendi qualche minuto e ripeti l'operazione. Se il messaggio resta, esegui «Aggiorna Catalogo Dati» da Facile, menu Utility.* | Lo stesso caso, in Facile Next. | Come sopra; **Aggiorna Catalogo Dati** si lancia dal programma Facile. |
| *Invio in corso...* | La segnalazione sta partendo. | Aspetta qualche secondo. Puoi anche chiudere la finestra. |
| *Segnalazione n. 1250 inviata a RSA.* | L'errore è arrivato all'assistenza. | Niente. Tieni il numero se devi chiamare. |
| *Invio non riuscito. Controlla la connessione a Internet oppure usa «Copia».* | Il server di R.S.A. non ha risposto o ha rifiutato la segnalazione. | Controlla la connessione e premi di nuovo **Invia a RSA**, oppure premi **Copia** e manda il testo per email. |
| *L'invio richiede una licenza attivata su questo PC.* | Su questo computer non c'è una licenza attiva di Facile. | Attiva la licenza, oppure usa **Copia**. |
| *Hai già inviato diverse segnalazioni: riprova più tardi.* | Da questo computer sono partite molte segnalazioni in poco tempo. | Riprova più tardi, oppure chiama l'assistenza. |

I messaggi delle singole maschere sono in fondo alle loro pagine e
nell'[appendice dei messaggi](../appendici/messaggi-errore.md).
