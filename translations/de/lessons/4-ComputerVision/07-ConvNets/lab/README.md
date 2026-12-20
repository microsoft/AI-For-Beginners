# Klassifizierung von Haustiergesichtern

Laboraufgabe aus dem [KI-für-Anfänger-Lehrplan](https://github.com/microsoft/ai-for-beginners).

## Aufgabe

Stell dir vor, du müsstest eine Anwendung für eine Tierpension entwickeln, um alle Haustiere zu katalogisieren. Eine großartige Funktion einer solchen Anwendung wäre die automatische Erkennung der Rasse anhand eines Fotos. Das lässt sich mithilfe neuronaler Netze zuverlässig umsetzen.

Du musst ein faltendes neuronales Netzwerk trainieren, um verschiedene Rassen von Katzen und Hunden anhand des **Pet Faces** Datensatzes.

## Der Datensatz

Wir verwenden den [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), der Bilder von 37 verschiedenen Hunde- und Katzenrassen enthält.

![Datensatz, mit dem wir arbeiten werden](../../../../../../translated_images/de/data.50b2a9d5484bdbf0.webp)

Verwende zum Herunterladen des Datensatzes dieses Code-Snippet:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Hinweis:** Die Bilder des Oxford-IIIT Pet Dataset sind nach Dateinamen organisiert (z. B., `Abyssinian_1.jpg`, `Bengal_2.jpg`). Das Notebook enthält Code, mit dem diese Bilder zur einfacheren Klassifizierung in rassespezifische Unterverzeichnisse einsortiert werden.

## Notebook starten

Starte das Labor, indem du [PetFaces.ipynb](PetFaces.ipynb)

## Fazit

Du hast ein relativ komplexes Problem der Bildklassifizierung von Grund auf gelöst! Es gab ziemlich viele Klassen, und trotzdem konntest du eine angemessene Genauigkeit erzielen! Außerdem ist es sinnvoll, die Top-k-Genauigkeit zu messen, da einige Klassen leicht verwechselt werden können, wenn sie sich selbst für Menschen nicht eindeutig unterscheiden lassen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->