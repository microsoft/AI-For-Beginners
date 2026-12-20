# Detekce pohybu pomocí optického toku

Laboratorní úloha z [kurikula AI for Beginners](https://aka.ms/ai-beginners).

## Úloha

Zvažte [toto video](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4), ve kterém se dlaň člověka pohybuje doleva/doprava/nahoru/a dolů na stabilním pozadí.

<img src="../../../../../../translated_images/cs/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

**Vaším cílem** by bylo pomocí optického toku určit, které části videa obsahují pohyby nahoru/dolů/doleva/doprava.

**Náročnějším cílem** by bylo skutečně sledovat dlaň/a pohyb prstů pomocí odstínu pleti, jak je popsáno [v tomto blogovém příspěvku](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) nebo [zde.](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## Úvodní notebook

Laboratorní úlohu začněte otevřením [MovementDetection.ipynb](MovementDetection.ipynb)

## Shrnutí

Někdy lze i poměrně složité úlohy, jako je detekce pohybu nebo konečků prstů, vyřešit čistě pomocí počítačového vidění. Proto je velmi užitečné vědět, co dokážou knihovny jako OpenCV.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->