# Registrering af bevægelser ved hjælp af optisk flow

Laboratorieopgave fra [AI for begyndere-læreplanen](https://aka.ms/ai-beginners).

## Opgave

Overvej [denne video](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4), hvor en persons håndflade bevæger sig mod venstre/mod højre/opad/nedad på den stabile baggrund.

<img src="../../../../../../translated_images/da/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

**Dit mål** ville være at kunne bruge optisk flow til at afgøre, hvilke dele af videoen der indeholder bevægelser opad/nedad/mod venstre/mod højre

**Et ekstra mål** ville være faktisk at spore håndfladens/og fingrenes bevægelser ved hjælp af hudtonen, som beskrevet [i dette blogindlæg](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) eller [her](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## Startnotebook

Begynd laboratorieøvelsen ved at åbne [MovementDetection.ipynb](MovementDetection.ipynb)

## Det vigtigste

Nogle gange kan relativt komplekse opgaver som bevægelsesregistrering eller registrering af fingerspidser løses udelukkende med computersyn. Derfor er det meget nyttigt at vide, hvad biblioteker som OpenCV kan gøre.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->