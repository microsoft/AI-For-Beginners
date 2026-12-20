# Etična i odgovorna umjetna inteligencija

Gotovo ste završili ovaj tečaj i nadam se da vam je sada jasno da se umjetna inteligencija temelji na nizu formalnih matematičkih metoda koje nam omogućuju pronalaženje odnosa u podacima i uvježbavanje modela za oponašanje nekih aspekata ljudskog ponašanja. U ovom trenutku povijesti umjetnu inteligenciju smatramo vrlo moćnim alatom za izdvajanje obrazaca iz podataka i primjenu tih obrazaca na rješavanje novih problema.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Međutim, u znanstvenoj fantastici često susrećemo priče u kojima umjetna inteligencija predstavlja opasnost za čovječanstvo. Te se priče obično vrte oko neke vrste pobune umjetne inteligencije, kada ona odluči suprotstaviti se ljudima. To podrazumijeva da umjetna inteligencija ima neku vrstu emocija ili može donositi odluke koje njezini razvojni inženjeri nisu predvidjeli.

Stvarni su rizici uobičajeniji. Mnogi modeli u ovom tečaju koriste numeričke izračune za učenje obrazaca, dok se drugi sustavi umjetne inteligencije koriste simboličkim pravilima. Obje vrste mogu nanijeti štetu zbog zloupotrebe ili pogrešaka i odabira u dizajnu, čak i kada nitko ne namjerava nanijeti štetu.

## Načela odgovorne umjetne inteligencije

Kako bi se izbjegla slučajna ili namjerna zloupotreba umjetne inteligencije, Microsoft navodi važna [Načela odgovorne umjetne inteligencije](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Šest je načela:

* **Pravednost**: Sustavi umjetne inteligencije trebali bi pravedno postupati prema svim ljudima. Model za zapošljavanje uvježban na temelju prošlih odluka o zapošljavanju može ponoviti diskriminaciju iz prošlosti. Provjerite podatke za uvježbavanje i rezultate za različite skupine ljudi te uključite osobe na koje sustav utječe. Samo uravnotežavanje podataka ne čini sustav pravednim.
* **Pouzdanost i sigurnost**: Sustavi umjetne inteligencije trebali bi pouzdano i sigurno funkcionirati. Modeli griješe i mogu se ponašati drukčije na podacima koji se razlikuju od podataka na kojima su testirani. Testirajte model u okruženju u kojem će se koristiti. Razmislite o tome kako bi mogao zakazati i dodajte zaštitne mjere primjerene mogućoj šteti. Ocjena modela ne predstavlja uvijek stvarnu vjerojatnost: model koji kaže „siguran sam 90 %” možda je u pravu manje od 90 % vremena.
* **Privatnost i sigurnost**: Sustavi umjetne inteligencije trebali bi biti sigurni i poštovati privatnost. Model može zapamtiti dijelove podataka za uvježbavanje i naknadno ih otkriti. Prikupljajte samo osjetljive podatke koji su vam potrebni, ograničite pristup njima i procijenite rizike tijekom cijelog životnog vijeka sustava. Uvježbavanje modela na podacima ne čini te podatke privatnima.
* **Uključivost**: Sustavi umjetne inteligencije trebali bi osnaživati sve ljude i uključivati ih, bez obzira na njihovu pozadinu. Pri osmišljavanju i testiranju sustava uključite ljude s različitim potrebama i životnim okolnostima, uključujući osobe s invaliditetom. Provjerite je li sustav pristupačan i funkcionira li dobro za skupine koje su rijetko zastupljene u podacima.
* **Transparentnost**: Sustavi umjetne inteligencije trebali bi biti razumljivi. Obavijestite ljude o tome kada se koristi umjetna inteligencija, čemu služi i koja su njezina ograničenja. Interpretabilan je onaj model čije odluke ljudi mogu objasniti. To je korisno, ali samo po sebi ne dokazuje da je sustav siguran ili pravedan.
* **Odgovornost**: Ljudi bi trebali snositi odgovornost za sustave umjetne inteligencije. Odredite koje su osobe i organizacije odgovorne za odluke, nadzor i rješavanje problema. Ljudski nadzor djeluje samo ako te osobe imaju ovlasti osporiti ili ispraviti rezultat. Nije dovoljno samo dodati osobu u radni tijek.

## Alati za odgovornu umjetnu inteligenciju

Microsoft je razvio alat [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) koji sadrži skup alata:

* Nadzorna ploča za interpretabilnost (InterpretML)
* Nadzorna ploča za pravednost (FairLearn)
* Nadzorna ploča za analizu pogrešaka
* Nadzorna ploča za odgovornu umjetnu inteligenciju koja obuhvaća

   - EconML – alat za uzročnu analizu usmjeren na pitanja tipa „što ako”
   - DiCE – alat za kontrafaktualnu analizu koji vam omogućuje da vidite koje značajke treba promijeniti kako bi se utjecalo na odluku modela

Više informacija o etici umjetne inteligencije potražite u [ovoj lekciji](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) u nastavnom programu strojnog učenja, koja sadrži zadatke.

## Ponavljanje i samostalno učenje

Prođite ovaj [modul Learn](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) kako biste saznali više o odgovornoj umjetnoj inteligenciji.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->