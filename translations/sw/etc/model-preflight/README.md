# Ukaguzi wa awali wa modeli

Ukaguzi mdogo miwili inayomsaidia mchangiaji kuonyesha, kwa ushahidi wenye tarehe, kwamba
modeli inaweza kutumika katika somo. Tekeleza mmoja kabla ya sampuli inayotegemea modeli
kuunganishwa au kuchapishwa, na uhifadhi matokeo yake pamoja na ombi la kuvuta mabadiliko.

| Zana | Swali linalojibiwa | Faili |
|---|---|---|
| Ukaguzi wa awali wa mzunguko wa maisha | Je, modeli hii ya wingu, katika toleo hili kamili, eneo hili na aina hii ya utekelezaji, bado itatolewa miezi sita ya kalenda baada ya tarehe ya ukaguzi? | `lifecycle_preflight.py` |
| Ukaguzi wa awali wa Foundry Local | Je, jina hili mbadala la Foundry Local linaweza kutumiwa katika somo kwenye mashine yenye SDK iliyobandikwa? | `foundry_local_preflight.py` |

Zana zote mbili hutumia maktaba ya kawaida ya Python pekee. Kila moja ni seti ya
vitendaji vya kawaida vinavyopokea tarehe ya marejeleo na data, kisha kurudisha uamuzi pamoja na
sababu, na kiolesura chepesi cha mstari wa amri. Ukaguzi wa awali wa mzunguko wa maisha husoma faili mbili za JSON
unazoipatia na haufanyi maombi ya mtandao. Ukaguzi wa awali wa Foundry Local husoma
faili za katalogi zilizohifadhiwa; ni `--live` jaribio la hiari pekee linalotumia SDK iliyosakinishwa.
Hakuna kati ya zana hizi inayopakua modeli au kuwasha huduma ya Foundry Local.

| Msimbo wa kutoka | Uamuzi | Maana |
|---|---|---|
| 0 | IMEKUBALIWA | Kila kipengee kimefaulu kila kanuni. |
| 1 | IMEKATALIWA | Angalau kanuni moja imekataa kipengee. |
| 2 | HAITEKELEZWI | Hakuna kilichothibitishwa: hakukuwa na data, zana au kuingia katika akaunti. Huu si ushindwi wala idhini. Mstari wa amri ambao hauwezi kuchanganuliwa pia hutoka kwa msimbo 2. |

Kila zana huchapisha matokeo yake ya JSON kwenye stdout na muhtasari mfupi kwenye stderr. Katika
PowerShell, soma msimbo wa kutoka kutoka `$LASTEXITCODE`. `--output PATH` pia huandika
JSON kwenye faili ya UTF-8.

Matokeo yaliyokubaliwa ni rekodi yenye tarehe, si dhamana. Watoa huduma wanaweza kubadilisha
ratiba, ikijumuisha kustaafisha kwa dharura. Tekeleza ukaguzi wa awali tena
kabla ya kuunganisha na kabla ya kuchapisha, kisha kila mwezi, na mara moja
baada ya taarifa ya mzunguko wa maisha. Kwa makusudi hakuna orodha ya modeli “salama”:
ushahidi ndio uamuzi. Ukaguzi wa awali hauhakiki ruhusa, mgao,
miunganisho au usaidizi wa zana kwa utekelezaji wa wingu.

## Tekeleza majaribio

Kutoka kwenye mzizi wa hazina:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Majaribio hayahitaji mtandao, usajili wa Azure wala Foundry Local. Yanatumia
faili zilizo katika `fixtures/` na viigaji vya majaribio, na hushindwa ikiwa ukaguzi wa awali utafungua
muunganisho wa mtandao. Hufaulu kwenye Python 3.10, 3.11, 3.12, 3.13, 3.14 na 3.15.2
(yanaendeshwa kwenye Windows pekee, tarehe 2026-12-12). Baadhi ya majaribio huandika `scratch-*`
folda za muda mfupi karibu na faili za majaribio na kuzifuta; futa zozote zitakazosalia baada ya
utekelezaji kukatizwa.

## Ukaguzi wa awali wa mzunguko wa maisha

### Unachoamua

Kwa kila sampuli inayosambazwa, ukaguzi wa awali huchukua seti ya modeli, toleo kamili,
eneo, aina ya utekelezaji na sera ya uboreshaji, kisha kuilinganisha na rekodi ya mzunguko
wa maisha. Vitegemezi vilivyofichwa (kama vile mtathmini, modeli ya zana, ufafanuzi wa wakala au
kipanga njia) hufuata kanuni zilezile, na kizuizi kinachoshindwa hukataa sampuli. Jina la
utekelezaji au kigezo cha mazingira si utambulisho wa modeli: andika
kinacholingana nacho.

Tarehe ya mwisho ni tarehe ya marejeleo pamoja na miezi sita ya kalenda, ikipunguzwa
hadi siku ya mwisho ya mwezi: 2026-12-11 huwa 2027-06-11 na 2026-08-31 huwa 2027-02-28. Sampuli
hukubaliwa tu ikiwa tarehe za kuacha kutumia na kustaafisha zote ni
baada ya tarehe ya mwisho. Hatua muhimu iliyo kwenye tarehe ya mwisho hukataliwa. Baada ya
kustaafishwa, maombi ya modeli hurejesha `410 Gone`.

Zana hukataa kwa tahadhari. Kukataliwa kuna aina mbili:

| Aina | Wakati gani | Mchangiaji anaweza kufanya nini |
|---|---|---|
| imetengwa | Ushahidi unaonyesha modeli haifai: hatua ya hakikisho, ya zamani, inayokaribia kuacha kutumika, iliyoachwa kutumika au iliyostaafishwa; hatua muhimu iliyo ndani ya kipindi; au sera ya uboreshaji au utekelezaji unaoweza kuhamia toleo jingine. | Chagua modeli nyingine. |
| haijathibitishwa | Ushahidi haupo, umepitwa na wakati, unakinzana au unahusu eneo, aina ya utekelezaji au toleo lingine; au tarehe ni kikomo cha chini tu ambacho si cha baadaye kuliko tarehe ya mwisho. | Rekebisha ushahidi, au toa zoezi la ndani pekee. |

### Vikomo vya chini na hatua

Rekodi inaweza kuashiria tarehe kuwa kikomo cha chini, yaani “si kabla ya”. Kikomo cha chini
kilicho baada ya tarehe ya mwisho hupita; kilicho kwenye tarehe hiyo au kabla yake hakijathibitishwa kwa sababu
tarehe halisi haijulikani kuwa ya baadaye. Vikomo vya chini vinaruhusiwa tu pale
rekodi inaposema `cloud` ni `public` na `fine_tuned` ni `false`. Kama mchapishaji
anazingatia mzunguko wa maisha usio wa kawaida ni uamuzi wa mkaguzi, si wa
zana.

Usikokotoe kikomo cha chini kutokana na hesabu ya sera pekee. Tarehe iliyochapishwa ya
kustaafishwa kwa `gpt-5.2` toleo `2025-12-11` ni 2027-06-08, siku tatu kabla ya
tarehe ya toleo pamoja na miezi 18 (2027-06-11), kwa hiyo tarehe iliyokokotolewa kutokana na
sera inaweza kuwa ya baadaye kuliko tarehe halisi. Rekodi kikomo cha chini tu pale ambapo
hati inakihakikishia, na taja hati hiyo kwenye ushahidi.

Ni `GenerallyAvailable` (au `GA`) ndizo zinazopita. Models API inaweza pia kuripoti
`Stable`, ambayo ukaguzi wa awali huihesabu kuwa haijathibitishwa: thibitisha hatua kwenye ratiba ya
kustaafishwa na urekodi `GenerallyAvailable` pamoja na ushahidi.

### Ingizo

Faili mbili za JSON. Sampuli za majaribio katika `fixtures/lifecycle/` zinaonyesha kila sehemu.

Orodha ya mali ni kitu chenye orodha ya `samples` orodha (orodha ya kawaida pia inakubalika), ikiwa na
ingizo moja kwa kila sampuli inayosambazwa:

| Sehemu | Maana |
|---|---|
| `sample_path` | Daftari, hati au faili ya somo inayotumia modeli. |
| `publisher` | Si lazima. Mchapishaji wa modeli. |
| `model` | Jina la modeli kama linavyochapishwa na mtoa huduma. |
| `version` | Toleo kamili lililokaguliwa. `latest`, `default`, `auto` na thamani tupu hukataliwa. |
| `location` | Eneo la Azure la utekelezaji. |
| `deployment_type` | SKU ya utekelezaji, kwa mfano `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` pia inakubalika). Sera inayoweza kuhamisha utekelezaji hadi toleo jingine hukataliwa. |
| `resolved_version` | Si lazima. Toleo ambalo utekelezaji unatoa sasa. Thamani tofauti na `version` hukatalia mbali kama jina mbadala lililohamishwa. |
| `dependencies` | Si lazima. Vitegemezi vilivyofichwa, kila kimoja kikiwa na `role` na sehemu zilezile za seti, kwa mfano modeli ya mtathmini. |

Data ya mzunguko wa maisha ni kitu chenye orodha ya `records` orodha (orodha ya kawaida pia inakubalika)
na `authenticated`:

| Sehemu | Maana |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Seti ambayo rekodi inaielezea. Rekodi ya eneo au aina ya utekelezaji mwingine si ushahidi wa seti hii. |
| `cloud`, `fine_tuned` | Vyote viwili vinahitajika ili kuruhusu kikomo cha chini: `public` na `false`. |
| `stage` | `GenerallyAvailable` au `GA` hupita. `Preview` na `Legacy` hutengwa, kama vile `Deprecating`, `Deprecated` na `Retired`. |
| `deprecation_date`, `retirement_date` | Tarehe kama vile `2027-06-08` au tarehe na saa. Thamani inayokosekana au batili haijathibitishwa. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` wakati tarehe ni kikomo cha chini pekee. |
| `deprecation_evidence`, `retirement_evidence` | Maandishi yanayoeleza chanzo cha kila tarehe. Yanahitajika. |
| `sources` | Angalau chanzo kimoja: kiungo cha nyaraka au amri iliyotekelezwa. |
| `checked_utc` | Tarehe ya UTC ambayo data ilisomwa. Ukaguzi uliozidi mwezi mmoja wa kalenda kabla ya tarehe ya marejeleo umepitwa na wakati. |
| `authenticated` | Imejielezwa na mtumiaji: ukaguzi wa awali hauwezi kukithibitisha. `false` humaanisha data ilitolewa bila kuingia katika akaunti; si ushahidi na utekelezaji HAUTEKELEZWI. |

### Tekeleza

Pitisha `--reference-date` ili matokeo yawe yaleyale kila siku; acha nje
ili kutumia tarehe ya leo ya UTC.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

Orodha ya mali ya majaribio ya urejeshaji ina `gpt-5.2` toleo `2025-12-11`, `gpt-4o-mini`
toleo `2024-07-18` na modeli ya Mistral ambayo tarehe yake ya kuacha kutumika imo tu kwenye tanbihi ya
ratiba. Zote tatu hukataliwa katika tarehe hiyo:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

Data iliyotolewa bila kuingia katika akaunti si ushahidi. Utekelezaji HAUTEKELEZWI
na haufanyi maombi ya mtandao:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Ili kukagua sampuli zako mwenyewe, elekeza amri hiyo hiyo kwenye faili zako:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Orodha tupu ya mali, faili iliyokosekana au isiyosomeka, na faili ya mzunguko wa maisha isiyo na
rekodi pia HAZITEKELEZWI, kwa sababu hakuna kilichokaguliwa.

### Soma matokeo

Kila sampuli hupata rekodi moja ya ukaguzi katika orodha ya JSON `review_records` orodha. Bandika
rekodi hiyo kwenye ombi la kuvuta mabadiliko.

| Sehemu ya rekodi ya ukaguzi | Ufunguo wa JSON |
|---|---|
| Njia ya sampuli | `sample_path` |
| Modeli na toleo | `model`, `version` na `resolved_version` |
| Eneo | `location` na `deployment_type` |
| Hatua | `stage` |
| Ushahidi wa hatua zote mbili muhimu | `deprecation.evidence` na `retirement.evidence`, kila moja ikiwa na `date` na `basis` (`exact` au `lower_bound`) |
| Vyanzo | `sources` |
| Tarehe ya ukaguzi ya UTC | `checked_utc` |
| Mkaguzi | `reviewer` |
| Tarehe ya mwisho | `cutoff` |
| Uamuzi | `decision`, `rejection_kind` na `reasons` |
| Ukaguzi unaofuata | `next_review`: mwezi mmoja baada ya tarehe ya marejeleo, au mapema zaidi ikiwa hatua muhimu inakaribia kuingia ndani ya kipindi. Sampuli iliyokubaliwa pekee ndiyo huwa na tarehe hii. |

Ufunguo wa kiwango cha juu `network_calls` daima ni `0`. Ni thamani isiyobadilika, si
kipimo: majaribio ya ulinzi hukagua kuwa hakuna zana inayosafirisha moduli ya mitandao
na kwamba utekelezaji haufungui soketi.

### Kusanya data kwa kusoma pekee

Tumia vyanzo vya kusoma pekee na uviteue katika `sources`:

- Ratiba ya kustaafishwa kwa modeli na sera ya kustaafishwa kwenye Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  na
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Orodha ya modeli za eneo (Models - List, API 2024-10-01), ambayo huripoti
  `lifecycleStatus` na `deprecation.inference`, tarehe ya kustaafishwa:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Hoja ya Azure CLI `az cognitiveservices model list --location <region>`
  husoma metadata ya modeli za eneo. Muundo wa matokeo yake haukuthibitishwa kwa
  zana hii, kwa hiyo nakili thamani mwenyewe kwenye JSON na uandike amri hiyo kama
  chanzo.

Kulingana na marejeo ya ruhusa ya Learn, kuorodhesha modeli kunahitaji
`Microsoft.CognitiveServices/locations/models/read` na kuorodhesha utekelezaji
kunahitaji `Microsoft.CognitiveServices/accounts/deployments/read`. Jukumu la ndani la
Reader lina `*/read` kwenye kiwango cha control plane, kwa hiyo linatosha kwa yote mawili. Haya yanatokana
na nyaraka; hayakujaribiwa dhidi ya usajili.

Usiweke kamwe funguo, tokeni, vitambulisho vya mpangaji au usajili, wala ncha za huduma kwenye faili hizi.
Majaribio huchanganua faili zilizo katika folda hii kutafuta GUID, njia za rasilimali za Azure na
majina ya seva za ncha za huduma, tokeni za bearer, mifuatano inayofanana na funguo na njia za wasifu wa mtumiaji,
lakini hayawezi kuchanganua faili zako mwenyewe.

### Thibitisha utekelezaji wa pamoja (wakufunzi)

Utekelezaji wa pamoja ni ule ambao darasa hufikia kupitia muunganisho wa mradi au
lango. Hatua hizi husoma metadata pekee:

1. Soma jina la modeli, toleo na mchapishaji wa deployment (`properties.model`),
   SKU yake (`sku.name`) na chaguo lake la uboreshaji (`properties.versionUpgradeOption`).
   Rejeleo la Deployments - List (API 2024-10-01) linazieleza:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Amri ya Azure CLI ya kuorodhesha deployments haikuthibitishwa hapa.
2. Andika ingizo moja la hesabu. `deployment_type` ndilo jina la SKU. Weka
   toleo ulilokagua katika `version` na toleo ambalo deployment inatoa sasa
   katika `resolved_version`; kutolingana hukataliwa. Sera ya uboreshaji lazima iwe
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` na
   `OnceCurrentVersionExpired` inaweza kuhamisha deployment hadi toleo jingine, na
   deployment isiyo na toleo lililotajwa wazi hupata toleo-msingi linaloweza kubadilika.
3. Orodhesha vitegemezi vilivyofichwa (watahini, modeli za zana, ufafanuzi wa mawakala,
   ruta) kama `dependencies`.
4. Muunganisho wa mradi au gateway inapokuwa mbele ya modeli, kagua
   pande zote mbili na toleo halisi la backend. Muunganisho unaofanya kazi si
   idhini ya modeli.
5. Endesha ukaguzi wa awali tena baada ya mabadiliko yoyote ya toleo, eneo au SKU, baada ya
   taarifa ya mtoa huduma, na kila mwezi.

## Ukaguzi wa awali wa Foundry Local

### Unachokagua

Ukaguzi huendeshwa kwa mpangilio huu. Python na SDK hutoka kwenye mazingira,
ukaguzi wa katalogi hutoka kwenye faili mbili za katalogi zilizohifadhiwa, na uchunguzi hutoka kwenye jaribio la moja kwa moja:

1. Python ni toleo la 3.11 hadi 3.14, ambalo ndilo wigo wa SDK iliyofungwa kwa toleo maalumu.
2. Iliyosakinishwa `foundry-local-sdk` ni toleo lilelile kabisa lililofungwa.
3. Jina mbadala lipo kwenye katalogi. Hakuna modeli nyingine inayowekwa badala yake.
4. Jina mbadala na lahaja yake ya CPU hutoka kwenye `Public` chanzo chenye leseni ya
   `apache-2.0` au `MIT` leseni, na lahaja ya CPU inaorodhesha ukubwa wa upakuaji. Ukubwa huo
   huripotiwa ili mwanafunzi aweze kuuona kabla ya upakuaji wowote.
5. Somo la wakala linahitaji alama ya matumizi ya zana kwenye katalogi iwe kweli. Alama ya uongo
   na alama ambayo katalogi hairipoti zote hazistahiki.
6. Uchunguzi unapita. Modeli hukubaliwa kutokana na inachofanya, si alama: modeli
   inaweza kuripoti alama kuwa kweli na bado ikashindwa katika mzunguko wa zana. Somo la mazungumzo
   linahitaji jibu fupi, na somo la wakala linahitaji mzunguko wa zana.

Bila `--live` hakuna uchunguzi, kwa hivyo matokeo bora ni NOT EXECUTED
(`probe_not_run`, au `sdk_not_installed` SDK inapokosekana). Uchunguzi unaofaulu pekee ndio
hukubaliwa kuwa ACCEPTED. Kukataliwa daima kunashinda sababu ya NOT EXECUTED, na sababu zote mbili
huorodheshwa.

Jina mbadala lisilopatikana hukataliwa hapa. Katika somo, tatua jina mbadala kwenye msimbo wakati wa
utekelezaji na uruke kwa ujumbe ulio wazi; usiwahi kuweka modeli nyingine badala yake.

### Hifadhi katalogi

Zana husoma katalogi kutoka kwenye faili mbili zilizohifadhiwa kutoka CLI ya Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Uendeshaji wa kwanza wa CLI hiyo huanzisha huduma ya Foundry Local na unaweza kupakua
watoa huduma za utekelezaji. Ukaguzi wa awali hauendeshi CLI. Windows PowerShell 5.1
huandika UTF-16 unapoelekeza matokeo kwa kutumia `>`; zana husoma UTF-8 pekee na huripoti
`catalog_unreadable` badala ya kubahatisha.

### Iendeshe

Somo la wakala kwenye jina mbadala ambalo alama yake ya katalogi ni uongo:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

Tarehe ya ukaguzi ni tarehe ya leo kwa UTC. Mashine hii haina Foundry Local, kwa hivyo
kukataa kumeorodheshwa pamoja na sababu ya NOT EXECUTED. Jina mbadala linalopita
ukaguzi wote wa katalogi kwenye mashine isiyo na Foundry Local huwa NOT EXECUTED, jambo ambalo
si kushindwa kamwe wala si upakuaji:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python na SDK

| Python | SDK iliyosakinishwa | Matokeo |
|---|---|---|
| 3.11 hadi 3.14 | `foundry-local-sdk` 2.4.1 | Endelea na ukaguzi wa katalogi. |
| 3.11 hadi 3.14 | Toleo jingine lolote | REJECTED, `sdk_outside_pin`. |
| 3.11 hadi 3.14 | Hakuna | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 au baadaye, au chini ya 3.11 | Chochote | REJECTED, `python_version_unsupported`. |

Funga toleo la SDK kwenye mahitaji ya somo kama hivi:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Wheel za 2.4.1 na 2.5.0 hutangaza `Requires-Python: <3.15,>=3.11`. Bila
alama hiyo, pip kwenye Python 3.15 hutatua kimyakimya hadi mfululizo wa zamani wa 1.2.x (1.2.4 ilionekana
badala yake) bila kushindwa. Ikiwepo, pip hushindwa kwa uwazi. Usiwahi kuendesha
`pip install foundry-local`: jina hilo ni kijenzi cha nafasi cha mhusika mwingine kisichohusiana.
Sakinisha kutoka kwenye chanzo cha vifurushi kilichoidhinishwa na shirika lako. Ukaguzi wa awali una masharti
makali zaidi kuliko ya pip `==`: toleo la awali, toleo la baada ya kutolewa au toleo la ndani kama vile
`2.4.1+cpu` ni `sdk_outside_pin`.

Majaribio mafupi yaliyorekodiwa wakati toleo lilipofungwa yalionyesha mtiririko rasmi wa zana ya hali ya hewa
ukijibu kwa usahihi kwa kutumia `qwen2.5-0.5b` kwenye SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
na 2.4.1, huku SDK 2.5.0 ikiikataa. Endesha uchunguzi wa moja kwa moja kabla ya kubadilisha
toleo lililofungwa.

### Uchunguzi wa moja kwa moja

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Kwa `--live` na bila faili za katalogi, orodha za majina mbadala na lahaja hutoka kwenye
SDK iliyosakinishwa. Faili zote mbili za katalogi zikiwepo, faili hizo hutoa katalogi na SDK
hutumika kwa uchunguzi pekee. `--cache-dir` huelekeza SDK kwenye akiba ya modeli.

- Lahaja lazima iwe tayari kwenye akiba ya ndani. Lahaja isiyohifadhiwa kwenye akiba
  hurukwa (NOT EXECUTED, `probe_skipped`) na haipakuliwi kamwe.
- Somo la mazungumzo hufaulu kwa jibu lenye maneno 1 hadi 40.
- Somo la wakala hufaulu kwa mzunguko wa zana wa kusoma pekee,
  `lookup_course_topic`: modeli lazima iite zana, itumie jina sahihi na
  hoja halali, utafutaji lazima upate mada, na jibu la mwisho lazima
  litumie matokeo.
- Maandishi ya hitilafu ya uchunguzi hukatwa hadi herufi 500. Yanaweza kuwa na njia za ndani, kwa hivyo
  yasome kabla ya kuyashiriki.
- Ukaguzi wa awali hauiti kamwe vitendaji vya SDK vinavyopakua modeli au
  watoa huduma za utekelezaji, kusajili modeli au kuanzisha huduma ya wavuti. Jaribio hushindwa iwapo
  mojawapo ya majina hayo inaonekana kwenye msimbo.
- Njia ya moja kwa moja haijajaribiwa kwa SDK halisi. Tazama mwisho wa faili hii.

### Mzunguko wa maisha wa modeli za ndani

Hakuna sera ya mzunguko wa maisha au ya kuondoa Foundry Local iliyopatikana. Rekodi “hakuna taarifa
iliyopatikana” pamoja na tarehe na vyanzo ulivyokagua kwenye ombi la kuvuta, kisha
kagua tena kabla ya kuchapisha na kila mwezi. Ukaguzi wa awali hauwezi kufanya hili
kwa niaba yako. Unaweza tu kutambua kuwa jina mbadala limeondolewa kwenye katalogi (`alias_missing`).

Jina mbadala la `phi-3` huongeza onyo `older_family`: pendelea familia mpya zaidi katika
mifano. Hili ni pendekezo la kutumia toleo jipya, si taarifa ya kuondoa, na onyo
halibadilishi uamuzi kamwe.

## Kanuni na majaribio yake

Kila kanuni, sababu ya NOT EXECUTED na onyo lina jaribio linaloitwa `test_` pamoja na
msimbo wake. Jaribio la ukaguzi katika `tests/test_guards.py` hushindwa iwapo majedwali haya na
msimbo havilingani.

### Kanuni za mzunguko wa maisha

| Kanuni | Aina | Maana yake | Jaribio |
|---|---|---|---|
| `inventory_incomplete` | haijathibitishwa | Njia ya mfano, modeli, eneo au aina ya deployment haipo. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | haijathibitishwa | Toleo ni tupu, latest, default au auto, si toleo halisi lililokaguliwa. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | imeondolewa | Deployment inatumia toleo tofauti na lile lililokaguliwa. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | imeondolewa | Sera ya uboreshaji inaweza kuhamisha deployment hadi toleo jingine. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | haijathibitishwa | Hakuna sera ya uboreshaji iliyorekodiwa. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | haijathibitishwa | Hakuna rekodi ya mzunguko wa maisha ya modeli na toleo hilo. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | haijathibitishwa | Rekodi zinahusu eneo jingine, kwa hivyo hakuna ushahidi wa eneo hili. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | haijathibitishwa | Rekodi zinahusu aina nyingine ya deployment, kwa hivyo hakuna ushahidi wa aina hii. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | haijathibitishwa | Rekodi mbili za tuple ileile hazikubaliani kuhusu hatua au tarehe. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | imeondolewa | Hatua ni ya onyesho la awali. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | imeondolewa | Hatua ni ya zamani. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | imeondolewa | Hatua iko kwenye mchakato wa kuacha kutumika, imeacha kutumika au imestaafishwa. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | haijathibitishwa | Hatua haipatikani kwa ujumla na si mojawapo ya hatua zinazojulikana na ukaguzi wa awali (kwa mfano Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | haijathibitishwa | Tarehe ya kuacha kutumika haipo au si tarehe halali. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | haijathibitishwa | Tarehe ya kustaafishwa haipo au si tarehe halali. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | imeondolewa | Tarehe ya kuacha kutumika iko kwenye au kabla ya tarehe ya mwisho (haijathibitishwa iwapo tarehe ni kikomo cha chini). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | imeondolewa | Kustaafishwa kunafanyika kwenye au kabla ya tarehe ya mwisho (haijathibitishwa iwapo tarehe ni kikomo cha chini). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | haijathibitishwa | Kikomo cha chini ni halali tu kwa wingu la umma na modeli ambayo haijafanyiwa urekebishaji maalumu. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | haijathibitishwa | Hatua muhimu haina maandishi ya ushahidi yanayoeleza tarehe yake ilitoka wapi. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | haijathibitishwa | Rekodi haina chanzo kilichoorodheshwa. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | haijathibitishwa | Tarehe ya ukaguzi ya UTC haipo, si tarehe halali au ni ya baadaye kuliko tarehe ya marejeo. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | haijathibitishwa | Ukaguzi ni wa zamani kwa zaidi ya mwezi mmoja wa kalenda ikilinganishwa na tarehe ya marejeo. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | imeondolewa, au haijathibitishwa iwapo utegemezi ni | Utegemezi uliofichwa (mtahini, modeli ya zana, ufafanuzi wa wakala, ruta) umeshindwa katika kanuni zilezile. | `LifecycleRuleTests.test_ineligible_dependency` |

### Mzunguko wa maisha: NOT EXECUTED

| Sababu | Aina | Maana yake | Jaribio |
|---|---|---|---|
| `no_inventory` | haijatekelezwa | Hesabu haijaorodhesha mfano wowote uliosafirishwa, kwa hivyo hakuna kilichokaguliwa. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | haijatekelezwa | Hakuna rekodi za mzunguko wa maisha, kwa hivyo hakuna kinachoweza kuthibitishwa. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | haijatekelezwa | Data ya mzunguko wa maisha ilisafirishwa bila kuingia katika akaunti; si ushahidi. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | haijatekelezwa | Faili ya data haipo, si JSON ya UTF-8 au ina muundo usio sahihi. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Kanuni za Foundry Local

| Kanuni | Aina | Maana yake | Jaribio |
|---|---|---|---|
| `python_version_unsupported` | imekataliwa | Python iko nje ya 3.11 hadi 3.14, wigo wa SDK iliyofungwa kwa toleo maalumu. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | imekataliwa | foundry-local-sdk iliyosakinishwa si toleo lilelile kabisa lililofungwa. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | imekataliwa | Jina mbadala halipo kwenye katalogi. Hakuna modeli nyingine inayowekwa badala yake. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | imekataliwa | Rekodi ya jina mbadala au lahaja yake ya CPU haitoki kwenye chanzo cha Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | imekataliwa | Leseni haipo au si apache-2.0 au MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | imekataliwa | Jina mbadala halina lahaja ya CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | imekataliwa | Lahaja ya CPU haijaorodhesha ukubwa wa upakuaji. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | imekataliwa | Somo la wakala linahitaji kuita zana, na alama ya katalogi ni false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | imekataliwa | Somo la wakala linahitaji kuita zana, lakini katalogi haina alama. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | imekataliwa | Jaribio la uchunguzi lilitekelezwa na modeli haikufaulu, bila kujali alama inasemaje. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: HAIJATEKELEZWA

| Sababu | Aina | Maana yake | Jaribio |
|---|---|---|---|
| `sdk_not_installed` | haijatekelezwa | foundry-local-sdk haijasakinishwa, kwa hiyo hakuna Foundry Local hapa. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | haijatekelezwa | Hakuna data ya katalogi iliyotolewa. Pitisha faili zote mbili za katalogi au tumia --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | haijatekelezwa | Faili ya katalogi haipo, si JSON ya UTF-8 au ina muundo usio sahihi. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | haijatekelezwa | Hakuna jaribio la moja kwa moja lililoombwa. Pitisha --live huku lahaja ikiwa imehifadhiwa kwenye kache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | haijatekelezwa | Lahaja haipo kwenye kache ya modeli ya ndani; ukaguzi huu wa awali haupakui chochote. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | haijatekelezwa | Mazingira ya utekelezaji ya moja kwa moja hayakuweza kufunguliwa. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: maonyo

| Onyo | Aina | Maana yake | Jaribio |
|---|---|---|---|
| `older_family` | onyo | Familia ya phi-3 ni ya zamani; sampuli mpya zinapaswa kupendelea familia mpya zaidi. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | onyo | Jaribio la uchunguzi lilikamilika lakini kufunga SDK kulishindikana. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Matukio mengine na majaribio yake

| Tukio | Jaribio |
|---|---|
| Tuple inayostahiki na yenye ushahidi, ambamo hatua zote mbili muhimu ziko baadaye, inakubaliwa | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Hatua muhimu iliyo kwenye tarehe ya mwisho inakataliwa | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Kikomo cha chini kilicho siku moja baada ya tarehe ya mwisho kinakubaliwa | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Sampuli inakataliwa ikiwa mojawapo ya hatua muhimu iko ndani ya kipindi hicho | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Tarehe ya mwisho inaishia mwisho wa mwezi | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` toleo la 2025-12-11 linaondolewa tarehe 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` toleo la 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Kuachishwa kwa matumizi kunakoonyeshwa kwenye tanbihi pekee | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Kila kigezo cha kukataa huwasha kanuni yake | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Sampuli inakataliwa ikiwa mfumo wa upimaji tayari umeachishwa matumizi | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Uhamishaji usio na uthibitishaji HAUJATEKELEZWA | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Kila matokeo ya mzunguko wa maisha huripoti miito sifuri ya mtandao | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Somo la mazungumzo hukubaliwa tu baada ya jaribio la uchunguzi kufaulu | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Somo la wakala hukubaliwa tu baada ya mzunguko wa mawasiliano wa zana kufaulu | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Mashine isiyo na Foundry Local HAIJATEKELEZWA na hakuna chochote kinachofunguliwa | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Utekelezaji wa moja kwa moja huiacha lahaja isiyo kwenye kache bila kuigusa | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Vigezo vya majaribio

Vigezo vyote vya majaribio ni JSON za nje ya mtandao zenye `description`. Hakuna kimoja kilicho na mpangaji,
usajili, jina la uwekaji, ufunguo au sehemu ya mwisho.

| Kigezo cha majaribio | Yaliyomo |
|---|---|
| `lifecycle/records.json` | Rekodi za mzunguko wa maisha. Rekodi za `gpt-5.2`, `gpt-4o-mini` na `mistral-document-ai-2512` zina thamani zilizosomwa kutoka kwenye orodha ya modeli za eneo na ratiba ya kuondolewa tarehe 2026-12-11 (ya `gpt-5.2` kuachishwa kwa matumizi ni kikomo cha chini). Kila `example-*` rekodi ni SYNTHETIC. |
| `lifecycle/records_unauthenticated.json` | Jaribio la kuhamisha lililofanywa bila kuingia kwenye akaunti. |
| `lifecycle/inventory_eligible.json` | Sampuli za SYNTHETIC zinazokubaliwa tarehe 2026-12-11. |
| `lifecycle/inventory_regression.json` | Sampuli tatu za urejeshaji wa hitilafu, zote zinakataliwa tarehe 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Sampuli za SYNTHETIC ambazo kila moja huwasha kanuni moja. |
| `lifecycle/inventory_empty.json` | Hakuna sampuli: HAIJATEKELEZWA. |
| `foundry_local/aliases.json` | Muundo wa `foundry model list -o json`: rekodi tisa zilizonakiliwa kutoka kwenye uhamishaji halisi na tatu za SYNTHETIC `example-*` kwa kanuni za chanzo, leseni na ukubwa. |
| `foundry_local/variants.json` | Muundo wa `foundry model list --variants -o json`, zikiwa na mgawanyo huohuo wa halisi na SYNTHETIC. |
| `foundry_local/environments.json` | Michanganyiko ya Python na SDK iliyotajwa, ikijumuisha Python 3.15 na SDK za 2.5.0 na 1.2.4. Haya ni maelezo, si wakalimani halisi. |
| `foundry_local/probe_results.json` | Matokeo ya uchunguzi yaliyotumika kama matokeo ya majaribio ya kuiga. Matokeo mawili ya kushindwa yamerekodiwa kutoka SDK 2.5.0; miundo ya kufaulu na kutokuwa kwenye kache imeundwa. |

Njia zilizo kwenye orodha ni za mfano, si faili zilizomo kwenye hifadhi hii ya msimbo.
Tarehe katika rekodi halisi zilisomwa tarehe 2026-12-11 na zitapitwa na wakati: zisasisha
kutoka kwenye vyanzo kabla ya kuzitegemea kwa uamuzi mpya.

## Yasiyothibitishwa

- Jaribio la uchunguzi la moja kwa moja la Foundry Local halijatekelezwa kwa kutumia SDK halisi. Majaribio
  hulijaribu tu kwa kutumia SDK bandia (`tests/_fake_sdk.py`).
- Haijathibitishwa ikiwa kuanzisha SDK au kuorodhesha katalogi yake kunafanya
  maombi ya mtandao. Ichukulie `--live` kuwa huenda kinatumia mtandao.
- Jinsi katalogi ya SDK inavyolingana na chanzo cha `Public` haijathibitishwa. Katika utekelezaji mmoja
  uliorekodiwa, SDK iliorodhesha lakabu 52 ilhali CLI iliorodhesha 53, bila
  `deepseek-r1-1.5b`. Katalogi ya moja kwa moja huripoti lakabu hiyo kama `alias_missing` na
  uhamishaji wa CLI kama `no_cpu_variant`. Vyote vinakataa.
- Miundo ya matokeo ya `az cognitiveservices model list` na ya amri inayoorodhesha uwekaji
  haijathibitishwa.
- Matokeo ya kushindwa yaliyorekodiwa yanatumia SDK 2.5.0, si 2.4.1 iliyofungwa. Jaribio la
  `lookup_course_topic` uchunguzi halijatekelezwa kwenye 2.4.1.
- Inadhaniwa kuwa kuna lahaja moja ya CPU kwa kila lakabu: ile iliyoorodheshwa kwanza.
- Tarehe na saa isiyo na tofauti ya saa husomwa kuwa UTC.
- Majaribio ya ulinzi ni viashiria vya tahadhari, si uthibitisho. Huchunguza uingizaji na majina na
  hayawezi kuonyesha kuwa hakuna njia ya msimbo inayofikia mtandao.
- Majaribio yalitekelezwa kwenye Windows pekee, kwa Python 3.10 hadi 3.15.2. Kesi ya Python 3.15
  ya ukaguzi wa awali wa Foundry Local hukaguliwa kwa mazingira yaliyofafanuliwa,
  si kwa SDK kwenye mkalimani halisi wa 3.15, kwa sababu SDK iliyofungwa hai
  auni 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->