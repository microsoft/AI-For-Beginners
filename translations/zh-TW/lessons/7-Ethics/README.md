# 合乎倫理且負責任的 AI

你即將完成本課程，希望到目前為止，你已清楚了解 AI 是以多種形式化數學方法為基礎，這些方法能協助我們找出資料中的關聯，並訓練模型重現人類行為的某些面向。在現今這個歷史時刻，我們認為 AI 是一項非常強大的工具，可用來從資料中擷取模式，並運用這些模式解決新的問題。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

然而，在科幻作品中，我們常看到 AI 對人類構成威脅的故事。這些故事通常圍繞著某種 AI 反叛，AI 決定與人類對抗。這暗示 AI 具有某種情緒，或能做出開發者意想不到的決定。

真正的風險通常更為平凡。本課程中的許多模型會運用數值計算來學習模式，其他 AI 系統則會使用符號規則。無論是哪一種，都可能因為遭到濫用，或是因為錯誤與設計選擇而造成傷害，即使沒有人有意為之也是如此。

## 負責任 AI 的原則

為了避免意外或蓄意濫用 AI，Microsoft 提出了重要的 [負責任 AI 的原則](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste)。這六項原則是：

* <strong>公平性</strong>: AI 系統應公平對待所有人。使用過去招募決策訓練的招募模型，可能會重蹈過去歧視的覆轍。請檢查訓練資料，以及不同群體的結果，並讓受影響的人參與其中。僅平衡資料並不能讓系統變得公平。
* <strong>可靠性與安全性</strong>: AI 系統應可靠且安全地運作。模型會出錯，而且面對與測試資料不同的資料時，可能會有不同的表現。請在模型實際使用的情境中進行測試，思考模型可能如何失效，並根據可能造成的傷害加入相應的防護措施。模型的分數不一定代表真實機率：模型聲稱「有 90% 的把握」時，實際答對的比例可能不到 90%。
* <strong>隱私權與安全性</strong>: AI 系統應具備安全性並尊重隱私權。模型可能會記住部分訓練資料，並在之後洩露這些資料。請只收集所需的敏感資料、控管資料存取權限，並在系統的整個生命週期中檢視風險。使用資料訓練模型，並不會讓那些資料變得私密。
* <strong>包容性</strong>: AI 系統應賦能所有人並讓每個人都能參與，不論其背景為何。設計及測試系統時，請讓具有不同需求與背景的人參與其中，包括身心障礙者。請確認系統具備無障礙設計，且對於在資料中較少出現的群體也能良好運作。
* <strong>透明度</strong>: AI 系統應易於理解。請告知人們何時使用 AI、AI 的用途，以及 AI 的限制。可解釋模型是指人們能夠說明其決策的模型。這有助於理解，但光憑這一點，無法證明系統安全或公平。
* <strong>問責制</strong>: 人們應對 AI 系統負起責任。請明確指定哪些人員與組織負責做出決策、監控系統及解決問題。只有當這些人有權質疑或更正結果時，人類監督才會有效。在工作流程中加入一個人並不足夠。

## 負責任 AI 工具

Microsoft 開發了 [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) 其中包含一組工具：

* 可解釋性儀表板 (InterpretML)
* 公平性儀表板 (FairLearn)
* 錯誤分析儀表板
* Responsible AI 儀表板，內含

   - EconML－因果分析工具，著重於假設情境問題
   - DiCE－反事實分析工具，可讓你查看需要變更哪些特徵，才能影響模型的決策

如需進一步了解 AI 倫理，請參閱 [本課程](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) Machine Learning Curriculum 中的這一課，其中包含作業。

## 複習與自學

請完成這個 [Learn 模組](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) 以進一步了解負責任 AI。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->