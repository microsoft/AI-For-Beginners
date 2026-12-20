# Učenje modela Skip-Gram

Laboratorijska naloga iz [Učnega načrta Umetna inteligenca za začetnike](https://github.com/microsoft/ai-for-beginners).

## Naloga

V tej laboratorijski nalogi boste izzvani, da z uporabo tehnike Skip-Gram naučite model Word2Vec. Naučite nevronsko mrežo z vektorskimi predstavitvami napovedovati sosednje besede v oknu Skip-Gram širine $N$-žetonov. Uporabite lahko [kodo iz te lekcije](../CBoW-TF.ipynb), in jo nekoliko prilagodite.

## Podatkovni nabor

Uporabite lahko katero koli knjigo. Veliko brezplačnih besedil najdete na [Project Gutenberg](https://www.gutenberg.org/), na primer, tukaj je neposredna povezava do [Alicinih dogodivščin v čudežni deželi](https://www.gutenberg.org/files/11/11-0.txt)) Lewisa Carrolla. Lahko pa uporabite Shakespearove igre, ki jih lahko pridobite z naslednjo kodo:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Raziščite!

Če imate čas in želite temo bolje spoznati, poskusite raziskati nekaj stvari:

* Kako velikost vektorske predstavitve vpliva na rezultate?
* Kako različni slogi besedila vplivajo na rezultat?
* Izberite več zelo različnih vrst besed in njihove sopomenke, pridobite njihove vektorske predstavitve, uporabite PCA za zmanjšanje dimenzij na 2 in jih prikažite v 2D-prostoru. Ali opazite kakšne vzorce?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->