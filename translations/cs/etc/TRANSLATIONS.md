# Překlady

Všechny překlady kurzu AI pro začátečníky jsou automaticky vytvářeny pomocí [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) z anglického originálu. Lekce v tomto repozitáři nepřekládají lidé ručně.

## Neprovádějte ruční změny

Nevytvářejte, neupravujte, nepřejmenovávejte, nepřesouvejte ani nemažte soubory v těchto umístěních:

- `translations/` a `translated_images/` v kořenovém adresáři repozitáře.
- Jakákoli jiná složka s názvem `translations`, včetně `etc/quiz-app/src/assets/translations/`. Tato složka obsahuje také vygenerovaná data kvízů v angličtině.
- Jakýkoli soubor, jehož název obsahuje kód jazyka, například `README.ja.md`.

Překladač tyto soubory znovu vytváří z anglického originálu, takže ruční úpravy se přepíší a jednotlivé jazykové verze se začnou rozcházet. Pull request, který je mění, bude uzavřen s odkazem na tuto stránku.

## Co dělat místo toho

| Našli jste | Co dělat |
|---|---|
| Chybu v anglické lekci, zápisníku, zadání nebo otázce kvízu | Opravte anglický originál zde prostřednictvím pull requestu. Překlady se pak aktualizují automaticky. Viz [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Nesprávné nebo nepřirozené znění, rozbité formátování nebo nepřeložený text v jednom jazyce | Založte issue v projektu [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) a použijte formulář **Zpětná vazba k překladu** . |
| Žádost o přidání nového jazyka | Založte issue v projektu Azure/co-op-translator a použijte formulář **Žádost o podporu jazyka** . Seznam [podporovaných jazyků](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) najdete tam. |
| Kvíz v aplikaci vypadá nesprávně nebo je zastaralý | Upravte anglický originál `etc/quiz-src/questions-en.txt` a uveďte to v pull requestu, aby správce mohl znovu vygenerovat data kvízu. |

## Stažení kurzu bez překladů

Překlady tvoří většinu souborů v tomto repozitáři. Chcete-li ho naklonovat bez nich, použijte řídké checkoutování popsané v části „Podpora více jazyků“ v souboru [README](../README.md).

Děkujeme, že pomáháte všem studentům ve všech jazycích.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->