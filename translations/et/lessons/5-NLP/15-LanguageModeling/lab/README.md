# Skip-Gram-mudeli treenimine

Laboriülesanne kursuselt [AI for Beginnersi õppekava](https://github.com/microsoft/ai-for-beginners).

## Ülesanne

Selles laboris on sinu ülesanne treenida Skip-Gram-tehnikat kasutav Word2Veci mudel. Treeni manustusvektoritega võrk naabersõnu ennustama $N$-tokeni laiuses Skip-Gram-aknas. Võid kasutada [selle õppetunni koodi](../CBoW-TF.ipynb), ja seda veidi kohandada.

## Andmestik

Võid kasutada ükskõik millist raamatut. Palju tasuta tekste leiad aadressilt [Project Gutenberg](https://www.gutenberg.org/), näiteks siin on otselink teosele [Alice'i seiklused Imedemaal](https://www.gutenberg.org/files/11/11-0.txt)) autorilt Lewis Carroll. Võid kasutada ka Shakespeare'i näidendeid, mille saad kätte järgmise koodiga:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Uuri!

Kui sul on aega ja soovid teemasse süvitsi minna, proovi uurida mõnda asja:

* Kuidas mõjutab manustusvektorite mõõtmete arv tulemusi?
* Kuidas mõjutavad tulemusi erinevad tekstistiilid?
* Vali mitu väga erinevat tüüpi sõna ja nende sünonüümid, leia nende vektoriesitused, rakenda PCA-d mõõtmete vähendamiseks kaheni ning joonista need 2D-ruumis. Kas märkad mustreid?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->