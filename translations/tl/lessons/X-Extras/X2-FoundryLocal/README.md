# Magpatakbo ng Small Language Model sa Sarili Mong Computer gamit ang Foundry Local

Maligayang pagdating! Ipinapakita sa opsyonal na karagdagang araling ito kung paano magpatakbo ng **modelo ng wika** (isang programang bumabasa at nagsusulat ng teksto) nang buo **sa sarili mong computer**. Hindi kailangan ng account, key, o bayad para sa kailangang gawin, at walang ida-download na modelo hangga't hindi ka sumasang-ayon.

Bibigyan mo ang modelo ng dalawang maliliit na gawain. Una, pag-uuri-uriin nito sa limang label ang 20 kathang-isip na tanong tungkol sa suporta sa kurso, at **bibigyan mo ng marka** ang mga sagot nito gamit ang mga payak na panuntunan sa Python. Ikalawa, sasagot ito sa isang tanong sa pamamagitan ng pagtawag sa isang maliit at read-only na lookup function (na **tool**) kung aling aralin ang tumatalakay sa isang paksa. Maraming pagkakamali ang isang napakaliit na modelo, at iyon ang punto ng araling ito: susukatin mo ang mga pagkakamali, susuriin mo nang mano-mano ang ilan, at magpapasya ka kung gaano mo mapagkakatiwalaan ang modelo.

Hindi nakadepende rito ang iba pang mga aralin, kaya maaari mo itong laktawan ngayon at balikan anumang oras na gusto mo.

## Ano ang Matututuhan Mo

* Ano ang Foundry Local at kung paano magpatakbo ng modelo gamit ang Python SDK nito
* Paano tingnan ang mga detalye tungkol sa isang modelo (laki, lisensya, device) *bago* ka pumayag na i-download ito
* Paano magpadala ng isang mensahe sa chat at basahin ang sagot, bilang ng mga token, at tagal
* Paano bigyan ng marka ang modelo batay sa 20 tanong na may label, at kung bakit kailangan ng marka ang *denominator nito* (“6 sa 20,” hindi lang porsiyento)
* Paano mano-manong suriin ang isang maling sagot at magpasya kung pagkakamali ito ng modelo, mapagtatalunang label, o problema sa pagmamarka
* Paano ligtas na makakatawag ng tool ang isang modelo: suriin ang mga argumento, magpatakbo ng read-only na function, at ipadala pabalik ang resulta

## Ano ang Foundry Local?

**Ang Foundry Local** ay isang Microsoft runtime para magpatakbo ng mga AI model sa sarili mong device. Nagbibigay ito ng Python **SDK** (software development kit: isang package na nagpapahintulot sa code mo na gamitin ito), isang katalogo ng mga modelong inihanda para sa pangkaraniwang mga computer, at awtomatikong paggamit sa hardware mo, kung saan CPU ang pamalit kung hindi magamit ang iba. Maaaring magkaroon ang bawat modelo ng ilang *variant*. Ang variant ay isang build ng modelo para sa isang uri ng hardware: ang processor (CPU)graphics card (GPU) o neural processing unit (NPU). Palaging hinihiling ng araling ito ang CPU variant, para magkapareho ang uri ng pagtakbo para sa bawat mag-aaral.

Gamit ang SDK, tumatakbo ang modelo **sa loob ng sarili mong Python program**, kaya hindi mo kailangang magpatakbo ng hiwalay na server. Mayroon ding command-line tool ang Foundry Local (na nasa preview pa) at opsyonal na lokal na web server. Hindi ginagamit ng araling ito ang alinman sa mga ito.

Pribado ba ito? Ayon sa dokumentasyon ng Microsoft, pinoproseso sa device ang mga prompt at sagot, at maaari pa ring gumamit ng network ang Foundry Local para mag-download ng mga modelo at component at para sa opsyonal na diagnostic. Hindi nito kailangan ng Azure subscription. Kapag lokal na tumatakbo, mananatili sa computer mo ang teksto mo, pero hindi nito ginagawang tama o ligtas ang isang modelo, kaya basahin ang seksyong Responsableng Paggamit bago gumamit ng modelo para sa anumang totoong bagay.

Narito ang ilang salitang ginagamit sa araling ito:

| Salita | Kahulugan dito |
|---|---|
| modelo | ang malaking file ng mga numero na nagbabago sa teksto mo at nagiging sagot |
| alias | maikling pangalan ng isang modelo sa katalogo, gaya ng `qwen2.5-0.5b` (ang `0.5b` ay nangangahulugang mga kalahating bilyong numerong maaaring iakma, napakaliit kumpara sa mga modelong nasa likod ng mga naka-host na serbisyo sa chat) |
| token | maliit na bahagi ng teksto, halos isang maikling salita o bahagi ng salita |
| tamang label | ang sagot na napagpasyahan naming tama *bago* pa makita ng anumang modelo ang tanong |
| denominator | ang kabuuang bilang na pinagbabatayan ng marka: sa “6 sa 20,” 20 ang denominator |
| tool | karaniwang function na maaaring *hilingin* sa code mo na patakbuhin |

## Bago Ka Magsimula

| Mga kailangan mo | Mga detalye |
|---|---|
| Python | 3.11 hanggang 3.14, ang saklaw na idinedeklara ng naka-pin na SDK. Pinatakbo namin ang aralin gamit ang totoong modelo sa Python 3.13.14, at ang mga unit test sa bawat bersyon sa saklaw na ito (tingnan ang [Mga Sinubukan Namin at Hindi Namin Sinubukan](#what-we-tested-and-what-we-did-not)) |
| Espasyo sa disk | humigit-kumulang 300 MB para sa mga Python package, at dagdag na 822 MB para sa modelong sinubukan namin, kapag pumayag ka nang i-download ito |
| Memorya | humigit-kumulang 1.6 GB ang pinakamataas na nagamit ng script sa mga pagsubok namin |
| Oras | maglaan ng ilang minuto. Sa mga pagsubok namin, umabot nang 20 hanggang 36 segundo ang pagsisimula ng SDK, at 97 segundo ang kabuuang tagal ng aralin (pinakamaikling pagtakbo ng script namin) hanggang 213 segundo (sa pagtakbo ng notebook) sa abalang computer |
| Account, key, o bayad | wala |
| Sinubukan sa | Windows 11 x64 laptop, na tumatakbo ang modelo sa CPU (tingnan ang Mga Pagkakaiba sa Platform) |

Kung hindi mo pa naihahanda ang Python para sa kurso, magsimula sa [Paano patakbuhin ang code](../../0-course-setup/how-to-run.md).

## Pag-install

Magbukas ng terminal sa folder na ito (`lessons/X-Extras/X2-FoundryLocal`) at gumawa ng **virtual environment**. Isa itong pribadong folder ng mga package, para hindi mabago ng araling ito ang iba mong Python environment.

Sa Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

Sa macOS o Linux (Windows commands lang ang sinubukan namin):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` dapat magpakita ng bersyon mula 3.11 hanggang 3.14. Kung sa halip ay gagamitin mo ang conda environment ng kurso, patakbuhin `python --version` doon muna, dahil hindi mai-install ang SDK na ito sa mas luma o mas bagong mga bersyon. `pip install -r requirements.txt` pagkatapos, ini-install nito ang SDK at ang mga kailangan nito; ito lang ang hakbang ng pag-install. Hindi mo kailangang i-install ang command-line tool ng Foundry Local.

Wala nang ibang kailangan ang script. Para patakbuhin ang **notebook** mula sa bagong virtual environment, kailangan din ng kernel ng notebook ang environment na iyon: patakbuhin `pip install ipykernel` doon (pinatakbo namin ang notebook gamit ang `ipykernel` 7.4.0), o gamitin ang conda environment ng kurso, na mayroon na nito.

### Bakit Itong Eksaktong Bersyon ng SDK?

`requirements.txt` iisa lang ang laman nito: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** sadyang nagtatakda ng isang bersyon. Pinili namin ang pinakabagong bersyong pumasa sa mga pagsusuri namin, hindi ang pinakabagong bersyong umiiral: noong 2026-12-11, 2.5.0 ang pinakabago sa package index na ginamit namin. Sa isang maliit na pagsubok ng tool na wala sa folder na ito (isang weather tool, kasunod ang pangalawang kahilingang nagpapadala pabalik ng resulta ng tool), ginamit ng 2.4.1 ang resulta sa sagot nito, pero ginawa ng 2.5.0 ang parehong pagtawag sa tool at pagkatapos ay sumagot ng “I'm sorry, but I can't assist with that request.” Pinatakbo namin ang pagsubok na iyon sa 2.4.1 at 2.5.0 noong 2026-12-11. Nagbigay rin ng tamang sagot ang mga naunang pagsusuri sa 2.2.1, 2.3.0, 2.3.1, at 2.4.0, at hindi na namin inulit ang mga iyon. Gumana ang karaniwang chat sa 2.5.0. Isang napakaliit na modelo lang ang ginamit sa pagsubok, kaya hindi namin masabi kung apektado ang mas malalaking modelo, at hindi namin pinatakbo ang sariling script ng araling ito sa 2.5.0. 2.4.1 ang itinakda namin. Kung gusto mo ng mas bagong SDK sa hinaharap, patakbuhin ulit ang mga unit test at hakbang ng tool bago mo ito pagkatiwalaan.
* **`; python_version < "3.15"`** ay isang *marker*. Sinasabi nito sa pip na gamitin lang ang linyang ito sa Python na mas luma sa 3.15, dahil ayon sa sariling metadata ng SDK, sinusuportahan nito ang Python 3.11 hanggang 3.14. Sa Python 3.15, magpapakita ang pip ng `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` at walang i-install, at hihinto ang script na may malinaw na mensahe (tingnan ang Pag-troubleshoot).
* Ang pangalan ng package ay **`foundry-local-sdk`**. Ang package na tinatawag na `foundry-local` (na walang `-sdk`) ay hindi ang SDK na ito, kaya huwag itong i-install.

### Suriin ang Pag-install (Walang Ida-download na Modelo)

```powershell
python foundry_local_labeller.py --list
```

Sinisimulan nito ang Foundry Local, inililista ang mga modelong magagamit sa araling ito, at walang modelong dina-download. Umabot nang 20 hanggang 36 segundo ang unang pagsisimula sa mga pagsubok namin. Sadyang nilimitahan ang listahan: kailangang nakasaad sa modelo na ang lisensya nito ay `apache-2.0` o `mit`, kailangang may CPU variant ito, at dapat itong text model para sa chat o coding.

*Halimbawang pagtakbo noong 2026-12-11, Windows 11 x64 laptop, Python 3.13.14, SDK 2.4.1 (sipì: tatlong linya mula sa totoong output ng `--list` command, hindi isinama ang iba pang row):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Ipinapakita ng bawat row ang alias, laki ng ida-download, kung nakita ng SDK ang modelo sa folder na hinanap nito (`downloaded`), at kung sinasabi ng katalogo na sinusuportahan ng modelo ang pagtawag sa tool. Pahayag iyon ng publisher, hindi patunay, kaya sinusubukan ito ng aralin sa isang totoong round trip sa seksyong “Pagtawag ng Tool sa Modelo.” Sinubukan lang namin ang `qwen2.5-0.5b`. Naroon ang iba pang row para makita mo kung ano ang iniaalok ng sarili mong katalogo.

Dito `downloaded=no` ipinakita ito kahit nasa computer na ang modelo, dahil hindi namin sinabi sa script kung nasaan ang mga modelo. Ipinapaliwanag sa “Tumingin Muna Bago Mag-download” at Pag-troubleshoot kung bakit.

## Tumingin Muna Bago Mag-download

Malaking file ang modelo, kaya hindi dapat mag-download ang aralin nang hindi mo nalalaman. Hindi kailanman ginagawa iyon ng araling ito. Kapag wala ang modelo, ipinapakita muna ng script ang mga detalye at humihinto; magda-download lang ito kung idaragdag mo ang `--consent-download` (sa notebook, kung babaguhin mo ang `I_CONSENT_TO_DOWNLOAD` sa `True`).

| Sitwasyon | Ano ang mangyayari |
|---|---|
| Nasa computer mo na ang modelo | Walang kailangang i-download, at magpapatuloy ang aralin |
| Wala ang modelo at hindi ka pumayag | Ipinapakita ng script ang mga detalye, sinasabi nitong walang na-download, at humihinto sa exit code 2 |
| Wala ang modelo at idinagdag mo ang `--consent-download` | Dina-download ito ng script, nagpapakita ng isang linya sa bawat 10 porsiyento, at nagpapatuloy |

Kabilang sa mga detalye ang alias, eksaktong variant, device, laki ng ida-download, lisensya, at folder kung saan itatago ang mga file. Narito ang nakita namin sa computer na walang laman ang default na folder ng modelo ng SDK:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Halimbawang pagtakbo noong 2026-12-11, Windows 11 x64 laptop, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (totoong output, exit code 2, walang na-download):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Basahin ang mga detalyeng ito bago pumayag. Tiyaking mayroon kang sapat na espasyo sa disk at komportable kang gamitin ang koneksiyon, at basahin ang lisensya ng modelo. Pahayag ng publisher ang nakalistang lisensya, kaya basahin ang aktuwal na lisensya bago gumawa ng anuman gamit ang modelo. Para pumayag:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Hindi namin sinubukan ang pag-download mismo, dahil nasa computer na ang modelong ginamit namin, kaya walang totoong output ng pag-download na maipapakita. Saklaw ng mga unit test ang lohika ng pagpapasya; gumagamit ang mga ito ng pekeng modelo.

Kung nag-download ka na ng mga modelo gamit ang command-line tool ng Foundry Local, maaaring tumingin ang SDK sa ibang folder kumpara sa ginamit ng tool. Gayon nga ang nangyari sa computer namin: sinabi ng SDK na `cached: False` hanggang idinagdag namin ang `--cache-dir <folder with your downloaded models>`. Ipinapakita ng `foundry cache location` ng command-line tool ang folder nito.

## ✍️ Halimbawa: [Paglalagay ng Label sa mga Tanong at Pagtawag ng Tool gamit ang Foundry Local](X2-FoundryLocal.ipynb)

Buksan ang [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook at patakbuhin ito nang paisa-isang cell. Piliin ang kernel (ang Python environment) kung saan mo pinatakbo ang `pip install -r requirements.txt`. Ipinapaliwanag ng notebook ang bawat hakbang habang nagpapatuloy ito, at naka-save rito ang output ng isang totoong pagtakbo para maikumpara mo ang mga resulta mo. Walang modelong ida-download maliban kung babaguhin mo ang `I_CONSENT_TO_DOWNLOAD`.

Mas gusto mo ba ang terminal? Patakbuhin ang parehong aralin bilang script mula sa folder na ito:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Opsyon | Ginagawa nito |
|---|---|
| `--alias` | Ang alias ng modelong gagamitin. Kailangan ito at walang default na halaga. `qwen2.5-0.5b` ang alias na *sinubukan namin*, hindi rekomendasyon |
| `--list` | Inililista ang mga modelong magagamit sa araling ito, at pagkatapos ay humihinto |
| `--cache-dir` | Ang folder na naglalaman ng mga na-download mong modelo. Huwag itong isama para gamitin ang default na folder ng SDK |
| `--consent-download` | Sumasang-ayong i-download ang modelo kapag wala ito |
| `--system-prompt-file` | Gumagamit ng sarili mong system prompt mula sa text file, sa halip na ng nakapaloob na prompt |
| `--limit N` | Unang N tanong lang ang ginagamit. N ang nagiging denominator ng marka |
| `--skip-tool` | Nilalaktawan ang round trip ng tool |
| `--results-json` | Isinusulat ang mga hilaw na sagot, oras at iskor sa isang JSON file |
| `--questions` | Gumagamit ng ibang file ng mga tanong na may label |

Lumalabas ang script na may 0 kapag natapos ito, 1 kapag may pumalya at 2 kapag nilaktawan nito (halimbawa, isang alias na wala sa katalogo, o isang modelong hindi pa na-download at walang pahintulot na ibinigay).

`qwen2.5-0.5b` ay isang napakaliit na modelo mula sa mas lumang pamilya. Maaaring mas mahusay ang mas bagong maliit na modelo, pero wala kaming sinubukang ibang modelo, at kakailanganin ng bawat bagong modelo ng sarili nitong desisyon sa pag-download at mga pagsusuri.

Ang mga output sa ibaba ay mula sa mga pagpapatakbo namin ng script at ng notebook. Totoo ang lahat ng ito, at walang binago maliban kung may block na nagsasabing “sipi.”

> **Halimbawang pagpapatakbo noong 2026-12-11, Windows 11 x64 laptop (Intel Core Ultra 9 285H, 63 GB na memorya; tumakbo ang modelo sa CPU; pinaghahatian ito ng ibang mga programa at abala ito noong panahong iyon), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Nasa computer na ang modelo at itinuro namin `--cache-dir` dito. Magkakaiba ang magiging oras mo.

## Isang Chat Completion

Ang **chat completion** ay isang tanong at isang sagot. nilo-load ng script ang modelo sa memorya (9.2 segundo sa pagpapatakbo sa notebook) at hinihiling dito na ipaliwanag ang perceptron sa isang pangungusap, na nililimitahan ang sagot sa 80 token para hindi maghintay nang matagal sa isang mahabang sanaysay ang mabagal na computer.

*Halimbawang pagpapatakbo noong 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (pagpapatakbo ng script, sipi):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Mga dapat pansinin:

* Naputol ang sagot sa kalagitnaan ng pangungusap. `finish: length` ay nagsasabing ang 80-token na limitasyon namin ang pumutol dito, hindi ang modelo. `finish: stop` ay mangangahulugang kusa itong tinapos ng modelo.
* Humiling kami ng *isang* pangungusap pero ilang pangungusap ang nakuha namin. Madalas balewalain ng maliliit na modelo ang mga tagubilin tungkol sa haba.
* Hindi nangangahulugang tama ang isang matatas na sagot. Ang “binary classification” ay nangangahulugang dalawang klase, pero sinasabi ng sagot na “dalawa o higit pang grupo.” Maaaring ikubli ng maayos na pagkakasulat ang pagkakamali, kaya sinusukatan ng natitirang bahagi ng aralin ang mga sagot sa halip na pagkatiwalaan ang paraan ng pagkakasulat ng mga ito.
* 0 ang temperature, na nangangahulugang palaging pinipili ng modelo ang pinaka-malamang na susunod na token, kaya dapat magbigay ng parehong sagot ang parehong tanong. Dahil dito, nagiging *nauulit*. ang mga resulta. Hindi nito ginagawang tama ang mga ito.

## Lagyan ng Label ang mga Tanong at Iskoran ang mga Sagot

`support_questions.json` naglalaman ng 20 **gawang-isip na** tanong na maaaring ipadala ng isang mag-aaral sa kursong ito, nang walang totoong datos ng mag-aaral. Bawat isa ay may gold label. May limang label (`setup`, `notebook`, `concept`, `ethics` at `other`) apat na tanong para sa bawat label. Makakakuha ng 4 sa 20 ang programang laging nanghuhula ng *parehong* label, at ganoon din ang karaniwang makukuha sa random na paghula (isa sa lima). Ito ang bilang na kailangang lampasan ng modelo para maipakitang may kapaki-pakinabang itong ginagawa.

Ang **system prompt** ay ang tagubiling binabasa ng modelo bago ang bawat tanong. Ito ang built-in na prompt:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Ipinapadala ang bawat tanong sa modelo bilang `Question: <the question>` na sinusundan ng `Label:`, sa isang bagong chat session, kaya hindi nakikita ng isang tanong ang isa pa. Nililimitahan sa 16 na token ang bawat sagot.

Hindi palaging sumasagot ang mga modelo sa iisang malinis na salita, kaya mahigpit at simple ang pamantayan ng scorer. `normalise_answer` inaalis ang mga puwang sa magkabilang dulo, ginagawang maliliit na titik ang sagot at pinananatili ang unang sunod-sunod na **mga titik**. Kaya `Setup.` at `**Setup**` nagiging `setup`, at `I think this is about ethics` nagiging `i`, na hindi isang label. Itinuturing na **di-wasto**. ang isang sagot na walang laman o hindi isa sa limang label. Mali ito, at kasama pa rin ito sa kabuuang bilang na 20. Maaari kang hindi sumang-ayon sa panuntunang ito. Panuntunang *kami ang* sumulat, at magbibigay ng ibang iskor ang ibang panuntunan.

`score_labels` ikinukumpara ang mga ni-normalize na sagot sa mga gold label. Ibinabalik nito ang bilang ng mga tamang sagot, ang kabuuan (ang denominator), ang bilang ng mga di-wastong sagot at isang **talahanayan ng kalituhan**: na may tig-isang hanay para sa bawat gold label at tig-isang kolum para sa bawat sagot, kaya nasa dayagonal ang mga tamang sagot. Hindi ito nagpi-print ng porsiyento, dahil mas eksakto ang dating ng porsiyento mula sa 20 tanong kaysa sa nararapat.

*Halimbawang pagpapatakbo noong 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (pagpapatakbo ng script gamit ang built-in na prompt, sipi):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Paano ito basahin:

* Nakuha ng modelo ang **6 sa 20** na tama, kumpara sa 4 sa 20 kung iisang label ang laging huhulaan. Ang dalawang tanong na lamang ay **hindi** ebidensiya ng mahusay na classifier, at sa 20 tanong lang, maaaring mabago ng isa o dalawang sagot ang resulta.
* Hindi kailanman sumagot ang modelo ng **ni** sinagot nito ang `concept` o `other`. Sumagot ito ng `notebook` 8 beses at `ethics` 7 beses, kaya 15 sa 20 sagot ang gumamit lang ng dalawang salitang iyon.
* Di-wasto ang **3 sa 20 sagot**: `activation`, `convolutions` , at `language` mga salitang kinopya mula sa tanong ang mga ito, hindi mga label.
* Maiikli ang mga sagot (37 completion token lang para sa lahat ng 20 sagot), pero ipinapadala ulit ang mga tagubilin at ang tanong sa bawat tawag. Dito nagmula ang 2636 prompt token.
* Ang mga oras ay para sa isang abala at pinaghahatian na computer. Tumagal ng 70.21 segundo ang parehong 20 tanong sa pagpapatakbo ng script na ito at 84.74 segundo sa pagpapatakbo ng notebook, na nagbigay rin ng parehong 20 hilaw na sagot.

### Tapat na Paglalahad ng Isang Pagbabago sa Prompt

Pagkatapos ng unang pagpapatakbo, sinubukan namin ang **isang** pagbabago sa prompt: ang huling linya, `Reply with the label only: one lowercase word and nothing else.`, ay naging `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Narito ang lahat ng pagpapatakbong ginawa namin:

| Pagpapatakbo (script o notebook) | Prompt | Tama | Di-wasto | Oras para sa 20 tawag |
|---|---|---|---|---|
| Script | Built-in | 6 sa 20 | 3 sa 20 | 70.21 s |
| Notebook | Built-in | 6 sa 20 | 3 sa 20 | 84.74 s |
| Script | Binago ang huling linya | 7 sa 20 | 4 sa 20 | 47.83 s |

* Binago ng binagong linya ang **15 sa 20 sagot** (5 lang ang nanatiling pareho matapos i-normalize), pero nagbago ng isang tanong ang iskor (mula 6 tungong 7 sa 20) at tumaas mula 3 tungong 4 ang bilang ng mga di-wastong sagot. Ingay, hindi pag-unlad, ang pagbabagong isang tanong lang ang idinagdag sa iskor mula sa 20 tanong.
* Nagbago ang blind spot ng modelo. Gamit ang built-in na prompt, hindi ito kailanman sumagot ng `concept` o `other`. Gamit ang binagong linya, hindi ito kailanman sumagot ng `setup` o `notebook`.
* Inedit namin ang prompt *matapos* basahin ang mga pagkakamali ng modelo sa mismong 20 tanong na ito, kaya **hindi patas na tantiya** ang iskor na 7 sa 20 para sa magiging resulta ng binagong prompt sa mga bagong tanong. Iisa rin ang mga may-akda ng mga tanong at prompt. Ituring ang lahat ng bilang na ito bilang pagsasanay sa klase, hindi bilang benchmark.

## Suriin nang Mano-mano ang Isang Pagkakamali

Itinatago ng iskor *kung bakit* mali ang isang sagot, kaya nagtatapos ang paglalagay ng label sa script sa pamamagitan ng paglilista ng bawat tanong na hindi nito itinuring na tama (14 sa 20 sa pagpapatakbo sa itaas), kasama ang hilaw na sagot. Ikaw naman ang magbasa ng ilan sa mga ito. Narito ang isang pagsusuri, hakbang-hakbang.

*Halimbawang pagpapatakbo noong 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (pagpapatakbo ng script, sipi: 2 sa 14 na entry):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Detalyadong pagsusuri sa q17**

1. **Basahin ang tanong.** Binabanggit dito ang isang partikular na notebook ng aralin at isang cell sa loob nito. Sinasabi ng prompt na ang `notebook` ay nangangahulugang “isang problema o tanong tungkol sa pagpapatakbo ng isang partikular na notebook ng aralin,” kaya naaayon sa prompt ang gold label.
2. **Basahin ang iba pang depinisyon sa prompt.** `setup` ay “pag-install o pag-configure ng software, mga environment, kernel, hardware o cloud workspace.” Binabanggit dito ang mga *kernel*, at maaaring problema sa memorya, na usapin sa hardware, ang kernel na paulit-ulit na nagre-restart habang naglo-load ito ng mga larawan. Itinuturo ng prompt ang dalawang direksiyon.
3. **Magbigay ng hatol.** Isa itong **mapagtatalunang gold label** kasabay ng magkakapatong na depinisyon ng mga label. Hindi ito malinaw na pagkakamali ng modelo: makatuwirang mapili ng pangalawang mambabasa ang `setup`.
4. **Magpasya kung ano ang gagawin.** Panatilihin ang gold label gaya ng pagkakasulat. Ang pagbabago ng label matapos makita ang sagot ng modelo ay magpapataas sa iskor sa maling dahilan. Kung gusto mong baguhin ang isang label o depinisyon, gawin ito *bago* ang pagpapatakbo, at saka iskoran muli ang lahat ng 20 tanong.

**Hindi lahat ng pagkakamali ay katulad nito.** Basahin ang q03, “Ano ang pagkakaiba ng overfitting at underfitting?”, na nakakuha ng `ethics`. Walang pagbasa sa tanong na iyon ang magpapakitang `ethics` tama ito, kaya simpleng pagkakamali iyon ng modelo. Mas marami kang matututuhan sa pagsasaayos ng mga pagkakamali ayon sa uri kaysa sa iskor lang. At kung ang gold label ng q17 ay `setup`, 7 sa 20 sana ang iskor sa unang pagpapatakbo sa halip na 6: kayang baguhin ng isang mapagtatalunang label ang iskor nang isang buong tanong, na nagpapakita kung gaano kaliit ang impormasyong maibibigay ng 20 tanong.

## Hayaang Tumawag ng Tool ang Modelo

Ang **tool** (na tinatawag ding *function call*) ay isang ordinaryong Python function na maaaring hilingin ng modelo sa iyong code na patakbuhin. Hindi kailanman nagpapatakbo ng anuman ang modelo mismo: isinusulat nito ang pangalan ng tool at ilang argumento, at **ang iyong code ang nagpapasya** kung patatakbuhin ito. Ang tool sa araling ito ay `lookup_lesson(topic)`. Sadyang maliit at ligtas ito: nagbabasa lamang ito ng talahanayang nakasulat sa loob ng `foundry_local_labeller.py`, hindi nagbubukas ng mga file, hindi gumagamit ng network, at ibinabalik nito ang pamagat at path ng isang aralin o isang `error`.

May apat na hakbang ang paikot na proseso:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Huwag kailanman pagkatiwalaan ang mga argumentong mula sa modelo.** Dumarating ang mga ito bilang teksto, at maaaring walang laman, masyadong mahaba, maling uri o hindi man lang JSON ang teksto. `run_tool_call` sinusuri ang pangalan ng tool at ang mga argumento *bago* isagawa ang paghahanap: eksaktong isang key, `topic`, na naglalaman ng string na 1 hanggang 60 character. Kami ang gumawa ng mga tawag na ito (hindi ito output ng modelo):

*Halimbawang pagpapatakbo noong 2026-12-11, SDK 2.4.1 (pagpapatakbo ng notebook; walang modelong kasangkot sa block na ito):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Ngayon naman ang totoong paikot na proseso gamit ang modelo. Pinipilit namin *ang* unang hakbang sa pamamagitan ng `ToolChoice.REQUIRED`, para laging magpakita ng tool call ang demo.

*Halimbawang pagpapatakbo noong 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (pagpapatakbo ng script):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Mga dapat pansinin:

* **Naging matagumpay ang paikot na proseso.** Isinulat ng modelo ang `{"topic":"perceptron"}`, sinuri ito ng code namin, isinagawa ang paghahanap at ipinadala rito ang resulta. Dahil pinilit namin ang unang hakbang, hindi ipinakikita ng pagpapatakbong ito kung kusang pipiliin ng modelo na gamitin ang tool. Hindi namin iyon sinubukan.
* **Ihambing ang huling teksto sa resulta ng tool.** Tumutugma ang unang pangungusap sa pamagat `Perceptron` at sa folder `lessons/3-NeuralNetworks/03-Perceptron/` (hindi isinama ng modelo ang pangalan ng file `README.md`). Hindi **nagmula** sa tool ang ikalawang pangungusap, dahil pamagat at path lang ang ibinalik nito. Idinagdag iyon ng modelo, at kaunti lang ang saysay nito. Maaaring sumuporta ang resulta ng tool sa isang bahagi ng sagot nang hindi sinusuportahan ang kabuuan nito.
* **`True` Mahinang pagsusuri ang nasa huling linya.** Sinasabi lang nito na binabanggit sa sagot ang folder o path ng aralin. Hindi nito sinasabi na sinusuportahan ang bawat pahayag sa sagot.

## Mga Pagsasanay

Notebook, script at folder lang ang ginagamit sa bawat pagsasanay, at wala nang kailangang i-download.

1. **Suriin nang mano-mano ang isang pagkakamali.** Pumili ng isang tanong mula sa listahan ng mga pagkakamali mo na *hindi* q17. Isulat ang tanong, ang gold label, ang hilaw na sagot at ang hatol mo: *pagkakamali ng modelo*, *mapagtatalunang gold label*, *masyadong mahigpit ang scorer* o *hindi malinaw ang prompt*. Kung “mapagtatalunang gold label” ang pipiliin mo, sabihin kung aling label ang ibibigay mo at bakit. Isang template:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Lampasan ang baseline?** Ihambing ang iskor ng modelo sa iskor na 4 sa 20 kapag laging iisang label ang hinuhulaan. Sa 20 tanong lang, sapat ba ang laki ng pagkakaiba para magkaroon ito ng kahulugan? Ano pa ang kailangan mong malaman?
3. **Baguhin ang prompt, pagkatapos ay magsagawa ng patas na pagsusuri.** Kopyahin ang system prompt sa sarili mong text file, baguhin ang pananalita at patakbuhin ang script gamit ang `--system-prompt-file`. Itala ang bawat bersiyon ng pananalitang sinubukan mo. Kung babaguhin mo ang pananalita habang tinitingnan ang 20 tanong na ito, hindi na magiging patas na pagtatantiya ang bagong score. Sumulat ng 5 hanggang 10 **bagong** tanong na may tamang label *bago* mo patakbuhin ang mga ito, at iulat ang parehong score pati ang kani-kanilang denominator.
4. **Turuan ang tool ng bagong salita.** Hindi pa alam ng tool ang salitang "neuron", kaya `lookup_lesson("neuron")` nagbabalik ito ng error. Sa `foundry_local_labeller.py`, idagdag ang `"neuron"` sa mga keyword ng entry na Perceptron sa `LESSONS` talahanayan, tawagin ang `lookup_lesson("neuron")` at tiyaking ibinabalik na nito ang aralin tungkol sa Perceptron. Pagkatapos, patakbuhin ang mga unit test mula sa folder na ito: `python -m unittest discover -s tests`. Hindi kailangan ng mga ito ng SDK o modelo. Panghuli, palitan ang keyword mo ng `"Neuron"` na nagsisimula sa malaking titik at patakbuhin ulit ang mga test. Aling test ang bumabagsak, at bakit pumapalya rin ang paghahanap? (Pahiwatig: ginagawang maliliit na titik ng paghahanap ang paksa bago ito ikumpara.)

## Responsableng Paggamit

* **Hindi mahusay na classifier ang modelong may kalahating bilyong parameter.** Patunay nito ang score sa itaas. Score din ito batay sa 20 kathang-isip na tanong na isinulat ng parehong mga awtor ng prompt, kaya ituring ito bilang pagsasanay sa klase at hindi benchmark. Huwag gumamit ng modelong tulad nito para magpasya tungkol sa mga totoong tao, kabilang ang mga mensahe ng mga tunay na mag-aaral.
* **Suriin ang sinasabi ng modelo, kahit pagkatapos tumawag ng tool.** May pahayag sa huling teksto ng "Let the Model Call a Tool" na hindi naman ibinalik ng tool. Ihambing ang sagot sa resulta ng tool bago mo ito ulitin.
* **Gumamit ng kathang-isip na datos o datos na may pahintulot.** Huwag mag-paste ng mga mensahe ng tunay na mag-aaral, personal na datos o anumang kumpidensiyal sa modelo maliban kung may karapatan kang gawin ito at alam mo kung saan mapupunta ang teksto. Kapag lokal na pinatakbo, mananatili ang *modelo* sa computer mo. Inuutusan ng aralin ang SDK na huwag magpadala ng telemetry na hindi mahalaga, pero hindi namin sinuri ang trapiko sa network, kaya hindi namin matitiyak na walang anumang lumalabas sa computer mo. Gumagamit ng network ang pag-download ng modelo.
* **Maglagay ng mga pananggalang sa mga tool.** Patunayan ang ipinadadala ng modelo, ilantad lamang ang kailangan, panatilihing read-only ang mga tool maliban kung may taong mag-apruba, at itala kung ano ang pinatakbo. `lookup_lesson` bumabasa lang ito ng nakapirming talahanayan at wala nang iba.
* **Suriin ang lisensiya.** Tumatanggap lamang ang aralin ng mga modelong nagsasaad sa metadata ng `apache-2.0` o `mit`. Pahayag ng publisher ang metadata, kaya basahin ang lisensiya ng anumang modelong gagamitin mo bago ito pagbatayan.
* **Sabihin kung ano ang sinukat mo.** Palaging iulat ang score kasama ang denominator nito, ang modelo, bersiyon ng SDK at prompt; sabihin din kung binago mo ang prompt matapos makita ang mga error.

## Pag-troubleshoot

Normal ang lahat ng nasa ibaba kapag sumusubok ka ng bago, at wala sa mga ito ang dahil sa pagkakamali mo.

| Ang nakikita mo | Bakit ito nangyayari | Ano ang gagawin |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` O kaya, ipinapakita ng pip ang `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Mas bago ang Python mo kaysa sa mga bersiyong sinusuportahan ng SDK | Gumawa ng bagong virtual environment gamit ang Python 3.11 hanggang 3.14 at muling mag-install |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Wala ang SDK sa environment na nagpapatakbo ng code. Sa notebook, ito ang environment ng kernel, hindi ng terminal mo | I-install ang mga requirement sa environment na iyon at i-restart ang kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Mali ang alias o wala ito sa catalog mo | Patakbuhin ang `--list` at kumopya ng alias mula rito. Walang na-download na modelo |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Hakbang ito para sa pahintulot, hindi error | Sumang-ayon sa `--consent-download`, o basahin ang susunod na hilera |
| `cached: False` o `downloaded=no`, pero na-download mo na ang modelo | Tumingin ang SDK sa ibang folder kaysa sa kinaroroonan ng modelo | Idagdag ang `--cache-dir <folder with your downloaded models>` (sa notebook, itakda ang `CACHE_DIR`) |
| Binago mo ang `CACHE_DIR` sa notebook pero walang nagbago | Tumatakbo na ang SDK sa kernel na ito at pinananatili nito ang unang setting | I-restart ang kernel at patakbuhin muli ang mga cell mula sa simula |
| Mabagal ang unang pagsisimula, o inaabot ng ilang minuto ang buong pagpapatakbo | Tumagal nang 20 hanggang 36 segundo ang pagsisimula ng SDK sa mga pagsubok namin, at mas mabagal ito sa abalang computer | Maghintay at isara ang mga programang hindi mo kailangan. Umabot sa humigit-kumulang 1.6 GB ang nagamit na memorya ng script sa mga pagsubok namin |
| Napuputol sa gitna ng pangungusap ang sagot at ipinapakita nito ang `finish: length` | Naubos ang limitasyon ng token | Taasan ang `max_output_tokens`, o tanggapin ito, gaya ng sadyang ginagawa sa hakbang ng paglalagay ng label |
| Iba ang mga score mo sa mga halimbawang ito | Iba ang mga sagot kapag ibang bersiyon ng SDK, mga file ng modelo, hardware o prompt ang ginamit | Ihambing ang mga numero *kasama ang kani-kanilang denominator*, at ihambing ang mga uri ng pagkakamali, hindi ang eksaktong score |
| Pagkatapos mong mag-upgrade ng SDK, sumasagot ang tool step ng "I'm sorry, but I can't assist with that request." | Iyan ang nakita namin sa SDK 2.5.0 sa isang maliit na pagsubok ng tool (tingnan ang "Why This Exact Version of the SDK?") | Bumalik sa naka-pin na bersiyon, o patakbuhin muli ang tool step at mga unit test bago pagkatiwalaan ang bagong bersiyon |
| Humihinto ang tool step dahil sa error na bumabanggit sa `multi-call assistant turn` (ipinapakita ng script ang `FAILED: FoundryLocalException: ...`) | Humingi ang modelo ng dalawang tool call sa iisang sagot, pero `ask_with_tool` resulta lang ng unang call ang ibinabalik nito, samantalang kailangan ng SDK ng resulta para sa bawat call. Hindi namin ito nakita sa tatlong pagpapatakbo namin ng araling ito (dalawang pagpapatakbo ng script at isang pagpapatakbo ng notebook) | Laktawan ang hakbang gamit ang `--skip-tool`, o baguhin ang `ask_with_tool` para sagutin ang bawat call: tig-isang `ToolResultItem` para sa bawat call id, lahat sa iisang kasunod na request |

## Mga Pagkakaiba sa Platform

Sinusuportahan ng Foundry Local ang Windows, macOS (Apple silicon) at Linux, ayon sa dokumentasyon ng Microsoft. **Isinagawa namin ang araling ito sa Windows 11 x64 laptop, gamit ang modelong tumatakbo sa CPU.** Mayroon ding mga graphics processor ang laptop (mga GPU) at neural processing unit (NPU), pero hindi namin ginamit ang mga ito. Hindi namin ito pinatakbo sa macOS o Linux, kaya hindi namin masasabi kung mai-install doon ang naka-pin na SDK, o kung nasa catalog mo ang parehong alias at bersiyon para sa CPU. Patakbuhin ang `--list` para makita kung ano ang magagamit sa computer mo. Kung wala ang isang alias, hihinto ang script at magpapakita ng malinaw na mensahe; walang mada-download.

Sadyang hinihingi ng aralin ang **bersiyon para sa CPU** ng isang modelo para pare-pareho ang uri ng pagpapatakbo ng bawat mag-aaral. Maaari ring mag-alok ang catalog ng mga bersiyon para sa GPU at NPU. Hindi namin sinubukan ang mga ito, at maaaring mas mabilis ang mga ito o iba ang kilos. Magkakaiba ang mga command sa paggawa at pag-activate ng virtual environment sa Windows kumpara sa macOS o Linux (tingnan ang Install), at nakadepende sa system mo ang default na folder para sa mga na-download na modelo, kaya idagdag ang `--cache-dir` kung hindi mahanap ng script ang modelong na-download mo na.

## Mga Sinubukan Namin at Hindi Sinubukan

| Ano | Paano | Katayuan |
|---|---|---|
| Scorer, lookup tool, pagsusuri ng mga argumento, normalisasyon ng sagot, mga pasya tungkol sa pahintulot | 62 unit test gamit ang pekeng modelo, walang SDK at walang modelo: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Naipatupad |
| Ang parehong 62 unit test sa iba pang mga bersiyon sa saklaw | Ang parehong command sa Windows 11 x64 gamit ang Python 3.11.18, 3.12.16, 3.14.10 at 3.15.2, sa mga environment na walang SDK (hindi ito kailangan ng mga test) | Naipatupad |
| Pag-install ng SDK sa Python 3.14 | Sa bagong virtual environment sa Python 3.14.10, `pip install -r requirements.txt` na-install ang `foundry-local-sdk` 2.4.1 at `onnxruntime` 1.31.0, at na-import ang dalawa. Pumasa rin doon ang 62 test. Walang na-load na modelo | Naipatupad (smoke test) |
| Pagkumpleto ng chat, paglalagay ng label sa 20 tanong at round trip ng tool gamit ang totoong modelo | Ang script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (dalawang pagpapatakbo, isa rito ay binago ang prompt) | Naipatupad |
| Ang notebook | Pinatakbo mula simula hanggang dulo nang isang beses sa bagong kernel, habang nasa computer na ang modelo | Naipatupad |
| Ang sangay para sa pahintulot | Ang script sa computer kung saan walang modelo sa default na folder ng SDK | Naipatupad |
| Mga laktawang mensahe | Isang alias na hindi umiiral (Python 3.13.14) at Python 3.15.2 (isang pip dry run at ang script, nang walang SDK) | Naipatupad |
| Ang mismong pag-download | | **Hindi pinatakbo** (nasa computer na ang modelo) |
| Ang script na may totoong modelo sa Python 3.11, 3.12 at 3.14, at pag-install ng SDK sa 3.11 at 3.12 | | **Hindi pinatakbo** |
| macOS, Linux, mga bersiyon para sa GPU at NPU | | **Hindi pinatakbo** |
| Anumang modelong iba sa `qwen2.5-0.5b`; hinayaang ang modelo mismo ang pumili ng tool | | **Hindi pinatakbo** |
| Isang maliit na pagsubok ng tool sa SDK 2.4.1 at 2.5.0, na hindi bahagi ng folder na ito | Isang weather tool, pagkatapos ay ikalawang request na nagpapadala pabalik ng resulta: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Naipatupad |
| SDK 2.5.0 gamit ang sariling script ng araling ito | | **Hindi pinatakbo** (tingnan ang "Why This Exact Version of the SDK?") |

## Saan Susunod Pupunta

Kung gusto mong sumubok ng naka-host na modelo sa halip, tingnan ang [karagdagang materyal tungkol sa Microsoft Foundry](../X3-Foundry/README.md). Nangangailangan ang paraang iyon ng Azure subscription at maaaring may bayad, pero hindi ito kailangan sa araling ito. Para makita kung paano ginagawang vector ng lokal na modelo ang mga pangungusap, subukan ang [karagdagang materyal tungkol sa embeddings](../X4-Embeddings/README.md).

## Mga File sa Folder na Ito

| File | Ano ito |
|---|---|
| `README.md` | Ang araling ito |
| `X2-FoundryLocal.ipynb` | Ang notebook na may nakatalang output ng isang aktuwal na pagpapatakbo |
| `foundry_local_labeller.py` | Ang helper code at command-line script: ang scorer, lookup tool at Foundry Local adapter |
| `support_questions.json` | Ang 20 kathang-isip na tanong kasama ang mga tamang label ng mga ito |
| `requirements.txt` | Ang naka-pin na SDK |
| `tests/test_scorer.py` | Ang mga offline unit test |

## Mga Sanggunian

* [Ano ang Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Magsimula sa Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Sanggunian para sa Foundry Local SDK](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Sanggunian para sa Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (nasa preview ang command-line tool)
* [Foundry Local sa GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->