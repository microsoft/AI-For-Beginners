# Deep reinforcement learning

Forstærkningslæring (RL) betragtes som et af de grundlæggende paradigmer inden for maskinlæring sammen med superviseret og usuperviseret læring. Mens vi i superviseret læring baserer os på datasættet med kendte resultater, bygger RL på **at lære ved at gøre**. Når vi for eksempel ser et computerspil for første gang, begynder vi at spille, selv uden at kende reglerne, og snart bliver vi bedre blot ved at spille og tilpasse vores adfærd.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/43)

For at udføre RL har vi brug for:

* Et **miljø** eller **simulator** der fastlægger spillets regler. Vi skal kunne køre eksperimenterne i simulatoren og observere resultaterne.
* En **belønningsfunktion**, der angiver, hvor vellykket vores eksperiment var. Når vi lærer at spille et computerspil, vil belønningen være vores endelige score.

En agent bruger belønninger til at tilpasse sin adfærd over mange episoder, selvom hver enkelt episode ikke nødvendigvis bliver bedre. Nogle miljøer giver feedback efter hver handling, mens andre giver sparsomme eller forsinkede belønninger. En enkelt belønning afslører ikke altid, hvor meget en tidligere handling bidrog til det endelige resultat.

Under RL udfører vi typisk mange eksperimenter. I hvert eksperiment skal vi finde en balance mellem at følge den optimale strategi, vi hidtil har lært (**udnyttelse**) og at udforske nye mulige tilstande (**udforskning**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) er den vedligeholdte efterfølger til OpenAI Gym. Det har en fælles grænseflade til miljøer som CartPole og Mountain Car; nogle miljøer kræver ekstra pakker. Se [vejledningen til grundlæggende brug](https://gymnasium.farama.org/introduction/basic_usage/) for at komme i gang.

> CartPole-notesbøgerne nedenfor bruger Gymnasium. Én bruger TensorFlow, og to bruger PyTorch. Den valgfrie visualisering kræver `classic-control` ekstraafhængighederne (`pip install "gymnasium[classic-control]"`) og en skærm. Træningsresultaterne varierer fra kørsel til kørsel, og agenten kan have brug for mere træning, før den holder stangen i balance.

## Balancering af CartPole

I har sikkert alle set moderne balancekøretøjer som *Segway* eller *gyroscootere*. De kan automatisk holde balancen ved at justere hjulene som reaktion på signaler fra et accelerometer eller et gyroskop. I dette afsnit lærer vi at løse et lignende problem – at balancere en stang. Det svarer til, at en cirkusartist skal holde en stang i balance på hånden, men her foregår balanceringen kun i én dimension.

En forenklet version af balancering kaldes et **CartPole** problem. I CartPole-verdenen har vi en vandret vogn, der kan bevæge sig til venstre eller højre, og målet er at holde en lodret stang oven på vognen i balance, mens den bevæger sig.

<img alt="a cartpole" src="../../../../../translated_images/da/cartpole.f52a67f27e058170.webp" width="200"/>

For at oprette og bruge dette miljø skal vi bruge et par linjer Python-kode:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

Alle miljøer kan tilgås på præcis samme måde:
* `env.reset()` starter en episode. Den returnerer den første observation og en `info` ordbog med ekstra oplysninger.
* `env.step(action)` udfører en handling og returnerer fem værdier: den næste observation, belønningen, `terminated`, `truncated` og `info`.
  * `terminated` er `True` når opgaven når en sluttilstand. I CartPole sker det, når stangen hælder for meget, eller vognen bevæger sig for langt væk fra midten.
  * `truncated` er `True` når en ydre grænse, såsom et maksimalt antal trin, afslutter episoden.
  * Begge dele afslutter episoden, så vi fortsætter løkken indtil `terminated or truncated`.

Hvorfor to flag? Efter en tidsgrænse kunne stangen stadig være blevet holdt i balance, så en læringsalgoritme kan bruge sit eget skøn over den resterende fremtidige belønning. At lære ud fra sit eget skøn over den fremtidige belønning i stedet for at vente på de faktiske belønninger kaldes **bootstrapping**. Efter et fald kan der ikke optjenes mere, så der er intet at estimere. Du møder denne idé igen i actor-critic-notesbøgerne.

Dette eksempel kører uden skærm og bruger en tilfældig politik, så det træner ikke en agent. For at få et visuelt vindue skal du oprette et separat miljø med `render_mode="human"`; gengivelse kræver en kompatibel skærm og afhængighederne til classic-control.

> Mange ældre vejledninger blev skrevet til tidligere versioner af `gym` pakken, hvor `step()` returnerer fire værdier. Hvis du ser `ValueError: too many values to unpack (expected 4)`, forventer koden fire værdier; Gymnasium returnerer fem, som vist ovenfor.

I eksemplet ovenfor udfører vi en tilfældig handling ved hvert trin, og derfor er forsøget meget kortvarigt:

![CartPole uden balance](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Målet med en RL-algoritme er at træne en model – den såkaldte **politik** &pi; – som returnerer en handling som reaktion på en given tilstand. Vi kan også betragte politikken som probabilistisk, dvs. at den for enhver tilstand *s* og handling *a* returnerer sandsynligheden &pi;(*a*|*s*) for, at vi skal udføre *a* i tilstanden *s*.

## Policy Gradient-algoritmen

Den mest oplagte måde at modellere en politik på er at oprette et neuralt netværk, der tager tilstande som input og returnerer de tilsvarende handlinger (eller rettere sandsynlighederne for alle handlinger). På en måde svarer det til en almindelig klassifikationsopgave, med én væsentlig forskel: Vi ved ikke på forhånd, hvilke handlinger vi skal udføre på hvert trin.

Idéen her er at estimere disse sandsynligheder. For hvert trin beregner vi et **diskonteret afkast**: belønningen ved det pågældende trin plus fremtidige belønninger vægtet med successive potenser af &gamma; (for eksempel 0,99). Dermed vægter belønninger længere ude i fremtiden mindre set fra det pågældende trins perspektiv. Politikopdateringen øger sandsynligheden for handlinger, der er forbundet med højere afkast.

> Læs mere om Policy Gradient-algoritmen, og se den i praksis i [eksempelnotesbogen](CartPole-RL-TF.ipynb).

## Actor-Critic-algoritmen

En forbedret version af Policy Gradients-tilgangen kaldes **Actor-Critic**. Hovedidéen er, at det neurale netværk trænes til at returnere to ting:

* Politikken, der bestemmer, hvilken handling der skal udføres. Denne del kaldes **actor**
* Estimatet af den samlede belønning, vi kan forvente at få i denne tilstand – denne del kaldes **critic**.

I modsætning til de modstridende roller i en [GAN](../../4-ComputerVision/10-GANs/README.md)samarbejder actor og critic: Critic estimerer det forventede afkast og hjælper med at træne actor. De kan dele nogle af netværkets lag.

Da vi kender både de faktiske kumulative belønninger og resultaterne fra critic under eksperimentet, er det forholdsvis let at konstruere en tabsfunktion, der minimerer forskellen mellem dem. Det giver os **critic-tab**. Vi kan beregne **actor-tab** ved at bruge samme fremgangsmåde som i Policy Gradient-algoritmen.

Når vi har kørt en af disse algoritmer, kan vi forvente, at vores CartPole opfører sig sådan her:

![en CartPole i balance](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Værdibaseret RL: Deep Q-Networks (DQN)

Policy Gradient-metoder, herunder Actor-Critic, lærer **politikken** direkte. En anden familie af RL-algoritmer lærer, hvor **værdifuld** hver handling er, og udleder derefter politikken ud fra disse værdier.

Det centrale element er **Q-funktionen** (Q står for *kvalitet*). *Q*(*s*, *a*) er den samlede diskonterede belønning, vi forventer at få, hvis vi udfører handlingen *a* i tilstanden *s*, og derefter spiller videre så godt, vi kan. Hvis vi kendte *Q*, ville politikken være enkel: I hver tilstand vælger vi blot handlingen med den højeste værdi:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ I Actor-Critic-afsnittet *estimerede critic* værdien af en **tilstand** *V*(*s*). Q-funktionen er lignende, men den estimerer værdien af et **tilstands-handlingspar**, hvilket gør det muligt for os at vælge mellem handlinger uden en separat actor.

### Bellman-ligningen

Q-funktionen har en nyttig rekursiv egenskab. Værdien af at udføre handlingen *a* i tilstanden *s* er belønningen *r* vi får med det samme, plus den diskonterede værdi af den bedste handling i den næste tilstand *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Her &gamma; er den samme diskonteringsfaktor, som vi brugte til Policy Gradients. Klassisk **Q-learning** gemmer *Q* i en tabel (én række pr. tilstand og én kolonne pr. handling) og flytter gentagne gange hver post i retning af ligningens højreside. Indlæringsraten &alpha; styrer størrelsen af hver opdatering:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

En tabel fungerer kun, når der er få tilstande. I CartPole består tilstanden af fire kontinuerte tal, så der er uendeligt mange tilstande. Idéen med **Deep Q-Network (DQN)** er at erstatte tabellen med et neuralt netværk, der tager en tilstand som input og returnerer én Q-værdi pr. handling (for CartPole er der to værdier: »skub til venstre« og »skub til højre«). Vi træner det som en regressionsmodel, hvor målværdien kommer fra Bellman-ligningen:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Notesbogen bruger **Huber-tab** (`smooth_l1_loss` med standardtærsklen på 1): det er kvadratisk ved små fejl og lineært ved store fejl, så lejlighedsvise store fejl har mindre indflydelse end ved kvadreret fejl. Kun `terminated` afbryder fremtidige belønninger. En afkortning på grund af en tidsgrænse afslutter episodens løkke, men tillader stadig bootstrapping ud fra den endelige observation.

### Tricks, der får DQN til at fungere

Det er ustabilt at træne et netværk på dets egne forudsigelser, fordi målet hele tiden flytter sig under indlæringen, og fordi på hinanden følgende trin i én episode er stærkt korrelerede (i modsætning til blandede eksempler i et almindeligt datasæt). DQN-algoritmen, der blev berømt for [DeepMinds resultater med Atari-spil](https://www.nature.com/articles/nature14236), bruger tre elementer til at håndtere dette:

* **Replay-buffer**. Vi gemmer hver overgang (*s*, *a*, *r*, *s'*, *terminated*) i en stor hukommelse og træner på små, tilfældige batches derfra. Det mindsker korrelationen mellem eksemplerne i en batch og gør det muligt at genbruge hver erfaring mange gange.
* **Målnetværk**. Vi beholder en ekstra kopi af netværket, som kun bruges til at beregne målværdierne, og opdaterer den langsomt (kopiér vægtene med mellemrum, eller bland dem en smule ind ved hvert trin). Målet forbliver uændret et stykke tid, hvilket gør regressionsproblemet langt mere stabilt.
* **&epsilon;-grådig udforskning**. Med sandsynligheden &epsilon; vælger vi en tilfældig handling; ellers vælger vi handlingen med den højeste Q-værdi. Vi starter med &epsilon; tæt på 1 (mestendels **udforskning**) og mindsker den gradvist (mere og mere **udnyttelse**), hvilket er præcis den balance, vi talte om i begyndelsen af denne lektion.

### Værdibaserede kontra politikbaserede metoder

| | **Værdibaseret** (Q-learning, DQN) | **Politikbaseret** (Policy Gradients, Actor-Critic) |
|---|---|---|
| Hvad netværket lærer | Q-værdi for hver handling | Sandsynlighed for hver handling (og for Actor-Critic også tilstandsværdien) |
| Hvordan vi vælger en handling | Højeste Q-værdi (politikken er *implicit*) | Udtræk fra politiknetværket (politikken er *eksplicit*) |
| Handlingsrum | Kun diskrete handlinger (vi skal finde maksimum over handlingerne) | Diskrete eller kontinuerte |
| Udforskning | &epsilon;-grådig, tilføjet manuelt | Kommer af tilfældigheden i selve politikken |
| Genbrug af data | Højt – gamle erfaringer forbliver nyttige (replay-buffer) | Lavt – typisk bruges hver erfaring til én opdatering |
| Typisk svaghed | Kan være ustabil og følsom over for hyperparametre | Høj varians; der kræves mange episoder |

**Hvilken skal du vælge?** DQN er en mulighed, når der er et lille sæt diskrete handlinger, såsom at skubbe CartPole-vognen til venstre eller højre. Ved kontinuerte handlinger, såsom drejningsmomentet i et robotled, kan du overveje en Policy Gradient- eller Actor-Critic-metode, der er udviklet til kontinuerte handlinger. Tabellen beskriver disse introducerende implementeringer, ikke alle varianter af hver metode.

## ✍️ Øvelser: Policy Gradients, Actor-Critic og DQN

Fortsæt din læring i følgende notesbøger:

* [RL i TensorFlow](CartPole-RL-TF.ipynb)
* [RL i PyTorch](CartPole-RL-PyTorch.ipynb)
* [Deep Q-Network (DQN) i PyTorch](CartPole-DQN-PyTorch.ipynb)

### Kørselslog for DQN

**FULDT UDFØRT, 12. december 2026:** Alle 11 kodeceller blev kørt i en ny Linux Docker-container uden netværksadgang med Python 3.12.16, PyTorch 2.15.0+cu132 (Kun CPU), Gymnasium 1.4.0, NumPy 1.26.4 og Matplotlib 3.9.4. Containeren havde en grænse på to CPU-kerner; PyTorch brugte én CPU-tråd. Træning med seed 0 gennemførte alle 400 episoder og 46.301 miljøtrin. Træningen tog 83,2 sekunder; hele notesbogen tog 89,688 sekunder.

Det bedste træningsgennemsnit over 20 episoder for det valgte checkpoint var 282,4. I 10 separate evalueringsafsnit (frøene 10000-10009)opnåede den grådige politik en gennemsnitlig belønning på 277,6, en standardafvigelse på 60,3 og et interval på 188-420. Den tilfældige baseline over 50 episoder (frøene 10000-10049) opnåede et gennemsnit på 20,2, en standardafvigelse på 8,0 og et interval på 9-50. Notesbogen indeholder de faktiske resultater og træningsplottet. Dette forsøg klarede sig bedre end tilfældige handlinger, men **løste ikke** CartPole inden for grænsen på 500 trin.

**IKKE KØRT:** GPU-kørsel, interaktiv gengivelse, andre operativsystemer og de valgfrie udfordringseksperimenter. Disse resultater beskriver ét træningsfrø og siger ikke noget om pålidelighed på tværs af frø eller garanterer resultater på en anden computer.

## Andre RL-opgaver

Forstærkningslæring er i dag et hastigt voksende forskningsfelt. Nogle interessante eksempler på forstærkningslæring er:

* At lære en computer at spille **Atari-spil**. En agent kan bruge skærmbilleder som observationer og en CNN til at udtrække egenskaber; miljøet leverer belønningen. Atari-miljøer kræver den separate `ale-py` pakke; se [installationsvejledningen til Arcade Learning Environment](https://ale.farama.org/getting-started/).
* At lære en computer at spille brætspil som skak og Go. I 2017 **AlphaZero** lærte skak, shogi og Go fra bunden ved at spille mod sig selv og forbedrede sig for hvert trin.
* I industrien bruges RL til at skabe styresystemer ud fra simuleringer. Microsofts Project Bonsai blev udviklet til dette, men er ikke længere tilgængeligt (produktsiden er blevet fjernet).

## Konklusion

Vi har introduceret tre måder at træne agenter ud fra belønninger på: policy gradients, actor-critic-læring og Deep Q-Networks. Resultaterne afhænger af miljøet, algoritmen og tilfældige valg, så en træningskørsel lykkes ikke altid. Det er normalt inden for forstærkningslæring, og det er en del af arbejdet at prøve igen med mere træning eller andre indstillinger.

Sådan vurderer du en agent retfærdigt:

* Skriv de biblioteksversioner, hyperparametre, miljøer og tilfældige frø ned, som du brugte.
* Afprøv den trænede politik i separate episoder med frø, du ikke brugte under træningen.
* Sammenlign den med en agent, der vælger tilfældige handlinger.
* Rapportér gennemsnittet og spredningen af afkast over mange episoder og flere træningskørsler, ikke kun din bedste score.

Frø gør det lettere at gentage en kørsel, men resultaterne kan stadig variere på anden hardware eller med anden software.

Dette er kun begyndelsen på din rejse ind i RL. Udfordringen og opgaven nedenfor giver dig mulighed for at øve dig, og et separat kursus er den bedste måde at gå mere i dybden på.

## 🚀 Udfordring

Undersøg anvendelserne i afsnittet 'Andre RL-opgaver', og prøv at implementere én af dem!

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Gennemgang og selvstudium

Lær mere om klassisk forstærkningslæring i vores [læseplan for Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Se [denne fantastiske video](https://www.youtube.com/watch?v=qv6UVOQ0F44) om, hvordan en computer kan lære at spille Super Mario.

## Opgave: [Træn en Mountain Car](lab/README.md)

Målet med denne opgave er at træne en agent i et andet Gymnasium-miljø: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->