# Mountain Cari põgenema treenimine

Laboriülesanne [AI for Beginnersi õppekavast](https://github.com/microsoft/ai-for-beginners).

## Ülesanne

Sinu eesmärk on treenida RL-agent juhtima [Mountain Cari](https://gymnasium.farama.org/environments/classic_control/mountain_car/) Gymnasiumi keskkonnas.

<img alt="Mountain Car" src="../../../../../../translated_images/et/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Keskkond

Mountain Car koosneb oru põhja lõksu jäänud autost. Eesmärk on jõuda paremal asuva mäe tipus oleva lipuni. Tegevused on kiirendada vasakule, kiirendada paremale või mitte kiirendada. Vaatlused on asukoht ja kiirus. Iga samm annab preemiaks -1; episood lõpeb eesmärgi saavutamisel või katkestatakse ajapiirangu saabumisel.

## Alustamise märkmik

Alusta laborit, avades [MountainCar.ipynb](MountainCar.ipynb)

## Mida teha

Kohanda õppetunnis kasutatud CartPole'i kood Mountain Carile. Gymnasium pakub igale keskkonnale sama liidest, kuid sinu algoritm peab siiski sobima iga keskkonna vaatluste, tegevuste, preemiate ja lõpetamistingimustega. Mountain Caril on kaks vaatlust (asukoht ja kiirus) ning kolm tegevust, ja selle preemiad erinevad CartPole'i omadest.

Kui oled lõpetanud, testi oma treenitud poliitikat paljudes eraldi episoodides ja võrdle seda märkmikus oleva juhusliku lähtevariandiga. Pane kirja seemned ja seaded, et teised saaksid sinu katset korrata.

## Kokkuvõte

Gymnasium pakub igale keskkonnale sama liidest, seega on RL-algoritmi proovimine uues keskkonnas sageli lihtne. Pead siiski kontrollima, kas algoritm sobib keskkonna vaatluste, tegevuste ja preemiatega.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->