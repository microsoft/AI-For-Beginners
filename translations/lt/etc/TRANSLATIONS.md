# Vertimai

Visus „AI for Beginners“ vertimus automatiškai atlieka [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) iš anglų kalbos šaltinio. Šios saugyklos pamokų žmonės neverčia rankiniu būdu.

## Prašome nedaryti rankinių pakeitimų

Nekurkite, neredaguokite, nepervadinkite, neperkelkite ir netrinkite failų šiose vietose:

- `translations/` ir `translated_images/` saugyklos šakniniame aplanke.
- Bet kuris kitas aplankas pavadinimu `translations`, įskaitant `etc/quiz-app/src/assets/translations/`. Šiame aplanke taip pat saugomi sugeneruoti anglų kalbos viktorinų duomenys.
- Bet kuris failas, kurio pavadinime yra kalbos kodas, pavyzdžiui, `README.ja.md`.

Vertėjas šiuos failus iš naujo sugeneruoja iš anglų kalbos šaltinio, todėl rankinis pakeitimas bus perrašytas, o kalbų versijos ims skirtis. Pakeitimus atliekantis „pull request“ uždaromas pateikiant nuorodą į šį puslapį.

## Ką daryti vietoj to

| Radote | Ką daryti |
|---|---|
| Klaida anglų kalbos pamokoje, užrašinėje, užduotyje ar viktorinos klausime | Pataisykite anglų kalbos šaltinį čia pateikdami „pull request“. Vertimai bus atnaujinti automatiškai. Žr. [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Netinkama ar nenatūrali formuluotė, sugadintas formatavimas arba neišverstas tekstas viena kalba | Sukurkite problemą [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) ir naudokite formą **Vertimo atsiliepimai** . |
| Prašymas įtraukti naują kalbą | Sukurkite problemą „Azure“/„co-op-translator“ ir naudokite formą **Kalbos palaikymo užklausa** . Forma [palaikomos kalbos](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) išvardytos ten. |
| Viktorinų programėlėje viktorina atrodo neteisinga arba pasenusi | Redaguokite anglų kalbos šaltinį `etc/quiz-src/questions-en.txt` ir paminėkite tai „pull request“ aprašyme, kad prižiūrėtojas galėtų iš naujo sugeneruoti viktorinų duomenis. |

## Atsisiųskite kursą be vertimų

Vertimai sudaro didžiąją dalį šios saugyklos failų. Jei norite ją klonuoti be jų, naudokite dalinį išsiregistravimą, aprašytą skyriaus „Palaikymas keliomis kalbomis“ dalyje [README](../README.md).

Dėkojame, kad padedate visiems besimokantiesiems visomis kalbomis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->