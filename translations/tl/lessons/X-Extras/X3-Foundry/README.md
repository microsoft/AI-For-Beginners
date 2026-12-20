# Gamitin ang Microsoft Foundry sa Cloud (Opsyonal na Karagdagang Aralin)

> **Sinubukan nang live gamit ang Foundry project na may GlobalStandard gpt-5.4-mini deployment, 2026-12-11**, na native deployment lamang ang ginamit. **Hindi sinubukan nang live:** mga koneksyon ng project, iba pang modelo, Foundry User bilang nag-iisang role, mga limitasyong HTTP 429, mga argumentong mali ang pagkakabuo para sa tool, at anumang system maliban sa Windows na may Python 3.13 (tingnan ang [Ang Sinubukan Namin at ang Hindi Namin Sinubukan](#what-we-tested-and-what-we-did-not)).
>
> **Kailangan ng Azure subscription ang karagdagang araling ito, at maaari itong magastos** (tingnan ang [Gastos](#cost)). Kung wala kang subscription, magsimula sa [Foundry Local](../X2-FoundryLocal/README.md), na nagpapatakbo ng modelo sa sarili mong computer nang walang account.

Maligayang pagdating! Sa karamihan ng kurso, tumatakbo ang code mo sa sarili mong computer. Ipinapakita ng opsyonal na araling ito kung ano ang nagbabago kapag tumatakbo ang modelo sa **cloud**, sa loob ng isang **Microsoft Foundry project** na pag-aari mo o ng instruktor mo. Magpapadala ka ng unang kahilingan, aalamin kung paano nakararating ang mga modelo sa isang project, gagawa at tatawag ng maliit na **prompt agent**, at pagkatapos ay patatakbuhin ang parehong 20 tanong sa paglalagay ng label sa dalawang paraan ng **Microsoft Agent Framework**, para maikumpara mo ang mga paraan gamit ang iisang takdang rubric.

Walang ibang aralin na nakadepende rito, kaya maaari mo itong laktawan ngayon at balikan anumang oras.

| Bahagi | File | Ang gagawin mo |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Alamin kung aling modelo ang nasa likod ng deployment name mo, pagkatapos ay magpadala ng isang maikli at kathang-isip na prompt |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Alamin ang dalawang paraan para makarating ang isang modelo sa project, at ilista kung ano ang mayroon ang project mo (read-only) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Gumawa ng may-bersyong prompt agent na may pansamantalang pangalan, tawagin ito, at burahin |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Patakbuhin ang parehong mga tanong at rubric gamit ang dalawang paraan ng Agent Framework, at paghambingin ang mga ito |
| 5 (opsyonal) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Patakbuhin ang parehong mga tanong nang mayroon at walang maliit na text-only na **kasanayan ng agent**, at tingnan kung kailan ito nilo-load ng modelo |

## Ang Matututuhan Mo

* Ano ang Foundry project, project endpoint at model deployment
* Paano mag-sign in gamit ang Microsoft Entra ID sa halip na API key, at kung anong role ang kailangan mo
* Paano magpadala ng kahilingan sa Responses API gamit ang Azure AI Projects SDK, at paano tingnan kung aling modelo talaga ang nasa likod ng deployment name
* Ang pagkakaiba ng native deployment at koneksyon ng project sa isang modelo sa ibang resource
* Paano gumawa, tumawag at magbura ng may-bersyong prompt agent
* Ang pagkakaiba ng agent na pag-aari ng application sa agent na pinamamahalaan ng serbisyo, gamit ang parehong gawain at rubric
* Paano bigyan ng puntos ang mga sagot gamit ang takdang rubric, iulat ang denominator, at mano-manong suriin ang isang pagkakamali
* Ano ang kasanayan ng agent, kung paano ito naaabot ng modelo nang paisa-isa, at kung paano suriin ang isang kasanayan bago ito pagkatiwalaan (opsyonal na bahagi 5)
* Magkano ang maaaring magastos ng unang kahilingan, pagpapatakbo ng agent at buong aralin bago mo patakbuhin ang mga ito

## Ano ang Microsoft Foundry?

**Microsoft Foundry** ang cloud platform ng Microsoft para gumawa ng mga AI app at agent. Inaayos mo ang gawain mo sa isang **project**. Naglalaman ang project ng iyong **mga model deployment**, mga agent mo at mga koneksyon mo sa iba pang resource, at mayroon itong iisang web address na tinatawag na **project endpoint**. Nag-si-sign in ang code mo gamit ang **Microsoft Entra ID**, ang serbisyo ng pag-sign in na nagpoprotekta sa Azure account mo, at tinutukoy ng serbisyo kung ano ang maaaring gawin ng account mo sa pamamagitan ng isang **role**.

Ilang salitang ginagamit sa karagdagang araling ito:

| Salita | Kahulugan nito rito |
|---|---|
| Foundry project | workspace sa Azure subscription mo na naglalaman ng mga deployment, agent at koneksyon mo |
| project endpoint | web address ng project mo, na nasa anyong `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Hindi ito sikreto, pero huwag itong ilathala sa publiko |
| model deployment | pinangalanang kopya ng isang modelo na maaaring tawagin ng project mo. Pinipili ng gumawa nito ang pangalan, kaya palayaw lamang ang deployment name at hindi patunay kung anong modelo ito |
| Responses API | format ng kahilingan na ginagamit ng mga script para magpadala ng prompt at tumanggap ng sagot. Sa project endpoint, tugma ito sa OpenAI Responses API |
| Microsoft Entra ID | serbisyo ng pag-sign in ng Microsoft. Minsan ka lang mag-sign in gamit ang `az login`, at muling ginagamit ng mga script ang pag-sign in na iyon. Walang API key na ginagamit |
| role | hanay ng mga pahintulot sa Azure. Ang role na may pinakamababang kinakailangang pahintulot para sa karagdagang araling ito ay **Foundry User** (tingnan ang [Ang Role na Kailangan Mo](#the-role-you-need-foundry-user)) |
| token | maliit na piraso ng teksto, halos katumbas ng maikling salita o bahagi ng salita. Nagbabasa at nagsusulat ng mga token ang mga modelo, at karaniwang batay sa token ang singil ng serbisyo |
| prompt agent | modelo, mga tagubilin at opsyonal na tool na naka-save sa project mo kasama ang pangalan at numero ng bersyon |
| tool | karaniwang function na maaaring *hilingin* sa code mo na patakbuhin. Dito, read-only na paghahanap ito ng aralin sa kurso |
| Microsoft Agent Framework | open-source library ng Microsoft para gumawa ng mga agent sa Python at .NET. Python package nito ang ginagamit sa karagdagang araling ito |

Ilang ulit nang pinalitan ang pangalan ng Foundry. Maaaring nakasulat sa mas lumang mga pahina at screenshot ang *Azure AI Foundry* o *Azure AI Studio*, at pinalitan din ang mga pangalan ng role. May **Bagong Foundry** toggle sa Foundry portal. Tiyaking naka-on ito dahil tumutukoy sa bagong portal ang mga hakbang sa ibaba.

## Foundry Local o Hosted Foundry Project?

Parehong gumagamit ng salitang *Foundry*, ang dalawang paraang ito, pero magkaiba ang mga ito. Nagpapatakbo ng modelo sa computer mo ang Foundry Local. Nagpapatakbo naman nito sa cloud ang hosted Foundry project.

| | Foundry Local ([ang isa pang karagdagang aralin](../X2-FoundryLocal/README.md)) | Hosted Foundry project (ang karagdagang araling ito) |
|---|---|---|
| Kung saan tumatakbo ang modelo | sa sarili mong computer | sa cloud, sa Azure region ng deployment mo |
| Ang kailangan mo | walang account, key o bayad | Azure subscription, Foundry project, model deployment at role |
| Gastos | wala para sa serbisyo. Processor at disk ng computer mo ang ginagamit nito | karaniwang sinisingil batay sa token, kaya may gastos ang bawat pagpapatakbo |
| Pag-sign in | wala | Microsoft Entra ID (`az login`) |
| Aling modelo | ang pipiliin at ida-download mo | ang nasa likod ng deployment name mo. Hindi pagkakakilanlan ang isang pangalan, kaya binabasa itong muli ng script 01 |
| Kung saan napupunta ang teksto mo | pinoproseso sa computer mo ang mga prompt at sagot | ipinapadala sa serbisyo ang mga prompt mo. Gumamit lamang ng kathang-isip na data o data na may pahintulot |
| Sino ang nagpapanatiling available ng modelo | ikaw, bilang file sa disk mo | ang serbisyo at may-ari ng deployment. Inaalis na sa serbisyo ang mga modelo ayon sa inilathalang iskedyul |
| Ano ang maaaring pumalya | malaking download, mabagal na computer | mga problema sa pag-sign in o role, mga limitasyon sa quota (HTTP 429), nawawala o inalis nang deployment, hindi inaasahang singil |
| Mainam para sa | pag-aaral nang walang account | pinagsasaluhang project ng klase, mga agent na iniimbak ng serbisyo para sa iyo, at pagsasanay sa mga nakasanayang gawain na kailangan sa mga totoong project |

Kung bago ka pa lang sa lahat ng ito, gawin muna ang [karagdagang aralin sa Foundry Local](../X2-FoundryLocal/README.md) . Ito ang unang hakbang: hindi nito kailangan ng subscription, at itinuturo nito ang mga ideya sa pagmamarka na ginagamit muli sa karagdagang araling ito.

Maaari ring direktang tawagin ang isang hosted model gamit ang address ng Azure resource na kinalalagyan nito, nang walang project. Walang agent, pagsusuri o mga tool ng Foundry platform ang paraang iyon, kaya hindi ito ginagamit ng karagdagang araling ito at hindi rin namin ito sinubukan.

## Sino ang May-ari ng Ano?

Pinakasimple ang script 01: direktang nagpapadala ng prompt ang code mo sa isang deployment sa project mo, at tugon lang ang nase-save (tingnan ang [Gastos](#cost)). Nagdaragdag naman ng *mga agent*, ang mga script 03 at 04, at maaaring magkaiba ang ibig sabihin ng salitang *agent* . Basahin ang talahanayang ito bago patakbuhin ang script 04:

| | Paraan 1: pag-aari ng application (`Agent` + `FoundryChatClient`) | Paraan 2: pinamamahalaan ng serbisyo (`FoundryAgent`) |
|---|---|---|
| Ano ito | isang `Agent` object na nasa proseso ng Python mo at tumatawag sa deployment mo | client para sa isang agent na nakaimbak sa project mo at nakatalaga sa pangalan at numero ng bersyon |
| Sino ang may-ari ng mga tagubilin at rubric | script mo | nakaimbak na bersyon ng agent (gumagawa ang script 04 ng pansamantalang agent mula sa parehong teksto) |
| Sino ang nagtatakda ng tool | script mo | nakaimbak na bersyon ng agent |
| Sino ang nagpapatakbo ng function | script mo | script mo. Hindi ito kailanman pinapatakbo ng serbisyo `lookup_lesson`; hinihiling nitong patakbuhin ito ng code mo |
| Aling modelo | ang deployment na pinangalanan sa `FOUNDRY_MODEL_DEPLOYMENT` | modelo (o koneksyon) na nakaimbak sa bersyon ng agent. Walang setting ng modelo ang Agent Framework para sa paraang ito |
| Ano ang nakaimbak sa project mo | mga tugon, na karaniwang pinananatili nang 30 araw | ang agent at mga bersyon nito, pati mga tugon |
| Ano ang kailangan mong linisin | walang anumang mano-mano mong ginawa | ang pansamantalang agent. Binubura ito ng mga script sa isang `finally` block |
| Para saan ka magbabayad | mga token ng modelo | mga token ng modelo (sinisingil ang pagpapatakbo ng agent batay sa mga tawag nito sa modelo pati sa anumang tool; walang tool na nasa panig ng serbisyo ang ginagamit ng karagdagang araling ito) |

* **Nagsisimula sa malinis na estado ang bawat tanong** sa parehong paraan. Sa loob ng iisang tanong, tumutukoy sa nakaraang tugon gamit ang ID nito ang kasunod na kahilingan matapos tawagin ang tool: ipinapadala ng dalawang paraan ang `previous_response_id` para sa kasunod na kahilingang iyon. Kinumpirma ng aming live na pagsubok na tinatanggap ng totoong serbisyo ang kasunod na kahilingang ito sa script 03 at sa parehong paraan ng script 04.
* Ang `Agent` sa proseso ng Python mo ay **hindi** agent na naka-host sa Foundry. Hindi saklaw ng karagdagang araling ito ang pag-deploy ng hosted agent at pagbuo ng mga system na binubuo ng maraming agent.
* Walang ginagamit na mas lumang Assistants API ang mga script (threads and runs) ni anumang feature na preview lamang.

## Bago Ka Magsimula

Sa klase, karaniwang inihahanda ng instruktor mo ang project, deployment at role. Kung mag-isa kang gagawa, ipinapakita ng [gabay ng Microsoft sa mabilis na pag-set up ng mga resource ng Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) kung paano ito gawin.

| Ang kailangan mo | Mga detalye |
|---|---|
| Azure subscription | sa iyo, sa paaralan mo o sa instruktor mo. Maaaring magastos ang karagdagang araling ito, kaya basahin muna ang [Gastos](#cost) bago magsimula |
| Foundry project | na ginawa sa Foundry portal sa [ai.azure.com](https://ai.azure.com) na naka-on ang toggle na **Bagong Foundry** . Kailangan mo ang project endpoint nito |
| Model deployment sa project na iyon | deployment na ang modelo ay sumusuporta sa Responses API at pagtawag ng tool, sa rehiyong may quota ka. Hindi nagrerekomenda ng modelo ang karagdagang araling ito: tanungin ang instruktor mo kung aling deployment ang gagamitin. Dapat itong manatiling available nang hindi bababa sa anim na buwan pagkatapos ng klase mo, kaya tingnan ang petsa ng pag-alis nito |
| Pag-sign in sa Microsoft Entra | Azure CLI, na naka-sign in gamit ang `az login` ([i-install ito](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Isang role | **Foundry User** sa project mo o sa Foundry resource nito (tingnan sa ibaba) |
| Python | 3.11 hanggang 3.14. Hihinto ang mga script at magpapakita ng mensahe kung wala sa saklaw na ito ang bersyon. Gumamit ang live na pagsubok namin ng Python 3.13.14 sa Windows. Pumasa ang mga offline na pagsubok namin sa Windows gamit ang Python 3.11, 3.12, 3.13 at 3.14 |
| Espasyo sa disk | humigit-kumulang 110 MB para sa mga Python package |
| Oras | minsan lang sinukat sa Windows, kaya hindi ito garantiya: umabot nang humigit-kumulang 10 segundo ang script 01 at 24 segundo ang script 03 (umabot nang humigit-kumulang 11 segundo ang paggawa sa agent), umabot nang humigit-kumulang 36 segundo ang script 04 na may `--limit 5` at humigit-kumulang 78 segundo ang buong script 04. Maaaring magdagdag ng halos isang segundo ang pag-sign in habang sinusubukan ng sign-in library ang iba pang pinagmumulan ng kredensyal bago gamitin ang `az login` session mo. Maaaring mas matagal ang unang pagsisimula ng bawat script dahil naglo-load ang Python ng malalaking package (30 hanggang 60 segundo sa ilan sa aming mga offline na pagsubok sa abalang Windows computer) |

Kung hindi mo pa naihahanda ang Python para sa kurso, magsimula sa [Paano patakbuhin ang code](../../0-course-setup/how-to-run.md).

### Ang Role na Kailangan Mo: Foundry User

**Foundry User** ang role na may pinakamababang kinakailangang pahintulot na inirerekomenda ng Microsoft Learn para sa mga taong gumagawa at sumusubok ng mga agent at gumagamit ng mga naka-deploy na modelo. Ito ang hingin mo, hindi Owner o Contributor. **Hindi namin napatunayang sapat ang Foundry User (HINDI NAPATUNAYAN):** mayroon ding mas malawak na mga role ang account na ginamit namin sa live na pagsubok, kaya hindi ipinapakita ng pagsubok kung ano ang kayang gawin ng Foundry User lamang.

* **Pangalan:** dating tinatawag na **Azure AI User** ang Foundry User hanggang pinalitan ng Microsoft ang mga pangalan ng Foundry role. Hindi nagbago ang mga pahintulot. Maaaring lumabas pa rin ang lumang pangalan sa mas lumang mga pahina at ilang bahagi ng portal habang unti-unting isinasagawa ang pagpapalit ng pangalan.
* **Saklaw:** Sinasabi ng pahina ng role ng Microsoft na italaga ito sa **resource ng Foundry**, at sinasabi ng pangkalahatang-ideya ng SDK na sa **proyekto ng Foundry**. Hilingin ito sa proyekto, at kung hindi pa rin gumana ang pag-sign in o mga tawag, hilingin ito sa resource. Hindi namin napatunayan kung aling saklaw ang sapat para sa bawat tawag sa dagdag na ito.
* **Hindi nito magagawa:** lumikha ng mga proyekto o account, mamahala ng mga deployment ng modelo, o mag-publish ng mga agent. Hindi kailangan ng dagdag na ito ang alinman sa mga iyon.
* **Ang mga read-only na lookup:** binabasa ng mga script 01 at 04 ang mga detalye ng iyong deployment, at inililista sa bahagi 2 ang mga deployment at koneksyon. Gumana ang mga lookup na ito sa aming aktuwal na pagpapatakbo, pero may mas malawak na mga role ang account, kaya hindi namin napatunayan kung ang Foundry User lang ay makakabasa sa mga ito. Kung tinanggihan ang isang lookup, sinasabi ng script na ang pagkakakilanlan ng modelo ay `UNVERIFIED` at nagpapatuloy gamit ang deployment na pinangalanan mo. Hindi ito kailanman lilipat sa iba.
* **Sino ang magbibigay nito:** isang may-ari ng proyekto o resource. Sa portal ng Foundry, bubuksan ng may-ari ang **Manage**, pagkatapos ay **Project details**, pagkatapos ay **Users**, pagkatapos ay **Add user**.
* **Sa mga script:** Ipinapayo ng Microsoft Learn na gamitin ang ID ng depinisyon ng role sa halip na pangalan nito habang unti-unting ipinapatupad ang pagpapalit ng pangalan. Walang role na itinatalaga ang dagdag na ito sa code, kaya hindi nito kailangan ang alinman sa dalawa.

Hindi kailanman gumagamit ng API key ang mga script. Nilalaktawan ng mga key ang mga pagsusuri ng role, kaya Microsoft Entra ID lang ang ginagamit namin. Nasa [pahina ng role](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) ang mga detalye.

### Rehiyon at Quota

Matatagpuan ang isang deployment sa iisang rehiyon ng Azure, at hindi iniaalok ang bawat modelo sa bawat rehiyon. Kumokonsumo ang bawat deployment mula sa **quota**: isang limitasyong itinatakda batay sa subscription, rehiyon at modelo, at sinusukat sa mga token kada minuto. Kung maraming mag-aaral ang gumagamit ng iisang deployment, o patakbuhin mo nang sunod-sunod ang script 04 nang ilang beses, maaaring sumagot ang serbisyo ng **HTTP 429** (masyadong maraming kahilingan). Sinasabi ng script na Rate o quota limit (HTTP 429). Maghintay nang isang minuto at patakbuhin itong muli, o humingi sa iyong tagapagturo ng mas malaking quota. Para sa mas maliit na pagpapatakbo, gamitin ang `python 04_agent_framework.py --limit 5`. Maaaring kailanganin ng ibang role para matingnan ang quota, kaya magtanong sa iyong tagapagturo.

Magbasa pa sa mga pahina ng Microsoft tungkol sa [mga quota](https://learn.microsoft.com/azure/foundry/how-to/quota) at [pagkakaroon sa mga rehiyon](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Gastos

> **Hindi libre ang pagpapatakbo ng mga script na ito.** Minsan naming sinukat ang bilang ng mga kahilingan at token sa aktuwal na pagpapatakbo, pero hindi kami nagbibigay ng mga presyo at hindi namin masasabi kung magkano ang nagastos. Gamitin ang bahaging ito para tantiyahin ang gastos bago magpatakbo ng anuman.

* Sinisingil ang mga karaniwang uri ng deployment **bawat token**: para sa mga token sa prompt mo at sa sagot. Ang isang *nakalaang* uri ng deployment ay naniningil kada oras para sa nakareserbang kapasidad, ginagamit man ito sa pagproseso ng mga kahilingan o hindi. Ipinapakita ng script 01 ang uri ng iyong deployment.
* Sinisingil ang pagpapatakbo ng agent para sa mga tawag nito sa modelo, pati na rin sa anumang tool na pinapatakbo ng serbisyo. Walang tool na pinapatakbo sa panig ng serbisyo ang ginagamit ng dagdag na ito.
* Hindi kami nagbibigay ng mga presyo dahil nakadepende ang mga ito sa modelo, rehiyon at uri ng deployment. Gamitin ang [gabay sa pagtantiya ng mga gastos](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) kasama ang sarili mong talaan ng presyo.

| Script | Mga ipinadalang kahilingan (kahit man lang) | Mga tawag sa modelo sa mga ito (kahit man lang) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| ang listahan sa bahagi 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (lahat ng 20 tanong) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (lahat ng 20 tanong) | 41 | 40 |

*Kasama sa mga kahilingan* ang mga read-only na lookup at ang mga tawag para gumawa at magtanggal ng agent. *Ang mga tawag sa modelo* ay ang mga kahilingan sa Responses na gumagamit ng mga token. Ang mga bilang ay **mga minimum**: ipinapalagay ng mga ito na isang beses tatawagin ng modelo ang tool para sa tanong tungkol sa tool, at hindi ito tatawag kailanman para sa tanong tungkol sa paglalagay ng label. Kung mas madalas nitong tawagin ang tool, mas maraming kahilingan ang ipapadala ng script, hanggang sa nakapirming limitasyon. Sa aming aktuwal na pagpapatakbo, nagpadala ang buong script 04 ng 49 na kahilingan, 45 dito ay mga tawag sa modelo, dahil sa Ruta 2 ay tinawag ng modelo ang tool para sa isang tanong tungkol sa paglalagay ng label. Para sa script 05, ang minimum ay isang lookup ng deployment at isang tawag sa modelo sa bawat tanong sa bawat isa sa dalawang pagpapatakbo. Sa tuwing nilo-load ng modelo ang skill o binabasa nito ang isa sa mga file nito, nagpapadala ang pagpapatakbo B ng isa pang tawag sa modelo (hanggang 3 pa sa bawat tanong), at inuulit sa bawat isa sa mga tawag na iyon ang teksto ng skill, kaya dumarami ang mga input token. Sa aming iisang aktuwal na pagpapatakbo, `--limit 5` gumawa ng 13 tawag sa modelo (5 sa pagpapatakbo A at 8 sa pagpapatakbo B), at nagbasa ang pagpapatakbo B ng 6,706 input token kumpara sa 624 sa pagpapatakbo A.

Gumagamit ang buong pagpapatakbo ng script 04 ng humigit-kumulang 10,000 hanggang 15,000 token. Tantiya lamang ito batay sa laki ng mga prompt. Nagsukat kami ng humigit-kumulang 12,400 token sa aming iisang aktuwal na pagpapatakbo, para sa dalawang ruta. Ipinapakita ng script 04 ang aktuwal na kabuuan kapag natapos na ito.

* Maaaring abutin ng 8 hanggang 24 na oras bago lumabas sa Azure ang datos ng gastos. Nagpapadala ng mga alerto ang badyet sa Azure Cost Management, pero hindi nito pinipigilan ang paggastos. Tingnan ang [Pamahalaan ang mga gastos](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Tanggalin ang mga hindi mo na kailangan (tingnan ang [Hakbang 9](#step-9-clean-up)).

## Mga Hakbang

Patakbuhin ang bawat command mula sa folder na ito (`lessons/X-Extras/X3-Foundry`), sa iisang terminal window.

### Hakbang 1: Gumawa ng virtual environment at i-install ang mga package

Ang **virtual environment** ay isang pribadong folder para sa mga Python package. Kapag gumamit ka nito, maihihiwalay ang mga package na ito sa `ai4beg` environment ng kurso.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS o Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` nagtatakda ng eksaktong mga bersyong sinubukan namin. May mga mas bagong bersyon, at hindi namin sinubukan ang mga iyon. Kung mag-a-upgrade ka, patakbuhin muna ang mga offline na pagsusuri (tingnan ang [Patakbuhin ang mga Offline na Pagsusuri](#run-the-offline-tests)).

### Hakbang 2: Mag-sign in

```text
az login
```

May bubukas na browser window. Piliin ang account na may **Foundry User** role. Kung kabilang ka sa ilang tenant (mga organisasyon), idagdag ang `--tenant <your-tenant-id>` para mapili ang tama.

Ginagamit ng mga script ang `DefaultAzureCredential`, na naghahanap ng pag-sign in sa iyong computer, kasama ang iyong `az login` session. Sinusubukan nito ang ilang mapagkukunan nang sunod-sunod, at ang una ay isang hanay ng `AZURE_` mga environment variable. Kung nagtakda ka ng mga ganitong variable para sa ibang gawain, maaaring mag-sign in ka nito gamit ang ibang pagkakakilanlang iyon. Kung magulat ka sa isang error sa pahintulot, alisin ang mga variable na iyon sa terminal na ito, at patakbuhin ang `az account show` para makita kung aling account `az login` ang ginagamit nito.

### Hakbang 3: Magtakda ng dalawang environment variable

Ang **environment variable** ay isang pinangalanang setting na ipinapasa ng iyong terminal sa mga programang pinapatakbo mo mula rito. Mula sa dalawang setting na ito kinukuha ng mga script ang kanilang mga setting:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS o Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Palitan ang bawat placeholder, kasama ang mga angle bracket.

* **`FOUNDRY_PROJECT_ENDPOINT`:** buksan ang [ai.azure.com](https://ai.azure.com) naka-on ang **New Foundry** toggle, piliin ang iyong proyekto, at kopyahin ang endpoint ng proyekto mula sa welcome page nito. Tinatawag ito ng ilang pahina na *Home* o *Overview*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** ang *pangalan* ng deployment, hindi ang pangalan ng modelo. Hanapin ito sa ilalim ng **Build**, pagkatapos ay **Models** (sa ilang pahina ay nakasulat ang **Build**, pagkatapos ay **Deployments**). Nagbabago-bago ang mga pangalan ng menu, kaya kung hindi mo ito mahanap, magtanong sa iyong tagapagturo.

Ito lang ang dalawang setting na binabasa ng mga script. Binabasa rin ng library para sa pag-sign in ang sarili nitong `AZURE_` mga variable (tingnan ang Hakbang 2). Walang `.env` file na binabasa ang mga script, at walang default ang alinman sa mga setting. Sadyang ganito ito: hindi kailanman makakagamit ang script ng modelong hindi mo pinili. Kung may nawawalang setting, hihinto ang script at sasabihin ito sa iyo. Huwag maglagay ng mga key sa mga variable na ito, at huwag i-commit ang mga ito. Kailangan mong itakda muli ang mga ito sa bawat bagong terminal window.

### Hakbang 4: Ipadala ang iyong unang response

```text
python 01_first_response.py
```

Dalawang bagay ang ginagawa ng script:

1. Hinahanap nito **ang deployment mo** na read-only (at ipinapakita nito kung ano ang sinasabi ng proyekto na nasa likod ng pangalan: ang publisher, modelo, bersyon nito, uri ng deployment at mga kakayahan. Palayaw lang ang pangalan ng deployment, kaya basahin ang ulat na ito bago magtiwala sa anumang sagot. Hindi maipapakita ng ulat ang cloud, rehiyon o patakaran sa pag-upgrade: tingnan ang mga ito sa portal, at tingnan ang petsa ng) pagtigil sa paggamit ng modelo [Naghahanda ito ng isang maikli at kathang-isip na prompt](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Ipaliwanag kung ano ang perceptron sa isang pangungusap. (kasama ang) , at ipinapakita ang sagot, ang pangalang iniulat ng serbisyo sa `responses.create`linya `Model:` sa aming aktuwal na pagpapatakbo, pangalan ng deployment ang iniulat nito, kaya basahin ang ulat ng deployment sa itaas para malaman ang aktuwal na modelo (, ang latency at bilang ng mga token. Kasama sa latency ang unang pag-sign in mo.)Gastos: 2 kahilingan, 1 tawag sa modelo. Kung tinanggihan ang lookup, sinasabi ng script na ang pagkakakilanlan ng modelo ay

HINDI BERIPIKADO **at ipinapadala nito ang prompt sa deployment na pinangalanan mo. Hindi ito kailanman susubok ng ibang deployment.** Hakbang 5: Magbasa tungkol sa mga koneksyon ng modelo

### opsyonal (Buksan ang)

. Bahagi A ay gabay para sa tagapagturong nagse-set up ng koneksyon. Bahagi B ay read-only na pagsasanay para sa mga mag-aaral: kopyahin ang maikling script sa [`02_model_connections.md`](02_model_connections.md)at patakbuhin ito para ilista ang mga deployment at koneksyon ng iyong proyekto `list_models.py` mga pangalan, modelo at uri lamang, hindi kailanman mga address o key (Gastos: 2 kahilingan, walang tawag sa modelo.).

```text
python list_models.py
```

Hakbang 6: Gumawa, tawagan at tanggalin ang prompt agent

### Gumagawa ang script ng prompt agent na may natatangi at pansamantalang pangalan

```text
python 03_prompt_agent.py
```

na sinusundan ng 12 random na character (`ai4beg-disposable-` , binabasa muli ang nakaimbak na bersyon para ipakita kung aling modelo)o koneksyon (ang ginagamit nito, nagtatanong dito ng isang tanong tungkol sa paglalagay ng label at isang tanong tungkol sa tool, at pagkatapos ay tinatanggal ang agent sa loob ng) block, kaya naisasagawa ang paglilinis kahit may pumalyang anuman. Gastos: 6 na kahilingan, 3 tawag sa modelo. Umabot nang humigit-kumulang 11 segundo ang paggawa sa agent sa aming aktuwal na pagpapatakbo, kaya huwag ihinto ang script habang naghihintay ito. `finally` Hakbang 7: Ihambing ang dalawang ruta ng Agent Framework

### Subukan muna ang maliit na pagpapatakbo, pagkatapos ay ang buo:

unang N lang sa 20 tanong ang itinatanong nito. Magkapareho ang mga tanong, tagubilin at tagasuri para sa dalawang ruta, kaya kung may pagkakaiba, nagmumula ito sa kung sino ang may-ari ng agent

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` tingnan ang (Sino ang May-ari ng Ano? [. Gumagawa ang Ruta 2 ng isang pansamantalang agent na tinutukoy batay sa pangalan at bersyon, at tinatanggal ito sa dulo. Kung hindi available ang modelong o koneksyong pinangalanan mo, o may iba pang pumalya, hihinto ang script at magpapakita ng malinaw na mensahe. Hindi ito lilipat sa ibang modelo.](#who-owns-what))Sinusuri rin ng script ang landas ng tool. Tumatanggap lang ng string na may 1 hanggang 60 character ang tool na

, at hindi kailanman ipinapasa sa function ang mga argumentong hindi pasok sa mga limitasyon. `lookup_lesson`Hakbang 8: Patakbuhin ang parehong mga tanong nang mayroon at walang agent skill

### opsyonal (Ang)

```text
python 05_agent_skill.py --limit 5
```

agent skill **ay isang folder na may file na pinangalanang** : maikling paglalarawan sa itaas at mga tagubilin sa ibaba nito. Bukas na espesipikasyon ang format `SKILL.md`ang espesipikasyon ng Agent Skills, na naka-link mula sa pahina ng Agent Framework sa (Mga Sanggunian [, at binabasa ng Microsoft Agent Framework ang mga ganitong folder mula sa sarili mong disk. Ang skill sa folder na ito ay](#references)): simpleng teksto na may payo sa pagresolba ng tabla para sa limang label. Ipinapakita ng script ang bawat hakbang: [`skills/support-triage/`](skills/support-triage/SKILL.md)Tuklasin

1. **Binabasa ng iyong code ang folder. Pangalan at paglalarawan lang ng skill ang sinasabi sa modelo..** I-load
2. **Kapag may tanong na angkop dito, hinihiling ng modelo ang skill gamit ang pangalan nito.** ang (tool `load_skill` . Ibinabalik ng iyong code ang teksto ng). Ang iyong code ang nagpapatakbo sa tool, hindi ang serbisyo. `SKILL.md`Magbasa pa
3. **Maaaring humingi ang modelo ng isang karagdagang file mula sa folder.** ang (tool `read_skill_resource` . Gumagamit ang Pagpapatakbo A ng rubric ng kurso lamang. Gumagamit ang Pagpapatakbo B ng parehong rubric, mga tanong at tagasuri, kasama ang skill. Ipinapakita ng script ang dalawang iskor pati ang mga denominator ng mga ito, kung ilang tanong ang nag-udyok sa modelo na i-load ang skill, at ang mga karagdagang kahilingan at token na ginamit ng skill. Maaaring hindi kailanman i-load ng modelo ang skill, at sinasabi ito ng script kapag nangyari iyon.).

Hindi maipapakita ng isang pagpapatakbo na may 5 o 20 tanong kung nakatutulong ang isang skill **at nagdaragdag ng mga token at kahilingan ang isang skill.**, .

**Walang nakaimbak sa iyong proyekto.** Ang Ruta 1 ay pinamamahalaan ng application, kaya nasa proseso mo ng Python ang skill at walang agent, skill o iba pang object na ginagawa ng script sa proyekto. Walang kailangang tanggalin. Hindi ginagamit ng dagdag na ito ang feature ng Foundry para sa mga skill sa panig ng serbisyo, na inilalarawan ng Microsoft Learn bilang preview; ang suporta sa skill na ginagamit dito ay nasa stable `agent-framework-core` package na na-install mo na, kaya `requirements.txt` walang binago.

Isinasagawa ng script ang offline na pagsusuri sa ibaba sa folder bago magpadala ng anumang kahilingan, at hihinto ito kung hindi pumasa rito ang skill.

#### Suriin ang Skill Bago Ito Gamitin

Teksto ang isang skill na susundin ng modelo, kaya ituring ito na parang code na na-download mo. Gumamit lamang ng mga skill mula sa mga pinagkakatiwalaan mong source, at basahin ang bawat file. Ganoon din ang payo sa dokumentasyon ng Agent Framework. Awtomatikong inilalapat ang checklist na `skill_review.py` ito:

* Kapareho ng pangalan ng folder ang `name` sa `SKILL.md` (maliliit na titik, digit at iisang gitling lamang, hanggang 64 na character), at naroon ang `description` at hanggang 1024 na character ito.
* Mga field lang mula sa detalye ng Agent Skills ang pinapayagan. `allowed-tools`, na paunang nagbibigay ng pahintulot sa mga tool, ay tinatanggihan.
* Mga `.md` at `.txt` file lang, hanggang 10 file, tig-8,000 byte at 20,000 byte lahat-lahat. Walang script, nakatagong file, link o kakaibang byte.
* Walang web address at walang code block. Walang alinman sa mga ito ang skill na puro teksto.
* Walang pananalitang nagtatangkang mangibabaw sa application, gaya ng “balewalain ang mga naunang tagubilin” o “ibunyag ang iyong mga tagubilin.”
* May umiiral na file na pinapangalanan ng `SKILL.md` bawat isa.

Pagkatapos, **ikaw** ang magbasa ng teksto: sinasabi lang ba nito ang inilalarawan ng paglalarawan nito? Inuutusan ba nito ang modelo na gumawa, magtago o magpadala ng anuman? Hindi ito kayang hatulan ng script. Ino-off ng script ang mga prompt ng kumpirmasyon para sa dalawang read-only na skill tool, na katanggap-tanggap lamang para sa folder na nakapasa sa pagsusuring ito. Kailangang naka-on ang mga prompt para sa skill na may mga script, at walang ganitong skill sa dagdag na ito.

### Hakbang 9: Maglinis

* Tinatanggal ng mga script 03 at 04 ang agent na ginagawa ng mga ito. Walang ginagawa ang script 05 sa iyong proyekto. Gayunpaman, buksan ang listahan ng mga agent ng iyong proyekto sa portal ng Foundry, hanapin ang mga pangalang nagsisimula sa `ai4beg-disposable-`, at tanggalin ang anumang natira. Kung hindi mo makita ang listahan, magtanong sa iyong instructor.
* Ayon sa Microsoft Learn, pinananatili bilang default nang 30 araw ang data ng tugon, at hindi ito tinatanggal ng mga script. Maaari mong [tanggalin ang nakaimbak na tugon gamit ang ID nito](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Kung gumawa ka ng resource group para lamang sa araling ito, hilingin sa may-ari nito na tanggalin ito para maalis ang lahat ng nasa loob. Gawin lamang ito kapag wala nang iba pang laman doon, dahil kapag nagtanggal ng resource group, matatanggal din ang mga deployment nito.
* Isara ang terminal window para maalis dito ang mga variable ng kapaligiran.

## Paano Basahin ang Output

Nagpi-print muna ang bawat isa sa mga script 01, 03, 04 at 05 ng linyang **Napatunayan nang live** sa simula (sinasabi nito kung ano ang pinatakbo nang live at kung ano ang hindi). Pagkatapos nito:

* **Ipinapakita ng ulat ng deployment** (sa script 01 at sa simula ng script 04) ang publisher, modelo, bersyon, uri ng deployment at mga kakayahan. Kung nakasulat dito ang **HINDI NAPATUNAYAN**, hindi kumpirmado ang pagkakakilanlan ng modelo: tingnan ang deployment sa portal at itala ang nalaman mo.
* **`Score: N of M correct; ...`** palaging ipinapakita ang denominator nito. Sinusundan ito ng **talahanayan ng pagkalito** . Ang bawat row ay ang inaasahan naming label, at ang bawat column ay ang sinabi ng modelo, kaya pagkakamali ang numerong wala sa dayagonal.
* **`Review one error by hand`** tinutukoy nito ang unang maling sagot para mabasa mo ito (tingnan ang [Pagsasanay sa ebalwasyon](#evaluation-exercise)).
* **`Usage`:** sa script 03, *ang mga tawag* ang bilang ng mga kahilingan sa modelo. Sa script 04, *ang mga tanong* ang bilang ng mga pagtakbo ng agent, kasama ang tanong sa tool, kaya isa itong dagdag kumpara sa bilang ng mga tanong na may label. Saklaw ng mga token ang bawat kahilingan, pati ang dagdag na kahilingan pagkatapos tumawag ng tool.
* **`Tool check`** ipinapakita ang mga argumentong ipinadala ng modelo, ang resulta, at ang huling linyang nagsasabing `The answer contains the lesson path the tool returned: yes` tinawag o `no`. Maaaring mangahulugan ang `no` na hindi tinawag ng modelo ang tool, o binale-wala nito ang resulta.
* **`Side by side`** (inilalatag ng script 04) ang dalawang ruta nang magkatabi: ang score, mga sagot na hindi label, karaniwang latency, mga token at linya ng tool.
* Sa Ruta 2, nagtatala ang Agent Framework ng isang abisong hindi ipinapadala ang mga deklarasyon ng tool kasama ng kahilingan ng agent. Inaasahan ito: nakasaad na ang tool sa nakaimbak na bersyon, at ang tawag lang ang pinapatakbo ng iyong code.
* **Ini-print ng script 05** para sa bawat pagtakbo ang score pati ang denominator nito, paggamit at `Model calls counted from the responses`, na kinukuha mula sa mga tugon at hindi tinatantiya. Idinaragdag ng Pagtakbo B ang `The model loaded the skill for N of M questions` at mga tawag sa skill tool, gaya ng `load_skill(support-triage)`. Kung nakasulat dito ang `The model never called a skill tool`, walang naging epekto ang skill sa pagtakbong iyon. Ipinapakita ng talahanayang magkatabi ang naging halaga ng skill sa mga tawag sa modelo at mga token.

## Pagsasanay sa ebalwasyon

Maliit na ebalwasyon din ang script 04. Sinusukat mo kung gaano kahusay nilalagyan ng label ng bawat ruta ang mga tanong, at nagsasanay kang mag-ulat nang tapat sa resulta. Ang mga tanong ay ang takdang set ng 20 inimbentong tanong sa [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), apat para sa bawat label: `setup`, `notebook`, `concept`, `ethics` at `other`. Kapareho ito ng file na nasa dagdag na Foundry Local, kaya maaari mong paghambingin ang dalawa sa ibang pagkakataon.

1. **Maghula muna.** Bago patakbuhin ang script 04, isulat kung ilan sa 20 tanong sa palagay mo ang masasagot nang tama ng bawat ruta, at kung aling label sa palagay mo ang pinakamadalas mapagkamalan.
2. **Patakbuhin ito.** Patakbuhin ang `python 04_agent_framework.py --limit 5`, at pagkatapos ay ang buong pagtakbo.
3. **Basahin ang pamantayan sa pagmamarka.** Payak na Python ang pagmamarka at walang kinalaman dito ang modelo. Kinukuha nito ang sagot ng modelo, ginagawang maliliit na titik, pinananatili ang unang salita (mga titik lamang), at inihahambing ito sa **tamang label**, ang sagot na napagpasyahan naming tama bago pa makita ng anumang modelo ang tanong. Kung hindi kabilang sa limang label ang salita, o walang laman ang sagot, itinuturing itong `invalid`. Kung ibang label naman ito, maling sagot iyon.
4. **Isulat ang denominator.** Iulat bilang “N sa 20,” hindi porsiyento lang. Kung ginamit mo ang `--limit`, mas maliit ang N.
5. **Basahin ang talahanayan ng pagkalito.** Hanapin ang pinakamalaking bilang sa labas ng dayagonal.
6. **Suriin nang mano-mano ang isang error.** Ini-print ng script 04 ang unang maling sagot para sa bawat ruta, kung mayroon. Pagpasiyahan kung ito ay *pagkakamali ng modelo*, isang *mapagtatalunang label* (maaari ring piliin ng isang tao ang label ng modelo), o *problema sa tagamarka*. Halimbawa, mamarkahang `invalid` ang sagot na “Sa tingin ko, tanong ito tungkol sa setup” dahil “i” ang unang salita nito. Maaaring tama ang modelo, pero mahigpit ang tagamarka.
7. **Tingnan ang latency at paggamit.** Ihambing ang karaniwang latency at mga token ng dalawang ruta. Kasama sa unang tawag ang pag-sign in mo, at nangangailangan ng dagdag na kahilingan ang tanong sa tool, kaya maingat na suriin ang mga numerong ito. Maaari ring ilihis ng tool ang modelo mula sa gawaing paglalagay ng label: sa live na pagtakbo namin, namarkahang `invalid` ang isang sagot sa Ruta 2 dahil tinawag ng modelo ang `lookup_lesson` sa tanong na kailangang lagyan ng label at sumagot ito ng landas ng aralin sa halip na label.
8. **Itala ito.** Itala ang score pati ang denominator nito, modelo at bersyon mula sa ulat ng deployment, uri ng deployment, petsa, at anumang pagbabagong ginawa mo sa mga tagubilin. Huwag mag-ulat ng score na hindi inilimbag ng sarili mong pagtakbo. Sadyang walang nakasaad na score sa README na ito.

Tandaan ang dalawang limitasyon. Walang sinasabi tungkol sa kung aling ruta ang mas mahusay ang pagkakaiba ng isa o dalawang sagot: napakakaunti ng 20 tanong, at maaaring magkaiba ang sagot ng modelo sa bawat pagkakataon. Hindi rin ino-on ng mga script ang tracing o ebalwasyon sa panig ng serbisyo. Parehong iniaalok ng Foundry ang mga ito. Kung gusto ng instructor mo na subukan mo ang mga ito, gumamit ng inimbento o may pahintulot na data, alisin muna ang personal na detalye, at panatilihing maliit ang pagtakbo. Huwag gumamit ng modelo bilang tagamarka rito dahil gusto namin ng score na maaari mong suriin nang mano-mano.

Mga opsyonal na pagsasanay:

* Patakbuhin nang dalawang beses ang buong script nang walang binabago. Nagbago ba ang mga score? Ano ang ipinahihiwatig nito tungkol sa isang pagtakbo lang?
* Bago ito patakbuhin, tantiyahin ang mga token at gastos gamit ang [talahanayan ng Gastos](#cost) at ang listahan ng presyo mo. Makalipas ang isang araw, ihambing ang tantiya mo sa Azure Cost Management.
* Magdagdag ng keyword sa isang aralin sa `LESSONS` sa `foundry_common.py`, para `lookup_lesson` makahanap ng paksang interesado ka. Pagkatapos, patakbuhin ang mga offline na pagsusuri.

## Responsableng Paggamit

* **Lumalabas sa iyong computer ang teksto mo.** Ipinapadala ang prompt sa isang cloud service. Magpadala lamang ng inimbento o may pahintulot na teksto, at huwag kailanman magpadala ng mga sikreto o personal na data. Inimbento ang 20 tanong dito.
* **Hindi benchmark ang score mula sa 20 tanong.** Iulat ito kasama ang denominator nito, bersyon ng modelo, uri ng deployment, petsa at anumang pagbabagong ginawa mo sa mga tagubilin.
* **Suriin ang teksto ng modelo, kahit pagkatapos tumawag ng tool.** Nagbabalik ang tool ng landas ng aralin mula sa nakapirming talahanayan, pero teksto pa rin ng modelo ang pangungusap sa paligid nito.
* **Teksto ang isang skill na sinusunod ng modelo.** Gumamit lamang ng mga skill na pinagkakatiwalaan mo, basahin ang bawat file bago gamitin ito, at panatilihing naka-off ang script at mga prompt ng pag-apruba maliban kung nasuri mo na kung ano ang pinapatakbo ng mga ito (tingnan ang [Suriin ang Skill Bago Ito Gamitin](#review-a-skill-before-you-use-it)). Hindi ginagarantiya ng skill na tama ang mga sagot: maaari rin itong magdagdag ng mga token, gastos at bagong pagkakamali.
* **Kailangan ng mga pananggalang ang mga tool.** `lookup_lesson` tumatanggap ng isang maikling string, nagbabasa ng nakapirming talahanayan sa memorya, at hindi kailanman umaakses ng mga file o network. Hindi ito pinapatakbo kapag mali ang pagkakabuo ng mga argumento. Bigyan lamang ng tool ang modelo kung ayos lang sa iyo na patakbuhin ang anumang argumentong ipadadala nito.
* **Huwag maglagay ng mga sikreto sa mga file.** Microsoft Entra ID ang ginagamit ng mga script, hindi mga key. Huwag isama sa git ang mga key, token at `.env` file. Hindi sikreto ang endpoint ng proyekto, pero huwag itong i-post sa mga pampublikong isyu.
* **Pinagsasaluhang gastos at quota.** Pinagsasaluhan ng lahat ng makakatawag sa isang deployment ang quota at singil nito. Sabihan ang instructor mo bago patakbuhin ang script 04 sa klase, at tanggalin ang anumang ginawa mo.
* **Pinakamababang pribilehiyo.** Gamitin ang Foundry User, at huwag kailanman magbahagi ng Owner account.
* **Nagre-retire ang mga modelo.** Maaaring huminto sa takdang petsa ang deployment na gumagana ngayon. Tingnan ang [iskedyul ng pagretiro](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) bago umasa sa isang modelo.

Para sa karagdagang impormasyon tungkol sa responsableng pagbuo ng AI, tingnan ang [aralin ng kurso tungkol sa Etika sa AI](../../7-Ethics/README.md).

## Pag-troubleshoot

Kapag nagbalik ng error ang serbisyo, sadyang maikling paliwanag lang ang inililimbag ng mga script. Hindi kailanman inililimbag ng mga ito ang endpoint mo, katawan ng kahilingan o hilaw na teksto ng error, at nagtatapos ang paliwanag sa “Walang ibang modelo, koneksyon o endpoint na sinubukan.”

| Ang nakikita mo | Ang kahulugan nito | Ang susubukan |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (o katulad na mensahe para sa `FOUNDRY_MODEL_DEPLOYMENT`) | may nawawalang setting sa terminal na ito | gawin ang [Hakbang 3](#step-3-set-two-environment-variables) sa parehong window |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | hindi aktibo ang virtual environment, o hindi natapos ang pag-install | ulitin ang [Hakbang 1](#step-1-create-a-virtual-environment-and-install-the-packages) at i-activate ang environment sa window na ito |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | nasa labas ng sinusuportahang saklaw ang bersyon ng Python mo | gumawa ng virtual environment gamit ang Python 3.11 hanggang 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 o 403, o walang nakitang pag-sign in | patakbuhin ang `az login`, hilingin sa may-ari na suriin ang tungkulin mo, at tingnan kung may natirang `AZURE_` mga variable (Hakbang 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | mali ang endpoint o pangalan ng deployment | kopyahin muli ang dalawa mula sa portal. Pangalan ng deployment ang kailangan, hindi pangalan ng modelo |
| `The service rejected the request (HTTP 400). ...` | maaaring wala, hindi available o hindi magamit para sa tawag na ito ang deployment. Sa live na pagtakbo namin, ganito rin ang nangyari sa kathang-isip na `<connection-name>/<model-name>` sanggunian | magtanong sa instructor mo, at tiyaking gumagana ang modelo nito sa Responses API at sa mga tool |
| `Rate or quota limit (HTTP 429). ...` | ubos na ang quota ng deployment | maghintay ng isang minuto at patakbuhin muli, gamitin ang `--limit 5`, o humiling ng dagdag na quota |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | walang natanggap na sagot sa kahilingan | suriin ang network mo, anumang VPN o proxy, at endpoint ng proyekto mo |
| isang mensaheng nagsasabing *koneksyon* sa halip na *deployment* | itinakda mo `FOUNDRY_MODEL_DEPLOYMENT` sa isang project connection, at nawawala ito, hindi available o hindi pinapayagan | basahin [`02_model_connections.md`](02_model_connections.md). Hihinto ang script at hindi susubok gumamit ng native deployment bilang fallback |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | walang nakuhang magagamit na sagot sa paghahanap. Ibig sabihin ng HTTP 404, walang deployment na may ganoong pangalan ang iyong proyekto. Ibig sabihin ng HTTP 401 o 403, maaaring wala kang pahintulot na magbasa ng mga deployment | magpapatuloy ang pagpapatakbo. Para sa 404, tingnan ang pangalan. Para sa 401 o 403, magtanong sa iyong instructor. Alinman dito, tingnan ang deployment sa portal at itala ang nakita mo |
| `Stopped during <stage>.` | pinapangalanan ng script 04 ang hakbang kung saan ito huminto, saka ipinapaliwanag ang sanhi gaya ng nasa itaas | ayusin ang sanhi, saka patakbuhin muli |
| `The skill folder failed the offline review, so no request was sent (N problems)` | nakakita ang script 05 ng problema sa `skills/support-triage/`, gaya ng nabagong pangalan, link o script. Walang ipinadala sa serbisyo | basahin ang bawat naka-print na problema, ayusin ang file, o ibalik ito gamit ang `git checkout -- skills`. Huwag i-off ang mga pagsusuri |
| `The model never called a skill tool, so the skill had no effect on this run.` | sumagot ang modelo batay lamang sa rubric, na pinapayagan. Iniaalok ang isang skill, hindi ito ipinipilit | walang sira. Basahin ang score bilang pagpapatakbong walang skill. Subukan muli, o basahin ang tanong para malaman kung akma ito sa paglalarawan ng skill |
| `WARNING: could not delete the disposable agent '<name>' ...` | nabigo ang paglilinis, kaya maaaring naroon pa rin ang agent | idelete ito sa Foundry portal. Nagsisimula sa `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) o `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | sumagot ang modelo nang hindi ginagamit ang tool | minsan ay ganito ang ginagawa ng mga modelo. Patakbuhin muli at iulat ang resulta kung ano ito. Hindi angkop sa lab na ito ang modelong hindi kailanman tumatawag ng mga tool |
| `N answers did not end normally: ...` | maagang pinahinto ng serbisyo ang ilang sagot, kaya maaaring mas mababa ang score kaysa sa aktuwal | basahin ang naka-print na dahilan at subukan muli |
| nagla-log ang Agent Framework ng abiso tungkol sa mga deklarasyon ng tool (Ruta 2) | inaasahan, tingnan ang [Paano Basahin ang Output](#how-to-read-the-output) | walang kailangang gawin |
| tumangging tumakbo ang PowerShell `Activate.ps1` | pinaghihigpitan ang pagpapatakbo ng mga script sa iyong computer | patakbuhin ang Python nang direkta mula sa environment: `.venv\Scripts\python.exe 01_first_response.py` |
| mabagal ang unang pagsisimula | malalaki ang mga package | maghintay. Sa ilan sa aming mga offline na pagpapatakbo, tumagal nang 30 hanggang 60 segundo ang bawat pagsisimula sa isang abalang Windows computer. Sa aming live run, humigit-kumulang 10 segundo ang itinagal ng script 01 sa kabuuan |

## Ang mga Sinubukan Namin at ang mga Hindi Namin Sinubukan

| Ano | Katayuan | Mga Detalye |
|---|---|---|
| Ang mga offline na pagsusuri sa `tests/` | **Naipatupad** | pumasa ang lahat ng ito sa Windows gamit ang Python 3.11, 3.12, 3.13 at 3.14: sa 3.13.14 sa aming lab environment, at sa iba pa sa isang bagong virtual environment na ginawa mula sa `requirements.txt`. Sinusuri ng mga ito ang mga hugis ng request, scorer, mga pananggalang ng tool, paglilinis at ang README na ito laban sa isang huwad na serbisyo. Nilalaktawan ang isang pagsusuri—ang paghahambing ng dataset sa Foundry Local extra—kapag wala ang folder na iyon |
| Script 01, ang unang tugon | **Ganap na naipatupad** | isang live run laban sa isang Foundry project na may GlobalStandard gpt-5.4-mini deployment, 2026-12-11, gamit ang native deployment: 2 request, 1 tawag sa modelo, humigit-kumulang 10 segundo, status ng tugon `completed`. Tumugma ang ulat ng deployment sa deployment, at ang `Model:` linyang nag-print ng pangalan ng deployment |
| Ang listahan sa bahagi 2 ng `02_model_connections.md` | **Ganap na naipatupad** | 2 read-only na request. Ipinakita sa listahan ng mga deployment ang aming deployment kasama ang modelo, bersyon at uri nito, at walang laman ang listahan ng mga koneksyon. May mas malawak na mga role ang account kaysa sa Foundry User, kaya hindi nito ipinapakita kung ano ang nababasa ng Foundry User lamang |
| Script 03, ang prompt agent | **Ganap na naipatupad** | 6 na request, 3 tawag sa modelo, humigit-kumulang 24 segundo (humigit-kumulang 11 segundo rito ang paggawa sa agent). Ginamit ng nakaimbak na bersyon ang deployment, gumana ang palitan ng tool, na-delete ang agent, at walang natirang agent namin nang magsagawa ng kasunod na paghahanap |
| Script 04 na may `--limit 5` | **Naipatupad (smoke test)** | 18 request, 14 na tawag sa modelo, humigit-kumulang 36 segundo. 4 sa 5 ang nakuha nang tama ng dalawang ruta |
| Script 04, lahat ng 20 tanong | **Ganap na naipatupad** | 49 na request, 45 tawag sa modelo (ang mga minimum ang nakasaad sa talahanayan ng gastos), humigit-kumulang 78 segundo, humigit-kumulang 12,400 token. 18 sa 20 ang nakuha nang tama ng Ruta 1 at 17 sa 20 ng Ruta 2, na may isang `invalid` sagot (tingnan ang [Ehersisyo sa Ebalwasyon](#evaluation-exercise)). Isang pagpapatakbo lang ito: hindi ipinapakita ng mga score kung aling ruta ang mas mahusay |
| Script 05 na may `--limit 5` | **Naipatupad (smoke test)** | isang live run sa Python 3.13.14 laban sa kaparehong uri ng deployment, 2026-12-12, humigit-kumulang 32 segundo: 13 tawag sa modelo (5 sa run A, 8 sa run B) dagdag pa ang paghahanap sa deployment, at walang naiwan sa listahan ng mga agent ng proyekto pagkatapos nito. Ni-load ng modelo ang skill para sa 3 sa 5 tanong. 4 sa 5 ang nakuha nang tama ng dalawang run at pareho ang naging pagkakamali, kaya hindi ipinapakita ng run na ito kung nakakatulong ang skill. Gumamit ang Run B ng 6,706 input token kumpara sa 624 sa run A. Hindi **pinatakbo ang Script 05 sa lahat ng 20 tanong** |
| Maling pangalan ng deployment o inimbentong reference ng koneksyon | **Naipatupad** | nagbigay ng HTTP 404 ang hindi kilalang pangalan ng deployment, at nagbigay ng HTTP 400 ang inimbentong `<connection-name>/<model-name>` reference (hindi nahanap ang koneksyon). Huminto ang Scripts 01, 03 at 04 at ipinakita ang mga mensahe sa [Pag-troubleshoot](#troubleshooting). Gayunman, na-delete ng Script 03 ang agent nito, at hindi sinubukan ng Script 04 ang Ruta 2 o ibang modelo |
| Tunay na koneksyon ng proyekto, at bahagi A ng `02_model_connections.md` | **Hindi pinatakbo** | walang koneksyon ang aming proyekto, kaya inimbentong reference lamang ang sinubukan |
| Foundry User bilang tanging role | **Hindi napatunayan** | may mas malawak ding mga role ang account na ginamit namin sa live run. Rekomendasyon lang ng Microsoft Learn ang nag-iisang katibayang sapat na ang Foundry User |
| Maling anyo ng mga argumento ng tool, live | **Hindi pinatakbo** | hindi namin nagawang magpadala ang isang tunay na modelo ng mga ito. Sinusuri ng mga offline na pagsusuri na hindi kailanman pinapatakbo ng mga ito ang tool |
| HTTP 429 (quota) | **Hindi pinatakbo** | nangangailangan ito ng deployment na may mababang quota |
| Anumang ibang modelo o uri ng deployment | **Hindi pinatakbo** | isang deployment ang ginamit sa live run |
| Pagsusuri sa lifecycle ng modelong ginamit sa aming live run | **Tinanggihan** | noong 2026-12-11, tinanggihan ng lifecycle check ng kurso (`etc/model-preflight`) ang deployment na ito bilang pangmatagalang sample. Ibinibigay ng Microsoft Learn ang petsa ng pagreretiro ng modelo (2027-09-21) ngunit hindi ang petsa ng pag-deprecate nito, at ayon sa patakaran nito, magsisimula ang yugto ng deprecation—pagkatapos nito, mga kasalukuyang customer na lamang ang makakagamit ng modelo—12 buwan pagkaraang ilunsad ito, bandang 2027-03-17. Pasok ito sa anim na buwang hinihingi ng kursong ito. Hindi rin namin sinuri ang patakaran sa pag-upgrade ng deployment. Ito ang dahilan kung bakit walang itinatakdang modelo ang extra na maaari mong i-deploy: patakbuhin ang pagsusuri sa modelong pipiliin mo |
| Lahat ng iba pang naglalarawan sa live na gawi | **Hindi pinatakbo** | mula ito sa Microsoft Learn at sa source ng naka-install na package |
| Ang mga script laban sa tunay na proyekto sa Python 3.11, 3.12 at 3.14 | **Hindi pinatakbo** | pinatakbo namin doon ang mga offline na pagsusuri, pero hindi ang mga script. Ginamit ng aming live run ang Python 3.13.14 sa Windows |
| macOS at Linux | **Hindi pinatakbo** | isinulat ang mga bash command batay sa mga PowerShell command at hindi pa pinapatakbo |
| Mga hakbang sa portal at pangalan ng role | **Hindi pinatakbo** | mula ang mga ito sa pagbasa namin sa Microsoft Learn. Hindi namin ginamit ang portal, at nagbabago ang mga pangalan ng menu |
| Mga mas bagong release ng package | **Hindi pinatakbo** | may mas bagong release kaysa sa mga naka-pin sa `requirements.txt`. Mag-upgrade lamang pagkatapos mong patakbuhin muli ang mga offline na pagsusuri |

## Patakbuhin ang mga Offline na Pagsusuri

Hindi nangangailangan ng account, pag-sign in o network ang mga pagsusuri sa `tests/` . Gumagamit ang mga ito ng huwad na kredensyal at huwad na serbisyo sa iisang proseso, at sinusuri ang bawat request na binubuo ng mga script: ang endpoint path, mga field ng body, na walang `api-version`, ang schema ng tool at ang naka-pin na bersyon ng agent. Sinusuri rin ng mga ito ang scorer, mga pananggalang ng tool at paglilinis, at kung ang README na ito at `02_model_connections.md` ay tumutugma sa code: ang mga mensaheng sinisipi ng mga ito, talahanayan ng gastos, mga naka-pin na bersyon at script ng listahan sa bahagi 2.

```text
python -m unittest discover -s tests
```

Patakbuhin ito mula sa folder na ito habang aktibo ang virtual environment. Sa aming mga pagpapatakbo, tumagal ito nang humigit-kumulang 8 segundo sa hindi abalang computer at ilang minuto sa napakaabalang computer, pangunahin dahil nilo-load ng Python ang malalaking package. Dapat mong makita ang `OK` sa dulo. Nilalaktawan ang isang pagsusuring naghahambing sa dataset at kopya nito mula sa Foundry Local extra kapag wala ang folder na iyon.

Ipinapakita ng pagpasa sa mga pagsusuring ito na *bumubuo ang code* ng mga request na inaasahan namin. Hindi nito **ipinapakita** kung tinatanggap ng isang tunay na serbisyo ng Foundry ang mga ito: hiwalay na pagsusuri ang live run sa talahanayan sa itaas, at ang saklaw nito ay yaon lamang na nakasaad sa talahanayan.

## Mga File sa Folder na Ito

| File | Ano ito |
|---|---|
| `README.md` | araling ito |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | naghahanap ng deployment, saka nagpapadala ng isang prompt sa pamamagitan ng Responses API |
| [`02_model_connections.md`](02_model_connections.md) | gabay ng instructor at read-only na ehersisyo para sa mag-aaral tungkol sa mga native deployment at project connection |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | gumagawa, tumatawag at nagtatanggal ng pansamantalang prompt agent |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | pinapatakbo ang parehong mga tanong sa dalawang ruta ng Agent Framework at inihahambing ang mga ito |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | opsyonal: pinapatakbo ang parehong mga tanong nang mayroon at walang text-only agent skill |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | mga offline na pagsusuri para sa skill folder (standard library lamang, walang network). Pinapatakbo ito ng Script 05 bago ang anumang request |
| [`skills/`](skills/support-triage/SKILL.md) | ang skill na ginagamit ng script 05: `support-triage/SKILL.md` at `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | mga helper na pinagsasaluhan ng mga script: ang mga tagubilin, scorer, tool at mensahe ng error. Hindi ito tumatawag sa network |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 inimbentong tanong na may mga gold label, kaparehong file na nasa Foundry Local extra |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | ang eksaktong mga bersyon ng package na sinubukan namin |
| `tests/` | ang mga offline na pagsusuri |

## Mga Sanggunian

* [Mag-set up ng mga resource ng Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Access control na batay sa role para sa Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Pangkalahatang-ideya ng Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Gabay sa mabilisang pagsisimula ng Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Gabay sa mabilisang pagsisimula ng Prompt agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Mga konektadong modelo](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry bilang provider ng modelo](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: mga skill ng agent](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), na may link sa bukas na espesipikasyon ng Agent Skills
* [Mga quota](https://learn.microsoft.com/azure/foundry/how-to/quota) at [pagiging available sa rehiyon](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Mga uri ng deployment](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) at [pagsingil para sa provisioned throughput](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Mga konsepto ng pagsingil](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [tantiyahin ang mga gastos](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) at [pamahalaan ang mga gastos](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Iskedyul ng pagreretiro ng modelo](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [I-install ang Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Ano ang Susunod na Gagawin

* Basahin ang [`02_model_connections.md`](02_model_connections.md) kung nilaktawan mo ito.
* Tingnan kung paano maihahambing ang modelong nasa sarili mong computer gamit ang [Foundry Local](../X2-FoundryLocal/README.md).
* Basahin ang aralin ng kurso tungkol sa [Etika ng AI](../../7-Ethics/README.md), at panatilihin ang mga nakasanayan mula sa pagsasanay sa Pagsusuri: ilahad ang denominator, suriin nang mano-mano ang isang error, at huwag kailanman mag-imbento ng score.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->