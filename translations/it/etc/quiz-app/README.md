# Quiz

Questi quiz sono quelli da svolgere prima e dopo le lezioni del programma di studi sull’IA disponibile su https://aka.ms/ai-beginners

## Aggiungere un set di quiz tradotto

Aggiungi una traduzione dei quiz creando strutture di quiz corrispondenti nelle `assets/translations` cartelle. I quiz canonici si trovano in `assets/translations/en`. I quiz sono suddivisi in diversi gruppi per lezione. Assicurati che la numerazione corrisponda alla sezione di quiz corretta. Questo programma di studi comprende 48 quiz: un quiz prima e uno dopo ciascuna delle 24 lezioni.

Dopo aver modificato le traduzioni, modifica il file index.js nella cartella delle traduzioni per importare tutti i file secondo le convenzioni indicate in `en`.

Modifica il file `index.js` in `assets/translations` per importare i nuovi file tradotti.

Quindi modifica il menu a discesa in `App.vue` in questa app per aggiungere la tua lingua. Fai corrispondere l’abbreviazione localizzata al nome della cartella della tua lingua.

Infine, se presenti, modifica tutti i link ai quiz nelle lezioni tradotte aggiungendo questa localizzazione come parametro di query: `?loc=fr` ad esempio.

## Configurazione del progetto

Usa Node.js 24 LTS. L’app usa Vue 3 e Vite. Il testo dei quiz rimane nei
file di traduzione esistenti; non è necessario Vue I18n per selezionare questi file.

```
npm ci
```

### Compila e ricarica automaticamente durante lo sviluppo

```
npm run serve
```

### Compila e minimizza per la produzione

```
npm run build
```

### Controlla il codice

```
npm run lint
```

Per applicare le correzioni disponibili, esegui `npm run lint -- --fix`.

### Verifica l’app di produzione

```
npx playwright install chromium
npm run build
npm test
```

I test del browser verificano la navigazione nei quiz, il calcolo dei punteggi, la selezione della lingua e i parametri di lingua non
supportati. Esegui `npm audit --audit-level=low` per controllare
le dipendenze sia di runtime sia di sviluppo e individuare eventuali vulnerabilità note.

### Personalizzare la configurazione

Consulta la [documentazione di riferimento sulla configurazione di Vite](https://vite.dev/config/).

Ringraziamenti: grazie agli autori della versione originale di questa app per quiz: https://github.com/arpan45/simple-quiz-vue

## Distribuzione in Azure

Ecco una guida passo passo per iniziare:

1. Crea un fork del repository GitHub
Assicurati che il codice della tua app Web statica si trovi nel tuo repository GitHub. Crea un fork di questo repository.

2. Crea un’app Web statica di Azure
- Crea un [account Azure](http://azure.microsoft.com)
- Vai al [portale di Azure](https://portal.azure.com) 
- Fai clic su “Crea una risorsa” e cerca “Static Web App”.
- Fai clic su “Crea”.

3. Configura l’app Web statica
- Nozioni di base: Sottoscrizione: seleziona la tua sottoscrizione Azure.
- Gruppo di risorse: crea un nuovo gruppo di risorse o usane uno esistente.
- Nome: assegna un nome alla tua app Web statica.
- Area: scegli l’area più vicina ai tuoi utenti.

- #### Dettagli di distribuzione:
- Origine: seleziona “GitHub”.
- Account GitHub: autorizza Azure ad accedere al tuo account GitHub.
- Organizzazione: seleziona la tua organizzazione GitHub.
- Repository: scegli il repository che contiene la tua app Web statica.
- Branch: seleziona il branch da cui vuoi eseguire la distribuzione.

- #### Dettagli della compilazione:
- Impostazioni predefinite di compilazione: scegli il framework con cui è stata creata la tua app (ad es. React, Angular, Vue ecc.).
- Percorso dell’app: specifica la cartella che contiene il codice dell’app (ad es. / se si trova nella radice).
- Percorso API: se hai un’API, specificane il percorso (facoltativo).
- Percorso di output: specifica la cartella in cui viene generato l’output della compilazione (ad es. build o dist).

4. Rivedi e crea
Controlla le impostazioni e fai clic su “Crea”. Azure configurerà le risorse necessarie e creerà un flusso di lavoro GitHub Actions nel tuo repository.

5. Flusso di lavoro GitHub Actions
Azure creerà automaticamente un file di flusso di lavoro GitHub Actions nel tuo repository (.github/workflows/azure-static-web-apps-<name>.yml). Questo flusso di lavoro gestirà il processo di compilazione e distribuzione.

6. Monitora la distribuzione
Vai alla scheda “Actions” nel tuo repository GitHub.
Dovresti vedere un flusso di lavoro in esecuzione. Questo flusso di lavoro compilerà e distribuirà la tua app Web statica in Azure.
Al termine del flusso di lavoro, la tua app sarà disponibile all’URL Azure fornito.

### File di flusso di lavoro di esempio

Ecco un esempio di come potrebbe apparire il file del flusso di lavoro GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "etc/quiz-app # App source code path"
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Risorse aggiuntive
- [Documentazione di Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentazione di GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->