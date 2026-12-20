# Mafunzo ya Kuimarisha kwa Kina

Mafunzo ya kuimarisha (RL) huchukuliwa kuwa mojawapo ya dhana za msingi za ujifunzaji wa mashine, pamoja na ujifunzaji unaosimamiwa na ujifunzaji usiosimamiwa. Katika ujifunzaji unaosimamiwa tunategemea seti ya data yenye matokeo yanayojulikana, ilhali RL hutegemea **kujifunza kwa vitendo**. Kwa mfano, tunapoona mchezo wa kompyuta kwa mara ya kwanza, tunaanza kucheza hata bila kujua sheria, na hivi karibuni tunaweza kuboresha ujuzi wetu kwa kucheza tu na kurekebisha mienendo yetu.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Ili kutekeleza RL, tunahitaji:

* Mazingira **mazingira** au **kiigaji** yanayoweka sheria za mchezo. Tunapaswa kuweza kufanya majaribio katika kiigaji na kuchunguza matokeo.
* Baadhi ya **kazi ya zawadi**, inayoonyesha jinsi jaribio letu lilivyofanikiwa. Katika kujifunza kucheza mchezo wa kompyuta, zawadi itakuwa alama yetu ya mwisho.

Wakala hutumia zawadi kurekebisha mienendo yake katika vipindi vingi, ingawa si lazima kila kipindi kiboreshwe. Baadhi ya mazingira hutoa mrejesho baada ya kila kitendo, ilhali mengine hutoa zawadi chache au zilizochelewa. Zawadi moja haiwezi kila mara kuonyesha mchango wa kitendo cha awali katika matokeo ya mwisho.

Wakati wa RL, kwa kawaida tunafanya majaribio mengi. Katika kila jaribio, tunahitaji kusawazisha kati ya kufuata mkakati bora zaidi ambao tumejifunza kufikia sasa (**unyonyaji**) na kuchunguza hali mpya zinazowezekana (**uchunguzi**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) ni mrithi unaodumishwa wa OpenAI Gym. Hutoa kiolesura cha pamoja kwa mazingira kama CartPole na Mountain Car; baadhi ya mazingira yanahitaji vifurushi vya ziada. Tazama [mwongozo wa matumizi ya msingi](https://gymnasium.farama.org/introduction/basic_usage/) kwa maelekezo ya usanidi.

> Daftari za CartPole hapa chini hutumia Gymnasium. Moja hutumia TensorFlow na mbili hutumia PyTorch. Taswira ya hiari inahitaji `classic-control` ziada (`pip install "gymnasium[classic-control]"`) na skrini. Matokeo ya mafunzo hutofautiana kutoka utekelezaji mmoja hadi mwingine, na huenda wakala akahitaji mafunzo zaidi kabla ya kuweza kudumisha usawaziko wa nguzo.

## Kusawazisha CartPole

Huenda nyote mmeona vifaa vya kisasa vya kusawazisha kama vile *Segway* au *Gyroscooters*. Vinaweza kujisawazisha kiotomatiki kwa kurekebisha magurudumu yake kulingana na ishara kutoka kwa kipima kasi au gyroscope. Katika sehemu hii, tutajifunza jinsi ya kutatua tatizo linalofanana—kusawazisha nguzo. Hili linafanana na hali ambapo msanii wa sarakasi anahitaji kusawazisha nguzo mkononi mwake—lakini kusawazisha nguzo huku hutokea katika mwelekeo mmoja tu.

Toleo lililorahisishwa la kusawazisha linajulikana kama tatizo la **CartPole** tatizo. Katika ulimwengu wa cartpole, tuna kigari kinachoteleza kwa mlalo na kusogea kushoto au kulia, na lengo ni kusawazisha nguzo wima juu ya kigari hicho kinaposogea.

<img alt="a cartpole" src="../../../../../translated_images/sw/cartpole.f52a67f27e058170.webp" width="200"/>

Ili kuunda na kutumia mazingira haya, tunahitaji mistari michache ya msimbo wa Python:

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

Kila mazingira yanaweza kufikiwa kwa njia ileile kabisa:
* `env.reset()` huanzisha kipindi. Hurejesha uchunguzi wa kwanza na `info` kamusi yenye maelezo ya ziada.
* `env.step(action)` huchukua kitendo na kurejesha thamani tano: uchunguzi unaofuata, zawadi, `terminated`, `truncated` na `info`.
  * `terminated` ni `True` wakati kazi inapofikia hali ya mwisho. Katika CartPole, hili hutokea nguzo inapoinama kupita kiasi au kigari kinaposogea mbali sana na katikati.
  * `truncated` ni `True` wakati kikomo cha nje, kama vile idadi ya juu zaidi ya hatua, kinaposimamisha kipindi.
  * Kimojawapo humaliza kipindi, kwa hiyo tunazungusha hadi `terminated or truncated`.

Kwa nini kuna alama mbili? Baada ya muda kuisha, nguzo ingeweza kuendelea kusawazika, kwa hiyo algoriti ya kujifunza inaweza kutumia makadirio yake yenyewe ya zawadi itakayopatikana baadaye. Kujifunza kwa kutumia makadirio yako mwenyewe ya zawadi ya baadaye, badala ya kusubiri zawadi halisi, huitwa **kujifunza kwa kutumia makadirio**. Baada ya kuanguka hakuna zawadi zaidi inayoweza kupatikana, kwa hiyo hakuna cha kukadiria. Utakutana tena na wazo hili katika daftari za actor-critic.

Mfano huu hutekelezwa bila skrini na hutumia sera ya nasibu, kwa hiyo haumfundishi wakala. Ili kufungua dirisha la kuona, unda mazingira tofauti kwa kutumia `render_mode="human"`; uwasilishaji wa picha unahitaji skrini inayooana na vitegemezi vya classic-control.

> Mafunzo mengi ya zamani yaliandikwa kwa matoleo ya awali ya kifurushi cha `gym` ambapo `step()` hurejesha thamani nne. Ukiona `ValueError: too many values to unpack (expected 4)`, msimbo unatarajia thamani nne; Gymnasium hurejesha tano, kama ilivyoonyeshwa hapo juu.

Katika mfano ulio hapo juu tunafanya kitendo cha nasibu katika kila hatua, ndiyo maana kipindi cha jaribio ni kifupi sana:

![cartpole isiyosawazika](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Lengo la algoriti ya RL ni kufundisha modeli—kinachoitwa **sera** &pi; —itakayorejesha kitendo kulingana na hali fulani. Tunaweza pia kuichukulia sera kuwa ya uwezekano; kwa mfano, kwa hali yoyote *s* na kitendo *a* itarejesha uwezekano &pi;(*a*|*s*) kwamba tunapaswa kuchukua *a* katika hali *s*.

## Algoriti ya Mteremko wa Sera

Njia iliyo wazi zaidi ya kuunda modeli ya sera ni kuunda mtandao wa neva unaopokea hali kama ingizo na kurejesha vitendo vinavyolingana (au tuseme uwezekano wa vitendo vyote). Kwa namna fulani, hili lingefanana na kazi ya kawaida ya uainishaji, ila tofauti kubwa ni kwamba hatujui mapema ni vitendo gani tunapaswa kuchukua katika kila hatua.

Wazo hapa ni kukadiria uwezekano huo. Kwa kila hatua tunakokotoa **faida iliyopunguzwa**: zawadi ya hatua hiyo pamoja na zawadi za baadaye, zikiwa zimepimwa kwa nguvu zinazofuatana za &gamma; (kwa mfano, 0.99). Kwa hiyo, zawadi za baadaye zaidi huwa na uzito mdogo kutoka kwa mtazamo wa hatua hiyo. Sasisho la sera huongeza uwezekano wa vitendo vinavyohusishwa na faida kubwa zaidi.

> Pata maelezo zaidi kuhusu algoriti ya Mteremko wa Sera na uione ikifanya kazi katika [daftari la mfano](CartPole-RL-TF.ipynb).

## Algoriti ya Actor-Critic

Toleo lililoboreshwa la mbinu ya Miteremko ya Sera huitwa **Actor-Critic**. Wazo kuu ni kwamba mtandao wa neva unafundishwa kurejesha vitu viwili:

* Sera, inayoamua kitendo cha kuchukua. Sehemu hii huitwa **actor**
* Makadirio ya jumla ya zawadi tunayotarajia kupata katika hali hii—sehemu hii huitwa **critic**.

Tofauti na majukumu hasimu katika [GAN](../../4-ComputerVision/10-GANs/README.md), actor na critic hushirikiana: critic hukadiria faida inayotarajiwa na kusaidia kumfundisha actor. Wanaweza kutumia baadhi ya tabaka za mtandao kwa pamoja.

Kwa kuwa tunajua zawadi halisi zilizokusanywa na matokeo yaliyorejeshwa na critic wakati wa jaribio, ni rahisi kiasi kuunda kipengele cha hasara kitakachopunguza tofauti kati yao. Hilo litatupatia **hasara ya critic**. Tunaweza kukokotoa **hasara ya actor** kwa kutumia mbinu ileile ya algoriti ya mteremko wa sera.

Baada ya kutekeleza mojawapo ya algoriti hizo, tunaweza kutarajia CartPole yetu iwe na tabia kama hii:

![cartpole inayosawazika](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL inayotegemea Thamani: Mitandao ya Kina ya Q (DQN)

Mbinu za mteremko wa sera, zikiwemo actor-critic, hujifunza **sera** moja kwa moja. Familia nyingine ya algoriti za RL hujifunza jinsi **kilivyo na thamani** kila kitendo, kisha hupata sera kutokana na thamani hizo.

Dhana kuu ni **Q-function** (Q inawakilisha *ubora*). *Q*(*s*, *a*) ni jumla ya zawadi iliyopunguzwa tunayotarajia kukusanya tukichukua kitendo *a* katika hali *s*, kisha tuendelee kucheza kadiri tuwezavyo. Kama tungejua *Q*, sera ingekuwa rahisi sana—katika kila hali tungechagua tu kitendo chenye thamani ya juu zaidi:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Katika sehemu ya Actor-Critic *critic* alikadiria thamani ya **hali** *V*(*s*). Q-function inafanana, lakini hukadiria thamani ya **jozi ya hali na kitendo**, ambayo hutuwezesha kuchagua kati ya vitendo bila actor tofauti.

### Mlinganyo wa Bellman

Q-function ina sifa nzuri ya kujirudia. Thamani ya kuchukua kitendo *a* katika hali *s* ni zawadi *r* tunayopata mara moja, pamoja na thamani iliyopunguzwa ya kitendo bora zaidi katika hali inayofuata *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Hapa &gamma; ni kipengele kilekile cha upunguzaji tulichotumia kwa miteremko ya sera. Q-learning ya kawaida **Q-learning** huhifadhi *Q* katika jedwali (safu moja kwa kila hali, na safu wima moja kwa kila kitendo) na husogeza kila ingizo hatua kwa hatua kuelekea upande wa kulia wa mlinganyo huu. Kiwango cha ujifunzaji &alpha; hudhibiti ukubwa wa kila sasisho:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Jedwali hufanya kazi tu kunapokuwa na hali chache. Katika CartPole, hali ina namba 4 zinazoendelea, kwa hiyo kuna hali zisizo na kikomo. Wazo la **Mtandao wa Kina wa Q (DQN)** ni kubadilisha jedwali na mtandao wa neva unaopokea hali na kurejesha thamani moja ya Q kwa kila kitendo (kwa CartPole, namba mbili: "sukuma kushoto" na "sukuma kulia"). Tunaufundisha kama modeli ya urejeleaji, ambapo lengo hutokana na mlinganyo wa Bellman:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Daftari linatumia **hasara ya Huber** (`smooth_l1_loss` yenye kizingiti chake chaguomsingi cha 1): huwa ya daraja la pili kwa makosa madogo na ya mstari kwa makosa makubwa, kwa hiyo makosa makubwa ya hapa na pale huwa na ushawishi mdogo kuliko ilivyo kwa kosa la mraba. Ni `terminated` pekee inayokata zawadi za baadaye. Kukatishwa kwa kipindi kwa sababu ya kikomo cha muda humaliza mzunguko wa kipindi, lakini bado huruhusu kutumia makadirio kutoka kwa uchunguzi wa mwisho.

### Mbinu zinazofanya DQN ifanye kazi

Kufundisha mtandao kwa kutumia utabiri wake wenyewe hakutulii, kwa sababu lengo hubadilika tunapojifunza, na kwa sababu hatua zinazofuatana za kipindi kimoja zinahusiana sana (tofauti na mifano iliyochanganywa katika seti ya kawaida ya data). Algoriti ya DQN, iliyopata umaarufu kutokana na [matokeo ya DeepMind kwenye michezo ya Atari](https://www.nature.com/articles/nature14236), hutumia vipengele vitatu kukabiliana na hili:

* **Bafa ya marudio**. Tunahifadhi kila mpito (*s*, *a*, *r*, *s'*, *terminated*) katika hifadhi kubwa na kufundisha kwa kutumia makundi madogo yaliyochaguliwa kwa nasibu kutoka humo. Hili hupunguza uhusiano kati ya mifano katika kundi na hutuwezesha kutumia tena kila uzoefu mara nyingi.
* **Mtandao lengwa**. Tunadumisha nakala ya pili ya mtandao inayotumika tu kukokotoa malengo, na kuisasisha polepole (nakili uzani kila baada ya muda fulani, au changanya uzani huo kidogo katika kila hatua). Lengo hubaki bila kubadilika kwa muda, jambo linalofanya tatizo la urejeleaji kuwa thabiti zaidi.
* **&epsilon;uchunguzi wa ε-greedy**. Kwa uwezekano wa &epsilon; tunachukua kitendo cha nasibu; vinginevyo tunachukua kitendo chenye thamani ya juu zaidi ya Q. Tunaanza na &epsilon; karibu na 1 (hasa **uchunguzi**) na kuupunguza hatua kwa hatua (zaidi na zaidi **unyonyaji**), ambao ndio uwiano tuliojadili mwanzoni mwa somo hili.

### Mbinu zinazotegemea thamani dhidi ya zile zinazotegemea sera

| | **Zinazotegemea thamani** (Q-learning, DQN) | **Zinazotegemea sera** (Miteremko ya Sera, Actor-Critic) |
|---|---|---|
| Kile ambacho mtandao hujifunza | Thamani ya Q ya kila kitendo | Uwezekano wa kila kitendo (na, kwa actor-critic, thamani ya hali) |
| Jinsi tunavyochagua kitendo | Thamani ya juu zaidi ya Q (sera ni *fiche*) | Chagua kutoka kwenye mtandao wa sera (sera ni *wazi*) |
| Nafasi ya vitendo | Vitendo bainifu pekee (tunahitaji kupata thamani ya juu zaidi kati ya vitendo) | Bainifu au endelevu |
| Uchunguzi | &epsilon;ε-greedy, huongezwa kwa mkono | Hutokana na nasibu ya sera yenyewe |
| Utumiaji upya wa data | Juu—uzoefu wa zamani hubaki kuwa na manufaa (bafa ya marudio) | Chini—kwa kawaida kila uzoefu hutumiwa kwa sasisho moja |
| Udhaifu wa kawaida | Inaweza kuyumba na kuathiriwa na vigezo vya usanidi | Tofauti kubwa; vipindi vingi vinahitajika |

**Unapaswa kuchagua ipi?** DQN ni chaguo kwa seti ndogo ya vitendo bainifu, kama vile kusukuma kigari cha CartPole kushoto au kulia. Kwa vitendo endelevu, kama vile torati ya kiungo cha roboti, zingatia mbinu ya mteremko wa sera au actor-critic iliyoundwa kwa vitendo endelevu. Jedwali linaeleza utekelezaji huu wa utangulizi, si kila toleo la kila mbinu.

## ✍️ Mazoezi: Miteremko ya Sera, Actor-Critic na DQN

Endelea kujifunza katika daftari zifuatazo:

* [RL katika TensorFlow](CartPole-RL-TF.ipynb)
* [RL katika PyTorch](CartPole-RL-PyTorch.ipynb)
* [Mtandao wa Kina wa Q (DQN) katika PyTorch](CartPole-DQN-PyTorch.ipynb)

### Rekodi ya utekelezaji wa DQN

**UTEKELEZWA-KAMILI, 12 Desemba 2026:** Visanduku vyote 11 vya msimbo viliendeshwa katika kontena jipya la Linux Docker bila ufikiaji wa mtandao, kwa Python 3.12.16, PyTorch 2.15.0+cu132 (CPU pekee), Gymnasium 1.4.0, NumPy 1.26.4 na Matplotlib 3.9.4. Kontena lilikuwa na kikomo cha CPU mbili; PyTorch ilitumia nyuzi moja ya CPU. Mafunzo yenye seed 0 yaliendesha vipindi vyote 400 na hatua 46,301 za mazingira. Muda wa mafunzo ulikuwa sekunde 83.2; daftari lote lilichukua sekunde 89.688.

Wastani bora wa mafunzo wa vipindi 20 wa checkpoint iliyochaguliwa ulikuwa 282.4. Katika vipindi 10 tofauti vya tathmini (mbegu 10000-10009), sera ya kuchagua hatua yenye thamani kubwa zaidi ilipata wastani wa zawadi wa 277.6, mkengeuko sanifu wa 60.3 na masafa ya 188-420. Msingi wa matendo ya nasibu wa vipindi 50 (mbegu 10000-10049) ulipata wastani wa 20.2, mkengeuko sanifu wa 8.0 na masafa ya 9-50. Daftari linajumuisha matokeo halisi na mchoro wa mafunzo. Uendeshaji huu uliimarika ikilinganishwa na matendo ya nasibu, lakini **haukuweza** kutatua CartPole katika kikomo chake cha hatua 500.

**HAIKUENDESHWA:** Utekelezaji kwenye GPU, uonyeshaji mwingiliano, mifumo mingine ya uendeshaji na majaribio ya hiari ya changamoto. Matokeo haya yanaeleza mbegu moja ya mafunzo, si uthabiti katika mbegu mbalimbali wala dhamana ya matokeo sawa kwenye kompyuta nyingine.

## Kazi Nyingine za RL

Siku hizi, Ujifunzaji wa Kuimarisha ni uwanja wa utafiti unaokua kwa kasi. Baadhi ya mifano ya kuvutia ya ujifunzaji wa kuimarisha ni:

* Kufundisha kompyuta kucheza **Michezo ya Atari**. Wakala anaweza kutumia picha za skrini kama uchunguzi, na CNN kutoa vipengele; mazingira hutoa zawadi. Mazingira ya Atari yanahitaji `ale-py` kifurushi [mwongozo wa usakinishaji wa Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Kufundisha kompyuta kucheza michezo ya ubao, kama vile Chess na Go. Mnamo 2017, **AlphaZero** ilijifunza Chess, shogi na Go kuanzia mwanzo kwa kucheza dhidi yake yenyewe, na kuboreka katika kila hatua.
* Katika sekta ya viwanda, RL hutumika kuunda mifumo ya udhibiti kupitia uigaji. Project Bonsai ya Microsoft iliundwa kwa ajili hiyo, lakini haipatikani tena (ukurasa wake wa bidhaa umeondolewa).

## Hitimisho

Tumeanzisha njia tatu za kufundisha mawakala kwa kutumia zawadi: gradienti za sera, ujifunzaji wa mwigizaji-mhakiki na Deep Q-Networks. Matokeo hutegemea mazingira, algoriti na chaguo za nasibu, kwa hivyo mafunzo hayafaulu kila wakati. Hilo ni jambo la kawaida katika ujifunzaji wa kuimarisha, na kujaribu tena kwa mafunzo zaidi au mipangilio mingine ni sehemu ya kazi.

Ili kumtathmini wakala kwa haki:

* Andika matoleo ya maktaba, vigezo vya hyperparameter, mazingira na mbegu nasibu ulizotumia.
* Jaribu sera iliyofunzwa katika vipindi tofauti, kwa kutumia mbegu ambazo hukuzitumia kwenye mafunzo.
* Linganisha na wakala anayechagua matendo ya nasibu.
* Ripoti wastani na mtawanyiko wa mapato katika vipindi vingi na uendeshaji kadhaa wa mafunzo, si alama yako bora pekee.

Mbegu hurahisisha kurudia uendeshaji, lakini matokeo bado yanaweza kutofautiana kwenye maunzi au programu nyingine.

Huu ni mwanzo tu wa safari yako ya kujifunza RL. Changamoto na Kazi hapa chini zinakupa nafasi ya kufanya mazoezi, na kozi tofauti ndiyo njia bora ya kujifunza kwa kina zaidi.

## 🚀 Changamoto

Chunguza matumizi yaliyoorodheshwa katika sehemu ya 'Kazi Nyingine za RL' na ujaribu kutekeleza mojawapo!

## [Jaribio la baada ya mhadhara](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Mapitio na Kujisomea

Jifunze zaidi kuhusu ujifunzaji wa kuimarisha wa jadi katika [Mtaala wa Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Tazama [video hii nzuri](https://www.youtube.com/watch?v=qv6UVOQ0F44) inayoeleza jinsi kompyuta inavyoweza kujifunza kucheza Super Mario.

## Kazi ya kufanya: [Funza Mountain Car](lab/README.md)

Lengo lako katika kazi hii ni kumfunza wakala katika mazingira tofauti ya Gymnasium: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->