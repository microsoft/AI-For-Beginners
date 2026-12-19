# Leitfaden zur Fehlerbehebung für AI-For-Beginners

Dieser Leitfaden hilft Ihnen, häufige Probleme zu beheben, die bei der Verwendung oder Mitarbeit am [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) Repository auftreten. Jedes Problem umfasst Hintergrundinformationen, Symptome, Erklärungen und schrittweise Lösungen.

---

## Inhaltsverzeichnis

- [Allgemeine Probleme](#general-issues)
- [Installationsprobleme](#installation-issues)
- [Konfigurationsprobleme](#configuration-issues)
- [Notebooks ausführen](#running-notebooks)
- [Leistungsprobleme](#performance-problems)
- [Probleme mit der Lehrbuch-Website](#textbook-website-problems)
- [Probleme beim Beitragen](#contributing-issues)
- [Häufig gestellte Fragen](#faq)
- [Hilfe erhalten](#getting-help)

---

## Allgemeine Probleme

### 1. Repository lässt sich nicht richtig klonen

**Hintergrund:** Beim Klonen wird eine Kopie des Repositorys auf Ihren Computer übertragen.

**Symptome:**
- Fehler: `fatal: repository not found`
- Fehler: `Permission denied (publickey)`

**Mögliche Ursachen:**
- Falsche Repository-URL
- Unzureichende Berechtigungen
- SSH-Schlüssel nicht konfiguriert

**Lösungen:**
1. **Repository-URL überprüfen.**  
   Verwenden Sie die HTTPS-URL:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Zu HTTPS wechseln, wenn SSH fehlschlägt.**  
   Wenn Sie `Permission denied (publickey)`sehen, verwenden Sie stattdessen den obigen HTTPS-Link anstelle von SSH.
3. **SSH-Schlüssel konfigurieren (optional).**  
   Wenn Sie SSH verwenden möchten, folgen Sie [der SSH-Anleitung von GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Installationsprobleme

### 2. Probleme mit der Python-Umgebung

**Hintergrund:** Das Repository benötigt Python und verschiedene Bibliotheken.

**Symptome:**
- Fehler: `ModuleNotFoundError: No module named '<package>'`
- Importfehler beim Ausführen von Skripten oder Notebooks

**Mögliche Ursachen:**
- Abhängigkeiten nicht installiert
- Falsche Python-Version

**Lösungen:**
1. **Virtuelle Umgebung einrichten.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Abhängigkeiten installieren.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Python-Version überprüfen.**  
   Verwenden Sie Python 3.11 oder 3.12. Keras 3.15 und Transformers 5.27 benötigen Python 3.11 oder neuer. Für die im Kurs festgelegten Versionen von NumPy 1.26, SciPy 1.13 und pandas 2.2.2 gibt es keine vorgefertigten Pakete für Python 3.13 oder neuer, obwohl neuere TensorFlow-Versionen diese Version unterstützen.
   ```bash
   python --version
   ```

### 3. Jupyter ist nicht installiert

**Hintergrund:** Notebooks sind eine zentrale Lernressource.

**Symptome:**
- Fehler: `jupyter: command not found`
- Notebooks lassen sich nicht starten

**Mögliche Ursachen:**
- Jupyter nicht installiert

**Lösungen:**
1. **Jupyter Notebook installieren.**  
   ```bash
   pip install notebook
   ```
   oder, falls Sie Anaconda verwenden:
   ```bash
   conda install notebook
   ```
2. **Jupyter Notebook starten.**  
   ```bash
   jupyter notebook
   ```

### 4. Konflikte zwischen Abhängigkeitsversionen

**Hintergrund:** Projekte können fehlschlagen, wenn die Paketversionen nicht zueinander passen.

**Symptome:**
- Fehler oder Warnungen zu inkompatiblen Versionen

**Mögliche Ursachen:**
- Veraltete oder miteinander kollidierende Python-Pakete

**Lösungen:**
1. **In einer sauberen Umgebung installieren.**  
   Löschen Sie die alte venv/conda-Umgebung und erstellen Sie eine neue.
2. **Exakte Versionen verwenden.**  
   Führen Sie immer Folgendes aus:
   ```bash
   pip install -r requirements.txt
   ```
   Falls dies fehlschlägt, installieren Sie fehlende Pakete manuell wie in der README beschrieben.
3. **`No module named 'importlib_resources'` wenn ein Notebook `tfds.load`.**
   `tensorflow-datasets` dieses Paket importiert, es aber nur für Python-Versionen unter 3.9 angibt. Die aktualisierten Anforderungen für den Kurs und NLP mit TensorFlow führen es beide auf. Installieren Sie diese Anforderungen erneut oder führen Sie Folgendes aus:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` wenn Sie `tensorflow_datasets`.**
   importieren. In älteren Kursumgebungen wurde TensorFlow 2.17 verwendet, das protobuf auf eine Version unter 5 beschränkte und mit den Metadaten neuerer TensorFlow Datasets in Konflikt geriet. Erstellen Sie mit der aktualisierten `requirements.txt`eine neue Umgebung, anstatt nur protobuf zu aktualisieren. TensorFlow bleibt nun auf Version 2.21, um mit der `tensorflow-text==2.21.1`von Binder übereinzustimmen; auch die separaten NLP-Anforderungen verwenden `tf-keras` Version 2.21. Aktualisieren Sie keines dieser Pakete eigenständig auf Version 2.22.
5. **`ValueError: NoneType copy mode not allowed` beim Speichern eines Keras-Modells.**
   Keras 3.16 übergibt `copy=None` beim Speichern von Gewichten an NumPy, aber die im Kurs verwendete NumPy-Version 1.26 unterstützt diesen Argumentwert nicht. In den Anforderungen ist Keras 3.15 festgelegt, mit dem sich Modelle unter NumPy 1.26 speichern und erneut laden lassen. Installieren Sie die aktualisierten Anforderungen erneut, anstatt NumPy in einer vorhandenen Kursumgebung zu ändern.

---

## Konfigurationsprobleme

### 5. Umgebungsvariablen nicht gesetzt

**Hintergrund:** Einige Module benötigen möglicherweise Schlüssel, Token oder Konfigurationseinstellungen.

**Symptome:**
- Fehler: `KeyError` oder Warnungen zu fehlender Konfiguration

**Mögliche Ursachen:**
- Erforderliche Umgebungsvariablen nicht gesetzt

**Lösungen:**
1. **Nach `.env.example` oder ähnlichen Dateien suchen.**
2. **Eine `.env` Datei erstellen und die erforderlichen Werte eintragen.**
3. **Terminal oder IDE neu laden, nachdem Sie Umgebungsvariablen gesetzt haben.**

---

## Notebooks ausführen

### 6. Notebook lässt sich nicht öffnen oder ausführen

**Hintergrund:** Jupyter-Notebooks müssen korrekt eingerichtet sein.

**Symptome:**
- Notebook lässt sich nicht starten
- Browser wird nicht automatisch geöffnet

**Mögliche Ursachen:**
- Jupyter nicht installiert
- Probleme mit der Browserkonfiguration

**Lösungen:**
1. **Jupyter installieren (siehe oben unter Installationsprobleme).**
2. **Notebooks manuell öffnen.**
   - URL aus dem Terminal kopieren (z. B. `http://localhost:8888/?token=...`) und in den Browser einfügen.

### 7. Kernel stürzt ab oder friert ein

**Hintergrund:** Notebook-Kernel können aufgrund von Ressourcenbeschränkungen oder Codefehlern abstürzen.

**Symptome:**
- Kernel wird wiederholt beendet oder neu gestartet
- Fehler wegen unzureichenden Arbeitsspeichers

**Mögliche Ursachen:**
- Große Datensätze
- Inkompatibler Code oder inkompatible Pakete

**Lösungen:**
1. **Kernel neu starten.**  
   Verwenden Sie in Jupyter die Schaltfläche „Kernel neu starten“.
2. **Speicherverbrauch überprüfen.**  
   Schließen Sie nicht verwendete Anwendungen.
3. **Notebooks auf Cloud-Plattformen ausführen.**  
   Verwenden Sie [Google Colab](https://colab.research.google.com/) oder [Notebooks in Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Leistungsprobleme

### 8. Notebooks laufen langsam

**Hintergrund:** Einige KI-Aufgaben benötigen viel Arbeitsspeicher und CPU-Leistung.

**Symptome:**
- Langsame Ausführung
- Laptop-Lüfter läuft laut

**Mögliche Ursachen:**
- Große Datensätze oder Modelle
- Begrenzte Systemressourcen

**Lösungen:**
1. **Eine Cloud-Plattform verwenden.**
   - Laden Sie das Notebook in Colab hoch oder führen Sie es in Azure Machine Learning-Notebooks aus.
2. **Datensatz verkleinern.**
   - Verwenden Sie zum Üben Beispieldaten.
3. **Unnötige Programme schließen.**
   - Geben Sie Arbeitsspeicher frei.

### 9. Ein TensorFlow-Notebook scheint bei einer Faltung festzustecken

**Hintergrund:** TensorFlow kann die Intel-Bibliothek oneDNN verwenden, um einige Vorgänge auf einer CPU zu beschleunigen. Sie ist standardmäßig aktiviert, und TensorFlow gibt beim Start eine Zeile aus, die mit `oneDNN custom operations are on` beginnt.

**Symptome:**
- Eine Zelle, die ein Faltungsnetzwerk auf der CPU ausführt, zum Beispiel die erste Vorhersage mit VGG16 im `AdversarialCat_TF` Notebook der Lektion zum Transferlernen, läuft viele Minuten lang, während ein oder zwei CPU-Kerne ausgelastet sind
- Dieselbe Zelle wird auf einem anderen Computer in wenigen Sekunden ausgeführt

**Mögliche Ursachen:**
- Auf dem einen Windows-Computer, auf dem wir dies gemessen haben, benötigte TensorFlow 2.22.0 für die erste VGG16-Vorhersage mit der Standardeinstellung 281 Sekunden und mit deaktiviertem oneDNN 0,5 Sekunden. Wir wissen nicht, welche Prozessoren und TensorFlow-Versionen betroffen sind. Betrachten Sie dies daher als mögliche Maßnahme, nicht als allgemeingültige Regel.
- Ein langsamer erster Import oder ein noch heruntergeladenes Modell. Das ist ein anderes Problem: Warten Sie zunächst, bis der Download abgeschlossen ist.

**Lösungen:**
1. **Notebook anhalten und Kernel neu starten.**
2. **oneDNN deaktivieren, bevor TensorFlow importiert wird.** Fügen Sie diese Zeilen in die erste Zelle ein, oberhalb des ersten `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Falls TensorFlow in diesem Kernel bereits importiert wurde, starten Sie zuerst den Kernel neu, da die Einstellung nur einmal eingelesen wird.
3. **Lassen Sie alles unverändert, wenn Ihre Notebooks mit normaler Geschwindigkeit laufen.** Durch die beiden Einstellungen werden die Berechnungen in einer anderen Reihenfolge ausgeführt, daher können die angezeigten Zahlen leicht abweichen.

---

## Probleme mit der Lehrbuch-Website

### 10. Kapitel wird nicht geladen

**Hintergrund:** Das Online-Lehrbuch zeigt Lektionen und Kapitel an.

**Symptome:**
- Ein Kapitel (z. B. Transformers/BERT) fehlt oder lässt sich nicht öffnen

**Bekanntes Problem:**  
- [Problem #303](https://github.com/microsoft/AI-For-Beginners/issues/303): „18 Transformers. BERT. kann auf der Lehrbuch-Website nicht geöffnet werden.“ Verursacht durch einen Dateinamenfehler (`READMEtransformers.md` anstelle von `README.md`).

**Lösungen:**
1. **Auf Fehler bei der Umbenennung von Dateien prüfen.**  
   Wenn Sie einen Beitrag leisten, stellen Sie sicher, dass die Kapiteldateien wie folgt benannt sind: `README.md`.
2. **Fehlende Dateien melden.**  
   Erstellen Sie ein GitHub-Issue mit dem Kapitelnamen und Angaben zum Fehler.

---

## Probleme beim Beitragen

### 11. PR wird nicht angenommen oder Builds schlagen fehl

**Hintergrund:** Beiträge müssen Tests bestehen und den Richtlinien entsprechen.

**Symptome:**
- Pull Request abgelehnt
- Fehler in der CI/CD-Pipeline

**Mögliche Ursachen:**
- Tests schlagen fehl
- Codierungsstandards werden nicht eingehalten

**Lösungen:**
1. **Richtlinien für Beiträge lesen.**
   - Befolgen Sie die [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Tests vor dem Push lokal ausführen.**
3. **Linting-Regeln oder Formatierungsanforderungen prüfen.**

---

## Häufig gestellte Fragen

### Wo finde ich Hilfe zu bestimmten Modulen?
- Jedes Modul hat normalerweise eine eigene README. Beginnen Sie dort mit Informationen zur Einrichtung und Verwendung.

### Wie melde ich einen Fehler oder beantrage eine Funktion?
- [Erstellen Sie ein GitHub-Issue](https://github.com/microsoft/AI-For-Beginners/issues/new) mit einer klaren Beschreibung und Schritten zur Reproduktion.

### Kann ich um Hilfe bitten, wenn mein Problem nicht aufgeführt ist?
- Ja! Suchen Sie zuerst nach bestehenden Issues. Wenn Sie Ihr Problem nicht finden, erstellen Sie ein neues Issue.

---

## Hilfe erhalten

- **Issues prüfen:** [GitHub-Issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **Fragen stellen:** Nutzen Sie GitHub Discussions oder erstellen Sie ein Issue.
- **Community:** Chat-Optionen finden Sie unter den Repository-Links/und die Forenoptionen.

---

_Zuletzt aktualisiert: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->