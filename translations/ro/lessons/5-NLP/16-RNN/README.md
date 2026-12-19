# Rețele neuronale recurente

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/31)

În secțiunile anterioare, am folosit reprezentări semantice bogate ale textului și un clasificator liniar simplu aplicat peste încorporări. Această arhitectură surprinde sensul agregat al cuvintelor dintr-o propoziție, dar nu ia în considerare **ordinea** cuvintelor, deoarece operația de agregare aplicată peste încorporări elimină această informație din textul original. Deoarece aceste modele nu pot modela ordinea cuvintelor, ele nu pot rezolva sarcini mai complexe sau ambigue, precum generarea de text sau răspunsul la întrebări.

Pentru a surprinde sensul unei secvențe de text, trebuie să folosim o altă arhitectură de rețea neuronală, numită **rețea neuronală recurentă**, sau RNN. Într-o RNN, trecem propoziția prin rețea câte un simbol pe rând, iar rețeaua produce o anumită **stare**, pe care apoi o transmitem din nou rețelei împreună cu următorul simbol.

![RNN](../../../../../translated_images/ro/rnn.27f5c29c53d727b5.webp)

> Imagine realizată de autor

Având secvența de intrare de tokenuri X<sub>0</sub>,...,X<sub>n</sub>, RNN creează o secvență de blocuri de rețea neuronală și antrenează secvența cap-coadă folosind backpropagation. Fiecare bloc al rețelei primește ca intrare o pereche (X<sub>i</sub>,S<sub>i</sub>) și produce S<sub>i+1</sub> ca rezultat. Starea finală S<sub>n</sub> sau (ieșirea Y<sub>n</sub>) este transmisă unui clasificator liniar pentru a produce rezultatul. Toate blocurile rețelei au aceleași ponderi și sunt antrenate cap-coadă printr-o singură trecere de backpropagation.

Deoarece vectorii de stare S<sub>0</sub>,...,S<sub>n</sub> sunt transmiși prin rețea, aceasta poate învăța dependențele secvențiale dintre cuvinte. De exemplu, atunci când cuvântul *nu* apare undeva în secvență, rețeaua poate învăța să nege anumite elemente din vectorul de stare, rezultând negarea.

> ✅ Deoarece ponderile tuturor blocurilor RNN din imaginea de mai sus sunt partajate, aceeași imagine poate fi reprezentată printr-un singur bloc (în dreapta) cu o buclă recurentă de feedback, care transmite starea de ieșire a rețelei înapoi la intrare.

## Structura unei celule RNN

Să vedem cum este organizată o celulă RNN simplă. Aceasta primește starea anterioară S<sub>i-1</sub> și simbolul curent X<sub>i</sub> ca intrări și trebuie să producă starea de ieșire S<sub>i</sub> (și, uneori, ne interesează și o altă ieșire Y<sub>i</sub>, ca în cazul rețelelor generative).

O celulă RNN simplă are în interior două matrice de ponderi: una transformă un simbol de intrare (să-i spunem W), iar cealaltă transformă o stare de intrare (H). În acest caz, ieșirea rețelei se calculează astfel: &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), unde &sigma; este funcția de activare, iar b este termenul de bias suplimentar.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/ro/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Imagine realizată de autor

În multe cazuri, tokenurile de intrare trec printr-un strat de încorporare înainte de a intra în RNN, pentru a reduce dimensionalitatea. În acest caz, dacă dimensiunea vectorilor de intrare este *emb_size*, iar cea a vectorului de stare este *hid_size* - dimensiunea lui W este *emb_size*&times;*hid_size*, iar dimensiunea lui H este *hid_size*&times;*hid_size*.

## Memorie pe termen scurt și lung (LSTM)

Una dintre principalele probleme ale RNN-urilor clasice este așa-numita problemă a **gradienților care dispar** . Deoarece RNN-urile sunt antrenate cap-coadă printr-o singură trecere de backpropagation, le este dificil să propage eroarea către primele straturi ale rețelei, astfel că aceasta nu poate învăța relațiile dintre tokenuri aflate la distanță. Una dintre modalitățile de a evita această problemă este introducerea unei **gestionări explicite a stării** prin utilizarea așa-numitelor **porți**. Există două arhitecturi bine cunoscute de acest tip: **Memorie pe termen scurt și lung** (LSTM) și **Unitate de poartă recurentă** (GRU).

![Imagine care prezintă un exemplu de celulă LSTM](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Sursa imaginii: de stabilit

Rețeaua LSTM este organizată într-un mod asemănător cu RNN, însă există două stări transmise de la un strat la altul: starea propriu-zisă C și vectorul ascuns H. În fiecare unitate, vectorul ascuns H<sub>i</sub> este concatenat cu intrarea X<sub>i</sub>, iar împreună controlează ce se întâmplă cu starea C prin intermediul unor **porți**. Fiecare poartă este o rețea neuronală cu activare sigmoidă (și ieșire în intervalul [0,1]), care poate fi considerată o mască la nivel de bit atunci când este înmulțită cu vectorul de stare. Există următoarele porți (de la stânga la dreapta în imaginea de mai sus):

* Poarta **de uitare** primește un vector ascuns și determină ce componente ale vectorului C trebuie uitate și care trebuie păstrate.
* Poarta **de intrare** preia o parte din informațiile din vectorii de intrare și cei ascunși și le inserează în stare.
* Poarta **de ieșire** transformă starea printr-un strat liniar cu activare *tanh* , apoi selectează unele dintre componentele acesteia folosind un vector ascuns H<sub>i</sub> pentru a produce o nouă stare C<sub>i+1</sub>.

Componentele stării C pot fi considerate niște indicatori care pot fi activați și dezactivați. De exemplu, când întâlnim un nume precum *Alice* în secvență, putem presupune că se referă la un personaj de sex feminin și putem activa indicatorul din stare care semnalează că în propoziție există un substantiv feminin. Când întâlnim apoi expresii precum *și Tom*, vom activa indicatorul care arată că avem un substantiv la plural. Astfel, prin manipularea stării, putem ține evidența proprietăților gramaticale ale părților propoziției.

> ✅ O resursă excelentă pentru înțelegerea mecanismelor interne ale LSTM este acest articol foarte bun: [Înțelegerea rețelelor LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) de Christopher Olah.

## RNN-uri bidirecționale și multistrat

Am discutat despre rețele recurente care funcționează într-o singură direcție, de la începutul unei secvențe până la sfârșitul ei. Acest lucru pare firesc, deoarece seamănă cu felul în care citim și ascultăm vorbirea. Totuși, deoarece în multe situații practice putem accesa aleatoriu secvența de intrare, ar putea avea sens să efectuăm calculele recurente în ambele direcții. Aceste rețele se numesc **bidirecționale** RNN-uri. Când lucrăm cu o rețea bidirecțională, avem nevoie de doi vectori de stare ascunsă, câte unul pentru fiecare direcție.

O rețea recurentă, fie unidirecțională, fie bidirecțională, surprinde anumite tipare dintr-o secvență și le poate stoca într-un vector de stare sau le poate transmite către ieșire. La fel ca în cazul rețelelor convoluționale, putem construi un alt strat recurent peste primul, pentru a surprinde tipare de nivel superior și a construi pornind de la tiparele de nivel inferior extrase de primul strat. Astfel ajungem la noțiunea de **RNN multistrat** care constă din două sau mai multe rețele recurente, ieșirea stratului anterior fiind transmisă următorului strat ca intrare.

![Imagine care prezintă o rețea RNN LSTM multistrat](../../../../../translated_images/ro/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Imagine preluată din [această postare minunată](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) de Fernando López*

## ✍️ Exerciții: Încorporări

Continuă să înveți folosind următoarele notebookuri:

* [RNN-uri cu PyTorch](RNNPyTorch.ipynb)
* [RNN-uri cu TensorFlow](RNNTF.ipynb)

## Concluzie

În această unitate, am văzut că RNN-urile pot fi folosite pentru clasificarea secvențelor, dar, de fapt, pot aborda mult mai multe sarcini, precum generarea de text, traducerea automată și altele. Vom analiza aceste sarcini în unitatea următoare.

## 🚀 Provocare

Citește câteva materiale despre LSTM-uri și analizează aplicațiile acestora:

- [Memorie pe termen scurt și lung cu structură de grilă](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Arată, acordă atenție și descrie: generarea de legende pentru imagini neuronale
cu atenție vizuală](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Test după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Recapitulare și studiu individual

- [Înțelegerea rețelelor LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) de Christopher Olah.

## [Temă: Notebookuri](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->