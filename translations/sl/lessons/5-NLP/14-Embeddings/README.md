# Vektorske vdelave

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Pri učenju klasifikatorjev na podlagi BoW ali TF/IDF smo uporabljali visokodimenzionalne vektorje vreče besed dolžine `vocab_size`, pri čemer smo izrecno pretvarjali vektorje nizkodimenzionalne pozicijske predstavitve v redke enovročične predstavitve. Ta enovročična predstavitev pa ni pomnilniško učinkovita. Poleg tega je vsaka beseda obravnavana neodvisno od drugih, tj. enovročično kodirani vektorji ne izražajo semantične podobnosti med besedami.

Zamisel **vektorske vdelave** je, da besede predstavimo z gostimi vektorji nižje dimenzionalnosti, ki na nek način odražajo semantični pomen besede. Pozneje bomo razpravljali o tem, kako izdelati smiselne vektorske vdelave besed, za zdaj pa si jih predstavljajmo kot način za zmanjšanje dimenzionalnosti vektorja besede.

Vdelavna plast bi torej kot vhod sprejela besedo in ustvarila izhodni vektor določene `embedding_size`. V nekem smislu je zelo podobna plasti `Linear` , le da bo namesto enovročično kodiranega vektorja kot vhod lahko sprejela številko besede, kar nam omogoča, da se izognemo ustvarjanju velikih enovročično kodiranih vektorjev.

Z uporabo vdelavne plasti kot prve plasti v klasifikacijskem omrežju lahko preidemo z vreče besed na model **zbirke vdelav** , v katerem vsako besedo v besedilu najprej pretvorimo v ustrezno vdelavo, nato pa izračunamo neko agregatno funkcijo nad vsemi temi vdelavami, na primer `sum`, `average` ali `max`.  

![Slika prikazuje klasifikator z vdelavami za pet besed v zaporedju.](../../../../../translated_images/sl/embedding-classifier-example.b77f021a7ee67eee.webp)

> Slika avtorja

## ✍️ Vaje: vektorske vdelave

Nadaljujte učenje v naslednjih zvezkih:
* [Vektorske vdelave s PyTorch](EmbeddingsPyTorch.ipynb)
* [Vektorske vdelave s TensorFlow](EmbeddingsTF.ipynb)

## Semantične vdelave: Word2Vec

Vdelavna plast se je naučila preslikati besede v vektorsko predstavitev, vendar ta predstavitev ni nujno imela posebnega semantičnega pomena. Koristno bi bilo naučiti se takšne vektorske predstavitve, da bi si podobne besede ali sopomenke ustrezale z bližnjimi vektorji glede na neko vektorsko razdaljo (npr. evklidsko razdaljo).

Da bi to dosegli, moramo vdelavni model vnaprej naučiti na veliki zbirki besedil na poseben način. Eden od načinov učenja semantičnih vdelav se imenuje [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Temelji na dveh glavnih arhitekturah, ki se uporabljata za tvorjenje porazdeljene predstavitve besed:

 - **Zvezna vreča besed** (CBoW) — pri tej arhitekturi model učimo napovedovati besedo na podlagi okoliškega konteksta. Za dani n-gram $(W_{-2},W_{-1},W_0,W_1,W_2)$je cilj modela napovedati $W_0$ iz $(W_{-2},W_{-1},W_1,W_2)$.
 - **Preskočni n-gram** obrne nalogo CBoW: za napovedovanje besed v okoliškem kontekstu uporabi trenutno besedo.

CBoW je hitrejši, skip-gram pa počasnejši, vendar bolje predstavlja redke besede.

![Slika prikazuje algoritma CBoW in Skip-Gram za pretvorbo besed v vektorje.](../../../../../translated_images/sl/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Slika iz [tega članka](https://arxiv.org/pdf/1301.3781.pdf)

Vnaprej naučene vdelave Word2Vec (in druge podobne modele, kot je GloVe,) lahko uporabimo tudi namesto vdelavne plasti v nevronskih omrežjih. Vendar moramo upoštevati besedišča, saj se besedišče, uporabljeno za vnaprejšnje učenje modelov Word2Vec/in GloVe, verjetno razlikuje od besedišča v našem besedilnem korpusu. V zgornjih zvezkih si oglejte, kako lahko rešimo to težavo.

## Kontekstne vdelave

Ena ključnih omejitev tradicionalnih vnaprej naučenih predstavitev z vdelavami, kot je Word2Vec, je razločevanje pomenov besed. Čeprav lahko vnaprej naučene vdelave zajamejo nekatere pomene besed v kontekstu, je vsak možni pomen besede kodiran v isti vdelavi. To lahko povzroči težave pri nadaljnjih modelih, saj imajo številne besede, denimo »play«, različne pomene glede na kontekst, v katerem so uporabljene.

Beseda »play« ima na primer v teh dveh stavkih precej različna pomena:

- Šel sem na **predstavo** v gledališču.
- John se želi **igrati** s prijatelji.

Zgornje vnaprej naučene vdelave predstavljajo oba pomena besede »play« z isto vdelavo. Da bi odpravili to omejitev, moramo izdelati vdelave na podlagi **jezikovnega modela**, , ki se uči na velikem besedilnem korpusu in *pozna* načine, kako je mogoče besede povezovati v različnih kontekstih. Razprava o kontekstnih vdelavah presega obseg te vadnice, vendar se bomo k njim vrnili pozneje v tečaju, ko bomo govorili o jezikovnih modelih.

## Sklep

V tej lekciji ste spoznali, kako v TensorFlow in PyTorch izdelati in uporabljati vdelavne plasti, da bi bolje zajeli semantične pomene besed.

## 🚀 Izziv

Word2Vec so uporabili za zanimive naloge, med drugim za ustvarjanje besedil pesmi in poezije. Oglejte si [ta članek](https://www.politetype.com/blog/word2vec-color-poems) , ki prikazuje, kako je avtor uporabil Word2Vec za ustvarjanje poezije. Oglejte si tudi [ta videoposnetek Dana Shiffmanna](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) , kjer boste spoznali drugačno razlago te tehnike. Nato poskusite te tehnike uporabiti na lastnem besedilnem korpusu, ki ga lahko na primer pridobite s Kaggle.

## Dodatna neobvezna vsebina: primerjava vdelav na lastnem računalniku

Če si želite ogledati sodoben model vdelav poleg navadne vreče besed, preizkusite neobvezno vajo [Primerjava vdelav z lokalnim modelom](../../X-Extras/X4-Embeddings/README.md) . Na vašem računalniku zažene majhen model s Foundry Local, ne potrebuje računa ali ključa in prenese približno 495 MB le, če to potrdite. Nič drugega v tečaju ni odvisno od tega.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Ponovitev in samostojno učenje

Preberite ta članek o Word2Vec: [Učinkovito ocenjevanje predstavitev besed v vektorskem prostoru](https://arxiv.org/pdf/1301.3781.pdf)

## [Naloga: zvezki](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->