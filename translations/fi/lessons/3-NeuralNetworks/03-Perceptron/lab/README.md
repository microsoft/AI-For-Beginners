# Moniluokkainen luokittelu perceptronilla

Laboratoriotehtävä kurssista [Tekoälyä aloittelijoille -opetussuunnitelma](https://github.com/microsoft/ai-for-beginners).

## Tehtävä

Luo tässä oppitunnissa kehittämämme koodin avulla moniluokkainen luokittelija, joka osaa tunnistaa minkä tahansa numeron. Käsin kirjoitettujen MNIST-numeroiden binääriseen luokitteluun käytettyä koodia hyödyntäen laske luokittelun tarkkuus koulutus- ja testiaineistossa ja tulosta sekaannusmatriisi.

## Vinkkejä

1. Luo kullekin numerolle aineisto binääriluokittelijaa varten (”tämä numero vastaan kaikki muut numerot”).
1. Kouluta 10 erilaista perceptronia binääriluokitteluun (yksi kutakin numeroa varten)
1. Määritä funktio, joka luokittelee syötenumeron

> **Vinkki**: Jos yhdistämme kaikkien 10 perceptronin painot yhdeksi matriisiksi, voimme soveltaa kaikkia 10 perceptronia syötenumeroihin yhdellä matriisikertolaskulla. Todennäköisin numero voidaan sitten löytää yksinkertaisesti soveltamalla `argmax` operaatiota tulosteeseen.

## Aloita Notebook

Aloita harjoitustyö avaamalla [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->