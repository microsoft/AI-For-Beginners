# Melatih Mountain Car untuk Melarikan Diri

Tugasan Makmal daripada [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugasan

Matlamat anda adalah untuk melatih ejen RL mengawal [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) dalam Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/ms/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Persekitaran

Mountain Car terdiri daripada sebuah kereta yang terperangkap di dalam lembah. Matlamatnya adalah untuk sampai ke bendera di bukit sebelah kanan. Tindakannya ialah memecut ke kiri, memecut ke kanan atau tidak memecut. Pemerhatiannya ialah kedudukan dan halaju. Setiap langkah memberikan ganjaran sebanyak -1; satu episod tamat apabila matlamat dicapai atau dipendekkan apabila had masa dicapai.

## Buku Nota Permulaan

Mulakan makmal dengan membuka [MountainCar.ipynb](MountainCar.ipynb)

## Perkara yang perlu dilakukan

Sesuaikan kod CartPole daripada pelajaran untuk Mountain Car. Gymnasium memberikan setiap persekitaran antara muka yang sama, tetapi algoritma anda tetap perlu sesuai dengan pemerhatian, tindakan, ganjaran dan syarat penamat setiap persekitaran. Mountain Car mempunyai dua pemerhatian (kedudukan dan halaju) serta tiga tindakan, dan ganjarannya berbeza daripada ganjaran CartPole.

Setelah selesai, uji dasar terlatih anda dalam banyak episod berasingan dan bandingkannya dengan garis dasar rawak daripada buku nota. Catat nilai benih dan tetapan anda supaya orang lain boleh mengulangi larian anda.

## Kesimpulan

Gymnasium memberikan setiap persekitaran antara muka yang sama, jadi mencuba algoritma RL pada persekitaran baharu selalunya mudah. Namun, anda tetap perlu memastikan algoritma itu sesuai dengan pemerhatian, tindakan dan ganjaran persekitaran tersebut.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->