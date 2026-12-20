# Klasifikace s více třídami pomocí perceptronu

Laboratorní úloha z [Učební osnovy AI pro začátečníky](https://github.com/microsoft/ai-for-beginners).

## Úkol

Pomocí kódu, který jsme v této lekci vytvořili pro binární klasifikaci ručně psaných číslic MNIST, vytvořte klasifikátor s více třídami, který dokáže rozpoznat libovolnou číslici. Vypočítejte přesnost klasifikace na trénovací a testovací datové sadě a vypište matici záměn.

## Nápověda

1. Pro každou číslici vytvořte datovou sadu pro binární klasifikátor „tato číslice versus všechny ostatní číslice“.
1. Natrénujte 10 různých perceptronů pro binární klasifikaci (jeden pro každou číslici)
1. Definujte funkci, která klasifikuje vstupní číslici

> **Nápověda**: Pokud zkombinujeme váhy všech 10 perceptronů do jedné matice, měli bychom být schopni aplikovat všech 10 perceptronů na vstupní číslice jediným násobením matic. Nejpravděpodobnější číslici pak lze určit pouhým použitím `argmax` operace na výstupu.

## Spuštění notebooku

Laboratorní úlohu začněte otevřením [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->