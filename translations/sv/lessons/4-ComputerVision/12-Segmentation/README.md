# Segmentering

Vi har tidigare lärt oss om objektdetektering, som gör det möjligt att hitta objekt i bilden genom att förutsäga deras *begränsningsrutor*. Men för vissa uppgifter behöver vi inte bara begränsningsrutor, utan också mer exakt lokalisering av objekt. Den här uppgiften kallas  **segmentering**.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentering kan ses som **pixelklassificering**, medan för **varje** pixel i bilden måste vi förutsäga dess klass (*bakgrund* är en av klasserna). Det finns två huvudsakliga segmenteringsalgoritmer:

* **Semantisk segmentering** anger bara pixelns klass och skiljer inte mellan olika objekt av samma klass
* **Instanssegmentering** delar upp klasser i olika instanser.

Vid instanssegmentering är fåren olika objekt, men vid semantisk segmentering representeras alla får av en enda klass.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/sv/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Bild från [det här blogginlägget](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Det finns olika neurala arkitekturer för segmentering, men de har alla samma struktur. På sätt och vis liknar det den autokodare som du tidigare har lärt dig om, men i stället för att dekonstruera originalbilden är målet att dekonstruera en **mask**. Därför består ett segmenteringsnätverk av följande delar:

* **Kodare** extraherar egenskaper från indatabilden
* **Avkodare** omvandlar dessa egenskaper till **maskbilden**, med samma storlek och ett antal kanaler som motsvarar antalet klasser.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/sv/segm.92442f2cb42ff4fa.webp" width="80%">

> Bild från [den här publikationen](https://arxiv.org/pdf/2001.05566.pdf)

Vi bör särskilt nämna den förlustfunktion som används för segmentering. När vi använder klassiska autokodare behöver vi mäta likheten mellan två bilder, och vi kan använda medelkvadratfelet (MSE) för att göra det. Vid segmentering representerar varje pixel i målmaskbilden klassnumret (one-hot-kodat längs den tredje dimensionen), så vi behöver använda förlustfunktioner som är specifika för klassificering – korsentropiförlust, beräknad som medelvärde över alla pixlar. Om masken är binär används **binär korsentropiförlust** (BCE) .

> ✅ One-hot-kodning är ett sätt att koda en klassetikett som en vektor med en längd som motsvarar antalet klasser. Läs [den här artikeln](https://datagy.io/sklearn-one-hot-encode/) om tekniken.

## Segmentering för medicinsk bildbehandling

I den här lektionen ska vi se segmentering i praktiken genom att träna nätverket att känna igen mänskliga nevi (även kallade födelsemärken) i medicinska bilder. Bildkällan är databasen med dermoskopibilder PH², som beskrivs i [artikeln av Mendonça och kollegor från 2013](https://doi.org/10.1109/EMBC.2013.6610779). Länken till det tidigare arkivet är inte längre tillgänglig, och en aktuell auktoriserad nedladdning samt dess villkor har inte verifierats. Läs anvisningarna om datauppsättningen i någon av anteckningsböckerna innan du fortsätter. Datauppsättningen innehåller 200 bilder av tre klasser: typiskt nevus, atypiskt nevus och melanom. Alla bilder innehåller också en motsvarande **mask** som avgränsar nevuset.

> ✅ Den här tekniken passar särskilt bra för den här typen av medicinsk bildbehandling, men vilka andra tillämpningar i verkligheten kan du tänka dig?

<img alt="navi" src="../../../../../translated_images/sv/navi.2f20b727910110ea.webp"/>

> Bild från PH<sup>2</sup> -databasen

Vi tränar en modell att segmentera alla nevi från deras bakgrund.

## ✍️ Övningar: semantisk segmentering

Öppna anteckningsböckerna nedan för att lära dig mer om olika arkitekturer för semantisk segmentering, öva på att arbeta med dem och se dem i praktiken.

* [Semantisk segmentering med PyTorch](SemanticSegmentationPytorch.ipynb)
* [Semantisk segmentering med TensorFlow](SemanticSegmentationTF.ipynb)

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Sammanfattning

Segmentering är en mycket kraftfull teknik för bildklassificering som går bortom begränsningsrutor och klassificerar på pixelnivå. Tekniken används bland annat inom medicinsk bildbehandling.

## 🚀 Utmaning

Kroppssegmentering är bara en av de vanliga uppgifter vi kan utföra med bilder av människor. Andra viktiga uppgifter är **skelettdetektering** och **posdetektering**. Prova [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) -biblioteket för att se hur posdetektering kan användas.

## Repetition och självstudier

Den här [Wikipediaartikeln](https://wikipedia.org/wiki/Image_segmentation) ger en bra översikt över teknikens olika tillämpningar. Läs på egen hand mer om delområdena instanssegmentering och panoptisk segmentering inom det här forskningsfältet.

## [Uppgift](lab/README.md)

I den här laborationen kan du prova **segmentering av människokroppen** med hjälp av [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) från Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->