# Multiklasseklassifikation med perceptron

Laboratorieopgave fra [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Opgave

Brug den kode, vi har udviklet i denne lektion til binær klassifikation af håndskrevne MNIST-cifre, til at oprette en klassifikator med flere klasser, der kan genkende ethvert ciffer. Beregn klassifikationsnøjagtigheden på trænings- og testdatasættet, og udskriv forvekslingsmatricen.

## Tip

1. Opret for hvert ciffer et datasæt til en binær klassifikator for »dette ciffer vs. alle andre cifre«
1. Træn 10 forskellige perceptroner til binær klassifikation (én for hvert ciffer)
1. Definér en funktion, der klassificerer et inputciffer

> **Tip**: Hvis vi kombinerer vægtene fra alle 10 perceptroner i én matrix, bør vi kunne anvende alle 10 perceptroner på inputcifrene med én matrixmultiplikation. Det mest sandsynlige ciffer kan derefter findes ved blot at anvende `argmax` operationen på outputtet.

## Start notesbogen

Start laboratorieopgaven ved at åbne [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->