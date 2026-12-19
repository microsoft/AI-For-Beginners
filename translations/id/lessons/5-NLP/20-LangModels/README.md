# Model Bahasa Besar Pralatih

Dalam semua tugas sebelumnya, kita melatih jaringan saraf untuk melakukan tugas tertentu menggunakan himpunan data berlabel. Dengan model transformer besar seperti BERT, kita menggunakan pemodelan bahasa dalam pendekatan swa-supervisi untuk membangun model bahasa, yang kemudian dikhususkan untuk tugas hilir tertentu melalui pelatihan lebih lanjut yang spesifik untuk domain tersebut. Namun, telah terbukti bahwa model bahasa besar juga dapat menyelesaikan banyak tugas tanpa pelatihan spesifik domain APA PUN. Keluarga model yang mampu melakukannya disebut **GPT**: Generative Pre-Trained Transformer.

## [Kuis prakuliah](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Generasi Teks dan Perplexity

Gagasan bahwa jaringan saraf dapat melakukan tugas umum tanpa pelatihan hilir disajikan dalam [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) makalah. Gagasan utamanya adalah bahwa banyak tugas lain dapat dimodelkan menggunakan **generasi teks**, karena memahami teks pada dasarnya berarti mampu menghasilkannya. Karena model dilatih dengan teks dalam jumlah sangat besar yang mencakup pengetahuan manusia, model juga menjadi berpengetahuan tentang beragam topik.

> Memahami dan mampu menghasilkan teks juga berarti mengetahui sesuatu tentang dunia di sekitar kita. Orang-orang juga belajar dengan banyak membaca, dan dalam hal ini jaringan GPT serupa.

Jaringan generasi teks bekerja dengan memprediksi probabilitas kata berikutnya $$P(w_N)$$ Namun, probabilitas tak bersyarat dari kata berikutnya sama dengan frekuensi kata tersebut dalam korpus teks. GPT mampu memberikan kepada kita **probabilitas bersyarat** dari kata berikutnya, berdasarkan kata-kata sebelumnya: $$P(w_N | w_{n-1}, ..., w_0)$$

> Anda dapat membaca lebih lanjut tentang probabilitas dalam [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Kualitas model yang menghasilkan bahasa dapat ditentukan menggunakan **perplexity**. Ini adalah metrik intrinsik yang memungkinkan kita mengukur kualitas model tanpa himpunan data khusus untuk tugas tertentu. Metrik ini didasarkan pada gagasan tentang *probabilitas sebuah kalimat* - model memberikan probabilitas tinggi pada kalimat yang kemungkinan benar-benar nyata ((yaitu, model tidak **bingung** dengan kalimat itu), dan memberikan probabilitas rendah pada kalimat yang kurang masuk akal (misalnya, *Apakah ia bisa melakukan apa?*). Saat kita memberikan kalimat dari korpus teks nyata kepada model, kita mengharapkan kalimat tersebut memiliki probabilitas tinggi dan **perplexity rendah**. Secara matematis, metrik ini didefinisikan sebagai probabilitas terbalik yang dinormalisasi dari himpunan data uji:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Anda dapat bereksperimen dengan generasi teks menggunakan [Write With Transformer, demo Hugging Face yang menjalankan model GPT-2 versi lama](https://transformer.huggingface.co/doc/gpt2-large)**. Ini adalah demo lama, jadi terkadang mungkin berjalan lambat atau tidak tersedia. Di editor ini, Anda mulai menulis teks, lalu menekan **[TAB]** akan menawarkan beberapa opsi pelengkapan. Jika opsi tersebut terlalu pendek atau Anda kurang puas dengannya, tekan [TAB] lagi, dan Anda akan mendapatkan lebih banyak opsi, termasuk teks yang lebih panjang.

## GPT adalah sebuah keluarga model

GPT bukan satu model tunggal, melainkan kumpulan model yang dikembangkan dan dilatih oleh [OpenAI](https://openai.com). 

Berikut tiga contoh historis. Contoh-contoh ini menunjukkan perkembangan keluarga model tersebut dan bukan rekomendasi model yang sebaiknya digunakan saat ini:

| [GPT-2](https://openai.com/index/better-language-models/) (diumumkan pada 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (dijelaskan pada 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (dilaporkan pada 2023) |
| -- | -- | -- |
| Model bahasa berbasis transformer besar dengan 1,5 miliar parameter, dilatih menggunakan himpunan data yang terdiri dari 8 juta halaman web. | Model bahasa autoregresif (model ini memprediksi setiap kata berikutnya berdasarkan kata-kata sebelumnya) dengan 175 miliar parameter. | Model multimodal yang menerima masukan berupa gambar dan teks serta menghasilkan keluaran berupa teks. Laporan teknisnya tidak mengungkapkan ukuran model. |

Angka-angka tersebut berasal dari pengumuman, makalah, dan laporan yang ditautkan. Karena laporan GPT-4 tidak mencantumkan ukurannya, anggap jumlah parameter GPT-4 yang Anda lihat sebagai informasi yang belum terverifikasi.

## Jalankan model secara lokal atau gunakan deployment yang dihosting

Ada dua cara untuk menggunakan model bahasa:

* **Model lokal**: Model berjalan di komputer Anda sendiri. [notebook contoh](GPT-PyTorch.ipynb) dalam pelajaran ini menggunakan cara tersebut: notebook ini mengunduh [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), model terbuka berukuran kecil (362 juta parameter, lisensi Apache-2.0) yang dilatih untuk memprediksi kata berikutnya dalam teks, lalu menjalankannya dengan pustaka Hugging Face. GPT OpenAI yang asli `transformers` pustaka. GPT OpenAI yang asli ("GPT-1", 2018) adalah titik awal historis, tetapi ukurannya terlalu kecil untuk mengikuti prompt dalam notebook. Anda tidak memerlukan akun, langganan, atau kunci API Azure.
* **Model yang dihosting**: Layanan cloud menjalankan model untuk Anda. Di Microsoft Foundry, Anda membuat sebuah *deployment* (titik akhir model dengan nama tertentu) di langganan Azure Anda sendiri, lalu memanggilnya menggunakan nama tersebut. Opsi ini bersifat opsional, memerlukan langganan Azure, dan mungkin dikenai biaya. Layanan tersebut menghentikan model sesuai [jadwal penghentian yang diumumkan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), sehingga model yang Anda baca dalam makalah atau tutorial lama mungkin sudah tidak tersedia. Periksa model dan versi yang digunakan deployment Anda serta kapan model tersebut akan dihentikan.

Tambahan opsional: jalankan model kecil di komputer Anda dengan [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), atau coba deployment yang dihosting dengan [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Rekayasa Prompt

Karena GPT telah dilatih menggunakan data dalam jumlah sangat besar untuk memahami bahasa dan kode, GPT memberikan keluaran sebagai tanggapan atas masukan (prompt). Prompt adalah masukan atau kueri untuk GPT yang berisi instruksi kepada model tentang tugas yang harus dilakukannya. Untuk memperoleh hasil yang diinginkan, Anda memerlukan prompt yang paling efektif, yang melibatkan pemilihan kata, format, frasa, atau bahkan simbol yang tepat. Pendekatan ini disebut [Rekayasa Prompt](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Dokumentasi ini](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) memberikan informasi lebih lanjut tentang rekayasa prompt.

## ✍️ Notebook Contoh: [Bereksperimen dengan model bergaya GPT](GPT-PyTorch.ipynb)

Lanjutkan pembelajaran Anda melalui notebook berikut:

* [Menghasilkan teks dengan model kecil bergaya GPT dan Hugging Face Transformers](GPT-PyTorch.ipynb)

## Kesimpulan

Model bahasa pralatih umum yang baru tidak hanya memodelkan struktur bahasa, tetapi juga memuat bahasa alami dalam jumlah besar. Karena itu, model-model ini dapat digunakan secara efektif untuk menyelesaikan beberapa tugas NLP dalam pengaturan zero-shot atau few-shot.

## [Kuis pascakuliahan](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->