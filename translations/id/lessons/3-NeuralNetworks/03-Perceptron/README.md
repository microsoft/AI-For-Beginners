# Pengantar Jaringan Saraf: Perceptron

## [Kuis prapelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Salah satu upaya awal untuk menerapkan sesuatu yang mirip dengan jaringan saraf modern dilakukan oleh Frank Rosenblatt dari Cornell Aeronautical Laboratory pada tahun 1957. Implementasi perangkat keras ini disebut "Mark-1" dan dirancang untuk mengenali bentuk geometris sederhana, seperti segitiga, persegi, dan lingkaran.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/id/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/id/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Gambar [dari Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Gambar masukan direpresentasikan oleh susunan fotocell 20x20, sehingga jaringan saraf memiliki 400 masukan dan satu keluaran biner. Jaringan sederhana terdiri dari satu neuron, yang juga disebut **unit logika ambang**. Bobot jaringan saraf berfungsi seperti potensiometer yang perlu disetel secara manual selama tahap pelatihan.

> ✅ Potensiometer adalah perangkat yang memungkinkan pengguna menyetel resistansi suatu rangkaian.

> The New York Times menulis tentang perceptron pada saat itu: *embrio dari sebuah komputer elektronik yang [the Navy] diharapkan akan mampu berjalan, berbicara, melihat, menulis, bereproduksi, dan sadar akan keberadaannya.*

## Model Perceptron

Misalkan model kita memiliki N fitur. Dalam hal ini, vektor masukan akan memiliki ukuran N. Perceptron adalah model **klasifikasi biner** , yaitu model yang dapat membedakan dua kelas data masukan. Kita akan mengasumsikan bahwa untuk setiap vektor masukan x, keluaran perceptron bernilai +1 atau -1, bergantung pada kelasnya. Keluaran dihitung menggunakan rumus:

y(x) = f(w<sup>T</sup>x)

dengan f adalah fungsi aktivasi langkah

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/id/activation-func.b4924007c7ce7764.webp"/>

## Melatih Perceptron

Untuk melatih perceptron, kita perlu menemukan vektor bobot w yang mengklasifikasikan sebagian besar nilai dengan benar, yaitu menghasilkan nilai terkecil untuk **kesalahan**. Kesalahan E ini didefinisikan oleh **kriteria perceptron** sebagai berikut:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

dengan:

* penjumlahan dilakukan terhadap titik data pelatihan i yang salah diklasifikasikan
* x<sub>i</sub> adalah data masukan, dan t<sub>i</sub> bernilai -1 atau +1 untuk contoh negatif dan positif.

Kriteria ini dianggap sebagai fungsi dari bobot w, dan kita perlu meminimalkannya. Sering kali, metode yang disebut **penurunan gradien** digunakan. Kita memulai dengan bobot awal w<sup>(0)</sup>, lalu pada setiap langkah memperbarui bobot sesuai rumus:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Di sini &eta; adalah yang disebut **laju pembelajaran**, dan &nabla;E(w) menyatakan **gradien** E. Setelah menghitung gradien, kita memperoleh

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmanya dalam Python terlihat seperti ini:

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

Dalam pelajaran ini, Anda telah mempelajari perceptron, yaitu model klasifikasi biner, dan cara melatihnya menggunakan vektor bobot.

## 🚀 Tantangan

Jika Anda ingin mencoba membuat perceptron sendiri, cobalah [referensi komponen Perceptron Rata-Rata Dua Kelas](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) di [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Kuis pascapelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Tinjauan & Belajar Mandiri

Untuk melihat cara menggunakan perceptron dalam menyelesaikan masalah sederhana maupun masalah di kehidupan nyata, serta melanjutkan pembelajaran, buka [Perceptron](Perceptron.ipynb) notebook.

Berikut ini [artikel menarik tentang perceptron](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) juga.

## [Tugas](lab/README.md)

Dalam pelajaran ini, kita telah menerapkan perceptron untuk tugas klasifikasi biner dan menggunakannya untuk mengklasifikasikan dua digit tulisan tangan. Dalam praktik laboratorium ini, Anda diminta menyelesaikan masalah klasifikasi digit secara menyeluruh, yaitu menentukan digit mana yang paling mungkin sesuai dengan gambar yang diberikan.

* [Petunjuk](lab/README.md)
* [Notebook](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->