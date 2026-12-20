# Djup förstärkningsinlärning

Förstärkningsinlärning (RL) ses som ett av de grundläggande paradigmen inom maskininlärning, jämte övervakad och oövervakad inlärning. Vid övervakad inlärning förlitar vi oss på en datauppsättning med kända utfall, medan RL bygger på **inlärning genom att göra**. När vi till exempel spelar ett datorspel för första gången börjar vi spela, även utan att känna till reglerna, och snart kan vi förbättra våra färdigheter genom att spela och anpassa vårt beteende.

## [Förberedande quiz](https://ff-quizzes.netlify.app/en/ai/quiz/43)

För att utföra RL behöver vi:

* En **miljö** eller **simulator** som anger spelets regler. Vi ska kunna köra experiment i simulatorn och observera resultaten.
* En **belöningsfunktion**, som anger hur framgångsrikt vårt experiment var. När vi lär oss spela ett datorspel skulle belöningen vara vår slutpoäng.

En agent använder belöningar för att anpassa sitt beteende under många episoder, även om varje enskild episod inte behöver innebära en förbättring. Vissa miljöer ger återkoppling efter varje handling, medan andra ger glesa eller fördröjda belöningar. En enskild belöning visar inte alltid hur mycket en tidigare handling bidrog till slutresultatet.

Under RL genomför vi vanligtvis många experiment. Under varje experiment behöver vi hitta en balans mellan att följa den optimala strategi vi hittills har lärt oss (**exploatering**) och att utforska nya möjliga tillstånd (**utforskning**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) är en aktivt underhållen efterföljare till OpenAI Gym. Det tillhandahåller ett gemensamt gränssnitt till miljöer som CartPole och Mountain Car; vissa miljöer kräver ytterligare paket. Se [kom igång-guiden](https://gymnasium.farama.org/introduction/basic_usage/) för konfiguration.

> CartPole-anteckningsböckerna nedan använder Gymnasium. En använder TensorFlow och två använder PyTorch. Den valfria visualiseringen kräver `classic-control` extra (`pip install "gymnasium[classic-control]"`) och en skärm. Träningsresultaten varierar mellan körningar, och agenten kan behöva mer träning innan den klarar av att hålla stången i balans.

## Balansera CartPole

Ni har säkert alla sett moderna balansfordon som *Segway* eller *gyroskotrar*. De kan automatiskt hålla balansen genom att justera hjulen efter signaler från en accelerometer eller ett gyroskop. I det här avsnittet ska vi lära oss att lösa ett liknande problem – att balansera en stång. Det liknar situationen där en cirkusartist balanserar en stång på handen, men stången balanseras här endast i en dimension.

En förenklad variant av balansering kallas **CartPole** problem. I CartPole-världen har vi en horisontell vagn som kan röra sig åt vänster eller höger, och målet är att balansera en lodrät stång ovanpå vagnen medan den rör sig.

<img alt="a cartpole" src="../../../../../translated_images/sv/cartpole.f52a67f27e058170.webp" width="200"/>

För att skapa och använda den här miljön behöver vi ett par rader Python-kod:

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

Alla miljöer kan användas på exakt samma sätt:
* `env.reset()` startar en episod. Den returnerar den första observationen och en `info` ordbok med ytterligare information.
* `env.step(action)` utför en handling och returnerar fem värden: nästa observation, belöningen, `terminated`, `truncated` samt `info`.
  * `terminated` är `True` när uppgiften når ett slutläge. I CartPole händer det när stången lutar för mycket eller vagnen rör sig för långt från mitten.
  * `truncated` är `True` när en yttre gräns, till exempel ett maximalt antal steg, avbryter episoden.
  * Båda avslutar episoden, så vi loopar tills `terminated or truncated`.

Varför finns det två flaggor? Efter en tidsgräns hade stången kanske kunnat fortsätta balansera, så en inlärningsalgoritm kan använda sin egen uppskattning av den återstående belöningen. Att lära sig från sin egen uppskattning av framtida belöning i stället för att invänta de faktiska belöningarna kallas **bootstrapning**. Efter ett fall går det inte att få fler belöningar, så det finns inget att uppskatta. Du kommer att stöta på den här idén igen i anteckningsböckerna om actor-critic.

Det här exemplet körs utan skärm och använder en slumpmässig policy, så det tränar inte en agent. Om du vill öppna ett visuellt fönster skapar du en separat miljö med `render_mode="human"`; rendering kräver en kompatibel skärm och beroendena för classic-control.

> Många äldre handledningar skrevs för tidigare versioner av `gym` paketet, där `step()` returnerar fyra värden. Om du ser `ValueError: too many values to unpack (expected 4)`, förväntar sig koden fyra värden; Gymnasium returnerar fem, som visas ovan.

I exemplet ovan utför vi en slumpmässig handling vid varje steg, och därför blir experimentet mycket kortlivat:

![CartPole utan balans](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Målet med en RL-algoritm är att träna en modell – den så kallade **policyn** &pi; – som returnerar en handling som svar på ett givet tillstånd. Vi kan också se policyn som sannolikhetsbaserad, till exempel att den för varje tillstånd *s* och handling *a* returnerar sannolikheten &pi;(*a*|*s*) för att vi ska utföra *a* i tillståndet *s*.

## Policygradientalgoritmen

Det mest självklara sättet att modellera en policy är att skapa ett neuralt nätverk som tar tillstånd som indata och returnerar motsvarande handlingar (eller snarare sannolikheterna för alla handlingar). På sätt och vis liknar det en vanlig klassificeringsuppgift, med en viktig skillnad: vi vet inte i förväg vilka handlingar vi bör utföra vid varje steg.

Tanken här är att uppskatta dessa sannolikheter. För varje steg beräknar vi en **diskonterad avkastning**: belöningen vid det steget plus framtida belöningar, viktade med successiva potenser av &gamma; (till exempel 0,99). Belöningar längre fram i tiden får alltså mindre vikt ur det stegets perspektiv. Policyuppdateringen ökar sannolikheten för handlingar som hör ihop med högre avkastning.

> Läs mer om policygradientalgoritmen och se den i praktiken i [exempelanteckningsboken](CartPole-RL-TF.ipynb).

## Actor-Critic-algoritmen

En förbättrad variant av policygradientmetoden kallas **Actor-Critic**. Grundtanken är att det neurala nätverket tränas till att returnera två saker:

* Policyn, som avgör vilken handling som ska utföras. Den här delen kallas **actor**
* Uppskattningen av den totala belöning vi kan förvänta oss i det här tillståndet – den här delen kallas **critic**.

Till skillnad från de motstridiga rollerna i en [GAN](../../4-ComputerVision/10-GANs/README.md)samarbetar actor och critic: critic uppskattar den förväntade avkastningen och hjälper till att träna actor. De kan dela vissa lager i nätverket.

Eftersom vi känner till både de faktiska kumulativa belöningarna och resultaten som critic returnerade under experimentet är det relativt enkelt att skapa en förlustfunktion som minimerar skillnaden mellan dem. Det ger oss **critic-förlust**. Vi kan beräkna **actor-förlust** med samma metod som i policygradientalgoritmen.

När vi har kört en av dessa algoritmer kan vi förvänta oss att vår CartPole beter sig så här:

![en balanserande CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Värdebaserad RL: Deep Q-Networks (DQN)

Policygradientmetoder, däribland actor-critic, lär sig **policyn** direkt. En annan familj av RL-algoritmer lär sig hur **värdefull** varje handling är och härleder sedan policyn från dessa värden.

Det centrala objektet är **Q-funktionen** (Q står för *kvalitet*). *Q*(*s*, *a*) är den totala diskonterade belöning vi förväntar oss att få om vi utför handlingen *a* i tillståndet *s*, och sedan fortsätter spela så bra vi kan. Om vi kände till *Q*, skulle policyn vara självklar – i varje tillstånd väljer vi helt enkelt handlingen med det högsta värdet:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ I avsnittet om Actor-Critic uppskattade *critic* värdet av ett **tillstånd** *V*(*s*). Q-funktionen är liknande, men uppskattar värdet av ett **tillstånd-handlingspar**, vilket gör att vi kan välja mellan handlingar utan en separat actor.

### Bellman-ekvationen

Q-funktionen har en användbar rekursiv egenskap. Värdet av att utföra handlingen *a* i tillståndet *s* är belöningen *r* som vi får direkt, plus det diskonterade värdet av den bästa handlingen i nästa tillstånd *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Här &gamma; är samma diskonteringsfaktor som vi använde för policygradienterna. Klassisk **Q-inlärning** lagrar *Q* i en tabell (en rad per tillstånd och en kolumn per handling) och flyttar upprepade gånger varje post en bit i riktning mot högerledet i den här ekvationen. Inlärningshastigheten &alpha; styr storleken på varje uppdatering:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

En tabell fungerar bara när det finns få tillstånd. I CartPole består tillståndet av fyra kontinuerliga tal, så det finns oändligt många tillstånd. Tanken bakom **Deep Q-Network (DQN)** är att ersätta tabellen med ett neuralt nätverk som tar ett tillstånd och returnerar ett Q-värde per handling (för CartPole: två värden, ”tryck åt vänster” och ”tryck åt höger”). Vi tränar det som en regressionsmodell, där målvärdet hämtas från Bellman-ekvationen:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Anteckningsboken använder **Huber-förlust** (`smooth_l1_loss` med standardtröskeln 1): den är kvadratisk för små fel och linjär för stora, så enstaka stora fel påverkar mindre än med kvadratisk förlust. Endast `terminated` avbryter framtida belöningar. En tidsgräns avslutar episodloopen, men tillåter ändå bootstrapning från den sista observationen.

### Knep som får DQN att fungera

Att träna ett nätverk på dess egna förutsägelser är instabilt, eftersom målet hela tiden förändras medan vi lär oss, och eftersom på varandra följande steg i en episod är starkt korrelerade (till skillnad från blandade exempel i en vanlig datauppsättning). DQN-algoritmen, som blev berömd genom [DeepMinds resultat för Atari-spel](https://www.nature.com/articles/nature14236), använder tre ingredienser för att hantera detta:

* **Återspelningsbuffert**. Vi lagrar varje övergång (*s*, *a*, *r*, *s'*, *terminerad*) i ett stort minne och tränar på små, slumpmässiga batchar från det. Detta minskar korrelationen mellan exemplen i en batch och gör att vi kan återanvända varje erfarenhet många gånger.
* **Målnätverk**. Vi behåller en andra kopia av nätverket, som endast används för att beräkna målvärdena, och uppdaterar den långsamt (kopiera vikterna då och då eller blanda in dem lite vid varje steg). Målet förblir oförändrat en stund, vilket gör regressionsproblemet mycket stabilare.
* **&epsilon;-girig utforskning**. Med sannolikheten &epsilon; väljer vi en slumpmässig handling, annars väljer vi handlingen med det högsta Q-värdet. Vi börjar med &epsilon; nära 1 (mestadels **utforskning**) och minskar den gradvis (allt mer **exploatering**), vilket är precis den balans vi diskuterade i början av lektionen.

### Värdebaserade och policybaserade metoder

| | **Värdebaserad** (Q-inlärning, DQN) | **Policybaserad** (Policygradienter, Actor-Critic) |
|---|---|---|
| Vad nätverket lär sig | Q-värdet för varje handling | Sannolikheten för varje handling (och, för actor-critic, tillståndsvärdet) |
| Hur vi väljer en handling | Högsta Q-värdet (policyn är *implicit*) | Urval från policynätverket (policyn är *explicit*) |
| Handlingsutrymme | Endast diskreta handlingar (vi behöver beräkna maxvärdet över handlingarna) | Diskreta eller kontinuerliga |
| Utforskning | &epsilon;-girig, tillagd manuellt | Uppstår genom policyns egen slumpmässighet |
| Återanvändning av data | Hög – äldre erfarenheter är fortfarande användbara (återspelningsbuffert) | Låg – vanligtvis används varje erfarenhet för en uppdatering |
| Typisk svaghet | Kan vara instabil och känslig för hyperparametrar | Hög varians, många episoder behövs |

**Vilken ska du välja?** DQN är ett alternativ för en liten uppsättning diskreta handlingar, till exempel att skjuta CartPole-vagnen åt vänster eller höger. För kontinuerliga handlingar, som vridmomentet i en robotled, kan du överväga en policygradient- eller actor-critic-metod som är utformad för kontinuerliga handlingar. Tabellen beskriver dessa introducerande implementationer, inte alla varianter av varje metod.

## ✍️ Övningar: Policygradienter, Actor-Critic och DQN

Fortsätt lära dig med följande anteckningsböcker:

* [RL i TensorFlow](CartPole-RL-TF.ipynb)
* [RL i PyTorch](CartPole-RL-PyTorch.ipynb)
* [Deep Q-Network (DQN) i PyTorch](CartPole-DQN-PyTorch.ipynb)

### Körningslogg för DQN

**FULLSTÄNDIG KÖRNING, 12 december 2026:** Alla 11 kodceller kördes i en ny Linux-Docker-container utan nätverksåtkomst, med Python 3.12.16, PyTorch 2.15.0+cu132 (Endast CPU), Gymnasium 1.4.0, NumPy 1.26.4 och Matplotlib 3.9.4. Containern hade en gräns på två CPU-kärnor; PyTorch använde en CPU-tråd. Träningskörning med seed 0 omfattade alla 400 episoder och 46 301 miljösteg. Träningen tog 83,2 sekunder; hela anteckningsboken tog 89,688 sekunder.

Det valda kontrollpunktens bästa träningsgenomsnitt över 20 episoder var 282,4. På 10 separata utvärderingsepisoder (seeds 10000–10009), fick den giriga policyn en medelbelöning på 277,6, en standardavvikelse på 60,3 och ett intervall på 188–420. Den slumpmässiga baslinjen med 50 episoder (seeds 10000–10049) fick en medelbelöning på 20,2, en standardavvikelse på 8,0 och ett intervall på 9–50. Anteckningsboken innehåller de faktiska resultaten och träningsdiagrammet. Den här körningen presterade bättre än slumpmässiga handlingar, men den **löste inte** CartPole med dess gräns på 500 steg.

**KÖRDES INTE:** GPU-körning, interaktiv rendering, andra operativsystem och de valfria utmaningsexperimenten. Resultaten beskriver en enda träningsseed, inte tillförlitlighet över flera seeds eller en garanti för en annan dator.

## Andra RL-uppgifter

Förstärkningsinlärning är numera ett snabbt växande forskningsområde. Några intressanta exempel på förstärkningsinlärning är:

* Lära en dator att spela **Atari-spel**. En agent kan använda skärmbilder som observationer och en CNN för att extrahera egenskaper; miljön tillhandahåller belöningen. Atari-miljöer kräver det separata `ale-py` paketet; se [installationsguiden för Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Lära en dator att spela brädspel, som schack och Go. År 2017 **AlphaZero** lärde sig schack, shogi och Go från grunden genom att spela mot sig självt och förbättras för varje steg.
* Inom industrin används RL för att skapa styrsystem utifrån simuleringar. Microsofts Project Bonsai byggdes för det ändamålet, men är inte längre tillgängligt (dess produktsida har tagits bort).

## Slutsats

Vi har presenterat tre sätt att träna agenter med hjälp av belöningar: policygradienter, aktör-kritiker-inlärning och Deep Q-Networks. Resultaten beror på miljön, algoritmen och slumpmässiga val, så en träningskörning lyckas inte alltid. Det är normalt inom förstärkningsinlärning, och att försöka igen med mer träning eller andra inställningar är en del av arbetet.

Så här utvärderar du en agent på ett rättvist sätt:

* Skriv ner vilka biblioteksversioner, hyperparametrar, miljöer och slumpmässiga seeds du använde.
* Testa den tränade policyn i separata episoder med seeds som du inte använde under träningen.
* Jämför den med en agent som väljer slumpmässiga handlingar.
* Rapportera medelvärdet och spridningen för avkastningen över många episoder och flera träningskörningar, inte bara din bästa poäng.

Seeds gör det lättare att upprepa en körning, men resultaten kan ändå skilja sig på annan maskin- eller programvara.

Det här är bara början på din resa in i RL. Utmaningen och uppgiften nedan låter dig öva, och en separat kurs är det bästa sättet att fördjupa dig.

## 🚀 Utmaning

Utforska tillämpningarna i avsnittet ”Andra RL-uppgifter” och försök implementera en av dem!

## [Quiz efter föreläsningen](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Repetition och självstudier

Lär dig mer om klassisk förstärkningsinlärning i vår [läroplan för maskininlärning för nybörjare](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Titta på [den här fantastiska videon](https://www.youtube.com/watch?v=qv6UVOQ0F44) som handlar om hur en dator kan lära sig att spela Super Mario.

## Uppgift: [Träna en Mountain Car](lab/README.md)

Målet med den här uppgiften är att träna en agent i en annan Gymnasium-miljö: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->