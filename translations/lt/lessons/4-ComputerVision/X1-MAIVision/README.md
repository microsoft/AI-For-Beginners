# Pasirinktinai: vaizdų generavimas ir redagavimas naudojant MAI vaizdų modelį

> **Būsena: išbandyta realioje aplinkoje su vienu modeliu, taikant apribojimus.** 2026-12-11 d. `generate` ir `edit` operacijos, prisijungimas naudojant Microsoft Entra ID, dydžio patikros, vaizdų biudžetas ir klaidų pranešimai dėl netinkamo diegimo pavadinimo bei per didelio užklausų skaičiaus (429) buvo išbandyti su privačiu bandomuoju vieno MAI vaizdų modelio diegimu. Prisijungimas naudojant API raktą, turinio filtrų klaidos, peradresavimai, JPEG ir kelių vaizdų redagavimas bei didesni nei 1,048,576 pikselių vaizdai nebuvo **vykdyti** realiomis sąlygomis (tik kai kurie buvo išbandyti su vietiniu imitaciniu serveriu). Šis bandomasis modelis nebebus teikiamas nuo 2027-05-01, todėl neatitinka šio kurso šešių mėnesių taisyklės; šioje laboratorinėje užduotyje nenurodomas numatytasis modelis ir joks modelis nerekomenduojamas. Žr. [Prieš pradedant](#before-you-start).

Tai yra **pasirenkama** priglobta laboratorinė užduotis. Likusios vaizdų apdorojimo pamokos vykdomos jūsų kompiuteryje. Šioje užduotyje naudojamas debesyje veikiantis modelis, todėl reikia Azure paskyros ir įdiegto modelio, o už kiekvieną vaizdą mokama.

## Ko išmoksite

- Kaip paprašyti vaizdų modelio **generuoti** paveikslėlį pagal tekstą.
- Kaip paprašyti jo **redaguoti** jūsų pateiktą paveikslėlį.
- Kaip sumažinti laboratorinę užduotį ir jos kainą naudojant įtaisytą vaizdų biudžetą.
- Kaip atsakingai naudoti sugeneruotus vaizdus.

## Ką MAI vaizdų modeliai gali ir ko negali

MAI vaizdų modeliai priima **tekstą ir vaizdus, o pateikia vaizdą**. Jie kuria ir redaguoja paveikslėlius.

Jie **ne** žiūri į paveikslėlį ir nepasako, kas jame pavaizduota. Remiantis Microsoft Learn puslapiais, kuriuos peržiūrėjome 2026-12-11, nė vienas MAI modelis neatlieka vaizdų klasifikavimo, objektų aptikimo ar segmentavimo. Todėl šios skilties klasifikavimo, aptikimo ir segmentavimo pamokos lieka tokios, kokios yra. Šių pamokų tikslas – išmokti, kaip veikia tokie modeliai.

## Prieš pradedant

### Pirmiausia patikrinkite modelio gyvavimo ciklą

Modelių prieinamumas greitai keičiasi. **2026-12-11** radome štai ką:

| Modelių šeima | Ką nurodė Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Peržiūros versija, **nebeteikiamas nuo 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Išvardyti kaip visuotinai prieinami [nebeteikiamų modelių tvarkaraštyje](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ir jų teikimas nutraukiamas **2027-05-01**. Modelių [puslapyje](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) jie vadinami peržiūros versijomis. Čia Learn pateikia prieštaringą informaciją. |
| MAI-Image-2.7, 2.7-Flash | Peržiūros versija. Nebeteikiamų modelių tvarkaraštyje kol kas neįtraukti. |

Taigi **rašant šią pamoką nebuvo nė vieno MAI vaizdų modelio, kuris būtų ir visuotinai prieinamas, ir pakankamai toli nuo teikimo pabaigos** Atidarykite nebeteikiamų modelių tvarkaraštį, pasirinkite vis dar prieinamą modelį ir naudokite jo diegimo pavadinimą ten, kur šioje pamokoje nurodyta `<your-deployment-name>`. Tvarkaraštis yra patikimas informacijos šaltinis, o ne ši lentelė.

### Kaina

Kiekvienas vaizdas kainuoja. Negalėjome perskaityti dabartinės kainos (Azure kainodaros puslapis skaičius įkelia naudodamas scenarijus). Prieš pradėdami peržiūrėkite [Azure kainodaros puslapį](https://azure.microsoft.com/pricing/) . Microsoft pateiktame pavyzdyje nurodyta $0.05 už MAI-Image-2.5 vaizdą, tačiau šis modelis nebeteikiamas, tad nepasikliaukite šia kaina.

Užrašų knygelėje nustatyta **5 vaizdų** ir ji sustoja pasiekusi **10**. Biudžetą keiskite tik suprasdami kainą.

### Užklausų dažnio apribojimai

Naujoms paskyroms gali būti taikomi maži apribojimai. Learn nurodo, kad 2.6 modelių pirmos pakopos apribojimas yra 6 užklausos per minutę, o 2.5 modelių – 2 užklausos per minutę; nulinės pakopos (nemokamas) apribojimas yra 0. Jei gaunate klaidą „per daug užklausų“ (HTTP 429, kodas `RateLimitReached`), palaukite tiek laiko, kiek paslauga nurodo `retry-after-ms` antraštėje (pranešime jis nurodomas sekundėmis) ir bandykite dar kartą. Labai mažo pajėgumo diegimas dažnai pateikia šią klaidą net atliekant pavienes užklausas vieną po kitos. Kodas tyčia nebando pakartoti užklausos, kad niekada nemokėtumėte už paslėptą pakartotinį bandymą. Dėl 429 klaidos vaizdas nesukuriamas, todėl jis neįskaičiuojamas į vaizdų biudžetą.

Atliekant bandymą realioje aplinkoje pastebėti dar du dalykai: netinkamas diegimo pavadinimas pateikia HTTP 404 klaidą su kodu `DeploymentNotFound`, o redaguojant grąžinamas PNG, kurio dydis ne visada sutampa su įvesties vaizdo dydžiu (768 x 768 dydžio įvestis buvo grąžinta kaip 1024 x 1024 dydžio), todėl patikrinkite gauto vaizdo dydį, o ne manykite, kad jis toks pat kaip įvesties.

### Ko jums reikia

- Azure prenumeratos ir Microsoft Foundry ištekliaus.
- Įdiegto MAI vaizdų modelio. Diegimui reikia tokio vaidmens kaip Cognitive Services Contributor.
- Leidimo iškviesti modelį. Nepavyko rasti, kokio duomenų plokštumos vaidmens reikia prisijungiant naudojant Entra ID, todėl kreipkitės į ištekliaus savininką.
- Python 3 (neprisijungus atliekami testai buvo vykdyti naudojant 3.13).

## Sąranka

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Nustatykite šiuos aplinkos kintamuosius. Užrašų knygelė juos nuskaito ir niekada neišveda.

| Kintamasis | Reikšmė |
|---|---|
| `MAI_ENDPOINT` | Jūsų ištekliaus adresas, pvz., `https://<resource>.services.ai.azure.com` (be kelio pabaigoje) |
| `MAI_IMAGE_DEPLOYMENT` | Pavadinimas, kurį suteikėte savo diegimui. Numatytojo pavadinimo nėra. |
| `MAI_API_KEY` | Pasirenkama. Jei nenustatyta, kodas prisijungia naudodamas Microsoft Entra ID. |

**Pirmenybę teikite Entra ID.** Jis naudoja jūsų asmeninį prisijungimą (pavyzdžiui, po `az login`) ir nereikia jokios paslapties, kurią būtų galima atskleisti. Raktą naudokite tik tada, jei būtina, laikykite jį aplinkos kintamajame ir niekada neįklijuokite į užrašų knygelę ar kodo saugyklą.

## Laboratorinės užduoties vykdymas

Atidarykite [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) ir vykdykite po vieną langelį. Užrašų knygelė:

1. Prisijungs ir prieš ką nors siųsdama patikrins nustatymus.
2. Sugeneruos puodelio vaizdą.
3. Redaguos tą vaizdą.
4. Nupieš apytikslį eskizą naudodama Pillow ir pavers jį paveikslėliu.
5. Palygins neaiškią užklausą su konkrečia.
6. Parodys, kiek biudžeto liko.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) yra nedidelė kliento programa, kurios kodą galite perskaityti. Ji tikrina vaizdų dydžius **prieš** siunčiant: kiekviena kraštinė turi būti bent 768 pikselių, o iš viso – ne daugiau kaip 1,048,576 pikselių pagal numatytuosius nustatymus (tai griežčiausias dokumentuose nurodytas apribojimas, todėl jis veikia visur). Kai kurie modeliai leidžia daugiau; MAI Image 2.7 modelio kortelėje nurodyta 4,194,304. Galite perduoti didesnes reikšmes `Limits` jei jūsų modelis tai leidžia.

Norėdami vykdyti testus neprisijungę (Azure nereikia):

```bash
python -m unittest discover -s tests -v
```

## Atsakingas vaizdų naudojimas

Net ir taikant Microsoft saugos filtrus, vaizdų modeliai vis tiek gali sukurti žalingų ar šališkų paveikslėlių. Learn kaip rizikos sritis įvardija smurtą, seksualinį turinį, viešus asmenis ir prekių ženklus.

- **Negeneruokite** tikrų žmonių vaizdų ir jų neredaguokite be jų sutikimo, taip pat nekurkite imitacijų.
- **Neredaguokite** vaikų nuotraukų. Fotorealistinis nepilnamečių vaizdų redagavimas pagal numatytuosius nustatymus blokuojamas.
- **Nenaudokite** jautrių asmens duomenų kaip užklausų ar įvesties vaizdų.
- Sugeneruoti žmonių vaizdai gali atspindėti mokymo duomenų šališkumą. Peržiūrėkite visą rinkinį, o ne vieną paveikslėlį.
- **Nurodykite, kad vaizdas sugeneruotas dirbtiniu intelektu** kai juo dalijatės. Perskaitytame straipsnyje neradome informacijos apie įtaisytuosius kilmės duomenis ar vandenženklio metaduomenis, todėl nemanykite, kad pats failas tai nurodo.

Jei užklausą užblokuoja filtras, kodas iškelia `MAIContentFilterError`. Tikrasis klaidos formatas nėra dokumentuotas, todėl kodas ją aptinka ieškodamas pranešime. Laikykite tai apytiksliu sprendimu.

## Papildoma literatūra

- [MAI vaizdų modelių diegimas ir naudojimas Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Nebeteikiamų modelių tvarkaraštis](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI pavyzdžiai](https://github.com/microsoft-foundry/microsoft-ai-samples) (ieškokite `mai-image` aplankų)
- Susijusios pamokos: [GAN](../10-GANs/README.md) ir [Daugiarūšiai tinklai](../../X-Extras/X1-MultiModal/README.md)

## Užduotis

Atlikite [užduotį](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->