# Razvrščanje obrazov hišnih ljubljenčkov

Laboratorijska naloga iz učnega načrta [AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Naloga

Predstavljajte si, da morate razviti aplikacijo za zavetišče za hišne ljubljenčke, ki bi katalogizirala vse živali. Ena od odličnih funkcij takšne aplikacije bi bila samodejno prepoznavanje pasme na fotografiji. To je mogoče uspešno doseči z uporabo nevronskih mrež.

Za razvrščanje različnih pasem mačk in psov morate naučiti konvolucijsko nevronsko mrežo z uporabo nabora podatkov **Pet Faces** .

## Nabor podatkov

Uporabili bomo [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), ki vsebuje slike 37 različnih pasem psov in mačk.

![Nabor podatkov, s katerim bomo delali](../../../../../../translated_images/sl/data.50b2a9d5484bdbf0.webp)

Za prenos nabora podatkov uporabite ta delček kode:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Opomba:** Slike v naboru podatkov Oxford-IIIT Pet Dataset so organizirane po imenih datotek (npr. `Abyssinian_1.jpg`, `Bengal_2.jpg`). Beležnica vsebuje kodo za razvrščanje teh slik v podimenike glede na pasmo, kar olajša razvrščanje.

## Zagon beležnice

Laboratorijsko nalogo začnite tako, da odprete [PetFaces.ipynb](PetFaces.ipynb)

## Povzetek

Od začetka ste rešili razmeroma zapleten problem razvrščanja slik! Razredov je bilo precej, a vam je kljub temu uspelo doseči zadovoljivo natančnost! Smiselno je meriti tudi natančnost top-k, saj je nekatere razrede, ki se ne razlikujejo jasno niti človeškemu očesu, lahko zamenjati.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->