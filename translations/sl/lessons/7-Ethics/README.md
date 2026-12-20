# Etična in odgovorna umetna inteligenca

Ta tečaj ste skoraj končali in upam, da zdaj jasno vidite, da umetna inteligenca temelji na številnih formalnih matematičnih metodah, ki nam omogočajo iskanje povezav v podatkih in učenje modelov, da posnemajo nekatere vidike človeškega vedenja. V tem zgodovinskem obdobju umetno inteligenco obravnavamo kot zelo zmogljivo orodje za pridobivanje vzorcev iz podatkov in uporabo teh vzorcev pri reševanju novih problemov.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

V znanstveni fantastiki pa pogosto srečamo zgodbe, v katerih umetna inteligenca predstavlja nevarnost za človeštvo. Te zgodbe se običajno osredotočajo na nekakšen upor umetne inteligence, ko se ta odloči spopasti z ljudmi. To namiguje, da ima umetna inteligenca nekakšna čustva ali da se lahko odloča nepredvidljivo za svoje razvijalce.

Resnična tveganja so bolj vsakdanja. Številni modeli v tem tečaju uporabljajo numerične izračune za učenje vzorcev, drugi sistemi umetne inteligence pa uporabljajo simbolna pravila. Oboji lahko povzročijo škodo zaradi zlorabe ali napak in oblikovalskih odločitev, tudi kadar nihče ne namerava povzročiti škode.

## Načela odgovorne umetne inteligence

Da bi preprečili nenamerno ali namerno zlorabo umetne inteligence, Microsoft navaja pomembna [Načela odgovorne umetne inteligence](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Šest načel je:

* **Pravičnost**: Sistemi umetne inteligence bi morali z vsemi ljudmi ravnati pravično. Model za zaposlovanje, naučen na podlagi preteklih odločitev o zaposlovanju, lahko ponavlja preteklo diskriminacijo. Preverite učne podatke in rezultate za različne skupine ljudi ter vključite ljudi, na katere sistem vpliva. Samo uravnoteženje podatkov še ne zagotavlja pravičnosti sistema.
* **Zanesljivost in varnost**: Sistemi umetne inteligence bi morali delovati zanesljivo in varno. Modeli delajo napake in se lahko na podatkih, ki se razlikujejo od podatkov, na katerih so bili preizkušeni, vedejo drugače. Model preizkusite v okolju, kjer se bo uporabljal. Premislite, kako bi lahko odpovedal, in uvedite varovalne ukrepe, primerne morebitni škodi. Ocena modela ni vedno prava verjetnost: model, ki pravi »90 % sem prepričan«, ima lahko prav manj kot 90 % časa.
* **Zasebnost in varnost**: Sistemi umetne inteligence bi morali biti varni in spoštovati zasebnost. Model si lahko zapomni dele učnih podatkov in jih pozneje razkrije. Zbirajte le občutljive podatke, ki jih potrebujete, omejite dostop do njih in ocenjujte tveganja skozi celoten življenjski cikel sistema. Učenje modela na podatkih teh podatkov ne naredi zasebnih.
* **Vključevanje**: Sistemi umetne inteligence bi morali opolnomočiti vse in vključevati vse ljudi, ne glede na njihovo ozadje. Pri oblikovanju in preizkušanju sistema vključite ljudi z različnimi potrebami in ozadji, tudi invalide. Preverite, ali je sistem dostopen in ali dobro deluje za skupine, ki so v podatkih redko zastopane.
* **Preglednost**: Sistemi umetne inteligence bi morali biti razumljivi. Ljudem povejte, kdaj se uporablja umetna inteligenca, čemu je namenjena in kakšne so njene omejitve. Razložljiv model je tak, katerega odločitve lahko ljudje pojasnijo. To je koristno, vendar samo po sebi ne dokazuje, da je sistem varen ali pravičen.
* **Odgovornost**: Ljudje bi morali prevzeti odgovornost za sisteme umetne inteligence. Določite, kateri ljudje in organizacije so odgovorni za odločitve, spremljanje in odpravljanje težav. Človeški nadzor deluje le, če imajo ti ljudje pooblastila, da izpodbijajo ali popravijo rezultat. Samo vključitev človeka v potek dela ne zadostuje.

## Orodja za odgovorno umetno inteligenco

Microsoft je razvil [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) ki vključuje nabor orodij:

* Nadzorna plošča za razložljivost (InterpretML)
* Nadzorna plošča za pravičnost (FairLearn)
* Nadzorna plošča za analizo napak
* Nadzorna plošča Responsible AI, ki vključuje

   - EconML – orodje za vzročno analizo, ki se osredotoča na vprašanja »kaj če«
   - DiCE – orodje za protipogojno analizo, s katerim lahko vidite, katere značilnosti je treba spremeniti, da bi vplivali na odločitev modela

Več informacij o etiki umetne inteligence najdete v [tej lekciji](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) v učnem načrtu za strojno učenje, ki vključuje naloge.

## Ponovitev in samostojno učenje

Opravite ta [učni modul](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) in izvedite več o odgovorni umetni inteligenci.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->