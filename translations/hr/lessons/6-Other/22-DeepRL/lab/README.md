# Uvježbavanje Mountain Cara za bijeg

Laboratorijska vježba iz [kurikuluma AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Zadatak

Vaš je cilj uvježbati agenta učenja potkrepljenjem da upravlja [Mountain Carom](https://gymnasium.farama.org/environments/classic_control/mountain_car/) u Gymnasiumu.

<img alt="Mountain Car" src="../../../../../../translated_images/hr/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Okruženje

Mountain Car sastoji se od automobila zarobljenog u dolini. Cilj je dosegnuti zastavu na desnom brdu. Radnje su ubrzavanje ulijevo, ubrzavanje udesno ili neubrzavanje. Opažanja su položaj i brzina. Svaki korak donosi nagradu od -1; epizoda završava dosezanjem cilja ili se prekida nakon isteka vremenskog ograničenja.

## Početna bilježnica

Započnite laboratorij otvaranjem [MountainCar.ipynb](MountainCar.ipynb)

## Što učiniti

Prilagodite kod za CartPole iz lekcije okruženju Mountain Car. Gymnasium svim okruženjima pruža isto sučelje, no vaš algoritam i dalje mora odgovarati opažanjima, radnjama, nagradama i uvjetima završetka pojedinog okruženja. Mountain Car ima dva opažanja (položaj i brzinu) i tri radnje, a njegove se nagrade razlikuju od nagrada u CartPoleu.

Kad završite, testirajte svoju naučenu politiku u mnogim zasebnim epizodama i usporedite je s nasumičnom referentnom politikom iz bilježnice. Zabilježite vrijednosti sjemenki i postavke kako bi drugi mogli ponoviti vaše pokretanje.

## Zaključak

Gymnasium svim okruženjima pruža isto sučelje, pa je isprobavanje algoritma učenja potkrepljenjem na novom okruženju često jednostavno. I dalje morate provjeriti odgovara li algoritam opažanjima, radnjama i nagradama okruženja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->