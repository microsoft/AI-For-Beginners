# Microsoft Foundry in der Cloud verwenden (Optionaler Zusatz)

> **Live anhand eines Foundry-Projekts mit einer GlobalStandard-gpt-5.4-mini-Bereitstellung validiert, 2026-12-11**, nur mit einer nativen Bereitstellung. **Nicht live validiert:** Projektverbindungen, andere Modelle, Foundry User als einzige Rolle, HTTP-429-Limits, fehlerhafte Toolargumente und jedes System außer Windows mit Python 3.13 (siehe [Was wir getestet haben und was nicht](#what-we-tested-and-what-we-did-not)).
>
> **Für diesen Zusatz ist ein Azure-Abonnement erforderlich; es können Kosten entstehen** (siehe [Kosten](#cost)). Wenn Sie kein Abonnement haben, beginnen Sie mit [Foundry Local](../X2-FoundryLocal/README.md), das ein Modell ohne Konto auf Ihrem eigenen Computer ausführt.

Willkommen! Bei den meisten Lektionen des Kurses wird Ihr Code auf Ihrem eigenen Computer ausgeführt. Dieser optionale Zusatz zeigt, was sich ändert, wenn das Modell in der **Cloud**, innerhalb eines **Microsoft Foundry-Projekts** ausgeführt wird, das Ihnen oder Ihrer Lehrkraft gehört. Sie senden eine erste Anfrage, erfahren, wie Modelle ein Projekt erreichen, erstellen einen kleinen **Prompt-Agenten**, und führen dann dieselben 20 Kennzeichnungsfragen über zwei Wege des **Microsoft Agent Frameworks**, aus, damit Sie die Wege anhand einer festen Bewertungsrubrik vergleichen können.

Keine der anderen Lektionen hängt von dieser ab. Sie können sie also jetzt überspringen und jederzeit wieder aufnehmen.

| Teil | Datei | Ihre Aufgabe |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Finden Sie heraus, welches Modell sich hinter dem Namen Ihrer Bereitstellung verbirgt, und senden Sie dann eine kurze, erfundene Eingabeaufforderung |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Lernen Sie die zwei Wege kennen, auf denen ein Modell ein Projekt erreicht, und listen Sie auf, was Ihr Projekt hat (schreibgeschützt) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Erstellen Sie einen versionierten Prompt-Agenten unter einem Einweg-Namen, rufen Sie ihn auf und löschen Sie ihn |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Führen Sie dieselben Fragen und dieselbe Bewertungsrubrik über zwei Agent-Framework-Wege aus und vergleichen Sie sie |
| 5 (optional) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Führen Sie dieselben Fragen mit und ohne eine kleine, reine Text- **Agentenfähigkeit**, aus und sehen Sie, wann das Modell sie lädt |

## Was Sie lernen werden

* Was ein Foundry-Projekt, ein Projektendpunkt und eine Modellbereitstellung sind
* Wie Sie sich statt mit einem API-Schlüssel mit Microsoft Entra ID anmelden und welche Rolle Sie benötigen
* Wie Sie mit dem Azure AI Projects SDK eine Anfrage an die Responses API senden und überprüfen, welches Modell tatsächlich hinter einem Bereitstellungsnamen steckt
* Der Unterschied zwischen einer nativen Bereitstellung und einer Projektverbindung zu einem Modell in einer anderen Ressource
* Wie Sie einen versionierten Prompt-Agenten erstellen, aufrufen und löschen
* Wie sich ein anwendungseigener Agent von einem dienstverwalteten unterscheidet, wenn dieselbe Aufgabe und dieselbe Bewertungsrubrik verwendet werden
* Wie Sie Antworten anhand einer festen Bewertungsrubrik bewerten, den Nenner angeben und einen Fehler manuell überprüfen
* Was eine Agentenfähigkeit ist, wie sie Schritt für Schritt ein Modell erreicht und wie Sie eine Fähigkeit überprüfen, bevor Sie ihr vertrauen (optionaler Teil 5)
* Was eine erste Anfrage, ein Agentenlauf und eine vollständige Lektion kosten können, bevor Sie sie ausführen

## Was ist Microsoft Foundry?

**Microsoft Foundry** ist die Cloudplattform von Microsoft zum Erstellen von KI-Apps und Agenten. Sie organisieren Ihre Arbeit in einem **Projekt**. Ein Projekt enthält Ihre **Modellbereitstellungen**, Ihre Agenten und Ihre Verbindungen zu anderen Ressourcen und hat eine Webadresse, den **Projektendpunkt**. Ihr Code meldet sich mit **Microsoft Entra ID**, an, dem Anmeldedienst, der Ihr Azure-Konto schützt. Der Dienst bestimmt über eine **Rolle**.

Einige Begriffe, die in diesem Zusatz verwendet werden:

| Begriff | Bedeutung hier |
|---|---|
| Foundry-Projekt | ein Arbeitsbereich in Ihrem Azure-Abonnement, der Ihre Bereitstellungen, Agenten und Verbindungen enthält |
| Projektendpunkt | die Webadresse Ihres Projekts im Format `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Sie ist kein Geheimnis, sollte aber nicht öffentlich veröffentlicht werden |
| Modellbereitstellung | eine benannte Instanz eines Modells, die Ihr Projekt aufrufen kann. Wer sie erstellt, wählt ihren Namen. Ein Bereitstellungsname ist also ein Spitzname und kein Beleg dafür, um welches Modell es sich handelt |
| Responses API | das Anfrageformat, mit dem die Skripte eine Eingabeaufforderung senden und eine Antwort erhalten. An einem Projektendpunkt ist es mit der OpenAI Responses API kompatibel |
| Microsoft Entra ID | Microsofts Anmeldedienst. Sie melden sich einmal mit `az login`an, und die Skripte verwenden diese Anmeldung wieder. Ein API-Schlüssel wird nicht verwendet |
| Rolle | eine Gruppe von Berechtigungen in Azure. Die Rolle mit den geringsten Berechtigungen für diesen Zusatz ist **Foundry User** (siehe [Die benötigte Rolle](#the-role-you-need-foundry-user)) |
| Token | ein kleines Textstück, etwa ein kurzes Wort oder ein Wortteil. Modelle lesen und schreiben Tokens, und der Dienst rechnet üblicherweise pro Token ab |
| Prompt-Agent | ein Modell, Anweisungen und optionale Tools, die unter einem Namen und einer Versionsnummer in Ihrem Projekt gespeichert sind |
| Tool | eine gewöhnliche Funktion, deren Ausführung das Modell Ihren Code *bitten* kann. Hier ist es eine schreibgeschützte Suche in einer Kurslektion |
| Microsoft Agent Framework | Microsofts Open-Source-Bibliothek zum Erstellen von Agenten in Python und .NET. Dieser Zusatz verwendet das Python-Paket |

Foundry wurde im Lauf der Zeit umbenannt. Auf älteren Seiten und Screenshots steht möglicherweise *Azure AI Foundry* oder *Azure AI Studio*, und auch die Rollen wurden umbenannt. Im Foundry-Portal gibt es einen **New Foundry** Umschalter. Stellen Sie sicher, dass er aktiviert ist, denn die folgenden Schritte beziehen sich auf das neue Portal.

## Foundry Local oder ein gehostetes Foundry-Projekt?

Beide Wege verwenden das Wort *Foundry*, , aber es handelt sich um unterschiedliche Dinge. Foundry Local führt ein Modell auf Ihrem Computer aus. Ein gehostetes Foundry-Projekt führt es in der Cloud aus.

| | Foundry Local ([der andere Zusatz](../X2-FoundryLocal/README.md)) | Gehostetes Foundry-Projekt (dieser Zusatz) |
|---|---|---|
| Wo das Modell ausgeführt wird | auf Ihrem eigenen Computer | in der Cloud, in der Azure-Region Ihrer Bereitstellung |
| Was Sie benötigen | kein Konto, keinen Schlüssel und keine Zahlung | ein Azure-Abonnement, ein Foundry-Projekt, eine Modellbereitstellung und eine Rolle |
| Kosten | keine für den Dienst. Es verwendet Prozessor und Speicherplatz Ihres Computers | üblicherweise Abrechnung pro Token, sodass jeder Lauf etwas kostet |
| Anmeldung | keine | Microsoft Entra ID (`az login`) |
| Welches Modell | das von Ihnen ausgewählte und heruntergeladene | das hinter dem Namen Ihrer Bereitstellung. Ein Name ist keine Identität, daher liest Skript 01 ihn aus |
| Wohin Ihr Text gelangt | Eingabeaufforderungen und Antworten werden auf Ihrem Computer verarbeitet | Ihre Eingabeaufforderungen werden an den Dienst gesendet. Verwenden Sie nur erfundene oder mit Einwilligung bereitgestellte Daten |
| Wer das Modell verfügbar hält | Sie, als Datei auf Ihrem Datenträger | der Dienst und der Eigentümer der Bereitstellung. Modelle werden nach einem veröffentlichten Zeitplan außer Betrieb genommen |
| Was schiefgehen kann | ein großer Download, ein langsamer Computer | Anmelde- oder Rollenprobleme, Kontingentbeschränkungen (HTTP 429), eine fehlende oder außer Betrieb genommene Bereitstellung, eine unerwartete Rechnung |
| Geeignet für | Lernen ohne Konto | ein gemeinsames Klassenprojekt, Agenten, die ein Dienst für Sie speichert, und das Einüben der Gewohnheiten, die echte Projekte erfordern |

Wenn all dies neu für Sie ist, machen Sie zuerst den [Foundry-Local-Zusatz](../X2-FoundryLocal/README.md) zuerst. Er ist die erste Stufe: Dafür ist kein Abonnement nötig, und er vermittelt die Bewertungsgrundlagen, die dieser Zusatz wiederverwendet.

Ein gehostetes Modell kann auch direkt über die Adresse der Azure-Ressource aufgerufen werden, die es enthält, ohne ein Projekt. Dieser Weg bietet keine Agenten, Auswertungen oder Foundry-Plattformtools. Daher wird er in diesem Zusatz nicht verwendet und wurde von uns nicht getestet.

## Wem gehört was?

Skript 01 ist der einfachste Fall: Ihr Code sendet eine Eingabeaufforderung direkt an eine Bereitstellung in Ihrem Projekt, und außer der Antwort wird nichts gespeichert (siehe [Kosten](#cost)). Skripte 03 und 04 fügen *Agenten*, hinzu, und das Wort *Agent* kann zwei verschiedene Bedeutungen haben. Lesen Sie diese Tabelle, bevor Sie Skript 04 ausführen:

| | Weg 1: anwendungseigen (`Agent` + `FoundryChatClient`) | Weg 2: dienstverwaltet (`FoundryAgent`) |
|---|---|---|
| Was es ist | ein `Agent` Objekt, das in Ihrem Python-Prozess lebt und Ihre Bereitstellung aufruft | ein Client für einen Agenten, der in Ihrem Projekt gespeichert und an einen Namen und eine Versionsnummer gebunden ist |
| Wem die Anweisungen und die Bewertungsrubrik gehören | Ihr Skript | die gespeicherte Agentenversion (Skript 04 erstellt eine Einwegversion aus demselben Text) |
| Wer das Tool deklariert | Ihr Skript | die gespeicherte Agentenversion |
| Wer die Funktion ausführt | Ihr Skript | Ihr Skript. Der Dienst führt `lookup_lesson`nie aus; er fordert Ihren Code zur Ausführung auf |
| Welches Modell | die Bereitstellung, die in `FOUNDRY_MODEL_DEPLOYMENT` | dem Modell (oder der Verbindung) angegeben ist, die in der Agentenversion gespeichert ist. Agent Framework erhält für diesen Weg keine Modelleinstellung |
| Was in Ihrem Projekt gespeichert wird | Antworten, standardmäßig 30 Tage lang aufbewahrt | der Agent und seine Versionen sowie Antworten |
| Was Sie bereinigen müssen | nichts, was Sie manuell erstellt haben | den Einweg-Agenten. Die Skripte löschen ihn in einem `finally` Block |
| Wofür Sie bezahlen | Modell-Tokens | Modell-Tokens (ein Agentenlauf wird für seine Modellaufrufe sowie für beliebige Tools abgerechnet; dieser Zusatz verwendet kein dienstseitiges Tool) |

* **Jede Frage beginnt neu** bei beiden Wegen. Innerhalb einer Frage verweist die Folgeanfrage nach einem Toolaufruf anhand seiner ID auf die vorherige Antwort: Beide Wege senden `previous_response_id` für diese Folgeanfrage. Unser Live-Lauf bestätigte, dass ein echter Dienst diese Folgeanfrage in Skript 03 und in beiden Wegen von Skript 04 akzeptiert.
* Ein `Agent` in Ihrem Python-Prozess ist **kein** von Foundry gehosteter Agent. Das Bereitstellen eines gehosteten Agenten und das Erstellen von Systemen mit mehreren Agenten liegen außerhalb des Umfangs dieses Zusatzes.
* Die Skripte verwenden keine ältere Assistants-API (Threads und Läufe) und keine ausschließlich in der Vorschau verfügbare Funktion.

## Bevor Sie beginnen

Im Unterricht richtet Ihre Lehrkraft üblicherweise das Projekt, die Bereitstellung und die Rolle ein. Wenn Sie allein arbeiten, zeigt Microsofts [Schnellstart zum Einrichten von Foundry-Ressourcen](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) wie es geht.

| Was Sie benötigen | Details |
|---|---|
| Ein Azure-Abonnement | Ihr eigenes, das Ihrer Schule oder das Ihrer Lehrkraft. Dieser Zusatz kann Kosten verursachen; lesen Sie daher zuerst [Kosten](#cost) zuerst |
| Ein Foundry-Projekt | erstellt im Foundry-Portal unter [ai.azure.com](https://ai.azure.com) mit aktiviertem Umschalter **New Foundry** . Sie benötigen den Projektendpunkt |
| Eine Modellbereitstellung in diesem Projekt | eine Bereitstellung mit einem Modell, das die Responses API und Toolaufrufe unterstützt, in einer Region, in der Sie über Kontingent verfügen. Dieser Zusatz empfiehlt kein Modell: Fragen Sie Ihre Lehrkraft, welche Bereitstellung zu verwenden ist. Sie sollte mindestens sechs Monate nach Ihrem Unterricht verfügbar bleiben. Prüfen Sie daher ihr Ablaufdatum. |
| Microsoft-Entra-Anmeldung | die Azure CLI, angemeldet mit `az login` ([installieren Sie sie](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Eine Rolle | **Foundry User** für Ihr Projekt oder dessen Foundry-Ressource (siehe unten) |
| Python | 3.11 bis 3.14. Außerhalb dieses Bereichs werden die Skripte mit einer Meldung beendet. Unser Live-Lauf verwendete Python 3.13.14 unter Windows. Unsere Offline-Tests bestehen unter Windows mit Python 3.11, 3.12, 3.13 und 3.14 |
| Speicherplatz | etwa 110 MB für die Python-Pakete |
| Zeit | einmal unter Windows gemessen, daher keine Garantie: Skript 01 dauerte etwa 10 Sekunden, Skript 03 etwa 24 (die Agentenerstellung dauerte davon etwa 11)Sekunden, Skript 04 mit `--limit 5` etwa 36 und Skript 04 vollständig etwa 78. Die Anmeldung kann etwa eine Sekunde hinzufügen, während die Anmeldebibliothek andere Anmeldequellen ausprobiert, bevor sie Ihre `az login` Sitzung verwendet. Der erste Start jedes Skripts kann länger dauern, weil Python große Pakete lädt (30 bis 60 Sekunden bei einigen unserer Offline-Läufe auf einem ausgelasteten Windows-Computer) |

Wenn Sie Python für den Kurs noch nicht eingerichtet haben, beginnen Sie mit [So führen Sie den Code aus](../../0-course-setup/how-to-run.md).

### Die benötigte Rolle: Foundry User

**Foundry User** ist die Rolle mit den geringsten Berechtigungen, die Microsoft Learn für Personen empfiehlt, die Agenten erstellen und testen und bereitgestellte Modelle verwenden. Bitten Sie um diese Rolle, nicht um Owner oder Contributor. **Wir haben nicht überprüft, ob Foundry User ausreicht (NICHT VERIFIZIERT):** das Konto, das wir für unseren Live-Lauf verwendet haben, verfügte auch über umfassendere Rollen. Der Lauf zeigt daher nicht, was Foundry User allein ermöglicht.

* **Name:** Foundry User hieß **Azure AI User** bis Microsoft die Foundry-Rollen umbenannte. Die Berechtigungen haben sich nicht geändert. Auf älteren Seiten und an einigen Stellen im Portal wird möglicherweise noch der alte Name angezeigt, während die Umbenennung ausgerollt wird.
* **Geltungsbereich:** Auf der Rollenseite von Microsoft steht, dass sie der **Foundry-Ressource**, und in der SDK-Übersicht steht, dass sie dem **Foundry-Projekt**. Fordere sie für das Projekt an. Wenn die Anmeldung oder Aufrufe weiterhin fehlschlagen, fordere sie für die Ressource an. Wir haben nicht überprüft, welcher Geltungsbereich für jeden Aufruf in diesem Zusatz ausreicht.
* **Was sie nicht kann:** Projekte oder Konten erstellen, Modelbereitstellungen verwalten oder Agents veröffentlichen. Dieser Zusatz benötigt nichts davon.
* **Die schreibgeschützten Abfragen:** Die Skripte 01 und 04 lesen die Details deiner Bereitstellung aus, und Teil 2 listet Bereitstellungen und Verbindungen auf. Diese Abfragen funktionierten bei unserem Live-Durchlauf, aber das Konto hatte umfassendere Rollen. Daher haben wir nicht überprüft, ob Foundry User allein zum Lesen ausreicht. Wenn eine Abfrage abgelehnt wird, gibt das Skript an, dass die Modellidentität `UNVERIFIED` und macht mit der von dir angegebenen Bereitstellung weiter. Es wechselt niemals zu einer anderen.
* **Wer sie zuweist:** ein Besitzer des Projekts oder der Ressource. Im Foundry-Portal öffnet ein Besitzer **Verwalten**, dann **Projektdetails**, dann **Benutzer**, dann **Benutzer hinzufügen**.
* **In Skripten:** Microsoft Learn empfiehlt, während der Umbenennung die Definitions-ID einer Rolle anstelle ihres Namens zu verwenden. Dieser Zusatz weist keine Rollen im Code zu und benötigt daher weder das eine noch das andere.

Die Skripte verwenden niemals einen API-Schlüssel. Schlüssel umgehen die Rollenprüfungen, deshalb verwenden wir ausschließlich Microsoft Entra ID. Die [Rollenseite](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) enthält die Details.

### Region und Kontingent

Eine Bereitstellung befindet sich in einer Azure-Region, und nicht jedes Modell ist in jeder Region verfügbar. Für jede Bereitstellung gilt ein **Kontingent**: ein Limit, das pro Abonnement, Region und Modell festgelegt und in Token pro Minute gemessen wird. Wenn viele Lernende eine Bereitstellung gemeinsam nutzen oder du Skript 04 mehrmals hintereinander ausführst, kann der Dienst mit **HTTP 429** (zu viele Anfragen). Das Skript meldet dann „Raten- oder Kontingentlimit (HTTP 429)“. Warte eine Minute und führe es erneut aus, oder bitte deine Lehrkraft um ein höheres Kontingent. Für einen kleineren Durchlauf verwende `python 04_agent_framework.py --limit 5`. Zum Anzeigen des Kontingents kann eine weitere Rolle erforderlich sein. Bitte deine Lehrkraft darum.

Weitere Informationen findest du auf den Seiten von Microsoft zu [Kontingenten](https://learn.microsoft.com/azure/foundry/how-to/quota) und zur [regionalen Verfügbarkeit](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Kosten

> **Die Ausführung dieser Skripte ist nicht kostenlos.** Wir haben Anfragezahlen und Token einmal bei einem Live-Durchlauf gemessen, nennen aber keine Preise und können dir nicht sagen, wie viel es gekostet hat. Verwende diesen Abschnitt, um die Kosten vor der Ausführung abzuschätzen.

* Bereitstellungstypen mit Standardabrechnung werden **pro Token**: abgerechnet: für die Token in deiner Eingabeaufforderung und die Token in der Antwort. Ein *bereitgestellter* Bereitstellungstyp wird für reservierte Kapazität stundenweise abgerechnet, unabhängig davon, ob Anfragen verarbeitet werden. Skript 01 gibt den Typ deiner Bereitstellung aus.
* Ein Agent-Durchlauf wird für seine Modellaufrufe sowie für alle Tools abgerechnet, die der Dienst ausführt. Dieser Zusatz verwendet keine dienstseitigen Tools.
* Wir nennen keine Preise, da sie vom Modell, der Region und dem Bereitstellungstyp abhängen. Verwende Microsofts [Leitfaden zur Kostenschätzung](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) zusammen mit deiner eigenen Preisliste.

| Skript | Gesendete Anfragen (mindestens) | davon Modellaufrufe (mindestens) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| die Auflistung in Teil 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (alle 20 Fragen) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (alle 20 Fragen) | 41 | 40 |

*Anfragen* umfassen die schreibgeschützten Abfragen sowie die Aufrufe zum Erstellen und Löschen eines Agents. *Modellaufrufe* sind die Responses-Anfragen, bei denen Token verwendet werden. Die Zahlen sind **Mindestwerte**: Dabei wird angenommen, dass das Modell das Tool einmal für die Tool-Frage aufruft und nie bei einer Beschriftungsfrage. Wenn es das Tool häufiger aufruft, sendet das Skript mehr Anfragen, bis zu einem festen Limit. Bei unserem Live-Durchlauf des vollständigen Skripts 04 wurden 49 Anfragen gesendet, davon 45 Modellaufrufe, weil das Modell in Route 2 das Tool bei einer Beschriftungsfrage aufrief. Für Skript 05 besteht das Minimum aus einer Abfrage der Bereitstellung sowie einem Modellaufruf pro Frage in jedem der beiden Durchläufe. Jedes Mal, wenn das Modell den Skill lädt oder eine seiner Dateien liest, sendet Durchlauf B einen weiteren Modellaufruf (bis zu 3 weitere pro Frage), und jeder dieser Aufrufe wiederholt den Text des Skills, sodass die Eingabetokenzahl steigt. Bei unserem einen Live-Durchlauf `--limit 5` wurden 13 Modellaufrufe ausgeführt (5 in Durchlauf A und 8 in Durchlauf B), und Durchlauf B las 6.706 Eingabetoken, verglichen mit 624 in Durchlauf A.

Ein vollständiger Durchlauf von Skript 04 verwendet ungefähr 10.000 bis 15.000 Token. Das ist eine grobe Schätzung anhand des Umfangs der Eingabeaufforderungen. Bei unserem einen Live-Durchlauf wurden insgesamt etwa 12.400 Token für beide Routen gemessen. Skript 04 gibt nach Abschluss die tatsächlichen Gesamtwerte aus.

* Es kann 8 bis 24 Stunden dauern, bis Kostendaten in Azure angezeigt werden. Ein Budget in Azure Cost Management sendet Warnungen, stoppt aber keine Ausgaben. Siehe [Kosten verwalten](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Lösche, was du nicht mehr benötigst (siehe [Schritt 9](#step-9-clean-up)).

## Schritte

Führe alle Befehle in diesem Ordner aus (`lessons/X-Extras/X3-Foundry`), im selben Terminalfenster.

### Schritt 1: Virtuelle Umgebung erstellen und Pakete installieren

Eine **virtuelle Umgebung** ist ein privater Ordner mit Python-Paketen. Dadurch bleiben diese Pakete von der `ai4beg` Umgebung des Kurses getrennt.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS oder Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` fixiert die genauen Versionen, die wir getestet haben. Es gibt neuere Versionen, die wir nicht getestet haben. Wenn du ein Upgrade durchführst, führe zuerst die Offline-Tests aus (siehe [Offline-Tests ausführen](#run-the-offline-tests)).

### Schritt 2: Anmelden

```text
az login
```

Ein Browserfenster wird geöffnet. Wähle das Konto mit der Rolle **Foundry User** aus. Wenn du mehreren Mandanten angehörst (Organisationen), füge `--tenant <your-tenant-id>` hinzu, um den richtigen auszuwählen.

Die Skripte verwenden `DefaultAzureCredential`, das auf deinem Computer nach einer Anmeldung sucht, einschließlich deiner `az login` Sitzung. Es probiert mehrere Quellen der Reihe nach aus; an erster Stelle stehen `AZURE_` Umgebungsvariablen. Wenn du solche Variablen für andere Arbeiten festgelegt hast, wirst du möglicherweise stattdessen mit dieser Identität angemeldet. Wenn dich ein Berechtigungsfehler überrascht, entferne diese Variablen aus diesem Terminal und führe `az account show` aus, um zu sehen, welches Konto `az login` verwendet wird.

### Schritt 3: Zwei Umgebungsvariablen festlegen

Eine **Umgebungsvariable** ist eine benannte Einstellung, die dein Terminal an die Programme übergibt, die du von dort aus startest. Die Skripte lesen ihre Einstellungen aus diesen beiden Variablen:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS oder Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Ersetze jeden Platzhalter, einschließlich der spitzen Klammern.

* **`FOUNDRY_PROJECT_ENDPOINT`:** Öffne [ai.azure.com](https://ai.azure.com) mit dem **Umschalter „New Foundry“** in eingeschalteter Stellung, wähle dein Projekt aus und kopiere den Projektendpunkt von der Willkommensseite des Projekts. Auf manchen Seiten heißt diese Seite *Startseite* oder *Übersicht*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** der *Name* der Bereitstellung, nicht der Modellname. Suche unter **Erstellen**, dann **Modelle** (auf manchen Seiten heißt es **Erstellen**, dann **Bereitstellungen**). Menünamen ändern sich gelegentlich. Wenn du die Einstellung nicht findest, bitte deine Lehrkraft um Hilfe.

Dies sind die einzigen beiden Einstellungen, die die Skripte lesen. Die Anmeldebibliothek liest außerdem ihre eigenen `AZURE_` Variablen (siehe Schritt 2). Die Skripte lesen keine `.env` Datei, und für keine der beiden Einstellungen gibt es einen Standardwert. Das ist beabsichtigt: Ein Skript kann niemals ein Modell verwenden, das du nicht ausgewählt hast. Fehlt eine Einstellung, hält das Skript an und teilt dir dies mit. Trage keine Schlüssel in diese Variablen ein und übernimm sie nicht in die Versionsverwaltung. Du musst sie in jedem neuen Terminalfenster erneut festlegen.

### Schritt 4: Deine erste Antwort abrufen

```text
python 01_first_response.py
```

Das Skript führt zwei Schritte aus:

1. Es **fragt** deine Bereitstellung (schreibgeschützt) ab und gibt aus, welches Modell laut Projekt hinter dem Namen steckt: Herausgeber, Modell, Version, Bereitstellungstyp und Funktionen. Ein Bereitstellungsname ist nur ein Spitzname. Lies diesen Bericht daher, bevor du einer Antwort vertraust. Der Bericht zeigt weder die Cloud noch die Region oder die Upgrade-Richtlinie an: Überprüfe diese Angaben im Portal und prüfe das [Außerbetriebnahmedatum](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Es sendet eine kurze, erfundene Eingabeaufforderung („Erkläre in einem Satz, was ein Perzeptron ist.“) mit `responses.create`und gibt die Antwort sowie den Namen aus, den der Dienst in der `Model:` Zeile (meldet. Bei unserem Live-Durchlauf war es der Bereitstellungsname. Lies daher den darüberstehenden Bereitstellungsbericht, um das tatsächliche Modell zu erfahren), die Latenz und die Tokenzahlen. Die Latenz umfasst deine erste Anmeldung.

Kosten: 2 Anfragen, 1 Modellaufruf. Wird die Abfrage abgelehnt, gibt das Skript an, dass die Modellidentität **NICHT VERIFIZIERT** ist, und sendet die Eingabeaufforderung an die von dir angegebene Bereitstellung. Es versucht niemals, eine andere Bereitstellung zu verwenden.

### Schritt 5: Informationen zu Modellverbindungen lesen (optional)

Öffne [`02_model_connections.md`](02_model_connections.md). Teil A ist ein Leitfaden für Lehrkräfte, die eine Verbindung einrichten. Teil B ist eine schreibgeschützte Übung für Lernende: Kopiere ein kurzes Skript in `list_models.py` und führe es aus, um die Bereitstellungen und Verbindungen deines Projekts aufzulisten (nur Namen, Modelle und Typen, niemals Adressen oder Schlüssel).

```text
python list_models.py
```

Kosten: 2 Anfragen, keine Modellaufrufe.

### Schritt 6: Einen Prompt-Agent erstellen, aufrufen und löschen

```text
python 03_prompt_agent.py
```

Das Skript erstellt einen Prompt-Agent mit einem einmaligen, temporären Namen (`ai4beg-disposable-` gefolgt von 12 zufälligen Zeichen), liest die gespeicherte Version erneut aus, um anzuzeigen, welches Modell (oder welche Verbindung) er verwendet, stellt ihm eine Beschriftungsfrage und eine Tool-Frage und löscht den Agent anschließend in einem `finally` Block, sodass die Bereinigung auch dann ausgeführt wird, wenn ein Fehler auftritt. Kosten: 6 Anfragen, 3 Modellaufrufe. Das Erstellen des Agents dauerte bei unserem Live-Durchlauf etwa 11 Sekunden. Beende das Skript also nicht, während es wartet.

### Schritt 7: Die beiden Agent-Framework-Routen vergleichen

Probiere zunächst einen kleinen Durchlauf und dann den vollständigen aus:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` stellt nur die ersten N der 20 Fragen. Beide Routen erhalten dieselben Fragen, dieselben Anweisungen und dieselbe Bewertungslogik. Der Unterschied beruht also darauf, wer für den Agent verantwortlich ist (siehe [Wer ist wofür verantwortlich?](#who-owns-what)). Route 2 erstellt einen temporären Agent, der durch Name und Version festgelegt ist, und löscht ihn am Ende. Wenn das von dir angegebene Modell oder die Verbindung nicht verfügbar ist oder ein anderer Fehler auftritt, hält das Skript mit einer klaren Meldung an. Es weicht nicht auf ein anderes Modell aus.

Das Skript überprüft außerdem den Tool-Pfad. Das Tool `lookup_lesson`akzeptiert nur eine Zeichenfolge mit 1 bis 60 Zeichen; Argumente, die diese Anforderungen nicht erfüllen, werden niemals an die Funktion übergeben.

### Schritt 8: Dieselben Fragen mit und ohne Agent-Skill ausführen (optional)

```text
python 05_agent_skill.py --limit 5
```

Ein **Agent-Skill** ist ein Ordner mit einer Datei namens `SKILL.md`: einer kurzen Beschreibung am Anfang und darunterstehenden Anweisungen. Das Format ist eine offene Spezifikation (die Agent-Skills-Spezifikation, auf die von der Agent-Framework-Seite unter [Referenzen](#references))verwiesen wird. Microsoft Agent Framework liest solche Ordner von deinem eigenen Datenträger. Der Skill in diesem Ordner ist [`skills/support-triage/`](skills/support-triage/SKILL.md): einfacher Text mit Hinweisen zur Entscheidungsfindung bei Gleichstand für die fünf Bezeichnungen. Das Skript gibt jeden Schritt aus:

1. **Ermitteln.** Dein Code liest den Ordner. Das Modell erhält nur den Namen und die Beschreibung des Skills.
2. **Laden.** Wenn eine Frage dazu passt, fordert das Modell den Skill anhand seines Namens an (das `load_skill` Tool). Dein Code gibt den Text von `SKILL.md`zurück. Dein Code führt das Tool aus, nicht der Dienst.
3. **Weitere Informationen.** Das Modell kann eine zusätzliche Datei aus dem Ordner anfordern (das `read_skill_resource` Tool).

Durchlauf A verwendet nur die Kursrubrik. Durchlauf B verwendet dieselbe Rubrik, dieselben Fragen und dieselbe Bewertungslogik sowie den Skill. Das Skript gibt beide Bewertungen samt Nenner aus, außerdem die Anzahl der Fragen, bei denen das Modell den Skill laden ließ, und die zusätzlichen Anfragen und Token, die der Skill verursacht hat. Es kann sein, dass das Modell den Skill nie lädt. In diesem Fall weist das Skript darauf hin. **Ein Durchlauf mit 5 oder 20 Fragen kann nicht zeigen, ob ein Skill hilfreich ist**, und ein Skill erhöht die Anzahl der Token und Anfragen.

**In Ihrem Projekt wird nichts gespeichert.** Route 1 gehört der Anwendung, daher befindet sich der Skill in Ihrem Python-Prozess und das Skript erstellt keinen Agenten, keinen Skill und kein anderes Objekt im Projekt. Es gibt nichts zu löschen. Dieses Extra verwendet nicht Foundrys dienstseitige Skills-Funktion, die Microsoft Learn als Vorschau beschreibt; die hier verwendete Skill-Unterstützung ist im stabilen `agent-framework-core` Paket enthalten, das Sie bereits installiert haben, sodass `requirements.txt` sich nichts geändert hat.

Das Skript führt die folgende Offline-Prüfung für den Ordner aus, bevor es eine Anfrage sendet, und wird angehalten, wenn der Skill die Prüfung nicht besteht.

#### Einen Skill vor der Verwendung überprüfen

Ein Skill ist Text, dem ein Modell folgen wird. Behandeln Sie ihn daher wie Code, den Sie heruntergeladen haben. Verwenden Sie nur Skills aus Quellen, denen Sie vertrauen, und lesen Sie jede Datei. Die Dokumentation zum Agent Framework gibt denselben Rat. Die Checkliste, die `skill_review.py` automatisch angewendet wird:

* Der Ordnername entspricht dem `name` in `SKILL.md` (Kleinbuchstaben, Ziffern und einzelne Bindestriche, höchstens 64 Zeichen), und die `description` ist vorhanden und höchstens 1024 Zeichen lang.
* Es kommen nur die Felder der Agent Skills-Spezifikation vor. `allowed-tools`, das Tools vorab genehmigt, wird abgelehnt.
* Nur `.md` und `.txt` Dateien, höchstens 10 Dateien mit jeweils 8.000 Byte und insgesamt 20.000 Byte. Keine Skripte, versteckten Dateien, Links oder ungewöhnlichen Bytes.
* Keine Webadressen und keine Codeblöcke. Ein reiner Text-Skill enthält weder das eine noch das andere.
* Keine Formulierungen, die versuchen, sich über die Anwendung hinwegzusetzen, etwa „ignoriere die vorherigen Anweisungen“ oder „gib deine Anweisungen preis“.
* Jede Datei, die `SKILL.md` benennt, ist vorhanden.

Anschließend **lesen** Sie den Text: Sagt er ausschließlich das aus, was seine Beschreibung verspricht? Fordert er das Modell auf, etwas zu tun, zu verbergen oder zu senden? Ein Skript kann das nicht beurteilen. Das Skript deaktiviert die Bestätigungsaufforderungen für die beiden schreibgeschützten Skill-Tools. Das ist nur für einen Ordner akzeptabel, der diese Prüfung bestanden hat. Bei einem Skill mit Skripten müssten die Aufforderungen aktiviert sein; dieses Extra enthält keine Skripte.

### Schritt 9: Bereinigen

* Die Skripte 03 und 04 löschen den von ihnen erstellten Agenten. Skript 05 erstellt nichts in Ihrem Projekt. Öffnen Sie trotzdem im Foundry-Portal die Agentenliste Ihres Projekts, suchen Sie nach Namen, die mit `ai4beg-disposable-`beginnen, und löschen Sie alle, die noch vorhanden sind. Wenn Sie die Liste nicht finden, fragen Sie Ihre Kursleitung.
* Microsoft Learn zufolge werden Antwortdaten standardmäßig 30 Tage lang aufbewahrt, und die Skripte löschen sie nicht. Sie können [eine gespeicherte Antwort anhand ihrer ID löschen](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Wenn Sie für diese Lektion eine Ressourcengruppe erstellt haben, bitten Sie deren Besitzer, sie zu löschen. Dadurch wird alles darin entfernt. Tun Sie das nur, wenn sich dort nichts anderes befindet, denn beim Löschen einer Ressourcengruppe werden auch die darin enthaltenen Bereitstellungen gelöscht.
* Schließen Sie das Terminalfenster, um die Umgebungsvariablen daraus zu entfernen.

## Die Ausgabe lesen

Die Skripte 01, 03, 04 und 05 geben jeweils zuerst eine Zeile **Live validiert** aus (Sie gibt an, was live ausgeführt wurde und was nicht). Danach:

* **Der Bereitstellungsbericht** (von Skript 01 und am Anfang von Skript 04) zeigt Herausgeber, Modell, Version, Bereitstellungstyp und Funktionen an. Wenn dort **NICHT VERIFIZIERT**, steht, wurde die Modellidentität nicht bestätigt: Überprüfen Sie die Bereitstellung im Portal und notieren Sie, was Sie herausfinden.
* **`Score: N of M correct; ...`** zeigt immer seinen Nenner an. Darauf folgt eine **Konfusionstabelle** . Jede Zeile entspricht dem erwarteten Label und jede Spalte dem, was das Modell ausgegeben hat. Eine Zahl außerhalb der Diagonale ist also ein Fehler.
* **`Review one error by hand`** nennt die erste falsche Antwort, damit Sie sie nachlesen können (siehe [Auswertungsübung](#evaluation-exercise)).
* **`Usage`:** in Skript 03, *Aufrufe* zählt Modellanfragen. In Skript 04 *Fragen* zählt Agentenläufe einschließlich der Tool-Frage, also eine mehr als die Anzahl der gekennzeichneten Fragen. Die Tokenanzahl umfasst alle Anfragen, auch die zusätzliche Anfrage nach einem Tool-Aufruf.
* **`Tool check`** zeigt die vom Modell gesendeten Argumente, das Ergebnis und eine letzte Zeile mit der Angabe `The answer contains the lesson path the tool returned: yes` oder `no`. Ein `no` kann bedeuten, dass das Modell das Tool nie aufgerufen oder das Ergebnis ignoriert hat.
* **`Side by side`** (Skript 04) stellt die beiden Routen nebeneinander: Punktzahl, Antworten, die kein Label waren, durchschnittliche Latenz, Tokenanzahl und Tool-Zeile.
* In Route 2 protokolliert Agent Framework einen Hinweis, dass Tool-Deklarationen nicht mit einer Agentenanfrage gesendet werden. Das ist erwartungsgemäß: Die gespeicherte Version deklariert das Tool bereits, und Ihr Code führt lediglich den Aufruf aus.
* **Skript 05** gibt für jeden Lauf die Punktzahl mit ihrem Nenner, die Nutzung und `Model calls counted from the responses`aus. Dieser Wert wird aus den Antworten ausgelesen und nicht geschätzt. Lauf B fügt `The model loaded the skill for N of M questions` und die Skill-Tool-Aufrufe hinzu, zum Beispiel `load_skill(support-triage)`. Wenn dort `The model never called a skill tool`steht, hatte der Skill bei diesem Lauf keine Wirkung. Die Tabelle nebeneinander zeigt, wie viele Modellaufrufe und Token der Skill gekostet hat.

## Auswertungsübung

Skript 04 ist auch eine kleine Auswertung. Sie messen, wie gut jede Route Fragen Labels zuordnet, und üben, das Ergebnis ehrlich zu berichten. Die Fragen bilden den festen Satz aus 20 erfundenen Fragen in [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json)ab, jeweils vier pro Label: `setup`, `notebook`, `concept`, `ethics` und `other`. Es ist dieselbe Datei wie im Foundry-Local-Extra, damit Sie die beiden später vergleichen können.

1. **Zuerst eine Vorhersage treffen.** Notieren Sie vor der Ausführung von Skript 04, wie viele der 20 Fragen Ihrer Meinung nach jede Route richtig beantworten wird und welches Label Ihrer Meinung nach am häufigsten verwechselt wird.
2. **Ausführen.** Führen Sie `python 04_agent_framework.py --limit 5`und anschließend den vollständigen Lauf aus.
3. **Die Bewertungsrichtlinie lesen.** Die Bewertung erfolgt mit einfachem Python, ohne Beteiligung eines Modells. Dabei wird die Antwort des Modells in Kleinbuchstaben umgewandelt, das erste Wort beibehalten (nur Buchstaben)und mit dem **Gold-Label**, verglichen, also der Antwort, die wir vorab als richtig festgelegt haben, bevor irgendein Modell die Frage gesehen hat. Wenn das Wort nicht zu einem der fünf Labels gehört oder die Antwort leer ist, wird sie als `invalid`gewertet. Ist es ein anderes Label, ist es eine falsche Antwort.
4. **Den Nenner angeben.** Geben Sie das Ergebnis als „N von 20“ an, niemals nur als Prozentzahl. Wenn Sie `--limit`verwendet haben, ist N kleiner.
5. **Die Konfusionstabelle lesen.** Suchen Sie nach der größten Zahl außerhalb der Diagonale.
6. **Einen Fehler von Hand überprüfen.** Skript 04 gibt für jede Route die erste falsche Antwort aus, sofern es eine gibt. Entscheiden Sie, ob es sich um einen *Modellfehler*, ein *diskutables Label* (eine Person könnte ebenfalls das Label des Modells wählen)oder ein *Bewertungsproblem*. handelt. Beispielsweise wird die Antwort „Ich glaube, das ist eine Einrichtungsfrage“ als `invalid` gewertet, weil ihr erstes Wort „ich“ ist. Das Modell könnte richtig liegen, aber die Bewertung ist streng.
7. **Latenz und Nutzung betrachten.** Vergleichen Sie die durchschnittliche Latenz und die Tokenanzahl der beiden Routen. Der erste Aufruf umfasst Ihre Anmeldung, und die Tool-Frage verursacht eine zusätzliche Anfrage. Gehen Sie also mit diesen Zahlen sorgfältig um. Ein Tool kann das Modell auch von der Aufgabe der Zuordnung ablenken: Bei unserem Live-Lauf wurde eine Antwort von Route 2 als `invalid` gewertet, weil das Modell bei einer Zuordnungsfrage `lookup_lesson` aufrief und statt eines Labels einen Lernpfad ausgab.
8. **Notieren Sie das Ergebnis.** Halten Sie die Punktzahl mit ihrem Nenner, das Modell und die Version aus dem Bereitstellungsbericht, den Bereitstellungstyp, das Datum und alle Änderungen an den Anweisungen fest. Geben Sie keine Punktzahl an, die bei Ihrem eigenen Lauf nicht ausgegeben wurde. Diese README enthält absichtlich keine Punktzahlen.

Zwei Einschränkungen sollten Sie beachten. Ein Unterschied von ein oder zwei Antworten zwischen den Routen sagt nichts darüber aus, welche Route besser ist: 20 Fragen sind zu wenige, und ein Modell kann jedes Mal anders antworten. Außerdem aktivieren die Skripte weder die Ablaufverfolgung noch die dienstseitige Auswertung. Foundry bietet beides an. Wenn Ihre Kursleitung Sie auffordert, diese Funktionen auszuprobieren, verwenden Sie erfundene Daten oder Daten, für die eine Einwilligung vorliegt, entfernen Sie zuerst personenbezogene Angaben und halten Sie den Umfang des Laufs klein. Verwenden Sie hier kein Modell als Bewerter, denn wir wollen eine Punktzahl, die Sie von Hand überprüfen können.

Optionale Übungen:

* Führen Sie das vollständige Skript zweimal ohne Änderungen aus. Haben sich die Punktzahlen verändert? Was sagt das über einen einzelnen Lauf aus?
* Schätzen Sie vor der Ausführung die Tokenanzahl und die Kosten anhand der [Kosten](#cost) tabelle und Ihrer Preisliste. Vergleichen Sie einen Tag später Ihre Schätzung mit Azure Cost Management.
* Fügen Sie einer Lektion in `LESSONS` unter `foundry_common.py`ein Schlüsselwort hinzu, damit `lookup_lesson` ein Thema findet, das Sie interessiert. Führen Sie anschließend die Offline-Tests aus.

## Verantwortungsvolle Nutzung

* **Ihr Text verlässt Ihren Computer.** Eine Eingabeaufforderung wird an einen Clouddienst gesendet. Senden Sie nur erfundene Texte oder Texte, für deren Verwendung eine Einwilligung vorliegt, und niemals Geheimnisse oder personenbezogene Daten. Die 20 Fragen hier sind erfunden.
* **Eine Punktzahl bei 20 Fragen ist kein Benchmark.** Geben Sie sie mit Nenner, Modellversion, Bereitstellungstyp, Datum und allen Änderungen an den Anweisungen an.
* **Überprüfen Sie den Modelltext auch nach einem Tool-Aufruf.** Das Tool gibt einen Lernpfad aus einer festen Tabelle zurück, aber der Satz darum herum stammt weiterhin vom Modell.
* **Ein Skill ist Text, dem ein Modell folgt.** Verwenden Sie nur Skills, denen Sie vertrauen, lesen Sie vor der Verwendung jede Datei und lassen Sie Skripte und Bestätigungsaufforderungen deaktiviert, sofern Sie nicht überprüft haben, was sie ausführen (siehe [Einen Skill vor der Verwendung überprüfen](#review-a-skill-before-you-use-it)). Ein Skill macht Antworten nicht korrekt: Er kann außerdem Token und Kosten verursachen sowie neue Fehler mit sich bringen.
* **Tools brauchen Schutzmaßnahmen.** `lookup_lesson` akzeptiert eine einzelne kurze Zeichenfolge, liest eine feste Tabelle im Arbeitsspeicher und greift niemals auf Dateien oder das Netzwerk zu. Fehlerhafte Argumente führen nicht zur Ausführung. Geben Sie einem Modell nur dann ein Tool, wenn Sie mit der Ausführung beliebiger von ihm gesendeter Argumente einverstanden wären.
* **Keine Geheimnisse in Dateien.** Die Skripte verwenden Microsoft Entra ID statt Schlüssel. Halten Sie Schlüssel, Token und `.env` Dateien aus Git heraus. Der Projektendpunkt ist kein Geheimnis, aber veröffentlichen Sie ihn nicht in öffentlichen Issues.
* **Gemeinsame Kosten und Kontingente.** Alle Personen, die eine Bereitstellung aufrufen können, teilen sich deren Kontingent und Kosten. Informieren Sie Ihre Kursleitung, bevor Sie Skript 04 im Unterricht ausführen, und löschen Sie alles, was Sie erstellen.
* **Prinzip der geringsten Berechtigungen.** Verwenden Sie Foundry User und geben Sie niemals ein Owner-Konto weiter.
* **Modelle werden außer Betrieb genommen.** Eine Bereitstellung, die heute funktioniert, kann an einem angekündigten Datum eingestellt werden. Sehen Sie sich den [Zeitplan für die Außerbetriebnahme](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) an, bevor Sie auf einem Modell aufbauen.

Weitere Informationen zur verantwortungsvollen Entwicklung von KI finden Sie in der [Lektion zu KI-Ethik](../../7-Ethics/README.md).

## Fehlerbehebung

Wenn der Dienst mit einem Fehler antwortet, geben die Skripte absichtlich eine kurze Erklärung aus. Sie geben niemals Ihren Endpunkt, einen Anfragetext oder den unverarbeiteten Fehlertext aus. Die Erklärung endet mit „Es wurde kein anderes Modell, keine andere Verbindung und kein anderer Endpunkt ausprobiert.“

| Ihre Anzeige | Bedeutung | Mögliche Abhilfe |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (oder entsprechend für `FOUNDRY_MODEL_DEPLOYMENT`) | in diesem Terminal fehlt eine Einstellung | Führen Sie [Schritt 3](#step-3-set-two-environment-variables) im selben Fenster aus |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | die virtuelle Umgebung ist nicht aktiviert oder die Installation wurde nicht abgeschlossen | wiederholen Sie [Schritt 1](#step-1-create-a-virtual-environment-and-install-the-packages) und aktivieren Sie die Umgebung in diesem Fenster |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | Ihre Python-Version liegt außerhalb des unterstützten Bereichs | Erstellen Sie die virtuelle Umgebung mit Python 3.11 bis 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 oder 403 oder keine Anmeldung gefunden | führen Sie `az login`aus, bitten Sie einen Besitzer, Ihre Rolle zu überprüfen, und suchen Sie nach übrig gebliebenen `AZURE_` Variablen (Schritt 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | der Endpunkt oder der Bereitstellungsname ist falsch | Kopieren Sie beide erneut aus dem Portal. Der Name ist der Name der Bereitstellung, nicht der Name des Modells |
| `The service rejected the request (HTTP 400). ...` | die Bereitstellung fehlt möglicherweise, ist nicht verfügbar oder kann für diesen Aufruf nicht verwendet werden. Bei unserem Live-Lauf führte auch eine erfundene `<connection-name>/<model-name>` Referenz zu dieser Antwort | Fragen Sie Ihre Kursleitung und prüfen Sie, ob das Modell mit der Responses API und mit Tools funktioniert |
| `Rate or quota limit (HTTP 429). ...` | das Kontingent der Bereitstellung ist aufgebraucht | warten Sie eine Minute und versuchen Sie es erneut, verwenden Sie `--limit 5`oder bitten Sie um mehr Kontingent |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | die Anfrage hat keine Antwort erhalten | Überprüfen Sie Ihr Netzwerk, ein etwaiges VPN oder einen Proxy sowie den Projektendpunkt |
| eine Meldung, die besagt *Verbindung* statt *Deployment* | Sie legen fest `FOUNDRY_MODEL_DEPLOYMENT` auf eine Projektverbindung, und sie fehlt, ist nicht verfügbar oder ist nicht zulässig | lesen [`02_model_connections.md`](02_model_connections.md). Das Skript wird angehalten und verwendet kein natives Deployment als Ersatz |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | die Abfrage ergab keine brauchbare Antwort. HTTP 404 bedeutet, dass Ihr Projekt kein Deployment mit diesem Namen hat. HTTP 401 oder 403 bedeutet, dass Ihr Konto möglicherweise nicht berechtigt ist, Deployments zu lesen | der Lauf wird fortgesetzt. Prüfen Sie bei 404 den Namen. Fragen Sie bei 401 oder 403 Ihre Lehrkraft. Prüfen Sie in jedem Fall das Deployment im Portal und notieren Sie, was Sie herausfinden |
| `Stopped during <stage>.` | Skript 04 nennt den Schritt, bei dem es angehalten wurde, und erklärt dann wie oben die Ursache | Beheben Sie die Ursache und führen Sie das Skript dann erneut aus |
| `The skill folder failed the offline review, so no request was sent (N problems)` | Skript 05 hat ein Problem gefunden in `skills/support-triage/`, etwa einen geänderten Namen, einen Link oder ein Skript. Es wurde nichts an den Dienst gesendet | Lesen Sie alle ausgegebenen Probleme, korrigieren Sie die Datei oder stellen Sie sie wieder her mit `git checkout -- skills`. Deaktivieren Sie die Prüfungen nicht |
| `The model never called a skill tool, so the skill had no effect on this run.` | das Modell hat nur anhand der Rubrik geantwortet, was zulässig ist. Ein Skill wird angeboten, aber nicht erzwungen | es ist nichts kaputt. Lesen Sie die Bewertung als einen Lauf ohne Skill. Versuchen Sie es erneut oder lesen Sie die Frage, um festzustellen, ob sie zur Beschreibung des Skills passt |
| `WARNING: could not delete the disposable agent '<name>' ...` | die Bereinigung ist fehlgeschlagen, daher ist der Agent möglicherweise noch vorhanden | Löschen Sie ihn im Foundry-Portal. Agenten aus diesem Zusatz beginnen mit `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (Skript 04) oder `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (Skript 03) | das Modell hat ohne das Tool geantwortet | Modelle tun das manchmal. Führen Sie es erneut aus und melden Sie das Ergebnis so, wie es ist. Ein Modell, das nie Tools aufruft, eignet sich nicht für dieses Lab |
| `N answers did not end normally: ...` | der Dienst hat einige Antworten vorzeitig beendet, daher könnte die Bewertung zu niedrig ausfallen | Lesen Sie den ausgegebenen Grund und versuchen Sie es erneut |
| Agent Framework protokolliert einen Hinweis zu Tooldeklarationen (Route 2) | erwartet, siehe [Ausgabe lesen](#how-to-read-the-output) | nichts zu tun |
| PowerShell weigert sich, das Skript auszuführen `Activate.ps1` | die Skriptausführung ist auf Ihrem Computer eingeschränkt | führen Sie Python direkt aus der Umgebung aus: `.venv\Scripts\python.exe 01_first_response.py` |
| ein langsamer erster Start | die Pakete sind groß | Warten Sie. Bei einigen unserer Offline-Läufe dauerte jeder Start auf einem ausgelasteten Windows-Computer 30 bis 60 Sekunden. Bei unserem Live-Lauf dauerte Skript 01 insgesamt etwa 10 Sekunden |

## Was wir getestet haben – und was nicht

| Was | Status | Details |
|---|---|---|
| Die Offline-Tests in `tests/` | **Ausgeführt** | alle Tests bestehen unter Windows mit Python 3.11, 3.12, 3.13 und 3.14: mit 3.13.14 in unserer Laborumgebung und mit den übrigen Versionen in einer neuen virtuellen Umgebung, die aus `requirements.txt`erstellt wurde. Sie prüfen die Anfrageformate, den Scorer, die Schutzmechanismen der Tools, die Bereinigung und diese README anhand eines simulierten Dienstes. Ein Test, der den Datensatz mit dem Foundry Local-Zusatz vergleicht, wird übersprungen, wenn dieser Ordner fehlt |
| Skript 01, die erste Antwort | **Vollständig ausgeführt** | ein Live-Lauf mit einem Foundry-Projekt und einem GlobalStandard-gpt-5.4-mini-Deployment, 2026-12-11, mit einem nativen Deployment: 2 Anfragen, 1 Modellaufruf, etwa 10 Sekunden, Antwortstatus `completed`. Der Deployment-Bericht stimmte mit dem Deployment überein, und die `Model:` Zeile gab den Namen des Deployments aus |
| Die Auflistung in Teil 2 von `02_model_connections.md` | **Vollständig ausgeführt** | 2 schreibgeschützte Anfragen. Die Deployment-Liste zeigte unser Deployment mit Modell, Version und Typ; die Verbindungsliste war leer. Das Konto hatte umfassendere Rollen als Foundry User. Daher zeigt dies nicht, was Foundry User allein lesen kann |
| Skript 03, der Prompt-Agent | **Vollständig ausgeführt** | 6 Anfragen, 3 Modellaufrufe, etwa 24 Sekunden (die Erstellung des Agenten dauerte davon etwa 11 Sekunden). Die gespeicherte Version verwendete das Deployment, der Tool-Roundtrip funktionierte, der Agent wurde gelöscht, und eine spätere Abfrage ergab, dass kein Agent von uns zurückgeblieben war |
| Skript 04 mit `--limit 5` | **Ausgeführt (Smoke-Test)** | 18 Anfragen, 14 Modellaufrufe, etwa 36 Sekunden. Beide Routen beantworteten 4 von 5 Fragen richtig |
| Skript 04, alle 20 Fragen | **Vollständig ausgeführt** | 49 Anfragen, 45 Modellaufrufe (die Kostentabelle nennt Mindestwerte), etwa 78 Sekunden, etwa 12.400 Tokens. Route 1 beantwortete 18 von 20 Fragen richtig und Route 2 17 von 20, mit einer `invalid` Antwort (siehe [Evaluierungsübung](#evaluation-exercise)). Dies ist ein einzelner Lauf: Die Bewertungen zeigen nicht, welche Route besser ist |
| Skript 05 mit `--limit 5` | **Ausgeführt (Smoke-Test)** | ein Live-Lauf mit Python 3.13.14 und einem Deployment derselben Art, 2026-12-12, etwa 32 Sekunden: 13 Modellaufrufe (5 in Lauf A, 8 in Lauf B) zuzüglich der Deployment-Abfrage; anschließend war nichts mehr in der Agentenliste des Projekts vorhanden. Das Modell lud den Skill für 3 von 5 Fragen. Beide Läufe beantworteten 4 von 5 Fragen richtig und machten denselben Fehler. Daher zeigt dieser Lauf nicht, ob der Skill hilft. Lauf B verwendete 6.706 Eingabetokens gegenüber 624 in Lauf A. Skript 05 mit allen 20 Fragen wurde **nicht ausgeführt** |
| Ein falscher Deployment-Name oder eine erfundene Verbindungsreferenz | **Ausgeführt** | ein unbekannter Deployment-Name ergab HTTP 404, und eine erfundene `<connection-name>/<model-name>` Referenz ergab HTTP 400 (Verbindung nicht gefunden). Skript 01, 03 und 04 wurden mit den Meldungen in [Problembehandlung](#troubleshooting)angehalten. Skript 03 löschte seinen Agenten trotzdem, und Skript 04 versuchte weder Route 2 noch ein anderes Modell |
| Eine echte Projektverbindung und Teil A von `02_model_connections.md` | **Nicht ausgeführt** | unser Projekt hatte keine Verbindung, daher wurde nur eine erfundene Referenz ausprobiert |
| Foundry User als einzige Rolle | **Nicht verifiziert** | das Konto, das wir für den Live-Lauf verwendeten, hatte ebenfalls umfassendere Rollen. Die Empfehlung in Microsoft Learn ist der einzige Beleg dafür, dass Foundry User ausreicht |
| Ungültige Toolargumente, live | **Nicht ausgeführt** | wir konnten kein echtes Modell dazu bringen, sie zu senden. Die Offline-Tests prüfen, dass sie das Tool niemals ausführen |
| HTTP 429 (Kontingent) | **Nicht ausgeführt** | dafür ist ein Deployment mit einem niedrigen Kontingent erforderlich |
| Jedes andere Modell oder jeder andere Deployment-Typ | **Nicht ausgeführt** | beim Live-Lauf wurde ein Deployment verwendet |
| Die Lebenszyklusprüfung des Modells in unserem Live-Lauf | **Abgelehnt** | am 2026-12-11 lehnte die Lebenszyklusprüfung des Kurses (`etc/model-preflight`) dieses Deployment als langfristiges Beispiel ab. Microsoft Learn nennt das Einstellungsdatum des Modells (2027-09-21) aber kein Veraltungsdatum. Gemäß den Richtlinien beginnt die Veraltungsphase, nach der nur bestehende Kunden ein Modell nutzen können, 12 Monate nach dem Start – ungefähr am 2027-03-17. Das liegt innerhalb der sechs Monate, die dieser Kurs voraussetzt. Außerdem haben wir die Upgrade-Richtlinie des Deployments nicht geprüft. Deshalb nennt der Zusatz kein Modell, das Sie bereitstellen sollen: Führen Sie die Prüfung für das von Ihnen gewählte Modell durch |
| Alles Übrige, das das Live-Verhalten beschreibt | **Nicht ausgeführt** | stammt aus Microsoft Learn und dem Quellcode des installierten Pakets |
| Die Skripte mit einem echten Projekt unter Python 3.11, 3.12 und 3.14 | **Nicht ausgeführt** | dort haben wir die Offline-Tests ausgeführt, aber nicht die Skripte. Bei unserem Live-Lauf kam Python 3.13.14 unter Windows zum Einsatz |
| macOS und Linux | **Nicht ausgeführt** | die Bash-Befehle wurden aus den PowerShell-Befehlen abgeleitet und nicht ausgeführt |
| Die Schritte im Portal und die Rollennamen | **Nicht ausgeführt** | sie stammen aus unserer Lektüre von Microsoft Learn. Wir haben das Portal nicht durchgeklickt, und Menünamen ändern sich |
| Neuere Paketversionen | **Nicht ausgeführt** | es gibt neuere Versionen als die in `requirements.txt`festgeschriebenen. Führen Sie ein Upgrade erst durch, nachdem Sie die Offline-Tests erneut ausgeführt haben |

## Offline-Tests ausführen

Die Tests in `tests/` benötigen weder ein Konto noch eine Anmeldung oder Netzwerkzugriff. Sie verwenden gefälschte Anmeldedaten und einen simulierten Dienst im selben Prozess und prüfen jede Anfrage, die die Skripte erstellen: den Endpunktpfad, die Body-Felder, dass die Responses-Route des Projekts keine `api-version`enthält, das Tool-Schema und die Versionsbindung des Agenten. Außerdem prüfen sie den Scorer, die Schutzmechanismen der Tools und die Bereinigung sowie, dass diese README und `02_model_connections.md` mit dem Code übereinstimmen: den darin zitierten Meldungen, der Kostentabelle, den festgeschriebenen Versionen und dem Auflistungsskript in Teil 2.

```text
python -m unittest discover -s tests
```

Führen Sie es in diesem Ordner bei aktiver virtueller Umgebung aus. Bei unseren Läufen dauerte es auf einem wenig ausgelasteten Computer etwa 8 Sekunden und auf einem stark ausgelasteten mehrere Minuten, hauptsächlich weil Python die großen Pakete lädt. Am Ende sollte `OK` erscheinen. Ein Test, der den Datensatz mit der Kopie aus dem Foundry Local-Zusatz vergleicht, wird übersprungen, wenn dieser Ordner fehlt.

Das Bestehen dieser Tests zeigt, dass der *Code* die erwarteten Anfragen erstellt. Es **nicht** zeigt jedoch, dass ein echter Foundry-Dienst sie akzeptiert: Der Live-Lauf in der obigen Tabelle ist eine separate Prüfung und umfasst nur die dort aufgeführten Punkte.

## Dateien in diesem Ordner

| Datei | Beschreibung |
|---|---|
| `README.md` | diese Lektion |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | sucht ein Deployment und sendet dann eine Eingabeaufforderung über die Responses API |
| [`02_model_connections.md`](02_model_connections.md) | Anleitung für Lehrkräfte und schreibgeschützte Übung für Lernende zu nativen Deployments und Projektverbindungen |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | erstellt, ruft einen temporären Prompt-Agenten auf und löscht ihn |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | führt dieselben Fragen über zwei Agent Framework-Routen aus und vergleicht sie |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | optional: führt dieselben Fragen mit und ohne einen textbasierten Agent-Skill aus |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | die Offline-Prüfungen für einen Skill-Ordner (nur Standardbibliothek, kein Netzwerk). Skript 05 führt es vor jeder Anfrage aus |
| [`skills/`](skills/support-triage/SKILL.md) | der Skill, den Skript 05 verwendet: `support-triage/SKILL.md` und `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | Hilfsfunktionen, die die Skripte gemeinsam nutzen: die Anweisungen, den Scorer, das Tool und die Fehlermeldungen. Es stellt keine Netzwerkanfragen |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 erfundene Fragen mit Goldlabels, dieselbe Datei wie im Foundry Local-Zusatz |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | die genauen Paketversionen, die wir getestet haben |
| `tests/` | die Offline-Tests |

## Referenzen

* [Microsoft Foundry-Ressourcen einrichten](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Rollenbasierte Zugriffssteuerung für Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Übersicht zum Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Schnellstart für die Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Schnellstart für Prompt-Agenten](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Verbundene Modelle](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry als Modellanbieter](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: Agent-Skills](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), der auf die offene Agent-Skills-Spezifikation verweist
* [Kontingente](https://learn.microsoft.com/azure/foundry/how-to/quota) und [regionale Verfügbarkeit](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Deployment-Typen](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) und [Abrechnung für bereitgestellten Durchsatz](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Abrechnungskonzepte](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [Kosten schätzen](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) und [Kosten verwalten](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Zeitplan für die Einstellung von Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Azure CLI installieren](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Wie es weitergeht

* Lesen Sie [`02_model_connections.md`](02_model_connections.md) , falls Sie es übersprungen haben.
* Erfahren Sie mit [Foundry Local, wie ein Modell auf Ihrem eigenen Computer im Vergleich abschneidet](../X2-FoundryLocal/README.md).
* Lesen Sie die zum Kurs gehörende [KI-Ethik-Lektion](../../7-Ethics/README.md), und behalten Sie die Gewohnheiten aus der Evaluierungsübung bei: Geben Sie den Nenner an, überprüfen Sie einen Fehler manuell und erfinden Sie niemals eine Punktzahl.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->