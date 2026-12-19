# Genetische algoritmen

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetische algoritmen** (GA) zijn gebaseerd op een **evolutionaire benadering** van AI, waarbij een populatie kandidaatoplossingen evolueert om naar een goede oplossing te zoeken. Genetische algoritmen garanderen geen optimaal resultaat. De methode werd in 1975 voorgesteld door [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetische algoritmen zijn gebaseerd op de volgende ideeën:

* Geldige oplossingen voor het probleem kunnen worden weergegeven als **genen**
* **Kruising** stelt ons in staat twee oplossingen te combineren tot een nieuwe geldige oplossing
* **Selectie** wordt gebruikt om met behulp van een bepaalde **fitnessfunctie**
* **Mutaties** worden geïntroduceerd om de optimalisatie te verstoren en ons uit een lokaal minimum te halen

Als je een genetisch algoritme wilt implementeren, heb je het volgende nodig:

 * Een manier om de oplossingen voor ons probleem te coderen met behulp van **genen** g&in;&Gamma;
 * Op de verzameling genen &Gamma; moeten we een **fitnessfunctie** fit: &Gamma;&rightarrow;**R**. Kleinere functiewaarden komen overeen met betere oplossingen.
 * Een **kruisings** mechanisme definiëren om twee genen te combineren tot een nieuwe geldige oplossing, crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Een **mutatie** mechanisme definiëren, mutate: &Gamma;&rightarrow;&Gamma;.

In veel gevallen zijn kruising en mutatie vrij eenvoudige algoritmen om genen te bewerken als numerieke reeksen of bitvectoren.

De specifieke implementatie van een genetisch algoritme kan per geval verschillen, maar de algemene structuur is als volgt:

1. Selecteer een initiële populatie G&subset;&Gamma;
2. Selecteer willekeurig een van de bewerkingen die in deze stap worden uitgevoerd: kruising of mutatie
3. **Kruising**:
  * Selecteer willekeurig twee genen g<sub>1</sub>, g<sub>2</sub> &in; G
  * Bereken de kruising g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Als fit(g)<fit(g<sub>1</sub>) of fit(g)<fit(g<sub>2</sub>) - vervang dan het overeenkomstige gen in de populatie door g.
4. **Mutatie** - selecteer een willekeurig gen g&in;G en vervang het door mutate(g)
5. Herhaal vanaf stap 2 totdat we een voldoende kleine waarde van fit krijgen, of totdat de limiet voor het aantal stappen is bereikt.

## Typische taken

Taken die doorgaans met genetische algoritmen worden opgelost, zijn onder meer:

1. Roosteroptimalisatie
1. Optimale verpakking
1. Optimaal snijden
1. Uitputtend zoeken versnellen

## ✍️ Oefeningen: genetische algoritmen

Ga verder met je leertraject in de volgende notebooks:

Ga naar [dit notebook](Genetic.ipynb) om twee voorbeelden van het gebruik van genetische algoritmen te bekijken:

1. Eerlijke verdeling van de schat
1. Probleem van de 8 koninginnen

## Conclusie

Genetische algoritmen worden gebruikt om veel problemen op te lossen, waaronder logistieke problemen en zoekproblemen. Het vakgebied is geïnspireerd door onderzoek waarin psychologie en informatica met elkaar werden verbonden. 

## 🚀 Uitdaging

"Genetische algoritmen zijn eenvoudig te implementeren, maar hun gedrag is moeilijk te begrijpen." [bron](https://wikipedia.org/wiki/Genetic_algorithm) Doe onderzoek naar een implementatie van een genetisch algoritme, bijvoorbeeld voor het oplossen van een Sudoku, en leg de werking ervan uit met een schets of stroomschema.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Herhaling en zelfstudie

Bekijk [deze geweldige video](https://www.youtube.com/watch?v=qv6UVOQ0F44) over hoe een computer kan leren Super Mario te spelen met neurale netwerken die zijn getraind met genetische algoritmen. In het volgende onderdeel leren we meer over hoe computers spellen zoals dit leren spelen [in het volgende onderdeel](../22-DeepRL/README.md).

## [Opdracht: Diophantische vergelijking](Diophantine.ipynb)

Je doel is om de zogenaamde **Diophantische vergelijking** op te lossen: een vergelijking met gehele oplossingen. Bekijk bijvoorbeeld de vergelijking a+2b+3c+4d=30. Je moet de gehele oplossingen vinden die aan deze vergelijking voldoen.

*Deze opdracht is geïnspireerd op [dit bericht](https://habr.com/post/128704/).*

Hints:

1. Je kunt ervan uitgaan dat de oplossingen in het interval liggen [0;30]
1. Gebruik als gen de lijst met oplossingswaarden

Gebruik [Diophantine.ipynb](Diophantine.ipynb) als uitgangspunt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->