# Sustavi s više agenata

Jedan od mogućih načina postizanja inteligencije jest takozvani **emergentni** (odnosno **sinergijski**) pristup, koji se temelji na činjenici da kombinirano ponašanje mnogih relativno jednostavnih agenata može rezultirati složenijim ukupnim (ili inteligentnim) ponašanjem sustava kao cjeline. Teorijski se to temelji na načelima [Kolektivne inteligencije](https://en.wikipedia.org/wiki/Collective_intelligence), [emergentizma](https://en.wikipedia.org/wiki/Emergentism) i [Evolucijske kibernetike](https://en.wikipedia.org/wiki/Global_brain), prema kojima sustavi više razine dobivaju određenu dodatnu vrijednost kada se pravilno sastave od sustava niže razine (takozvanog *načela prijelaza metasustava*).

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Smjer **sustava s više agenata** pojavio se u umjetnoj inteligenciji 1990-ih kao odgovor na rast interneta i distribuiranih sustava. Jedan od klasičnih udžbenika o umjetnoj inteligenciji, [Umjetna inteligencija: suvremeni pristup](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), usredotočuje se na klasičnu umjetnu inteligenciju iz perspektive sustava s više agenata.

Središnji pojam pristupa s više agenata jest **agent** — entitet koji živi u nekom **okruženju**, koje može opažati i na koje može djelovati. To je vrlo široka definicija, pa postoji mnogo različitih vrsta i klasifikacija agenata:

* Prema sposobnosti zaključivanja:
   - **Reaktivni** agenti obično se ponašaju jednostavno, po načelu zahtjev–odgovor
   - **Deliberativni** agenti primjenjuju neku vrstu logičkog zaključivanja i/ili sposobnosti planiranja
* Prema mjestu na kojem agent izvršava svoj kod:
   - **Statični** agenti rade na namjenskom mrežnom čvoru
   - **Mobilni** agenti mogu premještati svoj kod između mrežnih čvorova
* Prema ponašanju:
   - **Pasivni agenti** nemaju određene ciljeve. Takvi agenti mogu reagirati na vanjske podražaje, ali sami neće pokretati nikakve radnje. 
   - **Aktivni agenti** imaju ciljeve koje nastoje ostvariti
   - **Kognitivni agenti** uključuju složeno planiranje i zaključivanje

Sustavi s više agenata danas se koriste u brojnim primjenama:

* U igrama mnogi likovi kojima ne upravlja igrač primjenjuju neku vrstu umjetne inteligencije pa ih se može smatrati inteligentnim agentima
* U videoprodukciji se za iscrtavanje složenih 3D scena s mnoštvom likova obično koristi simulacija s više agenata
* U modeliranju sustava pristup s više agenata koristi se za simuliranje ponašanja složenog modela. Primjerice, uspješno je primijenjen za predviđanje širenja bolesti COVID-19 diljem svijeta. Sličan se pristup može primijeniti za modeliranje gradskog prometa i proučavanje njegova reagiranja na promjene prometnih pravila.
* U složenim sustavima automatizacije svaki uređaj može djelovati kao neovisan agent, čime cijeli sustav postaje manje monolitan i otporniji.

Nećemo se detaljno baviti sustavima s više agenata, ali razmotrit ćemo jedan primjer **modeliranja s više agenata**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) je okruženje za modeliranje s više agenata koje se temelji na izmijenjenoj verziji jezika [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) za programiranje. Taj je jezik razvijen za poučavanje djece programskim konceptima i omogućuje upravljanje agentom koji se naziva **kornjača**, i može se kretati ostavljajući trag. Tako je moguće stvarati složene geometrijske likove, što je vrlo vizualan način razumijevanja ponašanja agenta.

U NetLogu možemo stvoriti mnogo kornjača pomoću naredbe `create-turtles` Zatim možemo zadati svim kornjačama da izvrše neke radnje (u primjeru u nastavku svaka se kornjača pomiče naprijed za 10 koraka):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Naravno, nije zanimljivo kada sve kornjače rade isto, stoga možemo grupirati `ask` kornjače, primjerice one koje se nalaze u blizini određene točke. Možemo stvoriti i kornjače različitih *pasmina* pomoću naredbe `breed [cats cat]` Ovdje `cat` je naziv pasmine. Trebamo navesti i jedninu i množinu jer se u različitim naredbama radi jasnoće upotrebljavaju različiti oblici.

> ✅ Nećemo se baviti učenjem samog jezika NetLogo — ako želite saznati više, posjetite izvrstan izvor [Interaktivni rječnik NetLogo za početnike](https://ccl.northwestern.edu/netlogo/bind/) .

Možete [preuzeti](https://ccl.northwestern.edu/netlogo/download.shtml) i instalirati NetLogo te ga isprobati.

### Biblioteka modela

Sjajno je to što NetLogo sadrži biblioteku funkcionalnih modela koje možete isprobati. Otvorite izbornik **Datoteka &rightarrow; Biblioteka modela**, u kojem možete birati među brojnim kategorijama modela.

<img alt="NetLogo Models Library" src="../../../../../translated_images/hr/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Snimka zaslona biblioteke modela, autor Dmitry Soshnikov

Možete otvoriti neki od modela, primjerice **Biologija &rightarrow; Kretanje u jatu**.

### Glavna načela

Nakon otvaranja modela prikazuje se glavni zaslon NetLogo. Ovo je primjer modela koji prikazuje populaciju vukova i ovaca uz ograničene resurse (travu).

![Glavni zaslon NetLogo](../../../../../translated_images/hr/NetLogo-Main.32653711ec1a01b3.webp)

> Snimka zaslona: Dmitry Soshnikov

Na ovom zaslonu možete vidjeti:

* odjeljak **Sučelje** koji sadrži:
  - Glavno polje u kojem žive svi agenti
  - Različite kontrole: gumbe, klizače itd.
  - Grafikone pomoću kojih možete prikazati parametre simulacije
* karticu **Kod** s uređivačem u koji možete upisati program za NetLogo

U većini slučajeva sučelje će imati gumb **Postavi** koji inicijalizira stanje simulacije, te gumb **Pokreni** koji pokreće izvršavanje. Njima upravljaju odgovarajući rukovatelji u kodu, koji izgledaju ovako:

```netlogo
to go
...
end
```

Svijet NetLogo sastoji se od sljedećih objekata:

* **Agenti** (kornjače) koje se mogu kretati po polju i nešto raditi. Agentima zadajete naredbe pomoću sintakse `ask turtles [...]` , a kod u zagradama izvršavaju svi agenti u *načinu rada kornjače*.
* **Polja** su kvadratna područja polja na kojima žive agenti. Možete se obratiti svim agentima na istom polju ili promijeniti boju polja i neka druga svojstva. Možete i `ask patches` kako biste nešto učinili.
* **Promatrač** je jedinstveni agent koji upravlja svijetom. Svi rukovatelji gumbima izvršavaju se u *načinu rada promatrača*.

> **Napomena:** U NetLogu naredba `ask` zadaje naredbe svakom agentu u skupini (kao što su sve kornjače) jednu po jednu, nasumičnim redoslijedom, a ne sve istodobno. Redoslijed može utjecati na rezultate (pogledajte [vodič za programiranje u NetLogu](https://docs.netlogo.org/programming.html#ask)). Ipak, dovoljno je napisati malo koda za pojedinačne agente da bi se stvorilo složeno ponašanje simulacije kao cjeline.

### Kretanje u jatu

Kao primjer ponašanja više agenata razmotrimo **[kretanje u jatu](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Kretanje u jatu složen je obrazac, vrlo sličan načinu na koji lete jata ptica. Dok ih promatrate, mogli biste pomisliti da slijede neku vrstu kolektivnog algoritma ili da posjeduju oblik *kolektivne inteligencije*. Međutim, takvo složeno ponašanje nastaje kada svaki pojedinačni agent (u ovom slučaju *ptica*) promatra samo neke druge agente u svojoj neposrednoj blizini i slijedi tri jednostavna pravila:

* **Usklađivanje smjera** — skreće prema prosječnom smjeru kretanja susjednih agenata
* **Kohezija** — nastoji se kretati prema prosječnom položaju susjeda (*privlačenje na velikoj udaljenosti*)
* **Razdvajanje** — kada se previše približi drugim pticama, nastoji se udaljiti (*odbijanje na maloj udaljenosti*)

Možete pokrenuti primjer kretanja u jatu i promatrati ponašanje. Možete i prilagoditi parametre, primjerice *stupanj razdvajanja*, ili *vidno polje*, koje određuje koliko daleko svaka ptica može vidjeti. Imajte na umu da će sve ptice oslijepiti i jato će se raspršiti ako smanjite vidno polje na 0. Ako smanjite razdvajanje na 0, sve će se ptice okupiti u ravnoj liniji.

> ✅ Prijeđite na karticu **Kod** i pogledajte gdje su u kodu implementirana tri pravila kretanja u jatu: (usklađivanje smjera, kohezija i razdvajanje) . Obratite pozornost na to da se referiramo samo na agente koji su u vidnom polju.

### Još modela za pregled

Postoji još nekoliko zanimljivih modela koje možete isprobati:

* **Umjetnost &rightarrow; Vatromet** prikazuje kako se vatromet može smatrati kolektivnim ponašanjem pojedinačnih mlazova iskre
* **Društvene znanosti &rightarrow; Osnovni promet** i **Društvene znanosti &rightarrow; Promet na mreži** prikazuju model gradskog prometa na jednodimenzionalnoj i dvodimenzionalnoj mreži, sa semaforima ili bez njih. Svaki automobil u simulaciji slijedi ova pravila:
   - Ako je prostor ispred njega prazan — ubrzava (do određene najveće brzine)
   - Ako ispred sebe vidi prepreku — koči (a vi možete prilagoditi udaljenost na koju vozač može vidjeti)
* **Društvene znanosti &rightarrow; Zabava** prikazuje kako se ljudi okupljaju tijekom koktel-zabave. Možete pronaći kombinaciju parametara koja najbrže povećava sreću skupine.

Kao što pokazuju ovi primjeri, simulacije s više agenata mogu biti vrlo koristan način razumijevanja ponašanja složenog sustava sastavljenog od pojedinaca koji slijede istu ili sličnu logiku. Mogu se koristiti i za upravljanje virtualnim agentima kao što su [NPC-jevi](https://en.wikipedia.org/wiki/NPC) u računalnim igrama ili agenti u 3D animiranim svjetovima.

## Deliberativni agenti

Gore opisani agenti vrlo su jednostavni: reagiraju na promjene u okruženju primjenom neke vrste algoritma. Takvi se agenti nazivaju **reaktivnim agentima**. Međutim, agenti ponekad mogu zaključivati i planirati svoje djelovanje; tada se nazivaju **deliberativnima**.

Zamislimo, primjerice, osobnog agenta kojemu je povjereno planiranje putovanja. Mogao bi kontaktirati druge agente kojima se smije služiti, primjerice agente zrakoplovnih prijevoznika i hotela, kako bi pronašao dostupne letove i cijene hotela te pokušao dogovoriti povoljnu cijenu. Prije nego što nešto rezervira ili plati, trebao bi vlasniku prikazati plan i pričekati izričito odobrenje. Njegov pristup i radnje trebali bi biti ograničeni na ono što je potrebno za zadatak.

Da bi to mogli učiniti, agenti moraju **komunicirati**. Za uspješnu komunikaciju potrebno im je:

* neki **standardni jezici za razmjenu znanja**, kao što su [Format za razmjenu znanja](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) i [Jezik za upite i obradu znanja](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Ti su jezici osmišljeni na temelju [teorije govornih činova](https://en.wikipedia.org/wiki/Speech_act).
* Ti bi jezici trebali uključivati i neke **protokole za pregovaranje**, utemeljene na različitim **vrstama aukcija**.
* zajedničku **ontologiju** za uporabu, kako bi se referirali na iste pojmove i poznavali njihovu semantiku
* način za **otkrivanje** mogućnosti različitih agenata, također na temelju neke vrste ontologije

Deliberativni agenti mnogo su složeniji od reaktivnih jer ne reagiraju samo na promjene u okruženju, nego bi trebali moći i *pokretati* radnje. Jedna od predloženih arhitektura za deliberativne agente jest takozvani model uvjerenja, želja i namjera (BDI) agenta:

* **Uvjerenja** čine skup znanja o okruženju agenta. Mogu biti strukturirana kao baza znanja ili skup pravila koja agent može primijeniti u određenoj situaciji u okruženju.
* **Želje** određuju što agent želi učiniti, odnosno njegove ciljeve. Primjerice, cilj je gore spomenutog agenta osobnog asistenta isplanirati putovanje koje odobri njegov vlasnik, a cilj je hotelskog agenta povećati dobit.
* **Namjere** konkretne su radnje koje agent planira poduzeti kako bi ostvario svoje ciljeve. Radnje obično mijenjaju okruženje i uključuju komunikaciju s drugim agentima.

Dostupne su neke platforme za izgradnju sustava s više agenata, kao što je [JADE](https://jade.tilab.com/). [Ovaj rad](https://arxiv.org/pdf/2007.08961) donosi pregled platformi za sustave s više agenata, zajedno s kratkom poviješću tih sustava i različitim scenarijima njihove uporabe.

## Zaključak

Sustavi s više agenata mogu poprimiti vrlo različite oblike i upotrebljavati se u brojnim primjenama. 
U pravilu se usredotočuju na jednostavnije ponašanje pojedinačnih agenata, a složenije ponašanje sustava kao cjeline postižu zahvaljujući **sinergijskom učinku**.

## 🚀 Izazov

Primijenite ovu lekciju u stvarnom svijetu i pokušajte osmisliti sustav s više agenata koji može riješiti neki problem. Što bi, primjerice, takav sustav trebao učiniti da optimizira rutu školskog autobusa? Kako bi mogao funkcionirati u pekarnici?

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Ponavljanje i samostalno učenje

Proučite uporabu ovakvih sustava u industriji. Odaberite područje, primjerice proizvodnju ili industriju videoigara, i istražite kako se sustavi s više agenata mogu primijeniti za rješavanje specifičnih problema.

## [Zadatak za NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->