# Zaznavanje gibov z uporabo optičnega toka

Laboratorijska naloga iz [učnega načrta AI for Beginners](https://aka.ms/ai-beginners).

## Naloga

Oglejte si [ta videoposnetek](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4), v katerem se dlan osebe premika levo/desno/navzgor/navzdol na mirnem ozadju.

<img src="../../../../../../translated_images/sl/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

**Vaš cilj** bi bil, da bi z optičnim tokom določili, kateri deli videoposnetka vsebujejo gibe navzgor/navzdol/v levo/v desno.

**Dodatni cilj** bi bil dejansko slediti gibanju dlani/in prsta na podlagi odtenka kože, kot je opisano [v tej objavi na blogu](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) ali [tukaj](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## Začetni zvezek

Laboratorijsko vajo začnite tako, da odprete [MovementDetection.ipynb](MovementDetection.ipynb)

## Ključna ugotovitev

Včasih lahko razmeroma zapletene naloge, kot sta zaznavanje gibanja ali zaznavanje konice prsta, rešimo zgolj z računalniškim vidom. Zato je zelo koristno vedeti, kaj omogočajo knjižnice, kot je OpenCV.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->