# Pengenalan kepada Rangkaian Neural: Perceptron

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Salah satu percubaan terawal untuk melaksanakan sesuatu yang menyerupai rangkaian neural moden dilakukan oleh Frank Rosenblatt dari Makmal Aeronautik Cornell pada tahun 1957. Ia merupakan pelaksanaan perkakasan yang dipanggil "Mark-1", direka untuk mengenali bentuk geometri asas seperti segi tiga, segi empat sama dan bulatan.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/ms/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/ms/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Imej [daripada Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Imej input diwakili oleh susunan sel foto 20x20, jadi rangkaian neural itu mempunyai 400 input dan satu output binari. Rangkaian ringkas mengandungi satu neuron, yang juga dipanggil **unit logik ambang**. Pemberat rangkaian neural berfungsi seperti potensiometer yang memerlukan pelarasan manual semasa fasa latihan.

> ✅ Potensiometer ialah peranti yang membolehkan pengguna melaraskan rintangan litar.

> The New York Times menulis tentang perceptron pada masa itu: *embrio komputer elektronik yang [the Navy] dijangka akan dapat berjalan, bercakap, melihat, menulis, membiak dan menyedari kewujudannya.*

## Model Perceptron

Katakan kita mempunyai N ciri dalam model kita, yang bermaksud vektor input bersaiz N. Perceptron ialah model **pengelasan binari** , iaitu model yang dapat membezakan antara dua kelas data input. Kita akan mengandaikan bahawa bagi setiap vektor input x, output perceptron kita ialah sama ada +1 atau -1, bergantung pada kelasnya. Output akan dikira menggunakan formula:

y(x) = f(w<sup>T</sup>x)

dengan f ialah fungsi pengaktifan langkah

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/ms/activation-func.b4924007c7ce7764.webp"/>

## Melatih Perceptron

Untuk melatih perceptron, kita perlu mencari vektor pemberat w yang mengelaskan kebanyakan nilai dengan betul, iaitu menghasilkan **ralat**. yang paling kecil. Ralat E ini ditakrifkan oleh **kriteria perceptron** seperti berikut:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

dengan:

* jumlah tersebut diambil daripada titik data latihan i yang menghasilkan pengelasan yang salah
* x<sub>i</sub> ialah data input, dan t<sub>i</sub> sama ada -1 atau +1 masing-masing untuk contoh negatif dan positif.

Kriteria ini dianggap sebagai fungsi pemberat w, dan kita perlu meminimumkannya. Selalunya, kaedah yang dipanggil **penurunan kecerunan** digunakan. Kita bermula dengan beberapa pemberat awal w<sup>(0)</sup>, kemudian pada setiap langkah, kita mengemas kini pemberat mengikut formula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Di sini &eta; ialah apa yang dipanggil **kadar pembelajaran**, dan &nabla;E(w) menandakan **kecerunan** bagi E. Selepas kita mengira kecerunan, kita memperoleh

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritma dalam Python kelihatan seperti ini:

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

## Kesimpulan

Dalam pelajaran ini, anda telah mempelajari tentang perceptron, iaitu model pengelasan binari, dan cara melatihnya menggunakan vektor pemberat.

## 🚀 Cabaran

Jika anda ingin mencuba membina perceptron anda sendiri, cuba [rujukan komponen Perceptron Purata Dua Kelas](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) dalam [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Ulasan & Pembelajaran Kendiri

Untuk melihat cara kita boleh menggunakan perceptron bagi menyelesaikan masalah ringkas serta masalah dunia sebenar, dan untuk meneruskan pembelajaran, pergi ke [Perceptron](Perceptron.ipynb) buku nota.

Berikut ialah satu [artikel menarik tentang perceptron](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) juga.

## [Tugasan](lab/README.md)

Dalam pelajaran ini, kita telah melaksanakan perceptron untuk tugas pengelasan binari dan menggunakannya untuk mengelaskan antara dua digit tulisan tangan. Dalam makmal ini, anda diminta menyelesaikan masalah pengelasan digit sepenuhnya, iaitu menentukan digit yang paling berkemungkinan sepadan dengan imej yang diberikan.

* [Arahan](lab/README.md)
* [Buku nota](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->