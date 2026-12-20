# Valikuline: piltide loomine ja redigeerimine MAI pildimudeliga

> **Olek: ühte mudelit testiti päriskeskkonnas, kuid piirangutega.** Kuupäeval 2026-12-11 testiti `generate` ja `edit` toiminguid, Microsoft Entra ID-ga sisselogimist, suurusekontrolle, pildieelarvet ning vale juurutusnime ja liigsete päringute veateateid (429) ei testitud ühe MAI pildimudeli privaatses testjuurutuses päriskeskkonnas. API-võtmega sisselogimist, sisufiltri tõrkeid, ümbersuunamisi, JPEG-faile ja mitme pildiga redigeerimist ning suurusi üle 1 048 576 piksli **ei** testitud päriskeskkonnas (testiti vaid mõnda neist kohaliku võltsserveri vastu). Testmudeli kasutus lõpeb 2027-05-01, seega ei vasta see kursuse kuue kuu reeglile; selles laboris ei nimetata vaikemudelit ega soovitata ühtegi mudelit. Vaata [Enne alustamist](#before-you-start).

See on **valikuline** pilveteenusel põhinev labor. Ülejäänud nägemisõppe tunnid toimuvad sinu arvutis. See labor kasutab pilves asuvat mudelit, seega on vaja Azure'i kontot ja juurutatud mudelit ning iga pildi eest tuleb maksta.

## Mida õpid

- Kuidas paluda pildimudelil teksti põhjal pilti **luua** .
- Kuidas paluda sellel sinu antud pilti **redigeerida** .
- Kuidas hoida labor väikese ja odavana sisseehitatud pildieelarve abil.
- Kuidas kasutada loodud pilte vastutustundlikult.

## Mida MAI pildimudelid suudavad ja mida mitte

MAI pildimudelid võtavad sisendiks **teksti ja pilte ning väljastavad pildi**. Need loovad ja redigeerivad pilte.

Need **ei** vaata pilti ja ütle, mida sellel näha on. Meie 2026-12-11 kontrollitud Microsoft Learn lehtede põhjal ei tee ükski MAI mudel piltide klassifitseerimist, objektituvastust ega segmenteerimist. Seepärast jäävad selle jaotise klassifitseerimise, tuvastamise ja segmenteerimise õppetunnid senisele kujule. Nende õppetundide eesmärk ongi õppida, kuidas need mudelid töötavad.

## Enne alustamist

### Kontrolli esmalt mudeli elutsüklit

Mudelite saadavus muutub kiiresti. Kuupäeval **2026-12-11** leidsime järgmise teabe:

| Mudeliperekond | Microsoft Learnis kirjas olnud teave |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Eelversioon, **kasutus lõppes 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | GA-na loetletud [kasutuselt kõrvaldamise ajakavas](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kasutuselt kõrvaldamise kuupäevaga **2027-05-01**. Lehel [mudelite leht](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) on nende olekuks märgitud eelversioon. Learn on siin iseendaga vastuolus. |
| MAI-Image-2.7, 2.7-Flash | Eelversioon. Kasutuselt kõrvaldamise ajakavas veel kirjet pole. |

Seega **polnud selle õppetunni kirjutamise ajal ükski MAI pildimudel korraga üldiselt saadaval ja piisavalt kaua kasutusel püsimiseks turvaline** Ava kasutuselt kõrvaldamise ajakava, vali mudel, mis on endiselt saadaval, ja kasuta selle juurutusnime seal, kus selles õppetunnis on kirjas `<your-deployment-name>`. Ajakava on tõeallikas, mitte see tabel.

### Maksumus

Iga pilt maksab raha. Me ei saanud praegust hinda lugeda, sest (Azure'i hinnaleht laadib hinnad skriptidega). Kontrolli [Azure'i hinnalehte](https://azure.microsoft.com/pricing/) enne alustamist. Microsofti näites oli hind $0.05 pildi kohta mudeliga MAI-Image-2.5, mille kasutus on lõppenud, seega ära sellele hinda lootes tegutse.

Märkmik kasutab **5 pilti** ja peatub piiril **10**. Muuda eelarvet ainult siis, kui mõistad sellega kaasnevaid kulusid.

### Päringupiirangud

Uute kontode päringupiirangud võivad olla madalad. Learni andmetel on 2.6 mudelite 1. taseme piirang 6 päringut minutis ja 2.5 mudelitel 2 päringut minutis; 0. tasemel (tasuta) on piirang 0. Kui saad veateate „liiga palju päringuid“ (HTTP 429, kood `RateLimitReached`), oota teenuse vastuses päises märgitud aeg `retry-after-ms` päises (teates kuvatakse see sekundites) ja proovi uuesti. Väga väikese võimsusega juurutus annab seda viga sageli isegi siis, kui üksikpäringud tehakse järjest. Kood ei proovi meelega automaatselt uuesti, et sa ei maksaks kunagi varjatud korduspäringu eest. 429 ei loonud pilti, seega seda ei arvestata sinu pildieelarve hulka.

Reaalajas testi käigus ilmnes veel kaks asja: vale juurutusnimi annab HTTP 404 veakoodiga `DeploymentNotFound`ning redigeerimine tagastab PNG-faili, mille suurus ei pruugi olla sama mis sisendpildil (sisendpilt suurusega 768 x 768 tagastati suurusega 1024 x 1024), seega kontrolli tulemuse suurust, mitte ära eelda, et see vastab sisendi suurusele.

### Mida vajad

- Azure'i tellimust ja Microsoft Foundry ressurssi.
- Juurutatud MAI pildimudelit. Juurutamiseks on vaja rolli, näiteks Cognitive Services Contributor.
- Luba mudelile päringute tegemiseks. Me ei leidnud, millist andmetasandi rolli Entra ID vajab, seega küsi ressursi omanikult.
- Python 3 (võrguühenduseta testid tehti versiooniga 3.13).

## Seadistamine

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Määra need keskkonnamuutujad. Märkmik loeb need sisse ega kuva neid kunagi.

| Muutuja | Tähendus |
|---|---|
| `MAI_ENDPOINT` | Sinu ressursi aadress, näiteks `https://<resource>.services.ai.azure.com` (lõpus pole teed) |
| `MAI_IMAGE_DEPLOYMENT` | Juurutusele antud nimi. Vaikimisi nime pole. |
| `MAI_API_KEY` | Valikuline. Kui see pole määratud, logib kood sisse Microsoft Entra ID abil. |

**Eelista Entra ID-d.** See kasutab sinu enda sisselogimist (näiteks pärast käsu `az login`) käivitamist; nii pole saladust, mis võiks lekkida. Kasuta võtit ainult vajaduse korral, hoia seda keskkonnamuutujas ning ära kunagi kleebi seda märkmikku ega lisa versioonihaldusse.

## Labori käivitamine

Ava fail [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) ja käivita lahtrid ükshaaval. See teeb järgmist:

1. Loob ühenduse ja kontrollib enne millegi saatmist sinu seadeid.
2. Loob kruusist pildi.
3. Redigeerib seda pilti.
4. Joonistab Pillow abil ligikaudse visandi ja muudab selle pildiks.
5. Võrdleb ebamäärast ja konkreetset viipa.
6. Näitab, kui palju eelarvest on alles.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) on väike klient, mille koodi saad lugeda. See kontrollib pildi suurust **enne** saatmist: kummagi külje pikkus peab olema vähemalt 768 pikslit ja pildi kogusuurus vaikimisi kuni 1 048 576 pikslit (kõige rangem dokumenteeritud piirang, nii et see töötab kõikjal). Mõni mudel lubab suuremaid pilte; MAI Image 2.7 mudelikaardil on piiriks märgitud 4 194 304. Kui sinu mudel seda lubab, saad edastada suuremad väärtused `Limits` .

Võrguühenduseta testide käivitamiseks (pole Azure'i vaja):

```bash
python -m unittest discover -s tests -v
```

## Kasuta pilte vastutustundlikult

Pildimudelid võivad ka Microsofti turvafiltritest hoolimata luua kahjulikke või ebaõiglasi pilte. Learn nimetab riskivaldkondadena vägivalda, seksuaalset sisu, avaliku elu tegelasi ja kaubamärke.

- **Ära** loo ega redigeeri päris inimeste pilte ilma nende nõusolekuta ega kasuta neid kellegi jäljendamiseks.
- **Ära** redigeeri laste fotosid. Alaealiste fotorealistlik redigeerimine on vaikimisi blokeeritud.
- **Ära** kasuta viipades ega sisendpiltides tundlikke isikuandmeid.
- Loodud inimesed võivad peegeldada treeningandmetes esinevaid kallutatusi. Vaata kogu pildikogu, mitte ainult üht pilti.
- **Ütle, et pilt on tehisintellekti loodud** kui seda jagad. Loetud artiklis ei kirjeldatud sisseehitatud päritoluandmeid ega vesimärgi metaandmeid, seega ära eelda, et fail ise seda teavet sisaldab.

Kui filter päringu blokeerib, annab kood veateate `MAIContentFilterError`. Tegeliku vea vormingut pole dokumenteeritud, seega tuvastab kood selle veateate sisu põhjal. Käsitle seda parima võimaliku oletusena.

## Lisalugemist

- [MAI pildimudelite juurutamine ja kasutamine Microsoft Foundrys](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI näited](https://github.com/microsoft-foundry/microsoft-ai-samples) (otsi `mai-image` kaustu)
- Seotud õppetunnid: [GAN-id](../10-GANs/README.md) ja [multimodaalsed võrgud](../../X-Extras/X1-MultiModal/README.md)

## Ülesanne

Tee [ülesanne](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->