# Trénování Mountain Car, aby unikl

Laboratorní úloha z [kurikula AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Úloha

Vaším cílem je natrénovat agenta RL, který bude ovládat [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) v Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/cs/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Prostředí

Mountain Car tvoří auto uvězněné v údolí. Cílem je dostat se k vlajce na pravém svahu. Akce jsou zrychlit doleva, zrychlit doprava nebo nezrychlovat. Pozorování tvoří poloha a rychlost. Každý krok přináší odměnu -1; epizoda končí dosažením cíle, případně je ukončena po vypršení časového limitu.

## Úvodní notebook

Laboratoř začněte otevřením [MountainCar.ipynb](MountainCar.ipynb)

## Co je třeba udělat

Upravte kód pro CartPole z lekce pro prostředí Mountain Car. Gymnasium poskytuje všem prostředím stejné rozhraní, ale váš algoritmus musí stále odpovídat pozorováním, akcím, odměnám a podmínkám ukončení daného prostředí. Mountain Car má dvě pozorování (poloha a rychlost) a tři akce; jeho odměny se liší od odměn prostředí CartPole.

Až budete hotovi, otestujte natrénovanou strategii v mnoha samostatných epizodách a porovnejte ji s náhodným výchozím řešením z notebooku. Poznamenejte si použité počáteční hodnoty a nastavení, aby ostatní mohli váš běh zopakovat.

## Závěr

Gymnasium poskytuje všem prostředím stejné rozhraní, takže vyzkoušet algoritmus RL v novém prostředí bývá často snadné. Stále je však třeba ověřit, zda algoritmus odpovídá pozorováním, akcím a odměnám daného prostředí.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->