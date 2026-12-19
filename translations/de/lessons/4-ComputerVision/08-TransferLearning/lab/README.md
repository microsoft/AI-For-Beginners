# Klassifizierung von Oxford Pets mithilfe von Transfer Learning

Laboraufgabe aus dem [Lehrplan „KI für Anfänger“](https://github.com/microsoft/ai-for-beginners).

## Aufgabe

Stellen Sie sich vor, Sie müssten eine Anwendung für eine Tierpension entwickeln, um alle Haustiere zu katalogisieren. Eine der großartigen Funktionen einer solchen Anwendung wäre, die Rasse automatisch anhand eines Fotos zu erkennen. In dieser Aufgabe verwenden wir Transfer Learning, um Bilder echter Haustiere aus dem [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) Pets-Datensatz zu klassifizieren.

## Der Datensatz

Wir verwenden den ursprünglichen [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) Pets-Datensatz, der 37 verschiedene Hunde- und Katzenrassen enthält.

Verwenden Sie zum Herunterladen des Datensatzes diesen Codeausschnitt:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Notebook starten

Beginnen Sie das Labor, indem Sie [OxfordPets.ipynb](OxfordPets.ipynb)

## Fazit

Transfer Learning und vortrainierte Netzwerke ermöglichen es uns, reale Bildklassifizierungsprobleme relativ einfach zu lösen. Vortrainierte Netzwerke funktionieren jedoch gut bei Bildern ähnlicher Art, und wenn wir anfangen, sehr unterschiedliche Bilder ((z. B. medizinische Bilder)), zu klassifizieren, müssen wir wahrscheinlich mit deutlich schlechteren Ergebnissen rechnen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->