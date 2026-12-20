# Preklady

Všetky preklady AI for Beginners sa automaticky vytvárajú pomocou [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) z anglického zdroja. Lekcie v tomto repozitári ľudia neprekladajú ručne.

## Nerobte manuálne zmeny

Nevytvárajte, neupravujte, nepremenúvajte, nepremiestňujte ani neodstraňujte súbory na týchto miestach:

- `translations/` a `translated_images/` v koreňovom adresári repozitára.
- Akýkoľvek iný priečinok s názvom `translations`vrátane `etc/quiz-app/src/assets/translations/`. Tento priečinok obsahuje aj vygenerované údaje kvízov v angličtine.
- Každý súbor, ktorého názov obsahuje kód jazyka, napríklad `README.ja.md`.

Prekladač znova vytvára tieto súbory z anglického zdroja, takže manuálna úprava sa prepíše a jazyky sa začnú rozchádzať. Žiadosť o zlúčenie, ktorá ich mení, sa uzavrie s odkazom na túto stránku.

## Čo robiť namiesto toho

| Našli ste | Čo robiť |
|---|---|
| Chybu v anglickej lekcii, zápisníku, zadaní alebo kvízovej otázke | Opravte anglický zdroj v žiadosti o zlúčenie tu. Preklady sa aktualizujú automaticky. Pozrite si [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Nesprávne alebo neprirodzené znenie, chybné formátovanie alebo nepreložený text v jednom jazyku | Vytvorte problém v [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) a použite **Spätná väzba k prekladu** formulár. |
| Žiadosť o nový jazyk | Vytvorte problém v Azure/co-op-translator a použite **Žiadosť o podporu jazyka** formulár. Zoznam [podporovaných jazykov](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) nájdete tam. |
| Kvíz v aplikácii na kvízy vyzerá nesprávne alebo neaktuálne | Upravte anglický zdroj `etc/quiz-src/questions-en.txt` a uveďte to v žiadosti o zlúčenie, aby správca mohol znova vygenerovať údaje kvízu. |

## Stiahnite si kurz bez prekladov

Preklady tvoria väčšinu súborov v tomto repozitári. Ak ho chcete naklonovať bez nich, použite sparse checkout v časti „Podpora viacerých jazykov“ v [README](../README.md).

Ďakujeme, že pomáhate všetkým študentom v každom jazyku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->