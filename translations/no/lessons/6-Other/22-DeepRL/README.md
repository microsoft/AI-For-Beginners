# Dyp forsterkende læring

Forsterkende læring (RL) regnes som et av de grunnleggende maskinlæringsparadigmene, ved siden av veiledet og ikke-veiledet læring. Mens vi i veiledet læring baserer oss på datasettet med kjente utfall, bygger RL på **læring gjennom handling**. Hvis vi for eksempel ser et dataspill for første gang, begynner vi å spille selv uten å kjenne reglene. Snart blir vi bedre bare ved å spille og tilpasse atferden vår.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/43)

For å utføre RL trenger vi:

* Et **miljø** eller **en simulator** som fastsetter spillereglene. Vi bør kunne kjøre eksperimentene i simulatoren og observere resultatene.
* En **belønningsfunksjon**, som angir hvor vellykket eksperimentet vårt var. Når vi lærer å spille et dataspill, vil belønningen være den endelige poengsummen vår.

En agent bruker belønninger til å tilpasse atferden sin gjennom mange episoder, selv om ikke hver enkelt episode trenger å føre til forbedring. Noen miljøer gir tilbakemelding etter hver handling, mens andre gir sparsomme eller forsinkede belønninger. Én enkelt belønning viser ikke alltid hvor mye en tidligere handling bidro til sluttresultatet.

I RL utfører vi vanligvis mange eksperimenter. I hvert eksperiment må vi balansere mellom å følge den optimale strategien vi har lært så langt (**utnyttelse**) og å utforske nye mulige tilstander (**utforskning**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) er en videreført og vedlikeholdt etterfølger til OpenAI Gym. Det gir et felles grensesnitt til miljøer som CartPole og Mountain Car; noen miljøer krever ekstra pakker. Se [veiledningen for grunnleggende bruk](https://gymnasium.farama.org/introduction/basic_usage/) for oppsett.

> CartPole-notatbøkene nedenfor bruker Gymnasium. Én bruker TensorFlow, og to bruker PyTorch. Den valgfrie visualiseringen krever `classic-control` tilleggspakken (`pip install "gymnasium[classic-control]"`) og en skjerm. Treningsresultatene varierer fra kjøring til kjøring, og en agent kan trenge mer trening før den klarer å holde stangen i balanse.

## Balansering av CartPole

Dere har sannsynligvis alle sett moderne balanseringsinnretninger som *Segway* eller *gyroscootere*. De klarer å holde balansen automatisk ved å justere hjulene som respons på et signal fra et akselerometer eller et gyroskop. I denne delen skal vi lære å løse et lignende problem – å balansere en stang. Det ligner på en situasjon der en sirkusartist må balansere en stang på hånden, men denne stangbalanseringen foregår bare i én dimensjon.

En forenklet versjon av balansering kalles et **CartPole-** problem. I CartPole-verdenen har vi en horisontal vogn som kan bevege seg mot venstre eller høyre, og målet er å balansere en loddrett stang oppå vognen mens den beveger seg.

<img alt="a cartpole" src="../../../../../translated_images/no/cartpole.f52a67f27e058170.webp" width="200"/>

For å opprette og bruke dette miljøet trenger vi et par linjer med Python-kode:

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

Alle miljøer kan brukes på nøyaktig samme måte:
* `env.reset()` starter en episode. Den returnerer den første observasjonen og en `info` ordbok med ekstra informasjon.
* `env.step(action)` utfører en handling og returnerer fem verdier: neste observasjon, belønningen, `terminated`, `truncated` samt `info`.
  * `terminated` er `True` når oppgaven når en slutt-tilstand. I CartPole skjer dette når stangen heller for mye, eller vognen beveger seg for langt fra midten.
  * `truncated` er `True` når en ytre grense, for eksempel et maksimalt antall trinn, avslutter episoden.
  * Begge deler avslutter episoden, så vi fortsetter løkken til `terminated or truncated`.

Hvorfor to flagg? Etter en tidsgrense kunne stangen fortsatt ha holdt balansen, så en læringsalgoritme kan bruke sitt eget estimat av belønningen som gjenstår. Å lære ut fra sitt eget estimat av framtidig belønning, i stedet for å vente på de faktiske belønningene, kalles **bootstrapping**. Etter et fall kan man ikke oppnå mer, så det er ingenting å estimere. Du møter denne ideen igjen i actor-critic-notatbøkene.

Dette eksemplet kjører uten skjerm og bruker en tilfeldig policy, så det trener ikke en agent. For et visuelt vindu oppretter du et separat miljø med `render_mode="human"`; gjengivelse krever en kompatibel skjerm og avhengighetene for classic-control.

> Mange eldre veiledninger ble skrevet for tidligere versjoner av `gym` pakken, der `step()` returnerer fire verdier. Hvis du ser `ValueError: too many values to unpack (expected 4)`, forventer koden fire verdier; Gymnasium returnerer fem, som vist ovenfor.

I eksemplet ovenfor utfører vi en tilfeldig handling ved hvert trinn, og derfor varer eksperimentet svært kort:

![CartPole uten balanse](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Målet med en RL-algoritme er å trene en modell – den såkalte **policyen** &pi; – som returnerer handlingen som svar på en gitt tilstand. Vi kan også betrakte policyen som sannsynlighetsbasert, f.eks. slik at den for enhver tilstand *s* og handling *a* returnerer sannsynligheten &pi;(*a*|*s*) for at vi bør utføre *a* i tilstanden *s*.

## Policygradientalgoritmer

Den mest opplagte måten å modellere en policy på er å lage et nevralt nettverk som tar tilstander som inndata og returnerer tilsvarende handlinger (eller rettere sagt sannsynlighetene for alle handlingene). På en måte ligner dette en vanlig klassifiseringsoppgave, med én stor forskjell: Vi vet ikke på forhånd hvilke handlinger vi bør utføre på hvert trinn.

Ideen her er å estimere disse sannsynlighetene. For hvert trinn beregner vi en **diskontert avkastning**: belønningen på dette trinnet pluss framtidige belønninger, vektet med påfølgende potenser av &gamma; (for eksempel 0,99). Dermed tillegges belønninger lenger fram i tid mindre vekt sett fra dette trinnet. Policyoppdateringen øker sannsynligheten for handlinger som er knyttet til høyere avkastning.

> Les mer om policygradientalgoritmen, og se den i praksis i [eksempelnotatboken](CartPole-RL-TF.ipynb).

## Actor-Critic-algoritmen

En forbedret versjon av policygradientmetoden kalles **Actor-Critic**. Hovedideen er at det nevrale nettverket trenes til å returnere to ting:

* Policyen, som bestemmer hvilken handling som skal utføres. Denne delen kalles **actor**
* Estimert total belønning vi kan forvente å få i denne tilstanden – denne delen kalles **critic**.

I motsetning til de motstridende rollene i en [GAN](../../4-ComputerVision/10-GANs/README.md)samarbeider actor og critic: Critic estimerer forventet avkastning og bidrar til å trene actor. De kan dele noen lag i nettverket.

Siden vi kjenner både de faktiske kumulative belønningene og resultatene critic returnerte under eksperimentet, er det relativt enkelt å lage en tapsfunksjon som minimerer forskjellen mellom dem. Det gir oss **critic-tap**. Vi kan beregne **actor-tap** ved å bruke samme framgangsmåte som i policygradientalgoritmen.

Når vi har kjørt en av disse algoritmene, kan vi forvente at CartPole oppfører seg slik:

![en CartPole i balanse](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Verdibasert RL: Deep Q-nettverk (DQN)

Policygradientmetoder, inkludert actor-critic, lærer **policyen** direkte. En annen familie av RL-algoritmer lærer hvor **verdifulle** de ulike handlingene er, og utleder deretter policyen fra disse verdiene.

Det sentrale begrepet er **Q-funksjonen** (Q står for *kvalitet*). *Q*(*s*, *a*) er den totale diskonterte belønningen vi forventer å få hvis vi utfører handlingen *a* i tilstanden *s*, og deretter fortsetter å spille så godt vi kan. Hvis vi kjente *Q*, ville policyen vært enkel: I hver tilstand velger vi bare handlingen med høyest verdi:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ I delen om Actor-Critic *estimerte critic* verdien til en **tilstand** *V*(*s*). Q-funksjonen er lignende, men den estimerer verdien til et **tilstands-handlingspar**, noe som lar oss velge mellom handlinger uten en separat actor.

### Bellman-ligningen

Q-funksjonen har en fin rekursiv egenskap. Verdien av å utføre handlingen *a* i tilstanden *s* er belønningen *r* vi får med én gang, pluss den diskonterte verdien av den beste handlingen i neste tilstand *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Her &gamma; er den samme diskonteringsfaktoren som vi brukte for policygradienter. Klassisk **Q-læring** lagrer *Q* i en tabell (én rad per tilstand, én kolonne per handling) og justerer hver oppføring gjentatte ganger mot høyresiden av denne ligningen. Læringsraten &alpha; bestemmer størrelsen på hver oppdatering:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

En tabell fungerer bare når det finnes få tilstander. I CartPole består tilstanden av fire kontinuerlige tall, så det finnes uendelig mange tilstander. Ideen bak **Deep Q-nettverket (DQN)** er å erstatte tabellen med et nevralt nettverk som tar en tilstand og returnerer én Q-verdi per handling (for CartPole: to tall, «skyv til venstre» og «skyv til høyre»). Vi trener det som en regresjonsmodell, der målet kommer fra Bellman-ligningen:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Notatboken bruker **Huber-tap** (`smooth_l1_loss` med standardterskelen 1): det er kvadratisk for små feil og lineært for store, slik at enkelte store feil får mindre innflytelse enn med kvadrert feil. Bare `terminated` avskjærer framtidig belønning. En tidsbegrenset avkorting avslutter episodeløkken, men gjør det fortsatt mulig å bruke bootstrapping fra den siste observasjonen.

### Triks som får DQN til å fungere

Det er ustabilt å trene et nettverk på dets egne prediksjoner, både fordi målet stadig endrer seg mens vi lærer, og fordi påfølgende trinn i én episode er sterkt korrelerte (i motsetning til blandede eksempler i et vanlig datasett). DQN-algoritmen, som ble kjent gjennom [DeepMinds resultater med Atari-spill](https://www.nature.com/articles/nature14236), bruker tre ingredienser for å håndtere dette:

* **Replay-buffer**. Vi lagrer hver overgang (*s*, *a*, *r*, *s'*, *terminert*) i et stort minne og trener på små, tilfeldige minibatcher fra det. Dette reduserer korrelasjonen mellom eksemplene i en batch og lar oss gjenbruke hver erfaring mange ganger.
* **Målnettverk**. Vi beholder en ekstra kopi av nettverket som bare brukes til å beregne målene, og oppdaterer den langsomt (kopier vektene med jevne mellomrom, eller bland dem litt inn ved hvert trinn). Målet står stille en stund, noe som gjør regresjonsproblemet mye mer stabilt.
* **&epsilon;-grådig utforskning**. Med sannsynlighet &epsilon; utfører vi en tilfeldig handling; ellers velger vi handlingen med høyest Q-verdi. Vi starter med &epsilon; nær 1 (for det meste **utforskning**) og reduserer den gradvis (mer og mer **utnyttelse**), som er akkurat den balansen vi diskuterte i begynnelsen av denne leksjonen.

### Verdibaserte kontra policybaserte metoder

| | **Verdibasert** (Q-læring, DQN) | **Policybasert** (Policygradienter, Actor-Critic) |
|---|---|---|
| Hva nettverket lærer | Q-verdien til hver handling | Sannsynligheten for hver handling (og, for actor-critic, tilstandsverdien) |
| Hvordan vi velger en handling | Høyeste Q-verdi (policyen er *implisitt*) | Trekk en handling fra policynettverket (policyen er *eksplisitt*) |
| Handlingsrom | Bare diskrete handlinger (vi må finne maksimum over handlingene) | Diskrete eller kontinuerlige |
| Utforskning | &epsilon;-grådig, lagt til manuelt | Kommer av tilfeldighetene i selve policyen |
| Gjenbruk av data | Høyt – gamle erfaringer er fortsatt nyttige (replay-buffer) | Lavt – vanligvis brukes hver erfaring til én oppdatering |
| Typisk svakhet | Kan være ustabil og følsom for hyperparametere | Høy varians; det trengs mange episoder |

**Hvilken bør du velge?** DQN er et alternativ når det finnes et lite sett med diskrete handlinger, for eksempel å skyve CartPole-vognen mot venstre eller høyre. For kontinuerlige handlinger, som dreiemomentet i et robotledd, bør du vurdere en policygradient- eller actor-critic-metode som er utviklet for kontinuerlige handlinger. Tabellen beskriver disse innledende implementasjonene, ikke alle variantene av hver metode.

## ✍️ Øvelser: Policygradienter, Actor-Critic og DQN

Fortsett læringen i disse notatbøkene:

* [RL i TensorFlow](CartPole-RL-TF.ipynb)
* [RL i PyTorch](CartPole-RL-PyTorch.ipynb)
* [Deep Q-nettverk (DQN) i PyTorch](CartPole-DQN-PyTorch.ipynb)

### Kjøringslogg for DQN

**FULLT KJØRT, 12. desember 2026:** Alle de 11 kodecellene ble kjørt i en ny Linux Docker-container uten nettverkstilgang, med Python 3.12.16, PyTorch 2.15.0+cu132 (Bare CPU), Gymnasium 1.4.0, NumPy 1.26.4 og Matplotlib 3.9.4. Containeren hadde en grense på to CPU-er; PyTorch brukte én CPU-tråd. Trening med seed 0 kjørte alle 400 episodene og 46 301 miljøtrinn. Treningen tok 83,2 sekunder; hele notatboken tok 89,688 sekunder.

Det beste treningsgjennomsnittet over 20 episoder for det valgte kontrollpunktet var 282,4. I 10 separate evalueringsomganger (frø 10000–10009)oppnådde den grådige policyen en gjennomsnittlig belønning på 277,6, et standardavvik på 60,3 og et spenn fra 188 til 420. Den tilfeldige baselinen over 50 episoder (frø 10000–10049) oppnådde et gjennomsnitt på 20,2, et standardavvik på 8,0 og et spenn fra 9 til 50. Notatboken inneholder de faktiske resultatene og treningsplottet. Denne kjøringen ga bedre resultater enn tilfeldige handlinger, men **ikke** løste CartPole innenfor grensen på 500 trinn.

**IKKE KJØRT:** GPU-kjøring, interaktiv gjengivelse, andre operativsystemer og de valgfrie utfordringseksperimentene. Disse resultatene beskriver ett treningsfrø, ikke pålitelighet på tvers av frø eller en garanti for en annen datamaskin.

## Andre RL-oppgaver

Forsterkende læring er i dag et raskt voksende forskningsfelt. Noen interessante eksempler på forsterkende læring er:

* Lære en datamaskin å spille **Atari-spill**. En agent kan bruke skjermbilder som observasjoner, med et CNN for å hente ut egenskaper; miljøet gir belønningen. Atari-miljøer krever den separate `ale-py` pakken; se [installasjonsveiledningen for Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Lære en datamaskin å spille brettspill, som sjakk og Go. I 2017 **AlphaZero** lærte sjakk, shogi og Go fra grunnen av ved å spille mot seg selv og forbedre seg for hvert trekk.
* I industrien brukes RL til å lage kontrollsystemer fra simuleringer. Microsofts Project Bonsai ble utviklet for dette, men er ikke lenger tilgjengelig (produktsiden er fjernet).

## Konklusjon

Vi har presentert tre måter å trene agenter ved hjelp av belønninger på: policygradienter, actor-critic-læring og Deep Q-Networks. Resultatene avhenger av miljøet, algoritmen og tilfeldige valg, så en treningskjøring lykkes ikke alltid. Det er normalt innen forsterkende læring, og det er en del av arbeidet å prøve på nytt med mer trening eller andre innstillinger.

Slik vurderer du en agent på en rettferdig måte:

* Noter bibliotekversjonene, hyperparameterne, miljøet og de tilfeldige frøene du brukte.
* Test den trente policyen i separate episoder, med frø du ikke brukte under treningen.
* Sammenlign den med en agent som velger tilfeldige handlinger.
* Rapporter gjennomsnittet og spredningen i avkastningen over mange episoder og flere treningskjøringer, ikke bare den beste poengsummen din.

Frø gjør det enklere å gjenta en kjøring, men resultatene kan likevel variere på annen maskinvare eller programvare.

Dette er bare begynnelsen på reisen din inn i RL. Utfordringen og oppgaven nedenfor lar deg øve, og et eget kurs er den beste måten å fordype seg på.

## 🚀 Utfordring

Utforsk bruksområdene som er oppført i delen «Andre RL-oppgaver», og prøv å implementere ett av dem!

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Repetisjon og selvstudium

Lær mer om klassisk forsterkende læring i vårt [pensum i maskinlæring for nybegynnere](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Se [denne flotte videoen](https://www.youtube.com/watch?v=qv6UVOQ0F44) som handler om hvordan en datamaskin kan lære å spille Super Mario.

## Oppgave: [Tren en Mountain Car](lab/README.md)

Målet med denne oppgaven er å trene en agent i et annet Gymnasium-miljø: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->