# Quizze

Diese Quizze sind die Quizze vor und nach den Vorlesungen des KI-Lehrplans unter https://aka.ms/ai-beginners

## Ein übersetztes Quizset hinzufügen

Füge eine Quizübersetzung hinzu, indem du passende Quizstrukturen in den `assets/translations` -Ordnern erstellst. Die kanonischen Quizze befinden sich in `assets/translations/en`. Die Quizze sind nach Lektionen in mehrere Gruppen unterteilt. Achte darauf, dass die Nummerierung zum jeweiligen Quizabschnitt passt. Dieser Lehrplan umfasst 48 Quizze: ein Quiz vor und eines nach jeder der 24 Lektionen.

Bearbeite nach dem Übersetzen die Datei index.js im Übersetzungsordner, um alle Dateien gemäß den Konventionen in `en`.

Bearbeite die `index.js` -Datei in `assets/translations` , um die neuen übersetzten Dateien zu importieren.

Bearbeite anschließend das Dropdown-Menü in `App.vue` in dieser App, um deine Sprache hinzuzufügen. Stimme die lokalisierte Abkürzung auf den Ordnernamen deiner Sprache ab.

Bearbeite schließlich alle Quizlinks in den übersetzten Lektionen, sofern vorhanden, und füge diese Lokalisierung als Abfrageparameter hinzu: `?loc=fr` zum Beispiel.

## Projekteinrichtung

Verwende Node.js 24 LTS. Die App nutzt Vue 3 und Vite. Der Quiztext bleibt in den
vorhandenen Übersetzungsdateien; Vue I18n wird nicht benötigt, um diese Dateien auszuwählen.

```
npm ci
```

### Kompiliert und lädt während der Entwicklung automatisch neu

```
npm run serve
```

### Kompiliert und minimiert für die Produktion

```
npm run build
```

### Überprüft den Code

```
npm run lint
```

Um verfügbare Korrekturen anzuwenden, führe `npm run lint -- --fix`.

### Testet die Produktions-App

```
npx playwright install chromium
npm run build
npm test
```

Die Browsertests prüfen die Quiznavigation, die Punktevergabe, die Sprachauswahl und
nicht unterstützte Sprachparameter. Führe `npm audit --audit-level=low` aus, um
sowohl Laufzeit- als auch Entwicklungsabhängigkeiten auf bekannte Sicherheitslücken zu prüfen.

### Konfiguration anpassen

Siehe die [Referenz zur Vite-Konfiguration](https://vite.dev/config/).

Danksagung: Vielen Dank an die ursprüngliche Version dieser Quiz-App: https://github.com/arpan45/simple-quiz-vue

## Bereitstellung auf Azure

Hier findest du eine Schritt-für-Schritt-Anleitung für den Einstieg:

1. Forke das GitHub-Repository
Stelle sicher, dass sich der Code deiner statischen Web-App in deinem GitHub-Repository befindet. Forke dieses Repository.

2. Eine Azure Static Web App erstellen
- Erstelle ein [Azure-Konto](http://azure.microsoft.com)
- Rufe das [Azure-Portal](https://portal.azure.com) 
- auf. Klicke auf „Create a resource“ und suche nach „Static Web App“.
- Klicke auf „Create“.

3. Die Static Web App konfigurieren
- Grundlagen: Abonnement: Wähle dein Azure-Abonnement aus.
- Ressourcengruppe: Erstelle eine neue Ressourcengruppe oder verwende eine vorhandene.
- Name: Gib deiner statischen Web-App einen Namen.
- Region: Wähle die Region aus, die deinen Nutzern am nächsten liegt.

- #### Bereitstellungsdetails:
- Quelle: Wähle „GitHub“ aus.
- GitHub-Konto: Erteile Azure die Berechtigung, auf dein GitHub-Konto zuzugreifen.
- Organisation: Wähle deine GitHub-Organisation aus.
- Repository: Wähle das Repository aus, das deine statische Web-App enthält.
- Branch: Wähle den Branch aus, von dem aus du bereitstellen möchtest.

- #### Builddetails:
- Build-Voreinstellungen: Wähle das Framework aus, mit dem deine App erstellt wurde (z. B. React, Angular, Vue usw.).
- App-Speicherort: Gib den Ordner an, der deinen App-Code enthält (z. B. / wenn sich die App im Stammverzeichnis befindet).
- API-Speicherort: Wenn du eine API hast, gib ihren Speicherort an (optional).
- Ausgabespeicherort: Gib den Ordner an, in dem die Build-Ausgabe erstellt wird (z. B. build oder dist).

4. Überprüfen und erstellen
Überprüfe deine Einstellungen und klicke auf „Create“. Azure richtet die erforderlichen Ressourcen ein und erstellt einen GitHub-Actions-Workflow in deinem Repository.

5. GitHub-Actions-Workflow
Azure erstellt automatisch eine GitHub-Actions-Workflow-Datei in deinem Repository (.github/workflows/azure-static-web-apps-<name>.yml). Dieser Workflow übernimmt den Build- und Bereitstellungsprozess.

6. Bereitstellung überwachen
Wechsle zum Tab „Actions“ in deinem GitHub-Repository.
Dort sollte ein Workflow ausgeführt werden. Dieser Workflow erstellt und stellt deine statische Web-App in Azure bereit.
Sobald der Workflow abgeschlossen ist, ist deine App unter der bereitgestellten Azure-URL verfügbar.

### Beispiel für eine Workflow-Datei

So könnte die GitHub-Actions-Workflow-Datei beispielsweise aussehen:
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

### Weitere Ressourcen
- [Dokumentation zu Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentation zu GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->