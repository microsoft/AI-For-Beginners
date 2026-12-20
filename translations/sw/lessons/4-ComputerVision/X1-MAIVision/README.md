# Hiari: Kuzalisha na kuhariri picha kwa kutumia modeli ya picha ya MAI

> **Hali: ilijaribiwa moja kwa moja kwenye modeli moja, kukiwa na vikwazo.** Mnamo 2026-12-11, `generate` na `edit` operesheni, kuingia kwa Microsoft Entra ID, ukaguzi wa ukubwa, bajeti ya picha na ujumbe wa hitilafu wa jina lisilo sahihi la deployment na wa maombi mengi kupita kiasi (429) vilijaribiwa dhidi ya deployment ya majaribio ya faragha ya modeli moja ya picha ya MAI. Kuingia kwa kutumia ufunguo wa API, hitilafu za kichujio cha maudhui, uelekezaji upya, uhariri wa JPEG na picha nyingi, na ukubwa unaozidi pikseli 1,048,576 **havikujaribiwa** moja kwa moja (baadhi tu vilijaribiwa dhidi ya seva bandia ya ndani). Modeli hiyo ya majaribio itastaafishwa tarehe 2027-05-01, kwa hivyo haikidhi sharti la miezi sita la kozi hii; maabara hii haitaji modeli yoyote chaguomsingi wala kuipendekeza. Tazama [Kabla hujaanza](#before-you-start).

Hii ni **hiari** maabara inayotumia huduma iliyopangishwa. Masomo mengine ya kuona yanaendeshwa kwenye kompyuta yako mwenyewe. Hili hutumia modeli iliyo kwenye wingu, kwa hivyo linahitaji akaunti ya Azure na modeli iliyosambazwa, na hugharimu pesa kwa kila picha.

## Utajifunza nini

- Jinsi ya kuiomba modeli ya picha **izalishe** picha kutokana na maandishi.
- Jinsi ya kuiomba **ihariri** picha unayoipa.
- Jinsi ya kudhibiti maabara iwe ndogo na ya gharama nafuu kwa kutumia bajeti ya picha iliyojengewa ndani.
- Jinsi ya kutumia picha zilizozalishwa kwa uwajibikaji.

## Modeli za picha za MAI zinaweza na haziwezi kufanya nini

Modeli za picha za MAI hupokea **maandishi na picha, kisha hutoa picha**. Huzalisha na kuhariri picha.

Hazifanyi **hivyo** hazichunguzi picha na kukuambia kilichomo ndani yake. Kwa mujibu wa kurasa za Microsoft Learn tulizokagua mnamo 2026-12-11, hakuna modeli ya MAI inayofanya uainishaji wa picha, utambuzi wa vitu au ugawaji wa picha. Ndiyo maana masomo ya uainishaji, utambuzi na ugawaji katika sehemu hii yanaendelea kama yalivyo. Lengo la masomo hayo ni kujifunza jinsi modeli hizo zinavyofanya kazi.

## Kabla hujaanza

### Kagua kwanza mzunguko wa maisha wa modeli

Upatikanaji wa modeli hubadilika haraka. Mnamo **2026-12-11** tulipata haya:

| Familia ya modeli | Yaliyosemwa na Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Onyesho la kukagua, **yastaafishwa 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Zimeorodheshwa kuwa GA kwenye [ratiba ya kustaafishwa](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) zitastaafishwa tarehe **2027-05-01**. Ukurasa wa [modeli](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) unaziita Onyesho la kukagua. Learn inajipinga hapa. |
| MAI-Image-2.7, 2.7-Flash | Onyesho la kukagua. Bado hazijaorodheshwa kwenye ratiba ya kustaafishwa. |

Kwa hiyo **hakuna modeli ya picha ya MAI iliyokuwa inapatikana kwa jumla na pia ikiwa mbali vya kutosha na kustaafishwa** wakati somo hili lilipoandikwa. Fungua ratiba ya kustaafishwa, chagua modeli ambayo bado inapatikana, kisha tumia jina lake la deployment mahali ambapo somo hili linasema `<your-deployment-name>`. Ratiba ndiyo chanzo cha kuaminika, si jedwali hili.

### Gharama

Kila picha hugharimu pesa. Hatukuweza kusoma bei za sasa kwa sababu (ukurasa wa bei za Azure hupakia nambari zake kwa kutumia hati za programu). Kagua [ukurasa wa bei za Azure](https://azure.microsoft.com/pricing/) kabla hujaanza. Mfano kutoka Microsoft ulionyesha $0.05 kwa kila picha ya MAI-Image-2.5, ambayo imestaafishwa, kwa hivyo usiitegemee.

Daftari hutumia **picha 5** na husimama kwenye **10**. Badilisha bajeti ikiwa tu unaelewa gharama.

### Vikomo vya kasi ya maombi

Akaunti mpya zinaweza kukumbana na vikomo vya chini. Learn inaorodhesha maombi 6 kwa dakika kwa tier 1 ya modeli za 2.6 na maombi 2 kwa dakika kwa modeli za 2.5, huku tier 0 (ya bila malipo) ikiwa na 0. Ukipata hitilafu ya "maombi mengi kupita kiasi" (HTTP 429, msimbo `RateLimitReached`), subiri kwa muda ulioonyeshwa na huduma kwenye `retry-after-ms` kichwa (ujumbe huonyesha muda huo kwa sekunde) kisha ujaribu tena. Deployment yenye uwezo mdogo sana hutoa hitilafu hii mara nyingi, hata kwa maombi moja baada ya jingine. Kwa makusudi, msimbo haujaribu tena kwa niaba yako, ili usilipe kamwe kwa jaribio la pili lililofichwa. Hitilafu ya 429 haikuzalisha picha, kwa hivyo haihesabiwi kwenye bajeti yako ya picha.

Mambo mengine mawili yaliyoonekana kwenye jaribio la moja kwa moja: jina lisilo sahihi la deployment hutoa HTTP 404 yenye msimbo `DeploymentNotFound`, na uhariri hurejesha PNG ambayo ukubwa wake si sawa kila wakati na wa picha ya ingizo (picha ya ingizo ya pikseli 768 x 768 ilirejeshwa ikiwa na pikseli 1024 x 1024), kwa hivyo soma ukubwa wa matokeo badala ya kudhani.

### Unachohitaji

- Usajili wa Azure na rasilimali ya Microsoft Foundry.
- Modeli ya picha ya MAI iliyosambazwa. Usambazaji unahitaji jukumu kama vile Cognitive Services Contributor.
- Ruhusa ya kuita modeli. Hatukuweza kubaini ni jukumu gani la data plane linalohitajika na Entra ID, kwa hivyo muulize mmiliki wa rasilimali.
- Python 3 (majaribio ya nje ya mtandao yaliendeshwa kwenye 3.13).

## Usanidi

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Weka vigeu hivi vya mazingira. Daftari huvisoma na havichapishi kamwe.

| Kigeu | Maana |
|---|---|
| `MAI_ENDPOINT` | Anwani ya rasilimali yako, kama vile `https://<resource>.services.ai.azure.com` (bila njia mwishoni) |
| `MAI_IMAGE_DEPLOYMENT` | Jina ulilolipa deployment yako. Hakuna chaguomsingi. |
| `MAI_API_KEY` | Hiari. Lisipowekwa, msimbo huingia kwa kutumia Microsoft Entra ID badala yake. |

**Pendelea Entra ID.** Hutumia akaunti yako mwenyewe ya kuingia (kwa mfano, baada ya `az login`) na hakuna siri inayoweza kuvuja. Tumia ufunguo ikiwa tu ni lazima, uhifadhi kwenye kigeu cha mazingira, na usiubandike kamwe kwenye daftari wala kuuweka kwenye commit.

## Endesha maabara

Fungua [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) na uendeshe kila kisanduku kimoja baada ya kingine. Itafanya yafuatayo:

1. Kuunganisha na kukagua mipangilio yako kabla ya kutuma chochote.
2. Kuzalisha picha ya kikombe.
3. Kuhariri picha hiyo.
4. Kuchora mchoro wa haraka kwa kutumia Pillow na kuugeuza kuwa picha.
5. Kulinganisha agizo lisilo wazi na agizo mahususi.
6. Kuonyesha kiasi cha bajeti yako kilichobaki.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) ni programu ndogo ya mteja unayoweza kuisoma. Hukagua ukubwa wa picha **kabla ya** kutuma: kila upande una angalau pikseli 768, na jumla isiyozidi pikseli 1,048,576 kwa chaguomsingi (kikomo kikali zaidi kilichoandikwa, kwa hivyo hufanya kazi kila mahali). Baadhi ya modeli huruhusu zaidi; kadi ya modeli ya MAI Image 2.7 inataja 4,194,304. Unaweza kupitisha thamani kubwa zaidi `Limits` ikiwa modeli yako inaruhusu.

Kuendesha majaribio ya nje ya mtandao (hakuhitaji Azure):

```bash
python -m unittest discover -s tests -v
```

## Tumia picha kwa uwajibikaji

Modeli za picha bado zinaweza kutoa picha zenye madhara au zisizo za haki hata zikitumia vichujio vya usalama vya Microsoft. Learn inataja vurugu, maudhui ya kingono, watu mashuhuri na chapa za biashara kuwa maeneo ya hatari.

- **Usi** zalishie au kuhariri picha za watu halisi bila ridhaa yao, wala kwa lengo la kumwiga mtu.
- **Usi** hariri picha za watoto. Uhariri wa picha za watoto unaoonekana halisi huzuiwa kwa chaguomsingi.
- **Usi** tumia data nyeti ya kibinafsi kama maagizo au picha za ingizo.
- Watu wanaozalishwa wanaweza kuakisi upendeleo uliopo kwenye data ya mafunzo. Kagua mkusanyiko mzima, si picha moja tu.
- **Sema kuwa picha imetengenezwa na AI** unaposhiriki picha. Hatukupata maelezo kuhusu metadata ya asili au alama-maji iliyojengewa ndani katika makala tuliyosoma, kwa hivyo usidhani kwamba faili yenyewe inasema hivyo.

Ombi likizuiwa na kichujio, msimbo hutupa `MAIContentFilterError`. Muundo halisi wa hitilafu haujaandikwa, kwa hivyo msimbo huitambua kwa kuchunguza ujumbe. Chukulia hili kuwa ni kadirio tu.

## Marejeo zaidi

- [Sambaza na utumie modeli za picha za MAI katika Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Ratiba ya kustaafishwa kwa modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Sampuli za Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (tafuta `mai-image` folda)
- Masomo yanayohusiana: [GANs](../10-GANs/README.md) na [Mitandao ya namna nyingi](../../X-Extras/X1-MultiModal/README.md)

## Zoezi

Fanya [zoezi](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->