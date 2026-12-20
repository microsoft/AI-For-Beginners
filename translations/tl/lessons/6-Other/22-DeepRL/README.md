# Malalim na Reinforcement Learning

Reinforcement learning (RL) ay itinuturing na isa sa mga pangunahing paradigma sa machine learning, kasabay ng supervised learning at unsupervised learning. Samantalang sa supervised learning ay umaasa tayo sa dataset na may alam nang mga resulta, nakabatay ang RL sa **pagkatuto sa pamamagitan ng paggawa**. Halimbawa, kapag una nating makita ang isang computer game, nagsisimula tayong maglaro kahit hindi natin alam ang mga tuntunin, at di-magtatagal ay napapahusay natin ang ating kakayahan sa pamamagitan lamang ng paglalaro at pagsasaayos ng ating pagkilos.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Para maisagawa ang RL, kailangan natin ng:

* Isang **kapaligiran** o **simulator** na nagtatakda ng mga tuntunin ng laro. Dapat ay mapatakbo natin ang mga eksperimento sa simulator at maobserbahan ang mga resulta.
* Isang **function ng gantimpala**, na nagpapahiwatig kung gaano naging matagumpay ang ating eksperimento. Sa pagkatutong maglaro ng computer game, ang gantimpala ay ang ating huling iskor.

Gumagamit ang isang agent ng mga gantimpala upang isaayos ang pagkilos nito sa maraming episode, bagaman hindi kailangang bumuti ang bawat episode. May mga kapaligirang nagbibigay ng feedback pagkatapos ng bawat pagkilos, samantalang ang iba ay nagbibigay ng kalat-kalat o naantalang gantimpala. Hindi laging ipinakikita ng iisang gantimpala kung gaano kalaki ang naging ambag ng isang naunang pagkilos sa huling resulta.

Sa RL, karaniwan tayong nagsasagawa ng maraming eksperimento. Sa bawat eksperimento, kailangan nating balansehin ang pagsunod sa pinakamainam na estratehiyang natutuhan na natin sa ngayon (**pagsasamantala**) at pagtuklas sa mga bagong posibleng estado (**pagtuklas**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) ay isang pinananatiling gumaganang kahalili ng OpenAI Gym. Nagbibigay ito ng iisang karaniwang interface para sa mga kapaligirang gaya ng CartPole at Mountain Car; nangangailangan ng mga karagdagang package ang ilang kapaligiran. Tingnan ang [gabay sa batayang paggamit](https://gymnasium.farama.org/introduction/basic_usage/) para sa pag-setup.

> Gymnasium ang ginagamit ng mga CartPole notebook sa ibaba. TensorFlow ang ginagamit ng isa at PyTorch naman ng dalawa. Nangangailangan ng `classic-control` karagdagang (`pip install "gymnasium[classic-control]"`) at display ang opsyonal na visualization. Nagkakaiba-iba ang mga resulta ng pagsasanay sa bawat pagtakbo, at maaaring kailanganin ng agent ang mas mahabang pagsasanay bago nito mapanatiling balanse ang poste.

## Pagpapanatiling Balanse sa CartPole

Malamang na nakita na ninyong lahat ang mga makabagong aparatong nagpapanatili ng balanse gaya ng *Segway* o *Gyroscooters*. Awtomatiko silang nagpapanatili ng balanse sa pamamagitan ng pagsasaayos ng kanilang mga gulong bilang tugon sa signal mula sa accelerometer o gyroscope. Sa bahaging ito, matututuhan natin kung paano lutasin ang katulad na problema—ang pagpapanatiling balanse ng isang poste. Katulad ito ng sitwasyong kailangang panatilihing balanse ng isang sirko-performer ang poste sa kanyang kamay—ngunit sa problemang ito, sa 1D lamang gumagalaw ang poste.

Ang pinasimpleng bersiyon ng pagpapanatili ng balanse ay kilala bilang problemang **CartPole** . Sa mundo ng cartpole, mayroon tayong pahalang na slider na maaaring gumalaw pakaliwa o pakanan, at ang layunin ay panatilihing balanse ang patayong poste sa ibabaw ng slider habang gumagalaw ito.

<img alt="a cartpole" src="../../../../../translated_images/tl/cartpole.f52a67f27e058170.webp" width="200"/>

Para likhain at gamitin ang kapaligirang ito, kailangan natin ng ilang linya ng Python code:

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

Eksaktong magkapareho ang paraan ng pag-access sa bawat kapaligiran:
* `env.reset()` nagsisimula ng episode. Ibinabalik nito ang unang obserbasyon at isang `info` diksyunaryo na may karagdagang impormasyon.
* `env.step(action)` nagsasagawa ng isang pagkilos at nagbabalik ng limang halaga: ang susunod na obserbasyon, ang gantimpala, `terminated`, `truncated` at `info`.
  * `terminated` ang `True` kapag umabot sa panghuling estado ang gawain. Sa CartPole, nangyayari ito kapag masyadong tumagilid ang poste o masyadong lumayo ang kariton sa gitna.
  * `truncated` ang `True` kapag pinatigil ng panlabas na limitasyon, gaya ng pinakamataas na bilang ng hakbang, ang episode.
  * Anuman sa dalawa ay nagtatapos sa episode, kaya paulit-ulit tayong gagawa hanggang `terminated or truncated`.

Bakit may dalawang flag? Pagkatapos ng takdang limitasyon sa oras, maaaring nagpatuloy sana sa pagbabalanse ang poste, kaya maaaring gamitin ng learning algorithm ang sarili nitong pagtatantiya sa gantimpalang darating pa. Ang pagkatuto mula sa sarili mong pagtatantiya sa gantimpala sa hinaharap, sa halip na hintayin ang mga tunay na gantimpala, ay tinatawag na **bootstrapping**. Pagkahulog, wala nang maaaring kitain, kaya wala nang kailangang tantiyahin. Makikita mo ulit ang ideyang ito sa mga actor-critic notebook.

Tumatakbo ang halimbawang ito nang walang display at gumagamit ng random na policy, kaya hindi ito nagsasanay ng agent. Para magbukas ng biswal na window, gumawa ng hiwalay na kapaligiran gamit ang `render_mode="human"`; nangangailangan ang pag-render ng katugmang display at mga dependency ng classic-control.

> Maraming mas lumang tutorial ang isinulat para sa mga naunang bersiyon ng `gym` package, kung saan `step()` ay nagbabalik ng apat na halaga. Kung makita mo ang `ValueError: too many values to unpack (expected 4)`, inaasahan ng code na apat na halaga ang ibabalik; lima ang ibinabalik ng Gymnasium, gaya ng ipinakita sa itaas.

Sa halimbawa sa itaas, nagsasagawa tayo ng random na pagkilos sa bawat hakbang, kaya napakaikli ng takbo ng eksperimento:

![cartpole na hindi nagpapanatili ng balanse](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Layunin ng isang RL algorithm na magsanay ng isang modelo—ang tinatawag na **policy** &pi; —na magbabalik ng pagkilos bilang tugon sa isang partikular na estado. Maaari rin nating ituring na probabilistiko ang policy; halimbawa, para sa anumang estado *s* at pagkilos *a* ibabalik nito ang probabilidad &pi;(*a*|*s*) na dapat nating gawin ang *a* sa estadong *s*.

## Algorithm ng Policy Gradients

Ang pinakatuwirang paraan ng pagmomodelo ng policy ay ang gumawa ng neural network na kukuha ng mga estado bilang input at magbabalik ng katumbas na mga pagkilos (o mas eksakto, ng mga probabilidad para sa lahat ng pagkilos). Sa isang banda, magiging katulad ito ng karaniwang classification task, na may mahalagang pagkakaiba—hindi natin alam nang maaga kung aling mga pagkilos ang dapat nating gawin sa bawat hakbang.

Layunin dito na tantiyahin ang mga probabilidad na iyon. Para sa bawat hakbang, kinakalkula natin ang **may diskuwentong balik**: ang gantimpala sa hakbang na iyon dagdag ang mga gantimpala sa hinaharap, na tinitimbang gamit ang magkakasunod na potensiya ng &gamma; (halimbawa, 0.99). Kaya mas mababa ang bigat ng mga gantimpalang matatanggap sa mas malayong hinaharap mula sa pananaw ng hakbang na iyon. Pinapataas ng pag-update ng policy ang posibilidad ng mga pagkilos na kaugnay ng mas matataas na balik.

> Matuto pa tungkol sa algorithm ng Policy Gradient at tingnan ito sa aktuwal sa [halimbawang notebook](CartPole-RL-TF.ipynb).

## Algorithm ng Actor-Critic

Ang pinahusay na bersiyon ng paraan ng Policy Gradients ay tinatawag na **Actor-Critic**. Ang pangunahing ideya nito ay sanayin ang neural network upang magbalik ng dalawang bagay:

* Ang policy, na tumutukoy kung aling pagkilos ang gagawin. Ang bahaging ito ay tinatawag na **actor**
* Ang pagtatantiya sa kabuuang gantimpalang maaasahan nating makuha sa estadong ito—tinatawag na ang bahaging ito na **critic**.

Di-gaya ng magkatunggaling gampanin sa isang [GAN](../../4-ComputerVision/10-GANs/README.md), nagtutulungan ang actor at critic: tinatantiya ng critic ang inaasahang balik at tumutulong itong sanayin ang actor. Maaari silang magbahagi ng ilang layer ng network.

Dahil alam natin kapwa ang aktuwal na pinagsama-samang gantimpala at ang mga resultang ibinalik ng critic habang isinasagawa ang eksperimento, medyo madaling bumuo ng loss function na magpapaliit sa pagkakaiba ng mga ito. Magbibigay iyon sa atin ng **critic loss**. Maaari nating kalkulahin ang **actor loss** gamit ang paraang ginagamit din sa algorithm ng policy gradient.

Pagkatapos patakbuhin ang isa sa mga algorithm na ito, maaasahan nating kikilos nang ganito ang ating CartPole:

![cartpole na nagpapanatili ng balanse](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL na Nakabatay sa Halaga: Deep Q-Networks (DQN)

Direktang natututuhan ng mga paraang policy-gradient, kabilang ang actor-critic, ang **policy** samantalang natututuhan naman ng isa pang pamilya ng mga RL algorithm kung gaano **kahalaga** ang bawat pagkilos, at mula sa mga halagang iyon ay hinahango ang policy.

Ang pangunahing konsepto rito ay ang **Q-function** (Ang Q ay nangangahulugang *kalidad*). *Q*(*s*, *a*) ang kabuuang diskuwentong gantimpalang inaasahan nating makuha kung gagawin natin ang pagkilos na *a* sa estadong *s*, at pagkatapos ay magpapatuloy sa paglalaro sa abot ng ating makakaya. Kung alam natin ang *Q*, magiging payak ang policy—sa bawat estado, pipiliin lang natin ang pagkilos na may pinakamataas na halaga:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Sa seksiyong Actor-Critic, ang *critic* ang nagtantiya sa halaga ng isang **estado** *V*(*s*). Katulad nito ang Q-function, ngunit tinatantiya nito ang halaga ng isang **pares na estado-pagkilos**, na siyang nagbibigay-daan sa ating pumili sa pagitan ng mga pagkilos nang walang hiwalay na actor.

### Ang equation ni Bellman

May kapaki-pakinabang na rekursibong katangian ang Q-function. Ang halaga ng pagsasagawa ng pagkilos na *a* sa estadong *s* ay ang gantimpalang *r* makukuha natin kaagad, dagdag ang diskuwentong halaga ng pinakamainam na pagkilos sa susunod na estado *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Dito, ang &gamma; ay ang kaparehong discount factor na ginamit natin para sa policy gradients. Iniimbak ng klasikong **Q-learning** ang *Q* sa isang talahanayan (isang hanay para sa bawat estado, isang kolum para sa bawat pagkilos) at paulit-ulit na bahagyang inaayos ang bawat entry upang umayon ito sa kanang panig ng equation na ito. Kinokontrol ng learning rate ang &alpha; laki ng bawat pag-update:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Gumagana lamang ang talahanayan kapag kakaunti ang mga estado. Sa CartPole, binubuo ang estado ng 4 na tuloy-tuloy na numero, kaya walang hanggan ang dami ng mga estado. Ang ideya ng **Deep Q-Network (DQN)** ay palitan ang talahanayan ng neural network na kukuha ng estado at magbabalik ng isang Q-value para sa bawat pagkilos (para sa CartPole, dalawang numero: “itulak pakaliwa” at “itulak pakanan”). Sinasanay natin ito gaya ng regression model, kung saan nagmumula sa equation ni Bellman ang target:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Gumagamit ang notebook ng **Huber loss** (`smooth_l1_loss` na may default na threshold na 1): kuwadratiko ito para sa maliliit na error at linear para sa malalaking error, kaya mas kaunti ang impluwensiya ng paminsan-minsang malalaking error kaysa sa squared error. Tanging `terminated` ang pumuputol sa gantimpala sa hinaharap. Tinatapos ng pagpigil dahil sa takdang oras ang loop ng episode, ngunit maaari pa ring magsagawa ng bootstrapping mula sa huling obserbasyon.

### Mga teknik para gumana ang DQN

Hindi matatag ang pagsasanay ng network gamit ang sarili nitong mga prediksiyon, dahil patuloy na nagbabago ang target habang natututo tayo at lubhang magkakaugnay ang magkakasunod na hakbang sa loob ng isang episode (di-gaya ng mga halimbawang binago ang pagkakasunod-sunod sa karaniwang dataset). Gumagamit ang algorithm ng DQN, na sumikat dahil sa [mga resulta ng DeepMind sa mga larong Atari](https://www.nature.com/articles/nature14236), ng tatlong sangkap upang harapin ito:

* **Replay buffer**. Iniimbak natin ang bawat transition (*s*, *a*, *r*, *s'*, *terminated*) sa isang malaking memory at nagsasanay gamit ang maliliit na random na batch mula rito. Binabawasan nito ang pagkakaugnay ng mga halimbawa sa isang batch at nagbibigay-daan sa muling paggamit ng bawat karanasan nang maraming beses.
* **Target network**. Nagtatago tayo ng pangalawang kopya ng network na ginagamit lamang sa pagkalkula ng mga target at dahan-dahan itong ina-update (kinokopya ang mga weight paminsan-minsan, o bahagyang pinaghahalo ang mga ito sa bawat hakbang). Nananatiling hindi nagbabago ang target sa loob ng ilang sandali, kaya mas nagiging matatag ang regression problem.
* **&epsilon;epsilon-greedy na pagtuklas**. Sa probabilidad na &epsilon; nagsasagawa tayo ng random na pagkilos; kung hindi, pipiliin natin ang pagkilos na may pinakamataas na Q-value. Nagsisimula tayo sa &epsilon; halos 1 (karamihan ay **pagtuklas**) at unti-unti itong binabawasan tungo sa (parami nang paraming **pagsasamantala**), na siyang balanse ring tinalakay natin sa simula ng leksiyong ito.

### Mga paraang nakabatay sa halaga kumpara sa nakabatay sa policy

| | **Nakabatay sa halaga** (Q-learning, DQN) | **Nakabatay sa policy** (Policy Gradients, Actor-Critic) |
|---|---|---|
| Ang natututuhan ng network | Q-value ng bawat pagkilos | Probabilidad ng bawat pagkilos (at, para sa actor-critic, ang halaga ng estado) |
| Kung paano tayo pumipili ng pagkilos | Pinakamataas na Q-value (di-tuwiran ang *policy*) | Pumili mula sa policy network (tuwiran ang *policy*) |
| Espasyo ng mga pagkilos | Mga diskretong pagkilos lamang (kailangan nating kunin ang pinakamataas na halaga sa mga pagkilos) | Diskreto o tuloy-tuloy |
| Pagtuklas | &epsilon;epsilon-greedy, idinaragdag nang mano-mano | Nagmumula sa pagiging random ng policy mismo |
| Muling paggamit ng datos | Mataas—nananatiling kapaki-pakinabang ang mga lumang karanasan (replay buffer) | Mababa—karaniwang ginagamit ang bawat karanasan sa isang pag-update lamang |
| Karaniwang kahinaan | Maaaring hindi matatag at sensitibo sa mga hyperparameter | Mataas ang variance, at maraming episode ang kailangan |

**Alin ang dapat mong piliin??** Opsiyon ang DQN kapag kakaunti ang mga diskretong pagkilos, gaya ng pagtulak sa kariton ng CartPole pakaliwa o pakanan. Para sa mga tuloy-tuloy na pagkilos, gaya ng torque ng kasukasuan ng robot, isaalang-alang ang paraang policy-gradient o actor-critic na idinisenyo para sa tuloy-tuloy na mga pagkilos. Inilalarawan ng talahanayan ang mga panimulang implementasyong ito, hindi ang bawat baryante ng bawat paraan.

## ✍️ Mga pagsasanay: Policy Gradients, Actor-Critic at DQN

Ipagpatuloy ang pag-aaral gamit ang mga sumusunod na notebook:

* [RL sa TensorFlow](CartPole-RL-TF.ipynb)
* [RL sa PyTorch](CartPole-RL-PyTorch.ipynb)
* [Deep Q-Network (DQN) sa PyTorch](CartPole-DQN-PyTorch.ipynb)

### Talaan ng pagpapatakbo ng DQN

**GANAP NA NAIPATUPAD, Disyembre 12, 2026:** Matagumpay na napagana ang lahat ng 11 code cell sa isang bagong Linux Docker container na walang access sa network, gamit ang Python 3.12.16, PyTorch 2.15.0+cu132 (CPU lamang), Gymnasium 1.4.0, NumPy 1.26.4 at Matplotlib 3.9.4. Limitado sa dalawang CPU ang container; isang CPU thread ang ginamit ng PyTorch. Pinatakbo ng training seed 0 ang lahat ng 400 episode at 46,301 hakbang sa kapaligiran. Tumagal nang 83.2 segundo ang pagsasanay; 89.688 segundo naman ang buong notebook.

Ang pinakamagandang average ng pagsasanay sa 20 episode ng napiling checkpoint ay 282.4. Sa 10 magkakahiwalay na episode ng pagsusuri (mga seed 10000-10009), nakakuha ang greedy policy ng mean reward na 277.6, standard deviation na 60.3, at saklaw na 188-420. Ang random baseline na 50 episode (mga seed 10000-10049) ay nakakuha ng mean na 20.2, standard deviation na 8.0, at saklaw na 9-50. Kasama sa notebook ang aktuwal na output at plot ng pagsasanay. Mas mahusay ang takbong ito kaysa sa mga random na aksyon, pero hindi nito **na** nalutas ang CartPole sa limitasyon nitong 500 hakbang.

**HINDI PINATAKBO:** Ang pagpapatakbo gamit ang GPU, interactive na pag-render, iba pang operating system, at mga opsyonal na eksperimento para sa hamon. Inilalarawan ng mga resultang ito ang isang seed ng pagsasanay, hindi ang pagiging maaasahan sa iba't ibang seed o garantiya para sa ibang computer.

## Iba pang Gawain sa RL

Mabilis na lumalago ang pananaliksik sa Reinforcement Learning sa kasalukuyan. Narito ang ilan sa mga kawili-wiling halimbawa ng reinforcement learning:

* Pagtuturo sa computer na maglaro ng **mga larong Atari**. Maaaring gumamit ang isang agent ng mga larawan ng screen bilang mga obserbasyon, at gumamit ng CNN para kumuha ng mga feature; ang environment ang nagbibigay ng reward. Nangangailangan ng hiwalay na `ale-py` package; tingnan ang [gabay sa pag-install ng Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Pagtuturo sa computer na maglaro ng mga board game, gaya ng Chess at Go. Noong 2017, **AlphaZero** ay natuto ng chess, shogi at Go mula sa simula sa pamamagitan ng pakikipaglaro sa sarili nito at paghusay sa bawat hakbang.
* Sa industriya, ginagamit ang RL upang lumikha ng mga control system mula sa simulation. Ginawa ang Project Bonsai ng Microsoft para rito, pero hindi na ito magagamit (inalis na ang pahina ng produkto nito).

## Konklusyon

Ipinakilala natin ang tatlong paraan ng pagsasanay sa mga agent gamit ang mga reward: policy gradient, actor-critic learning, at Deep Q-Network. Nakadepende ang mga resulta sa environment, algorithm, at mga random na pagpili, kaya hindi laging nagtatagumpay ang isang takbo ng pagsasanay. Normal ito sa reinforcement learning, at bahagi ng gawain ang muling pagsubok gamit ang mas maraming pagsasanay o iba pang setting.

Para patas na masuri ang isang agent:

* Itala ang mga bersyon ng library, hyperparameter, environment, at random seed na ginamit mo.
* Subukan ang sinanay na policy sa magkakahiwalay na episode, gamit ang mga seed na hindi mo ginamit sa pagsasanay.
* Ihambing ito sa isang agent na random na pumipili ng mga aksyon.
* Iulat ang average at pagkalat ng mga return sa maraming episode at ilang takbo ng pagsasanay, hindi lang ang pinakamataas mong score.

Pinadadali ng mga seed ang pag-uulit sa isang takbo, pero maaari pa ring magkaiba ang mga resulta sa ibang hardware o software.

Simula pa lamang ito ng paglalakbay mo sa RL. Sa Hamon at Takdang-Aralin sa ibaba, makapagsasanay ka, at pinakamainam na paraan ang isang hiwalay na kurso para mas malalim na matutuhan ito.

## 🚀 Hamon

Suriin ang mga application na nakalista sa seksyong 'Iba pang Gawain sa RL' at subukang ipatupad ang isa!

## [Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Pagbabalik-aral at Sariling Pag-aaral

Matuto pa tungkol sa klasikal na reinforcement learning sa aming [Kurikulum sa Machine Learning para sa mga Baguhan](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Panoorin [ang napakagandang video na ito](https://www.youtube.com/watch?v=qv6UVOQ0F44) tungkol sa kung paano matututong maglaro ng Super Mario ang isang computer.

## Takdang-Aralin: [Sanayin ang Mountain Car](lab/README.md)

Layunin mong magsanay ng isang agent sa ibang environment ng Gymnasium sa takdang-araling ito: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->