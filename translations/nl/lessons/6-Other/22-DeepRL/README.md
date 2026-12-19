# Diep reinforcement learning

Reinforcement learning (RL) wordt gezien als een van de basisparadigma's van machine learning, naast leren onder toezicht en ongesuperviseerd leren. Bij leren onder toezicht vertrouwen we op een dataset met bekende uitkomsten; RL is gebaseerd op **leren door te doen**. Wanneer we bijvoorbeeld voor het eerst een computerspel zien, beginnen we te spelen, zelfs zonder de regels te kennen. Al snel kunnen we onze vaardigheden verbeteren door simpelweg te spelen en ons gedrag aan te passen.

## [Quiz vooraf](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Om RL uit te voeren, hebben we het volgende nodig:

* Een **omgeving** of **simulator** die de spelregels bepaalt. We moeten experimenten in de simulator kunnen uitvoeren en de resultaten kunnen waarnemen.
* Een **beloningsfunctie**, die aangeeft hoe succesvol ons experiment was. Als we leren een computerspel te spelen, is onze eindscore de beloning.

Een agent gebruikt beloningen om zijn gedrag gedurende vele episodes aan te passen, hoewel afzonderlijke episodes niet per se beter hoeven te worden. Sommige omgevingen geven na elke actie feedback, terwijl andere schaarse of vertraagde beloningen geven. Eén beloning laat niet altijd zien hoeveel een eerdere actie heeft bijgedragen aan het eindresultaat.

Tijdens RL voeren we doorgaans veel experimenten uit. Bij elk experiment moeten we een balans vinden tussen het volgen van de optimale strategie die we tot dusver hebben geleerd (**exploitatie**) en het verkennen van nieuwe mogelijke toestanden (**exploratie**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) is de onderhouden opvolger van OpenAI Gym. Het biedt een gemeenschappelijke interface voor omgevingen zoals CartPole en Mountain Car; voor sommige omgevingen zijn extra pakketten vereist. Bekijk de [handleiding voor basisgebruik](https://gymnasium.farama.org/introduction/basic_usage/) voor de installatie.

> De CartPole-notebooks hieronder gebruiken Gymnasium. Eén gebruikt TensorFlow en twee gebruiken PyTorch. Voor de optionele visualisatie zijn het volgende nodig: `classic-control` extra (`pip install "gymnasium[classic-control]"`) en een beeldscherm. Trainingsresultaten verschillen per uitvoering en een agent heeft mogelijk meer training nodig voordat hij de paal in balans kan houden.

## CartPole in balans houden

Jullie hebben waarschijnlijk allemaal moderne balansvoertuigen gezien, zoals de *Segway* of *Gyroscooters*. Ze kunnen zichzelf automatisch in balans houden door hun wielen aan te passen op basis van een signaal van een versnellingsmeter of gyroscoop. In dit onderdeel leren we een vergelijkbaar probleem op te lossen: een paal in balans houden. Het lijkt op de situatie waarin een circusartiest een paal op zijn hand in balans moet houden, maar deze paalbalancering vindt alleen plaats in 1D.

Een vereenvoudigde versie van balanceren staat bekend als het **CartPole** probleem. In de CartPole-wereld hebben we een horizontale slede die naar links of rechts kan bewegen. Het doel is om een verticale paal boven op de bewegende slede in balans te houden.

<img alt="a cartpole" src="../../../../../translated_images/nl/cartpole.f52a67f27e058170.webp" width="200"/>

Om deze omgeving aan te maken en te gebruiken, hebben we maar een paar regels Python-code nodig:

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

Elke omgeving is op precies dezelfde manier toegankelijk:
* `env.reset()` start een episode. Het retourneert de eerste observatie en een `info` woordenboek met extra informatie.
* `env.step(action)` voert een actie uit en retourneert vijf waarden: de volgende observatie, de beloning, `terminated`, `truncated` en `info`.
  * `terminated` is `True` wanneer de taak een eindtoestand bereikt. Bij CartPole gebeurt dit wanneer de paal te ver kantelt of de slede te ver van het midden beweegt.
  * `truncated` is `True` wanneer een externe limiet, zoals een maximumaantal stappen, de episode beëindigt.
  * Beide beëindigen de episode, dus we blijven herhalen totdat `terminated or truncated`.

Waarom twee vlaggen? Na een tijdslimiet had de paal in balans kunnen blijven, dus een leeralgoritme kan zijn eigen schatting gebruiken van de beloning die nog te behalen valt. Leren op basis van je eigen schatting van de toekomstige beloning, in plaats van op de echte beloningen te wachten, heet **bootstrapping**. Na een val kan er niets meer worden verdiend, dus valt er niets te schatten. Je komt dit idee opnieuw tegen in de actor-critic-notebooks.

Dit voorbeeld wordt zonder beeldscherm uitgevoerd en gebruikt een willekeurig beleid; er wordt dus geen agent getraind. Maak voor een visueel venster een aparte omgeving aan met `render_mode="human"`; renderen vereist een compatibel beeldscherm en de afhankelijkheden van classic-control.

> Veel oudere tutorials zijn geschreven voor eerdere versies van het `gym` pakket, waarin `step()` vier waarden retourneert. Als je `ValueError: too many values to unpack (expected 4)`ziet, verwacht de code vier waarden; Gymnasium retourneert er vijf, zoals hierboven te zien is.

In het bovenstaande voorbeeld voeren we bij elke stap een willekeurige actie uit. Daarom duurt het experiment maar heel kort:

![CartPole zonder balans](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Het doel van een RL-algoritme is een model te trainen, het zogenaamde **beleid** &pi; dat als reactie op een bepaalde toestand een actie retourneert. We kunnen een beleid ook als probabilistisch beschouwen: voor elke toestand *s* en actie *a* retourneert het de waarschijnlijkheid &pi;(*a*|*s*) dat we *a* in toestand *s*.

## Beleidsgradiëntenalgoritme

De meest voor de hand liggende manier om een beleid te modelleren, is een neuraal netwerk te maken dat toestanden als invoer neemt en de bijbehorende acties retourneert (of, beter gezegd, de waarschijnlijkheden van alle acties). In zekere zin lijkt dit op een gewone classificatietaak, met één belangrijk verschil: we weten niet vooraf welke acties we bij elke stap moeten uitvoeren.

Het idee is hier om die waarschijnlijkheden te schatten. Voor elke stap berekenen we een **gedisconteerd rendement**: de beloning bij die stap plus toekomstige beloningen, gewogen met opeenvolgende machten van &gamma; (bijvoorbeeld 0,99). Beloningen die verder in de toekomst liggen, wegen vanuit het perspectief van die stap dus minder zwaar. De beleidsupdate verhoogt de waarschijnlijkheid van acties die samenhangen met hogere rendementen.

> Lees meer over het beleidsgradiëntenalgoritme en bekijk het in actie in het [voorbeeldnotebook](CartPole-RL-TF.ipynb).

## Actor-critic-algoritme

Een verbeterde versie van de benadering met beleidsgradiënten heet **actor-critic**. Het belangrijkste idee is dat het neurale netwerk wordt getraind om twee dingen te retourneren:

* Het beleid, dat bepaalt welke actie moet worden uitgevoerd. Dit deel heet de **actor**
* De schatting van de totale beloning die we in deze toestand kunnen verwachten: dit deel heet de **critic**.

In tegenstelling tot de tegenstrijdige rollen in een [GAN](../../4-ComputerVision/10-GANs/README.md), werken de actor en critic samen: de critic schat het verwachte rendement en helpt de actor te trainen. Ze kunnen enkele netwerklagen delen.

Omdat we zowel de echte cumulatieve beloningen als de resultaten kennen die de critic tijdens het experiment retourneert, kunnen we relatief eenvoudig een verliesfunctie maken die het verschil ertussen minimaliseert. Dat geeft ons **critic-verlies**. We kunnen het **actor-verlies** berekenen met dezelfde aanpak als in het beleidsgradiëntenalgoritme.

Na het uitvoeren van een van deze algoritmen kunnen we verwachten dat onze CartPole zich als volgt gedraagt:

![een CartPole die in balans blijft](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Waardegebaseerde RL: Deep Q-netwerken (DQN)

Methoden met beleidsgradiënten, waaronder actor-critic, leren het **beleid** rechtstreeks. Een andere familie RL-algoritmen leert hoe **waardevol** elke actie is en leidt vervolgens het beleid af uit die waarden.

Het centrale object is de **Q-functie** (Q staat voor *kwaliteit*). *Q*(*s*, *a*) is de totale gedisconteerde beloning die we verwachten te verzamelen als we actie *a* in toestand *s*, uitvoeren en daarna zo goed mogelijk verder spelen. Als we *Q*, kenden, zou het beleid eenvoudig zijn: in elke toestand kiezen we gewoon de actie met de hoogste waarde:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ In het onderdeel Actor-critic heeft de *critic* de waarde van een **toestand** *V*(*s*)geschat. De Q-functie is vergelijkbaar, maar schat de waarde van een **toestand-actiepaar**, en daarmee kunnen we tussen acties kiezen zonder een afzonderlijke actor.

### De Bellman-vergelijking

De Q-functie heeft een handige recursieve eigenschap. De waarde van actie *a* in toestand *s* is de beloning *r* die we direct krijgen, plus de gedisconteerde waarde van de beste actie in de volgende toestand *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Hier is &gamma; dezelfde discontfactor die we voor de beleidsgradiënten gebruikten. Klassiek **Q-learning** slaat *Q* op in een tabel (één rij per toestand, één kolom per actie) en past elk item herhaaldelijk een beetje aan in de richting van de rechterkant van deze vergelijking. De leersnelheid &alpha; bepaalt de grootte van elke update:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Een tabel werkt alleen als er weinig toestanden zijn. Bij CartPole bestaat de toestand uit vier continue getallen, dus zijn er oneindig veel toestanden. Het idee achter het **Deep Q-Network (DQN)** is de tabel te vervangen door een neuraal netwerk dat een toestand als invoer neemt en voor elke actie één Q-waarde retourneert (voor CartPole zijn dat twee getallen: 'naar links duwen' en 'naar rechts duwen'). We trainen het als een regressiemodel, waarbij het doel afkomstig is uit de Bellman-vergelijking:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Het notebook gebruikt **Huber-verlies** (`smooth_l1_loss` met de standaarddrempel van 1): voor kleine fouten is het kwadratisch en voor grote fouten lineair, zodat incidentele grote fouten minder invloed hebben dan bij kwadratische fouten. Alleen `terminated` snijdt toekomstige beloning af. Een afbreking door een tijdslimiet beëindigt de episodelus, maar staat bootstrapping vanaf de laatste observatie nog steeds toe.

### Trucs die DQN werkend maken

Een netwerk trainen op basis van zijn eigen voorspellingen is instabiel, omdat het doel tijdens het leren steeds verandert en omdat opeenvolgende stappen binnen één episode sterk gecorreleerd zijn (in tegenstelling tot geschudde voorbeelden in een gewone dataset). Het DQN-algoritme, beroemd geworden door [de resultaten van DeepMind op Atari-games](https://www.nature.com/articles/nature14236), gebruikt drie elementen om hiermee om te gaan:

* **Replaybuffer**. We slaan elke transitie op (*s*, *a*, *r*, *s'*, *beëindigd*) in een groot geheugen en trainen op kleine willekeurige batches daaruit. Dit vermindert de correlatie tussen voorbeelden in een batch en stelt ons in staat elke ervaring vele malen opnieuw te gebruiken.
* **Doelnetwerk**. We houden een tweede kopie van het netwerk bij, die alleen wordt gebruikt om de doelen te berekenen, en werken deze langzaam bij (kopieer de gewichten af en toe, of meng ze bij elke stap een beetje). Het doel blijft een tijdje ongewijzigd, wat het regressieprobleem veel stabieler maakt.
* **&epsilon;-greedy-exploratie**. Met waarschijnlijkheid &epsilon; kiezen we een willekeurige actie; anders kiezen we de actie met de hoogste Q-waarde. We beginnen met &epsilon; dicht bij 1 (voornamelijk **exploratie**) en verlagen dit geleidelijk, waardoor we steeds meer (meer en meer **exploitatie**)krijgen. Dat is precies de balans die we aan het begin van deze les bespraken.

### Waardegebaseerde versus beleidsgebaseerde methoden

| | **Waardegebaseerd** (Q-learning, DQN) | **Beleidsgebaseerd** (Beleidsgradiënten, Actor-critic) |
|---|---|---|
| Wat het netwerk leert | Q-waarde van elke actie | Waarschijnlijkheid van elke actie (en bij actor-critic ook de waarde van de toestand) |
| Hoe we een actie kiezen | Hoogste Q-waarde (het beleid is *impliciet*) | Een steekproef uit het beleidsnetwerk (het beleid is *expliciet*) |
| Actieruimte | Alleen discrete acties (we moeten het maximum over de acties nemen) | Discreet of continu |
| Exploratie | &epsilon;-greedy, handmatig toegevoegd | Komt voort uit de willekeurigheid van het beleid zelf |
| Gegevenshergebruik | Hoog: oude ervaringen blijven bruikbaar (replaybuffer) | Laag: doorgaans wordt elke ervaring voor één update gebruikt |
| Typische zwakte | Kan instabiel zijn en gevoelig voor hyperparameters | Hoge variantie; er zijn veel episodes nodig |

**Welke moet je kiezen??** DQN is een optie voor een kleine verzameling discrete acties, zoals het CartPole-wagentje naar links of rechts duwen. Overweeg voor continue acties, zoals het koppel van een robotgewricht, een beleidsgradiënten- of actor-critic-methode die is ontworpen voor continue acties. De tabel beschrijft deze inleidende implementaties, niet elke variant van elke methode.

## ✍️ Oefeningen: beleidsgradiënten, actor-critic en DQN

Ga verder met leren in de volgende notebooks:

* [RL in TensorFlow](CartPole-RL-TF.ipynb)
* [RL in PyTorch](CartPole-RL-PyTorch.ipynb)
* [Deep Q-network (DQN) in PyTorch](CartPole-DQN-PyTorch.ipynb)

### Uitvoeringslog van DQN

**VOLLEDIG UITGEVOERD, 12 december 2026:** Alle 11 codecellen zijn uitgevoerd in een nieuwe Linux Docker-container zonder netwerktoegang, met Python 3.12.16 en PyTorch 2.15.0+cu132 (alleen CPU), Gymnasium 1.4.0, NumPy 1.26.4 en Matplotlib 3.9.4. De container had een limiet van twee CPU's; PyTorch gebruikte één CPU-thread. Trainingsseed 0 doorliep alle 400 episodes en 46.301 omgevingsstappen. De training duurde 83,2 seconden; het volledige notebook duurde 89,688 seconden.

Het beste trainingsgemiddelde over 20 episodes van het geselecteerde checkpoint was 282,4. In 10 afzonderlijke evaluatie-episodes (seeds 10000-10009), behaalde het gulzige beleid een gemiddelde beloning van 277,6, een standaardafwijking van 60,3 en een bereik van 188-420. De random baseline over 50 episodes (seeds 10000-10049) behaalde een gemiddelde van 20,2, een standaardafwijking van 8,0 en een bereik van 9-50. Het notebook bevat de echte uitvoer en de trainingsgrafiek. Deze run presteerde beter dan willekeurige acties, maar **lost** CartPole niet op binnen de limiet van 500 stappen.

**NIET UITGEVOERD:** GPU-uitvoering, interactieve weergave, andere besturingssystemen en de optionele uitdagingsexperimenten. Deze resultaten beschrijven één trainingsseed, geen betrouwbaarheid over meerdere seeds of een garantie voor een andere computer.

## Andere RL-taken

Reinforcement learning is tegenwoordig een snelgroeiend onderzoeksgebied. Enkele interessante voorbeelden van reinforcement learning zijn:

* Een computer leren spelen **Atari-games**. Een agent kan schermbeelden als observaties gebruiken, met een CNN om kenmerken te extraheren; de omgeving levert de beloning. Voor Atari-omgevingen is het aparte `ale-py` pakket nodig; zie de [installatiehandleiding voor Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Een computer leren bordspellen te spelen, zoals schaken en Go. In 2017 **AlphaZero** leerde het vanuit het niets schaken, shogi en Go door tegen zichzelf te spelen en zich bij elke stap te verbeteren.
* In de industrie wordt RL gebruikt om regelsystemen te maken op basis van simulaties. Microsofts Project Bonsai was daarvoor bedoeld, maar is niet langer beschikbaar (de productpagina is verwijderd).

## Conclusie

We hebben drie manieren geïntroduceerd om agents te trainen op basis van beloningen: beleidsgradiënten, actor-critic-leren en Deep Q-netwerken. De resultaten zijn afhankelijk van de omgeving, het algoritme en willekeurige keuzes, dus een trainingsrun slaagt niet altijd. Dat is normaal bij reinforcement learning, en opnieuw proberen met meer training of andere instellingen hoort erbij.

Om een agent eerlijk te beoordelen:

* Noteer de versies van de bibliotheken, hyperparameters, omgeving en random seeds die je hebt gebruikt.
* Test het getrainde beleid in afzonderlijke episodes, met seeds die je niet voor de training hebt gebruikt.
* Vergelijk het met een agent die willekeurige acties kiest.
* Rapporteer het gemiddelde en de spreiding van de opbrengsten over veel episodes en meerdere trainingsruns, niet alleen je beste score.

Seeds maken een run makkelijker te herhalen, maar de resultaten kunnen nog steeds verschillen op andere hardware of software.

Dit is nog maar het begin van je reis in RL. Met de uitdaging en de opdracht hieronder kun je oefenen, en een aparte cursus is de beste manier om je verder te verdiepen.

## 🚀 Uitdaging

Verken de toepassingen in het onderdeel 'Andere RL-taken' en probeer er een te implementeren!

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Herhaling en zelfstudie

Lees meer over klassieke reinforcement learning in ons [curriculum Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Bekijk [deze geweldige video](https://www.youtube.com/watch?v=qv6UVOQ0F44) over hoe een computer kan leren Super Mario te spelen.

## Opdracht: [Train een Mountain Car](lab/README.md)

Je doel bij deze opdracht is om een agent te trainen in een andere Gymnasium-omgeving: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->