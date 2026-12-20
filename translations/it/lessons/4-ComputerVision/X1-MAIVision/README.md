# Facoltativo: generare e modificare immagini con un modello di immagini MAI

> **Stato: testato dal vivo su un modello, con limitazioni.** L'11 dicembre 2026, le `generate` e `edit` operazioni, l'accesso con Microsoft Entra ID, i controlli delle dimensioni, il budget per le immagini e i messaggi di errore relativi a un nome di distribuzione errato e a troppe richieste (429) sono stati verificati con una distribuzione di test privata di un modello di immagini MAI. L'accesso con chiave API, gli errori dei filtri dei contenuti, i reindirizzamenti, le modifiche JPEG e multi-immagine e le dimensioni superiori a 1.048.576 pixel non sono stati **non** eseguiti dal vivo (solo alcuni sono stati testati con un server fittizio locale). Il modello di test verrà ritirato il 2027-05-01, quindi non soddisfa il requisito di sei mesi di questo corso; questo laboratorio non indica alcun modello predefinito né ne consiglia uno. Vedi [Prima di iniziare](#before-you-start).

Questo è un laboratorio ospitato **facoltativo** . Il resto delle lezioni sulla visione artificiale si svolge sul tuo computer. Questo laboratorio usa un modello nel cloud, quindi richiede un account Azure e un modello distribuito, e ha un costo per immagine.

## Cosa imparerai

- Come chiedere a un modello di immagini di **generare** un'immagine a partire dal testo.
- Come chiedergli di **modificare** un'immagine che gli fornisci.
- Come mantenere un laboratorio contenuto e conveniente con un budget per le immagini integrato.
- Come usare responsabilmente le immagini generate.

## Cosa possono e non possono fare i modelli di immagini MAI

I modelli di immagini MAI ricevono **testo e immagini e producono un'immagine**. Creano e modificano immagini.

Non **riescono** a guardare un'immagine e a dire cosa vi è raffigurato. In base alle pagine di Microsoft Learn che abbiamo consultato l'11 dicembre 2026, nessun modello MAI esegue classificazione di immagini, rilevamento di oggetti o segmentazione. Per questo le lezioni sulla classificazione, sul rilevamento e sulla segmentazione di questa sezione restano come sono. Lo scopo di quelle lezioni è imparare come funzionano tali modelli.

## Prima di iniziare

### Controlla prima il ciclo di vita del modello

La disponibilità dei modelli cambia rapidamente. Il **2026-12-11** abbiamo trovato quanto segue:

| Famiglia di modelli | Informazioni riportate da Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Anteprima, **ritirato il 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Indicato come GA nel [programma di ritiro](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) con ritiro previsto il **2027-05-01**. La [pagina dei modelli](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) li indica come Anteprima. In questo caso, Learn si contraddice. |
| MAI-Image-2.7, 2.7-Flash | Anteprima. Nessuna voce ancora nel programma di ritiro. |

Quindi **nessun modello di immagini MAI era sia generalmente disponibile sia sufficientemente lontano dal ritiro** quando è stata scritta questa lezione. Apri il programma di ritiro, scegli un modello ancora disponibile e usa il nome della sua distribuzione dove questa lezione indica `<your-deployment-name>`. Il programma è la fonte attendibile, non questa tabella.

### Costo

Ogni immagine ha un costo. Non siamo riusciti a leggere il prezzo attuale (la pagina dei prezzi di Azure carica i valori tramite script). Controlla la [pagina dei prezzi di Azure](https://azure.microsoft.com/pricing/) prima di iniziare. Un esempio pubblicato da Microsoft indicava $0.05 per immagine per MAI-Image-2.5, che è stato ritirato: quindi non fare affidamento su quel dato.

Il notebook usa **5 immagini** e si ferma a **10**. Modifica il budget solo se hai compreso il costo.

### Limiti di frequenza

I nuovi account possono avere limiti bassi. Learn indica per il tier 1 6 richieste al minuto per i modelli 2.6 e 2 al minuto per i modelli 2.5, mentre il tier 0 (gratuito) è a 0. Se ricevi un errore di «troppe richieste» (HTTP 429, codice `RateLimitReached`), attendi il tempo indicato dal servizio nell' `retry-after-ms` intestazione (il messaggio lo mostra in secondi) e riprova. Una distribuzione con capacità molto ridotta restituisce spesso questo errore, anche per richieste singole consecutive. Il codice non ritenta per te, intenzionalmente, così non paghi mai per un nuovo tentativo nascosto. Un errore 429 non ha prodotto immagini, quindi non viene conteggiato nel budget per le immagini.

Altri due aspetti osservati nel test dal vivo: un nome di distribuzione errato restituisce HTTP 404 con codice `DeploymentNotFound`, mentre una modifica restituisce un PNG le cui dimensioni non sempre corrispondono a quelle dell'immagine di input (un'immagine di input da 768 x 768 è stata restituita a 1024 x 1024), quindi leggi le dimensioni del risultato invece di darlo per scontato.

### Cosa ti serve

- Una sottoscrizione Azure e una risorsa Microsoft Foundry.
- Un modello di immagini MAI distribuito. Per la distribuzione serve un ruolo come Collaboratore Servizi cognitivi.
- L'autorizzazione a chiamare il modello. Non siamo riusciti a trovare quale ruolo del piano dati richiede Entra ID, quindi chiedi al proprietario della risorsa.
- Python 3 (i test offline sono stati eseguiti con la versione 3.13).

## Configurazione

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Imposta queste variabili di ambiente. Il notebook le legge e non le stampa mai.

| Variabile | Significato |
|---|---|
| `MAI_ENDPOINT` | L'indirizzo della risorsa, ad esempio `https://<resource>.services.ai.azure.com` (senza percorso finale) |
| `MAI_IMAGE_DEPLOYMENT` | Il nome assegnato alla distribuzione. Non esiste un valore predefinito. |
| `MAI_API_KEY` | Facoltativa. Se non è impostata, il codice esegue l'accesso con Microsoft Entra ID. |

**Preferisci Entra ID.** Usa il tuo accesso personale (ad esempio dopo `az login`) e non c'è alcun segreto che possa essere divulgato. Usa una chiave solo se necessario, conservala in una variabile di ambiente e non incollarla mai in un notebook né inserirla in un commit.

## Esegui il laboratorio

Apri [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) ed eseguilo cella per cella. Il notebook:

1. Si connette e controlla le impostazioni prima di inviare qualsiasi richiesta.
2. Genera l'immagine di una tazza.
3. Modifica quell'immagine.
4. Disegna uno schizzo approssimativo con Pillow e trasformalo in un'immagine.
5. Confronta un prompt vago con uno specifico.
6. Mostra quanto budget rimane.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) è un client semplice che puoi leggere. Controlla le dimensioni delle immagini **prima** dell'invio: ciascun lato deve essere di almeno 768 pixel e il totale non deve superare 1.048.576 pixel per impostazione predefinita (il limite documentato più restrittivo, quindi funziona ovunque). Alcuni modelli ne consentono di più; la scheda del modello MAI Image 2.7 indica 4.194.304. Puoi specificare valori maggiori `Limits` se il tuo modello lo consente.

Per eseguire i test offline (non serve Azure):

```bash
python -m unittest discover -s tests -v
```

## Usa le immagini responsabilmente

Anche con i filtri di sicurezza di Microsoft, i modelli di immagini possono comunque produrre immagini dannose o ingiuste. Learn indica la violenza, i contenuti sessuali, le figure pubbliche e i marchi registrati come aree a rischio.

- **Non** generare o modificare immagini di persone reali senza il loro consenso, né per imitare qualcuno.
- **Non** modificare foto di minori. Per impostazione predefinita, le modifiche fotorealistiche dei minori vengono bloccate.
- **Non** usare dati personali sensibili come prompt o immagini di input.
- Le persone generate possono riflettere i pregiudizi presenti nei dati di addestramento. Esamina l'intero insieme, non una sola immagine.
- **Dichiara che è stata generata dall'IA** quando condividi un'immagine. Nell'articolo che abbiamo letto non abbiamo trovato informazioni su metadati integrati di provenienza o filigrana, quindi non dare per scontato che il file lo indichi autonomamente.

Se una richiesta viene bloccata da un filtro, il codice genera `MAIContentFilterError`. Il formato effettivo dell'errore non è documentato, quindi il codice lo rileva cercando nel messaggio. Consideralo un'ipotesi plausibile.

## Per approfondire

- [Distribuire e usare modelli di immagini MAI in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Programma di ritiro dei modelli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Esempi di Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (cerca le `mai-image` cartelle)
- Lezioni correlate: [GAN](../10-GANs/README.md) e [Reti multimodali](../../X-Extras/X1-MultiModal/README.md)

## Compito

Svolgi il [compito](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->