# Optional: Bilder mit einem MAI-Bildmodell generieren und bearbeiten

> **Status: live mit einem Modell getestet, mit Einschränkungen.** Am 2026-12-11 wurden das `generate` und `edit` Vorgänge, die Anmeldung mit Microsoft Entra ID, Größenprüfungen, das Bildbudget sowie die Fehlermeldungen bei einem falschen Bereitstellungsnamen und zu vielen Anfragen (429) wurden mit einer privaten Testbereitstellung eines MAI-Bildmodells getestet. Die Anmeldung mit API-Schlüssel, Inhaltsfilterfehler, Weiterleitungen, JPEG- und Mehrbild-Bearbeitungen sowie Größen über 1.048.576 Pixel wurden **nicht** live getestet (nur einige davon wurden mit einem lokalen Fake-Server getestet). Dieses Testmodell wird am 2027-05-01 eingestellt und erfüllt daher nicht die Sechsmonatsregel dieses Kurses; in diesem Lab wird kein Standardmodell genannt und keines empfohlen. Siehe [Vorbereitung](#before-you-start).

Dies ist ein **optionales** gehostetes Lab. Die übrigen Lektionen zu Computer Vision laufen auf deinem eigenen Computer. Dieses Lab greift auf ein in der Cloud gehostetes Modell zu. Dafür brauchst du ein Azure-Konto und ein bereitgestelltes Modell, und jede Bildgenerierung kostet Geld.

## Was du lernen wirst

- Wie du ein Bildmodell dazu aufforderst, ein Bild aus Text zu **generieren** .
- Wie du es aufforderst, ein Bild zu **bearbeiten** , das du ihm bereitstellst.
- Wie du ein Lab mit einem integrierten Bildbudget klein und kostengünstig hältst.
- Wie du generierte Bilder verantwortungsvoll verwendest.

## Was MAI-Bildmodelle können und was nicht

MAI-Bildmodelle nehmen **Text und Bilder entgegen und geben ein Bild aus**. Sie erstellen und bearbeiten Bilder.

Sie **sehen** sich ein Bild jedoch nicht an und sagen dir, was darauf zu sehen ist. Soweit aus den am 2026-12-11 geprüften Microsoft-Learn-Seiten hervorgeht, kann kein MAI-Modell Bilder klassifizieren, Objekte erkennen oder segmentieren. Deshalb bleiben die Lektionen zu Klassifizierung, Erkennung und Segmentierung in diesem Abschnitt unverändert. In diesen Lektionen geht es darum, zu lernen, wie diese Modelle funktionieren.

## Vorbereitung

### Prüfe zuerst den Modelllebenszyklus

Die Modellverfügbarkeit ändert sich schnell. Am **2026-12-11** haben wir Folgendes gefunden:

| Modellfamilie | Angaben auf Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Vorschau, **eingestellt am 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Im [Einstellungszeitplan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) als allgemein verfügbar (GA) aufgeführt, mit Einstellung am **2027-05-01**. Auf der [Modellseite](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) werden sie als Vorschau bezeichnet. Die Angaben auf Learn widersprechen sich hier. |
| MAI-Image-2.7, 2.7-Flash | Vorschau. Noch kein Eintrag im Einstellungszeitplan. |

Als **kein MAI-Bildmodell allgemein verfügbar und zugleich mit ausreichend großem Abstand zur Einstellung war** als diese Lektion verfasst wurde, solltest du den Einstellungszeitplan öffnen, ein noch verfügbares Modell auswählen und seinen Bereitstellungsnamen dort verwenden, wo in dieser Lektion `<your-deployment-name>`steht. Maßgeblich ist der Zeitplan, nicht diese Tabelle.

### Kosten

Jedes Bild kostet Geld. Den aktuellen Preis konnten wir nicht ablesen (die Azure-Preisseite lädt ihre Zahlen mithilfe von Skripten). Prüfe die [Azure-Preisseite](https://azure.microsoft.com/pricing/) vor Beginn. In einem Microsoft-Beispiel wurde folgender Preis angegeben: $0,05 pro Bild für MAI-Image-2.5. Dieses Modell wurde eingestellt, verlasse dich also nicht darauf.

Das Notebook verwendet **5 Bilder** und beendet sich bei **10**. Ändere das Budget nur, wenn du die Kosten verstehst.

### Ratenbegrenzungen

Bei neuen Konten können niedrige Grenzwerte gelten. Laut Learn liegt Stufe 1 bei 6 Anfragen pro Minute für Modelle der Version 2.6 und bei 2 pro Minute für Modelle der Version 2.5; Stufe 0 ist (kostenlos) und liegt bei 0. Wenn du die Fehlermeldung „zu viele Anfragen“ erhältst (HTTP 429, Code `RateLimitReached`), warte die in der Antwort des Dienstes angegebene Zeit ab, die im `retry-after-ms` Header (wird sie in Sekunden angezeigt) und versuche es erneut. Bei einer Bereitstellung mit sehr geringer Kapazität tritt dieser Fehler häufig auf, selbst bei einzelnen Anfragen direkt hintereinander. Der Code unternimmt absichtlich keinen erneuten Versuch, damit dir keine versteckten Wiederholungsversuche berechnet werden. Bei einem 429-Fehler wurde kein Bild erzeugt, er wird also nicht auf dein Bildbudget angerechnet.

Zwei weitere Beobachtungen aus dem Live-Test: Bei einem falschen Bereitstellungsnamen wird HTTP 404 mit dem Code `DeploymentNotFound`zurückgegeben. Bei einer Bildbearbeitung kommt ein PNG zurück, dessen Größe nicht immer der des Eingabebilds entspricht (ein Bild mit 768 x 768 Pixeln kam mit 1024 x 1024 Pixeln zurück). Lies daher die Größe des Ergebnisses aus, statt sie vorauszusetzen.

### Was du brauchst

- Ein Azure-Abonnement und eine Microsoft Foundry-Ressource.
- Ein bereitgestelltes MAI-Bildmodell. Für die Bereitstellung ist eine Rolle wie „Cognitive Services Contributor“ erforderlich.
- Die Berechtigung, das Modell aufzurufen. Welche Datenebenenrolle Entra ID benötigt, konnten wir nicht herausfinden. Frage daher den Besitzer der Ressource.
- Python 3 (die Offlinetests wurden mit Version 3.13 ausgeführt).

## Einrichtung

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Lege diese Umgebungsvariablen fest. Das Notebook liest sie ein und gibt sie niemals aus.

| Variable | Bedeutung |
|---|---|
| `MAI_ENDPOINT` | Die Adresse deiner Ressource, zum Beispiel `https://<resource>.services.ai.azure.com` (ohne Pfad am Ende) |
| `MAI_IMAGE_DEPLOYMENT` | Der Name, den du deiner Bereitstellung gegeben hast. Es gibt keinen Standardwert. |
| `MAI_API_KEY` | Optional. Wenn diese Variable nicht gesetzt ist, meldet sich der Code stattdessen mit Microsoft Entra ID an. |

**Bevorzuge Entra ID.** Dabei wird deine eigene Anmeldung verwendet (zum Beispiel nach `az login`) und es gibt kein Geheimnis, das offengelegt werden könnte. Verwende nur dann einen Schlüssel, wenn es unbedingt nötig ist, speichere ihn in einer Umgebungsvariable und füge ihn niemals in ein Notebook ein oder committe ihn.

## Lab ausführen

Öffne [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) und führe die Zellen nacheinander aus. Dabei wird Folgendes ausgeführt:

1. Verbinden und die Einstellungen überprüfen, bevor etwas gesendet wird.
2. Ein Bild einer Tasse generieren.
3. Dieses Bild bearbeiten.
4. Mit Pillow eine grobe Skizze zeichnen und daraus ein Bild erstellen.
5. Einen vagen Prompt mit einem konkreten vergleichen.
6. Anzeigen, wie viel vom Budget noch übrig ist.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) ist ein kleiner Client, dessen Code du lesen kannst. Er überprüft die Bildgrößen **vor dem** Senden: jede Seite mindestens 768 Pixel, insgesamt standardmäßig höchstens 1.048.576 Pixel (die strengste dokumentierte Begrenzung, damit es überall funktioniert). Einige Modelle erlauben größere Bilder; für das Modell MAI Image 2.7 nennt die Modellkarte 4.194.304 Pixel. Du kannst größere Werte übergeben, `Limits` wenn dein Modell sie zulässt.

So führst du die Offlinetests aus (kein Azure erforderlich):

```bash
python -m unittest discover -s tests -v
```

## Bilder verantwortungsvoll verwenden

Auch mit den Sicherheitsfiltern von Microsoft können Bildmodelle schädliche oder ungerechte Bilder erzeugen. Laut Learn sind Gewalt, sexuelle Inhalte, Persönlichkeiten des öffentlichen Lebens und Markenzeichen Risikobereiche.

- **Erzeuge** keine Bilder von realen Personen ohne deren Zustimmung und bearbeite sie nicht, um jemanden nachzuahmen.
- **Bearbeite** keine Fotos von Kindern. Fotorealistische Bearbeitungen von Minderjährigen sind standardmäßig gesperrt.
- **Verwende** keine sensiblen personenbezogenen Daten als Prompts oder Eingabebilder.
- Generierte Personen können Vorurteile aus den Trainingsdaten widerspiegeln. Betrachte die gesamte Bilderserie, nicht nur ein einzelnes Bild.
- **Kennzeichne Bilder als KI-generiert,** wenn du sie teilst. In dem von uns gelesenen Artikel fanden wir keine Beschreibung integrierter Herkunfts- oder Wasserzeichenmetadaten. Geh also nicht davon aus, dass die Datei dies selbst angibt.

Wird eine Anfrage durch einen Filter blockiert, löst der Code `MAIContentFilterError`aus. Das tatsächliche Fehlerformat ist nicht dokumentiert, daher erkennt der Code den Fehler anhand der Meldung. Das ist als bestmögliche Einschätzung zu verstehen.

## Weiterführende Informationen

- [MAI-Bildmodelle in Microsoft Foundry bereitstellen und verwenden](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Einstellungszeitplan für Modelle](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft-AI-Beispiele](https://github.com/microsoft-foundry/microsoft-ai-samples) (suche nach den `mai-image` Ordnern)
- Verwandte Lektionen: [GANs](../10-GANs/README.md) und [Multimodale Netzwerke](../../X-Extras/X1-MultiModal/README.md)

## Aufgabe

Bearbeite die [Aufgabe](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->