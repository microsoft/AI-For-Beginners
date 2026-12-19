# Multimodaaliset verkot

Transformer-mallien NLP-tehtävien ratkaisemisessa saavuttaman menestyksen jälkeen samankaltaisia arkkitehtuureja on sovellettu tietokonenäköön. Multimodaaliset mallit yhdistävät erilaisia tietotyyppejä, kuten kuvia ja tekstiä. Tässä oppitunnissa esitellään CLIP, joka yhdistää kuvat tekstiin, ja sen jälkeen tekstistä kuvia luovat generaattorit: DALL·E (käytöstä poistettu malli, joka säilytetään historiallisena esimerkkinä) sekä sen korvanneet isännöidyt tekstistä kuviksi -mallit.

## Kontrastiivinen kielen ja kuvan esikoulutus (CLIP)

CLIPin perusidea on vertailla tekstikehotteita kuvaan ja määrittää, kuinka hyvin kuva vastaa kehotetta.

![CLIP vertaa parillisia esityksiä erillisillä kuva- ja tekstikoodereilla](../../../../../translated_images/fi/clip-arch.b3dbf20b4e8ed8be.webp)

> *Kuva lähteestä [OpenAI:n CLIP-blogikirjoitus](https://openai.com/index/clip/)*

Malli koulutetaan Internetistä saaduilla kuvilla ja niiden kuvateksteillä. Jokaisessa erässä otamme N paria (kuva, teksti), ja muunnetaan ne vektoriesityksiksi I<sub>1</sub>, ..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Esityksiä verrataan sitten keskenään. Häviöfunktio määritellään maksimoimaan yhden parin vektorien välinen kosinisamankaltaisuus (esim. I<sub>i</sub> ja T<sub>i</sub>), ja minimoimaan kaikkien muiden parien välinen kosinisamankaltaisuus. Siksi tätä lähestymistapaa kutsutaan **kontrastiiviseksi**.

CLIP-malli ja -kirjasto ovat saatavilla [OpenAI:n GitHub-tietovarastosta](https://github.com/openai/CLIP). Lähestymistapa kuvataan [OpenAI:n CLIP-blogikirjoituksessa](https://openai.com/index/clip/), ja tarkemmin artikkelissa [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

Kun malli on esikoulutettu, voimme antaa sille kuvia ja tekstikehotteita samankaltaisuuspisteiden saamiseksi. Pisteiden softmax-muunnos tuottaa annettujen vaihtoehtojen suhteelliset arvot, ei kalibroituja todennäköisyyksiä sille, että kuvaus on totta. Pisteet ja ennusteet riippuvat käytetyistä kehotteista ja vaihtoehdoista. CLIPiä voidaan käyttää useisiin tehtäviin:

**Kuvien luokittelu**

Oletetaan, että meidän täytyy luokitella kuvia esimerkiksi kissoiksi, koiriksi ja ihmisiksi. Tässä tapauksessa voimme antaa mallille kuvan ja joukon tekstikehotteita: "*kuva kissasta*", "*kuva koirasta*", "*kuva ihmisestä*". Valitse kehote, jolla on korkein samankaltaisuuspiste, mutta muista, ettei oikeaa kuvausta välttämättä ole vaihtoehtojen joukossa.

![Sama CLIP-kaavio: jokaiselle kuvalle lasketaan pisteet kaikkia tekstikehotteita vasten ruudukossa; luokittelussa valitaan kuvan riviltä korkein pistemäärä](../../../../../translated_images/fi/clip-class.3af42ef0b2b19369.webp)

> *Kuva lähteestä [OpenAI:n CLIP-blogikirjoitus](https://openai.com/index/clip/)*

**Tekstipohjainen kuvahaku**

Voimme toimia myös päinvastoin. Jos meillä on kuvakokoelma, voimme syöttää sen mallille sekä tekstikehotteen – näin saamme kuvan, joka vastaa kehotetta parhaiten.

## ✍️ Esimerkki: [CLIPin käyttö kuvien luokitteluun ja kuvahakuun](Clip.ipynb)

Avaa [Clip.ipynb](Clip.ipynb) -muistikirja ja tutustu CLIPin toimintaan.

## Kuvien generointi VQGAN+CLIPillä

CLIPiä voidaan käyttää myös **kuvien generointiin** tekstikehotteesta. Tätä varten tarvitsemme **generaattorimallin** joka pystyy luomaan kuvia vektorisyötteen perusteella. Yksi tällainen malli on nimeltään [VQGAN](https://compvis.github.io/taming-transformers/) (Vektoroitu kvantisointi-GAN).

VQGAN-lähestymistapa yhdistää konvoluutioihin perustuvan kuvan kooderin ja dekooderin opittuun **koodikirjaan**, eli uudelleenkäytettävien kuvan osien kokoelmaan. Koulutuksen aikana laattapohjainen **diskriminaattori** auttaa dekooderia tuottamaan realistisia yksityiskohtia. Diskriminaattori on verkko, joka arvioi, näyttääkö kuvan kukin laattapala aidolta. Autoregressiivinen transformer oppii sitten ennustamaan koodikirjan alkioiden jonoja, ja näin alkuperäisessä työssä luodaan uusia kuvia. Erillistä CLIP-ohjattua optimointia voidaan käyttää dekooderin kanssa ilman näytteiden ottamista transformerista.

Lue lisää VQGANista sivustolta [Taming Transformers](https://compvis.github.io/taming-transformers/) .

VQGAN tai tavanomainen GAN ei takaa, että jokaisella syötteellä syntyy johdonmukainen kuva. CLIP-ohjauksen avulla generointia voidaan suunnata tekstikuvauksen mukaiseksi, mutta tuloksen vastaavuutta kuvaukseen ei voida taata.

![Generaattori luo kuvan, jota CLIP vertaa tekstikehotteeseen; vertailu ohjaa optimointia](../../../../../translated_images/fi/vqgan.5027fe05051dfa31.webp)

Tekstikehotetta vastaavan kuvan luomiseksi aloitamme satunnaisella koodausvektorilla, joka syötetään VQGANille kuvan tuottamista varten. Sen jälkeen CLIPin avulla muodostetaan häviöfunktio, joka kertoo, kuinka hyvin kuva vastaa tekstikehotetta. Tavoitteena on minimoida tämä häviö muuttamalla syötevektorin parametreja takaisinsyötön avulla.

VQGAN+CLIPin toteuttava kirjasto oli [Pixray](https://github.com/pixray/pixray). Sen päähaara ei ole muuttunut vuoden 2022 jälkeen, joten pidä sitä historiallisena esimerkkinä äläkä aloitustyökaluna.

![Pixrayn tuottama kuva](../../../../../translated_images/fi/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Pixrayn tuottama kuva](../../../../../translated_images/fi/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Pixrayn tuottama kuva](../../../../../translated_images/fi/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Kehotteesta luotu kuva *lähikuva vesivärimuotokuvasta, jossa nuori miespuolinen kirjallisuudenopettaja pitelee kirjaa* | Kehotteesta luotu kuva *lähikuva öljymaalauksesta, jossa nuori naispuolinen tietojenkäsittelytieteen opettaja on tietokoneen kanssa* | Kehotteesta luotu kuva *lähikuva öljymaalauksesta, jossa vanha miespuolinen matematiikanopettaja on liitutaulun edessä*

> Kuvat kokoelmasta **Artificial Teachers** kokoelman on koonnut [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (käytöstä poistettu) ja sen korvanneet mallit

DALL·E oli OpenAI:n ensimmäinen laajalti tunnettu tekstistä kuviksi -malliperhe. Se on **poistettu käytöstä**, joten sitä ei voi enää käyttää. Siitä on silti hyödyllistä tietää historiallisena esimerkkinä, sillä sen kaksi versiota käyttivät kahta erilaista ideaa.

* **DALL·E 1** ([julkistus](https://openai.com/index/dall-e/)) oli GPT-3:n versio, jossa oli 12 miljardia parametria. Se käsitteli tekstiä ja kuvaa yhtenä tokenjonona, joten se pystyi jatkamaan tekstikehotetta kuvan tokeneilla.
* **DALL·E 2** ([julkistus](https://openai.com/index/dall-e-2/)) käytti **diffuusiomallia** jota ohjasivat CLIP-kuvaes upotukset yhden tokenjonon sijaan. Diffuusiomalli aloittaa satunnaisesta kohinasta ja poistaa sitä vähitellen. Katso [tekijöiden tutkimuksen kuvaus](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI:n [käytöstä poistamista koskeva sivu](https://developers.openai.com/api/docs/deprecations) (luettu 2026-12-11) luettelee `dall-e-2` ja `dall-e-3` jonka käytöstäpoistopäiväksi on merkitty 12. toukokuuta 2026 ja joka ohjaa korvaavana ratkaisuna kuvagenerointioppaaseensa. Microsoft Learnin [luettelo Azuresta suoraan myytävistä malleista](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (luettu 2026-12-11) ei enää sisällä DALL·E-malleja. Emme pystyneet vahvistamaan, milloin DALL·E 1:n saatavuus päättyi.

### Nykyiset tekstistä kuviksi -mallit

Microsoft Foundryssa tekstistä kuviksi -mallit ovat nykyään pääasiassa kahdesta malliperheestä: OpenAI:n **gpt-image** mallit ja Microsoftin **MAI-Image** -mallit. Yllä olevalla Learn-sivulla luetellaan gpt-image-mallit, ja valinnaisessa [MAI-kuvamallien harjoituksessa](../../4-ComputerVision/X1-MAIVision/README.md) käytetään MAI-Image-rajapintaa.

Miten ne eroavat vuosien 2021 ja 2022 lähestymistavoista? DALL·E 2:n taustalla oleva diffuusio on nykyään kuvageneraattorien yleinen perusta, ja Microsoft kuvailee MAI-Image 2.7:n diffuusioon perustuvaksi sen [mallikortissa](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (lukemamme PDF on päivätty marraskuulle 2026). Emme löytäneet vastaavaa arkkitehtuurikuvausta gpt-image-malleille, joten emme esitä niistä väitteitä. Kaksi käytännön eroa on helpompi tarkistaa: nykyisillä malleilla voi myös **muokata** toimittamaasi kuvaa, ja niitä käytetään isännöitynä palveluna omassa käyttöönotossasi sen sijaan, että ajaisit mallia itse.

Mallien nimet ja päivämäärät muuttuvat nopeasti, joten tämä taulukko on tilannekuva, ei suositus. Tarkista [Foundryn mallien käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ennen minkään mallin käyttöä.

**Kuvamallit joulukuussa 2026** (Microsoft Learn, luettu 2026-12-11)

| Malli | Tila | Käytöstäpoistopäivä |
|---|---|---|
| gpt-image-1 | Esikatselu | 2026-10-28 (jo poistettu käytöstä) |
| gpt-image-1-mini | Yleisesti saatavilla | 2027-04-07 |
| gpt-image-1.5 | Yleisesti saatavilla | 2027-06-16 |
| gpt-image-2 | Yleisesti saatavilla | 2027-10-21 |
| gpt-image-2.5-flare | Yleisesti saatavilla | 2027-09-09 |
| gpt-image-2.5-sunburst | Yleisesti saatavilla | 2027-09-09 |
| MAI-Image-2.6 ja 2.6-Flash | käytöstäpoistoaikataulussa yleisesti saatavilla, mallisivulla esikatselussa | 2027-05-01 |
| MAI-Image-2.7 ja 2.7-Flash | Esikatselu | ei lueteltu |

OpenAI:n oman rajapinnan päivämäärät voivat poiketa Azuren päivämääristä. Esimerkiksi OpenAI:n käytöstä poistamista koskevalla sivulla luetellaan `gpt-image-2` käytöstäpoistopäivämäärällä 10. helmikuuta 2027, joka on yllä mainittua Azure-päivämäärää aikaisempi. Tarkista aina käyttämäsi alusta. Emme myöskään pystyneet vahvistamaan, ovatko kaikki mallit uusien käyttäjien saatavilla vai edellyttävätkö ne rekisteröitymistä; Microsoftin [rajoitetun käytön sivulla](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) kerrotaan, että rekisteröityminen vaaditaan vain malleille, jotka on merkitty rajoitetun käytön malleiksi.

### Tekstistä videoksi

Mallit voivat luoda tekstistä myös lyhyitä videoita. OpenAI:n Sora on tunnetuin. OpenAI:n [ohjeartikkelissa](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (luettu 2026-12-11) kerrotaan, että Soran verkkopalvelu ja sovellus lopetettiin 26. huhtikuuta 2026 ja Sora-rajapinta 24. syyskuuta 2026. Samalla käytöstäpoistosivulla luetellaan `sora-2` ilman suoraa korvaavaa mallia. Microsoft Learnin mallisivulla kuitenkin kuvattiin vielä `sora-2` samana päivänä ”esikatselussa olevaksi”, emmekä pystyneet tarkistamaan sen Azure-käytöstäpoistopäivää. Koska lähteet ovat ristiriidassa, tässä oppitunnissa ei käytetä eikä suositella videomallia.

## Vuoden 2023 kuvia

Nämä kolme kuvaa tehtiin kesäkuussa 2023 DALL·E 2:lla, joka on sittemmin poistettu käytöstä. Ne havainnollistavat, mihin kuvageneraattorit silloin pystyivät; jos haluat toistaa kokeen, käytä nykyistä mallia.

![Lähikuva vesivärimuotokuvasta, jossa nuori miespuolinen kirjallisuudenopettaja pitelee kirjaa](../../../../../translated_images/fi/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Lähikuva öljymaalauksesta, jossa nuori naispuolinen tietojenkäsittelytieteen opettaja on tietokoneen kanssa](../../../../../translated_images/fi/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Öljymaalausmuotokuva iäkkäämmästä miespuolisesta matematiikanopettajasta liitutaulun edessä](../../../../../translated_images/fi/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Kesäkuu 2023, DALL·E 2 (poistettu käytöstä). Kehote: *lähikuva vesivärimuotokuvasta, jossa nuori miespuolinen kirjallisuudenopettaja pitelee kirjaa* | Kesäkuu 2023, DALL·E 2 (poistettu käytöstä). Kehote: *lähikuva öljymaalauksesta, jossa nuori naispuolinen tietojenkäsittelytieteen opettaja on tietokoneen kanssa* | Kesäkuu 2023, DALL·E 2 (poistettu käytöstä). Kehote: *lähikuva öljymaalauksesta, jossa vanha miespuolinen matematiikanopettaja on liitutaulun edessä*

Luodut kuvat voivat heijastaa koulutusdatan vinoumia tai esittää ihmisiä ja yksityiskohtia väärin. Arvioi tuotokset aiottua käyttötarkoitusta vasten, kerro ihmisille, kun kuva on tekoälyn luoma, äläkä pidä luotua sisältöä todisteena.

## Isännöidyn tekstistä kuviksi -mallin kokeileminen

Jos haluat luoda ja muokata kuvia nykyisellä isännöidyllä mallilla, tutustu valinnaiseen [MAI-kuvamallien harjoitukseen](../../4-ComputerVision/X1-MAIVision/README.md). Se vaatii Azure-tilin, kuvien luominen maksaa, ja sitä testattiin käytännössä yhdellä mallilla 2026-12-11.

## Lähteet

* VQGAN-artikkeli: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP-artikkeli: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->