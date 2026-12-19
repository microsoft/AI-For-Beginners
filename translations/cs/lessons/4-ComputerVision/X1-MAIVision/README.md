# Nepovinné: Generování a úprava obrázků pomocí obrazového modelu MAI

> **Stav: živě otestováno na jednom modelu, s omezeními.** Dne 2026-12-11 byly `generate` a `edit` operace, přihlášení pomocí Microsoft Entra ID, kontroly velikosti, rozpočet na obrázky a chybová hlášení při nesprávném názvu nasazení a příliš mnoha požadavcích (429) spuštěny proti soukromému testovacímu nasazení jednoho obrazového modelu MAI. Přihlášení pomocí klíče API, chyby filtru obsahu, přesměrování, úpravy JPEG a více obrázků a velikosti nad 1 048 576 pixelů **nebyly** spuštěny živě (živě byla otestována pouze část z nich proti lokálnímu falešnému serveru). Tento testovací model bude vyřazen 2027-05-01, takže nesplňuje šestiměsíční pravidlo tohoto kurzu; tato laboratorní úloha neuvádí žádný výchozí model ani žádný nedoporučuje. Viz [Než začnete](#before-you-start).

Jde o **nepovinnou** hostovanou laboratorní úlohu. Zbývající lekce o počítačovém vidění spouštíte na vlastním počítači. Tato lekce volá model umístěný v cloudu, takže potřebujete účet Azure a nasazený model; za každý obrázek se účtuje poplatek.

## Co se naučíte

- Jak požádat obrazový model, aby **vygeneroval** obrázek podle textu.
- Jak jej požádat o **úpravu** obrázku, který mu poskytnete.
- Jak udržet laboratorní úlohu malou a levnou pomocí vestavěného rozpočtu na obrázky.
- Jak zodpovědně používat generované obrázky.

## Co obrazové modely MAI umějí a neumějí

Obrazové modely MAI přijímají **text a obrázky jako vstup a vytvářejí obrazový výstup**. Vytvářejí a upravují obrázky.

Neumějí **se** podívat na obrázek a říct vám, co na něm je. Podle stránek Microsoft Learn, které jsme zkontrolovali 2026-12-11, žádný model MAI neumí klasifikaci obrázků, detekci objektů ani segmentaci. Proto lekce o klasifikaci, detekci a segmentaci v této části zůstávají beze změny. Cílem těchto lekcí je naučit se, jak tyto modely fungují.

## Než začnete

### Nejprve zkontrolujte životní cyklus modelu

Dostupnost modelů se rychle mění. Dne **2026-12-11** jsme zjistili následující:

| Řada modelů | Informace na Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Preview, **vyřazeny 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Na [plánu vyřazení](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) jsou uvedeny jako obecně dostupné s datem vyřazení **2027-05-01**. Stránka [modelů](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) je označuje jako Preview. Informace na Learn si zde odporují. |
| MAI-Image-2.7, 2.7-Flash | Preview. Na plánu vyřazení zatím nejsou uvedeny. |

Takže **v době psaní této lekce nebyl žádný obrazový model MAI zároveň obecně dostupný a s dostatečně vzdáleným datem vyřazení** Otevřete plán vyřazení, vyberte model, který je stále dostupný, a použijte název jeho nasazení tam, kde tato lekce uvádí `<your-deployment-name>`. Autoritativním zdrojem je plán, nikoli tato tabulka.

### Náklady

Každý obrázek něco stojí. Aktuální cenu se nám nepodařilo zjistit (stránka Azure s cenami načítá číselné údaje pomocí skriptů). Než začnete, podívejte se na [stránku s cenami Azure](https://azure.microsoft.com/pricing/) . Ukázková cena od Microsoftu byla $0.05 za obrázek pro MAI-Image-2.5, který je vyřazený, proto se na ni nespoléhejte.

Notebook používá **5 obrázků** a zastaví se na této hodnotě **10**. Rozpočet změňte, jen pokud rozumíte nákladům.

### Omezení rychlosti požadavků

Nové účty mohou narazit na nízké limity. Learn uvádí pro modely 2.6 na úrovni 1 šest požadavků za minutu a pro modely 2.5 dva požadavky za minutu; úroveň 0 (je bezplatná) a její limit je 0. Pokud se zobrazí chyba „příliš mnoho požadavků“ (HTTP 429, kód `RateLimitReached`), počkejte dobu uvedenou službou v `retry-after-ms` hlavičce (zpráva ji uvádí v sekundách) a zkuste to znovu. Nasazení s velmi malou kapacitou tuto chybu vrací často, dokonce i u jednotlivých požadavků odesílaných těsně po sobě. Kód požadavky záměrně neopakuje automaticky, abyste nikdy nemuseli platit za skrytý opakovaný pokus. Při chybě 429 nebyl vytvořen žádný obrázek, takže se nezapočítává do rozpočtu na obrázky.

Při živém testování jsme zaznamenali ještě dvě věci: nesprávný název nasazení vrací HTTP 404 s kódem `DeploymentNotFound`, zatímco úprava vrací PNG, jehož rozměry se ne vždy shodují s rozměry vstupu (vstup 768 × 768 se vrátil jako 1024 × 1024), proto zjistěte rozměry výsledku a nepředpokládejte, že budou stejné.

### Co budete potřebovat

- Předplatné Azure a prostředek Microsoft Foundry.
- Nasazený obrazový model MAI. K nasazení potřebujete roli, například Cognitive Services Contributor.
- Oprávnění volat model. Nepodařilo se nám zjistit, kterou roli v datové rovině vyžaduje Entra ID, proto se zeptejte vlastníka prostředku.
- Python 3 (offline testy byly spuštěny ve verzi 3.13).

## Nastavení

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Nastavte tyto proměnné prostředí. Notebook je načte a nikdy je nevypíše.

| Proměnná | Význam |
|---|---|
| `MAI_ENDPOINT` | Adresa vašeho prostředku, například `https://<resource>.services.ai.azure.com` (bez cesty na konci) |
| `MAI_IMAGE_DEPLOYMENT` | Název, který jste zadali pro své nasazení. Výchozí hodnota neexistuje. |
| `MAI_API_KEY` | Nepovinné. Pokud není nastavená, kód se místo toho přihlásí pomocí Microsoft Entra ID. |

**Upřednostněte Entra ID.** Využívá vaše vlastní přihlášení (například po `az login`) a nemusíte nikam vkládat tajný klíč. Klíč použijte, jen pokud musíte; uchovávejte jej v proměnné prostředí a nikdy jej nevkládejte do notebooku ani neukládejte do verzovacího systému.

## Spuštění laboratorní úlohy

Otevřete [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) a spouštějte buňku po buňce. Notebook:

1. Připojí se a před odesláním čehokoli zkontroluje vaše nastavení.
2. Vygeneruje obrázek hrnku.
3. Upraví tento obrázek.
4. Nakreslí hrubý náčrt pomocí Pillow a převede jej na obrázek.
5. Porovná vágní zadání s konkrétním.
6. Ukáže, kolik z vašeho rozpočtu zbývá.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) je malý klient, jehož kód si můžete přečíst. Kontroluje rozměry obrázků **před** odesláním: každá strana musí mít alespoň 768 pixelů a celkový počet pixelů je ve výchozím nastavení nejvýše 1 048 576 (což je nejpřísnější zdokumentovaný limit, takže to funguje všude). Některé modely povolují více; karta modelu MAI Image 2.7 uvádí 4 194 304. Můžete zadat větší `Limits` hodnoty, pokud to váš model povoluje.

Ke spuštění offline testů (není potřeba Azure):

```bash
python -m unittest discover -s tests -v
```

## Používejte obrázky zodpovědně

Obrazové modely mohou stále vytvářet škodlivé nebo nespravedlivé obrázky, i když jsou zapnuté bezpečnostní filtry Microsoftu. Learn uvádí jako rizikové oblasti násilí, sexuální obsah, veřejně známé osobnosti a ochranné známky.

- **Nevytvářejte** ani neupravujte obrázky skutečných lidí bez jejich souhlasu a nepokoušejte se někoho napodobovat.
- **Neupravujte** fotografie dětí. Fotorealistické úpravy nezletilých jsou ve výchozím nastavení blokovány.
- **Nepoužívejte** citlivé osobní údaje jako zadání ani jako vstupní obrázky.
- Vygenerované osoby mohou odrážet předsudky v trénovacích datech. Posuzujte celou sadu, ne jediný obrázek.
- **Uveďte, že jde o obrázek vytvořený umělou inteligencí** při jeho sdílení. V článku, který jsme četli, jsme nenašli žádný popis vestavěných metadat o původu ani vodoznaku, proto nepředpokládejte, že to soubor uvádí sám.

Pokud filtr požadavek zablokuje, kód vyvolá `MAIContentFilterError`. Skutečný formát chyby není zdokumentovaný, takže ji kód rozpoznává podle textu zprávy. Berte to jako nejlepší odhad.

## Další informace

- [Nasazení a používání obrazových modelů MAI v Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Plán vyřazení modelů](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Ukázky Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (hledejte složky `mai-image` s tímto názvem)
- Související lekce: [GANy](../10-GANs/README.md) a [multimodální sítě](../../X-Extras/X1-MultiModal/README.md)

## Zadání

Vypracujte [zadání](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->