# Večagentski sistemi

Eden od možnih načinov doseganja inteligence je tako imenovani **emergentni** (oziroma **sinergijski**) pristop, ki temelji na dejstvu, da lahko skupno vedenje številnih razmeroma preprostih agentov povzroči kompleksnejše (ali inteligentnejše) vedenje sistema kot celote. Teoretično temelji na načelih [kolektivne inteligence](https://en.wikipedia.org/wiki/Collective_intelligence), [emergentizma](https://en.wikipedia.org/wiki/Emergentism) in [evolucijske kibernetike](https://en.wikipedia.org/wiki/Global_brain), ki trdijo, da sistemi na višji ravni pridobijo določeno dodano vrednost, kadar so ustrezno sestavljeni iz sistemov na nižji ravni (tako imenovano *načelo prehoda metasistema*).

## [Preverjanje znanja pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Smer **večagentskih sistemov** se je v UI pojavila v devetdesetih letih kot odziv na razvoj interneta in porazdeljenih sistemov. Eden od klasičnih učbenikov UI, [Umetna inteligenca: sodoben pristop](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), obravnava klasično UI z vidika večagentskih sistemov.

Osrednji pojem večagentskega pristopa je **agent** — entiteta, ki živi v nekem **okolju**, ter ga lahko zaznava in nanj vpliva. To je zelo široka opredelitev, zato obstaja veliko različnih vrst in razvrstitev agentov:

* Glede na sposobnost sklepanja:
   - **Reaktivni** agenti se običajno vedejo po preprostem vzorcu zahteva–odziv
   - **Deliberativni** agenti uporabljajo določeno obliko logičnega sklepanja in/ali/zmožnosti načrtovanja
* Glede na mesto izvajanja kode agenta:
   - **Statični** agenti delujejo na namenskem omrežnem vozlišču
   - **Mobilni** agenti lahko premikajo svojo kodo med omrežnimi vozlišči
* Glede na vedenje:
   - **Pasivni agenti** nimajo določenih ciljev. Lahko se odzivajo na zunanje dražljaje, vendar sami ne sprožijo nobenega dejanja. 
   - **Aktivni agenti** imajo cilje, za uresničitev katerih si prizadevajo
   - **Kognitivni agenti** vključujejo kompleksno načrtovanje in sklepanje

Večagentski sistemi se danes uporabljajo v številnih aplikacijah:

* V igrah številni neigralski liki uporabljajo določeno obliko UI in jih lahko obravnavamo kot inteligentne agente
* Pri ustvarjanju videoposnetkov se za upodabljanje kompleksnih 3D-prizorov z množicami običajno uporablja večagentska simulacija
* Pri modeliranju sistemov se večagentski pristop uporablja za simulacijo vedenja kompleksnega modela. Uporabili so ga na primer za uspešno napovedovanje širjenja bolezni COVID-19 po svetu. Podoben pristop je mogoče uporabiti za modeliranje mestnega prometa in opazovanje njegovega odziva na spremembe prometnih pravil.
* V kompleksnih sistemih za avtomatizacijo lahko vsaka naprava deluje kot neodvisen agent, zaradi česar je celoten sistem manj monoliten in robustnejši.

Večagentskim sistemom se ne bomo podrobneje posvečali, ampak si bomo ogledali en primer **večagentskega modeliranja**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) je okolje za večagentsko modeliranje, ki temelji na prilagojeni različici programskega jezika [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Ta jezik je bil razvit za poučevanje programiranja otrok in omogoča upravljanje agenta, imenovanega **želva**, , ki se lahko premika in za seboj pušča sled. Tako lahko ustvarjamo kompleksne geometrijske like, kar je zelo nazoren način za razumevanje vedenja agenta.

V okolju NetLogo lahko ustvarimo veliko želv z uporabo ukaza `create-turtles` . Nato lahko vsem želvam ukažemo, naj izvedejo določena dejanja (v spodnjem primeru se vsaka želva premakne za 10 korakov naprej):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Seveda ni zanimivo, če vse želve počnejo isto, zato lahko `ask` želvam določimo skupine, na primer tiste, ki so v bližini določene točke. Ustvarimo lahko tudi želve različnih *pasem* z uporabo ukaza `breed [cats cat]` . Tukaj `cat` je ime pasme. Navesti moramo tako edninsko kot množinsko obliko, saj različni ukazi zaradi jasnosti uporabljajo različne oblike.

> ✅ Učenja samega jezika NetLogo se ne bomo lotili – če vas zanima več, obiščite odličen vir [Interaktivni slovar NetLogo za začetnike](https://ccl.northwestern.edu/netlogo/bind/) .

Lahko [prenesete](https://ccl.northwestern.edu/netlogo/download.shtml) in namestite NetLogo ter ga preizkusite.

### Knjižnica modelov

Odlična lastnost okolja NetLogo je knjižnica delujočih modelov, ki jih lahko preizkusite. Izberite **Datoteka &rightarrow; Knjižnica modelov**, in na voljo vam bodo številne kategorije modelov.

<img alt="NetLogo Models Library" src="../../../../../translated_images/sl/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Posnetek zaslona knjižnice modelov, avtor Dmitry Soshnikov

Odprete lahko enega od modelov, na primer **Biologija &rightarrow; Jatno letenje**.

### Glavna načela

Ko odprete model, se prikaže glavni zaslon okolja NetLogo. Tukaj je vzorčni model, ki prikazuje populacijo volkov in ovac ob omejenih virih (travi).

![Glavni zaslon okolja NetLogo](../../../../../translated_images/sl/NetLogo-Main.32653711ec1a01b3.webp)

> Posnetek zaslona: Dmitry Soshnikov

Na tem zaslonu lahko vidite:

* razdelek **Vmesnik** , ki vsebuje:
  - Glavno polje, v katerem živijo vsi agenti
  - Različne kontrolnike: gumbe, drsnike itd.
  - Grafe za prikaz parametrov simulacije
* zavihek **Koda** , ki vsebuje urejevalnik za vnos programa NetLogo

V večini primerov ima vmesnik gumb **Nastavitev** , ki inicializira stanje simulacije, in gumb **Zaženi** , ki zažene izvajanje. Zanje skrbijo ustrezni obravnavalniki v kodi, ki so videti takole:

```netlogo
to go
...
end
```

Svet NetLogo sestavljajo naslednji objekti:

* **Agenti** (želve) , ki se lahko premikajo po polju in nekaj počnejo. Agentom dajete ukaze z uporabo sintakse `ask turtles [...]` , kodo v oklepajih pa izvedejo vsi agenti v *načinu želve*.
* **Polja** so kvadratna območja polja, na katerih živijo agenti. Lahko se sklicujete na vse agente na istem polju ali spreminjate barve polj in nekatere druge lastnosti. Uporabite lahko tudi ukaz `ask patches` za izvedbo dejanja.
* **Opazovalec** je edinstven agent, ki upravlja svet. Vsi obravnavalniki gumbov se izvajajo v *načinu opazovalca*.

> **Opomba:** V okolju NetLogo ukaz `ask` daje ukaze vsakemu agentu v skupini (na primer vsem želvam) posamično in v naključnem vrstnem redu, ne vsem hkrati. Vrstni red lahko vpliva na rezultate (glejte [programski priročnik za NetLogo](https://docs.netlogo.org/programming.html#ask)). Kljub temu je dovolj že nekaj kode za posamezne agente, da ustvarimo kompleksno vedenje celotne simulacije.

### Jatno letenje

Za primer večagentskega vedenja si oglejmo **[jatno letenje](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Jatno letenje je kompleksen vzorec, zelo podoben načinu letenja jat ptic. Ko jih opazujemo med letom, se nam lahko zdi, da sledijo nekemu skupnemu algoritmu ali da imajo določeno obliko *kolektivne inteligence*. Vendar to kompleksno vedenje nastane, ko vsak posamezni agent (v tem primeru *ptica*) opazuje le nekaj drugih agentov v svoji bližini in upošteva tri preprosta pravila:

* **Poravnava smeri** – usmeri se proti povprečni smeri sosednjih agentov
* **Kohezija** – poskuša se usmeriti proti povprečnemu položaju sosedov (*privlačnost na večji razdalji*)
* **Ločevanje** – kadar se preveč približa drugim pticam, se poskuša oddaljiti (*odboj na kratki razdalji*)

Zaženete lahko primer jatnega letenja in opazujete vedenje. Prilagodite lahko tudi parametre, kot sta *stopnja ločevanja*, ali *vidno polje*, , ki določa, kako daleč lahko vidi posamezna ptica. Če vidno polje zmanjšate na 0, vse ptice oslepijo in jatno letenje se ustavi. Če stopnjo ločevanja zmanjšate na 0, se vse ptice zberejo v ravno črto.

> ✅ Preklopite na zavihek **Koda** in preverite, kje so v kodi izvedena tri pravila jatnega letenja: (poravnava smeri, kohezija in ločevanje) . Opazite lahko, da se sklicujemo samo na agente, ki so v vidnem polju.

### Oglejte si še druge modele

Preizkusite lahko še nekaj zanimivih modelov:

* **Umetnost &rightarrow; Ognjemet** prikazuje, kako lahko ognjemet obravnavamo kot skupno vedenje posameznih tokov isker
* **Družboslovje &rightarrow; Osnove prometa** in **Družboslovje &rightarrow; Promet na mreži** prikazujeta model mestnega prometa v enodimenzionalni in dvodimenzionalni mreži, s semaforji ali brez njih. Vsak avtomobil v simulaciji upošteva naslednja pravila:
   - Če je prostor pred njim prazen, pospeši (do določene največje hitrosti)
   - Če pred seboj zagleda oviro, zavira (Prilagodite lahko, kako daleč lahko voznik vidi)
* **Družboslovje &rightarrow; Zabava** prikazuje, kako se ljudje med koktajl zabavo združujejo v skupine. Poiščete lahko kombinacijo parametrov, ki najhitreje poveča zadovoljstvo skupine.

Kot kažejo ti primeri, so večagentske simulacije lahko zelo uporabne za razumevanje vedenja kompleksnega sistema, sestavljenega iz posameznikov, ki upoštevajo enako ali podobno logiko. Uporabimo jih lahko tudi za upravljanje navideznih agentov, kot so [NPC-ji](https://en.wikipedia.org/wiki/NPC) v računalniških igrah ali agenti v 3D-animiranih svetovih.

## Deliberativni agenti

Zgoraj opisani agenti so zelo preprosti in se na spremembe v okolju odzivajo z uporabo nekakšnega algoritma. Zato so to **reaktivni agenti**. Včasih pa lahko agenti sklepajo in načrtujejo svoja dejanja; v tem primeru jih imenujemo **deliberativni agenti**.

Predstavljajmo si osebnega agenta, ki mora načrtovati potovanje. Lahko bi stopil v stik z drugimi agenti, ki jih sme uporabljati, na primer z agenti letalskih družb in hotelov, da bi poiskal razpoložljive lete in cene hotelov ter se poskusil dogovoriti za ugodno ceno. Preden karkoli rezervira ali plača, bi moral načrt pokazati svojemu lastniku in počakati na njegovo izrecno odobritev. Dostop in dejanja agenta bi morali biti omejeni na tisto, kar naloga zahteva.

Za to morajo agenti **komunicirati**. Za uspešno komunikacijo potrebujejo:

* nekaj **standardnih jezikov za izmenjavo znanja**, kot sta [format za izmenjavo znanja](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) in [jezik za poizvedovanje in upravljanje znanja](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Ti jeziki temeljijo na [teoriji govornih dejanj](https://en.wikipedia.org/wiki/Speech_act).
* Ti jeziki bi morali vključevati tudi nekatere **protokole za pogajanja**, , ki temeljijo na različnih **vrstah dražb**.
* skupno **ontologijo** , ki jo uporabljajo, da se ob poznavanju semantike sklicujejo na iste pojme
* način za **odkrivanje** zmožnosti različnih agentov, prav tako na podlagi določene ontologije

Deliberativni agenti so veliko kompleksnejši od reaktivnih, saj se ne odzivajo le na spremembe v okolju, temveč morajo biti sposobni tudi *sprožati* dejanja. Ena od predlaganih arhitektur za deliberativne agente je tako imenovani model prepričanj, želja in namer (BDI) agent:

* **Prepričanja** predstavljajo skupek znanja o okolju agenta. Lahko so strukturirana kot baza znanja ali kot zbirka pravil, ki jih agent uporabi v določeni situaciji v okolju.
* **Želje** določajo, kaj želi agent narediti, tj. njegove cilje. Cilj zgoraj omenjenega agenta osebnega pomočnika je na primer načrtovati potovanje, ki ga odobri njegov lastnik, cilj hotelskega agenta pa je maksimirati dobiček.
* **Namera** so konkretna dejanja, s katerimi namerava agent doseči svoje cilje. Dejanja običajno spreminjajo okolje in sprožijo komunikacijo z drugimi agenti.

Za izdelavo večagentskih sistemov je na voljo nekaj platform, kot je [JADE](https://jade.tilab.com/). [Ta članek](https://arxiv.org/pdf/2007.08961) vsebuje pregled večagentskih platform, kratko zgodovino večagentskih sistemov in različne primere njihove uporabe.

## Zaključek

Večagentski sistemi so lahko zelo raznoliki in se uporabljajo v številnih aplikacijah. 
Vsi se osredotočajo na preprostejše vedenje posameznega agenta, kompleksnejše vedenje celotnega sistema pa dosežejo zaradi **sinergijskega učinka**.

## 🚀 Izziv

Prenesite to lekcijo v resnični svet in poskusite zasnovati večagentski sistem za reševanje problema. Kaj bi na primer moral početi večagentski sistem za optimizacijo poti šolskega avtobusa? Kako bi lahko deloval v pekarni?

## [Preverjanje znanja po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Ponovitev in samostojno učenje

Raziščite uporabo tovrstnega sistema v industriji. Izberite področje, na primer proizvodnjo ali industrijo videoiger, in ugotovite, kako je mogoče z večagentskimi sistemi reševati posebne probleme.

## [Naloga z NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->