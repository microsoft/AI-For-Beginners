# Predstavljanje besedila kot tenzorjev

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Klasifikacija besedila

V prvem delu tega razdelka se bomo osredotočili na **klasifikacijo besedila** nalogo. Uporabili bomo [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) nabor podatkov, ki vsebuje novice, kot je naslednja:

* Kategorija: Znanost/tehnologija
* Naslov: Podjetje iz Kentuckyja prejelo nepovratna sredstva za raziskave peptidov (AP)
* Besedilo: AP – Podjetje, ki ga je ustanovil raziskovalec kemije na Univerzi v Louisvilleu, je prejelo nepovratna sredstva za razvoj ...

Naš cilj bo na podlagi besedila razvrstiti novico v eno od kategorij.

## Predstavljanje besedila

Če želimo reševati naloge obdelave naravnega jezika (NLP) z nevronskimi mrežami, potrebujemo način za predstavitev besedila kot tenzorjev. Računalniki že predstavljajo besedilne znake kot števila, ki se preslikajo v pisave na zaslonu, z uporabo kodiranj, kot sta ASCII ali UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/sl/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Vir slike](https://www.seobility.net/en/wiki/ASCII)

Kot ljudje razumemo, kaj predstavlja vsaka črka **predstavlja**, in kako se vsi znaki združijo v besede stavka. Vendar računalniki sami po sebi tega ne razumejo, zato se mora nevronska mreža pomena naučiti med učenjem.

Zato lahko pri predstavljanju besedila uporabimo različne pristope:

* **Predstavitev na ravni znakov**, pri kateri besedilo predstavimo tako, da vsak znak obravnavamo kot število. Če imamo *C* različnih znakov v besedilnem korpusu, bi bila beseda *Hello* predstavljena s tenzorjem velikosti 5 ×*C* . Vsaka črka bi ustrezala stolpcu tenzorja pri kodiranju one-hot.
* **Besedna predstavitev**, pri kateri ustvarimo **besedišče** vseh besed v besedilu, nato pa besede predstavimo s kodiranjem one-hot. Ta pristop je nekako boljši, ker posamezne črke same po sebi nimajo velikega pomena, zato z uporabo abstraktnejših semantičnih pojmov – besed – poenostavimo nalogo za nevronsko mrežo. Vendar se moramo zaradi velikega obsega slovarja spopasti z visokodimenzionalnimi redkimi tenzorji.

Ne glede na predstavitev moramo besedilo najprej pretvoriti v zaporedje **žetonov**, , pri čemer je lahko en žeton znak, beseda ali včasih celo del besede. Nato žeton pretvorimo v število, običajno z uporabo **besedišča**, in to število lahko z uporabo kodiranja one-hot podamo nevronski mreži.

## N-grami

V naravnem jeziku je natančen pomen besed mogoče določiti le v kontekstu. Na primer, pomeni izrazov *nevronska mreža* in *ribiška mreža* so povsem različni. Eden od načinov, kako to upoštevati, je zgraditi model na parih besed in jih obravnavati kot ločene žetone besedišča. Tako bo stavek *Rad bi šel na ribolov* predstavljen z naslednjim zaporedjem žetonov: *Rad bi*, *bi šel*, *šel na*, *na ribolov*. Težava tega pristopa je, da se velikost slovarja znatno poveča, kombinacije, kot sta *šel na ribolov* in *grem po nakupih* pa predstavljajo različni žetoni, ki si ne delijo nobene semantične podobnosti, čeprav vsebujejo isti glagol.  

V nekaterih primerih lahko uporabimo tudi trigramе – kombinacije treh besed. Zato se ta pristop pogosto imenuje **n-grami**. Smiselno je uporabljati tudi n-grame pri predstavitvi na ravni znakov; v tem primeru n-grami približno ustrezajo različnim zlogom.

## Vreča besed in TF/IDF

Pri reševanju nalog, kot je klasifikacija besedila, moramo znati besedilo predstaviti z vektorjem stalne velikosti, ki ga bomo uporabili kot vhod v končni gosti klasifikator. Eden najpreprostejših načinov je združiti vse posamezne predstavitve besed, na primer tako, da jih seštejemo. Če seštejemo kodiranja one-hot vseh besed, dobimo vektor pogostosti, ki prikazuje, kolikokrat se posamezna beseda pojavi v besedilu. Takšna predstavitev besedila se imenuje **vreča besed** (BoW).

<img src="../../../../../translated_images/sl/bow.3811869cff59368d.webp" width="90%"/>

> Slika avtorja

Vreča besed (BoW) v bistvu predstavlja, katere besede se pojavijo v besedilu in v kakšnih količinah, kar je lahko dober pokazatelj vsebine besedila. Na primer, politični članek bo verjetno vseboval besede, kot sta *predsednik* in *država*, medtem ko bo znanstvena publikacija vsebovala na primer *trkalnik*, *odkrit*, itd. Zato so pogostosti besed pogosto dober pokazatelj vsebine besedila.

Težava pri BoW je, da se nekatere pogoste besede, kot so *in*, *je*, itd., pojavljajo v večini besedil in imajo največjo pogostost, s čimer zakrijejo besede, ki so zares pomembne. Pomen teh besed lahko zmanjšamo tako, da upoštevamo pogostost pojavljanja besed v celotni zbirki dokumentov. To je glavna zamisel pristopa TF/IDF, ki je podrobneje obravnavan v zvezkih, priloženih tej lekciji.

Vendar nobeden od teh pristopov ne more v celoti upoštevati **semantike** besedila. Za to potrebujemo zmogljivejše modele nevronskih mrež, o katerih bomo govorili pozneje v tem razdelku.

## ✍️ Vaje: predstavitev besedila

Nadaljujte učenje v naslednjih zvezkih:

* [Predstavitev besedila s PyTorch](TextRepresentationPyTorch.ipynb)
* [Predstavitev besedila s TensorFlow](TextRepresentationTF.ipynb)

## Zaključek

Do zdaj smo preučili tehnike, ki lahko različnim besedam dodelijo uteži glede na pogostost. Vendar pa ne znajo predstaviti pomena ali vrstnega reda. Kot je leta 1935 dejal sloviti jezikoslovec J. R. Firth: »Celoten pomen besede je vedno odvisen od konteksta in nobene študije pomena zunaj konteksta ni mogoče jemati resno.« Pozneje v tečaju se bomo naučili, kako z jezikovnim modeliranjem zajeti kontekstualne informacije iz besedila.

## 🚀 Izziv

Preizkusite še nekaj vaj z uporabo vreče besed in različnih podatkovnih modelov. Navdih vam lahko da to [tekmovanje na Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Ponovitev in samostojno učenje

Vadite svoje spretnosti z vektorskimi vložitvami besedila in tehnikami vreče besed na [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Naloga: učni zvezki](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->