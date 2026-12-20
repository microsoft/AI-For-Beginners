# Učenje igre Mountain Car za pobeg

Laboratorijska naloga iz učnega načrta [AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Naloga

Vaš cilj je naučiti agenta za učenje z okrepitvijo (RL), da upravlja [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) v okolju Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/sl/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Okolje

Mountain Car sestavlja avto, ujet v dolini. Cilj je priti do zastave na desnem pobočju. Na voljo so dejanja pospeševanja v levo, pospeševanja v desno ali ne pospeševanja. Opazovanji sta položaj in hitrost. Vsak korak prinese nagrado -1; epizoda se konča, ko avto doseže cilj, ali pa se prekine, ko poteče časovna omejitev.

## Začetni zvezek

Laboratorijsko nalogo začnite tako, da odprete [MountainCar.ipynb](MountainCar.ipynb)

## Kaj storiti

Prilagodite kodo za CartPole iz lekcije za Mountain Car. Gymnasium vsem okoljem zagotavlja enak vmesnik, vendar mora biti vaš algoritem še vedno prilagojen opazovanjem, dejanjem, nagradam in pogojem za zaključek posameznega okolja. Mountain Car ima dve opazovanji (položaj in hitrost) ter tri dejanja, njene nagrade pa se razlikujejo od nagrad v CartPole.

Ko končate, preizkusite naučeno politiko v številnih ločenih epizodah in jo primerjajte z naključno osnovno politiko iz zvezka. Zabeležite semena in nastavitve, da bodo lahko drugi ponovili vaš zagon.

## Ključna ugotovitev

Gymnasium vsem okoljem zagotavlja enak vmesnik, zato je preizkušanje algoritma za učenje z okrepitvijo v novem okolju pogosto preprosto. Kljub temu morate preveriti, ali je algoritem prilagojen opazovanjem, dejanjem in nagradam v okolju.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->