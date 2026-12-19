# Conexiunile modelelor: implementare nativă sau conexiune la un alt model?

> **Validat în timp real într-un proiect Foundry cu o implementare GlobalStandard gpt-5.4-mini, 2026-12-11**, doar pentru Partea B: scriptul de listare a rulat o dată în condiții reale. **Neverificat în timp real:** Partea A (ghidul instructorului și pașii din portal), o conexiune reală la proiect și Foundry User ca unic rol. Consultă [README.md](README.md) pentru întregul exercițiu suplimentar și sfârșitul acestui ghid pentru ce rămâne neverificat.

Bun venit! Fiecare laborator din acest folder trimite text către un **model** care rulează în cloud. Codul tău nu spune niciodată „folosește acest fișier de model”. El numește ceva ce există în proiectul tău Foundry, iar proiectul se ocupă de restul. Acest ghid explică cele două tipuri de nume pe care le poți folosi și te ajută să decizi care este sigur pentru o clasă.

Ghidul are două părți:

* **Partea A** este destinată *instructorului*: persoana care pregătește proiectul Foundry și decide ce modele poate folosi clasa.
* **Partea B** este destinată *cursantului*: un exercițiu scurt, **doar în citire** . Prezintă ce conține proiectul tău, astfel încât să poți deosebi cele două tipuri de nume. Nu modifică nimic.

Poți citi Partea B fără să parcurgi Partea A și nu trebuie să rulezi niciun script pentru a învăța din această pagină.

## Două moduri prin care un model ajunge în codul tău

Câțiva termeni folosiți în acest ghid:

| Termen | Ce înseamnă aici |
|---|---|
| **implementare** | o copie cu nume, gata de utilizare, a unui model din resursa Foundry a proiectului tău. Codul tău folosește *numele implementării*, ales de cineva, nu numele propriu al modelului |
| **conexiune** | o legătură stocată în proiectul tău către ceva extern, de exemplu un model deja implementat într-o altă resursă Foundry, într-o resursă Azure OpenAI sau în spatele unui gateway. Proiectul păstrează adresa și datele de autentificare, astfel încât codul tău să nu |
| **domeniu** | cine poate folosi o conexiune: un singur proiect (*domeniu de proiect*)sau toate proiectele din aceeași resursă (*domeniu de resursă*) |
| **serviciu de execuție** | serviciul care rulează efectiv modelul asociat unui nume |
| **gateway** | un serviciu din fața unuia sau mai multor servicii de execuție, care le oferă o singură adresă. Azure API Management este un exemplu |
| **alias** | un nume pe care un gateway îl atribuie unui model către care direcționează solicitările. În spatele unui alias, gateway-ul decide ce serviciu de execuție răspunde |
| **identitate gestionată** | o identitate pe care Azure o atribuie proiectului tău, astfel încât acesta să poată apela alte servicii Azure fără parolă sau cheie |
| **doar în citire** | citește informații și nu modifică nimic |

Acest exercițiu suplimentar prezintă două căi, una lângă alta:

| | Implementare nativă | Conexiune de proiect |
|---|---|---|
| Ce este | un model implementat în resursa Foundry a proiectului tău | o legătură către un model deja implementat în altă parte |
| Ce configurezi în `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Pentru un gateway, `<model-name>` este aliasul selectat pentru conexiune |
| `01_first_response.py` | caută implementarea (doar în citire), îi afișează modelul, versiunea și tipul de implementare, apoi pune o întrebare | afișează o notă, omite căutarea și pune totuși întrebarea. Dacă serviciul o refuză, scriptul se oprește și afișează răspunsul primit |
| `03_prompt_agent.py` și `04_agent_framework.py` | stochează numele în agent și îl citește înapoi: „folosește implementarea modelului «...»” | stochează referința și o citește înapoi: „folosește conexiunea de proiect «...»” (modelul „...”)" |
| Cine gestionează întregul ciclu de viață al modelului | proprietarul resursei tale Foundry | proprietarul destinației, care poate fi o altă persoană sau echipă |
| Ce se poate schimba fără să faci nimic | cota și data de retragere a modelului | acestea două, plus o cheie rotită, o permisiune retrasă, o implementare ștearsă sau un alias care indică acum spre alt model |

Learn numește a doua cale *model conectat* (anterior se numea *model conectat de administrator*). Există și alte tipuri de conexiuni, cum ar fi conexiunea la un serviciu de căutare, dar nu au legătură cu acest ghid.

## Partea A: Ghidul instructorului

Citește această parte înainte să le spui cursanților să folosească o conexiune. Dacă vrei doar calea nativă, treci la Partea B.

### A1. Începe cu implementarea nativă

Folosește o implementare nativă, cu excepția cazului în care ai un motiv să nu o faci. O conexiune justifică efortul suplimentar atunci când modelul de care ai nevoie este *deja* implementat în altă parte, de exemplu într-o resursă Azure OpenAI pe care organizația ta o folosește deja sau în spatele unui gateway controlat de organizația ta. O implementare nativă este mai simplă, iar tu îi controlezi întregul ciclu de viață.

### A2. Creează conexiunea (Numai pentru instructori)

**Un script pentru cursanți nu trebuie să creeze sau să modifice niciodată o conexiune**, iar un notebook folosit la curs nu trebuie să configureze niciodată infrastructură partajată. Conexiunile țin de persoanele care gestionează proiectul și destinația. Creează una în portalul Foundry (denumirile din meniu se schimbă, așadar urmează pagina Learn din Referințe dacă denumirile tale sunt diferite):

1. Conectează-te la <https://ai.azure.com> și asigură-te că este activată comutarea **New Foundry** .
2. Deschide proiectul și alege **Connections**. (**Models > Connections** afișează conexiunile modelelor.)
3. Alege **Add connection**, apoi **Model**.
4. Alege sursa. Pentru o clasă, **Microsoft Foundry**, **Azure OpenAI** și **AI Gateway** sunt sursele descrise în acest ghid. Sursa **OpenAI** (o adresă compatibilă cu OpenAI și o cheie) (o adresă compatibilă cu OpenAI plus o cheie) și sursa **Serverless Model (preview)** nu sunt opțiuni implicite aici.
5. Alege **domeniul minim**. Folosește *domeniul de proiect*, astfel încât numai proiectul clasei să poată folosi conexiunea. O conexiune cu *domeniu de resursă* este disponibilă tuturor proiectelor din acea resursă, care pot include și alte clase.
6. Selectează **numai modelele sau aliasurile de care are nevoie clasa.** Learn solicită „cel puțin un model sau alias care acceptă protocolul și instrumentele agentului tău”. Pentru acest exercițiu suplimentar, asta înseamnă protocolul Responses și apelarea instrumentelor (funcțiilor) .
7. Acordă identității gestionate a proiectului acces la destinație. Cere proprietarului destinației **rolul cu cele mai mici privilegii care permite numai apelarea modelului**, niciodată Owner sau Contributor. Pagina Learn nu specifică un rol pentru acest pas, așa că nici acest ghid nu o face.

Dacă poți alege, preferă Microsoft Entra ID (identitatea gestionată a proiectului) în locul unei chei. O cheie ocolește verificările de rol și este încă un secret de protejat. Dacă în conexiune este stocată o cheie, las-o acolo: nu o copia într-un script, într-un notebook, într-un fișier `.env` sau în acest depozit.

### A3. Decide dacă o accepți

Verifică fiecare rând. Dacă oricare verificare eșuează, **respinge conexiunea**.

| Verificare | Respinge dacă | Cum afli |
|---|---|---|
| Domeniu | este mai extins decât cel al clasei (o conexiune cu domeniu de resursă pe care o pot folosi și alte proiecte din resursă)sau se află într-un alt proiect decât cel al cursanților | portalul afișează domeniul. Deschide conexiunea din proiectul cursanților |
| Destinație | proiectul nu poate ajunge la destinație sau proprietarul destinației nu a acordat acces identității gestionate | solicitarea de test din A4 eșuează cu un răspuns de autentificare, permisiune sau resursă negăsită. Nu încerca să „remediezi” problema cu o cheie pe care nu ți-au dat-o |
| Protocol | modelul sau aliasul selectat nu acceptă protocolul **Responses** folosit de laboratoare sau nu acceptă apelarea instrumentelor | Verificarea proprie a Learn: trimite o solicitare simplă, apoi testează apelarea instrumentelor (A4). Pentru un gateway, adresa URL de bază se termină în `/openai/v1`, fără numele unei implementări în cale și fără `api-version` |
| Serviciu de execuție | nu poți afla modelul, versiunea și regiunea reale din spatele lui sau proprietarul nu va garanta disponibilitatea timp de cel puțin șase luni după curs | întreabă în scris proprietarul destinației. Un alias sau o cheie rotită poate schimba răspunsurile fără nicio modificare în proiectul tău |
| Direcționare | gateway-ul alege serviciul de execuție în locul tău (direcționare opacă) sau trece la alt model atunci când unul nu funcționează | cere regulile de direcționare. Dacă este posibil orice serviciu de execuție pe care nu-l poți verifica, respinge conexiunea |
| Evaluator | un **evaluator bazat pe model** (un model care evaluează răspunsurile altui model) pe care îl adaugi exercițiului de evaluare este el însuși accesat printr-o conexiune care nu trece aceste verificări | scorul acestui exercițiu suplimentar este calculat în Python simplu (potrivire exactă) și nu necesită evaluator. Dacă adaugi unul, trebuie să rămână disponibil în aceeași perioadă de șase luni ca modelul pe care îl evaluează |
| Caracteristici | un pas de laborator necesită memoria agentului, guardrails, Foundry IQ, optimizarea agenților, generarea de date sintetice, audio în timp real sau un model de decizie vizuală | Learn le enumeră ca nefiind acceptate de modelele conectate. Nu le include în activitățile clasei |

> **Faptul că o conexiune funcționează nu înseamnă că modelul este aprobat.** O conexiune arată că proiectul tău poate accesa ceva. Nu-ți spune ce model răspunde, dacă acel model va mai exista peste șase luni, cine plătește pentru el sau ce cotă se aplică. Acest ghid nu a verificat cum este facturat un model conectat, așa că întreabă proprietarul destinației.

### A4. Testează separat o solicitare și apoi instrumentul

Setează cele două variabile de mediu ca în [README.md](README.md), pasul 3, dar folosește referința conexiunii drept model:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Analizează rezultatul în două părți distincte:

1. **O solicitare.** Linia `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` arată că agentul a stocat referința ta și că proiectul i-a returnat-o. Următoarele linii afișează întrebarea etichetată, de exemplu `The agent answered 'setup', which counts as: setup`. Acesta este un răspuns la o singură solicitare prin conexiune.
2. **Contractul instrumentului.** Liniile `Tool call: lookup_lesson(...)` și `The answer contains the lesson path the tool returned: yes` arată că modelul a solicitat funcția, codul tău a verificat argumentele și a executat-o, iar modelul a folosit rezultatul. Un model poate răspunde la o solicitare simplă, dar să eșueze la apelarea instrumentelor, așa că aceasta este o verificare separată.

Dacă oricare dintre părți eșuează, conexiunea nu este pregătită pentru clasă. Scriptul trimite aproximativ trei solicitări către model. Learn sugerează și Agent Playground din portal pentru aceleași două verificări.

### A5. Dacă apare o problemă, oprește-te

Scripturile afișează un mesaj scurt și se opresc. Mesajul se încheie cu „Nu s-a încercat niciun alt model, nicio altă conexiune sau niciun alt punct final.” Procedează la fel: remediază conexiunea sau alege o altă cale aprobată și anunță cursanții. Nu face niciodată următoarele:

* direcționa un script către adresa proprie a serviciului de execuție, deoarece astfel ocolești gateway-ul și tot ce impune acesta;
* copia o cheie de la destinație într-un script, notebook sau variabilă de mediu;
* transmite tokenul de conectare al unui cursant unui model conectat sau unui gateway (Learn avertizează în legătură cu instrumentele care acționează în numele unui utilizator, iar niciunul dintre scripturile de aici nu face asta);
* permite codului să încerce pe ascuns un alt model atunci când unul nu funcționează.

Nu s-a verificat ce returnează serviciul real pentru o conexiune ștearsă sau inaccesibilă. Scripturile răspund la codurile 400, 401, 403, 404 și 429 cu un indiciu specific, iar pentru orice alt cod de stare HTTP afișează „Serviciul a răspuns cu HTTP ...” și aceeași propoziție de încheiere.

### A6. Gateway-uri și utilizarea propriului model: numai extensii pentru instructori

Un gateway sau **utilizarea propriului model** (folosirea unui model găzduit de altcineva)nu face parte din traseul cursantului. Dacă adaugi unul:

* **Verifică fiecare serviciu de execuție** pe care îl poate folosi gateway-ul: modelul, versiunea și regiunea sa, dacă acceptă protocolul Responses și dacă acceptă apelarea instrumentelor. Respinge direcționarea opacă, comutarea automată și orice alias pe care nu-l poți asocia unui serviciu de execuție cu nume cunoscut.
* Trimite adresa completă de execuție a gateway-ului, niciodată pe cea a serviciului de execuție. Pentru Responses, Learn spune să folosești o adresă URL de bază care se termină în `/openai/v1`, fără numele implementării în cale și fără `api-version`.
* Nu include conexiunile **Serverless Model** , aflate în previzualizare, în activitățile clasei decât dacă echipa ta a acceptat acest risc.
* Nu construi pași de laborator pe o caracteristică pe care modelele conectate nu o acceptă (consultă ultimul rând din A3).

### A7. Ce să notezi

Păstrează o evidență scurtă **în afara depozitului**: data și numele proiectului (nu punctul său final), numele, sursa și domeniul conexiunii, proprietarul destinației, modelul, versiunea și regiunea serviciului de execuție *conform informațiilor proprietarului*, data de retragere, protocolul testat, rezultatul `03_prompt_agent.py`și ce nu ai verificat. Nu nota niciodată chei, tokenuri, puncte finale, ID-uri de locatar sau de abonament ori mesaje reale ale cursanților.

## Partea B: Exercițiu pentru cursanți (Doar în citire)

În acest exercițiu, enumeri ce conține proiectul tău și identifici care modele sunt *native* și care sunt accesate printr-o *conexiune*. Ai nevoie de configurarea din [README.md](README.md), pașii 1–3 (pachetele, autentificarea și variabilele de mediu). Acest script doar citește `FOUNDRY_PROJECT_ENDPOINT`, așa că funcționează chiar înainte să alegi o implementare.

### B1. Salvează scriptul

Salvați acest fișier ca `list_models.py` în acest folder, lângă `foundry_common.py`:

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

Ce face scriptul, pe scurt: se autentifică folosind `DefaultAzureCredential` (propria `az login` sesiune), deschide proiectul și face două **de citire** solicitări, una pentru implementări și una pentru conexiuni. Fiecare listă se află în propriul `try`, așa că, dacă nu aveți permisiunea de a accesa una dintre liste, o puteți vedea totuși pe cealaltă. Afișează numele și tipurile conexiunilor și *nimic altceva despre acestea*: adresa, acreditările și metadatele unei conexiuni pot conține secrete, iar scriptul nu solicită niciodată serviciului acreditări.

Am rulat acest script o dată împotriva unui proiect real. A trimis două `GET` solicitări și a afișat ambele liste. Testele offline îl rulează și împotriva unui serviciu simulat și verifică dacă trimite doar `GET` solicitări și nu afișează niciodată vreun secret.

### B2. Rulați-l

```powershell
python list_models.py
```

Rezultatul de mai jos provine de la simularea offline din `tests/`. Numele sunt inventate pentru test și nu provin dintr-un proiect real. În rularea noastră live, lista reală avea aceleași coloane: o implementare nativă cu modelul, versiunea și `GlobalStandard` tipul acesteia, iar lista de conexiuni era goală.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Citiți rezultatul

* **nume** este ceea ce codul dvs. introduce în `FOUNDRY_MODEL_DEPLOYMENT` pentru o implementare nativă.
* **model** și **versiune** sunt ceea ce proiectul dvs. indică drept elemente aflate în spatele acelui nume. `not reported` înseamnă că proiectul nu a precizat, ceea ce nu este același lucru cu „nimic”.
* **tipul implementării** indică modul în care este găzduită și facturată implementarea. `Standard` și `GlobalStandard` sunt exemple.
* **conexiune** este `none (native)` pentru o implementare nativă. Un nume înseamnă că implementarea provine prin acea conexiune.
* **Conexiunile** afișează doar un nume și un tip. Lista nu arată ce modele expune o conexiune. Întrebați instructorul sau deschideți **Modele > Conexiuni** în portal.

Două rezultate sunt valide și nu sunt erori:

* `could not list: Sign-in or permission problem ...` înseamnă că este posibil ca rolul dvs. să nu aibă permisiunea de a citi lista respectivă. Scrieți „nepermis” în tabelul de mai jos și continuați. (Ambele liste au funcționat în rularea noastră live, dar contul avea roluri mai largi decât Foundry User, așadar NU S-A VERIFICAT ce roluri pot enumera implementările sau conexiunile.)
* O listă de conexiuni goală înseamnă că proiectul dvs. nu are conexiuni.

Fiecare eroare de serviciu explicată de aceste scripturi se încheie cu propoziția `No other model, connection or endpoint was tried.` Unele dintre aceste mesaje menționează `FOUNDRY_MODEL_DEPLOYMENT`, pe care acest script nu îl folosește. Ignorați acea parte aici.

### B4. Completați tabelul și răspundeți

Copiați acest tabel și completați câte un rând pentru fiecare implementare observată:

| Nume | Nativă sau conectată? | Ce aș introduce în `FOUNDRY_MODEL_DEPLOYMENT` | Cine deține modelul? |
|---|---|---|---|
| | | | |

Apoi răspundeți cu propriile cuvinte:

1. Care implementări sunt native și cum vă puteți da seama?
2. Numele vreunei implementări indică o conexiune? Ce vă spune asta despre locul în care rulează modelul acesteia?
3. Pentru fiecare dintre cele două căi, ce șir exact ați seta în `FOUNDRY_MODEL_DEPLOYMENT`și de unde ați obține fiecare parte?
4. Cine deține modelul din spatele unei conexiuni? Numiți două lucruri pe care proprietarul le-ar putea face fără ca dvs. să observați din partea dvs.

### B5. Faceți o predicție, nu rulați

Setați `FOUNDRY_MODEL_DEPLOYMENT` la o referință de conexiune și apoi rulați `01_first_response.py`. Ce afișează scriptul *înainte* să trimită solicitarea? Ce solicitare **nu** trimite? Ce se întâmplă dacă serviciul refuză referința? Notați-vă predicția, apoi verificați-o în cheia de răspunsuri.

### Cheia de răspunsuri pentru instructori

| Întrebare | Răspuns |
|---|---|
| B4.1 | Rândurile în care coloana conexiunii indică `none (native)` |
| B4.2 | O conexiune denumită înseamnă că implementarea provine prin acea conexiune, așadar modelul rulează la destinație, nu în resursa dvs. Un rezultat gol nu dovedește nimic: nu am verificat că serviciul listează modelele conectate în acest fel |
| B4.3 | Nativă: `<your-deployment-name>`. Conexiune: `<connection-name>/<model-name>`. Numele modelului sau aliasul gateway-ului se obține de la instructor ori din **Modele > Conexiuni** în portal, deoarece lista nu îl afișează |
| B4.4 | Proprietarul destinației. Ar putea șterge implementarea, schimba o cheie, revoca accesul proiectului, muta un alias la alt model sau retrage modelul. O solicitare refuzată apare ca eroare, dar un alias care indică în tăcere un alt model nu, motiv pentru care A3 cere backend-ul în scris |
| B5 | Afișează nota „`FOUNDRY_MODEL_DEPLOYMENT` pare a fi o conexiune de proiect ('<connection-name>/<model-name>'), nu un nume de implementare, așadar acest script nu îl caută ...”. Trimite **nicio** căutare de implementare. Apoi trimite promptul folosind referința drept model. Dacă serviciul o refuză, scriptul afișează eroarea explicată și se oprește, precizând că nu a fost încercat niciun alt model, nicio altă conexiune sau niciun alt endpoint. În rularea noastră live, o referință inventată a fost refuzată cu HTTP 400 (conexiune negăsită), ceea ce arată că serviciul interpretează partea dinaintea barei oblice ca numele unei conexiuni. O conexiune reală nu a fost testată |

## Ce nu a verificat acest ghid

| Neverificat | De ce contează |
|---|---|
| Că ruta Responses de la endpointul proiectului acceptă o referință reală la `<connection-name>/<model-name>` atunci când o apelați direct (`01_first_response.py`) | proiectul nostru nu avea nicio conexiune. O referință inventată a fost interpretată ca nume de conexiune și refuzată (HTTP 400), atât pe această rută directă, cât și la invocarea unui agent (`03_prompt_agent.py`). `03_prompt_agent.py` și `04_agent_framework.py` stochează referința într-un agent, utilizarea documentată |
| Că o implementare care provine printr-o conexiune raportează numele conexiunii în listă | SDK-ul are un câmp `connection_name` , dar lista reală pe care am văzut-o nu conținea nicio implementare conectată |
| Codul de stare real pentru o conexiune ștearsă sau inaccesibilă | o conexiune inventată a dat HTTP 400. Pentru o conexiune reală care a fost ștearsă sau nu poate fi accesată, scripturile gestionează situația în siguranță, dar indiciul exact poate fi diferit |
| Ce roluri pot enumera implementările și conexiunile | Partea B poate afișa `could not list` |
| Cum se facturează utilizarea unui model conectat și ce cotă se aplică | întrebați proprietarul destinației |
| Ce rol trebuie să acorde destinația identității gestionate a proiectului | pagina Learn nu specifică niciunul |

## Referințe

* [Modele conectate pentru agenți (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Controlul accesului bazat pe roluri pentru Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Calendarul retragerii modelelor (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Ce SDK și endpoint să utilizați (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Înapoi la README-ul suplimentului](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->