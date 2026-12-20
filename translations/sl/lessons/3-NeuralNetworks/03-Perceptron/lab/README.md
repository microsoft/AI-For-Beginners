# Večrazredno razvrščanje s perceptronom

Laboratorijska naloga iz [učnega načrta Umetna inteligenca za začetnike](https://github.com/microsoft/ai-for-beginners).

## Naloga

Uporabite kodo, ki smo jo razvili v tej lekciji za binarno razvrščanje ročno napisanih števk iz nabora MNIST, in ustvarite večrazredni klasifikator, ki bo prepoznal katero koli števko. Izračunajte natančnost klasifikacije na učnem in testnem naboru ter izpišite matriko zamenjav.

## Namigi

1. Za vsako števko ustvarite nabor podatkov za binarni klasifikator »ta števka proti vsem drugim števkam«
1. Naučite 10 različnih perceptronov za binarno razvrščanje (po enega za vsako števko)
1. Določite funkcijo, ki bo razvrstila vhodno števko

> **Namig**: Če uteži vseh 10 perceptronov združimo v eno matriko, bi morali biti sposobni vseh 10 perceptronov uporabiti za vhodne števke z enim matričnim množenjem. Najverjetnejšo števko lahko nato poiščemo preprosto z uporabo `argmax` operacije na izhodu.

## Začetek zvezka

Laboratorijsko nalogo začnite tako, da odprete [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->