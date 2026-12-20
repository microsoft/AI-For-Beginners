# Model Bahasa Besar Pra-Latih

Dalam semua tugasan kita sebelum ini, kita melatih rangkaian neural untuk melaksanakan tugasan tertentu menggunakan set data berlabel. Dengan model transformer besar seperti BERT, kita menggunakan pemodelan bahasa secara penyeliaan kendiri untuk membina model bahasa, yang kemudiannya dikhususkan untuk tugasan hiliran tertentu melalui latihan lanjut yang khusus kepada domain. Walau bagaimanapun, telah dibuktikan bahawa model bahasa besar juga boleh menyelesaikan banyak tugasan tanpa SEBARANG latihan khusus domain. Keluarga model yang mampu berbuat demikian dipanggil **GPT**: Generative Pre-Trained Transformer.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Penjanaan Teks dan Perplexity

Idea bahawa rangkaian neural boleh melaksanakan tugasan umum tanpa latihan hiliran dibentangkan dalam [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) kertas kajian. Idea utamanya ialah banyak tugasan lain boleh dimodelkan menggunakan **penjanaan teks**, kerana memahami teks pada asasnya bermaksud mampu menghasilkannya. Oleh sebab model ini dilatih dengan sejumlah besar teks yang merangkumi pengetahuan manusia, model ini juga menjadi berpengetahuan tentang pelbagai bidang.

> Memahami dan mampu menghasilkan teks juga bermaksud mengetahui sesuatu tentang dunia di sekeliling kita. Manusia juga banyak belajar melalui pembacaan, dan rangkaian GPT juga serupa dalam hal ini.

Rangkaian penjanaan teks berfungsi dengan meramalkan kebarangkalian perkataan seterusnya $$P(w_N)$$ Walau bagaimanapun, kebarangkalian tanpa syarat bagi perkataan seterusnya sama dengan kekerapan perkataan itu dalam korpus teks. GPT boleh memberikan kita **kebarangkalian bersyarat** bagi perkataan seterusnya, berdasarkan perkataan sebelumnya: $$P(w_N | w_{n-1}, ..., w_0)$$

> Anda boleh membaca lebih lanjut tentang kebarangkalian dalam [Kurikulum Sains Data untuk Pemula](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Kualiti model penjanaan bahasa boleh ditakrifkan menggunakan **perplexity**. Ini ialah metrik intrinsik yang membolehkan kita mengukur kualiti model tanpa set data khusus tugasan. Metrik ini berasaskan konsep *kebarangkalian sesuatu ayat* - model memberikan kebarangkalian tinggi kepada ayat yang berkemungkinan benar-benar wujud (iaitu model tidak berasa **keliru** dengannya), dan memberikan kebarangkalian rendah kepada ayat yang kurang masuk akal (contohnya, *Bolehkah ia melakukan apa?*). Apabila kita memberikan model kita ayat daripada korpus teks sebenar, kita menjangkakan ayat tersebut mempunyai kebarangkalian tinggi dan **perplexity yang rendah**. Dari segi matematik, nilai ini ditakrifkan sebagai kebalikan kebarangkalian set ujian yang dinormalkan:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Anda boleh mencuba penjanaan teks menggunakan [Write With Transformer, demonstrasi Hugging Face yang menjalankan model GPT-2 versi lama](https://transformer.huggingface.co/doc/gpt2-large)**. Ini demonstrasi lama, jadi kadangkala ia mungkin perlahan atau tidak tersedia. Dalam editor ini, anda mula menulis teks, kemudian menekan **[TAB]** akan memberikan anda beberapa pilihan sambungan. Jika pilihan itu terlalu pendek atau anda tidak berpuas hati dengannya, tekan [TAB] sekali lagi untuk mendapatkan lebih banyak pilihan, termasuk bahagian teks yang lebih panjang.

## GPT ialah Sebuah Keluarga

GPT bukan satu model tunggal, tetapi merupakan koleksi model yang dibangunkan dan dilatih oleh [OpenAI](https://openai.com). 

Berikut ialah tiga contoh sejarah. Contoh-contoh ini menunjukkan perkembangan keluarga model tersebut dan bukanlah saranan model untuk digunakan pada masa kini:

| [GPT-2](https://openai.com/index/better-language-models/) (diumumkan pada 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (dihuraikan pada 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (dilaporkan pada 2023) |
| -- | -- | -- |
| Model bahasa besar berasaskan transformer dengan 1.5 bilion parameter, dilatih menggunakan set data yang terdiri daripada 8 juta halaman web. | Model bahasa autoregresif (model ini meramalkan setiap perkataan seterusnya berdasarkan perkataan sebelumnya) dengan 175 bilion parameter. | Model multimodal yang menerima input imej dan teks serta menghasilkan output teks. Laporan teknikalnya tidak mendedahkan saiz model. |

Angka-angka ini diambil daripada pengumuman, kertas kajian dan laporan yang dipautkan. Oleh sebab laporan GPT-4 tidak menyatakan saiznya, anggap sebarang bilangan parameter GPT-4 yang anda lihat sebagai belum disahkan.

## Jalankan model secara setempat atau panggil penggunaan hos

Terdapat dua cara untuk menggunakan model bahasa:

* **Model setempat**: Model berjalan pada komputer anda sendiri. Buku nota contoh [contoh](GPT-PyTorch.ipynb) dalam pelajaran ini menggunakan pendekatan ini: ia memuat turun [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), model terbuka yang kecil (362 juta parameter, lesen Apache-2.0) yang dilatih untuk meramalkan perkataan seterusnya dalam teks, kemudian menjalankannya menggunakan `transformers` pustaka. GPT asal OpenAI ("GPT-1", 2018) ialah titik permulaan sejarah, tetapi saiznya terlalu kecil untuk mengikuti gesaan dalam buku nota ini. Anda tidak memerlukan akaun, langganan atau kunci API Azure.
* **Model hos**: Perkhidmatan awan menjalankan model untuk anda. Dalam Microsoft Foundry, anda mencipta *penggunaan* (titik akhir model yang dinamakan) dalam langganan Azure anda sendiri dan memanggilnya menggunakan namanya. Pilihan ini tidak wajib, memerlukan langganan Azure dan mungkin dikenakan bayaran. Perkhidmatan ini menamatkan ketersediaan model mengikut [jadual penamatan yang diterbitkan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), jadi model yang anda baca dalam kertas kajian atau tutorial lama mungkin tidak lagi ditawarkan. Semak model dan versi yang digunakan oleh penggunaan anda serta tarikh penamatannya.

Pilihan tambahan: jalankan model kecil pada komputer anda dengan [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), atau cuba penggunaan hos dengan [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Kejuruteraan Prompt

Oleh sebab GPT telah dilatih menggunakan jumlah data yang sangat besar untuk memahami bahasa dan kod, GPT memberikan output sebagai respons kepada input (prompt). Prompt ialah input atau pertanyaan GPT yang memberikan arahan kepada model tentang tugasan yang perlu dilaksanakan. Untuk mendapatkan hasil yang dikehendaki, anda perlu menggunakan prompt yang paling berkesan, yang melibatkan pemilihan perkataan, format, frasa atau simbol yang sesuai. Pendekatan ini dipanggil [Kejuruteraan Prompt](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Dokumentasi ini](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) memberikan anda maklumat lanjut tentang kejuruteraan prompt.

## ✍️ Buku Nota Contoh: [Mencuba model gaya GPT](GPT-PyTorch.ipynb)

Teruskan pembelajaran anda dalam buku nota berikut:

* [Menjana teks dengan model gaya GPT yang kecil dan Hugging Face Transformers](GPT-PyTorch.ipynb)

## Kesimpulan

Model bahasa pra-latih umum yang baharu bukan sahaja memodelkan struktur bahasa, tetapi juga mengandungi sejumlah besar bahasa semula jadi. Oleh itu, model ini boleh digunakan dengan berkesan untuk menyelesaikan beberapa tugasan NLP dalam tetapan sifar-contoh atau beberapa-contoh.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->