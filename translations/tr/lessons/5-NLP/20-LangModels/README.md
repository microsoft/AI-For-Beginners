# Önceden Eğitilmiş Büyük Dil Modelleri

Önceki tüm görevlerimizde, etiketli bir veri kümesi kullanarak belirli bir görevi yerine getiren bir sinir ağı eğitiyorduk. BERT gibi büyük dönüştürücü modellerde, bir dil modeli oluşturmak için öz denetimli biçimde dil modellemesi kullanırız; ardından bu model, alana özgü ek eğitimle belirli bir alt görev için özelleştirilir. Ancak büyük dil modellerinin, alana özgü HİÇBİR eğitim almadan da birçok görevi çözebildiği gösterilmiştir. Bunu yapabilen modeller ailesine **GPT**: Üretken, Önceden Eğitilmiş Dönüştürücü denir.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Metin Üretimi ve Şaşkınlık

Bir sinir ağının, sonraki görevler için eğitim almadan genel görevleri yerine getirebilmesi fikri şu makalede sunulmuştur: [Dil Modelleri Denetimsiz Çoklu Görev Öğrenicileridir](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) makalesi. Temel fikir, diğer birçok görevin şu yöntem kullanılarak modellenebilmesidir: **metin üretimi**, çünkü metni anlamak, özünde onu üretebilmek demektir. Model, insan bilgisini kapsayan çok büyük miktarda metin üzerinde eğitildiğinden, çok çeşitli konular hakkında da bilgi sahibi olur.

> Metni anlamak ve üretebilmek, çevremizdeki dünya hakkında da bir şeyler bilmeyi gerektirir. İnsanlar da büyük ölçüde okuyarak öğrenir ve GPT ağı bu açıdan benzerdir.

Metin üretim ağları, sıradaki kelimenin olasılığını tahmin ederek çalışır: $$P(w_N)$$ Ancak sıradaki kelimenin koşulsuz olasılığı, bu kelimenin metin derlemindeki sıklığına eşittir. GPT bize sıradaki kelimenin **koşullu olasılığını** önceki kelimeler verildiğinde sunabilir: $$P(w_N | w_{n-1}, ..., w_0)$$

> Olasılıklar hakkında daha fazla bilgiyi şu kaynakta okuyabilirsiniz: [Yeni Başlayanlar için Veri Bilimi Müfredatı](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Dil üreten bir modelin kalitesi şu ölçüt kullanılarak tanımlanabilir: **şaşkınlık**. Bu, göreve özgü bir veri kümesi olmadan model kalitesini ölçmemizi sağlayan içsel bir ölçüttür. Şu kavrama dayanır: *bir cümlenin olasılığı* - model, gerçek olma olasılığı yüksek bir cümleye yüksek olasılık atar ((yani model onun karşısında **şaşkına dönmez** bu cümle yüzünden)), anlamı daha az olan cümlelere ise düşük olasılık atar (ör. *Bunu ne yapabilir??*). Modelimize gerçek bir metin derleminden cümleler verdiğimizde, bu cümlelerin yüksek olasılığa ve düşük **şaşkınlığa**. sahip olmasını bekleriz. Matematiksel olarak, test kümesinin normalize edilmiş ters olasılığı şeklinde tanımlanır:
$$
\mathrm{Şaşkınlık}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Metin üretimini şu aracı kullanarak deneyebilirsiniz: [Write With Transformer, eski GPT-2 modellerini çalıştıran bir Hugging Face demosu](https://transformer.huggingface.co/doc/gpt2-large)**. Bu eski bir demo olduğundan zaman zaman yavaş çalışabilir veya kullanılamayabilir. Bu düzenleyicide metninizi yazmaya başlar ve **[TAB]** tuşuna bastığınızda birkaç tamamlama seçeneği sunulur. Seçenekler çok kısaysa veya hoşunuza gitmediyse [TAB] tuşuna yeniden basın; daha uzun metinler de dâhil olmak üzere başka seçenekler sunulur.

## GPT Bir Model Ailesidir

GPT tek bir model değil, bunun yerine şu şirket tarafından geliştirilip eğitilmiş bir model koleksiyonudur: [OpenAI](https://openai.com). 

İşte geçmişten üç örnek. Bunlar model ailesinin nasıl büyüdüğünü gösterir; günümüzde kullanmanız için model önerisi değildir:

| [GPT-2](https://openai.com/index/better-language-models/) (2019'da duyuruldu) | [GPT-3](https://arxiv.org/abs/2005.14165) (2020'de tanıtıldı) | [GPT-4](https://arxiv.org/abs/2303.08774) (2023'te raporlandı) |
| -- | -- | -- |
| 8 milyon web sayfasından oluşan bir veri kümesi üzerinde eğitilmiş, 1,5 milyar parametreli, dönüştürücü tabanlı büyük bir dil modeli. | Otokeresif bir dil modeli (her sıradaki kelimeyi önceki kelimelerden tahmin eder) ve 175 milyar parametreye sahiptir. | Görsel ve metin girdilerini kabul edip metin çıktıları üreten çok modlu bir model. Teknik raporunda model boyutu açıklanmamıştır. |

Rakamlar, bağlantı verilen duyuru, makale ve rapordan alınmıştır. GPT-4 raporunda boyut belirtilmediğinden, GPT-4 için gördüğünüz parametre sayısı iddialarını doğrulanmamış kabul edin.

## Bir modeli yerel olarak çalıştırma veya barındırılan bir dağıtımı çağırma

Bir dil modeliyle çalışmanın iki yolu vardır:

* **Yerel model**: Model kendi bilgisayarınızda çalışır. Bu dersteki [örnek not defteri](GPT-PyTorch.ipynb) bu yolu izler: indirir [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), küçük, açık bir modeli (362 milyon parametreli ve Apache-2.0 lisanslı) bir metnin sıradaki kelimesini tahmin etmek üzere eğitilmiş bu modeli, Hugging Face `transformers` kitaplığıyla çalıştırır. Özgün OpenAI GPT modeli ("GPT-1", 2018) geçmişteki başlangıç noktasıdır; ancak not defterindeki istemleri izleyemeyecek kadar küçüktür. Azure hesabı, aboneliği veya API anahtarı gerekmez.
* **Barındırılan model**: Bir bulut hizmeti modeli sizin için çalıştırır. Microsoft Foundry'de kendi Azure aboneliğinizde bir *dağıtım* (yani adlandırılmış bir model uç noktası) oluşturup modeli adıyla çağırırsınız. Bu yol isteğe bağlıdır, Azure aboneliği gerektirir ve ücretli olabilir. Hizmet, modelleri şu takvime göre kullanımdan kaldırır: [yayımlanmış kullanımdan kaldırma takvimi](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), bu nedenle bir makalede veya eski bir öğreticide okuduğunuz model artık sunulmuyor olabilir. Dağıtımınızın hangi modeli ve sürümü kullandığını ve ne zaman kullanımdan kaldırılacağını kontrol edin.

İsteğe bağlı ek seçenekler: küçük bir modeli bilgisayarınızda şu araçla çalıştırın: [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)ya da barındırılan bir dağıtımı şu araçla deneyin: [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## İstem Mühendisliği

GPT, dili ve kodu anlamak üzere çok büyük miktarda veriyle eğitildiğinden, girdilere yanıt olarak çıktılar üretir (istemler). İstemler, modellere gerçekleştirecekleri görevler için talimatlar verilen GPT girdileri veya sorgularıdır. İstenen sonucu elde etmek için doğru sözcükleri, biçimleri, ifadeleri, hatta sembolleri seçerek en etkili istemi oluşturmanız gerekir. Bu yaklaşımın adı [İstem Mühendisliğidir](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Bu belgeler](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) istem mühendisliği hakkında daha fazla bilgi sunar.

## ✍️ Örnek Not Defteri: [GPT tarzı bir modelle denemeler](GPT-PyTorch.ipynb)

Öğrenmeye şu not defterlerinde devam edin:

* [Küçük bir GPT tarzı model ve Hugging Face Transformers ile metin üretme](GPT-PyTorch.ipynb)

## Sonuç

Yeni genel amaçlı, önceden eğitilmiş dil modelleri yalnızca dil yapısını modellemekle kalmaz, aynı zamanda büyük miktarda doğal dil içeriği de barındırır. Bu nedenle, bazı NLP görevlerini sıfır örnekli veya az örnekli ortamlarda etkili biçimde çözmek için kullanılabilirler.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->