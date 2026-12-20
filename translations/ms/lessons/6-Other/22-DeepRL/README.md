# Pembelajaran Pengukuhan Mendalam

Pembelajaran pengukuhan (RL) dianggap sebagai salah satu paradigma asas pembelajaran mesin, selain pembelajaran terselia dan pembelajaran tanpa penyelia. Dalam pembelajaran terselia, kita bergantung pada set data yang hasilnya diketahui, manakala RL berasaskan **pembelajaran melalui amalan**. Contohnya, apabila kita mula-mula melihat permainan komputer, kita mula bermain walaupun tidak mengetahui peraturannya, dan tidak lama kemudian kita dapat meningkatkan kemahiran hanya dengan bermain serta menyesuaikan tingkah laku kita.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Untuk melaksanakan RL, kita memerlukan:

* Satu **persekitaran** atau **simulator** yang menetapkan peraturan permainan. Kita sepatutnya dapat menjalankan eksperimen dalam simulator dan memerhatikan hasilnya.
* Satu **fungsi ganjaran**, yang menunjukkan sejauh mana eksperimen kita berjaya. Jika kita belajar bermain permainan komputer, ganjarannya ialah skor akhir kita.

Ejen menggunakan ganjaran untuk melaraskan tingkah lakunya sepanjang banyak episod, walaupun setiap episod tidak semestinya menunjukkan peningkatan. Sesetengah persekitaran memberikan maklum balas selepas setiap tindakan, manakala yang lain memberikan ganjaran yang jarang atau tertangguh. Satu ganjaran sahaja tidak semestinya menunjukkan sejauh mana tindakan terdahulu menyumbang kepada hasil akhir.

Semasa RL, kita biasanya menjalankan banyak eksperimen. Dalam setiap eksperimen, kita perlu mengimbangi antara mengikuti strategi optimum yang telah kita pelajari setakat ini (**eksploitasi**) dan meneroka keadaan baharu yang mungkin (**penerokaan**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) ialah pengganti OpenAI Gym yang diselenggara. Ia menyediakan antara muka umum kepada persekitaran seperti CartPole dan Mountain Car; sesetengah persekitaran memerlukan pakej tambahan. Lihat [panduan penggunaan asas](https://gymnasium.farama.org/introduction/basic_usage/) untuk persediaan.

> Buku nota CartPole di bawah menggunakan Gymnasium. Satu menggunakan TensorFlow dan dua menggunakan PyTorch. Visualisasi pilihan memerlukan `classic-control` tambahan (`pip install "gymnasium[classic-control]"`) serta paparan. Hasil latihan berbeza-beza bagi setiap larian, dan ejen mungkin memerlukan latihan tambahan sebelum dapat memastikan tiang kekal seimbang.

## Mengimbangkan CartPole

Anda mungkin pernah melihat peranti pengimbang moden seperti *Segway* atau *skuter giroskopik*. Peranti ini dapat mengimbangkan diri secara automatik dengan melaraskan rodanya sebagai tindak balas kepada isyarat daripada pecutan atau giroskop. Dalam bahagian ini, kita akan belajar menyelesaikan masalah yang serupa—mengimbangkan sebatang tiang. Situasi ini menyerupai seorang penghibur sarkas yang perlu mengimbangkan tiang di tangannya, tetapi pengimbangan tiang ini hanya berlaku dalam 1D.

Versi pengimbangan yang dipermudah dikenali sebagai masalah **CartPole** Dalam dunia CartPole, terdapat gelangsar mendatar yang boleh bergerak ke kiri atau kanan, dan matlamatnya ialah mengimbangkan tiang menegak di atas gelangsar itu semasa ia bergerak.

<img alt="a cartpole" src="../../../../../translated_images/ms/cartpole.f52a67f27e058170.webp" width="200"/>

Untuk mencipta dan menggunakan persekitaran ini, kita memerlukan beberapa baris kod Python:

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

Setiap persekitaran boleh dicapai dengan cara yang sama:
* `env.reset()` memulakan episod. Ia memulangkan pemerhatian pertama dan sebuah `info` kamus yang mengandungi maklumat tambahan.
* `env.step(action)` mengambil tindakan dan memulangkan lima nilai: pemerhatian seterusnya, ganjaran, `terminated`, `truncated` dan `info`.
  * `terminated` berlaku `True` apabila tugasan mencapai keadaan tamat. Dalam CartPole, ini berlaku apabila tiang condong terlalu jauh atau troli bergerak terlalu jauh dari pusat.
  * `truncated` berlaku `True` apabila had luaran, seperti bilangan langkah maksimum, menghentikan episod.
  * Kedua-duanya menamatkan episod, jadi kita mengulang gelung sehingga `terminated or truncated`.

Mengapa ada dua penanda? Selepas had masa dicapai, tiang mungkin masih boleh terus seimbang, jadi algoritma pembelajaran boleh menggunakan anggarannya sendiri tentang ganjaran yang masih akan diperoleh. Pembelajaran menggunakan anggaran sendiri tentang ganjaran masa depan, dan bukannya menunggu ganjaran sebenar, dipanggil **bootstrap**. Selepas terjatuh, tiada lagi ganjaran yang boleh diperoleh, jadi tiada apa-apa untuk dianggarkan. Anda akan menemui idea ini sekali lagi dalam buku nota actor-critic.

Contoh ini berjalan tanpa paparan dan menggunakan dasar rawak, jadi ia tidak melatih ejen. Untuk tetingkap visual, cipta persekitaran berasingan dengan `render_mode="human"`; pemaparan memerlukan paparan yang serasi dan kebergantungan classic-control.

> Banyak tutorial lama ditulis untuk versi terdahulu bagi pakej `gym` tersebut, yang `step()` memulangkan empat nilai. Jika anda melihat `ValueError: too many values to unpack (expected 4)`, kod itu menjangkakan empat nilai; Gymnasium memulangkan lima nilai, seperti yang ditunjukkan di atas.

Dalam contoh di atas, kita melakukan tindakan rawak pada setiap langkah, sebab itulah tempoh hayat eksperimen sangat singkat:

![CartPole yang tidak seimbang](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Matlamat algoritma RL adalah untuk melatih model—yang dipanggil **dasar** &pi; —yang akan memulangkan tindakan sebagai tindak balas kepada keadaan yang diberikan. Kita juga boleh menganggap dasar sebagai bersifat kebarangkalian; contohnya, bagi sebarang keadaan *s* dan tindakan *a* ia akan memulangkan kebarangkalian &pi;(*a*|*s*) bahawa kita patut mengambil tindakan *a* dalam keadaan *s*.

## Algoritma Kecerunan Dasar

Cara paling jelas untuk memodelkan dasar adalah dengan mencipta rangkaian neural yang menerima keadaan sebagai input dan memulangkan tindakan yang sepadan (atau lebih tepat, kebarangkalian bagi semua tindakan). Dari satu segi, kaedah ini serupa dengan tugasan pengelasan biasa, dengan satu perbezaan utama—kita tidak mengetahui terlebih dahulu tindakan yang patut diambil pada setiap langkah.

Idea di sini adalah untuk menganggarkan kebarangkalian tersebut. Bagi setiap langkah, kita mengira **pulangan terdiskaun**: iaitu ganjaran pada langkah itu ditambah ganjaran masa depan, yang diberatkan dengan kuasa berturutan bagi &gamma; (contohnya, 0.99). Oleh itu, ganjaran yang lebih jauh pada masa depan mempunyai pemberat yang lebih kecil dari sudut pandangan langkah tersebut. Kemas kini dasar meningkatkan kemungkinan tindakan yang dikaitkan dengan pulangan lebih tinggi.

> Ketahui lebih lanjut tentang algoritma Kecerunan Dasar dan lihat cara ia berfungsi dalam [buku nota contoh](CartPole-RL-TF.ipynb).

## Algoritma Actor-Critic

Versi pendekatan Kecerunan Dasar yang dipertingkat dipanggil **Actor-Critic**. Idea utamanya ialah rangkaian neural dilatih untuk memulangkan dua perkara:

* Dasar, yang menentukan tindakan yang perlu diambil. Bahagian ini dipanggil **aktor**
* Anggaran jumlah ganjaran yang boleh dijangka diperoleh dalam keadaan ini—bahagian ini dipanggil **pengkritik**.

Tidak seperti peranan yang saling bertentangan dalam [GAN](../../4-ComputerVision/10-GANs/README.md), aktor dan pengkritik bekerjasama: pengkritik menganggarkan pulangan yang dijangka dan membantu melatih aktor. Kedua-duanya boleh berkongsi beberapa lapisan rangkaian.

Oleh sebab kita mengetahui ganjaran terkumpul sebenar dan hasil yang dipulangkan oleh pengkritik semasa eksperimen, agak mudah untuk membina fungsi kehilangan yang meminimumkan perbezaan antara kedua-duanya. Ini akan memberikan kita **kehilangan pengkritik**. Kita boleh mengira **kehilangan aktor** menggunakan pendekatan yang sama seperti dalam algoritma kecerunan dasar.

Selepas menjalankan salah satu algoritma tersebut, kita boleh menjangkakan CartPole kita berkelakuan seperti ini:

![CartPole yang seimbang](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL Berasaskan Nilai: Rangkaian Q Mendalam (DQN)

Kaedah kecerunan dasar, termasuk actor-critic, mempelajari **dasar** secara langsung. Satu lagi kelompok algoritma RL mempelajari sejauh mana **bernilainya** setiap tindakan, kemudian memperoleh dasar daripada nilai tersebut.

Konsep utamanya ialah **fungsi Q** (Q bermaksud *kualiti*). *Q*(*s*, *a*) ialah jumlah ganjaran terdiskaun yang dijangka kita kumpulkan jika kita mengambil tindakan *a* dalam keadaan *s*, kemudian terus bermain sebaik mungkin. Jika kita mengetahui *Q*, dasarnya mudah sahaja—dalam setiap keadaan, kita hanya memilih tindakan dengan nilai tertinggi:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Dalam bahagian Actor-Critic, *pengkritik* menganggarkan nilai bagi sesuatu **keadaan** *V*(*s*). Fungsi Q adalah serupa, tetapi menganggarkan nilai bagi **pasangan keadaan-tindakan**, yang membolehkan kita memilih antara tindakan tanpa aktor yang berasingan.

### Persamaan Bellman

Fungsi Q mempunyai sifat rekursif yang menarik. Nilai mengambil tindakan *a* dalam keadaan *s* ialah ganjaran *r* yang kita peroleh serta-merta, ditambah nilai terdiskaun bagi tindakan terbaik dalam keadaan seterusnya *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Di sini &gamma; ialah faktor diskaun yang sama seperti yang kita gunakan untuk kecerunan dasar. Kaedah klasik **pembelajaran-Q** menyimpan *Q* dalam jadual (satu baris bagi setiap keadaan, satu lajur bagi setiap tindakan) dan berulang kali mengalihkan setiap entri ke arah sebelah kanan persamaan ini. Kadar pembelajaran &alpha; mengawal saiz setiap kemas kini:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Jadual hanya berfungsi apabila bilangan keadaan sedikit. Dalam CartPole, keadaan terdiri daripada 4 nombor berterusan, jadi terdapat bilangan keadaan yang tidak terhingga. Idea **Rangkaian Q Mendalam (DQN)** adalah untuk menggantikan jadual dengan rangkaian neural yang menerima keadaan dan memulangkan satu nilai Q bagi setiap tindakan (bagi CartPole, dua nilai: "tolak ke kiri" dan "tolak ke kanan"). Kita melatihnya seperti model regresi, dengan sasaran yang diperoleh daripada persamaan Bellman:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Buku nota ini menggunakan **kehilangan Huber** (`smooth_l1_loss` dengan ambang lalai 1): ia berbentuk kuadratik bagi ralat kecil dan linear bagi ralat besar, maka ralat besar yang sekali-sekala kurang mempengaruhinya berbanding ralat kuasa dua. Hanya `terminated` menyekat ganjaran masa depan. Pemotongan akibat had masa menamatkan gelung episod, tetapi masih membolehkan bootstrap daripada pemerhatian terakhir.

### Helah yang menjadikan DQN berkesan

Melatih rangkaian berdasarkan ramalannya sendiri tidak stabil kerana sasaran terus berubah semasa kita belajar, dan langkah berturutan dalam satu episod sangat berkorelasi (tidak seperti contoh yang dikocok dalam set data biasa). Algoritma DQN, yang menjadi terkenal melalui [hasil DeepMind dalam permainan Atari](https://www.nature.com/articles/nature14236), menggunakan tiga unsur untuk menangani perkara ini:

* **Penyangga main semula**. Kita menyimpan setiap peralihan (*s*, *a*, *r*, *s'*, *ditamatkan*) dalam memori yang besar dan melatih model menggunakan kelompok kecil rawak daripadanya. Ini mengurangkan korelasi antara contoh dalam satu kelompok dan membolehkan setiap pengalaman digunakan semula berkali-kali.
* **Rangkaian sasaran**. Kita menyimpan salinan kedua rangkaian yang digunakan hanya untuk mengira sasaran, dan mengemas kininya secara perlahan (menyalin pemberat sekali-sekala, atau mengadunkannya sedikit pada setiap langkah). Sasaran kekal tidak berubah buat sementara waktu, menjadikan masalah regresi jauh lebih stabil.
* **&epsilon;penerokaan ε-greedy**. Dengan kebarangkalian &epsilon; kita mengambil tindakan rawak; jika tidak, kita mengambil tindakan dengan nilai Q tertinggi. Kita bermula dengan &epsilon; hampir 1 (kebanyakannya **penerokaan**) dan mengurangkannya secara beransur-ansur (semakin banyak **eksploitasi**), iaitu keseimbangan yang kita bincangkan pada permulaan pelajaran ini.

### Kaedah berasaskan nilai berbanding kaedah berasaskan dasar

| | **Berasaskan nilai** (pembelajaran-Q, DQN) | **Berasaskan dasar** (Kecerunan Dasar, Actor-Critic) |
|---|---|---|
| Perkara yang dipelajari oleh rangkaian | Nilai Q bagi setiap tindakan | Kebarangkalian bagi setiap tindakan (dan, bagi actor-critic, nilai keadaan) |
| Cara kita memilih tindakan | Nilai Q tertinggi (dasarnya *tersirat*) | Mengambil sampel daripada rangkaian dasar (dasarnya *tersurat*) |
| Ruang tindakan | Tindakan diskret sahaja (kita perlu mencari nilai maksimum bagi tindakan) | Diskret atau berterusan |
| Penerokaan | &epsilon;ε-greedy, ditambah secara manual | Terhasil daripada kerawakan dasar itu sendiri |
| Penggunaan semula data | Tinggi—pengalaman lama kekal berguna (penyangga main semula) | Rendah—biasanya setiap pengalaman digunakan untuk satu kemas kini |
| Kelemahan lazim | Boleh menjadi tidak stabil dan sensitif terhadap hiperparameter | Varians tinggi, memerlukan banyak episod |

**Yang manakah patut anda pilih?** DQN ialah pilihan untuk sebilangan kecil tindakan diskret, seperti menolak troli CartPole ke kiri atau kanan. Untuk tindakan berterusan, seperti daya kilas sendi robot, pertimbangkan kaedah kecerunan dasar atau actor-critic yang direka untuk tindakan berterusan. Jadual ini menerangkan pelaksanaan pengenalan ini, bukan setiap variasi bagi setiap kaedah.

## ✍️ Latihan: Kecerunan Dasar, Actor-Critic dan DQN

Teruskan pembelajaran anda dalam buku nota berikut:

* [RL dalam TensorFlow](CartPole-RL-TF.ipynb)
* [RL dalam PyTorch](CartPole-RL-PyTorch.ipynb)
* [Rangkaian Q Mendalam (DQN) dalam PyTorch](CartPole-DQN-PyTorch.ipynb)

### Rekod pelaksanaan DQN

**DILAKSANAKAN SEPENUHNYA, 12 Disember 2026:** Kesemua 11 sel kod berjaya dijalankan dalam bekas Docker Linux baharu tanpa akses rangkaian, menggunakan Python 3.12.16, PyTorch 2.15.0+cu132 (CPU sahaja), Gymnasium 1.4.0, NumPy 1.26.4 dan Matplotlib 3.9.4. Bekas itu dihadkan kepada dua CPU; PyTorch menggunakan satu utas CPU. Benih latihan 0 menjalankan kesemua 400 episod dan 46,301 langkah persekitaran. Masa latihan ialah 83.2 saat; keseluruhan buku nota mengambil masa 89.688 saat.

Purata latihan terbaik 20 episod bagi checkpoint yang dipilih ialah 282.4. Dalam 10 episod penilaian berasingan (benih 10000-10009), dasar tamak memperoleh ganjaran purata 277.6, sisihan piawai 60.3 dan julat 188-420. Garis dasar rawak 50 episod dengan (benih 10000-10049) memperoleh purata 20.2, sisihan piawai 8.0 dan julat 9-50. Notebook ini menyertakan output sebenar dan plot latihan. Larian ini menunjukkan peningkatan berbanding tindakan rawak, tetapi **tidak** menyelesaikan CartPole pada had 500 langkahnya.

**TIDAK DIJALANKAN:** Pelaksanaan GPU, pemaparan interaktif, sistem pengendalian lain dan eksperimen cabaran pilihan. Keputusan ini menggambarkan satu benih latihan, bukannya kebolehpercayaan merentas benih atau jaminan untuk komputer lain.

## Tugasan RL Lain

Pembelajaran Pengukuhan kini merupakan bidang penyelidikan yang berkembang pesat. Antara contoh menarik pembelajaran pengukuhan ialah:

* Mengajar komputer bermain **Permainan Atari**. Ejen boleh menggunakan imej skrin sebagai pemerhatian, dengan CNN untuk mengekstrak ciri; persekitaran memberikan ganjaran. Persekitaran Atari memerlukan `ale-py` pakej berasingan; lihat [panduan pemasangan Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Mengajar komputer bermain permainan papan, seperti Catur dan Go. Pada tahun 2017, **AlphaZero** mempelajari catur, shogi dan Go dari awal dengan bermain menentang dirinya sendiri, dan bertambah baik pada setiap langkah.
* Dalam industri, RL digunakan untuk mencipta sistem kawalan daripada simulasi. Project Bonsai Microsoft dibina untuk tujuan itu, tetapi kini tidak lagi tersedia (halaman produknya telah dialih keluar).

## Kesimpulan

Kita telah memperkenalkan tiga cara untuk melatih ejen menggunakan ganjaran: kecerunan dasar, pembelajaran aktor-pengkritik dan Deep Q-Networks. Keputusan bergantung pada persekitaran, algoritma dan pilihan rawak, jadi sesuatu larian latihan tidak semestinya berjaya. Hal ini biasa dalam pembelajaran pengukuhan, dan mencuba lagi dengan latihan tambahan atau tetapan lain merupakan sebahagian daripada prosesnya.

Untuk menilai ejen dengan adil:

* Catat versi pustaka, hiperparameter, persekitaran dan benih rawak yang anda gunakan.
* Uji dasar yang telah dilatih dalam episod berasingan, dengan benih yang tidak digunakan semasa latihan.
* Bandingkannya dengan ejen yang memilih tindakan secara rawak.
* Laporkan purata dan sebaran pulangan merentas banyak episod dan beberapa larian latihan, bukan hanya skor terbaik anda.

Benih memudahkan sesuatu larian diulang, tetapi keputusan masih boleh berbeza pada perkakasan atau perisian lain.

Ini hanyalah permulaan perjalanan anda dalam RL. Cabaran dan Tugasan di bawah membolehkan anda berlatih, dan kursus berasingan ialah cara terbaik untuk mendalami bidang ini.

## 🚀 Cabaran

Terokai aplikasi yang disenaraikan dalam bahagian 'Tugasan RL Lain' dan cuba laksanakan salah satu daripadanya!

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Ulang Kaji & Pembelajaran Kendiri

Ketahui lebih lanjut tentang pembelajaran pengukuhan klasik dalam [Kurikulum Pembelajaran Mesin untuk Pemula kami](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Tonton [video hebat ini](https://www.youtube.com/watch?v=qv6UVOQ0F44) yang menerangkan cara komputer boleh belajar bermain Super Mario.

## Tugasan: [Latih Mountain Car](lab/README.md)

Matlamat anda dalam tugasan ini ialah melatih ejen dalam persekitaran Gymnasium yang berbeza: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->