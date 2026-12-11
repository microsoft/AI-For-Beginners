# Quizze

Diese Quizze sind die Quizze vor und nach den Vorlesungen für den KI-Lehrplan unter https://aka.ms/ai-beginners

## Hinzufügen eines übersetzten Quizsatzes

Fügen Sie eine Quizübersetzung hinzu, indem Sie entsprechende Quizstrukturen in den `assets/translations` Ordnern. Die maßgeblichen Quizze befinden sich in `assets/translations/en`. Die Quizze sind nach Lektionen in mehrere Gruppen unterteilt. Achten Sie darauf, die Nummerierung dem richtigen Quizabschnitt zuzuordnen. Insgesamt gibt es in diesem Lehrplan 40 Quizze, wobei die Zählung bei 0 beginnt.

Bearbeiten Sie nach dem Bearbeiten der Übersetzungen die Datei index.js im Übersetzungsordner, um alle Dateien gemäß den Konventionen in zu importieren `en`.

Bearbeiten Sie die `index.js` Datei in `assets/translations` um die neuen übersetzten Dateien zu importieren.

Bearbeiten Sie dann das Dropdown-Menü in `App.vue` in dieser App, um Ihre Sprache hinzuzufügen. Stimmen Sie die lokalisierte Abkürzung auf den Ordnernamen Ihrer Sprache ab.

Bearbeiten Sie schließlich alle Quizlinks in den übersetzten Lektionen, sofern vorhanden, und fügen Sie diese Lokalisierung als Abfrageparameter hinzu: `?loc=fr` zum Beispiel.

## Projekteinrichtung

Verwenden Sie Node.js 24 LTS. Die App verwendet Vue 3 und Vite. Die Quiztexte verbleiben in den
vorhandenen Übersetzungsdateien; Vue I18n ist für die Auswahl dieser Dateien nicht erforderlich.

```
npm ci
```

### Wird für die Entwicklung kompiliert und bei Änderungen neu geladen

```
npm run serve
```

### Wird für die Produktion kompiliert und minimiert

```
npm run build
```

### Prüft den Code

```
npm run lint
```

Um verfügbare Korrekturen anzuwenden, führen Sie `npm run lint -- --fix`.

### Testet die Produktions-App

```
npx playwright install chromium
npm run build
npm test
```

Die Browsertests decken die Quiznavigation, die Bewertung, die Sprachauswahl und
nicht unterstützte Sprachparameter ab. Führen Sie `npm audit --audit-level=low` aus, um
sowohl Laufzeit- als auch Entwicklungsabhängigkeiten auf bekannte Sicherheitslücken zu überprüfen.

### Konfiguration anpassen

Siehe die [Vite-Konfigurationsreferenz](https://vite.dev/config/).

Danksagungen: Vielen Dank an die ursprüngliche Version dieser Quiz-App: https://github.com/arpan45/simple-quiz-vue

## Bereitstellung auf Azure

Hier ist eine Schritt-für-Schritt-Anleitung für den Einstieg:

1. Forken Sie ein GitHub-Repository
Stellen Sie sicher, dass sich der Code Ihrer statischen Web-App in Ihrem GitHub-Repository befindet. Forken Sie dieses Repository.

2. Erstellen einer Azure Static Web App
- Erstellen Sie ein [Azure-Konto](http://azure.microsoft.com)
- Gehen Sie zum [Azure-Portal](https://portal.azure.com) 
- Klicken Sie auf „Ressource erstellen“ und suchen Sie nach „Static Web App“.
- Klicken Sie auf „Erstellen“.

3. Static Web App konfigurieren
- Grundlagen: Abonnement: Wählen Sie Ihr Azure-Abonnement aus.
- Ressourcengruppe: Erstellen Sie eine neue Ressourcengruppe oder verwenden Sie eine vorhandene.
- Name: Geben Sie einen Namen für Ihre statische Web-App an.
- Region: Wählen Sie die Region, die Ihren Benutzern am nächsten liegt.

- #### Bereitstellungsdetails:
- Quelle: Wählen Sie „GitHub“ aus.
- GitHub-Konto: Autorisieren Sie Azure für den Zugriff auf Ihr GitHub-Konto.
- Organisation: Wählen Sie Ihre GitHub-Organisation aus.
- Repository: Wählen Sie das Repository aus, das Ihre statische Web-App enthält.
- Branch: Wählen Sie den Branch aus, von dem aus Sie bereitstellen möchten.

- #### Build-Details:
- Build-Voreinstellungen: Wählen Sie das Framework aus, mit dem Ihre App erstellt wurde (z. B. React, Angular, Vue usw.).
- App-Speicherort: Geben Sie den Ordner an, der Ihren App-Code enthält (z. B. / wenn er sich im Stammverzeichnis befindet).
- API-Speicherort: Wenn Sie eine API haben, geben Sie deren Speicherort an (optional).
- Ausgabespeicherort: Geben Sie den Ordner an, in dem die Build-Ausgabe generiert wird (z. B. build oder dist).

4. Überprüfen und erstellen
Überprüfen Sie Ihre Einstellungen und klicken Sie auf „Erstellen“. Azure richtet die erforderlichen Ressourcen ein und erstellt einen GitHub Actions-Workflow in Ihrem Repository.

5. GitHub Actions-Workflow
Azure erstellt automatisch eine GitHub Actions-Workflowdatei in Ihrem Repository (.github/workflows/azure-static-web-apps-<name>.yml). Dieser Workflow übernimmt den Build- und Bereitstellungsprozess.

6. Bereitstellung überwachen
Wechseln Sie in Ihrem GitHub-Repository zur Registerkarte „Actions“.
Sie sollten einen laufenden Workflow sehen. Dieser Workflow erstellt Ihre statische Web-App und stellt sie in Azure bereit.
Sobald der Workflow abgeschlossen ist, ist Ihre App unter der angegebenen Azure-URL live.

### Beispiel für eine Workflowdatei

Hier sehen Sie ein Beispiel dafür, wie die GitHub Actions-Workflowdatei aussehen könnte:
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