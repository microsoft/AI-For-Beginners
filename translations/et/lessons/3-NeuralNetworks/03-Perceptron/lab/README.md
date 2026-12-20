# Mitmeklassiline klassifitseerimine perceptroniga

Praktikaülesanne kursusest [Tehisintellekt algajatele õppekava](https://github.com/microsoft/ai-for-beginners).

## Ülesanne

Kasuta selles õppetunnis välja töötatud koodi MNIST-i käsitsi kirjutatud numbrite binaarseks klassifitseerimiseks ja loo mitmeklassiline klassifikaator, mis suudab ära tunda mis tahes numbri. Arvuta klassifitseerimise täpsus treening- ja testandmestikul ning väljasta segadusmaatriks.

## Vihjed

1. Loo iga numbri jaoks andmestik binaarse klassifikaatori jaoks („see number vs kõik teised numbrid”)
1. Treeni binaarseks klassifitseerimiseks 10 eri perceptronit (üks iga numbri jaoks)
1. Määra funktsioon, mis klassifitseerib sisendnumbri

> **Vihje**: Kui ühendame kõigi 10 perceptroni kaalud üheks maatriksiks, saame kõiki 10 perceptroni sisendnumbritele rakendada ühe maatrikskorrutisega. Kõige tõenäolisema numbri saab seejärel leida, rakendades lihtsalt `argmax` tehet väljundile.

## Märkmiku avamine

Alusta laborit, avades [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->