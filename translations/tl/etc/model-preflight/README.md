# Mga paunang pagsusuri ng modelo

Dalawang simpleng pagsusuri na tumutulong sa isang kontribyutor na magpakita, gamit ang may petsang ebidensiya, na
maaaring gamitin ang isang modelo sa isang aralin. Patakbuhin ang isa bago pagsamahin o ilathala ang isang halimbawang
nakadepende sa modelo, at panatilihin ang output nito kasama ng pull request.

| Tool | Tanong na sinasagot nito | File |
|---|---|---|
| Paunang pagsusuri sa lifecycle | Inihahain pa ba ang cloud model na ito, sa eksaktong bersyon, rehiyon at uri ng deployment na ito, anim na buwang kalendaryo matapos ang petsa ng pagsusuri? | `lifecycle_preflight.py` |
| Paunang pagsusuri ng Foundry Local | Maaari bang gamitin ang alias na ito ng Foundry Local sa isang aralin sa makinang may naka-pin na SDK? | `foundry_local_preflight.py` |

Ang dalawang tool ay gumagamit lamang ng standard library ng Python. Bawat isa ay binubuo ng mga payak na
function na tumatanggap ng petsa ng sanggunian at datos, at nagbabalik ng pasya kasama ang mga
dahilan, dagdag ang manipis na command line. Binabasa ng paunang pagsusuri sa lifecycle ang dalawang JSON file
na ibinigay mo at hindi ito gumagawa ng network call. Binabasa ng paunang pagsusuri ng Foundry Local ang
mga naka-save na file ng catalog; tanging ang opsyonal na `--live` probe lang ang gumagamit ng naka-install na SDK.
Wala sa alinmang tool ang nagda-download ng modelo o nagsisimula ng serbisyo ng Foundry Local.

| Exit code | Pasya | Kahulugan |
|---|---|---|
| 0 | TINANGGAP | Naipasa ng bawat item ang lahat ng tuntunin. |
| 1 | TINANGGIHAN | May kahit isang tuntuning tumanggi sa isang item. |
| 2 | HINDI NAISAGAWA | Walang napatunayan: walang datos, walang tool o walang pag-sign in. Hindi ito kabiguan o pag-apruba. Ang command line na hindi ma-parse ay nagtatapos din sa 2. |

Ini-print ng bawat tool ang resulta nitong JSON sa stdout at maikling buod sa stderr. Sa
PowerShell, basahin ang exit code mula sa `$LASTEXITCODE`. `--output PATH` isinusulat din ang
JSON sa UTF-8 na file.

Ang tinanggap na resulta ay talaan na may petsa, hindi garantiya. Maaaring baguhin ng mga provider ang
iskedyul, pati na sa pamamagitan ng agarang pagretiro. Patakbuhin muli ang paunang pagsusuri
bago pagsamahin at bago ilathala, buwan-buwan pagkatapos niyon, at kaagad
matapos ang isang abiso sa lifecycle. Sadyang walang listahan ng mga modelong “ligtas”: ang
ebidensiya ang siyang pasya. Hindi sinusuri ng mga paunang pagsusuri ang mga pahintulot, quota,
koneksiyon o suporta ng mga tool ng isang cloud deployment.

## Patakbuhin ang mga pagsubok

Mula sa ugat ng repository:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Hindi kailangan ng network, Azure subscription o Foundry Local ang mga pagsubok. Ginagamit ng mga ito ang
mga file sa `fixtures/` at mga test double, at mabibigo ang mga ito kung magbubukas ng
koneksiyon sa network ang paunang pagsusuri. Naipapasa ang mga ito sa Python 3.10, 3.11, 3.12, 3.13, 3.14 at 3.15.2
(tumakbo lamang sa Windows, noong 2026-12-12). May ilang pagsubok na sumusulat ng pansamantalang `scratch-*`
folder sa tabi ng mga test file at nag-aalis sa mga ito; burahin ang anumang matira matapos ang
naantalang pagtakbo.

## Paunang pagsusuri sa lifecycle

### Ano ang pinagpapasiyahan nito

Para sa bawat inilalabas na halimbawa, kinukuha ng paunang pagsusuri ang tuple ng modelo, eksaktong bersyon,
lokasyon, uri ng deployment at patakaran sa pag-upgrade, at sinusuri ito laban sa isang talaan ng lifecycle.
Pareho ang mga tuntunin sa mga nakatagong dependency (—gaya ng grader, tool model, depinisyon ng agent o
router—) at ang dependency na bumagsak ay nagiging dahilan para tanggihan ang halimbawa. Hindi identidad ng modelo ang
pangalan ng deployment o isang environment variable: itala kung ano ang pinagpapasyahan nito.
at kung saan ito tumutukoy.

Ang cutoff ay ang petsa ng sanggunian dagdag ang anim na buwang kalendaryo, na nililimitahan sa huling araw
ng buwan: ang 2026-12-11 ay nagbibigay ng 2027-06-11 at ang 2026-08-31 ay nagbibigay ng 2027-02-28. Tinatanggap lamang ang
isang halimbawa kapag kapwa mas huli sa cutoff ang petsa ng paghinto sa paggamit at ang
petsa ng pagreretiro. Tinatanggihan ito kapag tumapat sa cutoff ang isang milestone. Matapos ang
pagretiro, nagbabalik ng `410 Gone`.

Nabibigo ang tool sa paraang ligtas kapag may pagdududa. May dalawang uri ang pagtanggi:

| Uri | Kailan | Ano ang maaaring gawin ng kontribyutor |
|---|---|---|
| hindi pinahihintulutan | Ipinapakita ng ebidensiya na hindi angkop ang modelo: nasa preview, legacy, papahinto na, itinigil na o nagretiro na ang yugto nito, may milestone sa loob ng palugit, o maaaring mapunta sa ibang bersyon ang deployment o patakaran sa pag-upgrade. | Pumili ng ibang modelo. |
| hindi napatunayan | Wala, luma, magkasalungat o tungkol sa ibang rehiyon, uri ng deployment o bersyon ang ebidensiya, o lower bound lamang ang petsa at hindi ito mas huli sa cutoff. | Ayusin ang ebidensiya, o lokal na pagsasanay lamang ang ialok. |

### Mga lower bound at yugto

Maaaring markahan sa isang talaan ang petsa bilang lower bound, na nangangahulugang “hindi mas maaga kaysa.” Ang lower
bound na mas huli sa cutoff ay pumapasa; ang petsang katapat o mas maaga rito ay hindi napatunayan dahil
hindi alam kung mas huli nga ang aktuwal na petsa. Pinapayagan lamang ang mga lower bound kapag sinasabi sa
talaan na `cloud` ay `public` at `fine_tuned` ay `false`. Kung sumusunod ang isang
publisher sa isang pambihirang lifecycle ay pasya ng tagasuri, hindi ng
tool.

Huwag kumuha ng lower bound sa pamamagitan lamang ng pagkukuwenta mula sa patakaran. Ang inilathalang
petsa ng pagreretiro ng `gpt-5.2` bersyon `2025-12-11` ay 2027-06-08, tatlong araw bago ang
petsa ng bersyon dagdag ang 18 buwan (2027-06-11), kaya maaaring mas huli ang petsang kinalkula mula sa
patakaran kaysa sa aktuwal na petsa. Magtala lamang ng lower bound kung ginagarantiya ito ng isang
dokumento, at pangalanan ang dokumentong iyon sa ebidensiya.

Ang `GenerallyAvailable` (o `GA`) lamang ang pumapasa. Maaari ring iulat ng Models API ang
`Stable`, na itinuturing na hindi napatunayan ng paunang pagsusuri: kumpirmahin ang yugto sa iskedyul ng
pagretiro at itala ang `GenerallyAvailable` kasama ng ebidensiya.

### Mga input

Dalawang JSON file. Ipinakikita ng mga fixture sa `fixtures/lifecycle/` ang bawat field.

Isang object ang inventory na may `samples` listahan (maaari ring gumamit ng payak na listahan), na may tig-isang
entry para sa bawat inilalabas na halimbawa:

| Field | Kahulugan |
|---|---|
| `sample_path` | Ang notebook, script o file ng aralin na gumagamit ng modelo. |
| `publisher` | Opsyonal. Ang publisher ng modelo. |
| `model` | Ang pangalan ng modelo ayon sa inilalathala ng provider. |
| `version` | Ang eksaktong sinuring bersyon. `latest`, `default`, `auto` at ang walang lamang value ay tinatanggihan. |
| `location` | Ang rehiyon ng Azure ng deployment. |
| `deployment_type` | Ang SKU ng deployment, halimbawa `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` tinatanggap din ang). Tinatanggihan ang patakarang maaaring maglipat sa ibang bersyon ng deployment. |
| `resolved_version` | Opsyonal. Ang bersyong inihahain ngayon ng deployment. Tinatanggihan ang value na naiiba sa `version` dahil nangangahulugan ito na nailipat ang alias. |
| `dependencies` | Opsyonal. Mga nakatagong dependency, bawat isa ay may `role` at kaparehong mga field ng tuple, halimbawa, isang grader model. |

Isang object ang lifecycle data na may `records` listahan (maaari ring gumamit ng payak na listahan)
at `authenticated`:

| Field | Kahulugan |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Ang tuple na inilalarawan ng talaan. Hindi ebidensiya para rito ang talaan para sa ibang rehiyon o uri ng deployment. |
| `cloud`, `fine_tuned` | Kailangan ang dalawa para payagan ang lower bound: `public` at `false`. |
| `stage` | `GenerallyAvailable` o `GA` ay pumapasa. `Preview` at `Legacy` ay hindi pinahihintulutan, gayundin ang `Deprecating`, `Deprecated` at `Retired`. |
| `deprecation_date`, `retirement_date` | Isang petsang gaya ng `2027-06-08` o petsa at oras. Ang nawawala o di-wastong value ay hindi napatunayan. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` kapag lower bound lamang ang petsa. |
| `deprecation_evidence`, `retirement_evidence` | Tekstong nagsasaad kung saan nagmula ang bawat petsa. Kailangan ito. |
| `sources` | Kahit isang pinagmulan: link sa dokumentasyon o ang pinatakbong command. |
| `checked_utc` | Ang petsa sa UTC nang basahin ang datos. Lipas na ang pagsusuring mahigit isang buwang kalendaryo ang tanda kumpara sa petsa ng sanggunian. |
| `authenticated` | Idinedeklara ng sarili: hindi ito masusuri ng paunang pagsusuri. `false` nangangahulugang na-export ang datos nang hindi nagsa-sign in; hindi ito ebidensiya at HINDI ISINAGAWA ang pagtakbo. |

### Patakbuhin ito

Ipasa ang `--reference-date` para manatiling pareho ang output sa bawat araw; huwag itong isama
para gamitin ang petsa ngayon sa UTC.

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

Nasa regression inventory ang `gpt-5.2` bersyon `2025-12-11`, `gpt-4o-mini`
bersyon `2024-07-18` at isang Mistral model na ang petsa ng paghinto sa paggamit ay nasa talababa lamang ng
iskedyul. Tinatanggihan ang tatlo sa petsang iyon:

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

Hindi ebidensiya ang datos na na-export nang hindi nagsa-sign in. HINDI
ISINAGAWA ang pagtakbo at walang ginawang network call:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Para suriin ang sarili mong mga halimbawa, ituro ang parehong command sa sarili mong mga file:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

HINDI RIN ISINASAGAWA ang pagsusuri kapag walang laman ang inventory, nawawala o hindi mabasa ang file, o walang
talaan ang lifecycle file, dahil walang nasuri.

### Basahin ang resulta

Tumatanggap ang bawat halimbawa ng isang talaan ng pagsusuri sa JSON `review_records` listahan. Idikit ang
talaan sa pull request.

| Field ng talaan ng pagsusuri | JSON key |
|---|---|
| Path ng halimbawa | `sample_path` |
| Modelo at bersyon | `model`, `version` at `resolved_version` |
| Lokasyon | `location` at `deployment_type` |
| Yugto | `stage` |
| Ebidensiya para sa dalawang milestone | `deprecation.evidence` at `retirement.evidence`, bawat isa ay may `date` at `basis` (`exact` o `lower_bound`) |
| Mga pinagmulan | `sources` |
| Petsa ng pagsusuri sa UTC | `checked_utc` |
| Tagasuri | `reviewer` |
| Cutoff | `cutoff` |
| Pasya | `decision`, `rejection_kind` at `reasons` |
| Susunod na pagsusuri | `next_review`: isang buwan matapos ang petsa ng sanggunian, o mas maaga kung malapit nang pumasok sa palugit ang isang milestone. Tanging ang tinanggap na halimbawa ang may ganito. |

Laging `network_calls` ang value ng top-level key na `0`. Isa itong constant, hindi isang
sukat: sinusuri ng mga guard test na hindi nag-i-import ng networking module ang alinmang tool
at walang socket na binubuksan sa pagtakbo.

### Kunin ang datos nang read-only

Gumamit ng mga read-only na mapagkukunan at pangalanan ang mga ito sa `sources`:

- Iskedyul ng pagreretiro ng modelo at patakaran sa pagreretiro sa Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  at
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Listahan ng mga panrehiyong modelo (Models - List, API 2024-10-01), na nag-uulat ng
  `lifecycleStatus` at `deprecation.inference`, ang petsa ng pagreretiro:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Binabasa ng Azure CLI query ang metadata ng mga panrehiyong modelo. `az cognitiveservices model list --location <region>`
  Hindi napatunayan ang hugis ng output nito para sa
  tool na ito, kaya manu-manong kopyahin ang mga value sa JSON at pangalanan ang command bilang
  pinagmulan.

Ayon sa sanggunian ng mga pahintulot sa Learn, kailangan ng
`Microsoft.CognitiveServices/locations/models/read` paglilista ng mga modelo, at kailangan naman ng
paglilista ng mga deployment. `Microsoft.CognitiveServices/accounts/deployments/read`May
ang built-in na Reader role `*/read` sa control plane, kaya saklaw nito ang dalawa. Nagmula ito
sa dokumentasyon; hindi ito pinatakbo laban sa isang subscription.

Huwag kailanman maglagay ng mga key, token, tenant o subscription ID, o endpoint sa mga file na ito.
Ini-scan ng mga pagsubok ang mga file sa folder na ito para sa mga GUID, Azure resource path at
hostname ng endpoint, bearer token, string na mukhang key at path ng user profile,
ngunit hindi nila mai-scan ang sarili mong mga file.

### Patunayan ang isang shared deployment (mga tagapagturo)

Ang shared deployment ay deployment na inaabot ng isang klase sa pamamagitan ng koneksiyon ng proyekto o
gateway. Metadata lamang ang binabasa ng mga hakbang na ito:

1. Basahin ang pangalan ng model, bersyon at publisher ng deployment (`properties.model`),
   ang SKU nito (`sku.name`) at ang opsyon nito sa pag-upgrade (`properties.versionUpgradeOption`).
   Inilalarawan ng reference na Deployments - List (API 2024-10-01) ang mga ito:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Hindi na-verify dito ang Azure CLI command para maglista ng mga deployment.
2. Sumulat ng isang entry sa imbentaryo. `deployment_type` ang pangalan ng SKU. Ilagay ang
   bersyong sinuri mo sa `version` at ang bersyong kasalukuyang inihahatid ng deployment
   sa `resolved_version`; tatanggihan ang hindi pagtutugma. Dapat
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` at
   `OnceCurrentVersionExpired` ay maaaring maglipat ng deployment sa ibang bersyon, at
   may default na bersyon ang deployment na walang tahasang bersyon; maaari itong magbago.
3. Ilista ang mga nakatagong dependency (mga grader, tool model, depinisyon ng agent,
   mga router) bilang `dependencies`.
4. Kapag may project connection o gateway sa unahan ng model, suriin ang
   magkabilang dulo at ang aktuwal na backend version. Ang gumaganang connection ay hindi katumbas ng
   pag-apruba sa model.
5. Patakbuhin muli ang preflight pagkatapos ng anumang pagbabago sa bersyon, rehiyon o SKU, pagkatapos ng
   abiso ng provider, at buwan-buwan.

## Preflight ng Foundry Local

### Mga sinusuri nito

Isinasagawa ang mga pagsusuri ayon sa pagkakasunod-sunod na ito. Kinukuha ang Python at SDK mula sa environment, ang
mga pagsusuri sa catalog mula sa dalawang naka-save na catalog file, at ang probe mula sa live na pagpapatakbo:

1. Ang Python ay nasa 3.11 hanggang 3.14, ang saklaw ng naka-pin na SDK.
2. Ang naka-install na `foundry-local-sdk` ay eksaktong katumbas ng naka-pin na release.
3. Nasa catalog ang alias. Walang ibang model na ipapalit.
4. Ang alias at variant nito para sa CPU ay mula sa `Public` source na may lisensyang
   `apache-2.0` o `MIT` , at may nakalistang laki ng download ang variant para sa CPU. Iniuulat ang
   laki para makita ito ng mag-aaral bago magsimula ang anumang pag-download.
5. Kailangang true ang tool-calling flag sa catalog para sa aralin tungkol sa agent. Kapag false ang flag,
   at kapag hindi iniulat ng catalog ang flag, hindi parehong kwalipikado ang mga ito.
6. Pumapasa ang probe. Batay sa ginagawa ng model, hindi sa flag, ang pagtanggap dito: maaaring
   mag-ulat ang model na true ang flag ngunit mabigo pa rin sa palitan ng tool. Kailangan ng aralin sa chat ang
   maikling tugon, at kailangan ng aralin tungkol sa agent ang palitan ng tool.

Kung wala ang `--live` walang probe, kaya ang pinakamagandang resulta ay NOT EXECUTED
(`probe_not_run`, o `sdk_not_installed` kapag nawawala ang SDK). Tanging probe na pumasa ang
tinatanggap bilang ACCEPTED. Laging nangingibabaw ang pagtanggi kaysa sa dahilan ng NOT EXECUTED, at nakalista ang dalawa.
parehong nakalista.

Ang nawawalang alias ay itinuturing na pagtanggi rito. Sa isang aralin, lutasin ang alias sa code habang
tumatakbo at laktawan ito nang may malinaw na mensahe; huwag kailanman magpalit ng ibang model.

### I-save ang catalog

Kinukuha ng tool ang catalog mula sa dalawang file na na-save gamit ang Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Sa unang pagpapatakbo ng CLI na iyon, magsisimula ang serbisyo ng Foundry Local at maaaring mag-download ito ng
mga execution provider. Hindi kailanman pinapatakbo ng preflight ang CLI. Nagsusulat ang Windows PowerShell 5.1
ng UTF-16 kapag nagre-redirect ka gamit ang `>`; UTF-8 lang ang binabasa ng tool at nag-uulat ito ng
`catalog_unreadable` sa halip na manghula.

### Patakbuhin ito

Isang aralin tungkol sa agent na gumagamit ng alias na false ang flag sa catalog:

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

Ang petsa ng pagsusuri ay ang petsa ngayon sa UTC. Walang Foundry Local sa makinang ito, kaya
nakalista ang pagtanggi kasama ng dahilan ng NOT EXECUTED. Ang alias na pumapasa sa
lahat ng pagsusuri sa catalog sa makinang walang Foundry Local ay NOT EXECUTED, na
hindi kailanman nangangahulugan ng pagkabigo o pag-download:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python at ang SDK

| Python | Naka-install na SDK | Resulta |
|---|---|---|
| 3.11 hanggang 3.14 | `foundry-local-sdk` 2.4.1 | Magpatuloy sa mga pagsusuri sa catalog. |
| 3.11 hanggang 3.14 | Anumang ibang bersyon | TINANGGIHAN, `sdk_outside_pin`. |
| 3.11 hanggang 3.14 | Wala | HINDI NAISAGAWA, `sdk_not_installed`. |
| 3.15 o mas bago, o mas mababa sa 3.11 | Anuman | TINANGGIHAN, `python_version_unsupported`. |

I-pin ang SDK sa requirements ng aralin gaya nito:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Idinedeklara ng mga wheel na 2.4.1 at 2.5.0 ang `Requires-Python: <3.15,>=3.11`. Kung wala ang
marker, tahimik na lumulutas ang pip sa Python 3.15 sa lumang linya ng 1.2.x (ang 1.2.4 ay
natagpuan) sa halip na mabigo. Kapag mayroon nito, malinaw na pumapalya ang pip. Huwag kailanman patakbuhin ang
`pip install foundry-local`: hindi kaugnay na placeholder mula sa third party ang pangalang iyon.
Mag-install mula sa aprubadong pinagmumulan ng package ng inyong organisasyon. Mas mahigpit ang preflight kaysa sa
patakaran ng pip sa `==`: tinatanggihan nito ang pre-release, post-release o lokal na bersyon gaya ng
`2.4.1+cpu` . `sdk_outside_pin`.

Ipinakita ng mga smoke test na naitala noong pinili ang naka-pin na bersyon na gumagana nang tama ang daloy ng opisyal na weather tool
gamit ang `qwen2.5-0.5b` sa SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
at 2.4.1, ngunit tinatanggihan ito ng SDK 2.5.0. Patakbuhin ang live probe bago mo baguhin ang
naka-pin na bersyon.

### Live na probe

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Kapag may `--live` at walang catalog file, kinukuha ang mga listahan ng alias at variant mula sa
naka-install na SDK. Kapag naroon ang dalawang catalog file, ang mga file ang pinagmumulan ng catalog at
ginagamit lang ang SDK para sa probe. `--cache-dir` itinuturo ang SDK sa cache ng mga model.

- Dapat nasa lokal na cache na ang variant. Ang variant na wala sa cache ay
  nilalaktawan (HINDI NAISAGAWA, `probe_skipped`) at hindi kailanman dina-download.
- Pumapasa ang aralin sa chat kapag 1 hanggang 40 salita ang tugon.
- Pumapasa ang aralin tungkol sa agent kapag matagumpay ang palitan gamit ang read-only na tool,
  `lookup_course_topic`: dapat tawagin ng model ang tool, gamitin ang tamang pangalan at
  mga wastong argumento, dapat mahanap ng lookup ang paksa, at dapat
  gamitin ng panghuling sagot ang resulta.
- Nililimitahan sa 500 character ang text ng error sa probe. Maaaring may lokal na path ito, kaya
  basahin ito bago mo ibahagi.
- Hindi kailanman tinatawag ng preflight ang mga function ng SDK na nagda-download ng model o
  mga execution provider, nagrerehistro ng model o nagsisimula ng web service. Mabibigo ang isang test kung
  may lalabas sa code sa mga pangalang iyon.
- Hindi pa nasubukan ang live na path gamit ang totoong SDK. Tingnan ang dulo ng file na ito.

### Siklo ng buhay ng lokal na model

Walang nakitang patakaran sa siklo ng buhay o pagretiro ng Foundry Local. Itala ang “walang abisong
nahanap” kasama ang petsa at mga sangguniang sinuri mo sa pull request, at
muling magsuri bago ilathala at buwan-buwan. Hindi ito magagawa ng preflight
para sa iyo. Mapapansin lamang nito kung nawala na sa catalog ang isang alias (`alias_missing`).

Ang `phi-3` alias ay nagdaragdag ng babala `older_family`: mas piliin ang mas bagong pamilya sa mga bagong
sample. Mas pinipili lang nito ang mas napapanahon; hindi ito abiso ng pagreretiro, at hindi kailanman binabago ng babala
ang pasya.

## Mga tuntunin at test ng mga ito

May test ang bawat tuntunin, dahilan ng NOT EXECUTED at babala na pinangalanang `test_` kasama ang
code nito. Mabibigo ang guard test sa `tests/test_guards.py` kapag hindi nagtutugma ang mga talahanayang ito at ang
code.

### Mga tuntunin sa siklo ng buhay

| Tuntunin | Uri | Kahulugan | Test |
|---|---|---|---|
| `inventory_incomplete` | hindi na-verify | Wala ang sample path, model, lokasyon o uri ng deployment. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | hindi na-verify | Walang laman ang bersyon, o ito ay latest, default o auto sa halip na eksaktong bersyong sinuri. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | hindi kasama | Iba ang bersyong nalulutas ng deployment sa sinuring bersyon. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | hindi kasama | Maaaring ilipat ng patakaran sa pag-upgrade ang deployment sa ibang bersyon. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | hindi na-verify | Walang naitalang patakaran sa pag-upgrade. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | hindi na-verify | Walang tala sa siklo ng buhay para sa model at bersyon. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | hindi na-verify | Ibang lokasyon ang saklaw ng mga tala, kaya walang ebidensiya para rito. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | hindi na-verify | Ibang uri ng deployment ang saklaw ng mga tala, kaya walang ebidensiya para rito. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | hindi na-verify | Hindi nagtutugma ang yugto o mga petsa sa dalawang tala para sa iisang tuple. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | hindi kasama | Preview ang yugto. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | hindi kasama | Legacy ang yugto. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | hindi kasama | Nasa yugto ng pag-deprecate, deprecated o retired ang model. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | hindi na-verify | Hindi karaniwang available ang yugto at hindi ito kabilang sa mga kinikilala ng preflight (halimbawa, Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | hindi na-verify | Wala ang petsa ng deprecation o hindi ito wastong petsa. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | hindi na-verify | Wala ang petsa ng pagreretiro o hindi ito wastong petsa. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | hindi kasama | Nasa o mas maaga sa cutoff ang petsa ng deprecation (hindi na-verify kapag lower bound ang petsa). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | hindi kasama | Nasa o mas maaga sa cutoff ang pagreretiro (hindi na-verify kapag lower bound ang petsa). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | hindi na-verify | Valid lang ang lower bound para sa public cloud at model na hindi fine-tuned. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | hindi na-verify | Walang tekstong ebidensiya ang milestone na nagsasaad kung saan nagmula ang petsa nito. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | hindi na-verify | Walang nakalistang source sa tala. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | hindi na-verify | Wala ang petsa ng pagsusuri sa UTC, hindi ito wastong petsa o mas huli ito kaysa sa reference date. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | hindi na-verify | Mahigit isang buwan sa kalendaryo ang tanda ng pagsusuri kumpara sa reference date. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | hindi kasama, o hindi na-verify kapag ang dependency ay | Isang nakatagong dependency (grader, tool model, depinisyon ng agent, router) ay bumagsak sa parehong mga tuntunin. | `LifecycleRuleTests.test_ineligible_dependency` |

### Siklo ng buhay: HINDI NAISAGAWA

| Dahilan | Uri | Kahulugan | Test |
|---|---|---|---|
| `no_inventory` | hindi naisagawa | Walang inilabas na sample na nakalista sa imbentaryo, kaya walang nasuri. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | hindi naisagawa | Walang tala sa siklo ng buhay, kaya walang mapapatunayang ebidensiya. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | hindi naisagawa | Na-export ang datos ng siklo ng buhay nang hindi nagsa-sign in; hindi ito ebidensiya. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | hindi naisagawa | Nawawala ang data file, hindi ito UTF-8 JSON o mali ang estruktura nito. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Mga tuntunin ng Foundry Local

| Tuntunin | Uri | Kahulugan | Test |
|---|---|---|---|
| `python_version_unsupported` | tinanggihan | Nasa labas ng 3.11 hanggang 3.14 ang Python, ang saklaw ng naka-pin na SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | tinanggihan | Hindi eksaktong katumbas ng naka-pin na release ang naka-install na foundry-local-sdk. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | tinanggihan | Wala sa catalog ang alias. Walang ibang model na ipapalit. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | tinanggihan | Hindi mula sa Public source ang tala ng alias o ang variant nito para sa CPU. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | tinanggihan | Wala ang lisensya o hindi ito apache-2.0 o MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | tinanggihan | Walang variant para sa CPU ang alias. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | tinanggihan | Walang nakalistang laki ng download para sa variant ng CPU. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | tinanggihan | Kailangan ng agent lesson ang tool calling at false ang flag ng catalog. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | tinanggihan | Kailangan ng agent lesson ang tool calling at walang flag ang catalog. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | tinanggihan | Nagsagawa ng probe at hindi ito naipasa ng modelo, anuman ang sinasabi ng flag. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: HINDI ISINAGAWA

| Dahilan | Uri | Kahulugan | Pagsubok |
|---|---|---|---|
| `sdk_not_installed` | hindi isinagawa | Hindi naka-install ang foundry-local-sdk, kaya walang Foundry Local dito. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | hindi isinagawa | Walang ibinigay na data ng catalog. Ipasa ang parehong file ng catalog o gamitin ang --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | hindi isinagawa | May nawawalang file ng catalog, hindi ito UTF-8 JSON, o mali ang anyo nito. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | hindi isinagawa | Walang hiniling na live probe. Ipasa ang --live habang naka-cache ang variant. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | hindi isinagawa | Wala sa lokal na cache ng modelo ang variant; hindi kailanman nagda-download ang preflight na ito. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | hindi isinagawa | Hindi mabuksan ang live runtime. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: mga babala

| Babala | Uri | Kahulugan | Pagsubok |
|---|---|---|---|
| `older_family` | babala | Luma na ang pamilyang phi-3; mas mainam na gumamit ng mas bagong pamilya sa mga bagong sample. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | babala | Natapos ang probe pero nabigong isara ang SDK. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Iba pang kaso at mga pagsubok sa mga ito

| Kaso | Pagsubok |
|---|---|
| Tinatanggap ang isang kuwalipikadong tuple na may ebidensiya at mas huling petsa para sa parehong milestone | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Tinatanggihan ang milestone na tumapat sa cutoff | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Tinatanggap ang lower bound na isang araw pagkatapos ng cutoff | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Tinatanggihan ang sample kapag nasa loob ng palugit ang alinman sa mga milestone | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Nililimitahan ng cutoff ang petsa sa huling araw ng buwan | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` bersyon 2025-12-11, ititigil sa 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` bersyon 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Pag-deprecate na footnote lang ang nagpapakita | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Tinutukoy ng bawat rejection fixture ang sarili nitong tuntunin | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Tinatanggihan ang sample kung deprecated na ang grader | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Ang pag-export nang hindi nagpapatotoo ay HINDI ISINAGAWA | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Nag-uulat ng zero network call ang bawat lifecycle outcome | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Tinatanggap lang ang chat lesson matapos makapasa sa probe | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Tinatanggap lang ang agent lesson matapos makapasa sa tool round trip | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Kapag walang Foundry Local ang makina, HINDI ISINAGAWA ang pagsubok at walang binubuksan | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Hindi ginagalaw ng live run ang variant na wala sa cache | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Mga fixture

Mga offline na JSON ang lahat ng fixture na may `description`. Walang naglalaman ng tenant,
subscription, pangalan ng deployment, key o endpoint.

| Fixture | Nilalaman |
|---|---|
| `lifecycle/records.json` | Mga lifecycle record. Ang `gpt-5.2`, `gpt-4o-mini` at `mistral-document-ai-2512` mga record ay naglalaman ng mga value na binasa mula sa listahan ng mga regional model at iskedyul ng pagreretiro noong 2026-12-11 (ang `gpt-5.2` deprecation ay lower bound). Bawat `example-*` record ay SINTETIKO. |
| `lifecycle/records_unauthenticated.json` | Isang pag-export na tinangkang gawin nang hindi nagsa-sign in. |
| `lifecycle/inventory_eligible.json` | Mga SINTETIKONG sample na tinatanggap noong 2026-12-11. |
| `lifecycle/inventory_regression.json` | Ang tatlong regression sample, na pawang tinanggihan noong 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Mga SINTETIKONG sample na bawat isa ay tumutukoy sa isang tuntunin. |
| `lifecycle/inventory_empty.json` | Walang sample: HINDI ISINAGAWA. |
| `foundry_local/aliases.json` | Ang anyo ng `foundry model list -o json`: siyam na record na kinopya mula sa totoong export at tatlong SINTETIKONG `example-*` record para sa mga tuntunin sa pinagmulan, lisensya at laki. |
| `foundry_local/variants.json` | Ang anyo ng `foundry model list --variants -o json`, na may kaparehong paghahati sa tunay at SINTETIKO. |
| `foundry_local/environments.json` | Mga pinangalanang kombinasyon ng Python at SDK, kabilang ang Python 3.15 at mga SDK 2.5.0 at 1.2.4. Mga paglalarawan ang mga ito, hindi totoong interpreter. |
| `foundry_local/probe_results.json` | Mga resulta ng probe na ginamit bilang test double. Itinala mula sa SDK 2.5.0 ang dalawang pagkabigo; binuo naman ang mga anyo para sa pumasa at wala sa cache. |

Mga placeholder ang mga path sa mga imbentaryo, hindi mga file sa repositoryong ito.
Binasa ang mga petsa sa mga totoong record noong 2026-12-11 at maluluma ang mga ito: i-refresh
mula sa mga pinagmulan bago umasa sa mga ito para sa bagong pasya.

## Mga hindi napatunayan

- Hindi pa pinapatakbo ang live Foundry Local probe gamit ang totoong SDK. Sa mga pagsubok,
  pekeng SDK lang ang ginagamit upang subukan ito (`tests/_fake_sdk.py`).
- Hindi pa napatutunayan kung gumagawa ng mga network request ang pagsisimula ng SDK o paglilista ng catalog nito. Ituring na
  posibleng gumagamit ng network ang `--live` ito.
- Hindi pa napatutunayan kung paano iniuugnay ng SDK catalog ang mga alias sa `Public` pinagmulan. Sa isang
  naitalang run, naglista ang SDK ng 52 alias samantalang 53 ang inilista ng CLI, nang walang
  `deepseek-r1-1.5b`. Iniulat ng live catalog ang alias na iyon bilang `alias_missing` at iniulat naman ng
  CLI export bilang `no_cpu_variant`. Pareho silang tumatanggi.
- Hindi pa napatutunayan ang mga anyo ng output ng `az cognitiveservices model list` at ng isang command na
  naglista ng mga deployment.
- Ginamit sa mga naitalang pagkabigo ang SDK 2.5.0, hindi ang naka-pin na 2.4.1. Hindi pa
  `lookup_course_topic` napapatakbo ang probe sa 2.4.1.
- Ipinapalagay na may isang CPU variant bawat alias: ang unang nakalista.
- Itinuturing na UTC ang petsa at oras na walang offset.
- Mga tripwire ang mga guard test, hindi mga patunay. Tinitingnan ng mga ito ang mga import at pangalan at
  hindi nila mapatutunayang walang code path na nakaaabot sa network.
- Sa Windows lamang pinatakbo ang mga pagsubok, gamit ang Python 3.10 hanggang 3.15.2. Sinusuri ang
  kaso ng Foundry Local preflight sa Python 3.15 gamit ang inilalarawang environment,
  hindi gamit ang SDK sa totoong interpreter na 3.15, dahil hindi sinusuportahan ng naka-pin na SDK ang
  3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->