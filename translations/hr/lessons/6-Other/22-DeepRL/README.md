# Duboko učenje potkrepljenjem

Učenje potkrepljenjem (RL) smatra se jednom od temeljnih paradigmi strojnog učenja, uz nadzirano i nenadzirano učenje. Dok se u nadziranom učenju oslanjamo na skup podataka s poznatim ishodima, RL se temelji na **učenju kroz praksu**. Primjerice, kada prvi put vidimo računalnu igru, počinjemo igrati čak i ako ne poznajemo pravila, a uskoro možemo poboljšati svoje vještine samim igranjem i prilagođavanjem svojeg ponašanja.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Za provedbu RL-a potrebno nam je:

* Okruženje **okruženje** ili **simulator** koji određuje pravila igre. Eksperimente trebamo moći izvoditi u simulatoru i promatrati rezultate.
* Neka **Funkcija nagrade**, koja pokazuje koliko je naš eksperiment bio uspješan. Ako učimo igrati računalnu igru, nagrada bi bila naš konačni rezultat.

Agent koristi nagrade za prilagodbu svojeg ponašanja tijekom mnogih epizoda, iako se pojedinačne epizode ne moraju poboljšati. Neka okruženja daju povratne informacije nakon svake radnje, dok druga daju rijetke ili odgođene nagrade. Pojedinačna nagrada ne otkriva uvijek koliki je doprinos ranije radnje konačnom ishodu.

Tijekom RL-a obično izvodimo mnogo eksperimenata. U svakom eksperimentu moramo pronaći ravnotežu između primjene optimalne strategije koju smo dosad naučili (**iskorištavanja**) i istraživanja novih mogućih stanja (**istraživanja**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) održavani je nasljednik OpenAI Gyma. Omogućuje zajedničko sučelje za okruženja kao što su CartPole i Mountain Car; za neka su okruženja potrebni dodatni paketi. Pogledajte [vodič za osnovnu upotrebu](https://gymnasium.farama.org/introduction/basic_usage/) za postavljanje.

> Bilježnice za CartPole u nastavku koriste Gymnasium. Jedna koristi TensorFlow, a dvije PyTorch. Za neobaveznu vizualizaciju potrebni su `classic-control` dodatni paketi (`pip install "gymnasium[classic-control]"`) i zaslon. Rezultati treniranja razlikuju se od pokretanja do pokretanja, a agentu će možda trebati dodatno treniranje prije nego što uspije održavati štap u ravnoteži.

## Održavanje ravnoteže CartPolea

Vjerojatno ste svi vidjeli moderne naprave za održavanje ravnoteže, kao što su *Segway* ili *žiroskuteri*. One mogu automatski održavati ravnotežu prilagođavanjem kotača na temelju signala akcelerometra ili žiroskopa. U ovom ćemo odjeljku naučiti riješiti sličan problem — održavanje štapa u ravnoteži. Sličan je situaciji u kojoj cirkuski izvođač mora održavati štap na ruci, ali se u ovom slučaju ravnoteža štapa održava samo u jednoj dimenziji.

Pojednostavljena inačica održavanja ravnoteže poznata je kao problem **CartPole** U svijetu CartPolea imamo vodoravna kolica koja se mogu pomicati ulijevo ili udesno, a cilj je održavati okomiti štap na kolicima dok se ona kreću.

<img alt="a cartpole" src="../../../../../translated_images/hr/cartpole.f52a67f27e058170.webp" width="200"/>

Za stvaranje i upotrebu ovog okruženja potrebno nam je nekoliko redaka Python koda:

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

Svakoj se okolini pristupa na potpuno isti način:
* `env.reset()` započinje epizodu. Vraća prvo opažanje i `info` rječnik s dodatnim informacijama.
* `env.step(action)` izvodi radnju i vraća pet vrijednosti: sljedeće opažanje, nagradu, `terminated`, `truncated` te `info`.
  * `terminated` jest `True` kada zadatak dosegne završno stanje. U CartPoleu to se događa kada se štap previše nagne ili se kolica previše udalje od središta.
  * `truncated` jest `True` kada vanjsko ograničenje, primjerice najveći broj koraka, zaustavi epizodu.
  * Oboje završava epizodu, pa ponavljamo petlju sve dok `terminated or truncated`.

Zašto postoje dvije zastavice? Nakon isteka vremenskog ograničenja štap je možda mogao nastaviti održavati ravnotežu, pa algoritam učenja može upotrijebiti vlastitu procjenu preostale nagrade. Učenje na temelju vlastite procjene buduće nagrade, umjesto čekanja na stvarne nagrade, naziva se **bootstrapiranje**. Nakon pada više se ne može osvojiti ništa, pa nema ni potrebe za procjenom. S tom ćete se idejom ponovno susresti u bilježnicama o metodama actor-critic.

Ovaj se primjer izvodi bez zaslona i koristi nasumičnu politiku, pa ne trenira agenta. Za vizualni prozor stvorite zasebno okruženje pomoću `render_mode="human"`; prikazivanje zahtijeva kompatibilan zaslon i ovisnosti za classic-control.

> Mnogi stariji vodiči napisani su za ranije inačice paketa `gym` , u kojima `step()` vraća četiri vrijednosti. Ako vidite `ValueError: too many values to unpack (expected 4)`, kod očekuje četiri vrijednosti; Gymnasium vraća pet, kao što je prikazano iznad.

U gornjem primjeru u svakom koraku izvodimo nasumičnu radnju, zbog čega je trajanje eksperimenta vrlo kratko:

![kolica CartPole koja ne održavaju ravnotežu](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Cilj je algoritma RL-a istrenirati model — takozvanu **politiku** &pi; — koja će vratiti radnju kao odgovor na zadano stanje. Politiku možemo smatrati i vjerojatnosnom; primjerice, za bilo koje stanje *s* i radnju *a* ona će vratiti vjerojatnost &pi;(*a*|*s*) da trebamo izvesti *a* u stanju *s*.

## Algoritam gradijenata politike

Najočitiji način modeliranja politike jest stvaranje neuronske mreže koja prima stanja kao ulaz i vraća odgovarajuće radnje (odnosno vjerojatnosti svih radnji). U određenom je smislu to slično uobičajenom klasifikacijskom zadatku, uz veliku razliku: unaprijed ne znamo koje bismo radnje trebali izvoditi u svakom koraku.

Ideja je procijeniti te vjerojatnosti. Za svaki korak izračunavamo **diskontirani povrat**: nagradu u tom koraku plus buduće nagrade, ponderirane uzastopnim potencijama faktora &gamma; (primjerice, 0,99). Stoga nagrade u daljoj budućnosti imaju manju težinu iz perspektive tog koraka. Ažuriranje politike povećava vjerojatnost radnji povezanih s većim povratima.

> Saznajte više o algoritmu gradijenta politike i pogledajte ga na djelu u [primjeru bilježnice](CartPole-RL-TF.ipynb).

## Algoritam Actor-Critic

Poboljšana inačica pristupa gradijentima politike naziva se **Actor-Critic**. Glavna je ideja da se neuronska mreža trenira tako da vraća dvije stvari:

* Politiku koja određuje koju radnju treba izvesti. Taj se dio naziva **actor**
* Procjenu ukupne nagrade koju možemo očekivati u ovom stanju — taj se dio naziva **critic**.

Za razliku od suprotstavljenih uloga u [GAN-u](../../4-ComputerVision/10-GANs/README.md), actor i critic surađuju: critic procjenjuje očekivani povrat i pomaže trenirati actora. Mogu dijeliti neke slojeve mreže.

Budući da znamo i stvarne kumulativne nagrade i rezultate koje critic vraća tijekom eksperimenta, relativno je jednostavno sastaviti funkciju gubitka koja minimizira razliku među njima. Tako dobivamo **gubitak critica**. Možemo izračunati **gubitak actora** primjenom istog pristupa kao u algoritmu gradijenta politike.

Nakon pokretanja jednog od tih algoritama možemo očekivati da će se naš CartPole ponašati ovako:

![kolica CartPole koja održavaju ravnotežu](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL temeljen na vrijednosti: duboke Q-mreže (DQN)

Metode gradijenta politike, uključujući actor-critic, izravno uče **politiku** . Druga skupina algoritama RL-a uči koliko je svaka radnja **vrijedna** , a zatim iz tih vrijednosti izvodi politiku.

Središnji je objekt **Q-funkcija** (Q označava *kvalitetu*). *Q*(*s*, *a*) je ukupna diskontirana nagrada koju očekujemo prikupiti ako izvedemo radnju *a* u stanju *s*, i zatim nastavimo igrati najbolje što možemo. Kad bismo znali *Q*, politiku bi bilo jednostavno odrediti — u svakom stanju jednostavno bismo odabrali radnju s najvećom vrijednošću:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ U odjeljku Actor-Critic *critic* je procijenio vrijednost **stanja** *V*(*s*). Q-funkcija je slična, ali procjenjuje vrijednost **para stanje-radnja**, , što nam omogućuje odabir između radnji bez zasebnog actora.

### Bellmanova jednadžba

Q-funkcija ima lijepo rekurzivno svojstvo. Vrijednost izvođenja radnje *a* u stanju *s* jest nagrada *r* koju odmah dobivamo, uvećana za diskontiranu vrijednost najbolje radnje u sljedećem stanju *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Ovdje je &gamma; isti faktor diskontiranja koji smo koristili za gradijente politike. Klasično **Q-učenje** pohranjuje *Q* u tablicu (jedan redak po stanju, jedan stupac po radnji) i opetovano pomiče svaki unos prema desnoj strani ove jednadžbe. Brzina učenja &alpha; određuje veličinu svakog ažuriranja:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Tablica funkcionira samo kada postoji malo stanja. U CartPoleu stanje se sastoji od 4 kontinuirana broja, pa postoji beskonačno mnogo stanja. Ideja **duboke Q-mreže (DQN-a)** jest zamijeniti tablicu neuronskom mrežom koja prima stanje i vraća po jednu Q-vrijednost za svaku radnju (za CartPole: dva broja, „gurni ulijevo” i „gurni udesno”). Treniramo je kao regresijski model, pri čemu ciljna vrijednost proizlazi iz Bellmanove jednadžbe:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Bilježnica koristi **Huberov gubitak** (`smooth_l1_loss` s njegovim zadanim pragom od 1): kvadratni je za male pogreške, a linearni za velike, pa povremene velike pogreške imaju manji utjecaj nego kod kvadratnog gubitka. Samo `terminated` prekida buduću nagradu. Prekid zbog vremenskog ograničenja završava petlju epizode, ali i dalje omogućuje bootstrapiranje na temelju konačnog opažanja.

### Trikovi koji omogućuju rad DQN-a

Treniranje mreže na vlastitim predviđanjima nestabilno je jer se ciljna vrijednost stalno mijenja dok učimo, a i zato što su uzastopni koraci jedne epizode vrlo povezani (za razliku od izmiješanih primjera u uobičajenom skupu podataka). Algoritam DQN, proslavljen [rezultatima DeepMinda u igrama za Atari](https://www.nature.com/articles/nature14236), koristi tri sastojka za rješavanje tog problema:

* **Međuspremnik za ponavljanje**. Pohranjujemo svaki prijelaz (*s*, *a*, *r*, *s'*, *terminated*) u velikoj memoriji i treniramo na malim nasumičnim skupinama iz nje. Time se smanjuje povezanost među primjerima u skupini i omogućuje višekratna upotreba svakog iskustva.
* **Ciljna mreža**. Čuvamo drugu kopiju mreže koja se koristi samo za izračun ciljeva i polako je ažuriramo (povremenim kopiranjem težina ili njihovim postupnim stapanjem u svakom koraku). Ciljna mreža neko vrijeme ostaje nepromijenjena, što regresijski problem čini mnogo stabilnijim.
* **&epsilon;-pohlepno istraživanje**. S vjerojatnošću &epsilon; izvodimo nasumičnu radnju, a inače odabiremo radnju s najvećom Q-vrijednošću. Počinjemo s vrijednošću &epsilon; bliskom 1 (pretežno **istraživanje**) i postupno je smanjujemo (sve više **iskorištavanja**), što je upravo ravnoteža o kojoj smo govorili na početku ove lekcije.

### Metode temeljene na vrijednosti i metode temeljene na politici

| | **Temeljene na vrijednosti** (Q-učenje, DQN) | **Temeljene na politici** (Gradijenti politike, Actor-Critic) |
|---|---|---|
| Što mreža uči | Q-vrijednost svake radnje | Vjerojatnost svake radnje (a kod actor-critic metoda i vrijednost stanja) |
| Kako biramo radnju | Najveća Q-vrijednost (politika je *implicitna*) | Uzorak iz mreže politike (politika je *eksplicitna*) |
| Prostor radnji | Samo diskretne radnje (moramo izračunati maksimum po radnjama) | Diskretne ili kontinuirane |
| Istraživanje | &epsilon;-pohlepno, dodano ručno | Proizlazi iz nasumičnosti same politike |
| Ponovna upotreba podataka | Visoka — stara iskustva ostaju korisna (međuspremnik za ponavljanje) | Niska — obično se svako iskustvo koristi za jedno ažuriranje |
| Tipična slabost | Može biti nestabilna i osjetljiva na hiperparametre | Velika varijanca; potrebno je mnogo epizoda |

**Koju biste metodu trebali odabrati?** DQN je opcija kada postoji malen skup diskretnih radnji, poput guranja kolica CartPole ulijevo ili udesno. Za kontinuirane radnje, kao što je zakretni moment robotskog zgloba, razmotrite metodu gradijenta politike ili actor-critic metodu namijenjenu kontinuiranim radnjama. Tablica opisuje ove uvodne implementacije, a ne sve inačice pojedinih metoda.

## ✍️ Vježbe: gradijenti politike, Actor-Critic i DQN

Nastavite učiti u sljedećim bilježnicama:

* [RL u TensorFlowu](CartPole-RL-TF.ipynb)
* [RL u PyTorchu](CartPole-RL-PyTorch.ipynb)
* [Duboka Q-mreža (DQN) u PyTorchu](CartPole-DQN-PyTorch.ipynb)

### Zapis o izvođenju DQN-a

**IZVRŠENO U CIJELOSTI, 12. prosinca 2026.:** Svih 11 ćelija koda izvršeno je u novom Linux Docker spremniku bez mrežnog pristupa, uz Python 3.12.16, PyTorch 2.15.0+cu132 (samo CPU), Gymnasium 1.4.0, NumPy 1.26.4 i Matplotlib 3.9.4. Spremnik je imao ograničenje od dvije CPU jezgre; PyTorch je koristio jednu CPU dretvu. Treniranje sa sjemenom 0 obuhvatilo je svih 400 epizoda i 46 301 korak okruženja. Treniranje je trajalo 83,2 sekunde; cijela bilježnica 89,688 sekundi.

Najbolji prosjek treniranja kroz 20 epizoda za odabranu kontrolnu točku iznosio je 282,4. U 10 zasebnih evaluacijskih epizoda (s početnim sjemenima 10000–10009), pohlepna politika ostvarila je prosječnu nagradu od 277,6, standardnu devijaciju od 60,3 i raspon od 188 do 420. Osnovna politika s nasumičnim postupcima kroz 50 epizoda (s početnim sjemenima 10000–10049) ostvarila je prosjek od 20,2, standardnu devijaciju od 8,0 i raspon od 9 do 50. Bilježnica sadrži stvarne rezultate i graf treniranja. Ova je izvedba bila bolja od nasumičnih postupaka, ali **nije** riješila CartPole uz ograničenje od 500 koraka.

**NIJE POKRENUTO:** Izvršavanje na GPU-u, interaktivno prikazivanje, drugi operacijski sustavi i neobavezni eksperimenti s izazovima. Ovi rezultati opisuju jedno sjeme za treniranje, a ne pouzdanost kroz više sjemena ni jamstvo za drugo računalo.

## Ostali zadaci u RL-u

Učenje potkrepljenjem danas je brzo rastuće istraživačko područje. Neki su zanimljivi primjeri učenja potkrepljenjem:

* Naučiti računalo igrati **Atari igre**. Agent može upotrebljavati slike zaslona kao opažanja, a CNN za izdvajanje značajki; okruženje daje nagradu. Atari okruženja zahtijevaju zaseban `ale-py` paket; pogledajte [vodič za instalaciju okruženja Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Naučiti računalo igrati društvene igre, kao što su šah i go. Godine 2017. **AlphaZero** naučio je igrati šah, šogi i go od nule, igrajući protiv samoga sebe i poboljšavajući se svakim korakom.
* U industriji se RL upotrebljava za izradu upravljačkih sustava na temelju simulacija. Microsoftov Project Bonsai razvijen je za to, ali više nije dostupan (njegova je stranica proizvoda uklonjena).

## Zaključak

Predstavili smo tri načina treniranja agenata na temelju nagrada: gradijente politike, učenje actor-critic i duboke Q-mreže. Rezultati ovise o okruženju, algoritmu i slučajnim odabirima, pa treniranje ne uspijeva uvijek. To je uobičajeno u učenju potkrepljenjem, a ponavljanje treniranja uz više koraka ili druge postavke dio je rada.

Za pravednu procjenu agenta:

* Zabilježite verzije biblioteka, hiperparametre, okruženje i nasumična sjemena koja ste upotrijebili.
* Testirajte istreniranu politiku u zasebnim epizodama, s početnim sjemenima koja niste upotrebljavali tijekom treniranja.
* Usporedite je s agentom koji bira nasumične postupke.
* Prijavite prosjek i raspršenost povrata kroz mnogo epizoda i nekoliko izvođenja treniranja, a ne samo najbolji rezultat.

Početna sjemena olakšavaju ponavljanje izvođenja, no rezultati se i dalje mogu razlikovati na drugom hardveru ili u drugom softveru.

Ovo je tek početak vašeg puta u RL-u. Izazov i Zadatak u nastavku omogućuju vam vježbu, a najbolji način za dublje učenje jest zaseban tečaj.

## 🚀 Izazov

Istražite primjene navedene u odjeljku „Ostali zadaci u RL-u” i pokušajte implementirati jednu od njih!

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Ponavljanje i samostalno učenje

Saznajte više o klasičnom učenju potkrepljenjem u našem [nastavnom programu Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Pogledajte [ovaj sjajan videozapis](https://www.youtube.com/watch?v=qv6UVOQ0F44) o tome kako računalo može naučiti igrati Super Mario.

## Zadatak: [Istrenirajte Mountain Car](lab/README.md)

Cilj ovog zadatka jest istrenirati agenta u drugom okruženju Gymnasium: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->