# Mga Koneksyon sa Modelo: Katutubong Deployment o Koneksyon sa Ibang Modelo?

> **Napatunayan nang live gamit ang Foundry project na may GlobalStandard gpt-5.4-mini deployment, 2026-12-11**, para lang sa Part B: isang beses aktuwal na pinatakbo ang listing script. **Hindi napatunayan nang live:** Part A (gabay ng instruktor at mga hakbang sa portal), isang tunay na koneksyon sa project, at Foundry User bilang tanging role. Tingnan ang [README.md](README.md) para sa buong karagdagang gawain, at ang dulo ng gabay na ito para malaman kung ano ang hindi pa nabeberipika.

Maligayang pagdating! Bawat lab sa folder na ito ay nagpapadala ng teksto sa isang **modelo** na tumatakbo sa cloud. Hindi sinasabi ng code mo na "gamitin ang file ng modelong ito". Tinutukoy nito ang isang bagay na umiiral sa Foundry project mo, at ang project ang bahala sa iba pa. Ipinapaliwanag ng gabay na ito ang dalawang uri ng pangalang magagamit mo, at tinutulungan kang magpasya kung alin ang ligtas para sa klase.

May dalawang bahagi ito:

* **Part A** ay para sa *instruktor*: ang taong naghahanda ng Foundry project at nagpapasya kung aling mga modelo ang maaaring gamitin ng klase.
* **Part B** ay para sa *mag-aaral*: isang maikli at **read-only** na pagsasanay. Inililista nito ang laman ng project mo para makilala mo ang dalawang uri ng pangalan. Wala itong binabago.

Mababasa mo ang Part B nang hindi ginagawa ang Part A, at hindi mo kailangang magpatakbo ng anumang script para matuto sa pahinang ito.

## Dalawang Paraan Para Makaabot ang Modelo sa Iyong Code

Narito ang ilang salitang ginagamit sa gabay na ito:

| Salita | Kahulugan dito |
|---|---|
| **deployment** | isang pinangalanan at handa nang gamitin na kopya ng modelo sa loob ng Foundry resource ng project mo. Ginagamit ng code mo ang *pangalan*, nito, na pinili ng isang tao, hindi ang sariling pangalan ng modelo |
| **koneksyon** | isang link na nakaimbak sa project mo patungo sa isang bagay sa labas nito, halimbawa, isang modelong na-deploy na sa ibang Foundry resource, sa Azure OpenAI resource, o sa likod ng gateway. Iniimbak ng project ang address at mga detalye sa pag-sign in kaya hindi kailangang |
| **saklaw** | kung sino ang maaaring gumamit ng koneksyon: iisang project lang (*saklaw ng project*), o bawat project sa iisang resource (*saklaw ng resource*) |
| **backend** | ang serbisyong aktuwal na nagpapatakbo sa modelong nasa likod ng isang pangalan |
| **gateway** | serbisyong nasa unahan ng isa o higit pang backend at nagbibigay sa mga ito ng iisang address. Isang halimbawa ang Azure API Management |
| **alias** | pangalang ibinibigay ng gateway sa modelong dinaraanan nito. Sa likod ng alias, gateway ang nagpapasya kung aling backend ang sasagot |
| **managed identity** | isang identity na ibinibigay ng Azure sa project mo para matawag nito ang iba pang serbisyo ng Azure nang walang password o key |
| **read-only** | nagbabasa ng impormasyon at walang binabago |

Itinuturo ng karagdagang babasahing ito ang dalawang landas nang magkatabi:

| | Katutubong deployment | Koneksyon sa project |
|---|---|---|
| Ano ito | isang modelong na-deploy sa Foundry resource ng project mo | isang link sa modelong na-deploy na sa ibang lugar |
| Ang itinatakda mo sa `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Para sa gateway, `<model-name>` ang alias na pinili para sa koneksyon |
| `01_first_response.py` | hinahanap ang deployment (read-only), inililimbag ang modelo, bersyon at uri ng deployment nito, saka nagtatanong ng isang tanong | naglalabas ng tala, nilalaktawan ang paghahanap at itinatanong pa rin ang tanong. Kapag tinanggihan ito ng serbisyo, hihinto ang script at ibibigay ang sagot na iyon |
| `03_prompt_agent.py` at `04_agent_framework.py` | iniimbak ang pangalan sa agent at binabasa itong muli: "ginagamit ang model deployment na '...'" | iniimbak ang reference at binabasa itong muli: "ginagamit ang project connection na '...'" (modelong '...')" |
| Sino ang may kontrol sa buong buhay ng modelo | ang may-ari ng Foundry resource mo | ang may-ari ng patutunguhan, na maaaring ibang tao o team |
| Ano ang maaaring magbago nang wala kang ginagawa | quota at petsa ng pagretiro ng modelo | ang dalawang iyon, pati na rin ang napalitang key, binawing pahintulot, binurang deployment, o alias na nakaturo na ngayon sa ibang modelo |

Tinatawag ng Learn ang ikalawang landas na *konektadong modelo* (ang dating tawag dito ay *modelong konektado ng admin*). May iba pang uri ng koneksyon, gaya ng koneksyon sa search service, pero walang kinalaman ang mga iyon sa gabay na ito.

## Part A: Gabay ng Instruktor

Basahin ang bahaging ito bago mo sabihing gumamit ng koneksyon ang klase. Kung ang katutubong landas lang ang gusto mo, dumiretso sa Part B.

### A1. Magsimula sa Katutubong Deployment

Gumamit ng katutubong deployment maliban kung may dahilan para hindi ito gawin. Sulit ang dagdag na gawain sa koneksyon kapag ang modelong kailangan mo ay *na* na-deploy sa ibang lugar, halimbawa sa Azure OpenAI resource na pinapatakbo na ng organisasyon mo, o sa likod ng gateway na kontrolado ng organisasyon mo. Mas simple ang katutubong deployment, at ikaw ang may kontrol sa buong buhay nito.

### A2. Gumawa ng Koneksyon (Para Lang sa mga Instruktor)

**Hindi kailanman dapat gumawa o magbago ng koneksyon ang script ng mag-aaral**, at hindi kailanman dapat mag-configure ng nakabahaging imprastraktura ang notebook ng klase. Ang mga taong namamahala sa project at sa patutunguhan ang dapat humawak ng mga koneksyon. Gumawa nito sa Foundry portal (nagbabago ang mga pangalan ng menu, kaya sundin ang pahina ng Learn sa Mga Sanggunian kung iba ang mga pangalan sa iyo):

1. Mag-sign in sa <https://ai.azure.com> at tiyaking naka-on ang toggle na **New Foundry** .
2. Buksan ang project mo at piliin ang **Connections**. (**Models > Connections** para makita ang mga koneksyon ng modelo.)
3. Piliin ang **Add connection**, pagkatapos ay **Model**.
4. Piliin ang source. Para sa klase, saklaw ng gabay na ito ang **Microsoft Foundry**, **Azure OpenAI** at **AI Gateway** . Hindi kasama rito bilang default ang source na **OpenAI** ( (isang address na tugma sa OpenAI at isang key) ) at ang source na **Serverless Model ((preview))** .
5. Piliin ang **pinakamaliit na saklaw**. Gamitin ang *saklaw ng project*, para project lang ng klase ang makagamit sa koneksyon. Ang koneksyon na may *saklaw ng resource* ay magagamit ng bawat project sa resource na iyon, na maaaring may kasamang ibang klase.
6. Piliin **ang mga modelo o alias lang na kailangan ng klase.** Ayon sa Learn, kailangan ang "kahit isang modelo o alias na sumusuporta sa protocol at mga tool ng agent mo". Para sa karagdagang babasahing ito, nangangahulugan iyon ng Responses protocol at pagtawag sa tool na (function) .
7. Bigyan ng access ang managed identity ng project mo sa patutunguhan. Hilingin sa may-ari ng patutunguhan ang **role na may pinakamababang pribilehiyo at nagpapahintulot lang na matawag ang modelo**, huwag kailanman gumamit ng Owner o Contributor. Walang binabanggit na role ang pahina ng Learn para sa hakbang na ito, kaya wala ring binabanggit ang gabay na ito.

Kung may pagpipilian ka, piliin ang Microsoft Entra ID (ang managed identity ng project) sa halip na key. Nalalampasan ng key ang mga pagsusuri sa role at isa pa itong lihim na kailangang protektahan. Kung may key ang koneksyon, iwan ito roon: huwag itong kopyahin sa script, notebook, `.env` file o repository na ito.

### A3. Magpasya Kung Tatanggapin Ito

Suriin ang bawat hanay. Kung may pumalyang pagsusuri, **tanggihan ang koneksyon**.

| Pagsusuri | Tanggihan ito kapag | Paano mo malalaman |
|---|---|---|
| Saklaw | mas malawak ito kaysa sa kailangan ng klase (isang koneksyong may saklaw ng resource na magagamit ng ibang project sa resource), o nasa ibang project ito kaysa sa project ng mga mag-aaral | ipinapakita ng portal ang saklaw. Buksan ang koneksyon mula sa project ng mga mag-aaral |
| Target | hindi maabot ng project ang patutunguhan, o hindi binigyan ng may-ari ng patutunguhan ng access ang managed identity | nagpapakita ng sagot na may kinalaman sa pag-sign in, pahintulot o hindi mahanap ang pagsubok na prompt sa A4. Huwag itong "ayusin" gamit ang key na hindi ibinigay sa iyo |
| Protocol | hindi sinusuportahan ng napiling modelo o alias ang **Responses** protocol na ginagamit ng mga lab, o hindi nito sinusuportahan ang pagtawag sa tool | Sariling pagsusuri ng Learn: magpadala ng payak na prompt, saka subukan ang pagtawag sa tool (A4). Para sa gateway, nagtatapos sa `/openai/v1`ang base URL, walang pangalan ng deployment sa path at walang `api-version` |
| Backend | hindi mo matukoy ang tunay na modelo, bersyon at rehiyon sa likod nito, o hindi ito pananatilihing magagamit ng may-ari nito nang hindi bababa sa anim na buwan pagkatapos ng klase | magtanong sa may-ari ng patutunguhan nang nakasulat. Maaaring magbago ang sinasagot ng isang alias o ng key na pinapalitan, kahit walang binabago sa project mo |
| Pag-route | ang gateway ang pumipili ng backend para sa iyo (hindi malinaw na pag-route) o lumilipat sa ibang modelo kapag pumalya ang isa | hilingin ang mga patakaran sa pag-route. Kung posibleng gamitin ang backend na hindi mo mapatunayan, tanggihan ito |
| Tagasuri | isang **tagasuri na nakabatay sa modelo** (modelong nagbibigay ng marka sa mga sagot ng isa pang modelo) na idinagdag mo sa pagsasanay sa pagsusuri ay naaabot din sa pamamagitan ng koneksyong pumapalya sa mga pagsusuring ito | karagdagang babasahing ito ay gumagamit ng payak na Python para sa sariling pagmamarka (eksaktong pagtutugma) at hindi nangangailangan ng tagasuri. Kung magdadagdag ka nito, dapat manatili itong magagamit sa kaparehong anim na buwan na magagamit ang minamarkahang modelo |
| Mga Feature | nangangailangan ang hakbang sa lab ng agent memory, guardrails, Foundry IQ, pag-optimize ng agent, paggawa ng sintetikong datos, real-time na audio o modelo ng desisyon para sa vision | Inililista ng Learn ang mga ito bilang hindi sinusuportahan ng mga konektadong modelo. Huwag isama ang mga ito sa klase |

> **Hindi sapat ang matagumpay na koneksyon para aprubahan ang modelo.** Ipinapakita ng koneksyon na may naaabot ang project mo. Hindi nito sinasabi kung aling modelo ang sumasagot, kung iiral pa rin ang modelong iyon pagkalipas ng anim na buwan, kung sino ang magbabayad para rito o kung aling quota ang naaangkop. Hindi nabeberipika ng gabay na ito kung paano sinisingil ang konektadong modelo, kaya magtanong sa may-ari ng patutunguhan.

### A4. Subukan nang Hiwalay ang Isang Prompt at ang Tool

Itakda ang dalawang environment variable gaya ng nasa [README.md](README.md), hakbang 3, pero gamitin ang reference ng koneksyon bilang modelo:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Tingnan ang output sa dalawang magkahiwalay na bahagi:

1. **Isang prompt.** Ipinapakita ng linyang `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` na inimbak ng agent ang reference mo at ibinalik ito ng project. Ipinapakita ng mga susunod na linya ang tanong na may label, halimbawa `The agent answered 'setup', which counts as: setup`. Iyan ay isang prompt na sinagot sa pamamagitan ng koneksyon.
2. **Kontrata ng tool.** Ipinapakita ng mga linyang `Tool call: lookup_lesson(...)` at `The answer contains the lesson path the tool returned: yes` na hiniling ng modelo ang function, sinuri ng code mo ang mga argumento at pinatakbo ito, at ginamit ng modelo ang resulta. Maaaring masagot ng modelo ang payak na prompt pero pumalya pa rin sa pagtawag sa tool, kaya hiwalay itong pagsusuri.

Kung pumalya ang alinmang bahagi, hindi pa handa ang koneksyon para sa klase. Mga tatlong kahilingan sa modelo ang ipinapadala ng script. Iminumungkahi rin ng Learn na gamitin ang Agent Playground sa portal para sa parehong pagsusuri.

### A5. Kapag May Pumalya, Huminto

Naglalabas ang mga script ng isang maikling mensahe at humihinto. Nagtatapos ang mensahe sa "Walang ibang modelo, koneksyon o endpoint na sinubukan." Ganoon din ang dapat mong gawin: ayusin ang koneksyon, o pumili ng ibang aprubadong landas, at ipaalam ito sa mga mag-aaral. Huwag kailanman:

* ituro ang script sa sariling address ng backend, dahil nilalampasan nito ang gateway at lahat ng ipinapatupad nito;
* kopyahin ang key mula sa patutunguhan papunta sa script, notebook o environment variable;
* ipasa ang sariling token sa pag-sign in ng mag-aaral sa konektadong modelo o gateway (Nagbabala ang Learn tungkol dito para sa mga tool na kumikilos para sa isang user, at wala sa mga script dito ang gumagawa nito);
* hayaang tahimik na sumubok ang code ng ibang modelo kapag pumalya ang isa.

Hindi pa nasusuri kung ano ang ibinabalik ng tunay na serbisyo para sa nabura o hindi maabot na koneksyon. Nagbibigay ang mga script ng partikular na pahiwatig para sa 400, 401, 403, 404 at 429, at para sa iba pang HTTP status ay "Sumagot ang serbisyo ng HTTP ..." kasama ang parehong pangwakas na pangungusap.

### A6. Mga Gateway at Bring-Your-Own-Model: Mga Karagdagang Gawain ng Instruktor Lang

Ang gateway, o **pagdadala ng sarili mong modelo** (paggamit ng modelong naka-host ng iba), ay hindi bahagi ng landas ng mag-aaral. Kung magdadagdag ka nito:

* **Patunayan ang bawat backend** na maaaring gamitin ng gateway: modelo, bersyon at rehiyon nito, kung sinusuportahan nito ang Responses protocol at pagtawag sa tool. Tanggihan ang hindi malinaw na pag-route, awtomatikong paglipat sa ibang backend at anumang alias na hindi mo maitugma sa pinangalanang backend.
* Ipadala ang buong runtime address ng gateway, hindi kailanman ang sa backend. Para sa Responses, sinasabi ng Learn na gumamit ng base URL na nagtatapos sa `/openai/v1`, nang walang pangalan ng deployment sa path at walang `api-version`.
* Huwag isama sa klase ang mga **Serverless Model** na koneksyon, na nasa preview, maliban kung napagkasunduan na ng team mo ang panganib na iyon.
* Huwag ibatay ang mga hakbang sa lab sa feature na hindi sinusuportahan ng mga konektadong modelo (tingnan ang huling hanay ng A3).

### A7. Mga Dapat Itala

Magtago ng maikling tala **sa labas ng repository**: ang petsa at pangalan ng project (hindi ang endpoint nito), ang pangalan, source at saklaw ng koneksyon, ang may-ari ng patutunguhan, at ang modelo, bersyon at rehiyon ng backend *ayon sa pahayag ng may-ari*, ang petsa ng pagretiro, ang protocol na sinubukan mo, ang output ng `03_prompt_agent.py`, at ang mga bagay na hindi mo sinuri. Huwag kailanman itala ang mga key, token, endpoint, tenant o subscription ID, o totoong mensahe ng mga mag-aaral.

## Part B: Pagsasanay ng Mag-aaral (Read-Only)

Sa pagsasanay na ito, ililista mo ang laman ng project mo at aalamin kung aling mga modelo ang *katutubo* at alin ang dumaraan sa isang *koneksyon*. Kailangan mo ang pag-setup mula sa [README.md](README.md), mga hakbang 1 hanggang 3 (ang mga package, pag-sign in at mga environment variable). Nagbabasa lang ang script na ito ng impormasyon `FOUNDRY_PROJECT_ENDPOINT`, kaya gagana ito kahit hindi ka pa nakapili ng deployment.

### B1. I-save ang Script

I-save ito bilang `list_models.py` sa folder na ito, katabi ng `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

Ano ang ginagawa ng script, sa madaling salita: nagsa-sign in ito gamit ang `DefaultAzureCredential` (iyong `az login` session), binubuksan ang iyong proyekto, at nagpapadala ng dalawang **read** request, isa para sa mga deployment at isa para sa mga connection. Nasa sarili nitong `try`ang bawat listahan, kaya kung hindi pinapayagan ang isa, makikita mo pa rin ang isa pa. Inililimbag nito ang mga pangalan at uri ng mga connection at *wala nang iba tungkol sa mga ito*: maaaring maglaman ng mga lihim ang address, mga kredensyal at metadata ng isang connection, at hindi kailanman hinihingi ng script ang mga kredensyal sa serbisyo.

Isang beses naming pinatakbo ang script na ito sa isang totoong proyekto. Nagpadala ito ng dalawang `GET` request at inilimbag ang parehong listahan. Pinapatakbo rin ito ng mga offline na pagsubok sa isang pekeng serbisyo at tinitiyak na `GET` request lang ang ipinapadala nito at hindi kailanman naglilimbag ng lihim.

### B2. Patakbuhin Ito

```powershell
python list_models.py
```

Ang output sa ibaba ay mula sa offline na pekeng serbisyo sa `tests/`. Inimbento ang mga pangalan para sa pagsubok at hindi mula sa totoong proyekto. Sa aktuwal naming pagsubok, pareho ang mga column ng totoong listahan: isang native deployment na may modelo, bersyon at `GlobalStandard` uri nito, at isang walang laman na listahan ng mga connection.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Basahin ang Output

* **pangalan** ang inilalagay ng code mo sa `FOUNDRY_MODEL_DEPLOYMENT` para sa isang native deployment.
* **modelo** at **bersyon** ang sinasabi ng proyekto mo na nasa likod ng pangalang iyon. `not reported` nangangahulugang walang sinabi ang proyekto, na hindi katulad ng "wala".
* **uri ng deployment** nagsasaad kung paano naka-host at sinisingil ang deployment. `Standard` at `GlobalStandard` ay mga halimbawa.
* **connection** ay `none (native)` para sa isang native deployment. Nangangahulugan ang isang pangalan na dumadaan ang deployment sa connection na iyon.
* **Mga connection** ay pangalan at uri lang ang ipinapakita. Hindi ipinapakita ng listahan kung aling mga modelo ang inilalantad ng isang connection. Magtanong sa instruktor mo o buksan ang **Mga Modelo > Mga Connection** sa portal.

Dalawang resulta ang katanggap-tanggap at hindi mga pagkakamali:

* `could not list: Sign-in or permission problem ...` nangangahulugang maaaring walang pahintulot ang iyong tungkulin na basahin ang listahang iyon. Isulat ang "walang pahintulot" sa talahanayan sa ibaba at magpatuloy. (Gumana ang parehong listahan sa aktuwal naming pagsubok, pero mas malawak na mga tungkulin ang taglay ng account kaysa sa Foundry User, kaya HINDI PA NAPATUTUNAYAN kung aling mga tungkulin ang maaaring maglista ng mga deployment o connection.)
* Nangangahulugan ang walang laman na listahan ng mga connection na walang connection ang proyekto mo.

Nagtatapos sa pangungusap na `No other model, connection or endpoint was tried.` ang bawat error ng serbisyo na ipinapaliwanag ng mga script na ito. Binabanggit sa ilan sa mga mensaheng iyon ang `FOUNDRY_MODEL_DEPLOYMENT`, na hindi ginagamit ng script na ito. Huwag pansinin ang bahaging iyon dito.

### B4. Punan ang Talahanayan at Sagutin

Kopyahin ang talahanayang ito at punan ng tig-isang hanay para sa bawat deployment na nakita mo:

| Pangalan | Native o konektado? | Ano ang ilalagay ko sa `FOUNDRY_MODEL_DEPLOYMENT` | Sino ang may-ari ng modelo? |
|---|---|---|---|
| | | | |

Pagkatapos, sagutin sa sarili mong mga salita:

1. Aling mga deployment ang native, at paano mo malalaman?
2. May deployment bang tumutukoy sa isang connection? Ano ang ipinahihiwatig nito tungkol sa kung saan tumatakbo ang modelo nito?
3. Para sa bawat isa sa dalawang path, anong eksaktong string ang itatakda mo sa `FOUNDRY_MODEL_DEPLOYMENT`, at saan mo kukunin ang bawat bahagi?
4. Sino ang may-ari ng modelong nasa likod ng isang connection? Magbanggit ng dalawang bagay na maaaring gawin ng may-ari na hindi mo mapapansin mula sa panig mo.

### B5. Manghula, Huwag Patakbuhin

Itinatakda mo ang `FOUNDRY_MODEL_DEPLOYMENT` sa isang reference ng connection at pagkatapos ay pinapatakbo ang `01_first_response.py`. Ano ang inililimbag ng script *bago* ipadala nito ang prompt? Aling request ang **hindi** nito ipinapadala? Ano ang mangyayari kung tanggihan ng serbisyo ang reference? Isulat ang hula mo, saka ihambing ito sa susi ng mga sagot.

### Susi ng mga Sagot para sa mga Instruktor

| Tanong | Sagot |
|---|---|
| B4.1 | Ang mga hanay na nagsasaad ng `none (native)` |
| B4.2 | sa column ng connection ay nangangahulugang dumadaan ang deployment sa connection na iyon, kaya tumatakbo ang modelo sa destinasyon, hindi sa resource mo. Walang pinatutunayan ang walang laman na resulta: hindi pa namin napatutunayang inililista ng serbisyo sa ganitong paraan ang mga konektadong modelo |
| B4.3 | Native: `<your-deployment-name>`. Connection: `<connection-name>/<model-name>`. Ang pangalan ng modelo, o ang alyas ng gateway, ay mula sa instruktor o sa **Mga Modelo > Mga Connection** sa portal, dahil hindi ito ipinapakita ng listahan |
| B4.4 | Ang may-ari ng destinasyon. Maaari nilang burahin ang deployment, palitan ang isang key, bawiin ang access ng proyekto, ilipat ang isang alyas sa ibang modelo o ihinto ang modelo. Lumilitaw bilang error ang tinanggihang request, pero hindi ito nangyayari kapag tahimik na nakaturo ang alyas sa ibang modelo; kaya hinihingi ng A3 ang backend nang nakasulat |
| B5 | Inililimbag nito ang tala na "`FOUNDRY_MODEL_DEPLOYMENT` mukhang connection ng proyekto ito ('<connection-name>/<model-name>')at hindi pangalan ng deployment, kaya hindi ito hinahanap ng script ...". Ipinapadala nito ang **walang** paghahanap ng deployment. Pagkatapos, ipinapadala nito ang prompt gamit ang reference bilang modelo. Kung tanggihan ito ng serbisyo, inililimbag ng script ang ipinaliwanag na error at hihinto; sinasabi rin nitong hindi nito sinubukan ang anumang ibang modelo, connection o endpoint. Sa aktuwal naming pagsubok, tinanggihan ang isang inimbentong reference sa HTTP 400 (hindi nahanap ang connection), na nagpapakitang binabasa ng serbisyo ang bahaging nauuna sa slash bilang pangalan ng connection. Hindi sinubukan ang isang totoong connection |

## Mga Hindi Napatunayan ng Gabay na Ito

| Hindi napatunayan | Bakit ito mahalaga |
|---|---|
| Na tumatanggap ang Responses route sa endpoint ng proyekto ng totoong `<connection-name>/<model-name>` kapag direktang tinawag mo ito (`01_first_response.py`) | walang connection ang proyekto namin. Binasa bilang pangalan ng connection ang isang inimbentong reference at tinanggihan ito (HTTP 400), kapwa sa direktang route na ito at nang tawagin ang isang agent (`03_prompt_agent.py`). `03_prompt_agent.py` at `04_agent_framework.py` iimbak ang reference sa isang agent, na siyang nakadokumentong paggamit |
| Na iniuulat ng isang deployment na dumadaan sa connection ang pangalan ng connection nito sa listahan | may `connection_name` field ang SDK, pero walang konektadong deployment sa totoong listahang nakita namin |
| Ang totoong status code para sa isang binura o hindi maabot na connection | nagbalik ng HTTP 400 ang isang inimbentong connection. Ligtas itong pinangangasiwaan ng mga script kung totoong connection ang binura o hindi maabot, pero maaaring mag-iba ang eksaktong pahiwatig |
| Aling mga tungkulin ang maaaring maglista ng mga deployment at connection | Maaaring ipakita sa Bahagi B ang `could not list` |
| Paano sinisingil ang paggamit ng konektadong modelo at aling quota ang ginagamit | magtanong sa may-ari ng destinasyon |
| Aling tungkulin ang dapat ipagkaloob ng destinasyon sa managed identity ng proyekto | walang tinutukoy na tungkulin ang pahina ng Learn |

## Mga Sanggunian

* [Mga konektadong modelo para sa mga agent (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Role-based na access control para sa Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Iskedyul ng pagretiro ng mga modelo (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Aling SDK at endpoint ang gagamitin (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Bumalik sa README ng extra](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->