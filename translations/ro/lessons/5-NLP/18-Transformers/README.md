# Mecanisme de atenție și Transformers

## [Chestionar înainte de curs](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Una dintre cele mai importante probleme **traducerea automată**, o sarcină esențială care stă la baza unor instrumente precum Google Translate. În această secțiune, ne vom concentra asupra traducerii automate sau, mai general, asupra oricărei *secvență-la-secvență* sarcini (numită și **transducție de propoziții**).

Cu RNN-urile, abordarea secvență-la-secvență este implementată cu două rețele recurente, în care o rețea, **codificatorul**, comprimă o secvență de intrare într-o stare ascunsă, în timp ce o altă rețea, **decodorul**, desfășoară această stare ascunsă într-un rezultat tradus. Această abordare are câteva probleme:

* Starea finală a rețelei codificatoare reține cu dificultate începutul unei propoziții, ceea ce duce la o calitate slabă a modelului pentru propoziții lungi
* Toate cuvintele dintr-o secvență au același impact asupra rezultatului. În realitate însă, anumite cuvinte din secvența de intrare au adesea un impact mai mare asupra ieșirilor secvențiale decât altele.

**Mecanismele de atenție** oferă o modalitate de a pondera impactul contextual al fiecărui vector de intrare asupra fiecărei predicții de ieșire a RNN-ului. Implementarea presupune crearea unor conexiuni directe între stările intermediare ale RNN-ului de intrare și ale RNN-ului de ieșire. Astfel, la generarea simbolului de ieșire y<sub>t</sub>, vom lua în considerare toate stările ascunse de intrare h<sub>i</sub>, cu coeficienți de ponderare diferiți &alpha;<sub>t,i</sub>.

![Imagine care prezintă un/model codificator-decodor cu un strat de atenție aditivă](../../../../../translated_images/ro/encoder-decoder-attention.7a726296894fb567.webp)

> Modelul codificator-decodor cu mecanism de atenție aditivă din [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), citat din [această postare de blog](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Matricea de atenție {&alpha;<sub>i,j</sub>} reprezintă gradul în care anumite cuvinte de intrare contribuie la generarea unui anumit cuvânt din secvența de ieșire. Mai jos este un exemplu de astfel de matrice:

![Imagine cu un exemplu de aliniere găsit de RNNsearch-50, preluată din Bahdanau - arviz.org](../../../../../translated_images/ro/bahdanau-fig3.09ba2d37f202a6af.webp)

> Imagine din [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig.3)

Mecanismele de atenție sunt responsabile pentru mare parte din performanțele actuale sau aproape actuale de ultimă generație în NLP. Totuși, adăugarea atenției mărește considerabil numărul de parametri ai modelului, ceea ce a dus la probleme de scalare pentru RNN-uri. O constrângere importantă în scalarea RNN-urilor este că natura recurentă a modelelor îngreunează gruparea în loturi și paralelizarea antrenării. Într-un RNN, fiecare element al unei secvențe trebuie procesat în ordine secvențială, ceea ce înseamnă că nu poate fi paralelizat cu ușurință.

![Un codificator citește caractere chinezești, în timp ce un decodor produce expresia în engleză „Knowledge is power”.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Imagine din [blogul Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Adoptarea mecanismelor de atenție, combinată cu această constrângere, a dus la crearea modelelor Transformer pe care le cunoaștem și le folosim astăzi, de la BERT (2018) până la familia GPT de modele lingvistice de mari dimensiuni.

## Modele Transformer

Una dintre ideile principale din spatele modelelor Transformer este evitarea naturii secvențiale a RNN-urilor și crearea unui model care poate fi paralelizat în timpul antrenării. Acest lucru se realizează prin implementarea a două idei:

* codificare pozițională
* utilizarea mecanismului de autoatenție pentru a surprinde tipare în locul RNN-urilor (sau al CNN-urilor) (de aceea lucrarea care prezintă modelele Transformer se numește *[Atenția este tot ce ai nevoie](https://arxiv.org/abs/1706.03762)*

### Codificare pozițională/Încorporări

Ideea codificării poziționale este următoarea. 
1. Când folosim RNN-uri, poziția relativă a tokenurilor este reprezentată de numărul de pași și, prin urmare, nu trebuie reprezentată explicit. 
2. Totuși, când trecem la mecanismul de atenție, trebuie să cunoaștem pozițiile relative ale tokenurilor dintr-o secvență. 
3. Pentru a obține codificarea pozițională, extindem secvența de tokenuri cu o secvență a pozițiilor tokenurilor în cadrul secvenței (adică o secvență de numere 0, 1, 2, ...; figura de mai jos începe numărătoarea de la 1, ceea ce funcționează la fel).
4. Apoi combinăm poziția tokenului cu un vector de încorporare a tokenului. Pentru a transforma poziția (întreagă) într-un vector, putem folosi diferite abordări:

* Încorporare antrenabilă, similară încorporării tokenurilor. Aceasta este abordarea pe care o vom folosi aici. Aplicăm straturi de încorporare atât tokenurilor, cât și pozițiilor acestora, obținând vectori de încorporare de aceleași dimensiuni, pe care apoi îi adunăm.
* Funcție fixă de codificare pozițională, așa cum este propusă în lucrarea originală.

<img src="../../../../../translated_images/ro/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Imagine realizată de autor

Rezultatul obținut prin încorporarea pozițională reprezintă atât tokenul original, cât și poziția acestuia în cadrul unei secvențe.

### Autoatenție cu mai multe capete

În continuare, trebuie să surprindem anumite tipare din secvența noastră. Pentru aceasta, modelele Transformer folosesc un mecanism de **autoatenție** care, în esență, aplică atenția aceleiași secvențe atât ca intrare, cât și ca ieșire. Aplicarea autoatenției ne permite să luăm în considerare **contextul** din cadrul propoziției și să vedem ce cuvinte sunt legate între ele. De exemplu, ne permite să vedem la ce cuvinte se referă pronumele prin coreferință, precum *it*, și, de asemenea, să luăm în considerare contextul:

![În „The animal didn't cross the street because it was too tired” („Animalul nu a traversat strada pentru că era prea obosit”), atenția acordată lui „it” este cea mai puternică pentru „animal”. Când „tired” este înlocuit cu „wide”, atenția este cea mai puternică pentru „street”.](../../../../../translated_images/ro/CoreferenceResolution.861924d6d384a7d6.webp)

> Imagine din [blogul Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

În modelele Transformer, folosim **atenția cu mai multe capete** pentru a oferi rețelei capacitatea de a surprinde mai multe tipuri de dependențe, de exemplu, relații între cuvinte pe termen lung și scurt, coreferințe și alte tipuri de relații.

[Notebookul TensorFlow](TransformersTF.ipynb) conține mai multe detalii despre implementarea straturilor Transformer.

### Atenție între codificator și decodor

În modelele Transformer, atenția este folosită în două locuri:

* Pentru a surprinde tipare în textul de intrare folosind autoatenția
* Pentru a realiza traducerea secvenței — este vorba despre stratul de atenție dintre codificator și decodor.

Atenția dintre codificator și decodor este foarte asemănătoare mecanismului de atenție folosit în RNN-uri, descris la începutul acestei secțiuni. Această diagramă animată explică rolul atenției dintre codificator și decodor.

![GIF animat care arată cum se efectuează evaluările în modelele Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Deoarece fiecare poziție de intrare este asociată independent cu fiecare poziție de ieșire, modelele Transformer se pot paraleliza mai bine decât RNN-urile, ceea ce permite crearea unor modele lingvistice mult mai mari și mai expresive. Fiecare cap de atenție poate fi folosit pentru a învăța diferite relații între cuvinte, îmbunătățind astfel sarcinile ulterioare de procesare a limbajului natural.

## BERT

**BERT** (Reprezentări de codificator bidirecțional din Transformers) este o rețea Transformer foarte mare, cu mai multe straturi: 12 straturi pentru *BERT-base*, și 24 pentru *BERT-large*. Modelul este mai întâi preantrenat pe un corpus mare de date textuale (Wikipedia + cărți) folosind antrenarea nesupravegheată (pentru a prezice cuvinte mascate într-o propoziție). În timpul preantrenării, modelul acumulează un nivel considerabil de înțelegere a limbajului, care poate fi apoi valorificat cu alte seturi de date prin ajustare fină. Acest proces se numește **învățare prin transfer**.

![BERT primește o propoziție cu un cuvânt mascat și prezice cuvântul pe baza ieșirii din poziția mascată.](../../../../../translated_images/ro/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Imagine [sursă](http://jalammar.github.io/illustrated-bert/)

## ✍️ Exerciții: Transformers

Continuă să înveți folosind următoarele notebookuri:

* [Transformers în PyTorch](TransformersPyTorch.ipynb)
* [Transformers în TensorFlow](TransformersTF.ipynb)

## Concluzie

În această lecție ai învățat despre Transformers și mecanismele de atenție, instrumente esențiale din setul de instrumente NLP. Există multe variante de arhitecturi Transformer, inclusiv BERT, DistilBERT, BigBird, GPT și altele, care pot fi ajustate fin. Pachetul [HuggingFace](https://github.com/huggingface/) oferă un depozit pentru antrenarea multora dintre aceste arhitecturi cu PyTorch. Transformers v5 nu mai acceptă TensorFlow, așadar [notebookul TensorFlow](TransformersTF.ipynb) implementează un bloc Transformer cu Keras și nu folosește modele Hugging Face.

## 🚀 Provocare

## [Chestionar după curs](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Recapitulare și studiu individual

* [Postare de blog](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), care explică lucrarea clasică [Atenția este tot ce ai nevoie](https://arxiv.org/abs/1706.03762) despre modelele Transformer.
* [O serie de postări de blog](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) despre modelele Transformer, care explică arhitectura în detaliu.

## [Temă](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->