# Contribuire ad AI for Beginners

Grazie per aiutare chi si avvicina a questi argomenti. Puoi migliorare una lezione, correggere un notebook, riparare un link o rendere più chiara una spiegazione. Questa guida spiega come proporre una modifica e cosa cercano i revisori. Anche gli agenti di programmazione basati sull'IA devono seguire [AGENTS.md](./AGENTS.md).

## Prima di iniziare

**Accordo di licenza per i contributori (CLA).** La maggior parte dei contributi richiede un CLA, che attesta che hai il diritto di concederci, e ci concedi effettivamente, i diritti di utilizzare il tuo contributo. Per i dettagli, visita <https://cla.opensource.microsoft.com>. Quando apri una pull request, un bot verifica se devi firmarlo e ti indica cosa fare. Lo firmi una sola volta per tutti i repository che utilizzano il CLA di Microsoft.

**Codice di condotta.** Questo progetto segue il [Codice di condotta Open Source di Microsoft](./CODE_OF_CONDUCT.md). Invia domande o segnalazioni a [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Domande e assistenza.** Consulta [SUPPORT.md](./SUPPORT.md). Segnala privatamente una vulnerabilità di sicurezza, come descritto in [SECURITY.md](./SECURITY.md) . Non aprire una segnalazione pubblica al riguardo.

## Le traduzioni vengono generate automaticamente

> **Non modificare i file tradotti.** Tutte le traduzioni vengono completate automaticamente da [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) a partire dalla fonte inglese. Le modifiche manuali alle traduzioni non sono accettate e il traduttore le sovrascrive.

- Non aggiungere, modificare, rinominare o eliminare elementi in `translations/`, `translated_images/` o in qualsiasi altra cartella denominata `translations`.
- Per correggere un errore presente in tutte le lingue, modifica il file inglese in questo repository. Le traduzioni vengono aggiornate automaticamente.
- Per segnalare un problema in una lingua, ad esempio una formulazione errata, una formattazione non corretta o del testo non tradotto, oppure per richiedere una nuova lingua, apri una segnalazione in [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Una pull request che modifica file tradotti viene chiusa con un rimando a questa sezione.

Ulteriori dettagli sono disponibili in [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Cosa contribuire

Contributi utili:

- Correggi refusi, errori grammaticali e link non funzionanti o spostati.
- Correggi il codice che non funziona più perché è cambiata una libreria, un modello è stato ritirato o un dataset è stato spostato.
- Spiega un concetto più chiaramente oppure aggiungi testo alternativo, testo descrittivo per i link e didascalie.
- Occupati di un argomento dall'elenco «Looking for Contributions» in [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Apri una segnalazione e attendi la risposta di un responsabile prima di iniziare una nuova lezione o un nuovo progetto, aggiungere una dipendenza o uno strumento, modificare il sito, la compilazione o la CI, oppure riscrivere più lezioni.

## Linee guida

### Mantieni le modifiche contenute e spiega il motivo

Apporta una sola modifica logica per pull request. Spiega cosa è cambiato e perché («il link restituiva un errore 404», «il notebook non funzionava con la versione corrente di Keras»). I revisori leggono prima la descrizione. Aggiungi un link alla segnalazione correlata.

### Verifica che il codice funzioni

Esegui ogni notebook o script che modifichi dall'inizio alla fine, in un ambiente pulito, e indica nella pull request cosa hai eseguito. Usa Python 3.11 o 3.12 (consulta [troubleshoot.md](./troubleshoot.md)). Etichetta ogni verifica `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` oppure `NOT RUN`, specifica il comando e l'ambiente e non presentare un'esecuzione di prova come un'esecuzione completa. [AGENTS.md](./AGENTS.md) definisce le etichette e [etc/notebook-tests](./etc/notebook-tests/README.md) può eseguire un notebook e salvare le prove.

### Usa modelli attuali e supportati

Ogni modello che un esempio, un esercizio o un laboratorio chiede a chi apprende di utilizzare non deve essere deprecato, ritirato, legacy o in anteprima. Idealmente, la sua disponibilità pubblicata deve durare ancora almeno sei mesi.

Se trovi un modello deprecato, sostituiscilo. Poi riesegui e correggi ogni esempio di codice ed esercizio che lo utilizzava, e aggiorna il testo, i risultati, le schermate e le domande dei quiz che lo menzionano. Esegui il [controllo preliminare del modello](./etc/model-preflight/README.md) e incolla il relativo resoconto nella pull request. I riferimenti storici, come «GPT-3 è apparso nel 2020», mantengono i nomi originali. Le regole complete sono disponibili in [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Blocca e sincronizza le dipendenze

Blocca i pacchetti a versioni esatte nei registri pubblici (PyPI e npm). Mantieni `requirements.txt` e `.devcontainer/requirements.txt` identici. Binder ha un proprio `binder/requirements.txt`. Spiega ogni nuova dipendenza nella pull request e non includere mai credenziali o URL di origini di pacchetti private.

### Quiz

Modifica il sorgente inglese del quiz, `etc/quiz-src/questions-en.txt`. Non modificare il JSON generato in `etc/quiz-app/src/assets/translations/`. Indica nella pull request che il sorgente del quiz è cambiato, così un responsabile potrà rigenerare il JSON. Prima di modificare l'app del quiz, esegui `npm run lint` in `etc/quiz-app`.

### Link, immagini e accessibilità

Usa link relativi all'interno del repository e un testo descrittivo per i link. Verifica che ogni link aggiunto o mantenuto sia ancora raggiungibile. Aggiungi a ogni immagine un testo alternativo che descriva ciò che mostra.

### Nessun segreto o dato personale

Non includere chiavi, token, endpoint, dati personali o URL di origini di pacchetti private, e verifica che non siano presenti nemmeno negli output dei notebook.

## Elenco di controllo per le pull request

Il [modello della pull request](./.github/PULL_REQUEST_TEMPLATE.md) contiene lo stesso elenco.

- [ ] Una sola modifica logica, con una descrizione che ne spieghi il motivo.
- [ ] Solo file inglesi. Nessuna modifica in `translations/`, `translated_images/` o in qualsiasi altra cartella denominata `translations`.
- [ ] Ho eseguito ogni notebook o script che ho modificato e indico cosa è stato eseguito e cosa no.
- [ ] Ogni modello negli esempi modificati è attuale. Se ne ho sostituito uno, ho rieseguito tutto ciò che lo utilizzava e allegato il resoconto del controllo preliminare.
- [ ] I link funzionano e le immagini hanno un testo alternativo.
- [ ] Le dipendenze sono bloccate a versioni specifiche e i due file dei requisiti corrispondono.
- [ ] Nessun segreto, endpoint o dato personale.
- [ ] Ho aggiunto una voce a [changelog.md](./changelog.md) se la modifica è rilevante per chi apprende.

## Ambito editoriale e prodotti di terze parti

Questo corso insegna idee, non prodotti. Una lezione cita uno strumento, una libreria, un modello o un servizio quando aiuta chi apprende a comprendere un concetto o a completare un esercizio, e rimanda alla documentazione ufficiale. Le pull request che promuovono un prodotto, un servizio, un corso, una newsletter o un progetto personale non necessari alla lezione non rientrano nell'ambito previsto, a meno che un responsabile non abbia prima approvato la proposta in una segnalazione. Non aggiungere link di affiliazione o di tracciamento.

## Revisione e controlli automatici

Un responsabile revisiona ogni pull request. I controlli automatici includono CodeQL, un'analisi di sicurezza dei notebook e test di sicurezza e del browser per l'app del quiz. Dependabot propone aggiornamenti delle dipendenze. Le modifiche in `.github/`e a `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` e `CODE_OF_CONDUCT.md`richiedono sempre la revisione di un responsabile.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->