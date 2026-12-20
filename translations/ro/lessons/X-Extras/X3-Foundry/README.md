# Folosește Microsoft Foundry în cloud (Supliment opțional)

> **Validat în timp real cu un proiect Foundry care folosește o implementare GlobalStandard gpt-5.4-mini, 2026-12-11**, folosind doar o implementare nativă. **Neverificat în timp real:** conexiunile la proiecte, alte modele, Foundry User ca unic rol, limitele HTTP 429, argumentele malformate ale instrumentelor și orice sistem în afară de Windows cu Python 3.13 (consultă [Ce am testat și ce nu](#what-we-tested-and-what-we-did-not)).
>
> **Acest supliment necesită un abonament Azure și poate costa bani** (consultă [Costuri](#cost)). Dacă nu ai un abonament, începe cu [Foundry Local](../X2-FoundryLocal/README.md), care rulează un model pe propriul computer, fără cont.

Bun venit! În cea mai mare parte a cursului, codul rulează pe propriul computer. Acest supliment opțional arată ce se schimbă când modelul rulează în **cloud**, în cadrul unui **proiect Microsoft Foundry** pe care îl deții tu sau instructorul tău. Vei trimite o primă solicitare, vei afla cum ajung modelele la un proiect, vei crea și apela un mic **agent de prompt**, apoi vei rula aceleași 20 de întrebări de etichetare prin două rute ale **Microsoft Agent Framework**, ca să le poți compara folosind o singură rubrică fixă.

Niciuna dintre celelalte lecții nu depinde de aceasta, așa că o poți omite acum și poți reveni oricând dorești.

| Partea | Fișier | Ce faci |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Află ce model se află în spatele numelui implementării tale, apoi trimite un prompt scurt, fictiv |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Află cele două moduri în care un model ajunge la un proiect și enumeră ce conține proiectul tău (doar în citire) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Creează un agent de prompt cu versiune și nume temporar, apelează-l și șterge-l |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Rulează aceleași întrebări și aceeași rubrică prin două rute Agent Framework și compară rezultatele |
| 5 (opțională) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Rulează aceleași întrebări cu și fără o mică **competență de agent**, doar text și vezi când o încarcă modelul |

## Ce vei învăța

* Ce sunt un proiect Foundry, un punct final de proiect și o implementare de model
* Cum să te autentifici cu Microsoft Entra ID în locul unei chei API și de ce rol ai nevoie
* Cum să trimiți o solicitare către Responses API cu Azure AI Projects SDK și cum să verifici ce model se află de fapt în spatele unui nume de implementare
* Diferența dintre o implementare nativă și o conexiune de proiect la un model dintr-o altă resursă
* Cum să creezi, să apelezi și să ștergi un agent de prompt cu versiune
* Prin ce diferă un agent deținut de aplicație de unul gestionat de serviciu, folosind aceeași sarcină și aceeași rubrică
* Cum să evaluezi răspunsurile cu o rubrică fixă, să raportezi numitorul și să verifici manual o eroare
* Ce este o competență de agent, cum ajunge la un model pas cu pas și cum să verifici o competență înainte de a avea încredere în ea (partea opțională 5)
* Cât pot costa o primă solicitare, o execuție de agent și o lecție completă, înainte să le rulezi

## Ce este Microsoft Foundry?

**Microsoft Foundry** este platforma cloud Microsoft pentru crearea de aplicații și agenți AI. Îți organizezi munca într-un **proiect**. Un proiect conține **implementările tale de modele**, agenții tăi și conexiunile la alte resurse și are o singură adresă web, numită **punctul final al proiectului**. Codul tău se autentifică prin **Microsoft Entra ID**, serviciul de autentificare care îți protejează contul Azure, iar serviciul stabilește ce poate face contul tău prin intermediul unui **rol**.

Câțiva termeni folosiți în acest supliment:

| Termen | Ce înseamnă aici |
|---|---|
| proiect Foundry | un spațiu de lucru din abonamentul tău Azure care conține implementările, agenții și conexiunile tale |
| punctul final al proiectului | adresa web a proiectului tău, în formatul `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Nu este un secret, dar nu o publica |
| implementare de model | o instanță denumită a unui model pe care proiectul tău o poate apela. Cel care o creează îi alege numele, așadar numele implementării este o poreclă, nu o dovadă a modelului folosit |
| Responses API | formatul de solicitare folosit de scripturi pentru a trimite un prompt și a primi un răspuns. La un punct final de proiect, este compatibil cu OpenAI Responses API |
| Microsoft Entra ID | serviciul de autentificare Microsoft. Te autentifici o dată cu `az login`, iar scripturile reutilizează acea autentificare. Nu se folosește nicio cheie API |
| rol | un set de permisiuni în Azure. Rolul cu cele mai puține privilegii pentru acest supliment este **Foundry User** (consultă [Rolul de care ai nevoie](#the-role-you-need-foundry-user)) |
| token | o mică bucată de text, aproximativ un cuvânt scurt sau o parte dintr-un cuvânt. Modelele citesc și scriu tokenuri, iar serviciul facturează de obicei per token |
| agent de prompt | un model, instrucțiuni și instrumente opționale, salvate în proiectul tău sub un nume și un număr de versiune |
| instrument | o funcție obișnuită pe care modelul o poate *solicita* codului tău să o execute. Aici, este o căutare cu acces doar în citire într-o lecție a cursului |
| Microsoft Agent Framework | biblioteca open-source Microsoft pentru crearea de agenți în Python și .NET. Acest supliment folosește pachetul Python |

Denumirea Foundry s-a schimbat de-a lungul timpului. Paginile și capturile de ecran mai vechi pot afișa *Azure AI Foundry* sau *Azure AI Studio*, iar rolurile au fost redenumite și ele. Portalul Foundry are o **opțiune Noua experiență Foundry** comută pe aceasta, deoarece pașii de mai jos se referă la noul portal.

## Foundry Local sau un proiect Foundry găzduit?

Ambele variante folosesc cuvântul *Foundry*, dar sunt lucruri diferite. Foundry Local rulează un model pe computerul tău. Un proiect Foundry găzduit rulează modelul în cloud.

| | Foundry Local ([celălalt supliment](../X2-FoundryLocal/README.md)) | Proiect Foundry găzduit (acest supliment) |
|---|---|---|
| Unde rulează modelul | pe propriul computer | în cloud, în regiunea Azure a implementării tale |
| De ce ai nevoie | fără cont, cheie sau plată | un abonament Azure, un proiect Foundry, o implementare de model și un rol |
| Cost | nimic pentru serviciu. Folosește procesorul și discul computerului tău | de obicei se facturează per token, așa că fiecare execuție costă ceva |
| Autentificare | niciuna | Microsoft Entra ID (`az login`) |
| Ce model | cel pe care îl alegi și îl descarci | cel din spatele numelui implementării tale. Numele nu identifică modelul, așa că scriptul 01 îl citește pentru a-l afla |
| Unde ajunge textul tău | prompturile și răspunsurile sunt procesate pe computerul tău | prompturile tale sunt trimise serviciului. Folosește doar date fictive sau pentru care ai consimțământul necesar |
| Cine menține modelul disponibil | tu, ca fișier pe discul tău | serviciul și proprietarul implementării. Modelele sunt retrase conform unui calendar publicat |
| Ce poate merge prost | o descărcare mare, un computer lent | probleme de autentificare sau de rol, limite de cotă (HTTP 429), o implementare lipsă sau retrasă, o factură neașteptată |
| Potrivit pentru | învățare fără cont | un proiect comun pentru curs, agenți pe care un serviciu îi stochează pentru tine și exersarea obiceiurilor necesare proiectelor reale |

Dacă toate acestea sunt noi pentru tine, parcurge mai întâi suplimentul [Foundry Local](../X2-FoundryLocal/README.md) . Este primul pas: nu necesită abonament și te învață conceptele de evaluare reutilizate în acest supliment.

Un model găzduit poate fi apelat și direct prin adresa resursei Azure care îl conține, fără un proiect. Această variantă nu oferă agenți, evaluări sau instrumente ale platformei Foundry, așa că acest supliment nu o folosește și nu am testat-o.

## Cine deține ce?

Scriptul 01 este cel mai simplu caz: codul tău trimite un prompt direct către o implementare din proiectul tău și nu se salvează nimic în afară de răspuns (consultă [Costuri](#cost)). Scripturile 03 și 04 adaugă *agenți*, iar termenul *agent* poate avea două sensuri diferite. Citește acest tabel înainte de a rula scriptul 04:

| | Ruta 1: deținută de aplicație (`Agent` + `FoundryChatClient`) | Ruta 2: gestionată de serviciu (`FoundryAgent`) |
|---|---|---|
| Ce este | un `Agent` obiect care există în procesul Python și apelează implementarea ta | un client pentru un agent stocat în proiectul tău și asociat unui nume și unui număr de versiune |
| Cine deține instrucțiunile și rubrica | scriptul tău | versiunea agentului stocată (scriptul 04 creează unul temporar folosind același text) |
| Cine declară instrumentul | scriptul tău | versiunea agentului stocată |
| Cine execută funcția | scriptul tău | scriptul tău. Serviciul nu o execută niciodată `lookup_lesson`; îi cere codului tău să o execute |
| Ce model | implementarea numită în `FOUNDRY_MODEL_DEPLOYMENT` | model (sau conexiunea) stocată în versiunea agentului. Agent Framework nu primește nicio setare de model pentru această rută |
| Ce se stochează în proiectul tău | răspunsurile, păstrate implicit timp de 30 de zile | agentul și versiunile sale, plus răspunsurile |
| Ce trebuie să cureți | nimic din ce ai creat manual | agentul temporar. Scripturile îl șterg într-un bloc `finally` finally |
| Pentru ce plătești | tokenurile modelului | tokenurile modelului (o execuție de agent este facturată pentru apelurile modelului, plus orice instrumente; acest supliment nu folosește niciun instrument pe partea serviciului) |

* **Fiecare întrebare începe de la zero** în ambele rute. În cadrul unei întrebări, solicitarea de continuare de după apelul unui instrument face referire la răspunsul anterior prin ID-ul acestuia: ambele rute trimit `previous_response_id` pentru acea solicitare de continuare. Rularea noastră în timp real a confirmat că un serviciu real acceptă această continuare în scriptul 03 și în ambele rute ale scriptului 04.
* Un `Agent` din procesul tău Python nu este **un** agent găzduit de Foundry. Implementarea unui agent găzduit și crearea unor sisteme cu mai mulți agenți nu fac parte din acest supliment.
* Scripturile nu folosesc vechiul API Assistants (threads and runs) și nicio funcționalitate disponibilă doar în versiunea preliminară.

## Înainte de a începe

În cadrul unui curs, instructorul pregătește de obicei proiectul, implementarea și rolul. Dacă lucrezi pe cont propriu, [ghidul de pornire rapidă Microsoft pentru configurarea resurselor Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) îți arată cum.

| De ce ai nevoie | Detalii |
|---|---|
| Un abonament Azure | al tău, al școlii tale sau al instructorului tău. Acest supliment poate costa bani, așa că citește mai întâi [Costuri](#cost) mai întâi |
| Un proiect Foundry | creat în portalul Foundry de la [ai.azure.com](https://ai.azure.com) cu opțiunea **Noua experiență Foundry** activată. Ai nevoie de punctul final al proiectului |
| O implementare de model în acel proiect | o implementare al cărei model acceptă Responses API și apelarea instrumentelor, într-o regiune în care ai cotă disponibilă. Acest supliment nu recomandă un model: întreabă-ți instructorul ce implementare să folosești. Ar trebui să rămână disponibilă cel puțin șase luni după curs, așa că verifică data retragerii |
| Autentificare Microsoft Entra | Azure CLI, cu autentificarea efectuată prin `az login` ([instalează-l](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Un rol | **Foundry User** pentru proiectul tău sau resursa Foundry aferentă (vezi mai jos) |
| Python | 3.11 până la 3.14. În afara acestui interval, scripturile se opresc și afișează un mesaj. Rularea noastră în timp real a folosit Python 3.13.14 pe Windows. Testele noastre offline trec pe Windows cu Python 3.11, 3.12, 3.13 și 3.14 |
| Spațiu pe disc | aproximativ 110 MB pentru pachetele Python |
| Durată | măsurată o singură dată pe Windows, deci nu este o garanție: scriptul 01 a durat aproximativ 10 secunde, iar scriptul 03 aproximativ 24 (crearea agentului a durat aproximativ 11 dintre acestea), scriptul 04 cu `--limit 5` aproximativ 36, iar scriptul 04 complet aproximativ 78. Autentificarea poate adăuga aproximativ o secundă, în timp ce biblioteca de autentificare încearcă alte surse de acreditări înainte de a folosi sesiunea ta `az login` . Prima pornire a fiecărui script poate dura mai mult, deoarece Python încarcă pachete mari (30 până la 60 de secunde în unele dintre rulările noastre offline, pe un computer Windows ocupat) |

Dacă nu ai configurat încă Python pentru curs, începe cu [Cum să rulezi codul](../../0-course-setup/how-to-run.md).

### Rolul de care ai nevoie: Foundry User

**Foundry User** este rolul cu cele mai puține privilegii recomandat de Microsoft Learn persoanelor care creează și testează agenți și folosesc modele implementate. Cere acest rol, nu Owner sau Contributor. **Nu am verificat dacă Foundry User este suficient (NEVERIFICAT):** contul folosit pentru rularea noastră în timp real avea și roluri mai largi, așa că rularea nu demonstrează ce poate face doar Foundry User.

* **Nume:** Foundry User se numea **Azure AI User** până când Microsoft a redenumit rolurile Foundry. Permisiunile nu s-au schimbat. Paginile mai vechi și unele locuri din portal pot afișa încă numele vechi, pe măsură ce redenumirea este implementată.
* **Domeniu:** Pagina rolurilor Microsoft spune să-l atribuiți la nivelul **resursei Foundry**, iar prezentarea generală a SDK-ului spune la nivelul **proiectului Foundry**. Solicitați acest rol la nivel de proiect, iar dacă autentificarea sau apelurile tot eșuează, solicitați-l la nivel de resursă. Nu am verificat care domeniu este suficient pentru fiecare apel din acest material suplimentar.
* **Ce nu poate face:** să creeze proiecte sau conturi, să gestioneze implementările de modele sau să publice agenți. Acest material suplimentar nu are nevoie de niciuna dintre acestea.
* **Căutările doar pentru citire:** scripturile 01 și 04 citesc detaliile implementării dvs., iar partea 2 listează implementările și conexiunile. Aceste căutări au funcționat în testarea noastră reală, dar contul avea roluri mai ample, așa că nu am verificat dacă Foundry User singur permite citirea acestora. Dacă o căutare este refuzată, scriptul spune că identitatea modelului este `UNVERIFIED` și continuă cu implementarea pe care ați numit-o. Nu trece niciodată la alta.
* **Cine acordă rolul:** un proprietar al proiectului sau al resursei. În portalul Foundry, un proprietar deschide **Gestionare**, apoi **Detaliile proiectului**, apoi **Utilizatori**, apoi **Adăugare utilizator**.
* **În scripturi:** Microsoft Learn recomandă folosirea ID-ului definiției rolului în locul numelui acestuia, pe măsură ce se lansează redenumirea. Acest material suplimentar nu atribuie roluri în cod, deci nu are nevoie de niciunul dintre ele.

Scripturile nu folosesc niciodată o cheie API. Cheile ocolesc verificările rolurilor, așa că folosim numai Microsoft Entra ID. Pagina [rolului](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) conține detaliile.

### Regiune și cotă

O implementare se află într-o singură regiune Azure, iar nu toate modelele sunt disponibile în fiecare regiune. Fiecare implementare consumă dintr-o **cotă**: o limită stabilită pentru fiecare abonament, regiune și model, măsurată în tokenuri pe minut. Dacă mulți cursanți folosesc aceeași implementare sau rulați scriptul 04 de mai multe ori la rând, serviciul poate răspunde cu **HTTP 429** (prea multe solicitări). Scriptul afișează apoi „Limită de rată sau de cotă (HTTP 429)”. Așteptați un minut și rulați din nou sau solicitați instructorului o cotă mai mare. Pentru o rulare mai mică, folosiți `python 04_agent_framework.py --limit 5`. Vizualizarea cotei poate necesita un alt rol, așa că întrebați instructorul.

Citiți mai multe în paginile Microsoft despre [cote](https://learn.microsoft.com/azure/foundry/how-to/quota) și [disponibilitatea regiunilor](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Costuri

> **Rularea acestor scripturi nu este gratuită.** Am măsurat o singură dată numărul de solicitări și de tokenuri, într-o rulare reală, dar nu menționăm prețuri și nu vă putem spune cât a costat în bani. Folosiți această secțiune pentru a estima costul înainte de a rula ceva.

* Tipurile standard de implementare sunt facturate **per token**: pentru tokenurile din solicitare plus tokenurile din răspuns. Un tip de implementare *cu capacitate rezervată* este facturat la oră pentru capacitatea rezervată, indiferent dacă gestionează sau nu solicitări. Scriptul 01 afișează tipul implementării dvs.
* O rulare a unui agent este facturată pentru apelurile sale către model, plus orice instrumente executate de serviciu. Acest material suplimentar nu folosește niciun instrument de pe partea serviciului.
* Nu menționăm prețuri, deoarece acestea depind de model, regiune și tipul implementării. Folosiți [ghidul Microsoft de estimare a costurilor](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) împreună cu propria listă de prețuri.

| Script | Solicitări trimise (cel puțin) | Dintre acestea, apeluri către model (cel puțin) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| lista din partea 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (toate cele 20 de întrebări) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (toate cele 20 de întrebări) | 41 | 40 |

*Solicitările* includ căutările doar pentru citire și apelurile de creare și ștergere a unui agent. *Apelurile către model* sunt solicitările Responses care folosesc tokenuri. Numerele sunt **minime**: ele presupun că modelul apelează instrumentul o dată pentru întrebarea despre instrument și niciodată pentru o întrebare de etichetare. Dacă îl apelează mai des, scriptul trimite mai multe solicitări, până la o limită fixă. În testarea noastră reală, scriptul 04 complet a trimis 49 de solicitări, dintre care 45 au fost apeluri către model, deoarece în Ruta 2 modelul a apelat instrumentul pentru o întrebare de etichetare. Pentru scriptul 05, minimul este o căutare a implementării plus un apel către model pentru fiecare întrebare, în fiecare dintre cele două rulări. De fiecare dată când modelul încarcă skill-ul sau citește unul dintre fișierele sale, rularea B trimite încă un apel către model (până la 3 în plus pentru fiecare întrebare), iar fiecare dintre aceste apeluri repetă textul skill-ului, astfel că numărul de tokenuri de intrare crește. În singura noastră rulare reală, `--limit 5` a efectuat 13 apeluri către model (5 în rularea A și 8 în rularea B), iar rularea B a citit 6.706 tokenuri de intrare, față de 624 în rularea A.

O rulare completă a scriptului 04 folosește aproximativ 10.000–15.000 de tokenuri. Este o estimare aproximativă, bazată pe dimensiunea solicitărilor. În singura noastră rulare reală am măsurat aproximativ 12.400 de tokenuri, pentru ambele rute împreună. Scriptul 04 afișează totalurile reale la final.

* Este posibil să dureze între 8 și 24 de ore până când datele privind costurile apar în Azure. Un buget în Azure Cost Management trimite alerte, dar nu oprește cheltuielile. Consultați [Gestionarea costurilor](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Ștergeți ceea ce nu mai aveți nevoie (consultați [Pasul 9](#step-9-clean-up)).

## Pași

Executați fiecare comandă din acest dosar (`lessons/X-Extras/X3-Foundry`), în aceeași fereastră de terminal.

### Pasul 1: Creați un mediu virtual și instalați pachetele

Un **mediu virtual** este un dosar privat cu pachete Python. Folosirea unuia ține aceste pachete separate de `ai4beg` mediul cursului.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS sau Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` fixează versiunile exacte pe care le-am testat. Există versiuni mai noi, pe care nu le-am testat. Dacă faceți upgrade, rulați mai întâi testele offline (consultați [Rularea testelor offline](#run-the-offline-tests)).

### Pasul 2: Conectați-vă

```text
az login
```

Se deschide o fereastră de browser. Alegeți contul care are rolul **Foundry User** Dacă aparțineți mai multor entități găzduite (organizații), adăugați `--tenant <your-tenant-id>` pentru a o alege pe cea corectă.

Scripturile folosesc `DefaultAzureCredential`, care caută o sesiune de autentificare pe computerul dvs., inclusiv sesiunea `az login` . Încearcă mai multe surse, în ordine, iar prima este un set de `AZURE_` variabile de mediu. Dacă ați configurat astfel de variabile pentru alte activități, este posibil să vă conecteze ca acea identitate. Dacă o eroare de permisiune vă surprinde, eliminați aceste variabile din acest terminal și rulați `az account show` pentru a vedea ce cont `az login` este folosit.

### Pasul 3: Configurați două variabile de mediu

O **variabilă de mediu** este o setare cu nume pe care terminalul o transmite programelor pornite din acesta. Scripturile își citesc setările din următoarele două variabile:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS sau Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Înlocuiți fiecare substituent, inclusiv parantezele unghiulare.

* **`FOUNDRY_PROJECT_ENDPOINT`:** deschideți [ai.azure.com](https://ai.azure.com) cu comutatorul **New Foundry** activat, selectați proiectul și copiați punctul final al proiectului din pagina de întâmpinare a proiectului. Unele pagini numesc acea pagină *Acasă* sau *Prezentare generală*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** numele *implementării* nu numele modelului. Căutați în **Build**, apoi **Models** (pe unele pagini apare **Build**, apoi **Deployments**). Denumirile meniurilor se schimbă, așa că, dacă nu le găsiți, întrebați instructorul.

Acestea sunt singurele două setări citite de scripturi. Biblioteca de autentificare citește și propriile `AZURE_` variabile (consultați Pasul 2). Scripturile nu citesc niciun fișier `.env` , iar niciuna dintre setări nu are o valoare implicită. Acest lucru este intenționat: un script nu poate folosi niciodată un model pe care nu l-ați ales. Dacă lipsește o setare, scriptul se oprește și vă anunță. Nu introduceți chei în aceste variabile și nu le includeți într-un commit. Trebuie să le configurați din nou în fiecare fereastră nouă de terminal.

### Pasul 4: Trimiteți primul răspuns

```text
python 01_first_response.py
```

Scriptul face două lucruri:

1. Caută **implementarea dvs.** și afișează ce indică proiectul că se află în spatele numelui: editorul, modelul, versiunea acestuia, tipul implementării și capabilitățile. Numele unei implementări este doar o poreclă, așa că citiți acest raport înainte de a avea încredere în vreun răspuns. Raportul nu poate afișa cloudul, regiunea sau politica de upgrade: verificați-le în portal și verificați data (retragerii modelului) . [Trimite un prompt scurt, fictiv](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. „Explică într-o singură propoziție ce este un perceptron.” (cu) și afișează răspunsul, numele raportat de serviciu în `responses.create`linia `Model:` în testarea noastră reală era numele implementării, așa că citiți raportul implementării de mai sus pentru a afla modelul real (, latența și numărul de tokenuri. Latența include prima autentificare.)Cost: 2 solicitări, 1 apel către model. Dacă accesul la căutare este refuzat, scriptul spune că identitatea modelului este

NEVERIFICATĂ **și trimite promptul către implementarea pe care ați numit-o. Nu încearcă niciodată altă implementare.** Pasul 5: Citiți despre conexiunile la modele

### opțional (Deschideți)

. Partea A este un ghid pentru instructorul care configurează o conexiune. Partea B este un exercițiu doar pentru citire destinat cursanților: copiați un script scurt în [`02_model_connections.md`](02_model_connections.md)și rulați-l pentru a lista implementările și conexiunile proiectului `list_models.py` sunt afișate doar numele, modelele și tipurile, niciodată adresele sau cheile (.).

```text
python list_models.py
```

Cost: 2 solicitări, fără apeluri către model.

### Pasul 6: Creați, apelați și ștergeți un agent prompt

```text
python 03_prompt_agent.py
```

Scriptul creează un agent prompt cu un nume unic, care poate fi eliminat (`ai4beg-disposable-` urmat de 12 caractere aleatorii), citește versiunea stocată pentru a arăta ce model (sau conexiune) folosește, îi adresează o întrebare de etichetare și una despre instrument, apoi șterge agentul într-un bloc `finally` , astfel încât operațiunea de curățare să se execute chiar și atunci când ceva nu reușește. Cost: 6 solicitări, 3 apeluri către model. În testarea noastră reală, crearea agentului a durat aproximativ 11 secunde, așa că nu opriți scriptul cât timp așteaptă.

### Pasul 7: Comparați cele două rute Agent Framework

Încercați mai întâi o rulare mică, apoi una completă:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` adresează doar primele N dintre cele 20 de întrebări. Ambele rute primesc aceleași întrebări, aceleași instrucțiuni și același evaluator, așa că orice diferență depinde de cine deține agentul (consultați [Cine deține ce?](#who-owns-what)). Ruta 2 creează un singur agent temporar, fixat după nume și versiune, și îl șterge la final. Dacă modelul sau conexiunea pe care le-ați numit nu sunt disponibile ori apare orice altă eroare, scriptul se oprește și afișează un mesaj clar. Nu trece automat la alt model.

Scriptul verifică și calea instrumentului. Instrumentul `lookup_lesson`, acceptă doar un șir de 1 până la 60 de caractere, iar argumentele care nu se încadrează nu sunt transmise niciodată funcției.

### Pasul 8: Rulați aceleași întrebări cu și fără un skill de agent (opțional)

```text
python 05_agent_skill.py --limit 5
```

Un **skill de agent** este un dosar cu un fișier numit `SKILL.md`: o scurtă descriere în partea de sus și instrucțiuni dedesubt. Formatul este o specificație deschisă (specificația Agent Skills, la care se face trimitere din pagina Agent Framework din secțiunea [Referințe](#references)), iar Microsoft Agent Framework citește astfel de dosare de pe discul dvs. Skill-ul din acest dosar este [`skills/support-triage/`](skills/support-triage/SKILL.md): text simplu cu recomandări de departajare pentru cele cinci etichete. Scriptul afișează fiecare etapă:

1. **Descoperire.** Codul dvs. citește dosarul. Modelului i se comunică doar numele și descrierea skill-ului.
2. **Încărcare.** Când o întrebare este potrivită, modelul solicită skill-ul după nume (instrumentul `load_skill` . Codul dvs. returnează textul din). Codul dvs. execută instrumentul, nu serviciul. `SKILL.md`Citiți mai multe
3. **Modelul poate solicita un fișier suplimentar din dosar.** instrumentul (. `read_skill_resource` Rularea A folosește doar baremul cursului. Rularea B folosește același barem, aceleași întrebări și același evaluator, plus skill-ul. Scriptul afișează scorurile ambelor rulări împreună cu numitorii lor, numărul de întrebări care au determinat modelul să încarce skill-ul și solicitările și tokenurile suplimentare consumate de skill. Este posibil ca modelul să nu încarce niciodată skill-ul, iar scriptul vă spune dacă se întâmplă acest lucru.).

O singură rulare cu 5 sau 20 de întrebări nu poate demonstra că un skill ajută **Un skill adaugă tokenuri și solicitări.**, și un skill adaugă tokenuri și solicitări.

**Nimic nu este stocat în proiectul tău.** Ruta 1 aparține aplicației, așa că skill-ul rulează în procesul tău Python, iar scriptul nu creează niciun agent, niciun skill și niciun alt obiect în proiect. Nu există nimic de șters. Acest element suplimentar nu folosește funcția de skill-uri pe partea de serviciu din Foundry, pe care Microsoft Learn o descrie ca fiind în previzualizare; suportul pentru skill-uri folosit aici este în pachetul stabil `agent-framework-core` pe care l-ai instalat deja, așa că `requirements.txt` nu a schimbat nimic.

Scriptul efectuează mai jos verificarea offline a folderului înainte de a trimite vreo solicitare și se oprește dacă skill-ul nu trece verificarea.

#### Verifică un skill înainte de a-l folosi

Un skill este text pe care îl va urma un model, așa că tratează-l ca pe un cod descărcat. Folosește doar skill-uri din surse de încredere și citește fiecare fișier. Documentația Agent Framework oferă același sfat. Lista de verificare care `skill_review.py` se aplică automat:

* Numele folderului este identic cu `name` din `SKILL.md` (litere mici, cifre și cratime simple, cel mult 64 de caractere), iar `description` este prezent și are cel mult 1024 de caractere.
* Apar doar câmpurile din specificația Agent Skills. `allowed-tools`, care aprobă în prealabil instrumentele, este respins.
* Doar fișierele `.md` și `.txt` , cel mult 10 fișiere, câte 8.000 de octeți fiecare și 20.000 de octeți în total. Fără scripturi, fișiere ascunse, linkuri sau octeți neobișnuiți.
* Fără adrese web și fără blocuri de cod. Un skill alcătuit doar din text nu conține niciuna dintre acestea.
* Fără formulări care încearcă să preia controlul de la aplicație, precum „ignoră instrucțiunile anterioare” sau „dezvăluie-ți instrucțiunile”.
* Fiecare fișier pe care îl `SKILL.md` numește există.

Apoi **tu** citești textul: spune doar ceea ce afirmă descrierea? Îi cere modelului să facă, să ascundă sau să trimită ceva? Un script nu poate evalua asta. Scriptul dezactivează solicitările de confirmare pentru cele două instrumente de skill doar pentru citire, lucru acceptabil numai pentru un folder care a trecut această verificare. Un skill cu scripturi ar necesita activarea solicitărilor, iar acest element suplimentar nu include niciunul.

### Pasul 9: Curățare

* Scripturile 03 și 04 șterg agentul pe care îl creează. Scriptul 05 nu creează nimic în proiectul tău. Deschide totuși lista de agenți a proiectului în portalul Foundry, caută nume care încep cu `ai4beg-disposable-`și șterge-le pe cele rămase. Dacă nu găsești lista, cere ajutorul instructorului.
* Microsoft Learn spune că datele de răspuns sunt păstrate implicit timp de 30 de zile, iar scripturile nu le șterg. Poți [șterge un răspuns stocat folosind ID-ul acestuia](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Dacă ai creat un grup de resurse doar pentru această lecție, cere-i proprietarului să-l șteargă, ceea ce va elimina tot ce conține. Fă acest lucru doar dacă nu există nimic altceva acolo, deoarece ștergerea unui grup de resurse șterge și implementările din acesta.
* Închide fereastra terminalului pentru a elimina din ea variabilele de mediu.

## Cum să citești rezultatul

Fiecare dintre scripturile 01, 03, 04 și 05 afișează mai întâi o linie **Validat în timp real** care apare prima (aceasta spune ce s-a executat și ce nu s-a executat în timp real). După aceea:

* **Raportul implementării** (scriptul 01 și începutul scriptului 04) afișează editorul, modelul, versiunea, tipul implementării și capabilitățile. Dacă apare **NEVERIFICAT**, identitatea modelului nu este confirmată: verifică implementarea în portal și notează ce constați.
* **`Score: N of M correct; ...`** afișează întotdeauna numitorul. Urmează un **tabel de confuzie** . Fiecare rând este eticheta așteptată, iar fiecare coloană este ceea ce a spus modelul, astfel că un număr în afara diagonalei indică o greșeală.
* **`Review one error by hand`** indică primul răspuns greșit, ca să-l poți citi (consultă [Exercițiul de evaluare](#evaluation-exercise)).
* **`Usage`:** din scriptul 03, *apeluri* numără solicitările trimise modelului. În scriptul 04, *întrebări* numără rulările agentului, inclusiv întrebarea adresată instrumentului, deci sunt cu una mai multe decât întrebările etichetate. Tokenurile includ fiecare solicitare, inclusiv solicitarea suplimentară de după un apel al instrumentului.
* **`Tool check`** arată argumentele trimise de model, rezultatul și o ultimă linie care indică `The answer contains the lesson path the tool returned: yes` sau `no`. Un `no` poate însemna că modelul nu a apelat niciodată instrumentul sau că a ignorat rezultatul.
* **`Side by side`** (scriptul 04) pune cele două rute una lângă alta: scorul, răspunsurile care nu au fost o etichetă, latența medie, tokenurile și linia instrumentului.
* În Ruta 2, Agent Framework înregistrează o notificare potrivit căreia declarațiile instrumentelor nu sunt trimise împreună cu o solicitare către agent. Este normal: versiunea stocată declară deja instrumentul, iar codul tău doar execută apelul.
* **Scriptul 05** afișează, pentru fiecare rulare, scorul împreună cu numitorul și utilizarea, precum și `Model calls counted from the responses`, valoare citită din răspunsuri, nu estimată. Rularea B adaugă `The model loaded the skill for N of M questions` și apelurile instrumentului skill, precum `load_skill(support-triage)`. Dacă apare `The model never called a skill tool`, skill-ul nu a avut niciun efect în acea rulare. Tabelul comparativ arată cât au costat skill-ul în apeluri către model și tokenuri.

## Exercițiul de evaluare

Scriptul 04 este și o mică evaluare. Măsori cât de bine etichetează fiecare rută întrebările și exersezi raportarea onestă a rezultatului. Întrebările sunt setul fix de 20 de întrebări fictive din [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), câte patru pentru fiecare etichetă: `setup`, `notebook`, `concept`, `ethics` și `other`. Este același fișier ca în elementul suplimentar Foundry Local, ca să le poți compara ulterior.

1. **Fă mai întâi o predicție.** Înainte să rulezi scriptul 04, notează câte dintre cele 20 de întrebări crezi că va rezolva corect fiecare rută și care etichetă crezi că va fi confundată cel mai des.
2. **Rulează-l.** Rulează `python 04_agent_framework.py --limit 5`, apoi rularea completă.
3. **Citește criteriile de evaluare.** Scorul este calculat în Python simplu, fără implicarea vreunui model. Se ia răspunsul modelului, se transformă în litere mici, se păstrează primul cuvânt (doar litere), apoi se compară cu **eticheta corectă**, , adică răspunsul pe care l-am stabilit ca fiind corect înainte ca vreun model să vadă întrebarea. Dacă acel cuvânt nu este una dintre cele cinci etichete sau dacă răspunsul este gol, este considerat `invalid`. Dacă este o altă etichetă, răspunsul este greșit.
4. **Notează numitorul.** Raportează „N din 20”, niciodată un procent fără context. Dacă ai folosit `--limit`, N este mai mic.
5. **Citește tabelul de confuzie.** Caută cel mai mare număr din afara diagonalei.
6. **Analizează manual o eroare.** Scriptul 04 afișează primul răspuns greșit pentru fiecare rută, dacă există. Decide dacă este o *eroare a modelului*, o *etichetă discutabilă* (o persoană ar putea alege și eticheta modelului)sau o *problemă de evaluare*. De exemplu, răspunsul „Cred că aceasta este o întrebare despre configurare” este punctat `invalid` deoarece primul său cuvânt este „i”. Modelul poate avea dreptate, dar evaluatorul este strict.
7. **Analizează latența și utilizarea.** Compară latența medie și numărul de tokenuri pentru cele două rute. Primul apel include autentificarea, iar întrebarea adresată instrumentului costă o solicitare în plus, așa că interpretează cu atenție aceste valori. Un instrument poate, de asemenea, să abată modelul de la sarcina de etichetare: în rularea noastră în timp real, un răspuns din Ruta 2 a fost evaluat ca fiind `invalid` deoarece modelul a apelat `lookup_lesson` la o întrebare de etichetare și a răspuns cu o cale către o lecție în loc de o etichetă.
8. **Notează rezultatul.** Înregistrează scorul și numitorul, modelul și versiunea din raportul implementării, tipul implementării, data și orice modificare făcută instrucțiunilor. Nu nota un scor pe care propria ta rulare nu l-a afișat. Acest fișier README nu conține niciun scor, intenționat.

Ține minte două limite. O diferență de unul sau două răspunsuri între rute nu spune nimic despre care rută este mai bună: 20 de întrebări sunt prea puține, iar un model poate răspunde diferit de fiecare dată. În plus, scripturile nu activează trasarea sau evaluarea pe partea de serviciu. Foundry le oferă pe amândouă. Dacă instructorul îți cere să le încerci, folosește date fictive sau pentru care ai consimțământul necesar, elimină mai întâi detaliile personale și păstrează rularea la scară mică. Nu folosi aici un model ca evaluator, deoarece vrem un scor pe care să-l poți verifica manual.

Exerciții opționale:

* Rulează scriptul complet de două ori fără modificări. S-au schimbat scorurile? Ce îți spune asta despre o singură rulare?
* Înainte să-l rulezi, estimează numărul de tokenuri și costul folosind tabelul [Costuri](#cost) și lista ta de prețuri. O zi mai târziu, compară estimarea cu Azure Cost Management.
* Adaugă un cuvânt-cheie la o lecție în `LESSONS` din `foundry_common.py`, astfel încât `lookup_lesson` să găsească un subiect care te interesează. Apoi rulează testele offline.

## Utilizare responsabilă

* **Textul tău părăsește computerul.** Un prompt este trimis unui serviciu cloud. Trimite doar text fictiv sau pentru care ai consimțământul necesar și nu include niciodată secrete sau date personale. Cele 20 de întrebări de aici sunt fictive.
* **Un scor obținut pe 20 de întrebări nu este un etalon de performanță.** Raportează-l împreună cu numitorul, versiunea modelului, tipul implementării, data și orice modificare făcută instrucțiunilor.
* **Verifică textul modelului, chiar și după un apel al instrumentului.** Instrumentul returnează o cale către o lecție dintr-un tabel fix, dar propoziția din jurul ei aparține în continuare modelului.
* **Un skill este text pe care îl urmează un model.** Folosește doar skill-uri de încredere, citește fiecare fișier înainte de utilizare și lasă dezactivate scriptul și solicitările de aprobare, cu excepția cazului în care ai verificat ce execută (consultă [Verifică un skill înainte de a-l folosi](#review-a-skill-before-you-use-it)). Un skill nu garantează răspunsuri corecte: poate adăuga și tokenuri, costuri și greșeli noi.
* **Instrumentele au nevoie de măsuri de protecție.** `lookup_lesson` acceptă un singur șir scurt, citește un tabel fix din memorie și nu accesează niciodată fișiere sau rețeaua. Argumentele malformate nu îl execută. Oferă-i un instrument modelului doar dacă ai fi mulțumit să execuți orice argumente trimite.
* **Fără secrete în fișiere.** Scripturile folosesc Microsoft Entra ID, nu chei. Nu include în git chei, tokenuri sau fișiere `.env` . Endpointul proiectului nu este secret, dar nu-l publica în problemele raportate public.
* **Costuri și cotă partajate.** Toți cei care pot apela o implementare îi împart cota și costurile. Anunță-ți instructorul înainte să rulezi scriptul 04 într-o clasă și șterge ceea ce creezi.
* **Privilegii minime.** Folosește rolul Foundry User și nu partaja niciodată un cont Owner.
* **Modelele sunt retrase.** O implementare care funcționează astăzi poate să nu mai funcționeze la o dată anunțată. Verifică [calendarul retragerilor](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) înainte de a construi pe baza unui model.

Pentru mai multe informații despre dezvoltarea responsabilă a inteligenței artificiale, consultă lecția [Etica IA](../../7-Ethics/README.md).

## Depanare

Când serviciul răspunde cu o eroare, scripturile afișează intenționat o explicație scurtă. Nu afișează niciodată endpointul, corpul unei solicitări sau textul brut al erorii, iar explicația se încheie cu „Nu a fost încercat niciun alt model, nicio altă conexiune sau niciun alt endpoint.”

| Ce vezi | Ce înseamnă | Ce poți încerca |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (sau la fel pentru `FOUNDRY_MODEL_DEPLOYMENT`) | lipsește o setare în acest terminal | execută [Pasul 3](#step-3-set-two-environment-variables) în aceeași fereastră |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | mediul virtual nu este activ sau instalarea nu s-a încheiat | repetă [Pasul 1](#step-1-create-a-virtual-environment-and-install-the-packages) și activează mediul în această fereastră |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | versiunea ta de Python nu se încadrează în intervalul acceptat | creează mediul virtual cu Python 3.11–3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 sau 403 ori nu a fost găsită nicio autentificare | rulează `az login`, cere-i unui proprietar să-ți verifice rolul și verifică dacă există variabile `AZURE_` rămase (Pasul 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | endpointul sau numele implementării este incorect | copiază-le din nou pe amândouă din portal. Numele este cel al implementării, nu al modelului |
| `The service rejected the request (HTTP 400). ...` | implementarea poate să lipsească, să nu fie disponibilă sau să nu poată fi folosită pentru acest apel. În rularea noastră în timp real, un `<connection-name>/<model-name>` inventat a primit și el acest răspuns | cere-i ajutorul instructorului și verifică dacă modelul său funcționează cu Responses API și cu instrumente |
| `Rate or quota limit (HTTP 429). ...` | cota implementării a fost epuizată | așteaptă un minut și încearcă din nou, folosește `--limit 5`, sau cere o cotă mai mare |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | solicitarea nu a primit niciun răspuns | verifică rețeaua, orice VPN sau proxy și endpointul proiectului |
| un mesaj care spune *conexiune* în loc de *implementare* | setați `FOUNDRY_MODEL_DEPLOYMENT` la o conexiune de proiect, iar aceasta lipsește, nu este disponibilă sau nu este permisă | citiți [`02_model_connections.md`](02_model_connections.md). Scriptul se oprește și nu revine la o implementare nativă |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | căutarea nu a returnat niciun rezultat utilizabil. HTTP 404 înseamnă că proiectul nu are nicio implementare cu acel nume. HTTP 401 sau 403 înseamnă că este posibil ca contul dvs. să nu aibă permisiunea de a citi implementările | execuția continuă. Pentru un 404, verificați numele. Pentru un 401 sau 403, întrebați instructorul. În ambele cazuri, verificați implementarea în portal și notați ce constatați |
| `Stopped during <stage>.` | scriptul 04 indică pasul la care s-a oprit, apoi explică motivul ca mai sus | remediați cauza, apoi executați din nou |
| `The skill folder failed the offline review, so no request was sent (N problems)` | scriptul 05 a găsit o problemă în `skills/support-triage/`, de exemplu un nume modificat, un link sau un script. Nu s-a trimis nimic către serviciu | citiți fiecare problemă afișată, remediați fișierul sau restaurați-l folosind `git checkout -- skills`. Nu dezactivați verificările |
| `The model never called a skill tool, so the skill had no effect on this run.` | modelul a răspuns doar pe baza rubricii, ceea ce este permis. O competență este oferită, nu impusă | nu este nimic defect. Interpretați scorul ca pe o execuție fără competență. Încercați din nou sau citiți întrebarea pentru a vedea dacă se potrivește descrierii competenței |
| `WARNING: could not delete the disposable agent '<name>' ...` | curățarea a eșuat, așadar este posibil ca agentul să existe încă | ștergeți-l în portalul Foundry. Agenții creați de acest supliment încep cu `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (scriptul 04) sau `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (scriptul 03) | modelul a răspuns fără instrument | uneori, modelele fac asta. Executați din nou și raportați rezultatul așa cum este. Un model care nu apelează niciodată instrumente nu este potrivit pentru acest laborator |
| `N answers did not end normally: ...` | serviciul a oprit unele răspunsuri înainte de final, așadar scorul poate fi subestimat | citiți motivul afișat și încercați din nou |
| Agent Framework înregistrează o notificare despre declarațiile instrumentelor (Ruta 2) | așteptat; consultați [Cum se interpretează rezultatul](#how-to-read-the-output) | nu este nevoie de nicio acțiune |
| PowerShell refuză să ruleze `Activate.ps1` | executarea scripturilor este restricționată pe computerul dvs. | rulați Python direct din mediul virtual: `.venv\Scripts\python.exe 01_first_response.py` |
| prima pornire este lentă | pachetele sunt mari | așteptați. În unele dintre execuțiile noastre offline, fiecare pornire a durat între 30 și 60 de secunde pe un computer Windows solicitat. În execuția noastră live, scriptul 01 a durat aproximativ 10 secunde în total |

## Ce am testat și ce nu am testat

| Ce | Stare | Detalii |
|---|---|---|
| Testele offline din `tests/` | **Executate** | toate trec pe Windows cu Python 3.11, 3.12, 3.13 și 3.14: pe versiunea 3.13.14 în mediul nostru de laborator și pe celelalte versiuni într-un mediu virtual nou creat folosind `requirements.txt`. Acestea verifică formele cererilor, evaluatorul, protecțiile instrumentelor, curățarea și acest README folosind un serviciu simulat. Un test, comparația setului de date cu suplimentul Foundry Local, este omis dacă folderul respectiv lipsește |
| Scriptul 01, primul răspuns | **Executat integral** | o execuție live pe un proiect Foundry cu o implementare GlobalStandard gpt-5.4-mini, 2026-12-11, cu o implementare nativă: 2 cereri, 1 apel de model, aproximativ 10 secunde, starea răspunsului `completed`. Raportul implementării corespundea implementării, iar `Model:` linia afișa numele implementării |
| Lista din partea a 2-a a `02_model_connections.md` | **Executată integral** | 2 cereri doar pentru citire. Lista implementărilor afișa implementarea noastră, împreună cu modelul, versiunea și tipul acesteia, iar lista de conexiuni era goală. Contul avea roluri mai extinse decât Foundry User, așadar acest lucru nu arată ce poate citi doar un utilizator cu rolul Foundry User |
| Scriptul 03, agentul cu prompt | **Executat integral** | 6 cereri, 3 apeluri de model, aproximativ 24 de secunde (crearea agentului a durat aproximativ 11 secunde). Versiunea stocată a folosit implementarea, interacțiunea dus-întors cu instrumentul a funcționat, agentul a fost șters, iar o căutare ulterioară nu a găsit niciun agent de-al nostru rămas |
| Scriptul 04 cu `--limit 5` | **Executat (test rapid)** | 18 cereri, 14 apeluri de model, aproximativ 36 de secunde. Ambele rute au răspuns corect la 4 din 5 întrebări |
| Scriptul 04, toate cele 20 de întrebări | **Executat integral** | 49 de cereri, 45 de apeluri de model (tabelul costurilor indică valorile minime), aproximativ 78 de secunde și aproximativ 12.400 de tokeni. Ruta 1 a răspuns corect la 18 din 20 de întrebări, iar Ruta 2 la 17 din 20, cu un răspuns `invalid` greșit (consultați [Exercițiu de evaluare](#evaluation-exercise)). Aceasta este o singură execuție: scorurile nu arată care rută este mai bună |
| Scriptul 05 cu `--limit 5` | **Executat (test rapid)** | o execuție live pe Python 3.13.14, cu același tip de implementare, 2026-12-12, aproximativ 32 de secunde: 13 apeluri de model (5 în execuția A, 8 în execuția B) plus căutarea implementării; după aceea, nu a rămas nimic în lista de agenți a proiectului. Modelul a încărcat competența pentru 3 din 5 întrebări. Ambele execuții au răspuns corect la 4 din 5 întrebări și au făcut aceeași greșeală, așadar această execuție nu arată dacă competența este utilă. Execuția B a folosit 6.706 tokeni de intrare, față de 624 în execuția A. Scriptul 05 cu toate cele 20 de întrebări **nu a fost rulat** |
| Un nume de implementare greșit sau o referință la o conexiune inventată | **Executat** | un nume de implementare necunoscut a returnat HTTP 404, iar o `<connection-name>/<model-name>` referință inventată a returnat HTTP 400 (conexiune negăsită). Scripturile 01, 03 și 04 s-au oprit cu mesajele din [Depanare](#troubleshooting). Scriptul 03 și-a șters totuși agentul, iar scriptul 04 nu a încercat nici Ruta 2, nici un alt model |
| O conexiune reală de proiect și partea A din `02_model_connections.md` | **Nerulat** | proiectul nostru nu avea nicio conexiune, așadar a fost încercată doar o referință inventată |
| Foundry User ca unic rol | **Neverificat** | contul folosit pentru execuția live avea și roluri mai extinse. Recomandarea din Microsoft Learn este singura dovadă că rolul Foundry User este suficient |
| Argumente de instrument malformate, live | **Nerulat** | nu am putut determina un model real să le trimită. Testele offline verifică faptul că acestea nu declanșează niciodată instrumentul |
| HTTP 429 (cotă) | **Nerulat** | este nevoie de o implementare cu o cotă redusă |
| Orice alt model sau tip de implementare | **Nerulat** | execuția live a folosit o singură implementare |
| Verificarea ciclului de viață pentru modelul din execuția noastră live | **Respins** | la 2026-12-11, verificarea ciclului de viață a cursului (`etc/model-preflight`) a respins această implementare ca eșantion pe termen lung. Microsoft Learn indică data retragerii modelului (2027-09-21) dar nu și o dată de depreciere, iar politica sa plasează etapa de depreciere, după care doar clienții existenți mai pot folosi un model, la 12 luni de la lansare, aproximativ 2027-03-17. Această dată este în intervalul de șase luni solicitat de curs. De asemenea, nu am consultat politica de actualizare a implementării. De aceea, suplimentul nu specifică niciun model pe care să îl implementați: rulați verificarea pentru modelul pe care îl alegeți |
| Toate celelalte informații care descriu comportamentul live | **Nerulat** | provin din Microsoft Learn și din sursa pachetului instalat |
| Scripturile pe un proiect real, cu Python 3.11, 3.12 și 3.14 | **Nerulate** | am rulat testele offline pe aceste versiuni, dar nu și scripturile. Execuția noastră live a folosit Python 3.13.14 pe Windows |
| macOS și Linux | **Nerulat** | comenzile bash sunt adaptate după cele din PowerShell și nu au fost rulate |
| Pașii din portal și numele rolurilor | **Nerulate** | provin din Microsoft Learn, așa cum l-am consultat. Nu am navigat prin portal, iar denumirile meniurilor se schimbă |
| Versiuni mai noi ale pachetelor | **Nerulate** | există versiuni mai noi decât cele fixate în `requirements.txt`. Faceți upgrade numai după ce rulați din nou testele offline |

## Rularea testelor offline

Testele din `tests/` nu necesită cont, autentificare sau conexiune la rețea. Acestea folosesc acreditări simulate și un serviciu simulat în același proces și verifică fiecare cerere construită de scripturi: calea endpointului, câmpurile corpului, faptul că ruta Responses a proiectului nu include niciun `api-version`, schema instrumentului și fixarea versiunii agentului. De asemenea, verifică evaluatorul, protecțiile instrumentelor și curățarea, precum și faptul că acest README și `02_model_connections.md` corespund codului: mesajele citate, tabelul costurilor, versiunile fixate și scriptul de listare din partea a 2-a.

```text
python -m unittest discover -s tests
```

Rulați-l din acest folder, cu mediul virtual activat. În execuțiile noastre a durat aproximativ 8 secunde pe un computer neocupat și câteva minute pe unul foarte solicitat, în principal deoarece Python încarcă pachetele mari. La final ar trebui să vedeți `OK` . Un test care compară setul de date cu copia din suplimentul Foundry Local este omis dacă folderul respectiv lipsește.

Trecerea acestor teste arată că *codul* construiește cererile așa cum ne așteptăm. Nu **demonstrează** că un serviciu Foundry real le acceptă: execuția live din tabelul de mai sus este o verificare separată și acoperă doar aspectele menționate în tabel.

## Fișiere din acest folder

| Fișier | Descriere |
|---|---|
| `README.md` | această lecție |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | caută o implementare, apoi trimite un prompt prin Responses API |
| [`02_model_connections.md`](02_model_connections.md) | ghidul instructorului și exercițiul de citire pentru cursanți despre implementări native și conexiuni de proiect |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | creează, apelează și șterge un agent cu prompt temporar |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | rulează aceleași întrebări prin două rute Agent Framework și le compară |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | opțional: rulează aceleași întrebări cu și fără o competență de agent bazată doar pe text |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | verificările offline pentru un folder de competență (folosește doar biblioteca standard, fără conexiune la rețea). Scriptul 05 îl rulează înainte de orice cerere |
| [`skills/`](skills/support-triage/SKILL.md) | competența folosită de scriptul 05: `support-triage/SKILL.md` și `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | funcții auxiliare comune scripturilor: instrucțiunile, evaluatorul, instrumentul și mesajele de eroare. Nu efectuează apeluri de rețea |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 de întrebări fictive cu etichete de referință, același fișier ca în suplimentul Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | versiunile exacte ale pachetelor pe care le-am testat |
| `tests/` | testele offline |

## Referințe

* [Configurarea resurselor Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Controlul accesului bazat pe roluri pentru Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Prezentare generală a Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Ghid de pornire rapidă pentru Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Ghid de pornire rapidă pentru agentul cu prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Modele conectate](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry ca furnizor de modele](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: competențe pentru agenți](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), care trimite la specificația deschisă Agent Skills
* [Cote](https://learn.microsoft.com/azure/foundry/how-to/quota) și [disponibilitatea în regiuni](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Tipuri de implementare](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) și [facturarea debitului de procesare alocat](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Concepte de facturare](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [estimarea costurilor](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) și [gestionarea costurilor](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Calendarul de retragere a modelelor](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Instalarea Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Pașii următori

* Citiți [`02_model_connections.md`](02_model_connections.md) dacă ați omis această secțiune.
* Vedeți cum se compară un model rulat pe propriul computer, folosind [Foundry Local](../X2-FoundryLocal/README.md).
* Citește din curs [lecția despre etica IA](../../7-Ethics/README.md), și păstrează obiceiurile din exercițiul de evaluare: raportează numitorul, verifică manual o eroare și nu inventa niciodată un scor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->