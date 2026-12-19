# Hluboké posilované učení

Posilované učení (RL) je považováno za jedno ze základních paradigmat strojového učení vedle učení s učitelem a učení bez učitele. Zatímco při učení s učitelem vycházíme z datové sady se známými výsledky, RL se zakládá na **učení praxí**. Například když poprvé uvidíme počítačovou hru, začneme hrát, i když neznáme pravidla, a brzy dokážeme své dovednosti zlepšovat pouhým hraním a přizpůsobováním svého chování.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/43)

K provádění RL potřebujeme:

* Prostředí **prostředí** nebo **simulátor** který určuje pravidla hry. Měli bychom být schopni spouštět experimenty v simulátoru a pozorovat jejich výsledky.
* Nějakou **funkci odměny**, která určuje, jak úspěšný náš experiment byl. Při učení hraní počítačové hry by odměnou bylo naše konečné skóre.

Agent pomocí odměn upravuje své chování v průběhu mnoha epizod, i když se jednotlivé epizody nemusí zlepšovat. Některá prostředí poskytují zpětnou vazbu po každé akci, zatímco jiná nabízejí řídké nebo zpožděné odměny. Jediná odměna ne vždy ukazuje, jak moc k výsledku přispěla některá dřívější akce.

Při RL obvykle provádíme mnoho experimentů. Během každého experimentu musíme najít rovnováhu mezi následováním dosud naučené optimální strategie (**využíváním**) a zkoumáním nových možných stavů (**prozkoumáváním**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) je udržovaným nástupcem OpenAI Gym. Poskytuje společné rozhraní k prostředím, jako jsou CartPole a Mountain Car; některá prostředí vyžadují další balíčky. Pokyny k nastavení najdete v [základní příručce k používání](https://gymnasium.farama.org/introduction/basic_usage/) .

> Níže uvedené notebooky s CartPole používají Gymnasium. Jeden využívá TensorFlow a dva PyTorch. Volitelná vizualizace vyžaduje `classic-control` doplněk (`pip install "gymnasium[classic-control]"`) a zobrazovací zařízení. Výsledky trénování se mezi jednotlivými spuštěními liší a agent může potřebovat další trénování, než dokáže udržet tyč v rovnováze.

## Udržování rovnováhy v CartPole

Pravděpodobně jste všichni viděli moderní zařízení pro udržování rovnováhy, jako je *Segway* nebo *gyroskútry*. Dokážou automaticky udržovat rovnováhu úpravou polohy kol v reakci na signál z akcelerometru nebo gyroskopu. V této části se naučíme řešit podobný problém – udržování tyče v rovnováze. Je to podobné situaci, kdy cirkusový artista potřebuje vyvažovat tyč na ruce; v tomto případě však vyvažování probíhá pouze v 1D.

Zjednodušená verze udržování rovnováhy se označuje jako problém **CartPole** . Ve světě CartPole máme vodorovný vozík, který se může pohybovat doleva nebo doprava, a cílem je udržet svislou tyč na vozíku v rovnováze, zatímco se pohybuje.

<img alt="a cartpole" src="../../../../../translated_images/cs/cartpole.f52a67f27e058170.webp" width="200"/>

K vytvoření a použití tohoto prostředí potřebujeme několik řádků kódu Pythonu:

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

Ke každému prostředí lze přistupovat přesně stejným způsobem:
* `env.reset()` zahájí epizodu. Vrátí první pozorování a `info` slovník s dalšími informacemi.
* `env.step(action)` provede akci a vrátí pět hodnot: další pozorování, odměnu, `terminated`, `truncated` a `info`.
  * `terminated` nastane `True` když úloha dosáhne koncového stavu. V CartPole k tomu dojde, když se tyč příliš nakloní nebo se vozík vzdálí příliš daleko od středu.
  * `truncated` nastane `True` když epizodu ukončí nějaký vnější limit, například maximální počet kroků.
  * Každá z těchto událostí epizodu ukončí, takže cyklus opakujeme, dokud `terminated or truncated`.

Proč jsou tu dva příznaky? Po uplynutí časového limitu by tyč mohla zůstat v rovnováze, takže učicí algoritmus může odhadnout zbývající očekávanou odměnu. Učení z vlastního odhadu budoucí odměny namísto čekání na skutečné odměny se nazývá **bootstrapping**. Po pádu už nelze získat nic dalšího, a není tedy co odhadovat. S touto myšlenkou se znovu setkáte v noteboocích o actor-critic.

Tento příklad běží bez zobrazovacího zařízení a používá náhodnou strategii, takže agenta netrénuje. Chcete-li zobrazit okno, vytvořte samostatné prostředí s `render_mode="human"`; vykreslování vyžaduje kompatibilní zobrazovací zařízení a závislosti classic-control.

> Mnoho starších návodů bylo napsáno pro dřívější verze balíčku `gym` , ve kterých `step()` vrací čtyři hodnoty. Pokud uvidíte `ValueError: too many values to unpack (expected 4)`, kód očekává čtyři hodnoty; Gymnasium vrací pět, jak je uvedeno výše.

Ve výše uvedeném příkladu provádíme v každém kroku náhodnou akci, a proto experiment trvá jen velmi krátce:

![vozík CartPole bez udržování rovnováhy](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Cílem algoritmu RL je natrénovat model – takzvanou **strategii** &pi; – která v reakci na daný stav vrátí akci. Strategii můžeme chápat také jako pravděpodobnostní; například pro libovolný stav *s* a akci *a* vrátí pravděpodobnost &pi;(*a*|*s*) že bychom měli provést akci *a* ve stavu *s*.

## Algoritmus gradientu strategie

Nejjednodušší způsob, jak modelovat strategii, je vytvořit neuronovou síť, která přijímá jako vstup stavy a vrací odpovídající akce (nebo spíše pravděpodobnosti všech akcí). V jistém smyslu by to připomínalo běžnou klasifikační úlohu, s jedním zásadním rozdílem – předem nevíme, jaké akce bychom měli v jednotlivých krocích provést.

Cílem je zde odhadnout tyto pravděpodobnosti. Pro každý krok vypočítáme **diskontovaný výnos**: tedy odměnu v daném kroku plus budoucí odměny vážené postupnými mocninami hodnoty &gamma; (například 0,99). Odměny ve vzdálenější budoucnosti tak mají z pohledu daného kroku menší váhu. Aktualizace strategie zvyšuje pravděpodobnost akcí spojených s vyššími výnosy.

> Více se o algoritmu gradientu strategie dozvíte a uvidíte ho v praxi v [ukázkovém notebooku](CartPole-RL-TF.ipynb).

## Algoritmus Actor-Critic

Vylepšená verze přístupu gradientu strategie se nazývá **Actor-Critic**. Jeho hlavní myšlenkou je trénovat neuronovou síť tak, aby vracela dvě věci:

* Strategii, která určuje, jakou akci provést. Tato část se nazývá **actor**
* Odhad celkové odměny, kterou můžeme v tomto stavu očekávat – tato část se nazývá **critic**.

Na rozdíl od soupeřících rolí v [GAN](../../4-ComputerVision/10-GANs/README.md)spolu actor a critic spolupracují: critic odhaduje očekávaný výnos a pomáhá trénovat actor. Mohou sdílet některé vrstvy sítě.

Protože známe skutečné kumulativní odměny i výsledky vrácené criticem během experimentu, lze poměrně snadno sestavit ztrátovou funkci, která minimalizuje rozdíl mezi nimi. Tím získáme **ztrátu critic**. Můžeme vypočítat **ztrátu actor** stejným postupem jako u algoritmu gradientu strategie.

Po spuštění jednoho z těchto algoritmů můžeme očekávat, že se CartPole bude chovat takto:

![vozík CartPole udržující rovnováhu](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL založené na hodnotách: hluboké Q-sítě (DQN)

Metody založené na gradientu strategie, včetně actor-critic, se učí přímo **strategii** . Jiná skupina algoritmů RL se učí, jakou **hodnotu** má každá akce, a následně z těchto hodnot odvozuje strategii.

Ústředním pojmem je **funkce Q** (Q znamená *kvalita*). *Q*(*s*, *a*) je celková diskontovaná odměna, kterou očekáváme, že získáme, pokud provedeme akci *a* ve stavu *s*, a potom budeme pokračovat v hraní co nejlépe. Kdybychom znali *Q*, strategie by byla jednoduchá – v každém stavu bychom vybrali akci s nejvyšší hodnotou:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ V části Actor-Critic *critic* odhadoval hodnotu **stavu** *V*(*s*). Funkce Q je podobná, ale odhaduje hodnotu dvojice **stav–akce**, , což nám umožňuje vybírat mezi akcemi bez samostatného actor.

### Bellmanova rovnice

Funkce Q má příjemnou rekurzivní vlastnost. Hodnota provedení akce *a* ve stavu *s* je odměna *r* kterou získáme okamžitě, plus diskontovaná hodnota nejlepší akce v následujícím stavu *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Zde &gamma; je stejný diskontní faktor jako u gradientu strategie. Klasické **Q-learning** ukládá *Q* do tabulky (jeden řádek pro každý stav a jeden sloupec pro každou akci) a opakovaně posouvá hodnoty v jednotlivých buňkách směrem k pravé straně této rovnice. Rychlost učení &alpha; určuje velikost každé aktualizace:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Tabulka funguje pouze tehdy, když je stavů málo. Ve hře CartPole se stav skládá ze 4 spojitých čísel, takže existuje nekonečně mnoho stavů. Myšlenkou **hluboké Q-sítě (DQN)** je nahradit tabulku neuronovou sítí, která přijímá stav a vrací jednu hodnotu Q pro každou akci (pro CartPole dvě čísla: „zatlačit doleva“ a „zatlačit doprava“). Síť trénujeme jako regresní model, jehož cílová hodnota vychází z Bellmanovy rovnice:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Notebook používá **Huberovu ztrátu** (`smooth_l1_loss` s výchozím prahem 1): u malých chyb je kvadratická a u velkých lineární, takže občasné velké chyby mají menší vliv než při použití kvadratické chyby. Pouze `terminated` ukončuje budoucí odměnu. Zkrácení kvůli časovému limitu ukončí cyklus epizody, ale stále umožňuje použít bootstrapping z posledního pozorování.

### Triky, díky kterým DQN funguje

Trénování sítě na vlastních předpovědích je nestabilní, protože se cílová hodnota během učení neustále mění a po sobě jdoucí kroky jedné epizody spolu silně souvisejí (na rozdíl od promíchaných příkladů v běžné datové sadě). Algoritmus DQN, který proslavily [výsledky DeepMind ve hrách Atari](https://www.nature.com/articles/nature14236), používá tři prvky, aby se s tím vypořádal:

* **Paměť opakovaného přehrávání**. Ukládáme každý přechod (*s*, *a*, *r*, *s'*, *terminated*) do rozsáhlé paměti a trénujeme na malých náhodných dávkách. Tím se snižuje vzájemná souvislost příkladů v dávce a každou zkušenost lze opakovaně využít.
* **Cílová síť**. Udržujeme druhou kopii sítě, která slouží pouze k výpočtu cílových hodnot, a pomalu ji aktualizujeme (občasným zkopírováním vah nebo jejich mírným promícháním při každém kroku). Cílová síť zůstává po určitou dobu neměnná, což regresní úlohu výrazně stabilizuje.
* **&epsilon;-greedy prozkoumávání**. S pravděpodobností &epsilon; provedeme náhodnou akci, jinak zvolíme akci s nejvyšší hodnotou Q. Začínáme s hodnotou &epsilon; blízkou 1 (a většinou tedy **prozkoumáváme**) a postupně ji snižujeme (stále více **využíváme naučené znalosti**), což přesně odpovídá rovnováze, o které jsme mluvili na začátku této lekce.

### Metody založené na hodnotách a na strategii

| | **Založené na hodnotách** (Q-learning, DQN) | **Založené na strategii** (gradient strategie, Actor-Critic) |
|---|---|---|
| Co se síť učí | Hodnotu Q každé akce | Pravděpodobnost každé akce (a u actor-critic také hodnotu stavu) |
| Jak vybíráme akci | Nejvyšší hodnotu Q (strategie je *implicitní*) | Vzorek ze sítě strategie (strategie je *explicitní*) |
| Prostor akcí | Pouze diskrétní akce (musíme najít maximum přes akce) | Diskrétní nebo spojité |
| Prozkoumávání | &epsilon;-greedy, přidané ručně | Vychází z náhodnosti samotné strategie |
| Opětovné využití dat | Vysoké – starší zkušenosti zůstávají užitečné (paměť opakovaného přehrávání) | Nízké – každá zkušenost se obvykle použije k jediné aktualizaci |
| Typická slabina | Může být nestabilní a citlivé na hyperparametry | Vysoký rozptyl, je zapotřebí mnoho epizod |

**Kterou metodu zvolit?** DQN je vhodnou volbou pro malou množinu diskrétních akcí, například pro zatlačení vozíku CartPole doleva nebo doprava. U spojitých akcí, jako je točivý moment kloubu robota, zvažte metodu gradientu strategie nebo actor-critic navrženou pro spojité akce. Tabulka popisuje tyto úvodní implementace, nikoli všechny varianty jednotlivých metod.

## ✍️ Cvičení: gradient strategie, Actor-Critic a DQN

Pokračujte v učení v následujících noteboocích:

* [RL v TensorFlow](CartPole-RL-TF.ipynb)
* [RL v PyTorch](CartPole-RL-PyTorch.ipynb)
* [Hluboká Q-síť (DQN) v PyTorch](CartPole-DQN-PyTorch.ipynb)

### Záznam o spuštění DQN

**ÚPLNÉ SPUŠTĚNÍ, 12. prosince 2026:** Všech 11 buněk s kódem se spustilo v novém kontejneru Dockeru se systémem Linux bez přístupu k síti, s Pythonem 3.12.16 a PyTorch 2.15.0+cu132 (Pouze CPU), Gymnasium 1.4.0, NumPy 1.26.4 a Matplotlib 3.9.4. Kontejner měl limit dvou procesorů; PyTorch použil jedno vlákno CPU. Trénování se seedem 0 proběhlo ve všech 400 epizodách a zahrnovalo 46 301 kroků prostředí. Trénování trvalo 83,2 sekundy; celý notebook 89,688 sekundy.

Nejlepší průměr během trénování v 20 epizodách vybraného kontrolního bodu byl 282,4. V 10 samostatných vyhodnocovacích epizodách (seeds 10000–10009), dosáhla chamtivá politika průměrné odměny 277,6, směrodatné odchylky 60,3 a rozmezí 188–420. Náhodná baseline v 50 epizodách (seeds 10000–10049) dosáhla průměru 20,2, směrodatné odchylky 8,0 a rozmezí 9–50. Notebook obsahuje skutečné výstupy a graf trénování. Tento běh překonal náhodné akce, ale úlohu CartPole při limitu 500 kroků **ne** vyřešil.

**NEBYLO SPUŠTĚNO:** Spouštění na GPU, interaktivní vykreslování, jiné operační systémy a volitelné experimenty s výzvou. Tyto výsledky popisují jeden seed trénování, nikoli spolehlivost napříč seedy ani záruku výsledků na jiném počítači.

## Další úlohy RL

Posilované učení je dnes rychle se rozvíjející oblastí výzkumu. Mezi zajímavé příklady posilovaného učení patří:

* Naučit počítač hrát **hry Atari**. Agent může jako pozorování používat snímky obrazovky a pomocí CNN z nich extrahovat příznaky; prostředí poskytuje odměnu. Prostředí Atari vyžadují samostatný `ale-py` balíček; viz [průvodce instalací Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Naučit počítač hrát deskové hry, například šachy a Go. V roce 2017 **AlphaZero** se samo od začátku naučilo hrát šachy, šógi a Go a při každém kroku se zlepšovalo hrou samo proti sobě.
* V průmyslu se RL používá k vytváření řídicích systémů na základě simulací. K tomu sloužil Project Bonsai od Microsoftu, ten už ale není dostupný (jeho produktová stránka byla odstraněna).

## Závěr

Představili jsme tři způsoby, jak trénovat agenty na základě odměn: gradienty politiky, učení actor-critic a Deep Q-Networks. Výsledky závisí na prostředí, algoritmu a náhodných volbách, takže trénování nemusí vždy uspět. V posilovaném učení je to normální a k práci patří i další pokusy s delším trénováním nebo jiným nastavením.

Aby bylo možné agenta spravedlivě vyhodnotit:

* Zaznamenejte si verze knihoven, hyperparametry, prostředí a náhodné seedy, které jste použili.
* Otestujte natrénovanou politiku v samostatných epizodách se seedy, které jste nepoužili při trénování.
* Porovnejte ji s agentem, který vybírá náhodné akce.
* Uveďte průměrnou návratnost a její rozptyl za mnoho epizod a několik trénovacích běhů, nejen nejlepší skóre.

Seedy usnadňují opakování běhu, výsledky se však mohou lišit na jiném hardwaru nebo softwaru.

Toto je teprve začátek vaší cesty k RL. Níže uvedená Výzva a Zadání vám umožní procvičit si ho a nejlépe se do něj ponoříte v samostatném kurzu.

## 🚀 Výzva

Prozkoumejte aplikace uvedené v části „Další úlohy RL“ a zkuste jednu z nich implementovat!

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Opakování a samostudium

Více o klasickém posilovaném učení se dozvíte v našem [kurikulu Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Podívejte se na [toto skvělé video](https://www.youtube.com/watch?v=qv6UVOQ0F44) o tom, jak se počítač může naučit hrát Super Mario.

## Zadání: [Natrénujte Mountain Car](lab/README.md)

Cílem tohoto zadání je natrénovat agenta v jiném prostředí Gymnasium: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->