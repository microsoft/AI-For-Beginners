# Modellverbindungen: native Bereitstellung oder Verbindung zu einem anderen Modell?

> **Live anhand eines Foundry-Projekts mit einer GlobalStandard-gpt-5.4-mini-Bereitstellung überprüft, 11.12.2026**, nur für Teil B: Das Auflistungsskript wurde einmal tatsächlich ausgeführt. **Nicht live überprüft:** Teil A (dem Leitfaden für Lehrkräfte und den Schritten im Portal), einer echten Projektverbindung und Foundry User als einziger Rolle. Siehe [README.md](README.md) für die gesamte Zusatzaufgabe und am Ende dieses Leitfadens für alles, was nicht überprüft wurde.

Willkommen! Jedes Labor in diesem Ordner sendet Text an ein **Modell** , das in der Cloud ausgeführt wird. In deinem Code steht nie „diese Modelldatei verwenden“. Er gibt den Namen eines Elements an, das in deinem Foundry-Projekt vorhanden ist, und das Projekt kümmert sich um den Rest. In diesem Leitfaden werden die beiden Arten von Namen erklärt, die du verwenden kannst, und du erfährst, welcher davon für einen Kurs sicher ist.

Der Leitfaden besteht aus zwei Teilen:

* **Teil A** ist für die *Lehrkraft*: die Person, die das Foundry-Projekt vorbereitet und entscheidet, welche Modelle der Kurs verwenden darf.
* **Teil B** ist für die *Lernenden*: eine kurze, **schreibgeschützte** Übung. Sie listet auf, was dein Projekt enthält, damit du die beiden Arten von Namen unterscheiden kannst. Sie ändert nichts.

Du kannst Teil B lesen, ohne Teil A zu bearbeiten, und musst kein Skript ausführen, um aus dieser Seite etwas zu lernen.

## Zwei Wege, auf denen ein Modell deinen Code erreicht

Ein paar Begriffe, die in diesem Leitfaden verwendet werden:

| Begriff | Bedeutung in diesem Leitfaden |
|---|---|
| **Bereitstellung** | eine benannte, sofort einsatzbereite Modellkopie in der Foundry-Ressource deines Projekts. Dein Code verwendet den Bereitstellungs- *namen*, , den jemand ausgewählt hat, und nicht den eigentlichen Namen des Modells |
| **Verbindung** | ein in deinem Projekt gespeicherter Link zu etwas außerhalb des Projekts, zum Beispiel zu einem Modell, das bereits in einer anderen Foundry-Ressource, in einer Azure OpenAI-Ressource oder hinter einem Gateway bereitgestellt ist. Das Projekt speichert die Adresse und die Anmeldeinformationen, damit dein Code nicht |
| **Bereich** | wer eine Verbindung verwenden kann: nur ein Projekt (*Projektbereich*)oder jedes Projekt in derselben Ressource (*Ressourcenbereich*) |
| **Backend** | der Dienst, der das Modell hinter einem Namen tatsächlich ausführt |
| **Gateway** | ein Dienst vor einem oder mehreren Backends, der ihnen eine einzige Adresse zuweist. Azure API Management ist ein Beispiel dafür |
| **Alias** | ein Name, den ein Gateway einem Modell zuweist, an das es Anfragen weiterleitet. Hinter einem Alias entscheidet das Gateway, welches Backend antwortet |
| **verwaltete Identität** | eine Identität, die Azure deinem Projekt zuweist, damit es andere Azure-Dienste ohne Kennwort oder Schlüssel aufrufen kann |
| **schreibgeschützt** | liest Informationen und ändert nichts |

Diese Zusatzaufgabe stellt zwei Wege nebeneinander vor:

| | Native Bereitstellung | Projektverbindung |
|---|---|---|
| Was es ist | ein Modell, das in der Foundry-Ressource deines Projekts bereitgestellt wurde | ein Link zu einem Modell, das bereits an anderer Stelle bereitgestellt wurde |
| Was du festlegst unter `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Bei einem Gateway ist `<model-name>` der Alias, der für die Verbindung ausgewählt wurde |
| `01_first_response.py` | sucht die Bereitstellung nach (schreibgeschützt), gibt Modell, Version und Bereitstellungstyp aus und stellt dann eine Frage | gibt einen Hinweis aus, überspringt die Suche und stellt trotzdem die Frage. Wenn der Dienst die Anfrage ablehnt, wird das Skript mit dieser Antwort beendet |
| `03_prompt_agent.py` und `04_agent_framework.py` | speichert den Namen im Agenten und liest ihn wieder aus: „verwendet die Modellbereitstellung ‚…‘“ | speichert die Referenz und liest sie wieder aus: „verwendet die Projektverbindung ‚…‘“ (Modell „…“)" |
| Wem gehört der gesamte Lebenszyklus des Modells? | dem Eigentümer deiner Foundry-Ressource | dem Eigentümer des Ziels, der eine andere Person oder ein anderes Team sein kann |
| Was sich ändern kann, ohne dass du etwas unternimmst | Kontingent und Ausmusterungsdatum des Modells | diese beiden Dinge sowie ein erneuerter Schlüssel, eine entzogene Berechtigung, eine gelöschte Bereitstellung oder ein Alias, der jetzt auf ein anderes Modell verweist |

Learn bezeichnet den zweiten Weg als *verbundenes Modell* (früher hieß es *mit Administratorrechten verbundenes Modell*). Es gibt noch andere Arten von Verbindungen, zum Beispiel zu einem Suchdienst. Sie haben nichts mit diesem Leitfaden zu tun.

## Teil A: Leitfaden für Lehrkräfte

Lies diesen Teil, bevor du einem Kurs die Verwendung einer Verbindung empfiehlst. Wenn du nur den nativen Weg nutzen möchtest, gehe zu Teil B.

### A1. Mit einer nativen Bereitstellung beginnen

Verwende eine native Bereitstellung, sofern es keinen Grund dagegen gibt. Eine Verbindung lohnt sich trotz des Mehraufwands, wenn das benötigte Modell *bereits* an anderer Stelle bereitgestellt ist, zum Beispiel in einer Azure OpenAI-Ressource, die deine Organisation bereits betreibt, oder hinter einem Gateway, das deine Organisation kontrolliert. Eine native Bereitstellung ist einfacher, und du kontrollierst ihren gesamten Lebenszyklus.

### A2. Die Verbindung erstellen (Nur für Lehrkräfte)

**Ein Skript für Lernende darf niemals eine Verbindung erstellen oder ändern**, und ein Kursnotizbuch darf niemals gemeinsam genutzte Infrastruktur konfigurieren. Verbindungen werden von den Personen verwaltet, die für das Projekt und das Ziel zuständig sind. Erstelle eine Verbindung im Foundry-Portal (Menünamen ändern sich. Wenn sie bei dir abweichen, folge der Learn-Seite im Abschnitt „Referenzen“.):

1. Melde dich an unter <https://ai.azure.com> und vergewissere dich, dass der Schalter **New Foundry** aktiviert ist.
2. Öffne dein Projekt und wähle **Verbindungen**. (**Modelle > Verbindungen** zeigt die Modellverbindungen an.)
3. Wähle **Verbindung hinzufügen**, und dann **Modell**.
4. Wähle die Quelle aus. Für einen Kurs behandelt dieser Leitfaden die folgenden Quellen: **Microsoft Foundry**, **Azure OpenAI** und **AI Gateway** . Die Quelle **OpenAI** – (eine OpenAI-kompatible Adresse und ein Schlüssel –) sowie die Quelle **Serverless Model ((Vorschau))** sind hier keine Standardoptionen.
5. Wähle den **kleinstmöglichen Bereich**. Verwende *den Projektbereich*, , damit nur das Projekt des Kurses die Verbindung verwenden kann. Eine Verbindung mit *Ressourcenbereich* steht allen Projekten in dieser Ressource zur Verfügung, möglicherweise also auch anderen Kursen.
6. Wähle **nur die Modelle oder Aliase aus, die der Kurs benötigt.** Laut Learn muss „mindestens ein Modell oder Alias ausgewählt werden, das/die das Protokoll und die Tools deines Agenten unterstützt“. Für diese Zusatzaufgabe bedeutet das: Responses-Protokoll und Tool- (Funktionsaufrufe) .
7. Gewähre der verwalteten Identität deines Projekts Zugriff auf das Ziel. Bitte den Eigentümer des Ziels um die **Rolle mit den geringsten Berechtigungen, die nur Modellaufrufe zulässt**, niemals Owner oder Contributor. Die Learn-Seite nennt für diesen Schritt keine Rolle, deshalb tut es dieser Leitfaden auch nicht.

Wenn du die Wahl hast, bevorzuge Microsoft Entra ID (also die verwaltete Identität des Projekts,) gegenüber einem Schlüssel. Ein Schlüssel umgeht die Rollenprüfungen und ist ein weiteres Geheimnis, das geschützt werden muss. Falls die Verbindung einen Schlüssel enthält, lass ihn dort: Kopiere ihn nicht in ein Skript, ein Notizbuch, eine `.env` Datei oder dieses Repository.

### A3. Entscheiden, ob die Verbindung akzeptiert werden kann

Prüfe jede Zeile. Wenn eine Prüfung nicht bestanden wird, **lehne die Verbindung ab**.

| Prüfung | Ablehnen, wenn | So findest du es heraus |
|---|---|---|
| Bereich | er ist größer als für den Kurs erforderlich (eine Verbindung mit Ressourcenbereich, die von anderen Projekten in der Ressource verwendet werden kann,)oder sie befindet sich in einem anderen Projekt als dem der Lernenden | Das Portal zeigt den Bereich an. Öffne die Verbindung über das Projekt der Lernenden. |
| Ziel | das Projekt das Ziel nicht erreichen kann oder der Eigentümer des Ziels der verwalteten Identität keinen Zugriff gewährt hat | Der Testprompt in A4 schlägt mit einer Anmelde-, Berechtigungs- oder Nicht-gefunden-Antwort fehl. „Behebe“ das Problem nicht mit einem Schlüssel, den du nicht erhalten hast. |
| Protokoll | das ausgewählte Modell oder der Alias unterstützt das **Responses-** Protokoll, das die Labore verwenden, oder keine Tool-Aufrufe | Eigene Prüfung von Learn: Sende einen einfachen Prompt und teste anschließend Tool-Aufrufe (A4). Bei einem Gateway endet die Basis-URL mit `/openai/v1`, ohne Bereitstellungsnamen im Pfad und ohne `api-version` |
| Backend | du das tatsächliche Modell, die Version und die Region dahinter nicht benennen kannst oder der Eigentümer nicht mindestens sechs Monate Verfügbarkeit nach dem Kurs zusichert | Frage den Eigentümer des Ziels schriftlich. Ein Alias oder ein erneuerter Schlüssel kann ändern, welche Antwort zurückkommt, ohne dass sich etwas an deinem Projekt ändert. |
| Weiterleitung | das Gateway wählt das Backend für dich aus (intransparente Weiterleitung) oder wechselt bei einem Fehler zu einem anderen Modell | Frage nach den Weiterleitungsregeln. Wenn ein Backend zum Einsatz kommen kann, dessen Verwendung du nicht belegen kannst, lehne die Verbindung ab. |
| Bewertung | ein **modellbasierter Bewerter** (ein Modell, das die Antworten eines anderen Modells bewertet) den du zur Übung zur Bewertung hinzufügst, wird selbst über eine Verbindung aufgerufen, die diese Prüfungen nicht besteht | die Bewertung in dieser Zusatzaufgabe selbst erfolgt mit einfachem Python, (einem exakten Abgleich,) und benötigt keinen Bewerter. Falls du einen hinzufügst, muss er genauso lange verfügbar bleiben wie das Modell, das er bewertet: mindestens sechs Monate. |
| Funktionen | ein Laborschritt erfordert Agentenspeicher, Schutzmechanismen, Foundry IQ, Agentenoptimierung, die Generierung synthetischer Daten, Echtzeit-Audio oder ein Vision-Entscheidungsmodell | Learn führt diese Funktionen als mit verbundenen Modellen nicht unterstützt auf. Nimm sie nicht in den Kurs auf. |

> **Eine erfolgreiche Verbindung allein bedeutet nicht, dass das Modell genehmigt ist.** Eine Verbindung zeigt, dass dein Projekt etwas erreichen kann. Sie sagt nicht aus, welches Modell antwortet, ob dieses Modell in sechs Monaten noch existiert, wer dafür bezahlt oder welches Kontingent gilt. In diesem Leitfaden wurde nicht überprüft, wie ein verbundenes Modell abgerechnet wird. Frage deshalb den Eigentümer des Ziels.

### A4. Erst einen Prompt, dann separat das Tool testen

Lege die beiden Umgebungsvariablen wie in [README.md](README.md)in Schritt 3 fest, verwende aber als Modell die Verbindungsreferenz:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Sieh dir die Ausgabe in zwei getrennten Abschnitten an:

1. **Ein Prompt.** Die Zeile `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` zeigt, dass der Agent deine Referenz gespeichert und das Projekt sie wieder zurückgegeben hat. Die folgenden Zeilen zeigen die gekennzeichnete Frage, zum Beispiel `The agent answered 'setup', which counts as: setup`. Das ist eine einzelne Frage, die über die Verbindung beantwortet wurde.
2. **Der Tool-Aufruf.** Die Zeilen `Tool call: lookup_lesson(...)` und `The answer contains the lesson path the tool returned: yes` zeigen, dass das Modell die Funktion angefordert hat, dein Code die Argumente geprüft und die Funktion ausgeführt hat und das Modell das Ergebnis verwendet hat. Ein Modell kann einen einfachen Prompt beantworten und bei Tool-Aufrufen trotzdem scheitern. Deshalb ist dies eine separate Prüfung.

Wenn einer der beiden Abschnitte fehlschlägt, ist die Verbindung noch nicht für den Kurs bereit. Das Skript sendet ungefähr drei Modellanfragen. Für dieselben beiden Prüfungen empfiehlt Learn außerdem den Agent Playground im Portal.

### A5. Bei Fehlern anhalten

Die Skripte geben eine kurze Meldung aus und werden beendet. Die Meldung endet mit „Es wurde kein anderes Modell, keine andere Verbindung und kein anderer Endpunkt ausprobiert.“ Genauso solltest du vorgehen: Behebe die Verbindung oder wähle einen anderen genehmigten Weg und informiere die Lernenden. Niemals:

* Ein Skript auf die eigene Adresse des Backends richten, denn damit werden das Gateway und alle von ihm durchgesetzten Regeln umgangen;
* einen Schlüssel aus dem Ziel in ein Skript, ein Notizbuch oder eine Umgebungsvariable kopieren;
* das Anmeldetoken eines Lernenden an ein verbundenes Modell oder ein Gateway weitergeben (Learn warnt davor bei Tools, die im Namen eines Benutzers handeln. Keines der Skripte hier tut das;);
* den Code stillschweigend ein anderes Modell ausprobieren lassen, wenn eines fehlschlägt.

Es wurde nicht geprüft, was der tatsächliche Dienst bei einer gelöschten oder nicht erreichbaren Verbindung zurückgibt. Die Skripte geben für 400, 401, 403, 404 und 429 einen konkreten Hinweis aus. Bei jedem anderen HTTP-Status lautet die Meldung „Der Dienst hat mit HTTP … geantwortet.“ Danach folgt derselbe Schlusssatz.

### A6. Gateways und Bring-Your-Own-Model: nur Erweiterungen für Lehrkräfte

Ein Gateway oder **Bring Your Own Model** (also die Verwendung eines Modells, das von jemand anderem gehostet wird,)gehört nicht zum Lernendenpfad. Falls du eines hinzufügst:

* **Weise jedes mögliche Backend nach,** das das Gateway verwenden kann: Modell, Version und Region, ob es das Responses-Protokoll und Tool-Aufrufe unterstützt. Lehne intransparente Weiterleitung, automatisches Ausweichen auf ein anderes Modell und jeden Alias ab, den du keinem benannten Backend zuordnen kannst.
* Sende die vollständige Laufzeitadresse des Gateways, niemals die des Backends. Für Responses empfiehlt Learn eine Basis-URL, die mit `/openai/v1`endet, ohne Bereitstellungsnamen im Pfad und ohne `api-version`.
* Lass **Serverless Model** -Verbindungen, die sich in der Vorschau befinden, aus dem Kurs heraus, sofern dein Team dieses Risiko nicht ausdrücklich akzeptiert hat.
* Baue keine Laborschritte auf Funktionen auf, die von verbundenen Modellen nicht unterstützt werden (siehe letzte Zeile von A3).

### A7. Was zu dokumentieren ist

Führe eine kurze Aufzeichnung **außerhalb des Repositorys**: mit Datum und Namen des Projekts, (nicht dessen Endpunkt,)Name, Quelle und Bereich der Verbindung, Eigentümer des Ziels, Backend-Modell, Version und Region *so, wie sie vom Eigentümer angegeben werden,*, Ausmusterungsdatum, geprüftem Protokoll, Ausgabe von `03_prompt_agent.py`und allem, was du nicht geprüft hast. Dokumentiere niemals Schlüssel, Token, Endpunkte, Mandanten- oder Abonnement-IDs oder echte Nachrichten von Lernenden.

## Teil B: Übung für Lernende (Schreibgeschützt)

In dieser Übung listest du auf, was dein Projekt enthält, und ermittelst, welche Modelle *nativ* und welche über eine *Verbindung*. bereitgestellt werden. Du benötigst die Einrichtung aus [README.md](README.md), den Schritten 1 bis 3: (die Pakete, die Anmeldung und die Umgebungsvariablen.)Dieses Skript liest nur Informationen aus `FOUNDRY_PROJECT_ENDPOINT`und funktioniert daher auch, bevor du eine Bereitstellung ausgewählt hast.

### B1. Das Skript speichern

Speichern Sie dies unter `list_models.py` in diesem Ordner neben `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

Was das Skript in Worten macht: Es meldet sich mit `DefaultAzureCredential` (Ihrer `az login` Sitzung)an, öffnet Ihr Projekt und stellt zwei **Lese** Anfragen, eine für Bereitstellungen und eine für Verbindungen. Jede Liste befindet sich in ihrem eigenen `try`, sodass Sie die andere weiterhin sehen, wenn eine Liste nicht zugänglich ist. Es gibt die Namen und Typen der Verbindungen aus und *nichts anderes über sie*: die Adresse, die Anmeldedaten und die Metadaten einer Verbindung können Geheimnisse enthalten, und das Skript fragt den Dienst niemals nach Anmeldedaten.

Wir haben dieses Skript einmal mit einem echten Projekt ausgeführt. Es stellte zwei `GET` Anfragen und gab beide Listen aus. Die Offline-Tests führen es außerdem mit einem gefälschten Dienst aus und prüfen, dass es nur `GET` Anfragen stellt und niemals ein Geheimnis ausgibt.

### B2. Ausführen

```powershell
python list_models.py
```

Die folgende Ausgabe stammt vom Offline-Fake in `tests/`. Die Namen sind für den Test erfunden und stammen nicht aus einem echten Projekt. Bei unserem Live-Lauf hatte die echte Liste dieselben Spalten: eine native Bereitstellung mit Modell, Version und `GlobalStandard` Typ sowie eine leere Verbindungsliste.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Ausgabe lesen

* **Name** ist das, was Ihr Code in `FOUNDRY_MODEL_DEPLOYMENT` für eine native Bereitstellung einträgt.
* **Modell** und **Version** geben an, was laut Ihrem Projekt hinter diesem Namen steckt. `not reported` bedeutet, dass das Projekt keine Angabe gemacht hat. Das ist nicht dasselbe wie „nichts“.
* **Bereitstellungstyp** gibt an, wie die Bereitstellung gehostet und abgerechnet wird. `Standard` und `GlobalStandard` sind Beispiele.
* **Verbindung** ist `none (native)` bei einer nativen Bereitstellung. Ein Name bedeutet, dass die Bereitstellung über diese Verbindung erfolgt.
* **Verbindungen** zeigen nur einen Namen und einen Typ. Aus der Liste geht nicht hervor, welche Modelle eine Verbindung bereitstellt. Fragen Sie Ihre Lehrkraft oder öffnen Sie im Portal **Modelle > Verbindungen** .

Zwei Ergebnisse sind gültig und keine Fehler:

* `could not list: Sign-in or permission problem ...` bedeutet, dass Ihre Rolle diese Liste möglicherweise nicht lesen darf. Tragen Sie in die Tabelle unten „nicht zugänglich“ ein und fahren Sie fort. (Bei unserem Live-Lauf funktionierten beide Listen, aber das Konto hatte weitergehende Rollen als Foundry User. Daher ist NICHT BESTÄTIGT, welche Rollen Bereitstellungen oder Verbindungen auflisten dürfen.)
* Eine leere Verbindungsliste bedeutet, dass Ihr Projekt keine Verbindungen hat.

Jeder Dienstfehler, den diese Skripte erläutern, endet mit dem Satz `No other model, connection or endpoint was tried.` In einigen dieser Meldungen wird `FOUNDRY_MODEL_DEPLOYMENT`erwähnt, was dieses Skript nicht verwendet. Ignorieren Sie diesen Teil hier.

### B4. Tabelle ausfüllen und Fragen beantworten

Kopieren Sie diese Tabelle und füllen Sie für jede Bereitstellung, die Sie gesehen haben, eine Zeile aus:

| Name | Nativ oder verbunden? | Was ich eintragen würde in `FOUNDRY_MODEL_DEPLOYMENT` | Wem gehört das Modell? |
|---|---|---|---|
| | | | |

Beantworten Sie anschließend in eigenen Worten:

1. Welche Bereitstellungen sind nativ, und woran erkennen Sie das?
2. Nennt eine Bereitstellung eine Verbindung? Was sagt Ihnen das darüber, wo ihr Modell ausgeführt wird?
3. Welche genaue Zeichenfolge würden Sie für jeden der beiden Pfade in `FOUNDRY_MODEL_DEPLOYMENT`festlegen, und woher würden Sie die einzelnen Teile nehmen?
4. Wem gehört das Modell hinter einer Verbindung? Nennen Sie zwei Dinge, die dieser Eigentümer tun könnte, ohne dass Sie es auf Ihrer Seite bemerken würden.

### B5. Vorhersagen, nicht ausführen

Sie setzen `FOUNDRY_MODEL_DEPLOYMENT` auf eine Verbindungsreferenz und führen dann `01_first_response.py`aus. Was gibt das Skript aus *bevor* es die Eingabeaufforderung sendet? Welche Anfrage **nicht** gesendet? Was geschieht, wenn der Dienst die Referenz ablehnt? Notieren Sie Ihre Vorhersage und vergleichen Sie sie dann mit dem Lösungsschlüssel.

### Lösungsschlüssel für Lehrkräfte

| Frage | Antwort |
|---|---|
| B4.1 | Die Zeilen, in denen in der Verbindungsspalte `none (native)` |
| B4.2 | steht. Eine benannte Verbindung bedeutet, dass die Bereitstellung über diese Verbindung erfolgt. Das Modell wird also am Ziel und nicht in Ihrer Ressource ausgeführt. Ein leeres Ergebnis beweist nichts: Wir haben nicht überprüft, ob der Dienst verbundene Modelle auf diese Weise auflistet |
| B4.3 | Nativ: `<your-deployment-name>`. Verbindung: `<connection-name>/<model-name>`. Den Modellnamen oder den Alias des Gateways erfahren Sie von der Lehrkraft oder unter **Modelle > Verbindungen** im Portal, da die Auflistung diese Angabe nicht enthält |
| B4.4 | Der Eigentümer des Ziels. Diese Person könnte die Bereitstellung löschen, einen Schlüssel rotieren, den Zugriff des Projekts entziehen, einen Alias einem anderen Modell zuordnen oder das Modell außer Betrieb nehmen. Eine abgelehnte Anfrage wird als Fehler angezeigt, ein Alias, der unbemerkt auf ein anderes Modell verweist, hingegen nicht. Deshalb fordert A3 dazu auf, das Backend schriftlich festzuhalten |
| B5 | Es gibt den Hinweis „`FOUNDRY_MODEL_DEPLOYMENT` looks like a project connection ('<connection-name>/<model-name>'), kein Bereitstellungsname, daher schlägt dieses Skript nicht nach ...“. Es sendet **keine** Bereitstellungsabfrage. Anschließend sendet es die Eingabeaufforderung mit der Referenz als Modell. Wenn der Dienst sie ablehnt, gibt das Skript den erläuterten Fehler aus, beendet sich und meldet, dass kein anderes Modell, keine andere Verbindung und kein anderer Endpunkt ausprobiert wurde. Bei unserem Live-Lauf wurde eine erfundene Referenz mit HTTP 400 abgelehnt (connection not found), was zeigt, dass der Dienst den Teil vor dem Schrägstrich als Verbindungsnamen liest. Eine echte Verbindung wurde nicht getestet |

## Was in diesem Leitfaden nicht überprüft wurde

| Nicht überprüft | Warum das wichtig ist |
|---|---|
| Dass die Responses-Route am Projektendpunkt eine echte `<connection-name>/<model-name>` akzeptiert, wenn Sie sie direkt aufrufen (`01_first_response.py`) | Unser Projekt hatte keine Verbindung. Eine erfundene Referenz wurde als Verbindungsname gelesen und abgelehnt (HTTP 400), sowohl bei dieser direkten Route als auch beim Aufruf eines Agents (`03_prompt_agent.py`). `03_prompt_agent.py` und `04_agent_framework.py` die Referenz in einem Agent speichern, was der dokumentierten Verwendung entspricht |
| Dass eine Bereitstellung, die über eine Verbindung erfolgt, in der Liste den Namen dieser Verbindung angibt | Das SDK hat ein `connection_name` Feld, aber die echte Liste, die wir gesehen haben, enthielt keine verbundene Bereitstellung |
| Der tatsächliche Statuscode für eine gelöschte oder nicht erreichbare Verbindung | Eine erfundene Verbindung führte zu HTTP 400. Bei einer echten Verbindung, die gelöscht wurde oder nicht erreichbar ist, gehen die Skripte sicher damit um, aber der genaue Hinweis kann abweichen |
| Welche Rollen Bereitstellungen und Verbindungen auflisten dürfen | Teil B zeigt möglicherweise `could not list` |
| Wie die Nutzung eines verbundenen Modells abgerechnet wird und welches Kontingent gilt | Fragen Sie den Eigentümer des Ziels |
| Welche Rolle das Ziel der verwalteten Identität des Projekts zuweisen muss | Auf der Learn-Seite wird keine genannt |

## Referenzen

* [Verbundene Modelle für Agents (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Rollenbasierte Zugriffssteuerung für Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Zeitplan für die Einstellung von Modellen (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Welches SDK und welchen Endpunkt Sie verwenden sollten (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Zurück zur README der Zusatzmaterialien](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->