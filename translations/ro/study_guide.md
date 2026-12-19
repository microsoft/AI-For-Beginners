# Ghid de studiu

Acest ghid te ajută să-ți planifici parcurgerea cursului AI for Beginners. Îți arată de unde să începi, ce să faci la fiecare lecție, cât timp să-ți aloci și cum să-ți dai seama că ești pregătit pentru etapa următoare. Nu înlocuiește lecțiile. Pagina fiecărei lecții și notebook-ul acesteia rămân sursele de referință.

Verificarea linkurilor: linkurile din acest ghid au fost verificate la 11 decembrie 2026.

Pagini conexe: [README-ul cursului](./README.md), [ghidul de depanare](./troubleshoot.md)și [ghidul de configurare](./lessons/0-course-setup/setup.md).

## Cuprins

- [Alege-ți parcursul](#choose-your-path)
- [Înainte să începi](#before-you-begin)
- [Parcursul de învățare](#learning-path)
- [Sfaturi de studiu](#study-tips)
- [Continuă să înveți](#keep-learning)
- [Probleme frecvente](#common-problems)

## Alege-ți parcursul

Alege rândul care ți se potrivește cel mai bine. Îți poți schimba parcursul oricând.

| Dacă ești... | Începe aici | Apoi |
| -- | -- | -- |
| Începător în AI | [Lecția 1](./lessons/1-Intro/README.md), apoi urmează [Parcursul de învățare](#learning-path) în ordine | Parcurge câte o lecție pe rând. Rezolvă testele și un notebook pentru fiecare lecție. |
| Ai puțin timp | Parcurge [varianta accelerată](#fast-track) de mai jos | Revino mai târziu la lecțiile pe care le-ai omis. |
| Ai deja cunoștințe solide de învățare automată | [Știi deja ML?](#already-know-ml) de mai jos | Răsfoiește lecțiile pe care le cunoști. Oprește-te pentru a parcurge notebook-urile care îți sunt noi. |
| Nu ai GPU sau cont în cloud | [Fără GPU sau cont în cloud](#no-gpu-no-cloud-account) de mai jos | Începe local. Nu ai nevoie de un cont pentru a începe. |
| Alegi între TensorFlow și PyTorch | [TensorFlow sau PyTorch?](#tensorflow-or-pytorch) de mai jos | Alege unul și folosește-l pe tot parcursul. |
| Te interesează modelele lingvistice găzduite | [Modele locale sau găzduite](#local-or-hosted-ai-models) de mai jos | Parcurge mai întâi lecțiile de bază. Modelele găzduite sunt opționale. |

### Începător în AI

1. Citește secțiunea [Înainte să începi](#before-you-begin) .
2. Exercițiu introductiv opțional: exemplele [potrivite pentru începători](./examples/README.md) sunt programe scurte și independente. Consultă pagina respectivă pentru versiunea de Python necesară. Notebook-urile cursului necesită Python 3.11 sau 3.12.
3. Urmează [Parcursul de învățare](#learning-path) începând cu Lecția 1. Cursul este planificat pe 12 săptămâni, cu aproximativ două lecții pe săptămână, dar îl poți parcurge mai încet.

### Varianta accelerată

Această succesiune păstrează un fir logic pe tot parcursul cursului: noțiuni de bază despre rețelele neuronale, viziune, text, modele lingvistice și etică. Omite lecția despre metode simbolice, lecția despre crearea propriului cadru de lucru și lecțiile ulterioare despre viziune.

| Ordine | Lecție | De ce este inclusă în varianta accelerată |
| -- | -- | -- |
| 1 | [Lecția 1: Introducere și istoria inteligenței artificiale](./lessons/1-Intro/README.md) | Oferă vocabularul necesar pentru toate celelalte lecții. |
| 2 | [Lecția 3: Perceptronul](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Primul tău model antrenabil. |
| 3 | [Lecția 5: Introducere în cadrele de lucru și supraînvățare](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Prezintă cadrul de lucru ales și supraînvățarea. |
| 4 | [Lecția 7: Rețele neuronale convoluționale](./lessons/4-ComputerVision/07-ConvNets/README.md) | Ideea de bază din spatele modelelor moderne de imagini. |
| 5 | [Lecția 8: Rețele preantrenate și învățare prin transfer](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Majoritatea proiectelor încep prin reutilizarea modelelor existente. |
| 6 | [Lecția 13: Reprezentarea textului](./lessons/5-NLP/13-TextRep/README.md) | Cum este transformat textul în numere. |
| 7 | [Lecția 14: Reprezentări vectoriale](./lessons/5-NLP/14-Embeddings/README.md) | Cuvintele reprezentate ca vectori. |
| 8 | [Lecția 16: Rețele neuronale recurente](./lessons/5-NLP/16-RNN/README.md) | Modele pentru secvențe. |
| 9 | [Lecția 18: Transformatoare](./lessons/5-NLP/18-Transformers/README.md) | Arhitectura din spatele modelelor lingvistice actuale. |
| 10 | [Lecția 20: Modele lingvistice mari preantrenate](./lessons/5-NLP/20-LangModels/README.md) | Utilizarea unui model lingvistic preantrenat. |
| 11 | [Lecția 24: Etica AI și inteligența artificială responsabilă](./lessons/7-Ethics/README.md) | Nu o omite. |

Estimare de timp pentru întregul parcurs: aproximativ 12–21 de ore, fără laboratoare. Estimările sunt explicate în [Înainte să începi](#before-you-begin).

### Știi deja ML?

Poți începe cursul de la mijloc. Lecțiile se bazează pe ideile din Secțiunea III (rețele neuronale), așa că răsfoiește mai întâi Lecțiile 3–5. Lecția 5 prezintă notebook-urile pentru cadrele de lucru, astfel încât să te poți familiariza rapid cu stilul TensorFlow sau PyTorch folosit în curs.

| Obiectivul tău | Începe cu | Note |
| -- | -- | -- |
| Viziune computerizată | [Lecția 7: Rețele neuronale convoluționale](./lessons/4-ComputerVision/07-ConvNets/README.md) | Lecția 6 prezintă procesarea imaginilor cu OpenCV. Parcurge-o dacă nu ai mai folosit OpenCV. |
| Procesarea limbajului natural | [Lecția 13: Reprezentarea textului](./lessons/5-NLP/13-TextRep/README.md) | Citește mai întâi [fișierul README al secțiunii NLP](./lessons/5-NLP/README.md) . Acesta enumeră limitările bibliotecilor. |
| Modele lingvistice | [Lecția 18: Transformatoare](./lessons/5-NLP/18-Transformers/README.md), apoi [Lecția 20](./lessons/5-NLP/20-LangModels/README.md) | Lecțiile 14 și 16 oferă informații de bază utile. |
| Învățare prin recompensă, algoritmi genetici sau agenți | [Secțiunea VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Aceste lecții sunt în mare parte independente de celelalte. |

### Fără GPU sau cont în cloud

Poți parcurge întregul curs pe propriul computer. Pagina [Cum să rulezi codul](./lessons/0-course-setup/how-to-run.md) spune că îl poți urma fără un cont Azure, un abonament sau o cheie API pentru model.

- Începe cu lecțiile introductive. Acestea folosesc exemple mici.
- Lecțiile ulterioare despre viziune și NLP antrenează modele mai mari. Textul lecției spune că unele sarcini „nu pot fi rezolvate cu ușurință pe CPU” (Lecția 8), iar fișierul README al secțiunii NLP recomandă un GPU pentru modelele mari. Dacă antrenarea durează prea mult, folosește o opțiune mai mică (consultă [Sfaturi de studiu](#study-tips)) sau citește rezultatul salvat în notebook în loc să-l rulezi din nou.
- În Windows nativ, TensorFlow 2.11 și versiunile ulterioare nu acceptă GPU-uri CUDA. Pagina despre rularea codului sugerează WSL2, Linux sau rularea pe CPU.
- Binder blochează unele conexiuni web, așa că notebook-urile care descarcă seturi de date sau modele s-ar putea să nu funcționeze acolo.
- Există opțiuni gratuite cu GPU, cum ar fi Google Colab, dar nu ai nevoie de ele pentru a începe.

### TensorFlow sau PyTorch?

Majoritatea lecțiilor oferă ambele versiuni ale unui notebook. Lecția 5 spune că poți alege cadrul de lucru preferat și parcurge doar notebook-urile corespunzătoare. Totuși, citește integral cel puțin o versiune, deoarece notebook-urile prezintă și teoria.

| Lecție | Ce este disponibil |
| -- | -- |
| 2, 3, 4, 6, 21 | Nu există variante separate pentru PyTorch și TensorFlow. Aceste notebook-uri nu importă niciunul dintre cadrele de lucru. |
| 5 | PyTorch, TensorFlow cu Keras (de nivel jos)și Keras (de nivel înalt). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Un notebook PyTorch și unul TensorFlow. |
| 8 | Învățare prin transfer cu PyTorch și TensorFlow. Notebook-ul „Adversarial Cat” este doar pentru TensorFlow. |
| 11 | Două notebook-uri care predau lucruri diferite. Cel pentru TensorFlow prezintă o abordare naivă bazată pe dale și regresia casetei de delimitare în Keras. Cel pentru PyTorch construiește IoU, suprimarea non-maximă și precizia medie și rulează un detector preantrenat. Citește-le pe amândouă. |
| 19 | Doar TensorFlow. |
| 20 | Doar PyTorch. |
| 23, 24 | Fără cadru de lucru. Lecția 23 folosește NetLogo. Lecția 24 constă în lectură. |

Verifică pagina lecției înainte să instalezi ceva. De exemplu, lecțiile de NLP au un fișier de cerințe pentru notebook-urile PyTorch și altul pentru cele TensorFlow, iar notebook-ul TensorFlow pentru recunoașterea entităților numite necesită un set de date pe care trebuie să-l descarci mai întâi de pe Kaggle.

### Modele AI locale sau găzduite

Aceasta corespunde secțiunii „Alege-ți calea” din [README-ul cursului](./README.md).

| | Parcurs local (începe aici) | Parcurs găzduit (opțional) |
| -- | -- | -- |
| Unde rulează modelul | Pe computerul tău | În propriul proiect Microsoft Foundry |
| De ce ai nevoie | Fără cont Azure, abonament sau cheie API | Un abonament Azure și autentificare cu Microsoft Entra ID |
| Cost | Hardware-ul tău | Utilizarea poate costa bani |
| Cine gestionează modelul | Tu | Serviciul. Acesta retrage modelele conform unui calendar publicat. |

Lecțiile de bază nu necesită parcursul găzduit. Notebook-ul demonstrativ din Lecția 20 rulează un model local. Lecțiile despre modelele găzduite sunt opționale: [laboratorul cu modelul de imagini MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) necesită un cont Azure, costă bani pentru fiecare imagine și nu a fost testat cu un serviciu live. Dacă încerci un model găzduit, verifică mai întâi [calendarul de retragere](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) și consultă lecția pentru a afla care este modelul actual.

## Înainte să începi

### Ce trebuie să știi

- **Noțiuni de bază despre Python.** Ar trebui să poți citi scripturi scurte: variabile, bucle, funcții, liste. Nu trebuie să fii expert.
- **Matematică de nivel liceal.** Mediile, probabilitatea simplă și noțiunea de graf sunt suficiente pentru început. Lecțiile explică pe parcurs restul, inclusiv coborârea gradientului.
- **Curiozitate.** Vei modifica codul și vei vedea ce se întâmplă.

Cursul nu predă matematică avansată. README-ul recomandă un manual pentru acest subiect.

### Configurează-ți computerul

1. Citește [Noțiuni introductive despre acest curriculum](./lessons/0-course-setup/setup.md).
2. Urmează instrucțiunile din [Cum să rulezi codul](./lessons/0-course-setup/how-to-run.md). Parcursul local folosește miniconda și un mediu numit `ai4beg`.
3. Folosește Python 3.11 sau 3.12. [Ghidul de depanare](./troubleshoot.md) spune că versiunile fixate pentru Keras, TensorFlow și Gensim nu se instalează pe versiuni mai vechi sau mai noi de Python.
4. Păstrează dependențele incompatibile ale lecțiilor în medii separate, așa cum recomandă pagina despre rularea codului.

Dacă preferi să nu instalezi încă nimic, poți citi lecțiile pe GitHub și poți consulta rezultatele salvate în notebook-uri.

### Ce înseamnă nivelurile din acest ghid

Lecțiile nu sunt clasificate după nivel. Acest ghid folosește trei etichete ca ajutor pentru planificare:

| Etichetă | Semnificație |
| -- | -- |
| Începător | În mare parte, lectură și modificări mici de cod. Rulează rapid pe un laptop. |
| Intermediar | Antrenezi un model sau lucrezi cu un set de date mai mare. Așteaptă-te să dureze. |
| Avansat | Bibliotecile suplimentare, descărcările mari sau un GPU sunt de mare ajutor. |

### Despre estimările de timp

Toate duratele din acest ghid sunt estimări pentru planificare, nu promisiuni. Sunt intervale bazate pe volumul de lectură și numărul de notebook-uri dintr-o lecție. Estimările presupun:

- Citirea paginii lecției și rezolvarea testelor: 20–40 de minute.
- Parcurgerea unui notebook: 45–90 de minute.
- Laboratoare: adaugă 1–3 ore.

Estimările nu includ configurarea, descărcarea seturilor de date și a modelelor sau antrenările de lungă durată. Timpul necesar depinde de hardware-ul tău.

### Teste

Fiecare lecție are un test înainte de curs și unul după curs. Nu au miză mare. Primul test te pregătește pentru subiect, iar al doilea te ajută să ți-l amintești. Toate testele sunt disponibile în [aplicația online pentru teste](https://ff-quizzes.netlify.app/), iar fiecare lecție trimite la testul propriu. De asemenea, poți rula local aplicația pentru teste din `etc/quiz-app` dosar, așa cum explică [README-ul cursului](./README.md#quizzes) .

### Ce poate costa bani

- Cursul de bază nu necesită niciun serviciu plătit dacă îl parcurgi pe propriul computer.
- Parcursurile cu modele găzduite sunt opționale și pot genera costuri în abonamentul Azure. Laboratorul cu imagini MAI costă bani pentru fiecare imagine.
- Mașinile virtuale cu GPU în cloud (de exemplu, mașinile virtuale Azure) pot genera, de asemenea, costuri. Verifică prețurile și oprește mașina când termini.

## Parcursul de învățare

Parcursul urmează secțiunile cursului. În fiecare tabel, „De făcut” enumeră activitățile din dosarul lecției. Elementele marcate cu **Opțional** sau **Suplimentar** pot fi omise.

Pentru fiecare lecție, rutina din [pașii de studiu individual](./lessons/0-course-setup/setup.md) este eficientă:

1. Parcurge testul înainte de lecție.
2. Citește pagina lecției.
3. Rulează un notebook și încearcă provocarea din el.
4. Parcurge testul de după lecție.
5. Fă laboratorul sau tema, dacă există.

### Etapa 1: Fundamente (Lecțiile 1 și 2)

**Obiectiv:** Înțelege ce este IA, cum s-a dezvoltat și cum reprezintă cunoștințele IA simbolică.

**Cerințe preliminare:** Nu este necesară nicio configurare pentru a citi Lecția 1. Lecția 2 include notebookuri, așa că finalizează mai întâi [configurarea](#set-up-your-computer) necesară.

| Ordine | Lecție | Activități | Frameworkuri | Timp estimat |
| -- | -- | -- | -- | -- |
| 1 | [Introducere și istoria IA](./lessons/1-Intro/README.md) | Teste, lectură, provocare. Tema (opțională): [Game Jam](./lessons/1-Intro/assignment.md), un eseu scurt. | Niciunul | 20–40 min, plus aproximativ 1 h pentru eseu |
| 2 | [Reprezentarea cunoștințelor și sisteme expert](./lessons/2-Symbolic/README.md) | Teste, lectură. Notebookuri: [Animale](./lessons/2-Symbolic/Animals.ipynb) (sistem expert), [Ontologia familiei](./lessons/2-Symbolic/FamilyOntology.ipynb), [Graf de concepte](./lessons/2-Symbolic/MSConceptGraph.ipynb). Tema (opțională): [Construiește o ontologie](./lessons/2-Symbolic/assignment.md). | Niciunul | 2–4 h pentru toate cele trei notebookuri |

**Punct de verificare.** Ești gata să continui când poți:

- Să explici diferența dintre IA slabă și IA puternică și să descrii testul Turing.
- Să deosebești abordarea de sus în jos de abordarea de jos în sus în IA.
- Să explici diferența dintre inferența directă și cea inversă într-un sistem expert.
- Să descrii ce este o ontologie și să dai un exemplu simplu.

### Etapa 2: Rețele neuronale (Lecțiile 3–5)

**Obiectiv:** Construiește manual o rețea neuronală, apoi vezi cum simplifică lucrurile frameworkurile. Învață să identifici supraînvățarea.

**Cerințe preliminare:** Python și Jupyter funcționale pe computerul tău. Alege acum TensorFlow sau PyTorch.

| Ordine | Lecție | Activități | Frameworkuri | Timp estimat |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Teste, lectură, [notebookul Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laborator: [clasificare multiclasă](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Un notebook | 1–2 h, laboratorul încă 1–3 h |
| 4 | [Perceptron multistrat și crearea propriului framework](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Teste, lectură, [notebookul OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laborator: [MNIST cu propriul framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Un notebook | 1–2 h, laboratorul încă 1–3 h |
| 5 | [Introducere în frameworkuri și supraînvățare](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Teste, lectură. Unul dintre: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow cu Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), sau [Keras (de nivel înalt)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laborator: [clasificare cu PyTorch sau TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5–3 h, laboratorul încă 1–3 h |

Prezentarea generală a [secțiunii](./lessons/3-NeuralNetworks/README.md) introduce modelul unui neuron. Dacă vrei să avansezi rapid, Lecția 5 spune că poți sări peste notebookurile de nivel scăzut și să treci direct la cel de nivel înalt.

**Punct de verificare.** Ești gata să continui când poți:

- Să descrii un neuron artificial ca fiind format din intrări, ponderi și o funcție de activare.
- Să explici cu propriile cuvinte ce fac coborârea gradientului și propagarea inversă.
- Să antrenezi un model pe cifrele MNIST și să-i raportezi acuratețea.
- Să spui cum poți detecta supraînvățarea și să numești o metodă de reducere a acesteia.

### Etapa 3: Viziune computerizată (Lecțiile 6–12, plus materiale suplimentare)

**Obiectiv:** Lucrează cu imagini: procesează-le, clasifică-le, generează-le, găsește obiecte în ele și etichetează pixelii.

**Cerințe preliminare:** Să stăpânești punctul de verificare al Etapei 2. Mai multe notebookuri de aici descarcă seturi de date sau modele preantrenate.

| Ordine | Lecție | Activități | Frameworkuri | Timp estimat |
| -- | -- | -- | -- | -- |
| 6 | [Introducere în viziunea computerizată. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Notebookul OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laborator: [detectează mișcarea cu flux optic](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1–2 h, laboratorul încă 1–3 h |
| 7 | [Rețele neuronale convoluționale](./lessons/4-ComputerVision/07-ConvNets/README.md) | Un notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) sau [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Lectură: [Arhitecturi CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laborator: [fețe de animale de companie](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1–2 h, laboratorul încă 1–3 h |
| 8 | [Rețele preantrenate și învățare prin transfer](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Un notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) sau [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Lectură: [Trucuri de antrenare](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Suplimentar: [Pisica adversarială](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laborator: [animale de companie Oxford](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5–3 h, laboratorul încă 1–3 h |
| 9 | [Autoencodere și VAE-uri](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Un notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) sau [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Tema este sarcina de la finalul notebookului TensorFlow. | PyTorch, TensorFlow | 1–2 h |
| 10 | [Rețele generative adversariale și transfer de stil](./lessons/4-ComputerVision/10-GANs/README.md) | Un notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) sau [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Opțional: [Transfer de stil](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5–3 h |
| 11 | [Detectarea obiectelor](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Ambele notebookuri prezintă lucruri diferite: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) și [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laborator: [detectarea capului](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1–2 h pentru fiecare notebook, laboratorul încă 1–3 h |
| 12 | [Segmentare semantică. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Un notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) sau [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laborator: [segmentarea corpului](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), pentru care trebuie să descarci manual un set de date de pe Kaggle. | PyTorch, TensorFlow | 1–2 h, laboratorul încă 1–3 h |
| Opțional | [Generează și editează imagini cu un model de imagini MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Notebookul MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Găzduit, necesită un cont Azure, costă bani pentru fiecare imagine și nu este validat în timp real. Consultă lecția pentru a afla modelul actual. | Model găzduit | 1–2 h, plus configurarea Azure |
| Suplimentar | [Rețele multimodale, CLIP și VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Notebookul CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Consultă lecția | 1–2 h |

Note pentru această etapă:

- Lecția 15 oferă și [antrenarea Word2Vec și FastText cu Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Îți antrenează propriii vectori și îi compară într-un clasificator de știri. Folosește [cerințele separate](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) cu Python 3.11 sau 3.12.
- Fișierul [README al Lecției 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) precizează că secțiunea VAE din notebookul TensorFlow folosește API-uri vechi, incompatibile cu Keras 3, și indică în schimb un exemplu Keras.
- Fișierul [README al Lecției 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) marchează articolele despre YOLO ca fiind istorice. Citește-le pentru a afla ideile de bază.
- Laboratorul MAI creează și editează imagini. Nu clasifică și nu detectează, așa că nu înlocuiește Lecțiile 7–12.

**Punct de verificare.** Ești gata să continui când poți:

- Să încarci o imagine cu OpenCV și să aplici un filtru sau o operație simplă.
- Să explici ce fac filtrele unei rețele convoluționale și ce este o arhitectură piramidală.
- Să descrii învățarea prin transfer și să folosești o rețea preantrenată ca extractor de caracteristici.
- Să explici cum se antrenează un generator și un discriminator unul împotriva celuilalt.
- Să definești IoU și suprimarea non-maximă și să spui ce adaugă segmentarea la detectare.

### Etapa 4: Procesarea limbajului natural (Lecțiile 13–20)

**Obiectiv:** Transformă textul în numere, învață reprezentări vectoriale ale cuvintelor, apoi treci de la rețele recurente la transformere și modele lingvistice.

**Cerințe preliminare:** Citește [fișierul README al secțiunii NLP](./lessons/5-NLP/README.md) înainte să instalezi ceva. Acesta explică particularitățile bibliotecilor și oferă sfaturi privind memoria GPU. Precizează că fișierele de cerințe ale lecțiilor sunt vechi și nu trebuie instalate fără modificări.

| Ordine | Lecție | Activități | Frameworkuri | Timp estimat |
| -- | -- | -- | -- | -- |
| 13 | [Reprezentarea textului. BoW și TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Un notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) sau [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Temă: [notebookuri](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1–2 h |
| 14 | [Reprezentări vectoriale. Word2Vec și GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Un notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) sau [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Temă: [notebookuri](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1–2 h |
| 15 | [Modelarea limbajului](./lessons/5-NLP/15-LanguageModeling/README.md) | Un notebook CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) sau [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laborator: [antrenează un model skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1–2 h, laboratorul încă 1–3 h |
| 16 | [Rețele neuronale recurente](./lessons/5-NLP/16-RNN/README.md) | Un notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) sau [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Temă: [notebookuri](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1–2 h |
| 17 | [Rețele recurente generative](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Un notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) sau [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laborator: [generare de text la nivel de cuvânt](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1–2 h, laboratorul încă 1–3 h |
| 18 | [Transformere și BERT](./lessons/5-NLP/18-Transformers/README.md) | Un notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) sau [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Temă: [consultă lecția](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1–2 h |
| 19 | [Recunoașterea entităților denumite](./lessons/5-NLP/19-NER/README.md) | [Notebookul NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laborator: [entități medicale](./lessons/5-NLP/19-NER/lab/README.md), pentru care trebuie să descarci un set de date după ce te înregistrezi. | Numai TensorFlow | 1–2 h, laboratorul încă 1–3 h |
| 20 | [Modele lingvistice mari preantrenate](./lessons/5-NLP/20-LangModels/README.md) | [Notebookul GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Rulează un model local. Opțiunea găzduită din lecție este opțională. | Numai PyTorch | 1–2 h |

Note pentru această etapă:

- Lecția 20 menționează mai multe modele ca repere istorice. Acestea arată cum s-a dezvoltat domeniul. Pentru un model găzduit actual, consultă lecția și calendarul de retragere la care face trimitere.
- README-ul secțiunii NLP recomandă un GPU pentru modelele mari și oferă sfaturi pentru problemele legate de memoria GPU.

**Punct de verificare.** Ești gata să continui când poți:

- Transforma o propoziție într-un vector de tip bag-of-words sau TF-IDF și să explici de ce TF-IDF reduce ponderea cuvintelor frecvente.
- Explica ce este o reprezentare vectorială a unui cuvânt și să folosești reprezentări preantrenate.
- Descrie cum reține cuvintele anterioare o celulă recurentă și un LSTM.
- Explica pe scurt mecanismul de autoatenție și să spui prin ce diferă BERT de o rețea recurentă.
- Spui ce măsoară perplexitatea și care este diferența dintre un model local și unul găzduit.

### Etapa 5: Alte tehnici (Lecțiile 21-23)

**Obiectiv:** Explorează abordări din afara curentului principal al rețelelor neuronale: evoluția, învățarea prin recompense și grupurile de agenți.

**Cunoștințe necesare:** Lecțiile 21 și 23 necesită puține cunoștințe din etapele anterioare. Lecția 22 se bazează pe lecțiile despre rețele neuronale.

| Ordine | Lecție | Ce să faci | Cadre de lucru | Durată estimată |
| -- | -- | -- | -- | -- |
| 21 | [Algoritmi genetici](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notepad cu algoritmi genetici](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Temă: [ecuație diofantică](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Un notepad | 1-2 h |
| 22 | [Învățare profundă prin consolidare](./lessons/6-Other/22-DeepRL/README.md) | Un notepad CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) sau [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laborator: [antrenează un Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5-3 h, laboratorul încă 1-3 h |
| 23 | [Sisteme multi-agent](./lessons/6-Other/23-MultiagentSystems/README.md) | Lectură și modele NetLogo. Temă: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Niciunul | 1-2 h |

Lecția 22 folosește Gymnasium. După ce încerci un notepad cu un algoritm de gradient de politică sau actor-critic, compară-l cu [Deep Q-Networks în PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), care învață valoarea fiecărei acțiuni. Alocă timp suplimentar pentru cele 400 de episoade de antrenare. Desenarea mediului pe ecran necesită biblioteci suplimentare și un afișaj. Rezultatele unei singure rulări cu o sămânță fixată nu demonstrează fiabilitatea în mai multe rulări.

**Punct de verificare.** Ești gata să continui când poți:

- Descrie pașii unui algoritm genetic: populație, selecție, încrucișare și mutație.
- Explică, cu cuvintele tale, ce înseamnă o politică și o recompensă în învățarea prin consolidare.
- Rulează un mediu Gymnasium și descrie ce observă și ce face agentul.
- Descrie ce simulează un model NetLogo și care îi sunt limitele.

### Etapa 6: Etică (Lecția 24)

**Obiectiv:** Învață principiile IA responsabile și de ce contează pentru ceea ce creezi.

**Cunoștințe necesare:** Textul lecției spune că în acest punct ai aproape terminat cursul, așa că funcționează cel mai bine ca ultima lecție. O poți citi mai devreme, dacă dorești.

| Ordine | Lecție | Ce să faci | Cadre de lucru | Durată estimată |
| -- | -- | -- | -- | -- |
| 24 | [Etica IA și IA responsabilă](./lessons/7-Ethics/README.md) | Chestionare, lectură și traseul Microsoft Learn asociat, pentru studiu individual. | Niciunul | 20-40 min |

**Punct de verificare.** Ești gata să termini cursul când poți:

- Numește cele șase principii ale IA responsabile prezentate în lecție și oferă câte un exemplu pentru fiecare.
- Explică de ce simpla echilibrare a datelor nu garantează echitatea.
- Numește două instrumente din Responsible AI Toolbox.

## Sfaturi pentru studiu

1. **Repornește și rulează tot.** Înainte să ai încredere într-un notepad, repornește nucleul și rulează fiecare celulă de la început. Pagina despre cum se rulează recomandă acest lucru, deoarece rezultatele vechi nu arată dacă actualul cod funcționează.
2. **Schimbă câte un singur lucru.** Multe notepad-uri includ provocări care îți cer să modifici codul. Schimbă o setare, rulează-l și notează ce s-a schimbat.
3. **Ține un jurnal de învățare.** După fiecare lecție, scrie trei rânduri: ce ai învățat, ce nu ai înțeles și ce vrei să încerci în continuare.
4. **Rezolvă chestionarele.** Primul chestionar îți spune la ce să fii atent. Al doilea arată ce ți-a rămas în minte.
5. **Alege un cadru de lucru.** Lecțiile spun că poți urma un singur cadru de lucru. Schimbarea lui pe parcurs face comparațiile dificile.
6. **Folosește o opțiune mai mică dacă antrenarea durează prea mult.** Ghidul de depanare sugerează folosirea datelor eșantion, iar README-ul NLP sugerează o dimensiune mai mică a mini-lotului atunci când memoria se epuizează. Citește rezultatele salvate în notepad dacă nu poți aștepta.
7. **Citește înainte să rulezi.** Examinează codul înainte de a-l rula și nu încărca notepad-uri sau fișiere de model din surse în care nu ai încredere.
8. **Păstrează mediile separate.** Dacă o lecție necesită o altă versiune a unei biblioteci, creează un mediu nou. Nu actualiza totul în mediul cursului.

## Continuă să înveți

### Microsoft Learn

README-ul cursului conține linkuri către aceste module și colecții:

- [Colecția Microsoft Learn pentru acest curs](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introducere în viziunea computerizată cu TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introducere în procesarea limbajului natural cu TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Adoptă principiile și practicile IA responsabile](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Începe să folosești aplicații și agenți IA în Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Dezvoltă aplicații IA generativă în Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Alte programe de studiu

README-ul cursului enumeră cursuri conexe de la aceeași echipă. Acestea sunt pași următori potriviți:

| Dacă vrei să înveți despre... | Încearcă |
| -- | -- |
| Învățare automată clasică | [ML pentru începători](https://aka.ms/ml-beginners) |
| Lucrul cu date | [Știința datelor pentru începători](https://aka.ms/datascience-beginners) |
| Aplicații de IA generativă | [IA generativă pentru începători](https://github.com/microsoft/generative-ai-for-beginners) |
| Agenți | [Agenți IA pentru începători](https://github.com/microsoft/ai-agents-for-beginners) |
| Protocolul Model Context | [MCP pentru începători](https://github.com/microsoft/mcp-for-beginners) |

Consultă secțiunea „Alte programe de studiu” din [README-ul cursului](./README.md) pentru lista completă.

### Comunitate

- Alătură-te [serverului Microsoft Foundry de pe Discord](https://discord.gg/nTYy5BXMWG) pentru a întâlni alți cursanți.
- Adresează întrebări despre produse pe [forumul Microsoft Foundry pentru dezvoltatori](https://aka.ms/foundry/forum).
- Alătură-te [discuțiilor despre curs](https://github.com/microsoft/AI-For-Beginners/discussions) sau [deschide o problemă](https://github.com/microsoft/AI-For-Beginners/issues) dacă găsești o greșeală.

## Probleme frecvente

Aceste articole se găsesc în [ghidul de depanare](./troubleshoot.md). Începe de acolo pentru a găsi pașii de urmat.

| Dacă întâmpini... | Citește |
| -- | -- |
| `ModuleNotFoundError` erori de import sau erori cauzate de versiunea greșită de Python | Probleme cu mediul Python (articolul 2) |
| `jupyter: command not found` | Jupyter nu este instalat (articolul 3) |
| conflicte de versiuni sau avertismente despre pachete incompatibile | Conflicte între versiunile dependențelor (articolul 4) |
| o configurație lipsă sau `KeyError` pentru o setare | Variabilele de mediu nu sunt setate (articolul 5) |
| un notepad care nu se deschide | Notepad-ul nu se deschide sau nu rulează (articolul 6) |
| nucleul se blochează sau repornește ori rămâi fără memorie | Blocarea sau înghețarea nucleului (articolul 7) |
| notepad-uri lente | Notepad-urile rulează lent (articolul 8) |
| clonarea eșuează | Depozitul nu se clonează corect (articolul 1) |

Încă ai probleme? Caută mai întâi în [problemele existente](https://github.com/microsoft/AI-For-Beginners/issues) apoi deschide o problemă nouă, menționând numele lecției și mesajul de eroare complet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->