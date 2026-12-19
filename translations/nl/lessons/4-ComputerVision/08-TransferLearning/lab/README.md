# Classificatie van Oxford Pets met behulp van transfer learning

Praktijkopdracht van [AI for Beginners-curriculum](https://github.com/microsoft/ai-for-beginners).

## Opdracht

Stel dat je een applicatie voor een dierenopvang wilt ontwikkelen om alle huisdieren te catalogiseren. Een van de geweldige functies van zo'n applicatie zou zijn dat het ras automatisch op basis van een foto wordt herkend. In deze opdracht gebruiken we transfer learning om afbeeldingen van echte huisdieren te classificeren uit de [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets-dataset.

## De dataset

We gebruiken de oorspronkelijke [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets-dataset, die 37 verschillende rassen van honden en katten bevat.

Gebruik dit codefragment om de dataset te downloaden:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Notebook starten

Begin het practicum door het volgende te openen: [OxfordPets.ipynb](OxfordPets.ipynb)

## Conclusie

Transfer learning en vooraf getrainde netwerken stellen ons in staat om relatief eenvoudig problemen met beeldclassificatie uit de echte wereld op te lossen. Vooraf getrainde netwerken werken echter goed op afbeeldingen van vergelijkbare soorten, en als we heel verschillende afbeeldingen gaan classificeren (bijv. medische afbeeldingen), zullen we waarschijnlijk veel slechtere resultaten behalen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->