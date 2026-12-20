# Mitwirkung an AI for Beginners

Danke, dass du neuen Lernenden hilfst. Du kannst eine Lektion verbessern, ein Notebook korrigieren, einen Link reparieren oder eine Erklärung verständlicher machen. Dieser Leitfaden erklärt, wie du eine Änderung vorschlägst und worauf Reviewer achten. KI-Coding-Agenten sollten außerdem die Vorgaben in [AGENTS.md](./AGENTS.md).

## Bevor Sie beginnen

**Beitragslizenzvereinbarung (CLA).** Für die meisten Beiträge ist eine CLA erforderlich, in der Sie bestätigen, dass Sie das Recht haben, uns die Rechte zur Nutzung Ihres Beitrags einzuräumen, und uns diese Rechte auch einräumen. Weitere Informationen finden Sie unter <https://cla.opensource.microsoft.com>. Wenn Sie einen Pull Request erstellen, prüft ein Bot, ob Sie unterschreiben müssen, und teilt Ihnen mit, was zu tun ist. Sie unterschreiben einmalig für alle Repositorys, die die Microsoft-CLA verwenden.

**Verhaltenskodex.** Dieses Projekt befolgt den [Microsoft Open Source-Verhaltenskodex](./CODE_OF_CONDUCT.md). Fragen oder Bedenken richten Sie bitte an [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Fragen und Hilfe.** Siehe [SUPPORT.md](./SUPPORT.md). Melde eine Sicherheitslücke vertraulich, wie [SECURITY.md](./SECURITY.md) es beschreibt. Eröffne dafür kein öffentliches Issue.

## Übersetzungen werden automatisch generiert

> **Bitte bearbeiten Sie übersetzte Dateien nicht.** Alle Übersetzungen werden automatisch von [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) aus der englischen Quelle erstellt. Manuelle Änderungen an Übersetzungen werden nicht akzeptiert, und der Übersetzer überschreibt sie.

- Fügen Sie nichts hinzu, bearbeiten Sie nichts, benennen Sie nichts um und löschen Sie nichts in `translations/`, `translated_images/` oder einem anderen Ordner namens `translations`.
- Um einen Fehler zu beheben, der in jeder Sprache auftritt, korrigieren Sie die englische Datei in diesem Repository. Die Übersetzungen werden automatisch aktualisiert.
- Um ein Problem in einer Sprache zu melden, z. B. eine falsche Formulierung, fehlerhafte Formatierung oder nicht übersetzten Text, oder um eine neue Sprache anzufragen, öffnen Sie ein Issue unter [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Ein Pull Request, der übersetzte Dateien ändert, wird mit einem Verweis auf diesen Abschnitt geschlossen.

Weitere Einzelheiten finden sich in [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Was beigetragen werden kann

Gute Beiträge:

- Behebe Tippfehler, Grammatikfehler und defekte oder verschobene Links.
- Repariere Code, der nicht mehr ausgeführt wird, weil sich eine Bibliothek geändert hat, ein Modell außer Betrieb genommen wurde oder ein Datensatz verschoben wurde.
- Erkläre ein Konzept verständlicher oder füge Alternativtexte, aussagekräftige Linktexte und Bildunterschriften hinzu.
- Bearbeite ein Thema aus der Liste „Looking for Contributions“ in [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Bitte eröffne ein Issue und warte auf eine Antwort eines Maintainers, bevor du mit einer neuen Lektion oder einem neuen Projekt, einer neuen Abhängigkeit oder einem neuen Tool, einer Änderung an der Website, dem Build oder der CI oder einer Neufassung beginnst, die sich über mehrere Lektionen erstreckt.

## Richtlinien

### Halte es kurz und erkläre, warum.

Nehmen Sie pro Pull Request eine logische Änderung vor. Beschreiben Sie, was geändert wurde und warum („der Link lieferte einen 404-Fehler“, „das Notebook funktionierte mit der aktuellen Keras-Version nicht“). Reviewer lesen zuerst die Beschreibung. Verlinken Sie das zugehörige Issue.

### Bringe den Code zum Laufen

Führe jedes Notebook oder Skript, das du änderst, in einer frischen Umgebung von oben bis unten aus und gib im Pull Request an, was du ausgeführt hast. Verwende Python 3.11 oder 3.12 (siehe [troubleshoot.md](./troubleshoot.md)). Kennzeichne jede Prüfung `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` oder `NOT RUN`, nenne den Befehl und die Umgebung und stelle einen Smoke-Test nicht als vollständigen Durchlauf dar. [AGENTS.md](./AGENTS.md) legt die Kennzeichnungen fest, und [etc/notebook-tests](./etc/notebook-tests/README.md) kann ein Notebook ausführen und die Nachweise speichern.

### Verwenden Sie aktuelle, unterstützte Modelle

Jedes Modell, dessen Verwendung in einem Beispiel, einer Übung oder einem Lab von Lernenden verlangt wird, darf nicht veraltet, außer Betrieb genommen, als Legacy eingestuft oder in der Vorschau sein. Idealerweise ist es noch mindestens sechs Monate lang offiziell verfügbar.

Wenn du ein veraltetes Modell findest, ersetze es. Führe anschließend alles erneut aus und korrigiere jedes Codebeispiel und jede Übung, in denen es verwendet wurde, und aktualisiere den Text, die Ausgaben, Screenshots und Quizfragen, in denen es erwähnt wird. Führe die [Modell-Vorabprüfung](./etc/model-preflight/README.md) aus und füge deren Protokoll in den Pull Request ein. Historische Erwähnungen, etwa „GPT-3 erschien 2020“, behalten ihre ursprünglichen Namen. Die vollständigen Regeln stehen in [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Abhängigkeiten fixieren und synchronisieren

Pakete in den öffentlichen Registries auf exakte Versionen festlegen (PyPI und npm). Halten Sie `requirements.txt` und `.devcontainer/requirements.txt` identisch. Binder hat seine eigene `binder/requirements.txt`. Erläutern Sie jede neue Abhängigkeit im Pull Request und committen Sie niemals Zugangsdaten oder private Paketquell-URLs.

### Quizze

Bearbeite die englische Quiz-Quelldatei, `etc/quiz-src/questions-en.txt`. Bearbeite nicht die generierte JSON-Datei in `etc/quiz-app/src/assets/translations/`. Gib in der Pull-Anfrage an, dass sich die Quiz-Quelldatei geändert hat, damit ein Maintainer die JSON-Datei neu generieren kann. Bevor du die Quiz-App änderst, starte `npm run lint` in `etc/quiz-app`.

### Links, Bilder und Barrierefreiheit

Verwende relative Links innerhalb des Repositorys und aussagekräftige Linktexte. Prüfe, ob jeder hinzugefügte oder beibehaltene Link weiterhin funktioniert. Gib jedem Bild einen Alternativtext, der beschreibt, was es zeigt.

### Keine Geheimnisse oder personenbezogenen Daten

Committe keine Schlüssel, Tokens, Endpunkte, personenbezogenen Daten oder privaten Paketquellen-URLs und prüfe auch, dass die Notebook-Ausgaben nichts davon enthalten.

## Checkliste für Pull Requests

Die [Pull-Request-Vorlage](./.github/PULL_REQUEST_TEMPLATE.md) enthält dieselbe Liste.

- [ ] Eine logische Änderung, und die Beschreibung erklärt, warum.
- [ ] Nur englischsprachige Dateien. Keine Änderungen unter `translations/`, `translated_images/` oder einem anderen Ordner namens `translations`.
- [ ] Ich habe jedes Notebook oder Skript ausgeführt, das ich geändert habe, und gebe an, was ausgeführt wurde und was nicht.
- [ ] Jedes Modell in einem geänderten Beispiel ist aktuell. Wenn ich eines ersetzt habe, habe ich alles, was es verwendet, erneut ausgeführt und den Preflight-Bericht beigefügt.
- [ ] Links funktionieren und Bilder haben Alternativtext.
- [ ] Abhängigkeiten sind festgelegt, und die beiden Anforderungsdateien stimmen überein.
- [ ] Keine Geheimnisse, Endpunkte oder personenbezogenen Daten.
- [ ] Ich habe eine Zeile in [changelog.md](./changelog.md) ergänzt, wenn Lernende die Änderung bemerken werden.

## Redaktioneller Umfang und Produkte von Drittanbietern

Dieser Kurs vermittelt Konzepte, keine Produkte. In einer Lektion werden Tools, Bibliotheken, Modelle oder Dienste genannt, wenn dies Lernenden hilft, ein Konzept zu verstehen oder eine Übung abzuschließen, und es wird auf die offizielle Dokumentation verwiesen. Pull Requests, die für eine Lektion nicht erforderliche Produkte, Dienste, Kurse, Newsletter oder persönliche Projekte bewerben, sind nicht erwünscht, es sei denn, ein Maintainer hat ihnen zuvor in einem Issue zugestimmt. Füge keine Affiliate- oder Tracking-Links hinzu.

## Überprüfung und automatisierte Prüfungen

Ein Maintainer überprüft jeden Pull Request. Zu den automatisierten Prüfungen gehören CodeQL, ein Sicherheitsscan der Notebooks sowie Sicherheits- und Browsertests für die Quiz-App. Dependabot schlägt Aktualisierungen von Abhängigkeiten vor. Änderungen unter `.github/`sowie an `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` und `CODE_OF_CONDUCT.md`, die immer von einem Maintainer überprüft werden müssen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->