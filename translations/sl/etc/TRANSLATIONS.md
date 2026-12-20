# Prevodi

Vse prevode gradiva AI for Beginners samodejno ustvari [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) na podlagi angleškega izvirnika. Ljudje v tem repozitoriju lekcij ne prevajajo ročno.

## Ne spreminjajte ročno

Na teh mestih ne ustvarjajte, urejajte, preimenujte, premikajte ali brišite datotek:

- `translations/` in `translated_images/` v korenu repozitorija.
- Vsaka druga mapa z imenom `translations`, vključno z `etc/quiz-app/src/assets/translations/`. Ta mapa vsebuje tudi ustvarjene podatke za kvize v angleščini.
- Vsaka datoteka, katere ime vsebuje jezikovno kodo, na primer `README.ja.md`.

Prevajalnik te datoteke znova ustvari iz angleškega izvirnika, zato se ročno urejanje prepiše, jeziki pa se začnejo razlikovati. Zahteva za združitev, ki jih spreminja, bo zaprta s povezavo do te strani.

## Kaj storiti namesto tega

| Kaj ste našli | Kaj storiti |
|---|---|
| Napaka v angleški lekciji, zvezku, nalogi ali vprašanju v kvizu | Popravite angleški izvirnik v zahtevi za združitev tukaj. Prevodi se posodobijo samodejno. Oglejte si [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Napačno ali nenaravno besedilo, napačno oblikovanje ali neprevedeno besedilo v enem jeziku | Odprite prijavo v [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) in uporabite obrazec **Povratne informacije o prevodu** . |
| Zahteva za nov jezik | Odprite prijavo v Azure/co-op-translator in uporabite obrazec **Zahteva za podporo jeziku** . Jeziki, [ki so podprti](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) so navedeni tam. |
| Kviz v aplikaciji za kvize je videti napačen ali zastarel | Uredite angleški izvirnik `etc/quiz-src/questions-en.txt` in to navedite v zahtevi za združitev, da lahko vzdrževalec znova ustvari podatke za kvize. |

## Prenesite gradivo brez prevodov

Prevodi zajemajo večino datotek v tem repozitoriju. Če ga želite klonirati brez njih, uporabite sparse checkout v razdelku »Podpora za več jezikov« v datoteki [README](../README.md).

Hvala, ker pomagate vsem, ki se učijo, v vseh jezikih.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->