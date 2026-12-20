# Modell-előzetes ellenőrzések

Két egyszerű ellenőrzés, amelyek dátummal ellátott bizonyítékkal segítenek a közreműködőnek igazolni, hogy egy
modell használható egy leckében. Futtassa le az egyiket, mielőtt egy modelltől függő példa
beolvad vagy közzéteszik, és őrizze meg a kimenetét a pull requesttel együtt.

| Eszköz | Milyen kérdésre ad választ? | Fájl |
|---|---|---|
| Életciklus-előzetes ellenőrzés | Ezt a felhőmodellt pontosan ezen a verzión, régióban és üzembehelyezési típuson még a felülvizsgálat dátumától számított hat naptári hónap múlva is kiszolgálják? | `lifecycle_preflight.py` |
| Foundry Local előzetes ellenőrzés | Használható ez a Foundry Local-alias egy leckében olyan gépen, amelyen a rögzített SDK van telepítve? | `foundry_local_preflight.py` |

Mindkét eszköz csak a Python standard könyvtárát használja. Mindegyik egyszerű
függvényekből áll, amelyek egy referencia-dátumot és adatokat kapnak, majd indoklással ellátott döntést adnak vissza,
valamint egy vékony parancssori felületből. Az életciklus-előzetes ellenőrzés két JSON-fájlt olvas be,
amelyeket Ön ad meg, és nem kezdeményez hálózati hívást. A Foundry Local előzetes ellenőrzés
mentett katalógusfájlokat olvas be; csak az opcionális `--live` próba használja a telepített SDK-t.
Egyik eszköz sem tölt le modellt, és nem indítja el a Foundry Local szolgáltatást.

| Kilépési kód | Döntés | Jelentés |
|---|---|---|
| 0 | ACCEPTED | Minden elem minden szabályon átment. |
| 1 | REJECTED | Legalább egy szabály elutasított egy elemet. |
| 2 | NOT EXECUTED | Semmi sem bizonyított: nem volt adat, eszköz vagy bejelentkezés. Ez nem hiba és nem jóváhagyás. A nem értelmezhető parancssor is 2-es kóddal lép ki. |

Mindkét eszköz a JSON-eredményt az stdoutra, egy rövid összefoglalót pedig a stderrre írja. A
PowerShellben a kilépési kódot innen olvassa ki: `$LASTEXITCODE`. `--output PATH` a JSON-t is kiírja
egy UTF-8 kódolású fájlba.

Az elfogadott eredmény egy dátummal ellátott feljegyzés, nem garancia. A szolgáltatók módosíthatják az ütemtervet,
akár rendkívüli kivezetéssel is. Futtassa újra az előzetes ellenőrzést
egyesítés és közzététel előtt, ezt követően havonta, valamint az életciklusra vonatkozó értesítés után azonnal.
Szándékosan nincs „biztonságos” modellek listája: a bizonyíték maga a döntés. Az előzetes ellenőrzések nem vizsgálják
a felhőalapú üzembe helyezés engedélyeit, kvótáját, kapcsolatait
vagy eszköztámogatását.

## A tesztek futtatása

A repository gyökérkönyvtárából:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

A tesztekhez nincs szükség hálózatra, Azure-előfizetésre vagy Foundry Localra. Ezeket használják:
az itt található fájlokat `fixtures/` és tesztduplumokat, valamint hibát jeleznek, ha egy előzetes ellenőrzés hálózati
kapcsolatot nyit. Python 3.10, 3.11, 3.12, 3.13, 3.14 és 3.15.2 alatt sikeresek
(csak Windowson futottak, 2026-12-12-én). Néhány teszt rövid ideig létező `scratch-*`
mappákat hoz létre a tesztfájlok mellett, majd törli azokat; ha egy megszakadt futtatás után maradnak ilyenek,
törölje őket.

## Életciklus-előzetes ellenőrzés

### Miről dönt?

Minden kiadott példánál az előzetes ellenőrzés a modell, a pontos verzió,
a hely, az üzembehelyezési típus és a frissítési szabályzat együttesét veszi figyelembe, majd összeveti egy életciklus-rekorddal.
A rejtett függőségekre (például az osztályozóra, az eszközmodellre, az ügynökdefinícióra vagy az
útválasztóra) ugyanazok a szabályok vonatkoznak; ha egy függőség nem felel meg, a példa elutasításra kerül. Az üzembe helyezés
neve vagy egy környezeti változó nem azonosítja a modellt: jegyezze fel,
mire oldódik fel.

A határnap a referencia-dátum plusz hat naptári hónap, a hónap végére korlátozva:
2026-12-11 esetén 2027-06-11, 2026-08-31 esetén pedig 2027-02-28. Egy
példa csak akkor fogadható el, ha mind az elavulás, mind a kivezetés dátuma
szigorúan a határnap után van. A határnapra eső mérföldkő elutasítást eredményez. A
kivezetés után a modellhez intézett kérések `410 Gone`.

Az eszköz zárt hibakezelést alkalmaz. Az elutasításnak kétféle oka lehet:

| Típus | Mikor? | Mit tehet a közreműködő? |
|---|---|---|
| kizárt | A bizonyíték szerint a modell nem megfelelő: előzetes, örökölt, elavuló, elavult vagy kivezetett állapotú; a megadott időablakba eső mérföldkő; illetve olyan frissítési szabályzat vagy üzembe helyezés, amely másik verzióra válthat. | Válasszon másik modellt. |
| nem ellenőrzött | A bizonyíték hiányzik, elavult, ellentmondásos, másik régióra, üzembehelyezési típusra vagy verzióra vonatkozik, vagy egy dátum csak alsó korlát, amely nem esik a határnap utánra. | Javítsa ki a bizonyítékot, vagy csak a helyi gyakorlatot kínálja fel. |

### Alsó korlátok és állapotok

Egy rekord egy dátumot alsó korlátként jelölhet, ami azt jelenti, hogy „nem korábbi, mint”. Egy
határnapnál későbbi alsó korlát megfelel; a határnapra vagy az elé eső érték nem ellenőrzött, mert
nem ismert, hogy a tényleges dátum későbbi-e. Alsó korlát csak akkor használható, ha a
rekordban ez szerepel: `cloud` értéke `public` és `fine_tuned` értéke `false`. Azt, hogy egy
közzétevő kivételes életciklus-szabályt követ-e, a felülvizsgálónak kell eldöntenie, nem
az eszköznek.

Ne számítson ki alsó korlátot pusztán a szabályzat alapján. A közzétett
kivezetési dátum a `gpt-5.2` verzióhoz `2025-12-11` 2027-06-08, három nappal a
verzió dátumától számított 18 hónap (2027-06-11)előtt van, ezért a
szabályzat alapján kiszámított dátum későbbi lehet a ténylegesnél. Csak akkor rögzítsen alsó korlátot, ha egy
dokumentum garantálja, és nevezze meg ezt a dokumentumot a bizonyítékban.

Csak az `GenerallyAvailable` (vagy az `GA`) fogadható el. A Models API a következőt is jelentheti:
`Stable`, amit az előzetes ellenőrzés nem ellenőrzöttként kezel: ellenőrizze az állapotot a
kivezetési ütemtervben, és a bizonyítékokkal együtt rögzítse `GenerallyAvailable` az állapotot.

### Bemenetek

Két JSON-fájl. A `fixtures/lifecycle/` mappában található mintafájlok bemutatják az összes mezőt.

A leltár egy objektum, amelynek van egy `samples` listája (az egyszerű lista is használható); minden elem egy-egy
kiadott példához tartozik:

| Mező | Jelentés |
|---|---|
| `sample_path` | A modellt használó jegyzetfüzet, parancsfájl vagy lecke fájlja. |
| `publisher` | Opcionális. A modell közzétevője. |
| `model` | A modell neve a szolgáltató által közzétett formában. |
| `version` | A pontosan felülvizsgált verzió. `latest`, `default`, `auto` és az üres érték elutasításra kerül. |
| `location` | Az üzembe helyezés Azure-régiója. |
| `deployment_type` | Az üzembe helyezés SKU-ja, például `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` is elfogadott). Azt a szabályzatot, amely az üzembe helyezést másik verzióra válthatja, elutasítjuk. |
| `resolved_version` | Opcionális. Az üzembe helyezés által jelenleg kiszolgált verzió. A `version` értékétől eltérő érték áthelyezett aliasnak minősül, ezért elutasítjuk. |
| `dependencies` | Opcionális. Rejtett függőségek, mindegyikhez egy `role` és ugyanazokkal a tuple-mezőkkel, például egy osztályozómodellel. |

Az életciklus-adat egy objektum, amelynek van egy `records` listája (az egyszerű lista is használható)
és a következő `authenticated`:

| mezői: | Jelentés |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Az a tuple, amelyre a rekord vonatkozik. Egy másik régióra vagy üzembehelyezési típusra vonatkozó rekord nem bizonyíték ehhez. |
| `cloud`, `fine_tuned` | Alsó korlát engedélyezéséhez mindkettő szükséges: `public` és `false`. |
| `stage` | `GenerallyAvailable` vagy `GA` értéke megfelel. `Preview` és `Legacy` értéke ki van zárva, ahogy a `Deprecating`, `Deprecated` és `Retired`. |
| `deprecation_date`, `retirement_date` | Egy ilyen dátum: `2027-06-08` vagy dátum és idő. A hiányzó vagy érvénytelen érték nem ellenőrzöttnek számít. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` ha a dátum csak alsó korlát. |
| `deprecation_evidence`, `retirement_evidence` | Szöveg, amely leírja, honnan származik az egyes dátumok értéke. Kötelező. |
| `sources` | Legalább egy forrás: dokumentációs hivatkozás vagy a futtatott parancs. |
| `checked_utc` | Az adat beolvasásának UTC-dátuma. Ha az ellenőrzés több mint egy naptári hónappal régebbi a referencia-dátumnál, az adat elavult. |
| `authenticated` | A felhasználó által megadott érték: az előzetes ellenőrzés ezt nem tudja ellenőrizni. `false` azt jelenti, hogy az adatokat bejelentkezés nélkül exportálták; ez nem bizonyíték, és a futtatás eredménye NOT EXECUTED. |

### Futtassa le

Adja meg a `--reference-date` értéket, hogy a kimenet minden nap azonos legyen; hagyja el
a paramétert, ha az aktuális UTC-dátumot szeretné használni.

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

A regressziós leltárban szerepel a `gpt-5.2` verzió `2025-12-11`, `gpt-4o-mini`
verzió `2024-07-18` és egy Mistral-modell, amelynek elavulása csak egy
ütemterv lábjegyzetében szerepel. Ezen a dátumon mindhármat elutasítjuk:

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

A bejelentkezés nélkül exportált adat nem bizonyíték. A futtatás eredménye NOT
EXECUTED, és nem kezdeményez hálózati hívást:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Saját példái felülvizsgálatához ugyanazt a parancsot futtassa a saját fájljaival:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Az üres leltár, a hiányzó vagy olvashatatlan fájl, valamint a rekord nélküli életciklusfájl
szintén NOT EXECUTED eredményt ad, mert semmit sem ellenőriztek.

### Az eredmény értelmezése

Minden példához egy felülvizsgálati rekord tartozik a JSON `review_records` listájában. Másolja be
a rekordot a pull requestbe.

| A felülvizsgálati rekord mezője | JSON-kulcs |
|---|---|
| A példa elérési útja | `sample_path` |
| Modell és verzió | `model`, `version` és `resolved_version` |
| Hely | `location` és `deployment_type` |
| Állapot | `stage` |
| Mindkét mérföldkő bizonyítéka | `deprecation.evidence` és `retirement.evidence`, mindegyik a saját `date` és `basis` (`exact` vagy `lower_bound`) |
| Források | `sources` |
| Ellenőrzés UTC-dátuma | `checked_utc` |
| Felülvizsgáló | `reviewer` |
| Határnap | `cutoff` |
| Döntés | `decision`, `rejection_kind` és `reasons` |
| Következő felülvizsgálat | `next_review`: a referencia-dátum után egy hónappal, vagy korábban, ha egy mérföldkő hamarosan belép az időablakba. Csak elfogadott példához tartozik ilyen dátum. |

A legfelső szintű kulcs `network_calls` mindig `0`. Ez egy állandó érték, nem
mérés: a védelmi tesztek ellenőrzik, hogy egyik eszköz sem importál hálózati modult,
és hogy a futtatás nem nyit socketet.

### Adatgyűjtés csak olvasással

Használjon csak olvasásra szolgáló forrásokat, és nevezze meg őket itt: `sources`:

- A modellkivezetési ütemterv és a kivezetési szabályzat a Microsoft Learn webhelyen:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  és
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- A regionális modelllista (Models - List, API 2024-10-01), amely a következőt jelenti:
  `lifecycleStatus` és `deprecation.inference`, a kivezetés dátumát:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Az Azure CLI-lekérdezés `az cognitiveservices model list --location <region>`
  regionális modell-metaadatokat olvas be. A kimenet formátumát ehhez az
  eszközhöz nem ellenőriztük, ezért másolja át kézzel az értékeket a JSON-fájlba, és
  forrásként nevezze meg a parancsot.

A Learn jogosultságokra vonatkozó dokumentációja szerint a modellek listázásához szükséges
`Microsoft.CognitiveServices/locations/models/read` a következő, az üzembe helyezések listázásához pedig
a következő szükséges: `Microsoft.CognitiveServices/accounts/deployments/read`. A beépített
Reader szerepkör rendelkezik a vezérlősíkra vonatkozó `*/read` jogosultsággal, így mindkettőt lefedi. Ez a dokumentációból származik; előfizetésen
nem futtattuk le.

Soha ne helyezzen kulcsokat, tokeneket, bérlő- vagy előfizetés-azonosítókat, illetve végpontokat ezekbe a fájlokba.
A tesztek átvizsgálják ebben a mappában a GUID-okat, az Azure-erőforrások elérési útjait és
a végpontok állomásneveit, a bearer tokeneket, a kulcsra emlékeztető karakterláncokat és a felhasználói profilok elérési útjait,
de a saját fájljait nem tudják átvizsgálni.

### Megosztott üzembe helyezés ellenőrzése (oktatók)

Megosztott üzembe helyezésről akkor beszélünk, ha az osztály egy projektkapcsolaton vagy átjárón keresztül éri el azt.
Ezek a lépések csak metaadatokat olvasnak:

1. Olvassa le a telepítés modellnevét, verzióját és közzétevőjét (`properties.model`),
   SKU-ját (`sku.name`) és frissítési lehetőségét (`properties.versionUpgradeOption`).
   A Deployments - List referencia (API 2024-10-01) ismerteti ezeket:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Az üzemelő példányok listázására szolgáló Azure CLI-parancsot itt nem ellenőriztük.
2. Írjon egy leltárbejegyzést. `deployment_type` az SKU neve. Írja be a felülvizsgált verziót ide:
   és azt a verziót, amelyet az üzemelő példány jelenleg kiszolgál, ide: `version` és az üzemelő példány által jelenleg kiszolgált verziót
   ide: `resolved_version`; az eltérést elutasítjuk. A frissítési szabályzatnak ilyennek kell lennie:
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` és
   `OnceCurrentVersionExpired` másik verzióra állíthatja át az üzemelő példányt, továbbá
   a kifejezetten megadott verzió nélküli üzemelő példány alapértelmezett verziót kap, amely változhat.
3. Sorolja fel a rejtett függőségeket (osztályozók, eszközmodellek, ügynökdefiníciók,
   útválasztók) is `dependencies`.
4. Ha a modell előtt projektkapcsolat vagy átjáró található, ellenőrizze
   mindkét oldalt és a tényleges háttérverziót. A működő kapcsolat nem jelenti a modell
   jóváhagyását.
5. Futtassa újra az előzetes ellenőrzést a verzió, a régió vagy az SKU módosítása, illetve egy
   szolgáltatói értesítés után, valamint havonta.

## A Foundry Local előzetes ellenőrzése

### Mit ellenőriz

Az ellenőrzések ebben a sorrendben futnak. A Python és az SDK a környezetből származik, a
katalógus ellenőrzése két mentett katalógusfájlból, a próba pedig egy élő futtatásból:

1. A Python 3.11–3.14-es verziójú, a rögzített SDK által támogatott tartományban.
2. A telepített `foundry-local-sdk` pontosan a rögzített kiadás.
3. Az álnév szerepel a katalógusban. Más modellt nem helyettesítünk be.
4. Az álnév és annak CPU-változata a `Public` forrásból származik, és
   `apache-2.0` vagy `MIT` licenccel rendelkezik, a CPU-változat pedig letöltési méretet ad meg. A
   méretet jelentjük, hogy a tanuló még a letöltés előtt láthassa.
5. Egy ügynökös leckéhez a katalógus eszközhívási jelzőjének igaznak kell lennie. A hamis jelző
   és az a jelző is alkalmatlanságot jelent, amelyet a katalógus nem közöl.
6. A próba sikeres. A modellt a működése alapján fogadjuk el, nem egy jelző alapján: a modell
   jelezheti igaznak a jelzőt, de az eszköz oda-vissza hívása mégis sikertelen lehet. Egy csevegési leckéhez
   rövid válasz, egy ügynökös leckéhez pedig sikeres eszköz-oda-vissza hívás szükséges.

Enélkül `--live` nincs próba, ezért a legjobb eredmény a NOT EXECUTED
(`probe_not_run`vagy `sdk_not_installed` ha hiányzik az SDK). Csak a sikeres
próba kap ACCEPTED minősítést. Az elutasítás mindig elsőbbséget élvez a NOT EXECUTED indokkal szemben, és mindkettőt
felsoroljuk.

Itt a hiányzó álnév elutasítást jelent. Egy leckében futáskor, kódból oldja fel az álnevet,
és hagyja ki egyértelmű üzenettel; soha ne helyettesítse másik modellel.

### A katalógus mentése

Az eszköz a Foundry Local CLI-ből mentett két fájlból olvassa be a katalógust:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

A CLI első futtatása elindítja a Foundry Local szolgáltatást, és végrehajtási
szolgáltatókat tölthet le. Az előzetes ellenőrzés soha nem futtatja a CLI-t. A Windows PowerShell 5.1
UTF-16 kódolással ír, ha az átirányítást a következővel végzi: `>`; az eszköz csak UTF-8-at olvas be, és
`catalog_unreadable` jelentést ad találgatás helyett.

### Futtatás

Egy ügynökös lecke olyan álnévvel, amelynek katalógusbeli jelzője hamis:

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

Az ellenőrzés dátuma a mai nap dátuma UTC szerint. Ezen a gépen nincs Foundry Local, ezért
az elutasítás a NOT EXECUTED indok mellett jelenik meg. Ha egy álnév minden
katalógus-ellenőrzésen átmegy egy Foundry Local nélküli gépen, az eredmény NOT EXECUTED, ami
soha nem jelent hibát vagy letöltést:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python és az SDK

| Python | Telepített SDK | Eredmény |
|---|---|---|
| 3.11–3.14 | `foundry-local-sdk` 2.4.1 | Folytassa a katalógus ellenőrzésével. |
| 3.11–3.14 | Bármely más verzió | REJECTED, `sdk_outside_pin`. |
| 3.11–3.14 | Nincs | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 vagy újabb, illetve 3.11-nél régebbi | Bármi | REJECTED, `python_version_unsupported`. |

Rögzítse az SDK-t a lecke requirements fájljában az alábbiak szerint:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

A 2.4.1-es és 2.5.0-s kerékcsomag deklarálja a `Requires-Python: <3.15,>=3.11`-t. A
jelölő nélkül a Python 3.15-ön futó pip csendben a régi 1.2.x ágra vált (az 1.2.4-es verziót
találta) a hiba jelzése helyett. Ezzel a jelölővel a pip egyértelmű hibát ad. Soha ne futtassa a következőt:
`pip install foundry-local`: ez a név egy nem kapcsolódó, harmadik féltől származó helyőrző.
A szervezet által jóváhagyott csomagforrásból telepítsen. Az előzetes ellenőrzés
szigorúbb a pip `==`szabályánál: az előzetes, utólagos vagy helyi verzió, például a
`2.4.1+cpu` nem megengedett. `sdk_outside_pin`.

A rögzítés kiválasztásakor rögzített füsttesztek azt mutatták, hogy a hivatalos időjárási eszköz
folyamata helyesen válaszolt a `qwen2.5-0.5b` verzióval, az SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
és 2.4.1 verzióján, az SDK 2.5.0 viszont elutasította. A rögzítés módosítása előtt futtassa az
élő próbát.

### Élő próba

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

A következővel: `--live` és katalógusfájlok nélkül az álnév- és változatlisták a
telepített SDK-ból származnak. Mindkét katalógusfájl megléte esetén a fájlok biztosítják a katalógust, az SDK-t
pedig csak a próbához használjuk. `--cache-dir` a modell-gyorsítótárra irányítja az SDK-t.

- A változatnak már a helyi gyorsítótárban kell lennie. A gyorsítótárban nem szereplő változatot
  kihagyjuk (NOT EXECUTED eredménnyel, `probe_skipped`) és soha nem töltjük le.
- Egy csevegési lecke akkor sikeres, ha a válasz 1–40 szóból áll.
- Egy ügynökös lecke akkor sikeres, ha egy csak olvasásra jogosult eszközzel végigfut az oda-vissza hívás,
  `lookup_course_topic`: a modellnek meg kell hívnia az eszközt, a megfelelő nevet kell használnia, és
  érvényes argumentumokat kell megadnia, a keresésnek meg kell találnia a témát, a végső válasznak pedig
  fel kell használnia az eredményt.
- A próba hibaüzenetének szövegét 500 karakterre vágjuk. Helyi elérési utakat tartalmazhat, ezért
  megosztás előtt olvassa át.
- Az előzetes ellenőrzés soha nem hívja meg az SDK modellletöltést vagy
  végrehajtási szolgáltatók regisztrálását vagy webszolgáltatás elindítását végző függvényeit. A teszt meghiúsul, ha
  e nevek bármelyike megjelenik a kódban.
- Az élő útvonalat még nem futtattuk valódi SDK-val. Lásd a fájl végét.

### A helyi modellek életciklusa

Nem találtunk a Foundry Local életciklusára vagy kivezetési szabályzatára vonatkozó információt. A pull requestben rögzítse, hogy „nem találtunk értesítést”,
a dátummal és az ellenőrzött forrásokkal együtt, majd
ellenőrizze újra közzététel előtt és havonta. Az előzetes ellenőrzés ezt nem tudja elvégezni
Ön helyett. Csak azt tudja észlelni, ha egy álnév eltűnt a katalógusból (`alias_missing`).

A `phi-3` álnév a következő figyelmeztetést adja: `older_family`: az új
mintákban részesítse előnyben az újabb modellcsaládot. Ez frissességi preferencia, nem kivezetési értesítés, és a figyelmeztetés
soha nem módosítja a döntést.

## Szabályok és tesztjeik

Minden szabályhoz, NOT EXECUTED indokhoz és figyelmeztetéshez tartozik egy ilyen nevű teszt: `test_` és annak
kódja. A `tests/test_guards.py` védőteszt meghiúsul, ha ezek a táblázatok és a
kód nem egyezik.

### Életciklus-szabályok

| Szabály | Típus | Jelentés | Teszt |
|---|---|---|---|
| `inventory_incomplete` | nem ellenőrzött | Hiányzik a mintában használt útvonal, modell, hely vagy üzembehelyezési típus. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | nem ellenőrzött | A verzió üres, latest, default vagy auto, nem pedig a pontosan felülvizsgált verzió. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | kizárt | Az üzemelő példány feloldott verziója eltér a felülvizsgáltól. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | kizárt | A frissítési szabályzat másik verzióra állíthatja át az üzemelő példányt. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | nem ellenőrzött | Nincs rögzítve frissítési szabályzat. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | nem ellenőrzött | Nincs életciklus-rekord a modellhez és a verzióhoz. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | nem ellenőrzött | A rekordok másik helyre vonatkoznak, ezért ehhez a helyhez nincs bizonyíték. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | nem ellenőrzött | A rekordok másik üzembehelyezési típusra vonatkoznak, ezért ehhez a típushoz nincs bizonyíték. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | nem ellenőrzött | Két, azonos kombinációra vonatkozó rekordban eltérő szakasz vagy dátum szerepel. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | kizárt | A szakasz előzetes verzió. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | kizárt | A szakasz örökölt. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | kizárt | A szakasz kivezetés alatt áll, elavult vagy kivezetett. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | nem ellenőrzött | A szakasz nem általánosan elérhető, és az előzetes ellenőrzés nem ismeri (például Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | nem ellenőrzött | A kivezetés dátuma hiányzik vagy nem érvényes dátum. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | nem ellenőrzött | A nyugdíjazás dátuma hiányzik vagy nem érvényes dátum. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | kizárt | A kivezetés dátuma a határnapon vagy az előtt van (nem ellenőrzött, ha a dátum alsó korlát). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | kizárt | A nyugdíjazás dátuma a határnapon vagy az előtt van (nem ellenőrzött, ha a dátum alsó korlát). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | nem ellenőrzött | Alsó korlát csak nyilvános felhőben, nem finomhangolt modell esetén érvényes. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | nem ellenőrzött | Egy mérföldkőhöz nem tartozik olyan bizonyítékot tartalmazó szöveg, amely megadná a dátum forrását. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | nem ellenőrzött | A rekord nem sorol fel forrást. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | nem ellenőrzött | Hiányzik az UTC-ellenőrzés dátuma, nem érvényes dátum, vagy későbbi a referencia-dátumnál. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | nem ellenőrzött | Az ellenőrzés több mint egy naptári hónappal régebbi a referencia-dátumnál. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | kizárt, vagy nem ellenőrzött, ha a függőség | Egy rejtett függőség (osztályozó, eszközmodell, ügynökdefiníció, útválasztó) ugyanezeknek a szabályoknak nem felelt meg. | `LifecycleRuleTests.test_ineligible_dependency` |

### Életciklus: NOT EXECUTED

| Indok | Típus | Jelentés | Teszt |
|---|---|---|---|
| `no_inventory` | nem futott le | A leltár nem sorol fel közzétett mintát, ezért semmit sem ellenőriztünk. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | nem futott le | Nincsenek életciklus-rekordok, ezért semmi sem igazolható. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | nem futott le | Az életciklus-adatokat bejelentkezés nélkül exportálták; ezek nem bizonyítékok. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | nem futott le | Hiányzik egy adatfájl, nem UTF-8 kódolású JSON-fájl, vagy nem megfelelő a szerkezete. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local-szabályok

| Szabály | Típus | Jelentés | Teszt |
|---|---|---|---|
| `python_version_unsupported` | elutasítva | A Python verziója kívül esik a rögzített SDK 3.11–3.14-es tartományán. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | elutasítva | A telepített foundry-local-sdk verziója nem egyezik pontosan a rögzített kiadással. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | elutasítva | Az álnév nem szerepel a katalógusban. Más modellt nem helyettesítünk be. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | elutasítva | Az álnév rekordja vagy annak CPU-változata nem a Public forrásból származik. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | elutasítva | Hiányzik a licenc, vagy nem apache-2.0, illetve MIT licencű. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | elutasítva | Az álnévhez nem tartozik CPU-változat. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | elutasítva | A CPU-változat nem ad meg letöltési méretet. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | elutasítva | Az ügynökleckéhez eszközhívás szükséges, a katalógusjelző pedig hamis. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | elutasítva | Az ügynökleckéhez eszközhívás szükséges, de a katalógusban nincs jelző. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | elutasítva | A próba lefutott, és a modell nem ment át rajta, függetlenül a jelző értékétől. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NEM FUTTATVA

| Ok | Típus | Jelentés | Teszt |
|---|---|---|---|
| `sdk_not_installed` | nem futtatva | A foundry-local-sdk nincs telepítve, ezért a Foundry Local nem érhető el ezen a gépen. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | nem futtatva | Nem adtak meg katalógusadatokat. Add meg mindkét katalógusfájlt, vagy használd a --live kapcsolót. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | nem futtatva | Egy katalógusfájl hiányzik, nem UTF-8 kódolású JSON, vagy nem megfelelő a szerkezete. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | nem futtatva | Nem kértek élő próbát. Add meg a --live kapcsolót, és legyen gyorsítótárazva a változat. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | nem futtatva | A változat nincs a helyi modell-gyorsítótárban; ez az előzetes ellenőrzés soha nem tölt le semmit. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | nem futtatva | Az élő futtatókörnyezetet nem sikerült megnyitni. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: figyelmeztetések

| Figyelmeztetés | Típus | Jelentés | Teszt |
|---|---|---|---|
| `older_family` | figyelmeztetés | A phi-3 család régebbi; új mintákhoz érdemes újabb családot választani. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | figyelmeztetés | A próba befejeződött, de az SDK bezárása sikertelen volt. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Egyéb esetek és tesztjeik

| Eset | Teszt |
|---|---|
| Az igazoltan jogosult, mindkét későbbi mérföldkövet tartalmazó kombináció elfogadható | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| A határnapra eső mérföldkő elutasítást eredményez | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| A határnapot egy nappal követő alsó határ elfogadható | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Ha bármelyik mérföldkő az időablakba esik, a minta elutasításra kerül | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| A határnap a hónap végére korlátozódik | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` 2025-12-11-es verzió, kivezetése: 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` 2024-07-18-as verzió | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Olyan elavulás, amely csak lábjegyzetből derül ki | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Mindegyik elutasítási tesztadat a saját szabályát aktiválja | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| A már elavult értékelő elutasítja a mintát | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| A hitelesítés nélküli export NEM FUTTATVA | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Minden életciklus-eredmény nulla hálózati hívást jelez | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Egy csevegőlecke csak sikeres próba után fogadható el | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Egy ügynöklecke csak sikeres eszköz-körút után fogadható el | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| A Foundry Local nélküli gépen NEM FUTTATVA, és semmi nem nyílik meg | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Az élő futtatás nem nyúl egy nem gyorsítótárazott változathoz | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Tesztadatok

Minden tesztadat offline JSON, egy `description`. Egyik sem tartalmaz bérlőt,
előfizetést, üzembe helyezési nevet, kulcsot vagy végpontot.

| Tesztadat | Tartalom |
|---|---|
| `lifecycle/records.json` | Életciklus-rekordok. A `gpt-5.2`, `gpt-4o-mini` és `mistral-document-ai-2512` rekordok a regionális modell-listából és a kivezetési ütemtervből 2026-12-11-én kiolvasott értékeket tartalmazzák (az `gpt-5.2` elavulás alsó határ). Minden `example-*` rekord SZINTETIKUS. |
| `lifecycle/records_unauthenticated.json` | Bejelentkezés nélkül megkísérelt export. |
| `lifecycle/inventory_eligible.json` | SZINTETIKUS minták, amelyek 2026-12-11-én elfogadhatók. |
| `lifecycle/inventory_regression.json` | A három regressziós minta, mindegyik elutasítva 2026-12-11-én. |
| `lifecycle/inventory_rejections.json` | SZINTETIKUS minták, amelyek mindegyike egy-egy szabályt aktivál. |
| `lifecycle/inventory_empty.json` | Nincsenek minták: NEM FUTTATVA. |
| `foundry_local/aliases.json` | A `foundry model list -o json`formátuma: kilenc, valódi exportból átmásolt rekord és három SZINTETIKUS `example-*` rekord a forrásra, licencre és méretre vonatkozó szabályokhoz. |
| `foundry_local/variants.json` | A `foundry model list --variants -o json`formátuma, ugyanilyen valódi és SZINTETIKUS felosztással. |
| `foundry_local/environments.json` | Megnevezett Python- és SDK-kombinációk, többek között Python 3.15, valamint a 2.5.0 és 1.2.4 SDK-k. Ezek leírások, nem valódi értelmezők. |
| `foundry_local/probe_results.json` | A próbák eredményei tesztduplaként használva. A két hibát a 2.5.0 SDK-val rögzítették; a sikeres és a nem gyorsítótárazott állapotot mesterségesen állították elő. |

A leltárakban szereplő útvonalak helyőrzők, nem találhatók meg ebben a tárolóban.
A valódi rekordok dátumait 2026-12-11-én olvasták ki, ezért elavulnak: frissítsd
őket a forrásokból, mielőtt új döntéshez használnád őket.

## Amit nem ellenőriztünk

- Az élő Foundry Local-próbát még nem futtatták valódi SDK-val. A tesztek
  csak egy hamis SDK-n keresztül próbálják ki (`tests/_fake_sdk.py`).
- Nem ellenőriztük, hogy az SDK inicializálása vagy katalógusának listázása indít-e
  hálózati kéréseket. Tekints úgy a `--live` műveletre, mint amely hálózatot használhat.
- Az SDK katalógusának a `Public` forráshoz való megfeleltetése nincs ellenőrizve. Egy
  rögzített futtatásban az SDK 52 aliast listázott, míg a CLI 53-at, és nem szerepelt
  `deepseek-r1-1.5b`. Az élő katalógus ezt az aliast `alias_missing` értékként, a
  CLI-export pedig `no_cpu_variant`értékként jelzi. Mindkettőt elutasítják.
- A `az cognitiveservices model list` kimeneti formátuma és annak a parancsnak a kimenete, amely
  üzembe helyezéseket listáz, nincs ellenőrizve.
- A rögzített hibák a 2.5.0 SDK-val készültek, nem a rögzített 2.4.1-gyel. A
  `lookup_course_topic` próbát nem futtatták 2.4.1-gyel.
- Feltételezésünk szerint aliasonként egyetlen CPU-változat van: a listán szereplő első.
- Az időzóna-eltolás nélküli dátumot és időt UTC-ként értelmezzük.
- Az őrtesztek figyelmeztető jelzések, nem bizonyítékok. Importokat és neveket vizsgálnak, és
  nem bizonyítják, hogy egyik kódelérési út sem éri el a hálózatot.
- A teszteket csak Windows rendszeren futtatták, Python 3.10-től 3.15.2-ig. A Python 3.15-ös
  esetéhez a Foundry Local előzetes ellenőrzését leírt környezettel tesztelik,
  nem valódi 3.15-ös értelmezőn futó SDK-val, mivel a rögzített SDK nem
  támogatja a 3.15-öt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->