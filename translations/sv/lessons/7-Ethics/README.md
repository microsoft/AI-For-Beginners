# Etisk och ansvarsfull AI

Du har nästan slutfört den här kursen, och jag hoppas att du nu tydligt ser att AI bygger på ett antal formella matematiska metoder som gör det möjligt för oss att hitta samband i data och träna modeller att efterlikna vissa aspekter av mänskligt beteende. I dagens historiska skede betraktar vi AI som ett mycket kraftfullt verktyg för att hitta mönster i data och använda dessa mönster för att lösa nya problem.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Men i science fiction ser vi ofta berättelser där AI utgör en fara för mänskligheten. Vanligtvis kretsar dessa berättelser kring någon sorts AI-uppror, där AI bestämmer sig för att konfrontera människor. Det antyder att AI har någon sorts känslor eller kan fatta beslut som dess utvecklare inte har förutsett.

De verkliga riskerna är mer vardagliga. Många modeller i den här kursen använder numeriska beräkningar för att lära sig mönster, medan andra AI-system använder symboliska regler. Båda typerna kan orsaka skada genom missbruk eller genom misstag och designval, även när ingen avser att skada någon.

## Principer för ansvarsfull AI

För att undvika oavsiktligt eller avsiktligt missbruk av AI anger Microsoft de viktiga [principerna för ansvarsfull AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). De sex principerna är:

* **Rättvisa**: AI-system bör behandla alla människor rättvist. En rekryteringsmodell som tränats på tidigare rekryteringsbeslut kan upprepa tidigare diskriminering. Granska träningsdata och resultaten för olika grupper av människor, och involvera dem som påverkas. Att balansera data gör inte i sig ett system rättvist.
* **Tillförlitlighet och säkerhet**: AI-system bör fungera tillförlitligt och säkert. Modeller gör misstag och kan bete sig annorlunda med data som skiljer sig från den data de testades på. Testa modellen i den miljö där den ska användas. Fundera på hur den kan fallera och lägg till skyddsåtgärder som motsvarar den möjliga skadan. En modells poäng är inte alltid en faktisk sannolikhet: en modell som säger ”90 % säker” kan ha rätt mer sällan än 90 % av gångerna.
* **Integritet och säkerhet**: AI-system bör vara säkra och respektera den personliga integriteten. En modell kan memorera delar av sina träningsdata och avslöja dem senare. Samla bara in de känsliga uppgifter du behöver, begränsa vem som får åtkomst till dem och utvärdera riskerna under systemets hela livscykel. Att träna en modell på data gör inte dessa data privata.
* **Inkludering**: AI-system bör ge alla människor möjlighet att påverka och engagera sig, oavsett bakgrund. Involvera personer med olika behov och bakgrunder, däribland personer med funktionsnedsättning, när du utformar och testar ett system. Kontrollera att det är tillgängligt och fungerar bra för grupper som förekommer sällan i data.
* **Transparens**: AI-system bör vara begripliga. Berätta för människor när AI används, vad den används till och vilka begränsningar den har. En tolkbar modell är en modell vars beslut människor kan förklara. Det är till hjälp, men visar inte i sig att ett system är säkert eller rättvist.
* **Ansvarsskyldighet**: Människor bör kunna hållas ansvariga för AI-system. Bestäm vilka personer och organisationer som ansvarar för beslut, övervakning och åtgärdande av problem. Mänsklig tillsyn fungerar bara när de ansvariga har befogenhet att ifrågasätta eller korrigera ett resultat. Det räcker inte att lägga till en person i ett arbetsflöde.

## Verktyg för ansvarsfull AI

Microsoft har utvecklat [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) som innehåller en uppsättning verktyg:

* Instrumentpanel för tolkbarhet (InterpretML)
* Instrumentpanel för rättvisa (FairLearn)
* Instrumentpanel för felanalys
* Instrumentpanel för ansvarsfull AI, som innehåller

   - EconML – verktyg för kausal analys, med fokus på hypotetiska frågor
   - DiCE – verktyg för kontrafaktisk analys som visar vilka egenskaper som behöver ändras för att påverka modellens beslut

Mer information om AI-etik finns i [den här lektionen](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) i läroplanen för maskininlärning, som innehåller uppgifter.

## Repetition och självstudier

Gå igenom den här [Learn-modulen](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) för att lära dig mer om ansvarsfull AI.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->