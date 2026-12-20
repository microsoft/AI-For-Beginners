# Uvod u neuronske mreže: perceptron

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Jedan od prvih pokušaja izrade nečega nalik modernoj neuronskoj mreži proveo je Frank Rosenblatt iz Cornellova aeronautičkog laboratorija 1957. godine. Bila je to hardverska izvedba nazvana „Mark-1“, osmišljena za prepoznavanje jednostavnih geometrijskih likova, kao što su trokuti, kvadrati i krugovi.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/hr/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/hr/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Slike [s Wikipedije](https://en.wikipedia.org/wiki/Perceptron)

Ulazna slika bila je predstavljena nizom fotoćelija dimenzija 20 × 20, pa je neuronska mreža imala 400 ulaza i jedan binarni izlaz. Jednostavna mreža sadržavala je jedan neuron, koji se naziva i **pragovna logička jedinica**. Težine neuronske mreže funkcionirale su poput potenciometara koje je trebalo ručno namještati tijekom faze učenja.

> ✅ Potenciometar je uređaj koji korisniku omogućuje namještanje otpora u strujnom krugu.

> New York Times tada je pisao o perceptronu: *zametak elektroničkog računala za koje [the Navy] očekuje da će moći hodati, govoriti, vidjeti, pisati, razmnožavati se i biti svjesno svojeg postojanja.*

## Model perceptrona

Pretpostavimo da naš model ima N značajki; tada bi ulazni vektor bio vektor veličine N. Perceptron je **model binarne klasifikacije** tj. može razlikovati dvije klase ulaznih podataka. Pretpostavit ćemo da će za svaki ulazni vektor x izlaz našeg perceptrona biti ili +1 ili -1, ovisno o klasi. Izlaz se izračunava formulom:

y(x) = f(w<sup>T</sup>x)

gdje je f stepenasta aktivacijska funkcija

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/hr/activation-func.b4924007c7ce7764.webp"/>

## Učenje perceptrona

Da bismo naučili perceptron, trebamo pronaći vektor težina w koji ispravno klasificira većinu vrijednosti, odnosno daje najmanju **pogrešku**. Ta je pogreška E definirana **kriterijem perceptrona** na sljedeći način:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

gdje:

* zbroj se računa za one podatkovne točke za učenje i koje su pogrešno klasificirane
* x<sub>i</sub> predstavlja ulazne podatke, a t<sub>i</sub> iznosi ili -1 ili +1 za negativne odnosno pozitivne primjere.

Ovaj se kriterij promatra kao funkcija težina w i trebamo ga minimizirati. Često se koristi metoda koja se naziva **gradijentni spust** pri čemu počinjemo s nekim početnim težinama w<sup>(0)</sup>, a zatim u svakom koraku ažuriramo težine prema formuli:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Ovdje &eta; je takozvana **stopa učenja**, i &nabla;E(w) označava **gradijent** od E. Nakon izračuna gradijenta dobivamo

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritam u Pythonu izgleda ovako:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Zaključak

U ovoj ste lekciji naučili što je perceptron, model binarne klasifikacije, i kako ga naučiti pomoću vektora težina.

## 🚀 Izazov

Ako želite pokušati izraditi vlastiti perceptron, isprobajte [referencu komponente Two-Class Averaged Perceptron](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) u [dizajneru Azure ML-a](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Ponavljanje i samostalno učenje

Da biste vidjeli kako perceptron možemo upotrijebiti za rješavanje jednostavnog problema, kao i problema iz stvarnog svijeta, te nastavili učiti, posjetite [Perceptron](Perceptron.ipynb) bilježnicu.

Evo zanimljivog [članka o perceptronima](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) također.

## [Zadatak](lab/README.md)

U ovoj smo lekciji implementirali perceptron za zadatak binarne klasifikacije i upotrijebili ga za razlikovanje dviju rukom napisanih znamenki. U ovoj se vježbi od vas traži da u potpunosti riješite problem klasifikacije znamenki, odnosno odredite koja znamenka najvjerojatnije odgovara zadanoj slici.

* [Upute](lab/README.md)
* [Bilježnica](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->