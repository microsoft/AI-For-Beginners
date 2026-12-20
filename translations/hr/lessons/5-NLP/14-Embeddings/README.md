# Vektorska ugrađivanja

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Pri treniranju klasifikatora na temelju BoW-a ili TF/IDF-a radili smo s visokodimenzionalnim vektorima vrećice riječi duljine `vocab_size`, a izričito smo pretvarali vektore prikaza s malim brojem dimenzija u rijetke jednodimenzionalne vektore. Međutim, takav prikaz nije memorijski učinkovit. Osim toga, svaka se riječ tretira neovisno o ostalima, tj. jednodimenzionalni kodirani vektori ne izražavaju semantičku sličnost među riječima.

Ideja **ugrađivanja** jest prikazati riječi gustim vektorima manjih dimenzija koji na neki način odražavaju semantičko značenje riječi. Kasnije ćemo raspravljati o tome kako izraditi smislena vektorska ugrađivanja, a zasad ih jednostavno promatrajmo kao način smanjenja dimenzionalnosti vektora riječi.

Sloj za ugrađivanje primao bi riječ kao ulaz i proizveo izlazni vektor zadane `embedding_size`. `Linear` sloj, no umjesto jednodimenzionalnog kodiranog vektora mogao bi primiti broj riječi kao ulaz, čime bismo izbjegli stvaranje velikih jednodimenzionalno kodiranih vektora.

Upotrebom sloja za ugrađivanje kao prvog sloja u klasifikacijskoj neuronskoj mreži možemo prijeći s vrećice riječi na model **vrećice ugrađivanja** , u kojemu svaku riječ u tekstu najprije pretvaramo u odgovarajuće vektorsko ugrađivanje, a zatim izračunavamo neku agregatnu funkciju nad svim tim vektorskim ugrađivanjima, kao što su `sum`, `average` ili `max`.  

![Slika prikazuje klasifikator s ugrađivanjem za pet riječi u nizu.](../../../../../translated_images/hr/embedding-classifier-example.b77f021a7ee67eee.webp)

> Slika autora

## ✍️ Vježbe: vektorska ugrađivanja

Nastavite učiti u sljedećim bilježnicama:
* [Vektorska ugrađivanja uz PyTorch](EmbeddingsPyTorch.ipynb)
* [Vektorska ugrađivanja uz TensorFlow](EmbeddingsTF.ipynb)

## Semantička vektorska ugrađivanja: Word2Vec

Iako je sloj za ugrađivanje naučio preslikavati riječi u vektorski prikaz, taj prikaz nije nužno imao mnogo semantičkog značenja. Bilo bi dobro naučiti takav vektorski prikaz da slične riječi ili sinonimi odgovaraju vektorima koji su blizu jedan drugome prema nekoj vektorskoj udaljenosti (npr. euklidskoj udaljenosti).

Da bismo to postigli, model za vektorsko ugrađivanje trebamo unaprijed istrenirati na velikoj zbirci teksta na određeni način. Jedan način treniranja semantičkih vektorskih ugrađivanja naziva se [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Temelji se na dvjema glavnim arhitekturama koje se upotrebljavaju za izradu distribuiranog prikaza riječi:

 - **Kontinuirana vrećica riječi** (CBoW) — u ovoj arhitekturi model treniramo da predvidi riječ na temelju okolnog konteksta. Za dani n-gram $(W_{-2},W_{-1},W_0,W_1,W_2)$, cilj je modela predvidjeti $W_0$ na temelju $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** obrće zadatak CBoW: upotrebljava trenutačnu riječ za predviđanje riječi u okolnom kontekstu.

CBoW je brži, dok je skip-gram sporiji, ali bolje prikazuje rijetke riječi.

![Slika prikazuje algoritme CBoW i Skip-Gram za pretvaranje riječi u vektore.](../../../../../translated_images/hr/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Slika preuzeta iz [ovog rada](https://arxiv.org/pdf/1301.3781.pdf)

Unaprijed istrenirana vektorska ugrađivanja Word2Vec (kao i drugi slični modeli, primjerice GloVe,) mogu se upotrijebiti i umjesto sloja za ugrađivanje u neuronskim mrežama. Međutim, moramo uzeti u obzir rječnike jer se rječnik upotrijebljen za predtreniranje modela Word2Vec/i GloVe vjerojatno razlikuje od rječnika u našem tekstnom korpusu. Pogledajte prethodne bilježnice da biste vidjeli kako se taj problem može riješiti.

## Kontekstualna vektorska ugrađivanja

Jedno od ključnih ograničenja tradicionalnih unaprijed istreniranih prikaza vektorskih ugrađivanja, kao što je Word2Vec, jest problem razrješavanja višeznačnosti riječi. Iako unaprijed istrenirana vektorska ugrađivanja mogu obuhvatiti dio značenja riječi u kontekstu, svako moguće značenje neke riječi kodirano je u istom vektorskom ugrađivanju. To može uzrokovati probleme u nizvodnim modelima jer mnoge riječi, poput riječi „play”, imaju različita značenja ovisno o kontekstu u kojem se upotrebljavaju.

Primjerice, riječ „play” ima sasvim različito značenje u ove dvije rečenice:

- Otišao sam na **predstavu** u kazalištu.
- John se želi **igrati** sa svojim prijateljima.

Gore opisana unaprijed istrenirana vektorska ugrađivanja prikazuju oba značenja riječi „play” istim vektorskim ugrađivanjem. Da bismo prevladali to ograničenje, trebamo izraditi vektorska ugrađivanja na temelju **jezičnog modela**, koji je istreniran na velikom tekstnom korpusu i *zna* kako se riječi mogu povezivati u različitim kontekstima. Rasprava o kontekstualnim vektorskim ugrađivanjima izvan je opsega ovog vodiča, no vratit ćemo im se kad kasnije na tečaju budemo govorili o jezičnim modelima.

## Zaključak

U ovoj ste lekciji naučili izraditi i upotrebljavati slojeve za ugrađivanje u TensorFlowu i PyTorchu kako bi se bolje odrazila semantička značenja riječi.

## 🚀 Izazov

Word2Vec se upotrebljavao za neke zanimljive primjene, uključujući stvaranje stihova pjesama i poezije. Pogledajte [ovaj članak](https://www.politetype.com/blog/word2vec-color-poems) u kojemu je opisano kako je autor upotrijebio Word2Vec za stvaranje poezije. Pogledajte i [ovaj video Dana Shiffmanna](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) kako biste saznali više o drukčijem objašnjenju te tehnike. Zatim pokušajte primijeniti te tehnike na vlastiti tekstni korpus, možda onaj preuzet s Kagglea.

## Neobavezni dodatak: usporedite vektorska ugrađivanja na vlastitom računalu

Ako želite usporediti suvremeni model za vektorska ugrađivanja s običnom vrećicom riječi, isprobajte neobavezni laboratorij [Usporedba vektorskih ugrađivanja s lokalnim modelom](../../X-Extras/X4-Embeddings/README.md) . Pokreće mali model uz Foundry Local na vašem računalu, ne zahtijeva račun ni ključ, a preuzima oko 495 MB samo ako to odobrite. Ništa drugo u tečaju ne ovisi o njemu.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Ponavljanje i samostalno učenje

Pročitajte ovaj rad o Word2Vecu: [Učinkovita procjena prikaza riječi u vektorskom prostoru](https://arxiv.org/pdf/1301.3781.pdf)

## [Zadatak: bilježnice](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->