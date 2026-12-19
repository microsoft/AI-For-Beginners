# Pembelajaran Penguatan Mendalam

Pembelajaran penguatan (RL) dipandang sebagai salah satu paradigma dasar pembelajaran mesin, selain pembelajaran terawasi dan pembelajaran tak terawasi. Dalam pembelajaran terawasi, kita mengandalkan kumpulan data dengan hasil yang diketahui, sedangkan RL didasarkan pada **belajar dengan melakukan**. Sebagai contoh, saat pertama kali melihat permainan komputer, kita mulai bermain meskipun belum mengetahui aturannya, dan tak lama kemudian kita mampu meningkatkan keterampilan hanya dengan bermain dan menyesuaikan perilaku kita.

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Untuk melakukan RL, kita memerlukan:

* Sebuah **lingkungan** atau **simulator** yang menetapkan aturan permainan. Kita harus dapat menjalankan eksperimen di simulator dan mengamati hasilnya.
* Sebuah **Fungsi reward**, yang menunjukkan seberapa berhasil eksperimen kita. Dalam belajar memainkan permainan komputer, reward-nya adalah skor akhir kita.

Agen menggunakan reward untuk menyesuaikan perilakunya selama banyak episode, meskipun episode individual belum tentu menunjukkan peningkatan. Sebagian lingkungan memberikan umpan balik setelah setiap tindakan, sementara yang lain memberikan reward yang jarang atau tertunda. Satu reward tidak selalu menunjukkan seberapa besar kontribusi tindakan sebelumnya terhadap hasil akhir.

Dalam RL, biasanya kita melakukan banyak eksperimen. Dalam setiap eksperimen, kita perlu menyeimbangkan antara mengikuti strategi optimal yang sejauh ini telah kita pelajari (**eksploitasi**) dan menjelajahi kemungkinan state baru (**eksplorasi**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) adalah penerus OpenAI Gym yang terus dipelihara. Gymnasium menyediakan antarmuka umum untuk lingkungan seperti CartPole dan Mountain Car; beberapa lingkungan memerlukan paket tambahan. Lihat [panduan penggunaan dasar](https://gymnasium.farama.org/introduction/basic_usage/) untuk penyiapannya.

> Notebook CartPole di bawah ini menggunakan Gymnasium. Satu notebook menggunakan TensorFlow dan dua lainnya menggunakan PyTorch. Visualisasi opsional memerlukan `classic-control` tambahan (`pip install "gymnasium[classic-control]"`) dan layar. Hasil pelatihan bervariasi dari satu eksekusi ke eksekusi lainnya, dan agen mungkin memerlukan pelatihan tambahan sebelum dapat menjaga tiang tetap seimbang.

## Menyeimbangkan CartPole

Anda mungkin pernah melihat perangkat penyeimbang modern seperti *Segway* atau *Gyroscooters*. Perangkat tersebut dapat menyeimbangkan diri secara otomatis dengan menyesuaikan rodanya sebagai respons terhadap sinyal dari akselerometer atau giroskop. Di bagian ini, kita akan belajar menyelesaikan masalah serupa, yaitu menyeimbangkan tiang. Situasinya mirip dengan pemain sirkus yang perlu menyeimbangkan tiang di atas tangannya, tetapi penyeimbangan tiang ini hanya terjadi dalam 1D.

Versi sederhana dari penyeimbangan dikenal sebagai masalah **CartPole** Di dunia CartPole, kita memiliki kereta luncur horizontal yang dapat bergerak ke kiri atau ke kanan, dan tujuannya adalah menyeimbangkan tiang vertikal di atas kereta luncur itu saat bergerak.

<img alt="a cartpole" src="../../../../../translated_images/id/cartpole.f52a67f27e058170.webp" width="200"/>

Untuk membuat dan menggunakan lingkungan ini, kita memerlukan beberapa baris kode Python:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

Setiap lingkungan dapat diakses dengan cara yang sama persis:
* `env.reset()` memulai sebuah episode. Ini mengembalikan observasi pertama dan sebuah `info` kamus berisi informasi tambahan.
* `env.step(action)` mengambil tindakan dan mengembalikan lima nilai: observasi berikutnya, reward, `terminated`, `truncated` serta `info`.
  * `terminated` bernilai `True` saat tugas mencapai keadaan akhir. Di CartPole, ini terjadi ketika tiang terlalu miring atau kereta bergerak terlalu jauh dari pusat.
  * `truncated` bernilai `True` saat batas eksternal, seperti jumlah langkah maksimum, menghentikan episode.
  * Keduanya mengakhiri episode, jadi kita melakukan loop sampai `terminated or truncated`.

Mengapa ada dua penanda? Setelah batas waktu tercapai, tiang mungkin masih bisa terus seimbang, sehingga algoritme pembelajaran dapat menggunakan perkiraannya sendiri tentang reward yang masih akan diperoleh. Belajar dari perkiraan sendiri atas reward mendatang, alih-alih menunggu reward yang sebenarnya, disebut **bootstrap**. Setelah terjatuh, tidak ada lagi reward yang bisa diperoleh, jadi tidak ada yang perlu diperkirakan. Anda akan menemui gagasan ini lagi di notebook actor-critic.

Contoh ini berjalan tanpa layar dan menggunakan kebijakan acak, jadi tidak melatih agen. Untuk jendela visual, buat lingkungan terpisah dengan `render_mode="human"`; rendering memerlukan layar yang kompatibel dan dependensi classic-control.

> Banyak tutorial lama ditulis untuk versi sebelumnya dari paket `gym` , yang `step()` mengembalikan empat nilai. Jika Anda melihat `ValueError: too many values to unpack (expected 4)`, berarti kode tersebut mengharapkan empat nilai; Gymnasium mengembalikan lima nilai, seperti ditunjukkan di atas.

Dalam contoh di atas, kita melakukan tindakan acak pada setiap langkah, sehingga eksperimen berlangsung sangat singkat:

![CartPole yang tidak seimbang](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Tujuan algoritme RL adalah melatih model yang disebut **kebijakan** &pi; yang akan mengembalikan tindakan sebagai respons terhadap state tertentu. Kita juga dapat menganggap kebijakan bersifat probabilistik, misalnya, untuk state apa pun *s* dan tindakan *a* kebijakan akan mengembalikan probabilitas &pi;(*a*|*s*) bahwa kita sebaiknya mengambil tindakan *a* dalam state *s*.

## Algoritme Gradien Kebijakan

Cara paling jelas untuk memodelkan kebijakan adalah dengan membuat jaringan saraf yang menerima state sebagai masukan dan mengembalikan tindakan yang sesuai (atau lebih tepatnya, probabilitas semua tindakan). Dalam hal tertentu, tugas ini mirip dengan tugas klasifikasi biasa, dengan satu perbedaan besar: kita tidak mengetahui sebelumnya tindakan mana yang seharusnya diambil pada setiap langkah.

Gagasannya adalah memperkirakan probabilitas tersebut. Pada setiap langkah, kita menghitung **return terdiskonto**: reward pada langkah tersebut ditambah reward mendatang, yang diberi bobot berdasarkan pangkat berturut-turut dari &gamma; (misalnya, 0,99). Dengan demikian, reward yang lebih jauh di masa depan memiliki bobot lebih kecil dari sudut pandang langkah tersebut. Pembaruan kebijakan meningkatkan kemungkinan tindakan yang terkait dengan return lebih tinggi.

> Pelajari lebih lanjut tentang algoritme Gradien Kebijakan dan lihat cara kerjanya di [contoh notebook](CartPole-RL-TF.ipynb).

## Algoritme Actor-Critic

Versi pendekatan Gradien Kebijakan yang telah ditingkatkan disebut **Actor-Critic**. Gagasan utamanya adalah jaringan saraf dilatih untuk mengembalikan dua hal:

* Kebijakan, yang menentukan tindakan yang harus diambil. Bagian ini disebut **aktor**
* Perkiraan total reward yang dapat kita harapkan dalam state ini — bagian ini disebut **kritikus**.

Tidak seperti peran yang saling berlawanan dalam [GAN](../../4-ComputerVision/10-GANs/README.md), aktor dan kritikus bekerja sama: kritikus memperkirakan return yang diharapkan dan membantu melatih aktor. Keduanya dapat berbagi beberapa lapisan jaringan.

Karena kita mengetahui reward kumulatif yang sebenarnya dan hasil yang dikembalikan kritikus selama eksperimen, kita relatif mudah menyusun fungsi loss yang meminimalkan selisih di antara keduanya. Dengan begitu, kita memperoleh **loss kritikus**. Kita dapat menghitung **loss aktor** dengan menggunakan pendekatan yang sama seperti pada algoritme gradien kebijakan.

Setelah menjalankan salah satu algoritme tersebut, kita dapat mengharapkan CartPole berperilaku seperti ini:

![CartPole yang seimbang](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL Berbasis Nilai: Deep Q-Networks (DQN)

Metode gradien kebijakan, termasuk actor-critic, mempelajari **kebijakan** secara langsung. Keluarga algoritme RL lainnya mempelajari seberapa **bernilai** setiap tindakan, lalu menyimpulkan kebijakan dari nilai-nilai tersebut.

Objek utamanya adalah **fungsi Q** (Q adalah singkatan dari *quality (kualitas)*). *Q*(*s*, *a*) adalah total reward terdiskonto yang kita harapkan akan diperoleh jika kita mengambil tindakan *a* dalam state *s*, lalu terus bermain sebaik mungkin. Jika kita mengetahui *Q*, kebijakannya akan menjadi sederhana: di setiap state, kita cukup memilih tindakan dengan nilai tertinggi:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Di bagian Actor-Critic, *kritikus* memperkirakan nilai suatu **state** *V*(*s*). Fungsi Q serupa, tetapi memperkirakan nilai suatu **pasangan state-tindakan**, sehingga kita dapat memilih di antara tindakan tanpa aktor terpisah.

### Persamaan Bellman

Fungsi Q memiliki sifat rekursif yang menarik. Nilai dari mengambil tindakan *a* dalam state *s* adalah reward *r* yang langsung kita peroleh, ditambah nilai terdiskonto dari tindakan terbaik di state berikutnya *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Di sini, &gamma; adalah faktor diskonto yang sama dengan yang kita gunakan untuk gradien kebijakan. Q-learning klasik **Q-learning** menyimpan *Q* dalam sebuah tabel (satu baris untuk setiap state, satu kolom untuk setiap tindakan) dan berulang kali menggeser setiap entri agar mendekati ruas kanan persamaan ini. Laju pembelajaran &alpha; mengendalikan besarnya setiap pembaruan:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Tabel hanya berfungsi jika jumlah state sedikit. Dalam CartPole, state terdiri dari 4 angka kontinu, sehingga terdapat tak terhingga banyak state. Gagasan **Deep Q-Network (DQN)** adalah mengganti tabel dengan jaringan saraf yang menerima state dan mengembalikan satu nilai Q untuk setiap tindakan (untuk CartPole, dua angka: "dorong ke kiri" dan "dorong ke kanan"). Kita melatihnya seperti model regresi, dengan target yang berasal dari persamaan Bellman:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Notebook ini menggunakan **loss Huber** (`smooth_l1_loss` dengan ambang batas default sebesar 1): loss ini berbentuk kuadratik untuk kesalahan kecil dan linear untuk kesalahan besar, sehingga kesalahan besar yang sesekali terjadi memiliki pengaruh lebih kecil dibandingkan dengan galat kuadrat. Hanya `terminated` yang menghentikan reward mendatang. Pemotongan karena batas waktu mengakhiri loop episode, tetapi tetap memungkinkan bootstrap dari observasi terakhir.

### Trik agar DQN berfungsi

Melatih jaringan menggunakan prediksinya sendiri tidak stabil, karena target terus berubah saat kita belajar dan langkah-langkah berurutan dalam satu episode sangat berkorelasi (tidak seperti contoh yang diacak dalam kumpulan data biasa). Algoritme DQN, yang terkenal berkat [hasil DeepMind pada permainan Atari](https://www.nature.com/articles/nature14236), menggunakan tiga unsur untuk mengatasi hal ini:

* **Buffer replay**. Kita menyimpan setiap transisi (*s*, *a*, *r*, *s'*, *terminated*) dalam memori besar, lalu melatih model menggunakan batch acak kecil darinya. Cara ini mengurangi korelasi antarcontoh dalam batch dan memungkinkan kita menggunakan kembali setiap pengalaman berkali-kali.
* **Jaringan target**. Kita menyimpan salinan kedua jaringan yang hanya digunakan untuk menghitung target, lalu memperbaruinya secara perlahan (menyalin bobot sesekali, atau mencampurkannya sedikit pada setiap langkah). Target tetap tidak berubah untuk sementara, sehingga masalah regresi menjadi jauh lebih stabil.
* **&epsilon;Eksplorasi -greedy**. Dengan probabilitas &epsilon; kita mengambil tindakan acak; jika tidak, kita mengambil tindakan dengan nilai Q tertinggi. Kita memulai dengan &epsilon; mendekati 1 (sebagian besar berupa **eksplorasi**) lalu secara bertahap menguranginya (semakin lama semakin besar **eksploitasi**), tepat seperti keseimbangan yang kita bahas di awal pelajaran ini.

### Metode berbasis nilai vs. berbasis kebijakan

| | **Berbasis nilai** (Q-learning, DQN) | **Berbasis kebijakan** (Gradien Kebijakan, Actor-Critic) |
|---|---|---|
| Hal yang dipelajari jaringan | Nilai Q setiap tindakan | Probabilitas setiap tindakan (dan, untuk actor-critic, nilai state) |
| Cara memilih tindakan | Nilai Q tertinggi (kebijakannya *implisit*) | Mengambil sampel dari jaringan kebijakan (kebijakannya *eksplisit*) |
| Ruang tindakan | Hanya tindakan diskret (kita perlu mencari nilai maksimum atas semua tindakan) | Diskret atau kontinu |
| Eksplorasi | &epsilon;-greedy, ditambahkan secara manual | Berasal dari keacakan kebijakan itu sendiri |
| Penggunaan ulang data | Tinggi — pengalaman lama tetap berguna (buffer replay) | Rendah — biasanya setiap pengalaman digunakan untuk satu pembaruan |
| Kelemahan umum | Dapat tidak stabil dan sensitif terhadap hiperparameter | Varians tinggi, diperlukan banyak episode |

**Mana yang sebaiknya dipilih?** DQN cocok untuk sejumlah kecil tindakan diskret, seperti mendorong kereta CartPole ke kiri atau ke kanan. Untuk tindakan kontinu, seperti torsi sendi robot, pertimbangkan metode gradien kebijakan atau actor-critic yang dirancang untuk tindakan kontinu. Tabel ini menjelaskan implementasi pengantar, bukan setiap varian dari masing-masing metode.

## ✍️ Latihan: Gradien Kebijakan, Actor-Critic, dan DQN

Lanjutkan pembelajaran Anda dengan notebook berikut:

* [RL di TensorFlow](CartPole-RL-TF.ipynb)
* [RL di PyTorch](CartPole-RL-PyTorch.ipynb)
* [Deep Q-Network (DQN) di PyTorch](CartPole-DQN-PyTorch.ipynb)

### Catatan eksekusi DQN

**DIEKSEKUSI-PENUH, 12 Desember 2026:** Kesebelas sel kode berhasil dijalankan dalam kontainer Docker Linux baru tanpa akses jaringan, dengan Python 3.12.16, PyTorch 2.15.0+cu132 (CPU saja), Gymnasium 1.4.0, NumPy 1.26.4, dan Matplotlib 3.9.4. Kontainer dibatasi hingga dua CPU; PyTorch menggunakan satu thread CPU. Pelatihan dengan seed 0 menjalankan seluruh 400 episode dan 46.301 langkah lingkungan. Waktu pelatihan adalah 83,2 detik; keseluruhan notebook memerlukan 89,688 detik.

Rata-rata pelatihan terbaik selama 20 episode pada checkpoint yang dipilih adalah 282,4. Pada 10 episode evaluasi terpisah (seed 10000-10009), kebijakan greedy memperoleh rata-rata reward 277,6, simpangan baku 60,3, dan rentang 188–420. Baseline 50 episode dengan tindakan acak (seed 10000-10049) memperoleh rata-rata 20,2, simpangan baku 8,0, dan rentang 9–50. Notebook ini menyertakan keluaran sebenarnya dan plot pelatihan. Proses pelatihan ini menunjukkan hasil yang lebih baik daripada tindakan acak, tetapi **tidak** menyelesaikan CartPole pada batas 500 langkah.

**TIDAK DIJALANKAN:** Eksekusi GPU, rendering interaktif, sistem operasi lain, dan eksperimen tantangan opsional. Hasil ini menggambarkan satu seed pelatihan, bukan keandalan di berbagai seed atau jaminan hasil pada komputer lain.

## Tugas RL Lainnya

Saat ini, pembelajaran penguatan merupakan bidang penelitian yang berkembang pesat. Beberapa contoh menarik pembelajaran penguatan adalah:

* Mengajari komputer bermain **Game Atari**. Agen dapat menggunakan gambar layar sebagai observasi, dengan CNN untuk mengekstrak fitur; lingkungan menyediakan reward. Lingkungan Atari memerlukan `ale-py` terpisah; lihat [panduan instalasi Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Mengajari komputer bermain permainan papan, seperti Catur dan Go. Pada 2017, **AlphaZero** mempelajari catur, shogi, dan Go dari awal dengan bermain melawan dirinya sendiri, dan meningkat di setiap langkah.
* Di industri, RL digunakan untuk membuat sistem kontrol dari simulasi. Microsoft Project Bonsai dibuat untuk tujuan itu, tetapi sekarang tidak lagi tersedia (halaman produknya telah dihapus).

## Kesimpulan

Kita telah memperkenalkan tiga cara melatih agen berdasarkan reward: gradien kebijakan, pembelajaran actor-critic, dan Deep Q-Networks. Hasil bergantung pada lingkungan, algoritma, dan pilihan acak, sehingga proses pelatihan tidak selalu berhasil. Itu hal yang wajar dalam pembelajaran penguatan, dan mencoba lagi dengan pelatihan lebih lama atau pengaturan lain merupakan bagian dari prosesnya.

Untuk menilai agen secara adil:

* Catat versi pustaka, hiperparameter, lingkungan, dan seed acak yang Anda gunakan.
* Uji kebijakan yang telah dilatih dalam episode terpisah, menggunakan seed yang tidak dipakai saat pelatihan.
* Bandingkan dengan agen yang memilih tindakan secara acak.
* Laporkan rata-rata dan sebaran hasil kumulatif selama banyak episode dan beberapa proses pelatihan, bukan hanya skor terbaik Anda.

Seed memudahkan pengulangan proses, tetapi hasilnya masih dapat berbeda pada perangkat keras atau perangkat lunak lain.

Ini baru awal perjalanan Anda dalam RL. Tantangan dan Tugas di bawah ini memberi Anda kesempatan untuk berlatih, dan mengikuti kursus tersendiri adalah cara terbaik untuk mendalami materi.

## 🚀 Tantangan

Jelajahi aplikasi yang tercantum di bagian 'Tugas RL Lainnya' dan cobalah menerapkan salah satunya!

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Tinjauan & Belajar Mandiri

Pelajari lebih lanjut tentang pembelajaran penguatan klasik dalam [Kurikulum Machine Learning untuk Pemula](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Tonton [video hebat ini](https://www.youtube.com/watch?v=qv6UVOQ0F44) yang membahas bagaimana komputer dapat belajar bermain Super Mario.

## Tugas: [Latih Mountain Car](lab/README.md)

Tujuan Anda dalam tugas ini adalah melatih agen di lingkungan Gymnasium yang berbeda: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->