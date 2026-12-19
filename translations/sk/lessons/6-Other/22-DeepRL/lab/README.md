# Trénovanie Mountain Car na únik

Laboratórne zadanie z [kurikula AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Úloha

Vaším cieľom je natrénovať agenta učenia posilňovaním, ktorý bude ovládať [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) v Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/sk/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Prostredie

Mountain Car pozostáva z auta uväzneného v údolí. Cieľom je dostať sa k vlajke na pravom svahu. Možné akcie sú zrýchľovať doľava, zrýchľovať doprava alebo nezrýchľovať. Pozorovania predstavujú polohu a rýchlosť. Za každý krok sa udeľuje odmena -1; epizóda sa končí dosiahnutím cieľa alebo sa predčasne ukončí po uplynutí časového limitu.

## Úvodný poznámkový blok

Laboratórnu úlohu začnite otvorením [MountainCar.ipynb](MountainCar.ipynb)

## Čo treba urobiť

Prispôsobte kód pre CartPole z lekcie prostrediu Mountain Car. Gymnasium poskytuje každému prostrediu rovnaké rozhranie, no váš algoritmus musí stále zodpovedať pozorovaniam, akciám, odmenám a podmienkam ukončenia daného prostredia. Mountain Car má dve pozorovania (polohu a rýchlosť) a tri akcie; jeho odmeny sa líšia od odmien v CartPole.

Po dokončení otestujte natrénovanú politiku v mnohých samostatných epizódach a porovnajte ju s náhodnou referenčnou politikou z poznámkového bloku. Poznačte si hodnoty seed a nastavenia, aby ostatní mohli zopakovať váš beh.

## Zhrnutie

Gymnasium poskytuje každému prostrediu rovnaké rozhranie, takže vyskúšať algoritmus učenia posilňovaním v novom prostredí býva často jednoduché. Stále však musíte skontrolovať, či algoritmus zodpovedá pozorovaniam, akciám a odmenám daného prostredia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->