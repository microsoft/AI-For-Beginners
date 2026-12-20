# Izbirno: ustvarjanje in urejanje slik z modelom slik MAI

> **Stanje: preizkušeno v živo na enem modelu, z omejitvami.** Dne 2026-12-11 smo `generate` in `edit` operaciji preizkusili v zasebni preskusni uvedbi enega modela slik MAI, skupaj s prijavo Microsoft Entra ID, preverjanjem velikosti, proračunom za slike ter sporočili o napakah pri napačnem imenu uvedbe in prevelikem številu zahtev (429) preizkusili. Prijava s ključem API, napake filtrov vsebine, preusmeritve, urejanje JPEG-jev in več slik ter velikosti nad 1.048.576 slikovnih pik **niso** bili preizkušeni v živo (le nekateri so bili preizkušeni z lokalnim lažnim strežnikom). Ta preskusni model bo umaknjen 2027-05-01, zato ne izpolnjuje šestmesečnega pravila tega tečaja; ta praktična vaja ne določa privzetega modela in nobenega ne priporoča. Glejte [Preden začnete](#before-you-start).

To je **izbirna** praktična vaja v oblaku. Preostale lekcije o vidu izvajate v svojem računalniku. Ta vaja kliče model, ki gostuje v oblaku, zato potrebujete račun Azure in uveden model, plačati pa je treba za vsako sliko.

## Kaj se boste naučili

- Kako modelu za slike naročiti, naj iz besedila **ustvari** sliko.
- Kako ga prositi, naj **uredi** sliko, ki mu jo posredujete.
- Kako s proračunom za slike, ki je vgrajen, ohraniti praktično vajo kratko in poceni.
- Kako odgovorno uporabljati ustvarjene slike.

## Kaj modeli slik MAI zmorejo in česa ne

Modeli slik MAI sprejemajo **besedilo in slike ter ustvarijo sliko**. Ustvarjajo in urejajo slike.

Ne **znajo** pogledati slike in vam povedati, kaj je na njih. Glede na strani Microsoft Learn, ki smo jih preverili 2026-12-11, noben model MAI ne izvaja klasifikacije slik, zaznavanja predmetov ali segmentacije. Zato lekcije o klasifikaciji, zaznavanju in segmentaciji v tem razdelku ostajajo nespremenjene. Namen teh lekcij je spoznati delovanje takšnih modelov.

## Preden začnete

### Najprej preverite življenjski cikel modela

Razpoložljivost modelov se hitro spreminja. Dne **2026-12-11** smo našli naslednje podatke:

| Družina modelov | Kaj je pisalo na Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Predogled, **umik 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Na [urniku umika](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) sta navedena kot splošno dostopna, z datumom umika **2027-05-01**. Na strani za [modele](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) sta označena kot predogled. Podatki na Learn so si tu v nasprotju. |
| MAI-Image-2.7, 2.7-Flash | Predogled. Na urniku umika še ni navedena nobena vrstica. |

Torej **ob pisanju te lekcije ni bilo modela slik MAI, ki bi bil splošno dostopen in hkrati dovolj daleč od umika** Odprite urnik umika, izberite model, ki je še na voljo, in uporabite ime njegove uvedbe, kjer ta lekcija navaja `<your-deployment-name>`. Urnik je verodostojen vir, ne ta tabela.

### Stroški

Vsaka slika stane. Trenutne cene nismo mogli prebrati, ker (stran s cenami Azure številke naloži s skripti). Pred začetkom preverite [stran s cenami Azure](https://azure.microsoft.com/pricing/) . V Microsoftovem primeru je bila navedena cena $0,05 za sliko pri modelu MAI-Image-2.5, ki je umaknjen, zato se na ta podatek ne zanašajte.

Beležnica uporablja **5 slik** in se ustavi pri **10**. Proračun spremenite le, če razumete stroške.

### Omejitve hitrosti

Za nove račune lahko veljajo nizke omejitve. Learn za modele 2.6 navaja 6 zahtev na minuto v 1. ravni, za modele 2.5 pa 2 zahtevi na minuto; za 0. raven pa (brezplačno) 0. Če se prikaže napaka »preveč zahtev« (HTTP 429, koda `RateLimitReached`), počakajte toliko časa, kot ga storitev navede v `retry-after-ms` glavi (sporočilo ga prikaže v sekundah) in poskusite znova. Uvedba z zelo majhno zmogljivostjo pogosto vrne to napako, tudi pri zaporednih posameznih zahtevah. Koda namenoma ne poskuša znova samodejno, zato vam skriti ponovni poskus nikoli ne povzroči stroška. Napaka 429 ne ustvari slike, zato se ne šteje v proračun za slike.

Med preskusom v živo smo opazili še dvoje: napačno ime uvedbe povzroči HTTP 404 s kodo `DeploymentNotFound`, pri urejanju pa se vrne PNG, katerega velikost ni vedno enaka velikosti vhodne slike (vhodna slika velikosti 768 x 768 se je vrnila kot slika velikosti 1024 x 1024), zato preberite velikost rezultata, namesto da jo predpostavljate.

### Kaj potrebujete

- Naročnino Azure in vir Microsoft Foundry.
- Uveden model slik MAI. Za uvedbo potrebujete vlogo, kot je Cognitive Services Contributor.
- Dovoljenje za klic modela. Nismo mogli ugotoviti, katero vlogo za podatkovno ravnino zahteva Entra ID, zato vprašajte lastnika vira.
- Python 3 (preskusi brez povezave so bili izvedeni v različici 3.13).

## Nastavitev

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Nastavite te spremenljivke okolja. Beležnica jih prebere in jih nikoli ne izpiše.

| Spremenljivka | Pomen |
|---|---|
| `MAI_ENDPOINT` | Naslov vašega vira, na primer `https://<resource>.services.ai.azure.com` (brez poti na koncu) |
| `MAI_IMAGE_DEPLOYMENT` | Ime, ki ste ga določili za uvedbo. Privzete vrednosti ni. |
| `MAI_API_KEY` | Izbirno. Če ni nastavljeno, se koda namesto tega prijavi z Microsoft Entra ID. |

**Raje uporabite Entra ID.** Uporablja vašo lastno prijavo (na primer po izvedbi `az login`) in ni skrivnosti, ki bi lahko ušla. Ključ uporabite le, če je nujno; shranite ga v spremenljivko okolja in ga nikoli ne prilepite v beležnico ali objavite v repozitoriju.

## Zaženite praktično vajo

Odprite [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) in izvajajte celice eno za drugo. Vaja bo:

1. Vzpostavila povezavo in preverila vaše nastavitve, preden karkoli pošlje.
2. Ustvarila sliko skodelice.
3. Uredila to sliko.
4. S knjižnico Pillow narisala grobo skico in jo pretvorila v sliko.
5. Primerjala nejasen poziv z natančnim.
6. Prikazala, koliko proračuna vam je še ostalo.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) je majhen odjemalec, ki ga lahko preberete. Preveri velikosti slik **pred** pošiljanjem: vsaka stran mora imeti vsaj 768 slikovnih pik, skupno pa je privzeta omejitev 1.048.576 slikovnih pik (najstrožja dokumentirana omejitev, zato deluje povsod). Nekateri modeli dovoljujejo več; kartica modela MAI Image 2.7 navaja 4.194.304. Večje vrednosti lahko posredujete prek `Limits` če jih vaš model dovoljuje.

Za izvajanje preskusov brez povezave (ne potrebujete Azure):

```bash
python -m unittest discover -s tests -v
```

## Odgovorna raba slik

Modeli slik lahko še vedno ustvarijo škodljive ali nepoštene slike, tudi z Microsoftovimi varnostnimi filtri. Learn kot tvegana področja navaja nasilje, spolno vsebino, javne osebnosti in blagovne znamke.

- **Ne** ustvarjajte ali urejajte slik resničnih ljudi brez njihovega soglasja ali z namenom posnemanja določene osebe.
- **Ne** urejajte fotografij otrok. Privzeto je urejanje mladoletnikov v fotorealističnem slogu blokirano.
- **Ne** uporabljajte občutljivih osebnih podatkov v pozivih ali vhodnih slikah.
- Upodobljeni ljudje lahko odražajo pristranskost v učnih podatkih. Oglejte si celoten nabor, ne le ene slike.
- **Povejte, da je slika ustvarjena z umetno inteligenco** ko jo delite. V članku, ki smo ga prebrali, nismo našli opisa vgrajenih metapodatkov o izvoru ali vodnega žiga, zato ne predpostavljajte, da datoteka to pove sama.

Če filter zahtevo blokira, koda sproži napako `MAIContentFilterError`. Oblika dejanske napake ni dokumentirana, zato jo koda zazna tako, da pregleda sporočilo. To obravnavajte kot najboljšo oceno.

## Dodatno branje

- [Uvedba in uporaba modelov slik MAI v Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Urnik umika modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Vzorci Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (poiščite `mai-image` mape)
- Povezane lekcije: [GAN-i](../10-GANs/README.md) in [večmodalna omrežja](../../X-Extras/X1-MultiModal/README.md)

## Naloga

Opravite [nalogo](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->