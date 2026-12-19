# Opțional: generarea și editarea imaginilor cu un model de imagini MAI

> **Stare: testat în direct pe un singur model, cu limitări.** La 2026-12-11, `generate` și `edit` operațiunile, autentificarea cu Microsoft Entra ID, verificările dimensiunilor, bugetul de imagini și mesajele de eroare pentru un nume de implementare incorect și pentru prea multe solicitări (429) au fost testate pe o implementare privată de test a unui model de imagini MAI. Autentificarea cu cheie API, erorile de filtrare a conținutului, redirecționările, editările JPEG și cu mai multe imagini, precum și dimensiunile de peste 1.048.576 de pixeli nu au fost **nu** testate în direct (doar unele au fost testate pe un server fals local). Modelul de test se retrage la 2027-05-01, așadar nu respectă regula de șase luni a acestui curs; acest laborator nu numește niciun model implicit și nu recomandă niciunul. Consultă [Înainte de a începe](#before-you-start).

Acesta este un laborator găzduit **opțional** . Restul lecțiilor despre viziune se desfășoară pe propriul computer. Acesta apelează un model găzduit în cloud, așadar ai nevoie de un cont Azure și de un model implementat, iar fiecare imagine te costă bani.

## Ce vei învăța

- Cum să ceri unui model de imagini să **genereze** o imagine pornind de la text.
- Cum să-i ceri să **editeze** o imagine pe care i-o furnizezi.
- Cum să păstrezi un laborator mic și ieftin cu ajutorul unui buget de imagini integrat.
- Cum să folosești în mod responsabil imaginile generate.

## Ce pot și ce nu pot face modelele de imagini MAI

Modelele de imagini MAI primesc **text și imagini ca intrare și produc o imagine ca rezultat**. Acestea creează și editează imagini.

Ele **nu** analizează o imagine pentru a-ți spune ce conține. Conform paginilor Microsoft Learn pe care le-am verificat la 2026-12-11, niciun model MAI nu face clasificarea imaginilor, detectarea obiectelor sau segmentarea. De aceea, lecțiile despre clasificare, detectare și segmentare din această secțiune rămân neschimbate. Scopul acestor lecții este să înveți cum funcționează modelele respective.

## Înainte de a începe

### Verifică mai întâi ciclul de viață al modelului

Disponibilitatea modelelor se schimbă rapid. La data de **2026-12-11** am găsit următoarele:

| Familia de modele | Ce menționa Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Previzualizare, **retragere la 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Listate ca fiind disponibile în general (GA) în [calendarul retragerilor](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) cu retragerea la data de **2027-05-01**. Pagina [modelelor](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) le numește modele în previzualizare. Learn se contrazice aici. |
| MAI-Image-2.7, 2.7-Flash | Previzualizare. Nu apar încă în calendarul retragerilor. |

Prin urmare, **niciun model de imagini MAI nu era disponibil în general și suficient de departe de retragere** când a fost redactată această lecție. Deschide calendarul retragerilor, alege un model care este încă disponibil și folosește numele implementării sale acolo unde această lecție indică `<your-deployment-name>`. Calendarul este sursa de încredere, nu acest tabel.

### Cost

Fiecare imagine costă bani. Nu am putut citi prețul actual (pagina de prețuri Azure își încarcă valorile cu scripturi). Verifică [pagina de prețuri Azure](https://azure.microsoft.com/pricing/) înainte de a începe. Un exemplu de la Microsoft indica $0.05 pentru fiecare imagine MAI-Image-2.5, care a fost retras, așadar nu te baza pe acest preț.

Notebookul folosește **5 imagini** și se oprește la **10**. Modifică bugetul numai dacă înțelegi costul.

### Limite de rată

Conturile noi pot întâmpina limite mici. Learn indică 6 solicitări pe minut pentru nivelul 1 al modelelor 2.6 și 2 solicitări pe minut pentru modelele 2.5, iar nivelul 0 este (gratuit) la 0. Dacă primești o eroare „prea multe solicitări” (HTTP 429, codul `RateLimitReached`), așteaptă perioada indicată de serviciu în `retry-after-ms` antet (mesajul o afișează în secunde) și încearcă din nou. O implementare cu o capacitate foarte mică returnează frecvent această eroare, chiar și pentru solicitări individuale consecutive. În mod intenționat, codul nu reîncearcă solicitarea, astfel încât să nu plătești niciodată pentru o reîncercare ascunsă. O eroare 429 nu a generat nicio imagine, așadar nu se scade din bugetul de imagini.

Alte două lucruri observate în testul live: un nume de implementare incorect generează HTTP 404 cu codul `DeploymentNotFound`, iar o editare returnează un PNG ale cărui dimensiuni nu sunt întotdeauna aceleași cu ale imaginii de intrare (o imagine de intrare de 768 x 768 a fost returnată la 1024 x 1024), așadar citește dimensiunile rezultatului în loc să presupui că sunt aceleași.

### De ce ai nevoie

- Un abonament Azure și o resursă Microsoft Foundry.
- Un model de imagini MAI implementat. Pentru implementare este necesar un rol precum Cognitive Services Contributor.
- Permisiunea de a apela modelul. Nu am reușit să aflăm de ce rol de plan de date are nevoie Entra ID, așadar întreabă proprietarul resursei.
- Python 3 (testele offline au fost rulate cu versiunea 3.13).

## Configurare

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Setează aceste variabile de mediu. Notebookul le citește și nu le afișează niciodată.

| Variabilă | Semnificație |
|---|---|
| `MAI_ENDPOINT` | Adresa resursei tale, de exemplu `https://<resource>.services.ai.azure.com` (fără cale la final) |
| `MAI_IMAGE_DEPLOYMENT` | Numele atribuit implementării tale. Nu există nicio valoare implicită. |
| `MAI_API_KEY` | Opțional. Dacă nu este setată, codul se autentifică folosind Microsoft Entra ID. |

**Preferă Entra ID.** Folosește propriile date de autentificare (de exemplu, după `az login`) și nu există niciun secret care să poată fi divulgat. Folosește o cheie numai dacă este absolut necesar, păstreaz-o într-o variabilă de mediu și nu o lipi niciodată într-un notebook și nu o include într-un commit.

## Rulează laboratorul

Deschide [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) și execută celulele una câte una. Acesta va:

1. Se conecta și va verifica setările înainte de a trimite orice.
2. Genera o imagine cu o cană.
3. Edita imaginea respectivă.
4. Desena o schiță aproximativă cu Pillow și o va transforma într-o imagine.
5. Compara un prompt vag cu unul specific.
6. Arăta cât din bugetul tău a rămas.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) este un client mic, al cărui cod îl poți citi. Acesta verifică dimensiunile imaginilor **înainte de** trimitere: fiecare latură trebuie să aibă cel puțin 768 de pixeli, iar numărul total de pixeli nu trebuie să depășească implicit 1.048.576 (cea mai strictă limită documentată, așadar funcționează peste tot). Unele modele permit mai mult; fișa modelului MAI Image 2.7 indică 4.194.304. Poți transmite valori mai mari `Limits` dacă modelul tău permite acest lucru.

Pentru a rula testele offline (nu este nevoie de Azure):

```bash
python -m unittest discover -s tests -v
```

## Folosește imaginile în mod responsabil

Modelele de imagini pot genera în continuare imagini dăunătoare sau nedrepte, chiar și cu filtrele de siguranță Microsoft. Learn menționează violența, conținutul sexual, persoanele publice și mărcile comerciale ca domenii de risc.

- **Nu** genera sau edita imagini cu persoane reale fără consimțământul acestora și nici nu imita pe cineva.
- **Nu** edita fotografii cu copii. Editările fotorealiste ale imaginilor cu minori sunt blocate în mod implicit.
- **Nu** folosi date personale sensibile în prompturi sau în imaginile de intrare.
- Persoanele generate pot reflecta prejudecățile din datele de antrenare. Examinează întregul set, nu o singură imagine.
- **Menționează că este generată de IA** când distribui o imagine. Nu am găsit nicio descriere a provenienței integrate sau a metadatelor filigranului în articolul pe care l-am citit, așadar nu presupune că fișierul indică acest lucru.

Dacă o solicitare este blocată de un filtru, codul generează `MAIContentFilterError`. Formatul real al erorii nu este documentat, așadar codul o detectează examinând mesajul. Consideră aceasta o presupunere cât mai informată.

## Lecturi suplimentare

- [Implementarea și utilizarea modelelor de imagini MAI în Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Calendarul retragerilor modelelor](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Exemple Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (caută `mai-image` dosarele)
- Lecții conexe: [GAN-uri](../10-GANs/README.md) și [rețele multimodale](../../X-Extras/X1-MultiModal/README.md)

## Temă

Rezolvă [tema](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->