# Förtränade nätverk och överföringsinlärning

Att träna CNN:er kan ta lång tid, och det krävs mycket data för uppgiften. Mycket av tiden går dock åt till att lära sig de bästa lågnivåfiltren som ett nätverk kan använda för att extrahera mönster från bilder. En naturlig fråga uppstår – kan vi använda ett neuralt nätverk som tränats på en datamängd och anpassa det för att klassificera andra bilder utan att behöva genomföra en fullständig träningsprocess?

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Den här metoden kallas **överföringsinlärning**, eftersom vi överför viss kunskap från en modell av ett neuralt nätverk till en annan. Vid överföringsinlärning utgår vi vanligtvis från en förtränad modell, som har tränats på en stor bilddatamängd, till exempel **ImageNet**. Dessa modeller kan redan extrahera olika egenskaper från allmänna bilder på ett bra sätt, och i många fall kan det ge ett bra resultat att bara bygga en klassificerare ovanpå de extraherade egenskaperna.

> ✅ Överföringsinlärning är ett begrepp som förekommer inom andra akademiska områden, till exempel utbildning. Det syftar på processen att ta kunskap från ett område och tillämpa den på ett annat.

## Förtränade modeller som egenskapsextraherare

De konvolutionella nätverk som vi har talat om i föregående avsnitt innehöll ett antal lager, som vart och ett är avsett att extrahera vissa egenskaper från bilden, från kombinationer av pixlar på låg nivå (som horisontella/vertikala linjer eller streck), ända upp till kombinationer av egenskaper på högre nivå, som motsvarar sådant som ett öga eller en låga. Om vi tränar ett CNN på en tillräckligt stor datamängd med allmänna och varierade bilder bör nätverket lära sig att extrahera dessa gemensamma egenskaper.

Både Keras och PyTorch innehåller funktioner för att enkelt läsa in förtränade vikter för neurala nätverk med vissa vanliga arkitekturer. De flesta av dessa har tränats på bilder från ImageNet. De mest använda beskrivs på sidan [CNN-arkitekturer](../07-ConvNets/CNN_Architectures.md) från föregående lektion. Du kan särskilt överväga att använda någon av följande:

* **VGG-16/VGG-19** är relativt enkla modeller som ändå ger god noggrannhet, så de är ett bra första försök för att se hur överföringsinlärning fungerar. De är dock stora (vikterna för VGG-16 är ungefär 500 MB), så för verkliga projekt får man ofta bättre noggrannhet i förhållande till storleken med nyare modeller som ResNet.
* **ResNet** är en modellfamilj som föreslogs av Microsoft Research 2015. Modellerna har fler lager än VGG, men är vanligtvis mer noggranna och kräver färre parametrar.
* **MobileNet** är en modellfamilj med mindre storlek, lämplig för mobila enheter. Använd dem om du har begränsade resurser och kan offra lite noggrannhet.

Här är exempel på egenskaper som extraherats från en bild av en katt med nätverket VGG-16:

![Egenskaper extraherade av VGG-16](../../../../../translated_images/sv/features.6291f9c7ba3a0b95.webp)

## Datamängden Cats vs. Dogs

I det här exemplet använder vi en datamängd med [katter och hundar](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), vilket ligger mycket nära ett verkligt bildklassificeringsscenario.

## ✍️ Övning: Överföringsinlärning

Låt oss se överföringsinlärning i praktiken i tillhörande anteckningsböcker:

* [Överföringsinlärning – PyTorch](TransferLearningPyTorch.ipynb)
* [Överföringsinlärning – TensorFlow](TransferLearningTF.ipynb)

## Visualisera en adversariell katt

Ett förtränat neuralt nätverk innehåller olika mönster i sin *hjärna*, inklusive föreställningar om en **idealisk katt** (samt en idealisk hund, en idealisk zebra och så vidare.). Det vore intressant att på något sätt **visualisera den här bilden**. Det är dock inte enkelt, eftersom mönstren är utspridda bland nätverkets vikter och dessutom organiserade i en hierarkisk struktur.

Ett sätt att gå till väga är att börja med en slumpmässig bild och sedan försöka använda **gradientbaserad optimering** för att justera bilden så att nätverket börjar tro att den föreställer en katt. 

![Bildoptimeringsloop](../../../../../translated_images/sv/ideal-cat-loop.999fbb8ff306e044.webp)

Om vi gör det får vi dock något som liknar slumpmässigt brus. Det beror på att *det finns många sätt att få nätverket att tro att indatabilden föreställer en katt*, bland annat sätt som inte är visuellt meningsfulla. Även om bilderna innehåller många mönster som är typiska för en katt finns det inget som begränsar dem så att de blir visuellt igenkännbara.

För att förbättra resultatet kan vi lägga till ytterligare en term i förlustfunktionen, som kallas **variationsförlust**. Det är ett mått på hur lika närliggande pixlar i bilden är. När variationsförlusten minimeras blir bilden jämnare och bruset försvinner, vilket gör visuellt mer tilltalande mönster synliga. Här är ett exempel på sådana ”ideala” bilder, som klassificeras som katt respektive zebra med hög sannolikhet:

![Idealisk katt](../../../../../translated_images/sv/ideal-cat.203dd4597643d6b0.webp) | ![Idealisk zebra](../../../../../translated_images/sv/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Idealisk katt* | *Idealisk zebra*

Ett liknande tillvägagångssätt kan användas för att utföra så kallade **adversariella attacker** mot ett neuralt nätverk. Anta att vi vill lura ett neuralt nätverk och få en hund att se ut som en katt. Om vi tar en bild av en hund som nätverket känner igen som en hund kan vi sedan justera den lite med gradientbaserad optimering, tills nätverket börjar klassificera den som en katt:

![Bild av en hund](../../../../../translated_images/sv/original-dog.8f68a67d2fe0911f.webp) | ![Bild av en hund som klassificeras som en katt](../../../../../translated_images/sv/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Ursprunglig bild av en hund* | *Bild av en hund som klassificeras som en katt*

Se koden för att återskapa resultaten ovan i följande anteckningsbok:

* [Idealisk och adversariell katt – TensorFlow](AdversarialCat_TF.ipynb)
## Slutsats

Med överföringsinlärning kan du snabbt sätta ihop en klassificerare för en anpassad objektklassificeringsuppgift och uppnå hög noggrannhet. Du kan se att de mer komplexa uppgifter som vi löser nu kräver större beräkningskraft och inte enkelt kan lösas på processorn. I nästa avsnitt ska vi försöka använda en lättare implementation för att träna samma modell med färre beräkningsresurser, vilket bara ger något lägre noggrannhet.

## 🚀 Utmaning

I de tillhörande anteckningsböckerna finns det längst ned kommentarer om hur kunskapsöverföring fungerar bäst med träningsdata som liknar varandra någorlunda (en ny typ av djur, kanske). Experimentera med helt nya typer av bilder för att se hur bra eller dåligt dina modeller för kunskapsöverföring fungerar.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Repetition och självstudier

Läs igenom [TrainingTricks.md](TrainingTricks.md) för att fördjupa dina kunskaper om andra sätt att träna modellerna.

## [Uppgift](lab/README.md)

I den här laborationen använder vi verkliga [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) husdjursdatamängden med 37 raser av katter och hundar, och bygger en klassificerare med överföringsinlärning.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->