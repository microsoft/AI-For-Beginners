# Etisk og ansvarlig AI

Du er næsten færdig med dette kursus, og jeg håber, at du nu tydeligt kan se, at AI bygger på en række formelle matematiske metoder, som gør det muligt for os at finde sammenhænge i data og træne modeller til at efterligne visse aspekter af menneskelig adfærd. På dette tidspunkt i historien betragter vi AI som et meget effektivt værktøj til at udtrække mønstre fra data og anvende disse mønstre til at løse nye problemer.

## [Quiz før forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

I science fiction ser vi dog ofte historier, hvor AI udgør en fare for menneskeheden. Disse historier handler som regel om en form for AI-oprør, hvor AI beslutter sig for at konfrontere mennesker. Det indebærer, at AI har en form for følelser eller kan træffe beslutninger, som udviklerne ikke havde forudset.

De reelle risici er mere almindelige. Mange modeller i dette kursus bruger numeriske beregninger til at lære mønstre, mens andre AI-systemer bruger symbolske regler. Begge typer kan forårsage skade gennem misbrug eller på grund af fejl og designvalg, selv når ingen har til hensigt at gøre skade.

## Principper for ansvarlig AI

For at undgå utilsigtet eller bevidst misbrug af AI fremhæver Microsoft de vigtige [Principper for ansvarlig AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). De seks principper er:

* **Retfærdighed**: AI-systemer bør behandle alle mennesker retfærdigt. En ansættelsesmodel, der er trænet på tidligere ansættelsesbeslutninger, kan gentage tidligere diskrimination. Undersøg træningsdataene og resultaterne for forskellige grupper af mennesker, og inddrag de mennesker, der bliver berørt. Det gør ikke i sig selv et system retfærdigt at afbalancere dataene.
* **Pålidelighed og sikkerhed**: AI-systemer bør fungere pålideligt og sikkert. Modeller begår fejl, og de kan opføre sig anderledes på data, der adskiller sig fra de data, de blev testet på. Test modellen i de omgivelser, hvor den skal bruges. Overvej, hvordan den kan fejle, og tilføj sikkerhedsforanstaltninger, der passer til den mulige skade. En models score er ikke altid en reel sandsynlighed: En model, der siger »90 % sikker«, har måske ret i mindre end 90 % af tilfældene.
* **Beskyttelse af personlige oplysninger og sikkerhed**: AI-systemer bør være sikre og respektere privatlivets fred. En model kan huske dele af sine træningsdata og senere afsløre dem. Indsaml kun de følsomme data, du har brug for, begræns, hvem der har adgang til dem, og gennemgå risiciene i hele systemets levetid. Det gør ikke data private at træne en model på dem.
* **Inklusion**: AI-systemer bør styrke alle og inddrage alle mennesker, uanset deres baggrund. Inddrag mennesker med forskellige behov og baggrunde, herunder personer med handicap, når du designer og tester et system. Kontrollér, at det er tilgængeligt, og at det fungerer godt for grupper, der sjældent optræder i dataene.
* **Gennemsigtighed**: AI-systemer bør være forståelige. Fortæl folk, når AI bruges, hvad det bruges til, og hvilke begrænsninger det har. En fortolkelig model er en model, hvis beslutninger mennesker kan forklare. Det er en hjælp, men viser ikke i sig selv, at et system er sikkert eller retfærdigt.
* **Ansvarlighed**: Mennesker bør stå til ansvar for AI-systemer. Beslut, hvilke personer og organisationer der er ansvarlige for beslutninger, overvågning og løsning af problemer. Menneskelig overvågning fungerer kun, når de pågældende har myndighed til at anfægte eller korrigere et resultat. Det er ikke nok at føje en person til en arbejdsgang.

## Værktøjer til ansvarlig AI

Microsoft har udviklet [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) , som indeholder en række værktøjer:

* Fortolkningsdashboard (InterpretML)
* Retfærdighedsdashboard (FairLearn)
* Dashboard til fejlanalyse
* Dashboard til ansvarlig AI, der omfatter

   - EconML – værktøj til kausalanalyse, der fokuserer på hypotetiske spørgsmål
   - DiCE – værktøj til kontrafaktisk analyse, som gør det muligt at se, hvilke funktioner der skal ændres for at påvirke modellens beslutning

Du kan finde flere oplysninger om AI-etik i [denne lektion](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) i Machine Learning Curriculum, som indeholder opgaver.

## Gennemgang og selvstudium

Tag dette [Learn-modul](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) for at lære mere om ansvarlig AI.

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->