# Miunganisho ya Modeli: Uwekaji wa Asili au Muunganisho na Modeli Nyingine?

> **Imethibitishwa moja kwa moja dhidi ya mradi wa Foundry wenye uwekaji wa GlobalStandard gpt-5.4-mini, 2026-12-11**, kwa Sehemu B pekee: hati ya kuorodhesha iliendeshwa mara moja kwa matumizi halisi. **Haikuthibitishwa moja kwa moja:** Sehemu A (mwongozo wa mkufunzi na hatua za kwenye tovuti), muunganisho halisi wa mradi, na Foundry User kama jukumu pekee. Tazama [README.md](README.md) kwa nyongeza yote, na mwisho wa mwongozo huu kwa mambo ambayo bado hayajathibitishwa.

Karibu! Kila zoezi la maabara katika folda hii hutuma maandishi kwa **modeli** inayoendeshwa kwenye wingu. Msimbo wako hauteui kamwe “tumia faili hii ya modeli”. Unataja kitu kilichopo kwenye mradi wako wa Foundry, kisha mradi hushughulikia mengine. Mwongozo huu unaeleza aina mbili za majina unazoweza kutumia, na kukusaidia kuamua lipi ni salama kwa darasa.

Una sehemu mbili:

* **Sehemu A** ni ya *mkufunzi*: mtu anayetayarisha mradi wa Foundry na kuamua modeli ambazo darasa linaweza kutumia.
* **Sehemu B** ni ya *mwanafunzi*: zoezi fupi la **kusoma pekee** . Linaorodhesha vilivyomo kwenye mradi wako, ili uweze kutofautisha aina mbili za majina. Halibadilishi chochote.

Unaweza kusoma Sehemu B bila kufanya Sehemu A, na huhitaji kuendesha hati yoyote ili kujifunza kutoka kwenye ukurasa huu.

## Njia Mbili za Kufikisha Modeli kwenye Msimbo Wako

Maneno machache yanayotumiwa na mwongozo huu:

| Neno | Maana yake hapa |
|---|---|
| **uwekaji** | nakala ya modeli iliyopewa jina na iliyo tayari kutumiwa ndani ya rasilimali ya Foundry ya mradi wako. Msimbo wako hutumia *jina*, la uwekaji, ambalo mtu fulani alilichagua, wala si jina halisi la modeli |
| **muunganisho** | kiungo kilichohifadhiwa kwenye mradi wako kinachoelekeza kwenye kitu kilicho nje yake, kwa mfano modeli ambayo tayari imewekwa kwenye rasilimali nyingine ya Foundry, kwenye rasilimali ya Azure OpenAI au nyuma ya lango. Mradi huhifadhi anwani na maelezo ya kuingia, kwa hiyo msimbo wako hauhitaji |
| **wigo** | nani anayeweza kutumia muunganisho: mradi mmoja tu (*wigo wa mradi*), au kila mradi katika rasilimali hiyo hiyo (*wigo wa rasilimali*) |
| **sehemu ya nyuma** | huduma inayoendesha modeli kwa hakika nyuma ya jina |
| **lango** | huduma iliyo mbele ya sehemu moja au zaidi za nyuma na kuzipa anwani moja. Azure API Management ni mfano mmoja |
| **jina mbadala** | jina ambalo lango hulipa modeli inayoelekeza maombi kwake. Nyuma ya jina mbadala, lango huamua ni sehemu gani ya nyuma itajibu |
| **utambulisho unaosimamiwa** | utambulisho ambao Azure huupa mradi wako ili uweze kuita huduma nyingine za Azure bila nenosiri au ufunguo |
| **kusoma pekee** | husoma maelezo na haibadilishi chochote |

Nyongeza hii inafundisha njia mbili, kwa kulinganisha:

| | Uwekaji asilia | Muunganisho wa mradi |
|---|---|---|
| Ni nini | modeli iliyowekwa kwenye rasilimali ya Foundry ya mradi wako | kiungo cha modeli ambayo tayari imewekwa mahali pengine |
| Unachoweka katika `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Kwa lango, `<model-name>` ndilo jina mbadala lililochaguliwa kwa muunganisho |
| `01_first_response.py` | hutafuta uwekaji (wa kusoma pekee), huchapisha modeli yake, toleo na aina ya uwekaji, kisha huuliza swali moja | huchapisha dokezo, huruka utafutaji na bado huuliza swali. Huduma ikilikataa, hati husimama na jibu hilo |
| `03_prompt_agent.py` na `04_agent_framework.py` | huhifadhi jina kwenye wakala na kulisoma tena: “uses the model deployment '...'” | huhifadhi rejeleo na kulisoma tena: “uses the project connection '...'” (model '...')" |
| Nani anamiliki maisha yote ya modeli | mmiliki wa rasilimali yako ya Foundry | mmiliki wa lengwa, ambaye anaweza kuwa mtu au timu nyingine |
| Nini kinaweza kubadilika bila wewe kufanya chochote | kiasi cha matumizi kinachoruhusiwa na tarehe ya kustaafishwa kwa modeli | hayo mawili, pamoja na ufunguo uliobadilishwa, ruhusa iliyoondolewa, uwekaji uliofutwa, au jina mbadala ambalo sasa linaelekeza kwenye modeli nyingine |

Learn huiita njia ya pili *modeli iliyounganishwa* (hapo awali ilisema *modeli iliyounganishwa na msimamizi*). Aina nyingine za miunganisho zipo, kama vile muunganisho wa huduma ya utafutaji, lakini hazihusiani na mwongozo huu.

## Sehemu A: Mwongozo wa Mkufunzi

Soma sehemu hii kabla hujaambia darasa litumie muunganisho. Ikiwa unataka tu njia ya asili, ruka hadi Sehemu B.

### A1. Anza na Uwekaji Asilia

Tumia uwekaji asilia isipokuwa uwe na sababu ya kutofanya hivyo. Muunganisho unastahili kazi ya ziada pale modeli unayohitaji *tayari* imewekwa mahali pengine, kwa mfano kwenye rasilimali ya Azure OpenAI ambayo shirika lako tayari linaendesha, au nyuma ya lango ambalo shirika lako linadhibiti. Uwekaji asilia ni rahisi zaidi, na unadhibiti maisha yake yote.

### A2. Unda Muunganisho (Kwa Wakufunzi Pekee)

**Hati ya mwanafunzi haipaswi kamwe kuunda au kubadilisha muunganisho**, na daftari la darasani halipaswi kamwe kusanidi miundombinu inayoshirikiwa. Miunganisho ni jukumu la watu wanaoendesha mradi na lengwa. Unda mmoja kwenye lango la Foundry (majina ya menyu hubadilika, kwa hiyo fuata ukurasa wa Learn katika Marejeo ikiwa majina yako ni tofauti):

1. Ingia kwenye <https://ai.azure.com> na uhakikishe kuwa kigeuzi cha **New Foundry** kimewashwa.
2. Fungua mradi wako na uchague **Connections**. (**Models > Connections** huonyesha miunganisho ya modeli.)
3. Chagua **Add connection**, kisha **Model**.
4. Chagua chanzo. Kwa darasa, **Microsoft Foundry**, **Azure OpenAI** na **AI Gateway** ndivyo vyanzo vinavyoshughulikiwa na mwongozo huu. Chanzo cha **OpenAI** — (anwani inayooana na OpenAI pamoja na ufunguo) —na chanzo cha **Serverless Model (cha majaribio)** si chaguo-msingi hapa.
5. Chagua **wigo mwembamba zaidi**. Tumia *wigo wa mradi*, ili mradi wa darasa pekee uweze kutumia muunganisho. Muunganisho wenye *wigo wa rasilimali* unapatikana kwa kila mradi katika rasilimali hiyo, ambayo huenda ikajumuisha madarasa mengine.
6. Chagua **modeli au majina mbadala yanayohitajika na darasa pekee.** Learn inahitaji “angalau modeli au jina mbadala moja linaloauni itifaki na zana za wakala wako”. Kwa nyongeza hii, hiyo inamaanisha itifaki ya Responses na uwezo wa kuita (vitendaji) .
7. Ipe utambulisho unaosimamiwa wa mradi wako ruhusa ya kufikia lengwa. Muombe mmiliki wa lengwa akupe **jukumu lenye ruhusa za chini kabisa linaloruhusu tu kuita modeli**, kamwe si Owner au Contributor. Ukurasa wa Learn hautaji jukumu la hatua hii, kwa hiyo mwongozo huu pia hautataja.

Ikiwa unaweza kuchagua, pendelea Microsoft Entra ID (utambulisho unaosimamiwa wa mradi) badala ya ufunguo. Ufunguo huruka ukaguzi wa majukumu na ni siri nyingine ya kulinda. Ikiwa muunganisho una ufunguo, uache hapo ulipo: usiunakili kwenye hati, daftari, `.env` faili au hazina hii.

### A3. Amua Ikiwa Utaikubali

Kagua kila safu. Ikiwa ukaguzi wowote hautafaulu, **kataa muunganisho**.

| Ukaguzi | Ukatae wakati | Jinsi ya kubaini |
|---|---|---|
| Wigo | ni mpana zaidi ya darasa (muunganisho wenye wigo wa rasilimali ambao miradi mingine katika rasilimali hiyo inaweza kutumia), au upo katika mradi tofauti na wa wanafunzi | lango huonyesha wigo. Fungua muunganisho kutoka kwenye mradi wa wanafunzi |
| Lengwa | mradi hauwezi kufikia lengwa, au mmiliki wa lengwa hajaupa utambulisho unaosimamiwa ruhusa ya kufikia | kidokezo cha jaribio katika A4 kinashindwa kwa jibu la kuingia, ruhusa au kutopatikana. Usijaribu “kulirekebisha” kwa ufunguo ambao hukupewa |
| Itifaki | modeli au jina mbadala lililochaguliwa haliauni itifaki ya **Responses** ambayo maabara hutumia, au haliungi mkono kuita zana | Ukaguzi wa Learn wenyewe: tuma kidokezo cha msingi, kisha ujaribu kuita zana (A4). Kwa lango, URL ya msingi huishia na `/openai/v1`, bila jina la uwekaji kwenye njia na bila `api-version` |
| Sehemu ya nyuma | huwezi kutaja modeli halisi, toleo na eneo lake, au mmiliki wake hataihakikishii kupatikana kwa angalau miezi sita baada ya darasa | muulize mmiliki wa lengwa kwa maandishi. Jina mbadala au ufunguo unaobadilishwa unaweza kubadilisha kinachojibu bila mabadiliko yoyote kwenye mradi wako |
| Uelekezaji | lango linakuchagulia sehemu ya nyuma (uelekezaji usio wazi) au linahamia kwenye modeli nyingine moja inaposhindwa | omba sheria za uelekezaji. Ikiwa huwezi kuthibitisha kuwa sehemu yoyote ya nyuma haiwezekani, ikatae |
| Mtathmini | mtathmini anayetegemea **modeli** (modeli inayopima majibu ya modeli nyingine) unayemwongeza kwenye zoezi la tathmini naye anafikiwa kupitia muunganisho ambao haupiti ukaguzi huu | alama ya nyongeza hii yenyewe huhesabiwa kwa Python ya kawaida (ulinganifu kamili) na haihitaji mtathmini. Ukimwongeza, lazima abaki akipatikana kwa miezi sita ileile kama modeli anayoipima |
| Vipengele | hatua ya maabara inahitaji kumbukumbu ya wakala, vizuizi vya usalama, Foundry IQ, uboreshaji wa wakala, utengenezaji wa data sintetiki, sauti ya wakati halisi au modeli ya maono inayofanya maamuzi | Learn huorodhesha hivi kama visivyoungwa mkono na modeli zilizounganishwa. Usivijumuishe darasani |

> **Muunganisho uliofaulu pekee hauidhinishi modeli.** Muunganisho huonyesha kuwa mradi wako unaweza kufikia kitu fulani. Haukuelezi ni modeli gani inayojibu, ikiwa modeli hiyo bado itakuwepo baada ya miezi sita, nani analipia au kiwango gani cha matumizi kinatumika. Mwongozo huu haukuthibitisha jinsi modeli iliyounganishwa inavyotozwa, kwa hiyo muulize mmiliki wa lengwa.

### A4. Jaribu Kidokezo Kimoja, Kisha Zana Kando

Weka vigezo viwili vya mazingira kama ilivyoelezwa katika [README.md](README.md), hatua ya 3, lakini tumia rejeleo la muunganisho kama modeli:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Angalia matokeo katika sehemu mbili tofauti:

1. **Kidokezo kimoja.** Mstari `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` huonyesha kwamba wakala alihifadhi rejeleo lako na mradi ukalikurudisha. Mistari inayofuata huonyesha swali lenye lebo, kwa mfano `The agent answered 'setup', which counts as: setup`. Hilo ni jibu la kidokezo kimoja kupitia muunganisho.
2. **Mkataba wa zana.** Mistari `Tool call: lookup_lesson(...)` na `The answer contains the lesson path the tool returned: yes` huonyesha kwamba modeli iliomba kitendaji, msimbo wako ukakagua hoja na kukiendesha, kisha modeli ikatumia matokeo. Modeli inaweza kujibu kidokezo cha kawaida lakini bado ikashindwa kuita zana, kwa hiyo huu ni ukaguzi tofauti.

Ikiwa mojawapo ya sehemu hizo itashindwa, muunganisho hauko tayari kwa darasa. Hati hutuma takriban maombi matatu kwa modeli. Learn pia inapendekeza Agent Playground kwenye lango kwa ukaguzi huohuo miwili.

### A5. Kitu Kikishindwa, Simama

Hati huchapisha ujumbe mfupi mmoja na kusimama. Ujumbe huishia na “Hakuna modeli, muunganisho au kituo kingine kilichojaribiwa.” Unapaswa kufanya vivyo hivyo: rekebisha muunganisho, au chagua njia nyingine iliyoidhinishwa, kisha uwajulishe wanafunzi. Kamwe usifanye yafuatayo:

* uelekeze hati kwenye anwani ya sehemu ya nyuma yenyewe, kwa sababu hilo hupita lango na kila kitu linachotekeleza;
* nakili ufunguo kutoka lengwani na kuuweka kwenye hati, daftari au kigezo cha mazingira;
* peleka tokeni ya kuingia ya mwanafunzi mwenyewe kwa modeli iliyounganishwa au lango (Learn inaonya kuhusu hili kwa zana zinazotenda kwa niaba ya mtumiaji, na hakuna hati yoyote hapa inayofanya hivyo);
* acha msimbo ujaribu modeli tofauti kimyakimya moja ikishindwa.

Jibu halisi la huduma kwa muunganisho uliofutwa au usioweza kufikiwa halijakaguliwa. Hati hujibu misimbo 400, 401, 403, 404 na 429 kwa dokezo mahususi, na hali nyingine yoyote ya HTTP kwa “Huduma imejibu kwa HTTP ...” ikifuatiwa na sentensi ileile ya mwisho.

### A6. Lango na Leta-Modeli-Yako-Mwenyewe: Viendelezi vya Mkufunzi Pekee

Lango, au **leta modeli yako mwenyewe** (kutumia modeli inayopangishwa na mtu mwingine), si sehemu ya njia ya mwanafunzi. Ukiiongeza:

* **Thibitisha kila sehemu ya nyuma** ambayo lango linaweza kutumia: modeli yake, toleo na eneo, iwapo inatumia itifaki ya Responses na iwapo inaunga mkono kuita zana. Kataa uelekezaji usio wazi, uhamishaji wa kiotomatiki na jina lolote mbadala ambalo huwezi kulihusisha na sehemu ya nyuma iliyopewa jina.
* Tuma anwani kamili ya wakati wa utekelezaji ya lango, kamwe si ya sehemu ya nyuma. Kwa Responses, Learn inasema utumie URL ya msingi inayoishia na `/openai/v1`, bila jina la uwekaji kwenye njia na bila `api-version`.
* Usijumuishe miunganisho ya **Serverless Model** , ambayo bado iko kwenye majaribio, darasani isipokuwa timu yako imekubali hatari hiyo.
* Usijenge hatua za maabara kwa kipengele ambacho modeli zilizounganishwa haziungi mkono (tazama safu ya mwisho ya A3).

### A7. Mambo ya Kuandika

Hifadhi rekodi fupi **nje ya hazina**: tarehe, jina la mradi (si kituo chake), jina, chanzo na wigo wa muunganisho, mmiliki wa lengwa, modeli ya sehemu ya nyuma, toleo na eneo *kama zilivyotajwa na mmiliki*, tarehe ya kustaafishwa, itifaki uliyojaribu, matokeo ya `03_prompt_agent.py`, na mambo ambayo hukuyakagua. Usirekodi kamwe funguo, tokeni, vituo, vitambulisho vya mpangaji au usajili, au ujumbe halisi wa wanafunzi.

## Sehemu B: Zoezi la Mwanafunzi (Kusoma Pekee)

Katika zoezi hili unaorodhesha vilivyomo kwenye mradi wako, na kubaini modeli zipi ni za *asili* na zipi hupitia *muunganisho*. Unahitaji usanidi kutoka [README.md](README.md), hatua ya 1 hadi 3 (vifurushi, kuingia na vigezo vya mazingira). Hati hii husoma tu `FOUNDRY_PROJECT_ENDPOINT`, kwa hiyo inafanya kazi hata kabla hujachagua uwekaji.

### B1. Hifadhi Hati

Hifadhi hii kama `list_models.py` katika folda hii, karibu na `foundry_common.py`:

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

Kile ambacho hati hufanya, kwa maneno: huingia kwa kutumia `DefaultAzureCredential` (yako `az login` kipindi), hufungua mradi wako, na kufanya **maombi mawili ya kusoma** —moja la deployments na moja la connections. Kila orodha iko katika `try`yake, kwa hivyo ikiwa orodha moja hairuhusiwi, bado unaona nyingine. Huchapisha majina na aina za connections na *hakuna kingine kuzihusu*: anwani, stakabadhi na metadata ya connection zinaweza kuwa na siri, na hati haiombi kamwe huduma stakabadhi.

Tuliendesha hati hii mara moja dhidi ya mradi halisi. Ilituma `GET` maombi mawili na kuchapisha orodha zote mbili. Majaribio ya offline pia huiendesha dhidi ya huduma bandia na kuthibitisha kuwa hutuma `GET` maombi pekee na haichapishi siri kamwe.

### B2. Iendeshe

```powershell
python list_models.py
```

Matokeo yaliyo hapa chini yanatoka kwa fake ya offline katika `tests/`. Majina yamebuniwa kwa ajili ya jaribio na si ya mradi halisi. Katika uendeshaji wetu wa moja kwa moja, orodha halisi ilikuwa na safu wima zilezile: deployment moja asilia pamoja na model, version na `GlobalStandard` aina yake, na orodha tupu ya connections.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Soma Matokeo

* **jina** ndilo ambalo msimbo wako huweka katika `FOUNDRY_MODEL_DEPLOYMENT` kwa deployment asilia.
* **model** na **version** ndivyo mradi wako unasema viko nyuma ya jina hilo. `not reported` humaanisha kuwa mradi haukusema, jambo ambalo si sawa na "hakuna kitu".
* **aina ya deployment** huonyesha jinsi deployment inavyopangishwa na kutozwa. `Standard` na `GlobalStandard` ni mifano.
* **connection** ni `none (native)` kwa deployment asilia. Jina humaanisha kuwa deployment hupitia connection hiyo.
* **Connections** huonyesha jina na aina pekee. Orodha haionyeshi ni models zipi connection hutoa. Muulize mwalimu wako, au fungua **Models > Connections** kwenye portal.

Matokeo mawili ni halali na si makosa:

* `could not list: Sign-in or permission problem ...` humaanisha kuwa huenda jukumu lako lisikuruhusu kusoma orodha hiyo. Andika "hairuhusiwi" katika jedwali hapa chini na uendelee. (Orodha zote mbili zilifanya kazi katika uendeshaji wetu wa moja kwa moja, lakini akaunti ilikuwa na majukumu mapana zaidi ya Foundry User, kwa hiyo ni majukumu gani yanayoweza kuorodhesha deployments au connections HAYAJATHIBITISHWA.)
* Orodha tupu ya connections humaanisha kuwa mradi wako hauna connections.

Kila hitilafu ya huduma ambayo hati hizi zinaeleza huishia kwa sentensi `No other model, connection or endpoint was tried.` Baadhi ya ujumbe huo hutaja `FOUNDRY_MODEL_DEPLOYMENT`, ambayo hati hii haitumii. Puuza sehemu hiyo hapa.

### B4. Jaza Jedwali na Ujibu

Nakili jedwali hili na ujaze mstari mmoja kwa kila deployment uliyoona:

| Jina | Asilia au iliyounganishwa? | Ningeweka nini katika `FOUNDRY_MODEL_DEPLOYMENT` | Nani anamiliki model? |
|---|---|---|---|
| | | | |

Kisha jibu kwa maneno yako mwenyewe:

1. Ni deployments zipi ni asilia, na unawezaje kujua?
2. Je, jina lolote la deployment linataja connection? Hilo linakuambia nini kuhusu mahali model yake inapoendeshwa?
3. Kwa kila mojawapo ya njia mbili, ni mfuatano gani halisi ungeweka katika `FOUNDRY_MODEL_DEPLOYMENT`, na ungepata kila sehemu wapi?
4. Nani anamiliki model iliyo nyuma ya connection? Taja mambo mawili ambayo mmiliki huyo angeweza kufanya ambayo hungeyaona kutoka upande wako.

### B5. Bashiri, Usiendeshe

Unaweka `FOUNDRY_MODEL_DEPLOYMENT` kuwa rejeleo la connection kisha unaendesha `01_first_response.py`. Hati huchapisha nini *kabla* haijatuma prompt? Ni ombi gani **hailitumi** ? Nini hutokea ikiwa huduma inakataa rejeleo? Andika utabiri wako, kisha uulinganishe na ufunguo wa majibu.

### Ufunguo wa Majibu kwa Wakufunzi

| Swali | Jibu |
|---|---|
| B4.1 | Mistari ambayo safu ya connection inasema `none (native)` |
| B4.2 | Connection iliyotajwa humaanisha kuwa deployment hupitia connection hiyo, kwa hiyo model huendeshwa mahali pa kulengwa, si katika resource yako. Matokeo tupu hayathibitishi chochote: hatujathibitisha kuwa huduma huorodhesha models zilizounganishwa kwa njia hii |
| B4.3 | Asilia: `<your-deployment-name>`. Connection: `<connection-name>/<model-name>`. Jina la model, au lakabu ya gateway, hupatikana kutoka kwa mwalimu au kwenye **Models > Connections** kwenye portal, kwa sababu uorodheshaji hauionyeshi |
| B4.4 | Mmiliki wa mahali pa kulengwa. Anaweza kufuta deployment, kubadilisha key, kuondoa ufikiaji wa mradi, kuelekeza lakabu kwenye model nyingine au kustaafisha model. Ombi lililokataliwa huonekana kama hitilafu, lakini lakabu inayoelekeza kimyakimya kwenye model nyingine haionekani, ndiyo maana A3 inaomba backend itajwe kwa maandishi |
| B5 | Huchapisha dokezo "`FOUNDRY_MODEL_DEPLOYMENT` inaonekana kama connection ya mradi ('<connection-name>/<model-name>')", si jina la deployment, kwa hiyo hati hii haitaitafuta ...". Hutuma **hakuna** utafutaji wa deployment. Kisha hutuma prompt ikiwa na rejeleo hilo kama model. Ikiwa huduma italikataa, hati huchapisha hitilafu iliyoelezwa na kusimama, na kusema kuwa hakuna model, connection au endpoint nyingine iliyojaribiwa. Katika uendeshaji wetu wa moja kwa moja, rejeleo lililobuniwa lilikataliwa kwa HTTP 400 (connection haikupatikana)", jambo linaloonyesha kuwa huduma husoma sehemu iliyo kabla ya slash kama jina la connection. Connection halisi haikujaribiwa |

## Mambo Ambayo Mwongozo Huu Hukuthibitisha

| Haijathibitishwa | Kwa nini ni muhimu |
|---|---|
| Kwamba njia ya Responses kwenye endpoint ya mradi inakubali `<connection-name>/<model-name>` halisi unapoita moja kwa moja (`01_first_response.py`) | mradi wetu haukuwa na connection. Rejeleo lililobuniwa lilisomwa kama jina la connection na kukataliwa (HTTP 400), katika njia hii ya moja kwa moja na wakati agent ilipoitwa (`03_prompt_agent.py`). `03_prompt_agent.py` na `04_agent_framework.py` kuhifadhi rejeleo katika agent, ambayo ndiyo matumizi yaliyoandikwa |
| Kwamba deployment inayopitia connection huonyesha jina la connection yake kwenye orodha | SDK ina sehemu ya `connection_name` , lakini orodha halisi tuliyoona haikuwa na deployment iliyounganishwa |
| Msimbo halisi wa hali kwa connection iliyofutwa au isiyoweza kufikiwa | connection iliyobuniwa ilitoa HTTP 400. Kwa connection halisi iliyofutwa au isiyoweza kufikiwa, hati hushughulikia hali hiyo kwa usalama, lakini kidokezo halisi kinaweza kutofautiana |
| Ni majukumu gani yanayoweza kuorodhesha deployments na connections | Sehemu B inaweza kuonyesha `could not list` |
| Jinsi matumizi ya model iliyounganishwa yanavyotozwa, na quota gani inatumika | muulize mmiliki wa mahali pa kulengwa |
| Jukumu gani ambalo mahali pa kulengwa lazima lipe utambulisho unaosimamiwa wa mradi | ukurasa wa Learn hautaji jukumu lolote |

## Marejeo

* [Models zilizounganishwa kwa agents (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Udhibiti wa ufikiaji unaotegemea jukumu kwa Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Ratiba ya kustaafisha models (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [SDK na endpoint za kutumia (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Rudi kwenye README ya nyongeza](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->