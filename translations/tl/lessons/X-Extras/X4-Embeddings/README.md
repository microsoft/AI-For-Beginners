# Paghahambing ng mga Embedding gamit ang Lokal na Modelo

Maligayang pagdating! Ang opsyonal na karagdagang araling ito ay kaugnay ng [aralin 14, Mga Embedding](../../5-NLP/14-Embeddings/README.md). Hinahayaan ka nitong subukan ang isang **embedding model** (isang modelong ginagawang listahan ng mga numero ang isang pangungusap) sa sarili mong computer, gamit ang Foundry Local. Hindi kailangan ng account, key o bayad para sa kinakailangang paraan, at walang mada-download na modelo hangga't hindi mo ito sinasang-ayunan.

Paghahambingin mo ang dalawang paraan ng pagsukat kung gaano magkatulad ang dalawang pangungusap. Ang una ay isang payak na **bag of words** na nagbibilang lamang ng magkakaparehong salita. Ang ikalawa ay isang tunay na embedding model. Pareho silang susukatin gamit ang 20 kathang-isip na tanong para sa suporta sa kurso, para makita mo mismo kung saan nagkakamali ang bawat isa.

Walang ibang aralin na nakadepende rito, kaya puwede mo itong laktawan ngayon at balikan anumang oras.

## Mga Matututuhan Mo

* Paano gawing mga vector ang teksto gamit ang lokal na embedding model, at kung ano ang hitsura ng vector na may 1024 numero
* Paano sukatin ang pagkakatulad ng dalawang teksto gamit ang **cosine similarity**
* Paano bumuo ng baseline na bag-of-words sa ilang linya ng Python, para may mapagkumparahan ang embedding model
* Paano sukatin ang isang paraan gamit ang **pinakamalapit na kapitbahay, pag-iwan ng isa**, at kung bakit kailangan ng sukat ang *denominator* (“15 sa 20,” hindi basta porsiyento lamang)
* Paano suriin nang mano-mano ang isang maling sagot at tukuyin kung sino ang nagkamali: ang paraan, ang label o ang data

## Ilang Salita

| Salita | Kahulugan dito |
|---|---|
| embedding | listahan ng mga numerong kumakatawan sa kahulugan ng teksto, na ginawa ng isang modelo |
| vector | anumang listahan ng mga numero; dito, 1024 numero para sa embedding at 232 bilang ng salita para sa bag of words |
| cosine similarity | numerong mula -1 hanggang 1 na sumusukat kung gaano magkatulad ang direksiyon ng dalawang vector; habang mas mataas, mas magkahawig |
| bag of words | pagbibilang kung ilang beses lumilitaw ang bawat salita, nang hindi isinasaalang-alang ang pagkakasunod-sunod |
| pinakamalapit na kapitbahay | pinakakatulad na *iba pang* item |
| pag-iwan ng isa | ikinukumpara ang bawat tanong sa 19 na iba pa, hindi kailanman sa sarili nito |
| gold label | sagot na itinakda naming tama bago makita ng anumang paraan ang tanong |
| denominator | kabuuang bilang na pinagbabatayan ng sukat: sa “15 sa 20,” ang denominator ay 20 |
| alias | maikling pangalan ng isang modelo sa katalogo ng Foundry Local |

## Bago Ka Magsimula

| Mga kailangan mo | Mga detalye |
|---|---|
| Python | 3.11 hanggang 3.14, ang saklaw na itinakda ng naka-pin na SDK |
| Espasyo sa disk | humigit-kumulang 300 MB para sa mga Python package, dagdag ang 495 MB para i-download ang modelo (gumamit ito ng 511 MB sa disk sa aming pagsubok) |
| Memorya | gumamit ang script ng humigit-kumulang 1.6 GB sa pinakamataas na paggamit nito sa aming pagsubok (1556 MB) |
| Oras | maglaan ng ilang minuto. Sa aming mga pagsubok, umabot ng 32 hanggang 53 segundo ang pag-embed sa 36 na pangungusap gamit ang CPU, at 37 hanggang 58 segundo ang buong script kapag na-download na ang modelo |
| Account, key o bayad | wala |
| Sinubukan sa | laptop na Windows 11 x64, na pinatakbo ang modelo sa CPU (tingnan ang Mga Pagkakaiba ng Platform) |

Kung hindi mo pa naihahanda ang Python para sa kurso, magsimula sa [Paano patakbuhin ang code](../../0-course-setup/how-to-run.md).

## Pag-install

Magbukas ng terminal sa folder na ito (`lessons/X-Extras/X4-Embeddings`) at gumawa ng **virtual environment**, pribadong folder para sa mga package.

Sa Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Sa macOS o Linux (mga utos para sa Windows lamang ang sinubukan namin):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` ay may iisang linya: `foundry-local-sdk==2.4.1; python_version < "3.15"`. Ang `==` ay sadyang nagtatakda ng iisang bersyon: iyon ang bersyong sinubukan namin, at [aralin X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) ang nagpapaliwanag kung bakit hindi awtomatikong mas mahusay ang mas bago. Hindi namin sinubukan ang lab na ito sa SDK 2.5.0. Pinipigilan ng marker na `python_version < "3.15"` patakbuhin ang pip sa Python na hindi sinusuportahan ng SDK, at pagkatapos ay humihinto ang script at nagpapakita ng malinaw na mensahe. Ang package ay `foundry-local-sdk`; ibang bagay ang package na tinatawag na `foundry-local` .

## Suriin Muna Bago Mag-download

Malaking file ang isang modelo, kaya hindi kailanman dina-download ng lab na ito ang modelo nang hindi mo nalalaman. Tingnan muna kung ano ang nasa katalogo mo (wala itong dina-download):

```powershell
python 01_compare_embeddings.py --list
```

*Halimbawang pagpapatakbo noong 2026-12-12, laptop na Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Gamitin ang mas maliit na modelo. Mahigit sampung beses na mas malaki ang 8b model, at hindi namin ito pinatakbo. Sadyang walang default na alias: ikaw ang pipili ng modelo.

Pagkatapos, patakbuhin ang script gamit ang alias. Kung wala ang modelo at hindi ka pumayag, ipi-print nito ang mga detalye, sasabihing walang na-download, at hihinto sa exit code 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Para pumayag, idagdag ang flag. Isang beses lang magaganap ang pag-download:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Paalala tungkol sa pagsusuri ng mga modelo sa kurso

May [paunang pagsusuri ng modelo](../../../etc/model-preflight/README.md) ang kurso na sumusuri sa isang modelo bago ito gamitin ng aralin. Para sa `qwen3-embedding-0.6b` tinanggap nito ang mga detalye ng katalogo (variant na CPU, 495 MB, `apache-2.0`, pampublikong pinagmulan), pero ang mga live na probe nito ay nakakasubok lamang ng chat model o tool-calling model. Hindi nito nasubukan ang isang embedding model, at hindi rin ito kailanman nagda-download. Kaya ang mismong lab ang live na pagsusuri para sa araling ito: tumatanggi ang script na ito sa modelong hindi `embeddings` o ang lisensiya ay hindi `apache-2.0` o `mit`, at isang beses namin itong pinatakbo gamit ang aktuwal na modelo (tingnan ang Mga Sinubukan Namin).

## Hakbang 1: Manghula Muna

Buksan ang `support_questions.json`. Mayroon itong 20 kathang-isip na tanong, bawat isa ay may gold label: `setup`, `notebook`, `concept`, `ethics` o `other`. Halimbawa, ang “Ano ang pagkakaiba ng overfitting at underfitting?” ay `concept`.

Bago ka magpatakbo ng anuman, isulat ang hula mo: sa 20 tanong, ilan ang magkakaroon ng pinakamalapit na kapitbahay na may *parehong* label para sa bag of words at sa embedding model? Pagkatapos, patakbuhin ang lab at paghambingin ang mga resulta.

## Hakbang 2: Patakbuhin Ito

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Limang bagay ang ginagawa ng script, sa ganitong pagkakasunod-sunod:

1. ini-print ang mga detalye ng modelo at sinusuri ang mga ito;
2. ini-embed ang 20 tanong at 16 na pangungusap mula sa `pairs.json` sa iisang kahilingan, at ini-print ang hugis at tagal;
3. bumubuo ng bag-of-words vector para sa parehong mga teksto (bokabularyong may 232 salita);
4. hinahanap ang pinakakatulad na *iba pang* tanong para sa bawat tanong gamit ang bawat paraan, at sinusuri ang mga gold label;
5. ini-print ang sukat ng bawat paraan, ang talahanayan ng mga pares, at ang mga tanong na dapat suriin.

Mga kapaki-pakinabang na opsyon: `--limit 10` unang 10 tanong lamang ang ginagamit (kaya ang sukat ay mula sa 10), at `--results-json out.json` sine-save ang mga sukat at tagal, nang hindi isinasama ang mga vector.

*Halimbawang pagpapatakbo (sipì), laptop na Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Sa apat na pagpapatakbo sa iisang computer, pareho ang dalawang sukat (7 sa 20 at 15 sa 20); oras lamang ang nagbago. Isa itong **munting** eksperimento: tingnan ang Mga Tapat na Limitasyon.

## Hakbang 3: Pareho ba ang Kahulugan o ang mga Salita?

`pairs.json` ay may 8 kathang-isip na pares ng pangungusap. Magkakapareho ang kahulugan ng apat, pero kakaunti ang magkaparehong salita (`same_meaning`), at magkapareho ang mga salita ng apat pa, pero hindi ang kahulugan (`shared_words`). Ini-print ng script ang cosine similarity ng bawat pares para sa parehong paraan:

| Pares | Uri | Bag of words | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Para sa apat na `same_meaning` pares, bawat pagkakataon ay nagbigay ng embedding ng mas mataas na halaga kaysa sa bag of words. Para sa p05 at p06, mas mataas ang halagang ibinigay ng bag of words, kahit magkaiba ang mga kahulugan. Suriing mabuti ang p07 at p08: binigyan ng embedding ang p07 ng 0.964, na mataas para sa pares na nilagyan namin ng label na *hindi* magkapareho ang kahulugan. Dapat suriin ang resultang ito, hindi itago: buksan ang `pairs.json` at alamin kung ang pares, ang label namin o ang modelo ang may mali. Tandaan din na magkaiba ang saklaw ng mga halaga ng cosine similarity ng iba’t ibang modelo, kaya hindi magkapareho ang kahulugan ng 0.6 mula sa isang modelo at 0.6 mula sa iba.

## Hakbang 4: Suriin nang Mano-mano ang Isang Pagkakamali

Sa aming pagsubok, nagkaroon ng 5 pagkakamali ang embedding method: q03↔q04, q06, q08 at q10. Halimbawa, ang q03 (“Ano ang pagkakaiba ng overfitting at underfitting?”, gold `concept`) ay may q04 (“Paano maaaring magdulot ng hindi patas na resulta ang training set na kulang ang representasyon ng ilang grupo?”, gold `ethics`) bilang pinakamalapit na kapitbahay nito, na may cosine na 0.581, at q03 naman ang pinakamalapit na kapitbahay ng q04. Parehong tungkol sa kung paano natututo ang isang modelo mula sa data ang mga tanong, kaya maaaring pagtalunan ng mambabasa ang mga label.

Pumili ng isang sarili mong pagkakamali at magtanong ng tatlong bagay: mali ba ang *modelo* , mapagtatalunan ba ang *label* , o napakaliit ba ng *data* para makahanap ang paraan ng mas mahusay na kapitbahay? Sumulat ng isang pangungusap para sa bawat isa. Ang una lamang ang pagkakamali ng modelo.

## Paano Unawain ang Output

* **Ang sukat ay bilang na hinati sa isang denominator.** Ang “15 sa 20” ay nangangahulugang 15 sa 20 tanong ang nagkaroon ng pinakamalapit na kapitbahay na may kaparehong label.
* **Ipinapakita ng bawat `ERR` row** ang tanong, ang pinakamalapit na kapitbahay nito at ang cosine. Suriin ang gold label ng kapitbahay.
* **Sadyang nagtatapos ang script sa isang babala:** iisang pagpapatakbo lamang ito sa napakaliit na set, at hindi nito ipinapakita kung aling paraan ang mas mahusay.

## Mga Pagsasanay

1. **Baguhin ang bokabularyo.** Sa `embedding_tools.py`, hanapin ang `tokenize` at baguhin ito para alisin ang mga salitang `the`, `a`, `is`, `how` at `i`. Patakbuhin ang mga offline na pagsubok, saka ang lab. Nagbago ba ang sukat ng bag-of-words? Iulat ito kasama ang denominator nito.
2. **Sumulat ng bagong pares.** Magdagdag ng ikasiyam na pares sa `pairs.json` na inaasahan mong magkakamalian ang bag of words at masasagot nang tama ng embedding. Patakbuhin ang lab. Tama ba ang hula mo?
3. **Baguhin ang label.** Kopyahin ang `support_questions.json` sa bagong file, baguhin ang isang gold label na sa palagay mo ay mapagtatalunan, at patakbuhin gamit ang `--questions your-file.json`. Paano nagbago ang sukat, at ano ang ipinapakita nito tungkol sa sukat na batay sa 20 item?
4. **Gamitin ang `--limit`.** Patakbuhin gamit ang `--limit 10`. Bakit hindi maihahambing ang sukat mula sa 10 sa sukat mula sa 20?
5. **Subukan ang ibang modelo.** Kung may 5773 MB kang espasyo sa disk, patakbuhin ang `--list` at pagkatapos ay ang 8b alias gamit ang `--consent-download`. Paghambingin ang *mga uri* ng mga pagkakamali. Huwag kailanman paghambingin ang vector mula sa isang modelo sa vector mula sa iba.

## Mga Tapat na Limitasyon

* **Napakakaunti ng 20 tanong para sa isang benchmark.** Ang isang sagot na nadagdag o nabawas ay nagpapabago sa sukat nang 5 puntos-porsiyento. Ang mga tanong ay isinulat ng mga mismong awtor ng mga label.
* **Walang napapatunayan tungkol sa kung aling paraan ang mas mahusay sa iisang pagpapatakbo.** Para lamang sa modelong ito, data na ito at computer na ito ang resulta.
* **Ang bag of words dito ang pinakasimpleng posibleng baseline.** Maaaring mas mahusay ang isang (halimbawa, yaong nagbibigay ng timbang sa mga bihirang salita) , at wala kaming sinubukan nito.
* **Hindi maihahambing ang mga vector mula sa magkakaibang modelo** sa isa’t isa, dahil magkaiba ang kahulugan ng mga numero.
* **Mga kathang-isip na datos lamang.** Huwag mag-paste ng mga tunay na mensahe ng mga mag-aaral o anumang kumpidensiyal na impormasyon sa isang modelo maliban kung may karapatan kang gawin iyon. Nananatili sa iyong computer ang mga prompt, dahil walang network call ang script para mag-embed ng teksto. Gumagamit ng network ang pag-download ng modelo, at maaaring makipag-ugnayan pa rin sa network ang SDK para sa sarili nitong mga bahagi. Hindi namin sinuri ang trapiko sa network.
* **Suriin ang lisensya.** Tumatanggap lamang ang lab ng mga modelong nakasaad sa metadata na `apache-2.0` o `mit`. Pahayag lamang ng publisher ang metadata.

## Gastos at Kaligtasan

| Aytem | Ano ang aasahan |
|---|---|
| Gastos | wala. Walang account, key, o naka-host na serbisyo |
| Pag-download | isang beses, humigit-kumulang 495 MB para sa `qwen3-embedding-0.6b` (humigit-kumulang 511 MB sa disk sa aming pagsubok) |
| Memorya | humigit-kumulang 1.6 GB sa pinakamataas na paggamit sa aming pagsubok |
| Oras ng CPU | 32 hanggang 53 segundo para mag-embed ng 36 na pangungusap sa aming apat na pagsubok |
| Lokasyon ng pag-iimbak ng modelo | sa isang cache folder na ipinangalan sa lab: `.ai-for-beginners-x4` sa iyong user folder, kapag hindi ka nagpasa ng `--cache-dir` |
| Paano ito burahin | isara ang anumang program na gumagamit nito, saka burahin ang folder na iyon. Sa Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. Sa macOS o Linux: `rm -rf ~/.ai-for-beginners-x4`. Suriin muna ang path, dahil hindi na maibabalik ang pagbura |

## Pag-troubleshoot

| Ang nakikita mo | Bakit ito nangyayari | Ano ang gagawin |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` O ipinapakita ng pip ang `Ignoring foundry-local-sdk: markers ...` | Mas bago ang bersyon ng Python mo kaysa sa sinusuportahan ng SDK | Gumawa ng virtual environment gamit ang Python 3.11 hanggang 3.14 at muling mag-install |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Wala ang SDK sa environment na nagpapatakbo ng script | I-install ang mga requirement sa environment na iyon |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Mali ang baybay ng alias, o hindi ito nakalista sa iyong katalogo | Patakbuhin ang `--list` at kopyahin ang isang alias mula roon. Walang na-download |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Hakbang ito ng pahintulot, hindi isang error | Sumang-ayon gamit ang `--consent-download` |
| `cached: False` kahit na na-download mo na ang modelo | Ibang folder ang hinanap ng SDK | Idagdag ang `--cache-dir <folder with your downloaded models>` |
| Umaabot nang isang minuto o higit pa ang pagtakbo | Mabagal ang pag-embed sa CPU, at mas bumabagal pa kapag abala ang computer | Maghintay at isara ang mga program na hindi mo kailangan |
| Iba ang mga score mo sa mga halimbawa | Ibang bersyon ng SDK, mga file ng modelo, o hardware | Ihambing ang mga numero *kasama ang kani-kanilang denominator* at ang mga uri ng pagkakamali |

## Mga Pagkakaiba sa mga Platform

Sinusuportahan ng Foundry Local ang Windows, macOS (Apple silicon) at Linux, ayon sa dokumentasyon ng Microsoft. **Pinatakbo namin ang lab na ito sa isang Windows 11 x64 na laptop, gamit ang CPU para sa modelo.** Hindi namin ito pinatakbo sa macOS o Linux, at hindi kami gumamit ng mga bersiyong GPU o NPU. Sadyang CPU variant ang hinihingi ng lab para magkapareho ang uri ng pagsubok ng bawat mag-aaral.

Ipinapakita ng pahina sa Microsoft Learn na "Generate text embeddings with Foundry Local" ang isang paraang mukhang mas bago para basahin ang isang embedding (isang `embedding.dimensions` property). Wala ang property na iyon sa naka-pin na SDK 2.4.1, kaya ang lab na ito mismo ang nagde-decode ng mga hilaw na numero, sa `01_compare_embeddings.py`. Kung lilipat ka sa mas bagong SDK, patakbuhin muli ang mga offline na pagsubok at ang lab.

## Ano ang Sinubukan Namin at Hindi

| Ano | Paano | Katayuan |
|---|---|---|
| Math, bag of words, pinakamalapit na kapitbahay, pagmamarka, pag-format, SDK adapter na may pekeng SDK, daloy ng pahintulot, mga dokumento | Ang mga offline na pagsubok, walang SDK at walang modelo: `python -W error -m unittest discover -s tests`, sa Windows 11 x64 | Naipatupad: pumasa ang 70 pagsubok sa Python 3.11.18, 3.12.16, 3.13.14 at 3.14.10 |
| Ang aktuwal na modelo | Ang script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: apat na pagsubok, at kasama sa una ang pag-download | Naipatupad |
| `--list`, ang hindi kilalang alias, at ang sangay ng pahintulot (walang lamang cache folder, walang na-download) | Python 3.13.14 | Naipatupad |
| Ang 8b na modelo | | **Hindi pinatakbo** |
| macOS, Linux, GPU at NPU | | **Hindi pinatakbo** |
| SDK 2.5.0 | | **Hindi pinatakbo** |
| Ang mga bash command sa README na ito | | **Hindi pinatakbo** |
| Mga paunang pagsusuri ng kurso sa modelong ito | Pumasa ang mga pagsusuri sa katalogo; hindi naaangkop ang mga live na pagsusuri sa isang embedding model (tingnan ang tala sa itaas) | Bahagyang pinatakbo |

## Patakbuhin ang mga Offline na Pagsubok

```powershell
python -W error -m unittest discover -s tests
```

Hindi kailangan ng mga ito ang SDK o modelo, at wala pang isang segundo ang tagal ng mga ito.

## Susunod na Hakbang

Kung gusto mong subukan ang isang naka-host na modelo sa halip, tingnan ang [karagdagang materyal tungkol sa Microsoft Foundry](../X3-Foundry/README.md). Nangangailangan ang paraang iyon ng Azure subscription at maaaring may bayad ito, at hindi ito kailangan para sa lab na ito. Para magpatakbo ng maliit na chat model nang lokal, tingnan ang [karagdagang materyal tungkol sa Foundry Local](../X2-FoundryLocal/README.md).

## Mga File sa Folder na Ito

| File | Ano ito |
|---|---|
| `README.md` | Ang lab na ito |
| `01_compare_embeddings.py` | Ang command-line script at ang Foundry Local adapter |
| `embedding_tools.py` | Ang helper code: cosine, bag of words, pinakamalapit na kapitbahay, pagmamarka, pag-format |
| `support_questions.json` | Ang 20 kathang-isip na tanong kasama ang mga tamang label ng mga ito (ang kaparehong file na nasa X2) |
| `pairs.json` | Ang 8 pares ng kathang-isip na pangungusap |
| `requirements.txt` | Ang naka-pin na SDK |
| `tests/test_tools.py` | Mga offline na pagsubok para sa helper code at datos |
| `tests/test_lab.py` | Mga offline na pagsubok ng script, gamit ang pekeng SDK |
| `tests/test_docs.py` | Mga offline na pagsubok para manatiling magkatugma ang README na ito at ang code |

## Mga Sanggunian

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lesson 14: Embeddings](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->