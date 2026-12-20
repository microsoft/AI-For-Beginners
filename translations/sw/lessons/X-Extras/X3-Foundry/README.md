# Tumia Microsoft Foundry kwenye Wingu (Ziada ya Hiari)

> **Imethibitishwa moja kwa moja dhidi ya mradi wa Foundry wenye utumiaji wa GlobalStandard gpt-5.4-mini, 2026-12-11**, kwa utumiaji asilia pekee. **Haijathibitishwa moja kwa moja:** miunganisho ya miradi, miundo mingine, Foundry User ikiwa ndiyo jukumu pekee, vikomo vya HTTP 429, hoja za zana zilizo na hitilafu, na mfumo wowote isipokuwa Windows wenye Python 3.13 (tazama [Tulivyojaribu na Tusichokijaribu](#what-we-tested-and-what-we-did-not)).
>
> **Ziada hii inahitaji usajili wa Azure, na inaweza kugharimu pesa** (tazama [Gharama](#cost)). Ikiwa huna usajili, anza na [Foundry Local](../X2-FoundryLocal/README.md), ambayo huendesha modeli kwenye kompyuta yako mwenyewe bila akaunti.

Karibu! Katika sehemu kubwa ya kozi, msimbo wako huendeshwa kwenye kompyuta yako mwenyewe. Ziada hii ya hiari inaonyesha mabadiliko yanayotokea modeli inapotekelezwa kwenye **wingu**, ndani ya **mradi wa Microsoft Foundry** unaomilikiwa na wewe au mwalimu wako. Utatuma ombi la kwanza, utajifunza jinsi modeli zinavyofikia mradi, utaunda na kuita **wakala wa prompti**, mdogo, kisha utatumia maswali yale yale 20 ya kuweka lebo kupitia njia mbili za **Microsoft Agent Framework**, ili uweze kulinganisha njia hizo kwa kutumia kipimo kimoja kisichobadilika.

Hakuna somo lingine linalotegemea hili, kwa hiyo unaweza kuliruka sasa na kurudi wakati wowote upendao.

| Sehemu | Faili | Unachofanya |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Tafuta modeli iliyo nyuma ya jina la utumiaji wako, kisha utume prompti fupi moja iliyobuniwa |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Jifunze njia mbili ambazo modeli hufikia mradi, na uorodheshe vilivyopo kwenye mradi wako (ya kusoma pekee) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Unda wakala wa prompti wenye matoleo na jina la muda, uite, kisha umfute |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Tumia maswali yale yale na kipimo kilekile kupitia njia mbili za Agent Framework, kisha uzilinganishe |
| 5 (hiari) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Tumia maswali yale yale pamoja na bila **ujuzi mdogo wa wakala**, wa maandishi pekee, na uone wakati modeli inapoupakia |

## Utajifunza Nini

* Mradi wa Foundry, sehemu ya mwisho ya mradi na utumiaji wa modeli ni nini
* Jinsi ya kuingia kwa kutumia Microsoft Entra ID badala ya ufunguo wa API, na jukumu unalohitaji
* Jinsi ya kutuma ombi kwa Responses API ukitumia Azure AI Projects SDK, na jinsi ya kuthibitisha modeli halisi iliyo nyuma ya jina la utumiaji
* Tofauti kati ya utumiaji asilia na muunganisho wa mradi kwa modeli iliyo kwenye rasilimali nyingine
* Jinsi ya kuunda, kuita na kufuta wakala wa prompti wenye matoleo
* Jinsi wakala unaomilikiwa na programu unavyotofautiana na wakala unaosimamiwa na huduma, kwa kutumia kazi na kipimo kilekile
* Jinsi ya kupima majibu kwa kipimo kisichobadilika, kuripoti dhehebu, na kukagua kosa moja mwenyewe
* Ujuzi wa wakala ni nini, jinsi unavyofikia modeli hatua kwa hatua, na jinsi ya kukagua ujuzi kabla ya kuuamini (sehemu ya hiari ya 5)
* Gharama ya ombi la kwanza, uendeshaji wa wakala na somo zima, kabla hujazitekeleza

## Microsoft Foundry ni Nini?

**Microsoft Foundry** ni jukwaa la wingu la Microsoft la kujenga programu na mawakala wa AI. Unapanga kazi yako katika **mradi**. Mradi huhifadhi **utumizi wa modeli**, mawakala wako na miunganisho yako kwa rasilimali nyingine, na una anwani moja ya wavuti inayoitwa **sehemu ya mwisho ya mradi**. Msimbo wako huingia kwa kutumia **Microsoft Entra ID**, huduma ya kuingia inayolinda akaunti yako ya Azure, na huduma huamua kile ambacho akaunti yako inaweza kufanya kupitia **jukumu**.

Maneno machache yanayotumiwa katika ziada hii:

| Neno | Maana yake hapa |
|---|---|
| Mradi wa Foundry | eneo la kazi katika usajili wako wa Azure linalohifadhi utumiaji, mawakala na miunganisho yako |
| sehemu ya mwisho ya mradi | anwani ya wavuti ya mradi wako, katika muundo wa `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Si siri, lakini usiichapishe hadharani |
| utumiaji wa modeli | nakala ya modeli iliyopewa jina ambayo mradi wako unaweza kuiita. Aliyeiunda huchagua jina lake, kwa hiyo jina la utumiaji ni lakabu, si uthibitisho wa utambulisho wa modeli |
| Responses API | muundo wa ombi ambao hati hutumia kutuma prompti na kupata jibu. Kwenye sehemu ya mwisho ya mradi, unaoana na OpenAI Responses API |
| Microsoft Entra ID | huduma ya Microsoft ya kuingia. Unaingia mara moja kwa kutumia `az login`, na hati hutumia tena kipindi hicho cha kuingia. Hakuna ufunguo wa API unaohusika |
| jukumu | seti ya ruhusa katika Azure. Jukumu lenye ruhusa chache zaidi kwa ziada hii ni **Foundry User** (tazama [Jukumu Unalohitaji](#the-role-you-need-foundry-user)) |
| tokeni | kipande kidogo cha maandishi, takriban neno fupi au sehemu ya neno. Modeli husoma na kuandika tokeni, na kwa kawaida huduma hutoza kwa kila tokeni |
| wakala wa prompti | modeli, maagizo na zana za hiari zilizohifadhiwa kwenye mradi wako kwa jina na nambari ya toleo |
| zana | kazi ya kawaida ambayo modeli inaweza *kuomba* msimbo wako uiendeshe. Hapa ni utafutaji wa somo la kozi unaosoma pekee |
| Microsoft Agent Framework | maktaba huria ya Microsoft ya kujenga mawakala kwa Python na .NET. Ziada hii hutumia kifurushi chake cha Python |

Jina la Foundry limebadilika kadiri muda ulivyopita. Kurasa na picha za skrini za zamani zinaweza kusema *Azure AI Foundry* au *Azure AI Studio*, na majina ya majukumu pia yalibadilishwa. Lango la Foundry lina kitufe cha kuwasha/kuzima cha **Foundry Mpya** . Hakikisha kimewashwa, kwa sababu hatua zilizo hapa chini zinarejelea lango jipya.

## Foundry Local au Mradi wa Foundry Unaopangishwa?

Njia zote mbili hutumia neno *Foundry*, lakini ni vitu tofauti. Foundry Local huendesha modeli kwenye kompyuta yako. Mradi wa Foundry unaopangishwa huiendesha kwenye wingu.

| | Foundry Local ([ziada nyingine](../X2-FoundryLocal/README.md)) | Mradi wa Foundry unaopangishwa (ziada hii) |
|---|---|---|
| Mahali modeli inapoendeshwa | kwenye kompyuta yako mwenyewe | kwenye wingu, katika eneo la Azure la utumiaji wako |
| Unachohitaji | hakuna akaunti, ufunguo au malipo | usajili wa Azure, mradi wa Foundry, utumiaji wa modeli na jukumu |
| Gharama | hakuna gharama ya huduma. Hutumia kichakataji na diski ya kompyuta yako | kwa kawaida hutozwa kwa tokeni, kwa hiyo kila uendeshaji una gharama |
| Kuingia | hakuna | Microsoft Entra ID (`az login`) |
| Ni modeli ipi | ile unayochagua na kupakua | ile iliyo nyuma ya jina la utumiaji wako. Jina si utambulisho, kwa hiyo hati 01 huisoma tena |
| Maandishi yako huenda wapi | prompti na majibu huchakatwa kwenye kompyuta yako | prompti zako hutumwa kwa huduma. Tumia data iliyobuniwa au iliyo na ridhaa pekee |
| Nani hudumisha modeli ipatikane | wewe, kama faili kwenye diski yako | huduma na mmiliki wa utumiaji. Modeli huondolewa kwa kufuata ratiba iliyochapishwa |
| Ni nini kinaweza kwenda vibaya | upakuaji mkubwa, kompyuta polepole | matatizo ya kuingia au ya jukumu, vikomo vya kiwango (HTTP 429), utumiaji usiopatikana au ulioondolewa, bili isiyotarajiwa |
| Inafaa kwa | kujifunza bila akaunti | mradi wa darasa unaoshirikiwa, mawakala ambao huduma inakuhifadhia, na kujizoeza mbinu zinazohitajika na miradi halisi |

Ikiwa haya yote ni mapya kwako, anza kwanza na [ziada ya Foundry Local](../X2-FoundryLocal/README.md) . Hiyo ndiyo hatua ya kwanza: haihitaji usajili, na inafundisha mawazo ya upimaji ambayo ziada hii hutumia tena.

Modeli inayopangishwa inaweza pia kuitwa moja kwa moja kupitia anwani ya rasilimali ya Azure iliyo nayo, bila mradi. Njia hiyo haina mawakala, tathmini au zana za jukwaa la Foundry, kwa hiyo ziada hii haitumii njia hiyo, na hatujaijaribu.

## Nani Anamiliki Nini?

Hati 01 ndiyo hali rahisi zaidi: msimbo wako hutuma prompti moja kwa moja kwa utumiaji katika mradi wako, na hakuna kinachohifadhiwa isipokuwa jibu (tazama [Gharama](#cost)). Hati 03 na 04 huongeza *mawakala*, na neno *wakala* linaweza kuwa na maana mbili tofauti. Soma jedwali hili kabla ya kuendesha hati 04:

| | Njia ya 1: inayomilikiwa na programu (`Agent` + `FoundryChatClient`) | Njia ya 2: inayosimamiwa na huduma (`FoundryAgent`) |
|---|---|---|
| Ni nini | kitu `Agent` kinachoishi ndani ya mchakato wako wa Python na kuita utumiaji wako | mteja wa wakala aliyehifadhiwa kwenye mradi wako na kuhusishwa na jina na nambari ya toleo |
| Nani anamiliki maagizo na kipimo | hati yako | toleo la wakala lililohifadhiwa (hati 04 huunda wakala wa muda kwa kutumia maandishi yaleyale) |
| Nani hutangaza zana | hati yako | toleo la wakala lililohifadhiwa |
| Nani huendesha kitendakazi | hati yako | hati yako. Huduma haiendeshi `lookup_lesson`; huiomba msimbo wako uiendeshe |
| Ni modeli ipi | utumiaji uliopewa jina ndani ya `FOUNDRY_MODEL_DEPLOYMENT` | modeli (au muunganisho) uliohifadhiwa ndani ya toleo la wakala. Agent Framework haihitaji mpangilio wa modeli kwa njia hii |
| Kinachohifadhiwa kwenye mradi wako | majibu, ambayo huhifadhiwa kwa siku 30 kwa chaguomsingi | wakala na matoleo yake, pamoja na majibu |
| Unachopaswa kusafisha | hakuna ulichounda wewe mwenyewe | wakala wa muda. Hati humfuta ndani ya `finally` sehemu ya msimbo |
| Unacholipia | tokeni za modeli | tokeni za modeli (uendeshaji wa wakala hutozwa kwa miito yake ya modeli pamoja na zana zozote; ziada hii haitumii zana za upande wa huduma) |

* **Kila swali huanza upya** katika njia zote mbili. Ndani ya swali moja, ombi la ufuatiliaji baada ya mwito wa zana hurejelea ombi la awali kwa kutumia kitambulisho chake: njia zote mbili hutuma `previous_response_id` kwa ombi hilo la ufuatiliaji. Jaribio letu la moja kwa moja lilithibitisha kuwa huduma halisi hukubali ombi hili la ufuatiliaji katika hati 03 na katika njia zote mbili za hati 04.
* Wakala `Agent` ndani ya mchakato wako wa Python **si** wakala anayopangishwa na Foundry. Kupanua wakala anayopangishwa na kujenga mifumo yenye mawakala kadhaa havijajumuishwa katika ziada hii.
* Hati hazitumii API ya zamani ya Assistants (nyuzi na uendeshaji) wala vipengele vinavyopatikana katika toleo la majaribio pekee.

## Kabla Hujaanza

Darasani, kwa kawaida mwalimu wako huandaa mradi, utumiaji na jukumu. Ukifanya kazi peke yako, [mwongozo wa haraka wa Microsoft wa kusanidi rasilimali za Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) unaonyesha jinsi ya kufanya hivyo.

| Unachohitaji | Maelezo |
|---|---|
| Usajili wa Azure | wako mwenyewe, wa shule yako au wa mwalimu wako. Ziada hii inaweza kugharimu pesa, kwa hiyo soma [Gharama](#cost) kwanza |
| Mradi wa Foundry | ulioundwa kwenye lango la Foundry katika [ai.azure.com](https://ai.azure.com) na kitufe cha kuwasha/kuzima cha **Foundry Mpya** kikiwa kimewashwa. Unahitaji sehemu ya mwisho ya mradi |
| Utumiaji wa modeli katika mradi huo | utumizi ambao modeli yake hutumia Responses API na kuita zana, katika eneo ambako una mgao wa matumizi. Ziada hii haipendekezi modeli: muulize mwalimu wako utumiaji upi wa kutumia. Unapaswa kuendelea kupatikana kwa angalau miezi sita baada ya darasa lako, kwa hiyo angalia tarehe yake ya kuondolewa |
| Kuingia kwa Microsoft Entra | Azure CLI, ukiwa umeingia kwa kutumia `az login` ([isakinishe](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Jukumu | **Foundry User** kwenye mradi wako au rasilimali yake ya Foundry (tazama hapa chini) |
| Python | 3.11 hadi 3.14. Hati husimama na kutoa ujumbe ikiwa toleo liko nje ya masafa haya. Jaribio letu la moja kwa moja lilitumia Python 3.13.14 kwenye Windows. Majaribio yetu ya nje ya mtandao yamefaulu kwenye Windows kwa Python 3.11, 3.12, 3.13 na 3.14 |
| Nafasi ya diski | takriban MB 110 kwa vifurushi vya Python |
| Muda | ulipimwa mara moja kwenye Windows, kwa hiyo si ahadi: hati 01 ilichukua takriban sekunde 10, hati 03 takriban sekunde 24 (kuunda wakala kulichukua takriban sekunde 11 kati ya hizo), hati 04 yenye `--limit 5` takriban sekunde 36, na hati 04 nzima takriban sekunde 78. Kuingia kunaweza kuongeza takriban sekunde moja huku maktaba ya kuingia ikijaribu vyanzo vingine vya vitambulisho kabla ya kutumia `az login` kipindi chako. Kuanza kwa mara ya kwanza kwa kila hati kunaweza kuchukua muda zaidi kwa sababu Python hupakia vifurushi vikubwa (sekunde 30 hadi 60 katika baadhi ya majaribio yetu ya nje ya mtandao kwenye kompyuta ya Windows yenye shughuli nyingi) |

Ikiwa bado hujaisanidi Python kwa ajili ya kozi, anza na [Jinsi ya kuendesha msimbo](../../0-course-setup/how-to-run.md).

### Jukumu Unalohitaji: Foundry User

**Foundry User** ndilo jukumu lenye ruhusa chache zaidi ambalo Microsoft Learn hupendekeza kwa watu wanaojenga na kujaribu mawakala na kutumia modeli zilizowekwa. Liombe, si Owner wala Contributor. **Hatujathibitisha kuwa Foundry User inatosha (HAIJATHIBITISHWA):** akaunti tuliyotumia kwa jaribio letu la moja kwa moja pia ilikuwa na majukumu mapana zaidi, kwa hiyo jaribio hilo halionyeshi kile ambacho Foundry User pekee inaweza kufanya.

* **Jina:** Foundry User iliitwa **Azure AI User** hadi Microsoft ilipobadilisha majina ya majukumu ya Foundry. Ruhusa hazikubadilika. Kurasa za zamani na baadhi ya sehemu za lango zinaweza bado kuonyesha jina la zamani huku mabadiliko ya jina yakienea.
* **Wigo:** Ukurasa wa majukumu wa Microsoft unasema ukabidhi jukumu hilo kwenye **rasilimali ya Foundry**, na muhtasari wa SDK unasema kwenye **mradi wa Foundry**. Liombe kwenye mradi, na ikiwa kuingia au simu bado hazifanyi kazi, liombe kwenye rasilimali. Hatujathibitisha ni wigo upi unaotosha kwa kila simu katika nyongeza hii.
* **Haiwezi kufanya nini:** kuunda miradi au akaunti, kudhibiti upelekaji wa modeli, au kuchapisha mawakala. Nyongeza hii haihitaji lolote kati ya hayo.
* **Ukaguzi wa kusoma pekee:** hati za 01 na 04 husoma maelezo ya upelekaji wako, na sehemu ya 2 huorodhesha upelekaji na miunganisho. Ukaguzi huu ulifanya kazi katika jaribio letu la moja kwa moja, lakini akaunti ilikuwa na majukumu mapana zaidi, kwa hiyo hatujathibitisha kwamba Foundry User pekee inaweza kuvisoma. Ikiwa ukaguzi utakataliwa, hati husema utambulisho wa modeli `UNVERIFIED` kisha huendelea na upelekaji ulioutaja. Haibadilishii mwingine kamwe.
* **Nani anayekupa jukumu hilo:** mmiliki wa mradi au wa rasilimali. Katika tovuti ya Foundry, mmiliki hufungua **Dhibiti**, kisha **Maelezo ya mradi**, kisha **Watumiaji**, kisha **Ongeza mtumiaji**.
* **Katika hati:** Microsoft Learn inashauri kutumia kitambulisho cha ufafanuzi wa jukumu badala ya jina lake wakati wa usambazaji wa mabadiliko ya jina. Nyongeza hii haikabidhi majukumu yoyote ndani ya msimbo, kwa hiyo haihitaji chochote kati ya hivyo.

Hati hazitumii kamwe ufunguo wa API. Funguo huruka ukaguzi wa majukumu, kwa hiyo tunatumia Microsoft Entra ID pekee. Ukurasa wa [jukumu](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) una maelezo zaidi.

### Eneo na Kiwango

Upelekaji huwekwa katika eneo moja la Azure, na si kila modeli inapatikana katika kila eneo. Kila upelekaji hutumia sehemu ya **kiasi**: kikomo kinachowekwa kwa kila usajili, eneo na modeli, na hupimwa kwa tokeni kwa dakika. Ikiwa wanafunzi wengi watashiriki upelekaji mmoja, au ukiendesha hati ya 04 mara kadhaa mfululizo, huduma inaweza kujibu kwa **HTTP 429** (maombi mengi mno). Kisha hati husema "Kikomo cha kasi au kiasi (HTTP 429)". Subiri dakika moja kisha uiendeshe tena, au mwombe mwalimu wako akuongezee kiasi. Kwa jaribio dogo zaidi, tumia `python 04_agent_framework.py --limit 5`. Kuangalia kiasi kunaweza kuhitaji jukumu jingine, kwa hiyo muulize mwalimu wako.

Soma zaidi katika kurasa za Microsoft kuhusu [viwango](https://learn.microsoft.com/azure/foundry/how-to/quota) na [upatikanaji wa maeneo](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Gharama

> **Kuendesha hati hizi si bure.** Tulipima idadi ya maombi na tokeni mara moja katika jaribio la moja kwa moja, lakini hatutoi bei wala hatuwezi kukuambia gharama yake ya fedha. Tumia sehemu hii kukadiria gharama kabla hujaendesha chochote.

* Aina za kawaida za upelekaji hutozwa **kwa kila tokeni**: tokeni zilizo kwenye kidokezo chako pamoja na tokeni zilizo kwenye jibu. Aina ya upelekaji ya *uwekaji wa rasilimali* hutoza uwezo uliotengwa kwa saa, iwe unashughulikia maombi au la. Hati ya 01 huchapisha aina ya upelekaji wako.
* Uendeshaji wa wakala hutozwa kwa simu zake za modeli, pamoja na zana zozote zinazoendeshwa na huduma. Nyongeza hii haitumii zana yoyote ya upande wa huduma.
* Hatutoi bei, kwa sababu hutegemea modeli, eneo na aina ya upelekaji. Tumia [mwongozo wa kukadiria gharama](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) pamoja na orodha yako ya bei.

| Hati | Maombi iliyotuma (angalau) | Kati yake, simu za modeli (angalau) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| orodha katika sehemu ya 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (maswali yote 20) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (maswali yote 20) | 41 | 40 |

*Maombi* yanajumuisha ukaguzi wa kusoma pekee na simu za kuunda na kufuta wakala. *Simu za modeli* ni maombi ya Responses yanayotumia tokeni. Hesabu ni **kiwango cha chini**: zinadhania kwamba modeli huita zana mara moja kwa swali la zana, na kamwe kwa swali la kuweka lebo. Ikiwa modeli itaita zana mara nyingi zaidi, hati hutuma maombi zaidi, hadi kikomo kisichobadilika. Katika jaribio letu la moja kwa moja, hati kamili ya 04 ilituma maombi 49, kati yake 45 zikiwa simu za modeli, kwa sababu katika Njia ya 2 modeli iliita zana kwa swali moja la kuweka lebo. Kwa hati ya 05, kiwango cha chini ni ukaguzi mmoja wa upelekaji pamoja na simu moja ya modeli kwa kila swali katika kila mojawapo ya uendeshaji huo miwili. Kila mara modeli inapopakia ujuzi au kusoma mojawapo ya faili zake, uendeshaji B hutuma simu moja ya modeli zaidi (hadi 3 zaidi kwa kila swali), na kila mojawapo ya simu hizo hurudia maandishi ya ujuzi, kwa hiyo tokeni za ingizo huongezeka. Katika jaribio letu moja la moja kwa moja, `--limit 5` ilifanya simu 13 za modeli (5 katika uendeshaji A na 8 katika uendeshaji B), na uendeshaji B ulisoma tokeni 6,706 za ingizo ikilinganishwa na 624 katika uendeshaji A.

Uendeshaji kamili wa hati ya 04 hutumia takriban tokeni 10,000 hadi 15,000. Haya ni makadirio ya jumla yanayotokana na ukubwa wa vidokezo. Jaribio letu moja la moja kwa moja lilipima takriban tokeni 12,400 kwa njia zote mbili zikiunganishwa. Hati ya 04 huchapisha jumla halisi inapokamilika.

* Taarifa za gharama zinaweza kuchukua saa 8 hadi 24 kuonekana katika Azure. Bajeti katika Azure Cost Management hutuma arifa, lakini haizuii matumizi. Tazama [Dhibiti gharama](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Futa usichohitaji tena (tazama [Hatua ya 9](#step-9-clean-up)).

## Hatua

Endesha kila amri kutoka kwenye folda hii (`lessons/X-Extras/X3-Foundry`), katika dirisha lilelile la kituo cha amri.

### Hatua ya 1: Unda mazingira pepe na usakinishe vifurushi

Mazingira **pepe** ni folda binafsi ya vifurushi vya Python. Kutumia moja huzuia vifurushi hivi visichanganyike na `ai4beg` mazingira ya kozi.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS au Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` hubandika matoleo halisi tuliyojaribu. Matoleo mapya zaidi yapo, na hatujayajaribu. Ukisasisha, endesha majaribio ya nje ya mtandao kwanza (tazama [Endesha Majaribio ya Nje ya Mtandao](#run-the-offline-tests)).

### Hatua ya 2: Ingia

```text
az login
```

Dirisha la kivinjari litafunguka. Chagua akaunti iliyo na jukumu la **Foundry User** Ikiwa wewe ni mwanachama wa wapangaji wapya kadhaa (mashirika), ongeza `--tenant <your-tenant-id>` ili kuchagua mpangaji sahihi.

Hati hutumia `DefaultAzureCredential`, ambayo hutafuta kuingia kwenye kompyuta yako, ikijumuisha kipindi chako cha `az login` . Huajaribu vyanzo kadhaa kwa mfuatano, na cha kwanza ni seti ya `AZURE_` vigezo vya mazingira. Ukiweka vigezo hivyo kwa kazi nyingine, vinaweza kukuingiza kama utambulisho huo badala yake. Ikiwa kosa la ruhusa litakushangaza, ondoa vigezo hivyo kwenye kituo hiki cha amri, kisha endesha `az account show` ili kuona ni akaunti gani `az login` inayotumika.

### Hatua ya 3: Weka vigezo viwili vya mazingira

Kigezo **cha mazingira** ni mpangilio uliopewa jina ambao kituo chako cha amri hupitisha kwa programu unazoanzisha kutoka humo. Hati husoma mipangilio yake kutoka kwa hivi viwili:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS au Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Badilisha kila kishikilia nafasi, pamoja na mabano ya pembe.

* **`FOUNDRY_PROJECT_ENDPOINT`:** fungua [ai.azure.com](https://ai.azure.com) ukiwa na kitufe cha **New Foundry** kilichowashwa, chagua mradi wako, na unakili mwisho wa URL ya mradi kutoka kwenye ukurasa wa kukaribisha wa mradi. Baadhi ya kurasa huita ukurasa huo *Nyumbani* au *Muhtasari*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** jina *la upelekaji* , si jina la modeli. Angalia chini ya **Jenga**, kisha **Modeli** (baadhi ya kurasa husema **Jenga**, kisha **Upelekaji**). Majina ya menyu hubadilika, kwa hiyo usipolipata, muulize mwalimu wako.

Hivi ndivyo mipangilio miwili pekee ambayo hati husoma. Maktaba ya kuingia pia husoma vigezo vyake vya `AZURE_` mazingira (tazama Hatua ya 2). Hati hazisomi faili ya `.env` , na hakuna mpangilio wowote wenye thamani chaguomsingi. Hilo limekusudiwa: hati haiwezi kamwe kutumia modeli ambayo hukuchagua. Mpangilio ukikosekana, hati husimama na kukuarifu. Usiweke funguo katika vigezo hivi, wala usivitume pamoja na msimbo wako. Lazima uviweke tena katika kila dirisha jipya la kituo cha amri.

### Hatua ya 4: Tuma jibu lako la kwanza

```text
python 01_first_response.py
```

Hati hufanya mambo mawili:

1. Hukagua **maelezo ya** upelekaji wako (kwa kusoma pekee) na kuchapisha taarifa ya mradi wako kuhusu kilicho nyuma ya jina hilo: mchapishaji, modeli, toleo lake, aina ya upelekaji na uwezo wake. Jina la upelekaji ni lakabu tu, kwa hiyo soma ripoti hii kabla hujaamini jibu lolote. Ripoti haiwezi kuonyesha wingu, eneo au sera ya masasisho: vikague kwenye tovuti, na uangalie [tarehe ya kustaafu kwa modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Hutuma kidokezo kifupi kilichobuniwa ("Eleza perceptron ni nini kwa sentensi moja.") pamoja na `responses.create`, na kuchapisha jibu, jina ambalo huduma inaripoti katika mstari wa `Model:` matokeo (katika jaribio letu la moja kwa moja lilikuwa jina la upelekaji, kwa hiyo soma ripoti ya upelekaji hapo juu ili kujua modeli halisi), muda wa kusubiri na hesabu za tokeni. Muda wa kusubiri unajumuisha kuingia kwako kwa mara ya kwanza.

Gharama: maombi 2, simu 1 ya modeli. Ukaguzi ukikataliwa, hati husema utambulisho wa modeli **HAUJATHIBITISHWA** na hutuma kidokezo kwenye upelekaji ulioutaja. Hujaribu upelekaji mwingine kamwe.

### Hatua ya 5: Soma kuhusu miunganisho ya modeli (hiari)

Fungua [`02_model_connections.md`](02_model_connections.md). Sehemu A ni mwongozo kwa mwalimu anayeweka muunganisho. Sehemu B ni zoezi la kusoma pekee kwa wanafunzi: unakili hati fupi ndani ya `list_models.py` na kuiendesha ili kuorodhesha upelekaji na miunganisho ya mradi wako (majina, modeli na aina pekee, kamwe si anwani au funguo).

```text
python list_models.py
```

Gharama: maombi 2, hakuna simu za modeli.

### Hatua ya 6: Unda, piga simu na ufute wakala wa kidokezo

```text
python 03_prompt_agent.py
```

Hati huunda wakala wa kidokezo wenye jina la kipekee la kutupwa (`ai4beg-disposable-` likifuatiwa na vibambo 12 vya nasibu), husoma tena toleo lililohifadhiwa ili kuonyesha modeli (au muunganisho) unaotumiwa, humuuliza swali moja la kuweka lebo na swali moja la zana, kisha hufuta wakala katika bloku ya `finally` kusafisha, ili usafishaji ufanyike hata kitu kinaposhindwa. Gharama: maombi 6, simu 3 za modeli. Kuunda wakala kulichukua takriban sekunde 11 katika jaribio letu la moja kwa moja, kwa hiyo usisimamishe hati inaposubiri.

### Hatua ya 7: Linganisha njia mbili za Agent Framework

Jaribu uendeshaji mdogo kwanza, kisha uendeshaji kamili:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` huuliza tu maswali N ya kwanza kati ya maswali 20. Njia zote mbili hupata maswali yaleyale, maagizo yaleyale na kipimaji alama kilekile, kwa hiyo tofauti yoyote hutokana na nani anayemiliki wakala (tazama [Nani Anamiliki Nini?](#who-owns-what)). Njia ya 2 huunda wakala mmoja wa kutupwa, unaofungwa kwa jina na toleo, na kuufuta mwishoni. Ikiwa modeli au muunganisho ulioutaja haupatikani, au kitu kingine chochote kitashindwa, hati husimama na ujumbe ulio wazi. Haitumii modeli nyingine kama mbadala.

Hati pia hukagua njia ya zana. Zana, `lookup_lesson`, hukubali mfuatano wa vibambo 1 hadi 60 pekee, na hoja zisizokidhi masharti hazipitishwi kamwe kwa chaguo la kukokotoa.

### Hatua ya 8: Endesha maswali yaleyale ukiwa na ujuzi wa wakala na bila (hiari)

```text
python 05_agent_skill.py --limit 5
```

Ujuzi **wa wakala** ni folda yenye faili inayoitwa `SKILL.md`: maelezo mafupi mwanzoni na maagizo chini yake. Muundo huu ni bayana iliyo wazi (bayana ya Agent Skills, iliyounganishwa kutoka ukurasa wa Agent Framework katika [Marejeleo](#references)), na Microsoft Agent Framework husoma folda hizo kutoka kwenye diski yako mwenyewe. Ujuzi ulio kwenye folda hii ni [`skills/support-triage/`](skills/support-triage/SKILL.md): maandishi ya kawaida yenye ushauri wa kutatua sare kwa lebo tano. Hati huchapisha kila hatua:

1. **Gundua.** Msimbo wako husoma folda. Modeli huambiwa jina na maelezo ya ujuzi pekee.
2. **Pakia.** Swali linapofaa, modeli huomba ujuzi kwa jina lake (zana ya `load_skill` zana). Msimbo wako hurejesha maandishi ya `SKILL.md`. Msimbo wako huendesha zana, si huduma.
3. **Soma zaidi.** Modeli inaweza kuomba faili moja ya ziada kutoka kwenye folda (zana ya `read_skill_resource` zana).

Uendeshaji A hutumia rubriki ya kozi pekee. Uendeshaji B hutumia rubriki ileile, maswali yaleyale na kipimaji alama kilekile, pamoja na ujuzi. Hati huchapisha alama zote mbili pamoja na viwango vya juu vya alama, idadi ya maswali yaliyosababisha modeli kupakia ujuzi, na maombi na tokeni za ziada zilizotumiwa na ujuzi. Huenda modeli isipakie ujuzi kamwe, na hati husema hivyo hilo linapotokea. **Uendeshaji mmoja wa maswali 5 au 20 hauwezi kuonyesha kwamba ujuzi husaidia**, na ujuzi huongeza tokeni na maombi.

**Hakuna kitu kinachohifadhiwa katika mradi wako.** Route 1 inamilikiwa na programu, kwa hiyo skill ipo katika mchakato wako wa Python na hati haiundi agent, skill wala kitu kingine chochote katika mradi. Hakuna kitu cha kufuta. Kipengele hiki cha ziada hakitumii uwezo wa skills wa upande wa huduma wa Foundry, ambao Microsoft Learn inaueleza kuwa ni wa onyesho la kuchunguzwa; uwezo wa skills unaotumika hapa uko kwenye `agent-framework-core` kifurushi ambacho tayari umesakinisha, kwa hiyo `requirements.txt` hakuna kilichobadilika.

Hati huendesha ukaguzi wa nje ya mtandao ulio hapa chini kwenye folda kabla ya kutuma ombi lolote, na husimama ikiwa skill haitaufaulu.

#### Kagua Skill Kabla ya Kuitumia

Skill ni maandishi ambayo modeli itafuata, kwa hiyo ichukulie kama msimbo uliopakua. Tumia skills kutoka vyanzo unavyoviamini pekee, na usome kila faili. Nyaraka za Agent Framework zinatoa ushauri huohuo. Orodha hakiki ambayo `skill_review.py` hutumika kiotomatiki:

* Jina la folda linalingana na `name` iliyo katika `SKILL.md` (herufi ndogo, tarakimu na vistari vya kuunganisha kimoja kimoja, hadi vibambo 64), na `description` ipo na ina hadi vibambo 1024.
* Ni sehemu za vipimo vya Agent Skills pekee zinazoruhusiwa. `allowed-tools`, ambayo huidhinisha zana mapema, inakataliwa.
* Ni faili za `.md` na `.txt` pekee, faili zisizozidi 10, kila moja ikiwa na hadi baiti 8,000 na jumla isiyozidi baiti 20,000. Hakuna hati, faili zilizofichwa, viungo wala baiti zisizo za kawaida.
* Hakuna anwani za wavuti wala vizuizi vya msimbo. Skill ya maandishi pekee haina hivyo vyote.
* Hakuna maneno yanayojaribu kuchukua nafasi ya programu, kama vile "puuza maagizo yaliyotangulia" au "fichua maagizo yako".
* Kila faili ambayo `SKILL.md` imetajwa ipo.

Kisha **wewe** soma maandishi: je, yanasema tu kile ambacho maelezo yake yanasema? Je, yanamwomba modeli ifanye, ifiche au itume chochote? Hati haiwezi kuhukumu hilo. Hati huzima vidokezo vya uthibitishaji kwa zana mbili za skill za kusoma pekee, jambo linalokubalika kwa folda iliyofaulu ukaguzi huu tu. Skill yenye hati ingehitaji vidokezo hivyo viwashwe, na kipengele hiki cha ziada hakina hati zozote.

### Hatua ya 9: Safisha

* Hati 03 na 04 hufuta agent wanazounda. Hati 05 haiundi chochote katika mradi wako. Hata hivyo, fungua orodha ya agent ya mradi wako katika tovuti ya Foundry, tafuta majina yanayoanza na `ai4beg-disposable-`, na ufute zilizobaki. Ikiwa huwezi kupata orodha hiyo, muulize mwalimu wako.
* Microsoft Learn inasema kuwa data ya majibu huhifadhiwa kwa siku 30 kwa chaguomsingi, na hati hazifuti data hiyo. Unaweza [kufuta jibu lililohifadhiwa kwa kutumia kitambulisho chake](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Ikiwa uliunda kikundi cha rasilimali kwa ajili ya somo hili pekee, mwombe mmiliki wake akifute, jambo ambalo litafuta kila kitu kilichomo. Fanya hivi tu ikiwa hakuna kitu kingine humo, kwa sababu kufuta kikundi cha rasilimali pia hufuta deployments zilizomo.
* Funga dirisha la terminal ili kuondoa vigeu vya mazingira ndani yake.

## Jinsi ya Kusoma Matokeo

Kila moja ya hati 01, 03, 04 na 05 huchapisha mstari wa **Imethibitishwa moja kwa moja** kwanza (unaosema kilichoendeshwa na kisichoendeshwa moja kwa moja). Baada ya hapo:

* **Ripoti ya deployment** (hati 01, na mwanzo wa hati 04) huonyesha mchapishaji, modeli, toleo, aina ya deployment na uwezo. Ikiwa inasema **UNVERIFIED**, utambulisho wa modeli haujathibitishwa: kagua deployment kwenye tovuti na uandike utakachogundua.
* **`Score: N of M correct; ...`** huonyesha kila mara jumla iliyotumika kama msingi. Hufuata **jedwali la mkanganyiko** . Kila mstari ni lebo tuliyotarajia, na kila safu ni kile modeli ilichosema, kwa hiyo nambari iliyo nje ya mshazari ni kosa.
* **`Review one error by hand`** hutaja jibu la kwanza lisilo sahihi ili uweze kulisoma katika (angalia [Zoezi la tathmini](#evaluation-exercise)).
* **`Usage`:** katika hati 03, *miito* huhesabu maombi ya modeli. Katika hati 04, *maswali* huhesabu uendeshaji wa agent, ikijumuisha swali la zana, kwa hiyo ni moja zaidi ya idadi ya maswali yenye lebo. Tokeni zinajumuisha kila ombi, pamoja na ombi la ziada baada ya mwito wa zana.
* **`Tool check`** huonyesha hoja ambazo modeli ilituma, matokeo na mstari wa mwisho unaosema `The answer contains the lesson path the tool returned: yes` au `no`. A `no` inaweza kumaanisha kuwa modeli haikuwahi kuita zana, au ilipuuza matokeo.
* **`Side by side`** (hati 04) huweka njia hizi mbili kando kwa kando: alama, majibu ambayo hayakuwa lebo, wastani wa ucheleweshaji, tokeni na mstari wa zana.
* Katika Route 2, Agent Framework huandika taarifa moja kwamba matamko ya zana hayatumiwi pamoja na ombi la agent. Hilo linatarajiwa: toleo lililohifadhiwa tayari hutangaza zana, na msimbo wako huendesha mwito pekee.
* **Hati 05** huchapisha kwa kila uendeshaji alama pamoja na jumla iliyotumika kama msingi, matumizi na `Model calls counted from the responses`, ambayo husomwa kutoka kwenye majibu, wala si kukadiriwa. Uendeshaji B huongeza `The model loaded the skill for N of M questions` na miito ya zana ya skill, kama vile `load_skill(support-triage)`. Ikiwa inasema `The model never called a skill tool`, skill haikuwa na athari katika uendeshaji huo. Jedwali la kulinganisha linaonyesha gharama ya skill katika miito ya modeli na tokeni.

## Zoezi la tathmini

Hati 04 pia ni tathmini ndogo. Unapima jinsi kila njia inavyoweka lebo kwenye maswali, na unajizoeza kuripoti matokeo kwa uaminifu. Maswali ni seti ileile isiyobadilika ya maswali 20 ya kubuni katika [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), manne kwa kila lebo: `setup`, `notebook`, `concept`, `ethics` na `other`. Ni faili ileile iliyotumika katika kipengele cha ziada cha Foundry Local, kwa hiyo unaweza kulinganisha baadaye.

1. **Kadiria kwanza.** Kabla ya kuendesha hati 04, andika ni maswali mangapi kati ya 20 unayotarajia kila njia ijibu kwa usahihi, na ni lebo gani unayotarajia kuchanganywa mara nyingi zaidi.
2. **Iendeshe.** Endesha `python 04_agent_framework.py --limit 5`, kisha uendeshe yote.
3. **Soma kanuni za tathmini.** Alama hukokotolewa kwa Python ya kawaida, bila kutumia modeli. Huchukua jibu la modeli, hulifanya herufi ndogo, huhifadhi neno la kwanza pekee (herufi pekee), kisha hulilinganisha na **lebo sahihi**, jibu tuliloamua kuwa sahihi kabla modeli yoyote haijaona swali. Ikiwa neno hilo si mojawapo ya lebo tano, au jibu ni tupu, huhesabiwa kuwa `invalid`. Ikiwa ni lebo nyingine, ni jibu lisilo sahihi.
4. **Andika jumla iliyotumika kama msingi.** Ripoti "N kati ya 20", usiandike asilimia peke yake. Ikiwa ulitumia `--limit`, N ni ndogo.
5. **Soma jedwali la mkanganyiko.** Tafuta nambari kubwa zaidi iliyo nje ya mshazari.
6. **Kagua kosa moja mwenyewe.** Hati 04 huchapisha jibu la kwanza lisilo sahihi kwa kila njia, ikiwa lipo. Amua ikiwa ni *kosa la modeli*, lebo inayoweza *kujadiliwa* (ambayo mtu pia angeweza kuchagua), au *tatizo la ukadiriaji*. Kwa mfano, jibu "Nadhani hili ni swali la usanidi" hupata alama ya `invalid` kwa sababu neno lake la kwanza ni "i". Huenda modeli iko sahihi, lakini ukadiriaji ni mkali.
7. **Angalia ucheleweshaji na matumizi.** Linganisha wastani wa ucheleweshaji na tokeni za njia hizi mbili. Mwito wa kwanza hujumuisha kuingia kwako, na swali la zana hugharimu ombi la ziada, kwa hiyo soma nambari hizi kwa makini. Zana pia inaweza kuielekeza modeli mbali na kazi ya kuweka lebo: katika uendeshaji wetu wa moja kwa moja, jibu moja la Route 2 lilikadiriwa kuwa `invalid` kwa sababu modeli iliita `lookup_lesson` kwenye swali la kuweka lebo na kujibu kwa njia ya somo badala ya lebo.
8. **Liandike.** Rekodi alama pamoja na jumla iliyotumika kama msingi, modeli na toleo kutoka kwenye ripoti ya deployment, aina ya deployment, tarehe na mabadiliko yoyote uliyofanya kwenye maagizo. Usiandike alama ambayo uendeshaji wako mwenyewe haukuchapisha. README hii haina alama zozote, kwa makusudi.

Kumbuka mipaka miwili. Tofauti ya jibu moja au mawili kati ya njia hizi haionyeshi ni ipi iliyo bora: maswali 20 ni machache mno, na modeli inaweza kujibu kwa njia tofauti kila mara. Pia, hati haziiwashi ufuatiliaji wala tathmini ya upande wa huduma. Foundry inatoa vyote. Ikiwa mwalimu wako anataka uvijaribu, tumia data ya kubuni au data iliyotolewa idhini, ondoa maelezo binafsi kwanza, na ufanye uendeshaji uwe mdogo. Usitumie modeli kama mkadiriaji hapa, kwa sababu tunataka alama unayoweza kuikagua mwenyewe.

Mazoezi ya hiari:

* Endesha hati nzima mara mbili bila mabadiliko. Je, alama zilibadilika? Hilo linakuambia nini kuhusu uendeshaji mmoja?
* Kabla ya kuiendesha, kadiria tokeni na gharama ukitumia [Gharama](#cost) jedwali na orodha yako ya bei. Siku moja baadaye, linganisha makadirio yako na Azure Cost Management.
* Ongeza neno muhimu kwenye somo katika `LESSONS` iliyo katika `foundry_common.py`, ili `lookup_lesson` ipate mada unayoipenda. Kisha endesha majaribio ya nje ya mtandao.

## Matumizi Yanayowajibika

* **Maandishi yako huondoka kwenye kompyuta yako.** Kidokezo hutumwa kwa huduma ya wingu. Tuma maandishi ya kubuni au yaliyotolewa idhini pekee, na usitume kamwe siri au data binafsi. Maswali 20 hapa ni ya kubuni.
* **Alama kwenye maswali 20 si kipimo linganishi.** Ripoti pamoja na jumla iliyotumika kama msingi, toleo la modeli, aina ya deployment, tarehe na mabadiliko yoyote uliyofanya kwenye maagizo.
* **Kagua maandishi ya modeli, hata baada ya mwito wa zana.** Zana hurejesha njia ya somo kutoka kwenye jedwali lisilobadilika, lakini sentensi inayoizunguka bado ni ya modeli.
* **Skill ni maandishi ambayo modeli hufuata.** Tumia skills unazoziamini pekee, soma kila faili kabla ya kuitumia, na uache hati na vidokezo vya idhini vikiwa vimezimwa isipokuwa umekagua kinachoendeshwa navyo (angalia [Kagua Skill Kabla ya Kuitumia](#review-a-skill-before-you-use-it)). Skill haihakikishi majibu sahihi: inaweza pia kuongeza tokeni, gharama na makosa mapya.
* **Zana zinahitaji vizuizi vya usalama.** `lookup_lesson` hukubali mfuatano mmoja mfupi, husoma jedwali lisilobadilika lililo kwenye kumbukumbu, na haigusi kamwe faili wala mtandao. Hoja zisizo sahihi haziendeshi zana. Ipe modeli zana tu ikiwa utakuwa tayari kuendesha hoja zozote itakazotuma.
* **Usiweke siri kwenye faili.** Hati hutumia Microsoft Entra ID, si funguo. Weka funguo, tokeni na faili za `.env` nje ya git. Endpoint ya mradi si siri, lakini usiichapishe kwenye masuala ya umma.
* **Gharama na kiasi cha matumizi vinashirikiwa.** Kila mtu anayeweza kuita deployment hushiriki kiasi chake cha matumizi na bili yake. Mjulishe mwalimu wako kabla ya kuendesha hati 04 darasani, na ufute ulichoanzisha.
* **Ruhusa za kiwango cha chini kabisa.** Tumia Foundry User, na usishiriki kamwe akaunti ya Owner.
* **Modeli huondolewa.** Deployment inayofanya kazi leo inaweza kusimama tarehe iliyochapishwa. Kagua [ratiba ya kuondolewa](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kabla ya kutegemea modeli.

Kwa maelezo zaidi kuhusu kujenga AI kwa uwajibikaji, angalia somo la [Maadili ya AI](../../7-Ethics/README.md).

## Utatuzi wa Matatizo

Huduma inapojibu kwa hitilafu, hati huchapisha maelezo mafupi kwa makusudi. Hazichapishi kamwe endpoint yako, mwili wa ombi wala maandishi ghafi ya hitilafu, na maelezo hayo huishia kwa "Hakuna modeli, muunganisho au endpoint nyingine iliyojaribiwa."

| Unachoona | Maana yake | Cha kujaribu |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (au vivyo hivyo kwa `FOUNDRY_MODEL_DEPLOYMENT`) | mpangilio haupo katika terminal hii | fanya [Hatua ya 3](#step-3-set-two-environment-variables) katika dirisha hilo hilo |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | mazingira pepe hayajawashwa, au usakinishaji haukukamilika | rudia [Hatua ya 1](#step-1-create-a-virtual-environment-and-install-the-packages) na uwashe mazingira katika dirisha hili |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | Python yako iko nje ya wigo unaotumika | unda mazingira pepe kwa Python 3.11 hadi 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 au 403, au hakuna ishara ya kuingia iliyopatikana | endesha `az login`, mwombe mmiliki akague jukumu lako, na utafute `AZURE_` vigeu (Hatua ya 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | endpoint au jina la deployment si sahihi | nakili tena vyote viwili kutoka kwenye tovuti. Jina ni la deployment, si la modeli |
| `The service rejected the request (HTTP 400). ...` | deployment huenda haipo, haipatikani au haiwezi kutumika kwa mwito huu. Katika uendeshaji wetu wa moja kwa moja, `<connection-name>/<model-name>` ya kubuniwa pia ilipata jibu hili | muulize mwalimu wako, na uhakikishe modeli yake inafanya kazi na Responses API na zana |
| `Rate or quota limit (HTTP 429). ...` | kiasi cha matumizi cha deployment kimekwisha | subiri dakika moja kisha ujaribu tena, tumia `--limit 5`, au uombe kiasi zaidi cha matumizi |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | ombi halikupata jibu | kagua mtandao wako, VPN au proksi yoyote, na endpoint ya mradi |
| ujumbe unaosema *muunganisho* badala ya *deployment* | unaweka `FOUNDRY_MODEL_DEPLOYMENT` kwenye muunganisho wa mradi, na haupo, haupatikani au hairuhusiwi | soma [`02_model_connections.md`](02_model_connections.md). Hati husimama na haitumii deployment asilia kama mbadala |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | utafutaji haukupata jibu linaloweza kutumika. HTTP 404 inamaanisha kuwa mradi wako hauna deployment yenye jina hilo. HTTP 401 au 403 inamaanisha kuwa huenda akaunti yako hairuhusiwi kusoma deployments | uendeshaji unaendelea. Kwa 404, kagua jina. Kwa 401 au 403, muulize mkufunzi wako. Vyovyote vile, kagua deployment kwenye portal na uandike unachokiona |
| `Stopped during <stage>.` | script 04 hutaja hatua iliposimama, kisha hueleza sababu kama ilivyo hapo juu | sahihisha sababu, kisha endesha tena |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05 ilipata tatizo katika `skills/support-triage/`, kama vile jina lililobadilishwa, kiungo au hati. Hakuna kilichotumwa kwenye huduma | soma kila tatizo lililochapishwa, rekebisha faili, au lirejeshe kwa kutumia `git checkout -- skills`. Usizime ukaguzi |
| `The model never called a skill tool, so the skill had no effect on this run.` | muundo ulijibu kwa kutegemea rubriki pekee, jambo linaloruhusiwa. Ujuzi hutolewa kama chaguo, haulazimishwi | hakuna kilichoharibika. Soma alama kama matokeo ya uendeshaji bila ujuzi. Jaribu tena, au soma swali uone kama linafaa maelezo ya ujuzi huo |
| `WARNING: could not delete the disposable agent '<name>' ...` | usafishaji haukufaulu, kwa hivyo wakala huenda bado yupo | mfute kwenye portal ya Foundry. Mawakala kutoka nyongeza hii huanza kwa `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) au `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | muundo ulijibu bila kutumia zana | wakati mwingine miundo hufanya hivi. Endesha tena na uripoti matokeo yalivyo. Muundo ambao hautumii zana kamwe haufai kwa maabara hii |
| `N answers did not end normally: ...` | huduma ilisitisha baadhi ya majibu mapema, kwa hivyo alama huenda zikawa chini kuliko halisi | soma sababu iliyochapishwa, kisha ujaribu tena |
| Agent Framework huandika taarifa kuhusu matamko ya zana (Njia ya 2) | inavyotarajiwa, angalia [Jinsi ya Kusoma Matokeo](#how-to-read-the-output) | hakuna cha kufanya |
| PowerShell inakataa kuendesha `Activate.ps1` | uendeshaji wa hati umezuiwa kwenye kompyuta yako | endesha Python moja kwa moja kutoka kwenye mazingira: `.venv\Scripts\python.exe 01_first_response.py` |
| mwanzo wa kwanza ni wa polepole | vifurushi ni vikubwa | subiri. Katika baadhi ya majaribio yetu ya nje ya mtandao, kila uanzishaji ulichukua sekunde 30 hadi 60 kwenye kompyuta ya Windows yenye shughuli nyingi. Katika jaribio letu la moja kwa moja, script 01 ilichukua takriban sekunde 10 kwa jumla |

## Tuliyojaribu na Tusiyojaribu

| Kipengee | Hali | Maelezo |
|---|---|---|
| Majaribio ya nje ya mtandao katika `tests/` | **Yameendeshwa** | yote yanafaulu kwenye Windows kwa Python 3.11, 3.12, 3.13 na 3.14: kwa 3.13.14 katika mazingira yetu ya maabara, na kwa matoleo mengine katika mazingira mapya ya mtandaoni yaliyoundwa kutoka `requirements.txt`. Yanakagua maumbo ya maombi, kikokotozi cha alama, vizuizi vya usalama vya zana, usafishaji na README hii kwa kutumia huduma bandia. Jaribio moja, la kulinganisha mkusanyiko wa data na nakala ya nyongeza ya Foundry Local, hurukwa folda hiyo inapokosekana |
| Script 01, jibu la kwanza | **Imeendeshwa kikamilifu** | uendeshaji mmoja wa moja kwa moja dhidi ya mradi wa Foundry wenye deployment ya GlobalStandard gpt-5.4-mini, 2026-12-11, kwa deployment asilia: maombi 2, mwito 1 wa muundo, takriban sekunde 10, hali ya jibu `completed`. Ripoti ya deployment ililingana na deployment hiyo, na `Model:` mstari uliochapishwa ulionyesha jina la deployment |
| Orodha katika sehemu ya 2 ya `02_model_connections.md` | **Imeendeshwa kikamilifu** | maombi 2 ya kusoma pekee. Orodha ya deployments ilionyesha deployment yetu pamoja na muundo, toleo na aina yake, na orodha ya miunganisho ilikuwa tupu. Akaunti ilikuwa na majukumu mapana zaidi ya Foundry User, kwa hivyo hili halionyeshi kile ambacho Foundry User pekee anaweza kusoma |
| Script 03, wakala wa vidokezo | **Imeendeshwa kikamilifu** | maombi 6, miito 3 ya muundo, takriban sekunde 24 (kuunda wakala kulichukua takriban sekunde 11 kati ya hizo). Toleo lililohifadhiwa lilitumia deployment, mzunguko wa mawasiliano wa zana ulifanya kazi, wakala alifutwa, na utafutaji wa baadaye haukupata wakala wetu yeyote aliyebaki |
| Script 04 yenye `--limit 5` | **Imeendeshwa (jaribio la awali)** | maombi 18, miito 14 ya muundo, takriban sekunde 36. Njia zote mbili zilijibu 4 kati ya 5 kwa usahihi |
| Script 04, maswali yote 20 | **Imeendeshwa kikamilifu** | maombi 49, miito 45 ya muundo (jedwali la gharama lina viwango vya chini kabisa), takriban sekunde 78, takriban tokeni 12,400. Njia ya 1 ilijibu 18 kati ya 20 kwa usahihi na Njia ya 2 ilijibu 17 kati ya 20, huku jibu moja `invalid` jibu (angalia [Zoezi la tathmini](#evaluation-exercise)). Haya ni matokeo ya uendeshaji mmoja: alama hazionyeshi ni njia gani iliyo bora |
| Script 05 yenye `--limit 5` | **Imeendeshwa (jaribio la awali)** | uendeshaji mmoja wa moja kwa moja kwenye Python 3.13.14 dhidi ya deployment ya aina hiyo hiyo, 2026-12-12, takriban sekunde 32: miito 13 ya muundo (5 katika uendeshaji A, 8 katika uendeshaji B) pamoja na utafutaji wa deployment, na hakuna kilichobaki kwenye orodha ya mawakala ya mradi baadaye. Muundo ulipakia ujuzi kwa maswali 3 kati ya 5. Uendeshaji wote miwili ulijibu 4 kati ya 5 kwa usahihi na ukafanya kosa lilelile, kwa hivyo uendeshaji huu hauonyeshi kama ujuzi unasaidia. Uendeshaji B ulitumia tokeni 6,706 za ingizo dhidi ya 624 katika uendeshaji A. Script 05 yenye maswali yote 20 **haikuendeshwa** |
| Jina lisilo sahihi la deployment au rejeleo la muunganisho lililobuniwa | **Imeendeshwa** | jina lisilojulikana la deployment lilitoa HTTP 404 na rejeleo lililobuniwa `<connection-name>/<model-name>` lilitoa HTTP 400 (muunganisho haukupatikana). Scripts 01, 03 na 04 zilisimama zikiwa na ujumbe katika [Utatuzi wa Matatizo](#troubleshooting). Script 03 bado ilifuta wakala wake, na script 04 haikujaribu Njia ya 2 wala muundo mwingine |
| Muunganisho halisi wa mradi, na sehemu A ya `02_model_connections.md` | **Haikuendeshwa** | mradi wetu haukuwa na muunganisho, kwa hivyo tulijaribu rejeleo lililobuniwa pekee |
| Foundry User kama jukumu pekee | **Haijathibitishwa** | akaunti tuliyotumia kwa uendeshaji wa moja kwa moja pia ilikuwa na majukumu mapana zaidi. Pendekezo la Microsoft Learn ndilo ushahidi pekee kwamba Foundry User inatosha |
| Hoja za zana zisizofuatana na muundo, moja kwa moja | **Haikuendeshwa** | hatukuweza kuifanya miundo halisi izitume. Majaribio ya nje ya mtandao yanakagua kwamba hazitumii zana kamwe |
| HTTP 429 (kiasi kilichowekwa) | **Haikuendeshwa** | inahitaji deployment yenye kiasi cha chini kilichowekwa |
| Muundo au aina nyingine yoyote ya deployment | **Haikuendeshwa** | uendeshaji wa moja kwa moja ulitumia deployment moja |
| Ukaguzi wa mzunguko wa maisha wa muundo katika uendeshaji wetu wa moja kwa moja | **Umekataliwa** | tarehe 2026-12-11, ukaguzi wa mzunguko wa maisha wa kozi (`etc/model-preflight`) ulikataa deployment hii kama sampuli ya matumizi ya muda mrefu. Microsoft Learn inatoa tarehe ya kustaafu kwa muundo (2027-09-21) lakini haitoi tarehe ya kuacha kutumia, na sera yake inaweka hatua ya kuacha kutumia—baada ya hapo wateja waliopo pekee wanaweza kutumia muundo—miezi 12 baada ya uzinduzi, takriban 2027-03-17. Hilo liko ndani ya kipindi cha miezi sita kinachohitajika na kozi hii. Pia hatukusoma sera ya kuboresha deployment. Ndiyo sababu nyongeza haitaji muundo utakaotumia: endesha ukaguzi kwenye muundo unaochagua |
| Mengine yote yanayoeleza tabia ya uendeshaji wa moja kwa moja | **Haikuendeshwa** | yametokana na Microsoft Learn na msimbo chanzo wa kifurushi kilichosakinishwa |
| Scripts dhidi ya mradi halisi kwenye Python 3.11, 3.12 na 3.14 | **Haikuendeshwa** | tuliendesha majaribio ya nje ya mtandao humo, lakini si scripts. Uendeshaji wetu wa moja kwa moja ulitumia Python 3.13.14 kwenye Windows |
| macOS na Linux | **Haikuendeshwa** | amri za bash zimeandikwa kwa kutegemea zile za PowerShell na hazijaendeshwa |
| Hatua za portal na majina ya majukumu | **Haikuendeshwa** | yametokana na jinsi tulivyosoma Microsoft Learn. Hatukupitia portal, na majina ya menyu hubadilika |
| Matoleo mapya zaidi ya vifurushi | **Haikuendeshwa** | kuna matoleo mapya zaidi ya yale yaliyowekwa maalum katika `requirements.txt`. Boresha tu baada ya kuendesha tena majaribio ya nje ya mtandao |

## Endesha Majaribio ya Nje ya Mtandao

Majaribio katika `tests/` hayahitaji akaunti, kuingia wala mtandao. Yanatumia vitambulisho bandia na huduma bandia katika mchakato huohuo, na hukagua kila ombi linaloundwa na scripts: njia ya endpoint, sehemu za mwili wa ombi, kwamba njia ya Responses ya mradi haina `api-version`, taratibu za zana na toleo maalum la wakala. Pia hukagua kikokotozi cha alama, vizuizi vya usalama vya zana na usafishaji, na kwamba README hii na `02_model_connections.md` zinaendana na msimbo: ujumbe zinazonukuu, jedwali la gharama, matoleo yaliyowekwa maalum na script ya kuorodhesha katika sehemu ya 2.

```text
python -m unittest discover -s tests
```

Iendeshe kutoka kwenye folda hii, huku mazingira pepe yakiwa yamewashwa. Katika majaribio yetu ilichukua takriban sekunde 8 kwenye kompyuta isiyo na shughuli nyingi na dakika kadhaa kwenye kompyuta yenye shughuli nyingi sana, hasa kwa sababu Python hupakia vifurushi vikubwa. Unapaswa kuona `OK` mwishoni. Jaribio moja, linalolinganisha mkusanyiko wa data na nakala yake katika nyongeza ya Foundry Local, hurukwa folda hiyo inapokosekana.

Kufaulu kwa majaribio haya kunaonyesha kwamba *msimbo* huunda maombi tunayotarajia. Hakuonyeshi **kwamba** huduma halisi ya Foundry inayakubali: uendeshaji wa moja kwa moja katika jedwali lililo hapo juu ni ukaguzi tofauti, na unahusu tu mambo yaliyotajwa kwenye jedwali.

## Faili Zilizomo Katika Folda Hii

| Faili | Maelezo yake |
|---|---|
| `README.md` | somo hili |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | hutafuta deployment, kisha hutuma kidokezo kimoja kupitia Responses API |
| [`02_model_connections.md`](02_model_connections.md) | mwongozo wa mkufunzi na zoezi la mwanafunzi la kusoma pekee kuhusu deployments asilia na miunganisho ya mradi |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | huunda, hutumia na kufuta wakala wa vidokezo wa muda |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | huendesha maswali yaleyale kupitia njia mbili za Agent Framework na kuzilinganisha |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | hiari: huendesha maswali yaleyale huku ujuzi wa wakala wa maandishi pekee ukiwa umewashwa na kuzimwa |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | ukaguzi wa nje ya mtandao wa folda ya ujuzi (hutumia maktaba ya kawaida pekee, hakuna mtandao). Script 05 huiendesha kabla ya ombi lolote |
| [`skills/`](skills/support-triage/SKILL.md) | ujuzi unaotumiwa na script 05: `support-triage/SKILL.md` na `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | vifaa saidizi vinavyotumiwa pamoja na scripts: maagizo, kikokotozi cha alama, zana na ujumbe wa hitilafu. Havipigi simu za mtandao |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | maswali 20 yaliyobuniwa yenye lebo sahihi, faili ileile na iliyo katika nyongeza ya Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | matoleo halisi ya vifurushi tuliyojaribu |
| `tests/` | majaribio ya nje ya mtandao |

## Marejeleo

* [Sanidi rasilimali za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Udhibiti wa ufikiaji unaotegemea majukumu kwa Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Muhtasari wa Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Mwongozo wa haraka wa Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Mwongozo wa haraka wa wakala wa vidokezo](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Miundo iliyounganishwa](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry kama mtoa huduma wa muundo](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Huduma ya Wakala ya Foundry](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: ujuzi wa mawakala](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), unaounganisha na vipimo huria vya Agent Skills
* [Vikomo vilivyowekwa](https://learn.microsoft.com/azure/foundry/how-to/quota) na [upatikanaji wa maeneo](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Aina za deployments](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) na [utozaji wa gharama za matumizi ya kipimo uliotengewa](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Dhana za utozaji](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [kadiria gharama](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) na [dhibiti gharama](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Ratiba ya kustaafu kwa miundo](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Sakinisha Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Hatua Zinazofuata

* Soma [`02_model_connections.md`](02_model_connections.md) ikiwa uliiruka.
* Angalia jinsi muundo kwenye kompyuta yako mwenyewe unavyolinganishwa, ukitumia [Foundry Local](../X2-FoundryLocal/README.md).
* Soma kozi hii: [Somo la Maadili ya AI](../../7-Ethics/README.md), na udumishe tabia kutoka kwenye zoezi la Tathmini: ripoti denomineta, kagua kosa moja mwenyewe, na usiwahi kubuni alama.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->