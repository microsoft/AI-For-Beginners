# Hlboké posilňovacie učenie

Posilňovacie učenie (RL) sa považuje za jeden zo základných prístupov strojového učenia, popri učení s učiteľom a učení bez učiteľa. Pri učení s učiteľom sa spoliehame na množinu údajov so známymi výsledkami, zatiaľ čo RL je založené na **učení sa praxou**. Napríklad keď prvýkrát uvidíme počítačovú hru, začneme ju hrať, aj keď nepoznáme pravidlá, a čoskoro dokážeme zlepšovať svoje schopnosti samotným hraním a prispôsobovaním svojho správania.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Na vykonávanie RL potrebujeme:

* Prostredie **prostredie** alebo **simulátor** ktorý určuje pravidlá hry. Mali by sme vedieť spúšťať experimenty v simulátore a pozorovať výsledky.
* Určitú **funkciu odmeny**, ktorá udáva, nakoľko bol náš experiment úspešný. Pri učení sa hrať počítačovú hru by odmenou bolo naše konečné skóre.

Agent používa odmeny na prispôsobovanie svojho správania v priebehu mnohých epizód, hoci výsledky jednotlivých epizód sa nemusia zlepšovať. Niektoré prostredia poskytujú spätnú väzbu po každej akcii, iné poskytujú zriedkavé alebo oneskorené odmeny. Jediná odmena nemusí vždy ukazovať, nakoľko skoršia akcia prispela ku konečnému výsledku.

Počas RL zvyčajne vykonávame veľa experimentov. V každom experimente musíme nájsť rovnováhu medzi nasledovaním optimálnej stratégie, ktorú sme sa doteraz naučili (**využívanie**) a skúmaním nových možných stavov (**prieskum**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) je udržiavaným nástupcom OpenAI Gym. Poskytuje spoločné rozhranie pre prostredia, ako sú CartPole a Mountain Car; niektoré prostredia vyžadujú ďalšie balíky. Pozrite si [príručku základného používania](https://gymnasium.farama.org/introduction/basic_usage/) s informáciami o nastavení.

> Nasledujúce zápisníky s CartPole používajú Gymnasium. Jeden používa TensorFlow a dva PyTorch. Na voliteľnú vizualizáciu je potrebný balík `classic-control` navyše (`pip install "gymnasium[classic-control]"`) a displej. Výsledky tréningu sa pri jednotlivých spusteniach líšia a agent môže potrebovať ďalší tréning, kým udrží tyč v rovnováhe.

## Udržiavanie rovnováhy CartPole

Pravdepodobne ste už všetci videli moderné zariadenia na udržiavanie rovnováhy, ako sú *Segway* alebo *gyroskútre*. Dokážu automaticky udržiavať rovnováhu tak, že upravujú polohu kolies podľa signálu z akcelerometra alebo gyroskopu. V tejto časti sa naučíme riešiť podobný problém – udržiavanie tyče v rovnováhe. Je to podobné situácii, keď cirkusový umelec balansuje s tyčou na ruke, ale v tomto prípade sa tyč vychyľuje iba v jednej dimenzii.

Zjednodušená verzia udržiavania rovnováhy sa nazýva problém **CartPole** . Vo svete CartPole máme vodorovný vozík, ktorý sa môže pohybovať doľava alebo doprava, a cieľom je udržať zvislú tyč na vozíku v rovnováhe počas jeho pohybu.

<img alt="a cartpole" src="../../../../../translated_images/sk/cartpole.f52a67f27e058170.webp" width="200"/>

Na vytvorenie a používanie tohto prostredia potrebujeme niekoľko riadkov kódu Python:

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

Ku každému prostrediu možno pristupovať úplne rovnako:
* `env.reset()` spustí epizódu. Vráti prvé pozorovanie a `info` slovník s ďalšími informáciami.
* `env.step(action)` vykoná akciu a vráti päť hodnôt: nasledujúce pozorovanie, odmenu, `terminated`, `truncated` a `info`.
  * `terminated` nastane `True` keď úloha dosiahne koncový stav. V CartPole k tomu dôjde, keď sa tyč príliš nakloní alebo sa vozík vzdiali príliš ďaleko od stredu.
  * `truncated` nastane `True` keď epizódu zastaví nejaký vonkajší limit, napríklad maximálny počet krokov.
  * Každý z týchto prípadov ukončí epizódu, takže opakujeme cyklus, kým `terminated or truncated`.

Prečo sú tu dva príznaky? Po dosiahnutí časového limitu by tyč mohla ďalej balansovať, preto môže učiaci sa algoritmus použiť vlastný odhad zostávajúcej odmeny. Učenie sa z vlastného odhadu budúcej odmeny namiesto čakania na skutočné odmeny sa nazýva **bootstrapping**. Po páde už nemožno nič získať, takže netreba nič odhadovať. S touto myšlienkou sa znovu stretnete v zápisníkoch o actor-critic.

Tento príklad sa spúšťa bez displeja a používa náhodnú politiku, takže agenta netrénuje. Ak chcete vizuálne okno, vytvorte samostatné prostredie s parametrom `render_mode="human"`; vykresľovanie vyžaduje kompatibilný displej a závislosti classic-control.

> Mnohé staršie návody boli napísané pre staršie verzie balíka `gym` , v ktorom `step()` vracia štyri hodnoty. Ak sa zobrazí `ValueError: too many values to unpack (expected 4)`, kód očakáva štyri hodnoty; Gymnasium vracia päť, ako je uvedené vyššie.

V uvedenom príklade vykonávame v každom kroku náhodnú akciu, preto je trvanie experimentu veľmi krátke:

![CartPole bez udržiavania rovnováhy](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Cieľom algoritmu RL je natrénovať model, takzvanú **politiku** &pi; , ktorá vráti akciu ako reakciu na daný stav. Politiku môžeme považovať aj za pravdepodobnostnú, napríklad pre ľubovoľný stav *s* a akciu *a* vráti pravdepodobnosť &pi;(*a*|*s*) , že by sme mali vykonať *a* v stave *s*.

## Algoritmus gradientu politiky

Najzrejmejším spôsobom modelovania politiky je vytvoriť neurónovú sieť, ktorá prijíma ako vstup stavy a vracia zodpovedajúce akcie (alebo presnejšie pravdepodobnosti všetkých akcií). V istom zmysle by to bola podobná úloha ako bežná klasifikácia, s podstatným rozdielom: vopred nevieme, aké akcie by sme mali vykonať v jednotlivých krokoch.

Cieľom je tu odhadnúť tieto pravdepodobnosti. Pre každý krok vypočítame **diskontovaný výnos**: , teda odmenu v danom kroku plus budúce odmeny vážené postupnými mocninami hodnoty &gamma; (napríklad 0,99). Odmeny, ktoré prídu neskôr, tak majú z pohľadu daného kroku menšiu váhu. Aktualizácia politiky zvyšuje pravdepodobnosť akcií spojených s vyššími výnosmi.

> Viac o algoritme gradientu politiky a jeho fungovaní sa dozviete v [ukážkovom zápisníku](CartPole-RL-TF.ipynb).

## Algoritmus Actor-Critic

Vylepšená verzia prístupu s gradientom politiky sa nazýva **Actor-Critic**. . Základnou myšlienkou je trénovať neurónovú sieť tak, aby vracala dve veci:

* Politiku, ktorá určuje, ktorú akciu vykonať. Táto časť sa nazýva **actor**
* Odhad celkovej odmeny, ktorú môžeme očakávať v tomto stave – táto časť sa nazýva **critic**.

Na rozdiel od protichodných úloh v [GAN](../../4-ComputerVision/10-GANs/README.md)actor a critic spolupracujú: critic odhaduje očakávaný výnos a pomáha trénovať actor. Môžu zdieľať niektoré vrstvy siete.

Keďže poznáme skutočné kumulatívne odmeny aj výsledky vrátené criticom počas experimentu, je pomerne jednoduché vytvoriť stratovú funkciu, ktorá minimalizuje rozdiel medzi nimi. Tak získame **stratu kritika**. Stratu **actora** môžeme vypočítať rovnakým spôsobom ako v algoritme gradientu politiky.

Po spustení jedného z týchto algoritmov môžeme očakávať, že sa náš CartPole bude správať takto:

![CartPole udržiavajúci rovnováhu](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL založené na hodnotách: hlboké Q-siete (DQN)

Metódy založené na gradiente politiky vrátane actor-critic sa učia **politiku** priamo. Iná skupina algoritmov RL sa učí, nakoľko je každá akcia **hodnotná** , a potom z týchto hodnôt odvodí politiku.

Ústredným objektom je **Q-funkcia** (Q znamená *kvalitu*). *Q*(*s*, *a*) je celková diskontovaná odmena, ktorú očakávame, ak vykonáme akciu *a* v stave *s*, a potom budeme pokračovať v hre čo najlepšie. Ak by sme poznali *Q*, , politika by bola jednoduchá – v každom stave by sme jednoducho vybrali akciu s najvyššou hodnotou:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ V časti Actor-Critic *critic* odhadoval hodnotu **stavu** *V*(*s*). Q-funkcia je podobná, ale odhaduje hodnotu dvojice **stav-akcia**, , vďaka čomu môžeme vyberať medzi akciami bez samostatného actora.

### Bellmanova rovnica

Q-funkcia má užitočnú rekurzívnu vlastnosť. Hodnota vykonania akcie *a* v stave *s* je odmena *r* , ktorú získame okamžite, plus diskontovaná hodnota najlepšej akcie v nasledujúcom stave *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Tu &gamma; je rovnaký diskontný faktor, aký sme použili pri gradientoch politiky. Klasické **Q-learning** uchováva *Q* v tabuľke (jeden riadok pre každý stav a jeden stĺpec pre každú akciu) a opakovane približuje každú položku k pravej strane tejto rovnice. Rýchlosť učenia &alpha; určuje veľkosť každej aktualizácie:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Tabuľka funguje iba vtedy, keď je počet stavov malý. V CartPole stav pozostáva zo 4 spojitých čísel, takže existuje nekonečne veľa stavov. Myšlienka **hlbokej Q-siete (DQN)** spočíva v nahradení tabuľky neurónovou sieťou, ktorá prijíma stav a vracia jednu hodnotu Q pre každú akciu (v prípade CartPole dve hodnoty: „zatlačiť doľava“ a „zatlačiť doprava“). Trénujeme ju ako regresný model, pričom cieľová hodnota vychádza z Bellmanovej rovnice:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Zápisník používa **Huberovu stratu** (`smooth_l1_loss` s predvoleným prahom 1): pri malých chybách je kvadratická a pri veľkých lineárna, takže občasné veľké chyby majú menší vplyv než pri kvadratickej chybe. Iba príznak `terminated` zastaví budúcu odmenu. Skrátenie epizódy z dôvodu časového limitu ukončí jej cyklus, ale stále umožňuje bootstrapping z posledného pozorovania.

### Triky, vďaka ktorým DQN funguje

Tréning siete na jej vlastných predikciách je nestabilný, pretože cieľ sa počas učenia neustále mení a po sebe nasledujúce kroky jednej epizódy sú silne korelované (na rozdiel od premiešaných príkladov v bežnej množine údajov). Algoritmus DQN, ktorý preslávili [výsledky DeepMind v hrách Atari](https://www.nature.com/articles/nature14236), používa tri prvky na riešenie tohto problému:

* **Pamäť na opakovanie**. Každý prechod ukladáme (*s*, *a*, *r*, *s'*, *ukončené*) do veľkej pamäte a trénujeme na malých náhodných dávkach z nej. Tým sa znižuje korelácia medzi príkladmi v dávke a každú skúsenosť môžeme opakovane využiť.
* **Cieľová sieť**. Udržiavame druhú kópiu siete, ktorá sa používa iba na výpočet cieľových hodnôt, a aktualizujeme ju pomaly (občas skopírujeme váhy alebo ich pri každom kroku trochu premiešame). Cieľová sieť sa istý čas nemení, vďaka čomu je regresná úloha oveľa stabilnejšia.
* **&epsilon;prieskum pomocou ε-greedy**. S pravdepodobnosťou &epsilon; vykonáme náhodnú akciu, inak zvolíme akciu s najvyššou hodnotou Q. Začíname s hodnotou &epsilon; blízkou 1 (prevažne **prieskumu**) a postupne ju znižujeme (čoraz viac **využívaniu**), čo presne zodpovedá rovnováhe, o ktorej sme hovorili na začiatku tejto lekcie.

### Metódy založené na hodnotách a na politike

| | **Založené na hodnotách** (Q-learning, DQN) | **Založené na politike** (gradient politiky, Actor-Critic) |
|---|---|---|
| Čo sa sieť učí | Hodnotu Q každej akcie | Pravdepodobnosť každej akcie (a pri actor-critic aj hodnotu stavu) |
| Ako vyberáme akciu | Najvyššia hodnota Q (politika je *implicitná*) | Vzorka z politickej siete (politika je *explicitná*) |
| Priestor akcií | Iba diskrétne akcie (musíme nájsť maximum spomedzi akcií) | Diskrétne alebo spojité |
| Prieskum | &epsilon;ε-greedy, pridaný ručne | Vyplýva z náhodnosti samotnej politiky |
| Opätovné využitie údajov | Vysoké – staršie skúsenosti zostávajú užitočné (pamäť na opakovanie) | Nízke – každá skúsenosť sa zvyčajne použije na jednu aktualizáciu |
| Typická slabina | Môže byť nestabilný a citlivý na hyperparametre | Veľký rozptyl, potrebných je veľa epizód |

**Ktorý z nich si vybrať?** DQN je vhodnou voľbou pre malú množinu diskrétnych akcií, napríklad posunutie vozíka CartPole doľava alebo doprava. Pri spojitých akciách, ako je krútiaci moment kĺbu robota, zvážte metódu založenú na gradiente politiky alebo actor-critic určenú pre spojité akcie. Tabuľka opisuje tieto úvodné implementácie, nie všetky varianty jednotlivých metód.

## ✍️ Cvičenia: gradient politiky, Actor-Critic a DQN

Pokračujte v učení v nasledujúcich zápisníkoch:

* [RL v TensorFlow](CartPole-RL-TF.ipynb)
* [RL v PyTorch](CartPole-RL-PyTorch.ipynb)
* [Hlboká Q-sieť (DQN) v PyTorch](CartPole-DQN-PyTorch.ipynb)

### Záznam o vykonaní DQN

**ÚPLNE VYKONANÉ, 12. decembra 2026:** Všetkých 11 buniek s kódom sa spustilo v novom kontajneri Docker so systémom Linux bez prístupu k sieti, s verziami Python 3.12.16, PyTorch 2.15.0+cu132 (iba CPU), Gymnasium 1.4.0, NumPy 1.26.4 a Matplotlib 3.9.4. Kontajner mal limit dvoch procesorov; PyTorch používal jedno vlákno CPU. Tréning so seed 0 prebehol počas všetkých 400 epizód a 46 301 krokov prostredia. Tréning trval 83,2 sekundy; celý zápisník sa vykonal za 89,688 sekundy.

Najlepší priemer za 20 epizód tréningu pri vybranom kontrolnom bode bol 282,4. V 10 samostatných evaluačných epizódach (semená 10000 – 10009), dosiahla politika s chamtivým výberom akcií priemernú odmenu 277,6, štandardnú odchýlku 60,3 a rozsah 188 – 420. Náhodný základný model testovaný v 50 epizódach (semená 10000 – 10049) dosiahol priemernú odmenu 20,2, štandardnú odchýlku 8,0 a rozsah 9 – 50. Notebook obsahuje skutočné výstupy a graf tréningu. Tento beh prekonal náhodné akcie, ale **nevyriešil** CartPole pri limite 500 krokov.

**NESPUSTENÉ:** Spúšťanie na GPU, interaktívne vykresľovanie, iné operačné systémy a voliteľné experimenty s výzvou. Tieto výsledky opisujú jeden tréningový seed, nie spoľahlivosť naprieč seedmi ani záruku výsledku na inom počítači.

## Ďalšie úlohy RL

Posilňované učenie je v súčasnosti rýchlo sa rozvíjajúcou oblasťou výskumu. Medzi zaujímavé príklady posilňovaného učenia patria:

* Naučiť počítač hrať **Atari hry**. Agent môže ako pozorovania používať snímky obrazovky a pomocou CNN z nich extrahovať príznaky; prostredie poskytuje odmenu. Prostredia Atari vyžadujú samostatný `ale-py` balík; pozrite si [návod na inštaláciu Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Naučiť počítač hrať stolové hry, napríklad šach a Go. V roku 2017 sa **AlphaZero** naučil šach, šógi a Go od základov tým, že hral sám proti sebe a pri každom kroku sa zlepšoval.
* V priemysle sa RL používa na tvorbu riadiacich systémov na základe simulácií. Na tento účel vznikol Microsoft Project Bonsai, ktorý však už nie je dostupný (jeho produktová stránka bola odstránená).

## Záver

Predstavili sme tri spôsoby trénovania agentov na základe odmien: gradienty politiky, učenie actor-critic a hlboké Q-siete. Výsledky závisia od prostredia, algoritmu a náhodných volieb, takže tréningový beh nemusí vždy uspieť. V posilňovanom učení je to bežné a súčasťou práce je skúšať to znova s dlhším tréningom alebo inými nastaveniami.

Ak chcete agenta spravodlivo vyhodnotiť:

* Zapíšte si verzie knižníc, hyperparametre, prostredie a náhodné seedy, ktoré ste použili.
* Otestujte natrénovanú politiku v samostatných epizódach so seedmi, ktoré ste nepoužili pri tréningu.
* Porovnajte ju s agentom, ktorý vyberá akcie náhodne.
* Uveďte priemer a rozptyl návratností z mnohých epizód a viacerých tréningových behov, nielen svoje najlepšie skóre.

Seedy uľahčujú opakovanie behu, výsledky sa však môžu líšiť na inom hardvéri alebo softvéri.

Toto je len začiatok vašej cesty do sveta RL. Výzva a zadanie nižšie vám umožnia precvičiť si tieto postupy a najlepším spôsobom, ako ísť viac do hĺbky, je samostatný kurz.

## 🚀 Výzva

Preskúmajte aplikácie uvedené v časti „Ďalšie úlohy RL“ a skúste jednu z nich implementovať!

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Opakovanie a samoštúdium

Viac informácií o klasickom posilňovanom učení nájdete v našom [učebnom programe Strojové učenie pre začiatočníkov](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Pozrite si [toto skvelé video](https://www.youtube.com/watch?v=qv6UVOQ0F44) o tom, ako sa počítač môže naučiť hrať Super Mario.

## Zadanie: [Natrénujte Mountain Car](lab/README.md)

Cieľom tohto zadania je natrénovať agenta v inom prostredí Gymnasium: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->