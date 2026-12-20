# Klasifikace tváří domácích mazlíčků

Laboratorní úloha z [kurikula AI pro začátečníky](https://github.com/microsoft/ai-for-beginners).

## Úkol

Představte si, že potřebujete vytvořit aplikaci pro útulek, která bude evidovat všechna zvířata. Jednou z užitečných funkcí takové aplikace by bylo automatické rozpoznávání plemene z fotografie. To lze úspěšně provést pomocí neuronových sítí.

Klasifikujte různá plemena koček a psů pomocí konvoluční neuronové sítě, kterou natrénujete na datové sadě **Pet Faces** datové sadě.

## Datová sada

Použijeme [datovou sadu Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), která obsahuje obrázky 37 různých plemen psů a koček.

![Datová sada, se kterou budeme pracovat](../../../../../../translated_images/cs/data.50b2a9d5484bdbf0.webp)

Datovou sadu stáhnete pomocí tohoto úryvku kódu:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Poznámka:** Obrázky v datové sadě Oxford-IIIT Pet Dataset jsou uspořádány podle názvu souboru (např. `Abyssinian_1.jpg`, `Bengal_2.jpg`). Notebook obsahuje kód, který tyto obrázky uspořádá do podadresářů podle plemen, což usnadňuje klasifikaci.

## Spuštění notebooku

Laboratorní úlohu zahájíte otevřením [PetFaces.ipynb](PetFaces.ipynb)

## Shrnutí

Vyřešili jste poměrně složitý problém klasifikace obrázků od začátku! Tříd bylo poměrně hodně, a přesto se vám podařilo dosáhnout rozumné přesnosti! Dává smysl měřit také přesnost top-k, protože některé třídy lze snadno zaměnit, i když se od sebe na první pohled příliš neliší ani lidem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->