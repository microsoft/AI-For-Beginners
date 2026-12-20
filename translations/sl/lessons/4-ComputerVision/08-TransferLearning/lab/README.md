# Klasifikacija hišnih ljubljenčkov Oxford z uporabo prenosa učenja

Laboratorijska naloga iz učnega načrta [AI za začetnike](https://github.com/microsoft/ai-for-beginners).

## Naloga

Predstavljajte si, da morate razviti aplikacijo za vrtec za hišne ljubljenčke, ki bi katalogizirala vse živali. Ena od odličnih funkcij takšne aplikacije bi bila samodejno prepoznavanje pasme na fotografiji. V tej nalogi bomo uporabili prenos učenja za klasifikacijo fotografij hišnih ljubljenčkov iz [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) nabora podatkov hišnih ljubljenčkov.

## Nabor podatkov

Uporabili bomo izvirni [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) nabor podatkov hišnih ljubljenčkov, ki vsebuje 37 različnih pasem psov in mačk.

Za prenos nabora podatkov uporabite ta izsek kode:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Zagon zvezka

Laboratorijsko nalogo začnite tako, da odprete [OxfordPets.ipynb](OxfordPets.ipynb)

## Ključna ugotovitev

Prenos učenja in vnaprej naučena omrežja nam omogočajo, da razmeroma preprosto rešujemo probleme klasifikacije slik iz resničnega sveta. Vendar pa se vnaprej naučena omrežja dobro obnesejo pri slikah podobne vrste in če začnemo razvrščati zelo drugačne slike ((npr. medicinske slike)), bomo verjetno dosegli precej slabše rezultate.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->