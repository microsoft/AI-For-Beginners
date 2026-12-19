# Klasifikácia Oxford Pets pomocou prenosového učenia

Laboratórna úloha z kurikula [AI pre začiatočníkov](https://github.com/microsoft/ai-for-beginners).

## Úloha

Predstavte si, že potrebujete vyvinúť aplikáciu pre škôlku pre domáce zvieratá, ktorá bude katalogizovať všetky zvieratá. Jednou zo skvelých funkcií takejto aplikácie by bolo automatické rozpoznanie plemena z fotografie. V tejto úlohe použijeme prenosové učenie na klasifikáciu obrázkov skutočných domácich zvierat z [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) datasetu domácich zvierat.

## Dataset

Použijeme pôvodný [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) dataset domácich zvierat, ktorý obsahuje 37 rôznych plemien psov a mačiek.

Na stiahnutie datasetu použite tento úryvok kódu:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Úvodný notebook

Laboratórnu úlohu začnite otvorením [OxfordPets.ipynb](OxfordPets.ipynb)

## Zhrnutie

Prenosové učenie a predtrénované siete nám umožňujú pomerne jednoducho riešiť problémy klasifikácie obrázkov z reálneho sveta. Predtrénované siete však dobre fungujú pri obrázkoch podobného typu, a ak začneme klasifikovať veľmi odlišné obrázky (napr. lekárske snímky), pravdepodobne dosiahneme oveľa horšie výsledky.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->