# Esikoulutetut suuret kielimallit

Kaikissa aiemmissa tehtävissämme koulutimme neuroverkkoa suorittamaan tietyn tehtävän käyttämällä merkittyä aineistoa. Suurten transformer-mallien, kuten BERTin, kanssa käytämme kielimallinnusta itseohjautuvasti kielimallin rakentamiseen, minkä jälkeen malli erikoistetaan tiettyä jatkotehtävää varten kouluttamalla sitä edelleen toimialakohtaisella aineistolla. On kuitenkin osoitettu, että suuret kielimallit pystyvät ratkaisemaan monia tehtäviä myös ilman MITÄÄN toimialakohtaista koulutusta. Tällaisten mallien perhettä kutsutaan nimellä **GPT**: Generative Pre-Trained Transformer.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Tekstin generointi ja perplexity

Ajatus neuroverkosta, joka pystyy suorittamaan yleisiä tehtäviä ilman jatkokoulutusta, esitellään artikkelissa [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Sen keskeinen ajatus on, että monia muita tehtäviä voidaan mallintaa käyttämällä **tekstin generointia**, koska tekstin ymmärtäminen tarkoittaa pohjimmiltaan sitä, että pystyy tuottamaan sitä. Koska malli koulutetaan valtavalla määrällä ihmiskunnan tietämystä sisältävää tekstiä, se oppii myös paljon monista eri aiheista.

> Tekstin ymmärtäminen ja tuottaminen edellyttävät myös jonkinlaista tietämystä ympäröivästä maailmasta. Ihmisetkin oppivat suurelta osin lukemalla, ja GPT-verkko on tässä suhteessa samanlainen.

Tekstin generointiverkot toimivat ennustamalla seuraavan sanan todennäköisyyden $$P(w_N)$$ Seuraavan sanan ehdoton todennäköisyys on kuitenkin kyseisen sanan esiintymistiheys tekstikorpuksessa. GPT pystyy antamaan meille **ehdollisen todennäköisyyden** seuraavalle sanalle aiempien sanojen perusteella: $$P(w_N | w_{n-1}, ..., w_0)$$

> Voit lukea lisää todennäköisyyksistä kurssillamme [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Tekstiä generoivan mallin laatua voidaan mitata käyttämällä mittaria **perplexity**. Se on mallin sisäinen mittari, jonka avulla voimme arvioida mallin laatua ilman tehtäväkohtaista aineistoa. Se perustuu käsitteeseen *lauseen todennäköisyys* — malli antaa todennäköiseltä vaikuttavalle lauseelle suuren todennäköisyyden (eli malli ei ole **hämmentynyt** siitä), ja antaa vähemmän järkeviltä vaikuttaville lauseille pienen todennäköisyyden (esim. *Voiko se tehdä mitä?*). Kun annamme mallille lauseita oikeasta tekstikorpuksesta, odotamme niiden saavan suuren todennäköisyyden ja pienen **perplexity-arvon**. Matemaattisesti se määritellään testijoukon käänteisen todennäköisyyden normalisoituna arvona:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Voit kokeilla tekstin generointia käyttämällä työkalua [Write With Transformer, Hugging Facen esittely, jossa käytetään vanhempia GPT-2-malleja](https://transformer.huggingface.co/doc/gpt2-large)**. Kyseessä on vanhempi esittely, joten se voi olla hidas tai ajoittain poissa käytöstä. Tässä editorissa alat kirjoittaa tekstiä, ja painamalla **[TAB]** saat useita vaihtoehtoja tekstin jatkoksi. Jos ne ovat liian lyhyitä tai et ole niihin tyytyväinen, paina [TAB] uudelleen, niin saat lisää vaihtoehtoja, myös pidempiä tekstikatkelmia.

## GPT on malliperhe

GPT ei ole yksittäinen malli, vaan kokoelma malleja, jotka on kehittänyt ja kouluttanut [OpenAI](https://openai.com). 

Tässä on kolme historiallista esimerkkiä. Ne havainnollistavat malliperheen kehitystä, eivätkä ole suosituksia nykyään käytettävästä mallista:

| [GPT-2](https://openai.com/index/better-language-models/) (julkistettu vuonna 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (kuvailtu vuonna 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (raportoitu vuonna 2023) |
| -- | -- | -- |
| Suuri transformer-pohjainen kielimalli, jossa on 1,5 miljardia parametria ja joka on koulutettu 8 miljoonasta verkkosivusta koostuvalla aineistolla. | Autoregressiivinen kielimalli (se ennustaa kunkin seuraavan sanan sitä edeltävien sanojen perusteella) ja sisältää 175 miljardia parametria. | Multimodaalinen malli, joka ottaa vastaan kuva- ja tekstisyötteitä ja tuottaa tekstimuotoisia tulosteita. Sen teknisessä raportissa ei ilmoiteta mallin kokoa. |

Luvut ovat peräisin linkitetyistä julkistuksesta, artikkelista ja raportista. Koska GPT-4:n raportissa ei ilmoiteta mallin kokoa, suhtaudu kaikkiin näkemiisi GPT-4:n parametrimääriin vahvistamattomina tietoina.

## Suorita malli paikallisesti tai käytä isännöityä palvelua

Kielimallin käyttöön on kaksi tapaa:

* **Paikallinen malli**: Malli suoritetaan omalla tietokoneellasi. Tämän oppitunnin [esimerkkimuistikirja](GPT-PyTorch.ipynb) käyttää tätä tapaa: se lataa [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), pienen avoimen mallin (jossa on 362 miljoonaa parametria ja Apache-2.0-lisenssi) joka on koulutettu ennustamaan tekstin seuraavaa sanaa, ja suorittaa sen Hugging Face - `transformers` kirjastolla. Alkuperäinen OpenAI GPT ("GPT-1", 2018) on historiallinen lähtökohta, mutta se on liian pieni muistikirjan kehotteiden käsittelyyn. Et tarvitse Azure-tiliä, tilausta tai API-avainta.
* **Isännöity malli**: Pilvipalvelu suorittaa mallin puolestasi. Microsoft Foundryssa luot *käyttöönoton* (nimetyn mallin päätepisteen) omassa Azure-tilauksessasi ja kutsut sitä nimellä. Tämä vaihtoehto on vapaaehtoinen, edellyttää Azure-tilausta ja voi olla maksullinen. Palvelu poistaa malleja käytöstä [julkaistun käytöstäpoistoaikataulun](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)mukaisesti, joten artikkelissa tai vanhemmassa opetusohjelmassa mainittua mallia ei ehkä enää tarjota. Tarkista, mitä mallia ja versiota käyttöönotossasi käytetään ja milloin se poistetaan käytöstä.

Valinnaisia lisäosia: suorita pieni malli tietokoneellasi käyttämällä palvelua [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)tai kokeile isännöityä käyttöönottoa palvelussa [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Kehotesuunnittelu

Koska GPT on koulutettu valtavilla data-aineistoilla ymmärtämään kieltä ja koodia, se tuottaa tulosteita syötteiden perusteella (kehotteet). Kehotteet ovat GPT:n syötteitä tai kyselyitä, joissa mallille annetaan ohjeita suoritettavista tehtävistä. Halutun tuloksen saamiseksi tarvitaan mahdollisimman tehokas kehote, jonka laatimiseen kuuluu oikeiden sanojen, muotojen, ilmausten tai jopa symbolien valitseminen. Tätä lähestymistapaa kutsutaan nimellä [kehotesuunnittelu](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Näistä ohjeista](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) saat lisätietoja kehotesuunnittelusta.

## ✍️ Esimerkkimuistikirja: [GPT-tyylisen mallin kokeileminen](GPT-PyTorch.ipynb)

Jatka oppimistasi seuraavissa muistikirjoissa:

* [Tekstin generointi pienellä GPT-tyylisellä mallilla ja Hugging Face Transformersilla](GPT-PyTorch.ipynb)

## Yhteenveto

Uudet yleiskäyttöiset esikoulutetut kielimallit eivät ainoastaan mallinna kielen rakennetta, vaan sisältävät myös valtavan määrän luonnollista kieltä. Siksi niitä voidaan käyttää tehokkaasti joidenkin NLP-tehtävien ratkaisemiseen nollanäyte- tai harvanäytteen asetelmissa.

## [Jälkikysely](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->