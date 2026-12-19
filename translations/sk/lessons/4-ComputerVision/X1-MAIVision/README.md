# Voliteľné: Generovanie a úprava obrázkov pomocou obrazového modelu MAI

> **Stav: naživo otestované na jednom modeli, s obmedzeniami.** Dňa 2026-12-11 sme `generate` a `edit` operácie, prihlasovanie pomocou Microsoft Entra ID, kontroly veľkosti, rozpočet na obrázky a chybové hlásenia pri nesprávnom názve nasadenia a pri príliš veľkom počte požiadaviek (429) testovali v súkromnom testovacom nasadení jedného obrazového modelu MAI. Prihlásenie pomocou kľúča API, chyby filtrov obsahu, presmerovania, úpravy JPEG a viacerých obrázkov a veľkosti nad 1 048 576 pixelov sme **netestovali** naživo (iba niektoré z nich sme testovali oproti lokálnemu falošnému serveru). Tento testovací model bude vyradený 2027-05-01, takže nespĺňa šesťmesačné pravidlo tohto kurzu; toto laboratórne cvičenie neuvádza žiadny predvolený model ani žiadny neodporúča. Pozrite si [Skôr než začnete](#before-you-start).

Ide o **voliteľné** hostované laboratórne cvičenie. Zvyšné lekcie o počítačovom videní spustíte na vlastnom počítači. Toto cvičenie volá model umiestnený v cloude, preto potrebujete konto Azure a nasadený model a za každý obrázok zaplatíte.

## Čo sa naučíte

- Ako požiadať obrazový model, aby **vygeneroval** obrázok na základe textu.
- Ako ho požiadať, aby **upravil** obrázok, ktorý mu poskytnete.
- Ako udržať laboratórne cvičenie malé a lacné pomocou vstavaného rozpočtu na obrázky.
- Ako zodpovedne používať vygenerované obrázky.

## Čo obrazové modely MAI dokážu a čo nie

Obrazové modely MAI prijímajú **text a obrázky a vytvárajú obrázok**. Vytvárajú a upravujú obrázky.

Nedokážu **však** pozrieť sa na obrázok a povedať vám, čo sa na ňom nachádza. Podľa stránok Microsoft Learn, ktoré sme skontrolovali 2026-12-11, žiadny model MAI nevykonáva klasifikáciu obrázkov, detekciu objektov ani segmentáciu. Preto lekcie o klasifikácii, detekcii a segmentácii v tejto časti zostávajú nezmenené. Cieľom týchto lekcií je naučiť sa, ako tieto modely fungujú.

## Skôr než začnete

### Najprv skontrolujte životný cyklus modelu

Dostupnosť modelov sa rýchlo mení. Dňa **2026-12-11** sme zistili toto:

| Rodina modelov | Čo uvádzala stránka Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Vo verzii Preview, **vyradené 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Na stránke [plánu vyradenia](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) sú uvedené ako všeobecne dostupné, s dátumom vyradenia **2027-05-01**. Stránka [modelov](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) ich označuje ako verzie Preview. Stránky Learn si v tomto protirečia. |
| MAI-Image-2.7, 2.7-Flash | Vo verzii Preview. V pláne vyradenia zatiaľ nie sú uvedené. |

Preto **v čase písania tejto lekcie nebol žiadny obrazový model MAI súčasne všeobecne dostupný a dostatočne vzdialený od dátumu vyradenia** Otvorte plán vyradenia, vyberte model, ktorý je stále dostupný, a použite názov jeho nasadenia tam, kde táto lekcia uvádza `<your-deployment-name>`. Plán je zdrojom pravdivých informácií, nie táto tabuľka.

### Cena

Každý obrázok stojí peniaze. Nepodarilo sa nám zistiť aktuálnu cenu, pretože (stránka s cenami Azure načítava údaje pomocou skriptov). Pred začiatkom si pozrite [stránku s cenami Azure](https://azure.microsoft.com/pricing/) . V príklade od Microsoftu bola uvedená cena $0,05 za obrázok pre MAI-Image-2.5, ktorý je vyradený, preto sa na túto cenu nespoliehajte.

Poznámkový blok používa **5 obrázkov** a zastaví sa pri **10**. Rozpočet zmeňte, iba ak rozumiete nákladom.

### Obmedzenia frekvencie požiadaviek

Nové kontá môžu naraziť na nízke limity. Learn uvádza pre modely 2.6 limit 6 požiadaviek za minútu pre úroveň 1 a pre modely 2.5 limit 2 požiadaviek za minútu; pre úroveň 0 (bezplatná) je to 0. Ak sa zobrazí chyba „príliš veľa požiadaviek“ (HTTP 429, kód `RateLimitReached`), počkajte tak dlho, ako uvádza služba v hlavičke `retry-after-ms` hlavičke (správa uvádza čas v sekundách) a skúste to znova. Nasadenie s veľmi malou kapacitou často vracia túto chybu aj pri jednotlivých požiadavkách odosielaných tesne po sebe. Kód zámerne požiadavku automaticky neopakuje, aby ste nikdy neplatili za skryté opakovanie. Chyba 429 nevytvorila obrázok, preto sa nezapočítava do rozpočtu na obrázky.

Pri živom teste sa zistili aj dve ďalšie veci: nesprávny názov nasadenia spôsobí chybu HTTP 404 s kódom `DeploymentNotFound`a pri úprave sa vráti PNG, ktorého veľkosť nie je vždy rovnaká ako veľkosť vstupného obrázka (vstupný obrázok s rozmermi 768 × 768 sa vrátil s rozmermi 1024 × 1024), preto zistite veľkosť výsledku a nepredpokladajte, že zostane rovnaká.

### Čo potrebujete

- Predplatné Azure a prostriedok Microsoft Foundry.
- Nasadený obrazový model MAI. Na nasadenie je potrebná rola, napríklad Cognitive Services Contributor.
- Povolenie na volanie modelu. Nepodarilo sa nám zistiť, ktorú rolu dátovej roviny vyžaduje Entra ID, preto sa obráťte na vlastníka prostriedku.
- Python 3 (offline testy sa vykonávali vo verzii 3.13).

## Nastavenie

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Nastavte tieto premenné prostredia. Poznámkový blok ich načíta a nikdy ich nevypíše.

| Premenná | Význam |
|---|---|
| `MAI_ENDPOINT` | Adresa vášho prostriedku, napríklad `https://<resource>.services.ai.azure.com` (bez cesty na konci) |
| `MAI_IMAGE_DEPLOYMENT` | Názov, ktorý ste priradili nasadeniu. Predvolený názov neexistuje. |
| `MAI_API_KEY` | Voliteľné. Ak táto premenná nie je nastavená, kód sa namiesto toho prihlási pomocou Microsoft Entra ID. |

**Uprednostnite Entra ID.** Používa vaše vlastné prihlasovacie údaje (napríklad po prihlásení pomocou `az login`) a nemusíte sa obávať úniku tajného kľúča. Kľúč použite, iba ak musíte; uchovávajte ho v premennej prostredia a nikdy ho nevkladajte do poznámkového bloku ani do odovzdávaného repozitára.

## Spustenie laboratórneho cvičenia

Otvorte [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) a spúšťajte jednotlivé bunky. Cvičenie:

1. Pripojí sa a pred odoslaním čohokoľvek skontroluje vaše nastavenia.
2. Vygeneruje obrázok hrnčeka.
3. Upraví tento obrázok.
4. Nakreslí hrubý náčrt pomocou Pillow a premení ho na obrázok.
5. Porovná neurčitú požiadavku s konkrétnou.
6. Ukáže, koľko z vášho rozpočtu zostáva.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) je malý klient, ktorého kód si môžete prečítať. Pred **odoslaním** kontroluje veľkosť obrázkov: každá strana musí mať aspoň 768 pixelov a celkový počet pixelov nesmie predvolene presiahnuť 1 048 576 (čo je najprísnejší zdokumentovaný limit, takže to funguje všade). Niektoré modely povoľujú viac; karta modelu MAI Image 2.7 uvádza 4 194 304. Ak to váš model povoľuje, môžete zadať väčšiu hodnotu `Limits` .

Ak chcete spustiť offline testy (Azure nie je potrebné):

```bash
python -m unittest discover -s tests -v
```

## Zodpovedné používanie obrázkov

Obrazové modely môžu vytvárať škodlivé alebo nespravodlivé obrázky aj s bezpečnostnými filtrami od Microsoftu. Learn uvádza násilie, sexuálny obsah, verejne známe osobnosti a ochranné známky ako rizikové oblasti.

- **Nevytvárajte** ani neupravujte obrázky skutočných ľudí bez ich súhlasu a nepokúšajte sa nikoho napodobňovať.
- **Neupravujte** fotografie detí. Fotorealistické úpravy obrázkov maloletých sú predvolene blokované.
- **Nepoužívajte** citlivé osobné údaje v požiadavkách ani ako vstupné obrázky.
- Vygenerované osoby môžu odrážať skreslenia v tréningových údajoch. Posudzujte celú skupinu obrázkov, nielen jeden obrázok.
- **Uveďte, že obrázok vytvorila AI** keď ho zdieľate. V článku, ktorý sme čítali, sme nenašli opis vstavaných metadát o pôvode ani vodoznaku, preto nepredpokladajte, že to súbor sám uvádza.

Ak filter zablokuje požiadavku, kód vyvolá `MAIContentFilterError`. Skutočný formát chyby nie je zdokumentovaný, preto ju kód rozpoznáva podľa textu správy. Považujte to za najlepší odhad.

## Ďalšie čítanie

- [Nasadenie a používanie obrazových modelov MAI v Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Plán vyradenia modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Ukážky Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (vyhľadajte priečinky `mai-image` folders)
- Súvisiace lekcie: [GANs](../10-GANs/README.md) a [Multimodálne siete](../../X-Extras/X1-MultiModal/README.md)

## Zadanie

Vypracujte [zadanie](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->