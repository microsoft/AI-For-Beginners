# Klasifikace domácích mazlíčků z Oxfordu pomocí transfer learningu

Laboratorní úloha z kurikula [AI pro začátečníky](https://github.com/microsoft/ai-for-beginners).

## Úkol

Představte si, že potřebujete vytvořit aplikaci pro zvířecí útulek, která bude katalogizovat všechna zvířata. Jednou ze skvělých funkcí takové aplikace by bylo automatické rozpoznávání plemene z fotografie. V tomto úkolu pomocí transfer learningu klasifikujeme skutečné fotografie domácích mazlíčků z [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) datasetu domácích mazlíčků.

## Dataset

Použijeme původní dataset [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) domácích mazlíčků, který obsahuje 37 různých plemen psů a koček.

Dataset stáhnete pomocí tohoto úryvku kódu:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Začínáme s notebookem

Laboratorní úlohu začněte otevřením [OxfordPets.ipynb](OxfordPets.ipynb)

## Shrnutí

Transfer learning a předtrénované sítě nám umožňují poměrně snadno řešit skutečné problémy klasifikace obrázků. Předtrénované sítě však dobře fungují u obrázků podobného typu, a pokud začneme klasifikovat velmi odlišné obrázky (např. lékařské snímky), pravděpodobně dosáhneme mnohem horších výsledků.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->