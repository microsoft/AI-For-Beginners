# Segmentering av människokroppen

Labbinstruktion från [AI för nybörjare-kursplanen](https://github.com/microsoft/ai-for-beginners).

## Uppgift

Vid videoproduktion, till exempel i väderprognoser, behöver vi ofta klippa ut en bild av en människa från kameran och lägga den ovanpå ett annat videomaterial. Detta görs vanligtvis med hjälp av **chroma key** -tekniker, där en människa filmas framför en enfärgad bakgrund som sedan tas bort. I den här labben tränar vi en neural nätverksmodell för att klippa ut människans silhuett.

## Datasetet

Vi kommer att använda [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) från Kaggle. Ladda ner datasetet manuellt från Kaggle.

## Starta notebooken

Börja labben genom att öppna [BodySegmentation.ipynb](BodySegmentation.ipynb)

## Sammanfattning

Segmentering av människor är bara en av de vanliga uppgifterna som vi kan utföra med bilder av människor. Andra viktiga uppgifter är **skelettdetektering** och **posdetektering**. Ta en titt på [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) -biblioteket för att se hur dessa uppgifter kan implementeras.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->