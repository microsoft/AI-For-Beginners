# 合乎道德及負責任的 AI

你快要完成本課程了，希望到目前為止，你已清楚明白 AI 建基於多種正式的數學方法，這些方法讓我們能找出數據中的關係，並訓練模型複製人類行為的某些方面。在現今的歷史階段，我們認為 AI 是一種非常強大的工具，可以從數據中提取模式，並運用這些模式解決新問題。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

然而，在科幻作品中，我們經常看到 AI 對人類構成威脅的故事。這些故事通常圍繞某種 AI 反叛事件展開，當中 AI 決定與人類對抗。這意味著 AI 具有某種情緒，或能作出開發者意料之外的決定。

現實中的風險則較為平常。本課程中的許多模型透過數值運算來學習模式，而其他 AI 系統則使用符號規則。無論是哪一種，都可能因遭到濫用，或因失誤及設計選擇而造成傷害，即使沒有人有意造成傷害。

## 負責任 AI 的原則

為避免意外或蓄意濫用 AI，Microsoft 列出了重要的 [負責任 AI 的原則](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste)。六項原則如下：

* <strong>公平</strong>: AI 系統應公平對待所有人。以過往招聘決定為訓練資料的招聘模型，可能會重複過往的歧視。請檢查訓練數據，以及不同群體的結果，並讓受影響的人士參與其中。單靠平衡數據，並不能令系統變得公平。
* <strong>可靠性與安全性</strong>: AI 系統應可靠而安全地運作。模型會出錯，而且在與測試數據不同的數據上，行為可能會有所不同。請在模型實際使用的環境中進行測試，並思考模型可能如何失效，以及加入與潛在傷害相稱的防護措施。模型的分數並不一定是真實的概率：模型表示「有 90% 把握」，實際正確率可能不到 90%。
* <strong>私隱與安全</strong>: AI 系統應安全可靠，並尊重私隱。模型可能會記住部分訓練數據，並在日後洩露這些資料。只收集所需的敏感數據，控制誰人可以存取，並檢視系統整個生命週期的風險。以數據訓練模型，並不會令該數據變成私隱資料。
* <strong>包容性</strong>: AI 系統應讓所有人受惠，並讓所有人參與其中，不論其背景如何。在設計和測試系統時，應讓有不同需要和背景的人士參與，包括殘疾人士。請檢查系統是否方便使用，以及是否能為在數據中較少出現的群體妥善運作。
* <strong>透明度</strong>: AI 系統應易於理解。請告知人們何時使用 AI、用途為何，以及其限制。一個可解釋的模型，其決策是人們能夠解釋的。這有助理解，但單憑這點並不能證明系統安全或公平。
* <strong>問責</strong>: 人們應對 AI 系統負責。請決定哪些人和機構須為決策、監察及解決問題負責。只有當相關人士有權質疑或更正結果時，人類監督才會有效。在工作流程中加入一個人，並不足夠。

## 負責任 AI 工具

Microsoft 開發了 [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) ，內含一系列工具：

* 可解釋性儀表板 (InterpretML)
* 公平性儀表板 (FairLearn)
* 錯誤分析儀表板
* 負責任 AI 儀表板，包括

   - EconML — 因果分析工具，專注於假設情境問題
   - DiCE — 反事實分析工具，讓你查看需要更改哪些特徵，才能影響模型的決策

如欲了解更多 AI 倫理的資訊，請瀏覽 [本課](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) Machine Learning Curriculum 上的課程，其中包括作業。

## 複習及自學

修讀這個 [Learn 模組](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) 以進一步了解負責任 AI。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->