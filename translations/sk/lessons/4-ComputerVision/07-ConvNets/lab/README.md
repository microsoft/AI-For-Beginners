# Klasifikácia domácich zvierat z fotografií

Laboratórne zadanie z [učebných osnov AI pre začiatočníkov](https://github.com/microsoft/ai-for-beginners).

## Úloha

Predstavte si, že potrebujete vytvoriť aplikáciu pre zariadenie na starostlivosť o domáce zvieratá, ktorá bude evidovať všetky zvieratá. Jednou zo skvelých funkcií takejto aplikácie by bolo automatické určenie plemena z fotografie. Dá sa to úspešne dosiahnuť pomocou neurónových sietí.

Musíte natrénovať konvolučnú neurónovú sieť na klasifikáciu rôznych plemien mačiek a psov pomocou **Pet Faces** datasetu.

## Súbor údajov

Použijeme [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), ktorý obsahuje obrázky 37 rôznych plemien psov a mačiek.

![Súbor údajov, s ktorým budeme pracovať](../../../../../../translated_images/sk/data.50b2a9d5484bdbf0.webp)

Na stiahnutie súboru údajov použite tento úryvok kódu:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Poznámka:** Obrázky v súbore údajov Oxford-IIIT Pet Dataset sú usporiadané podľa názvu súboru (napr. `Abyssinian_1.jpg`, `Bengal_2.jpg`). Notebook obsahuje kód na usporiadanie týchto obrázkov do podadresárov podľa plemena, čo uľahčuje klasifikáciu.

## Spustenie notebooku

Laboratórnu úlohu začnite otvorením [PetFaces.ipynb](PetFaces.ipynb)

## Zhrnutie

Vyriešili ste pomerne zložitý problém klasifikácie obrázkov úplne od začiatku! Tried bolo pomerne veľa a napriek tomu ste dokázali dosiahnuť slušnú presnosť! Má tiež zmysel merať presnosť top-k, pretože niektoré triedy, ktoré sa ani ľuďom nedajú ľahko odlíšiť, možno ľahko zameniť.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->