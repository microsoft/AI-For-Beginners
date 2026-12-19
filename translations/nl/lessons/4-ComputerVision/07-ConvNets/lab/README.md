# Classificatie van dierengezichten

Practicumopdracht uit het [AI for Beginners-curriculum](https://github.com/microsoft/ai-for-beginners).

## Opdracht

Stel dat je een applicatie voor een dierenpension moet ontwikkelen om alle huisdieren te catalogiseren. Een van de handige functies van zo'n applicatie is dat het ras automatisch op basis van een foto wordt herkend. Dit kan goed worden gedaan met neurale netwerken.

Je moet een convolutioneel neuraal netwerk trainen om verschillende rassen katten en honden te classificeren met behulp van **Pet Faces** dataset.

## De dataset

We gebruiken de [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), die afbeeldingen bevat van 37 verschillende honden- en kattenrassen.

![De dataset waarmee we aan de slag gaan](../../../../../../translated_images/nl/data.50b2a9d5484bdbf0.webp)

Gebruik het volgende codefragment om de dataset te downloaden:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Opmerking:** De afbeeldingen in de Oxford-IIIT Pet Dataset zijn ingedeeld op bestandsnaam (bijvoorbeeld `Abyssinian_1.jpg`, `Bengal_2.jpg`). Het notebook bevat code om deze afbeeldingen in rasspecifieke submappen te ordenen, zodat ze gemakkelijker kunnen worden geclassificeerd.

## Notebook starten

Start het practicum door te openen [PetFaces.ipynb](PetFaces.ipynb)

## Conclusie

Je hebt een relatief complex probleem van beeldclassificatie helemaal vanaf nul opgelost! Er waren behoorlijk veel klassen en toch heb je een redelijke nauwkeurigheid weten te behalen! Het is ook zinvol om de top-k-nauwkeurigheid te meten, omdat sommige klassen die zelfs voor mensen niet duidelijk van elkaar te onderscheiden zijn gemakkelijk met elkaar verward kunnen worden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->