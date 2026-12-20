# 為 AI for Beginners 作出貢獻

感謝你幫助新手學習。你可以改進課堂內容、修正筆記本、修復連結，或令解說更清晰。本指南說明如何提出變更，以及審閱者會留意甚麼。AI 程式編碼代理亦應遵循 [AGENTS.md](./AGENTS.md).

## 開始之前

**貢獻者授權協議 (CLA).** 大部分貢獻都需要 CLA，聲明你有權向我們授予使用你貢獻的權利，並確實授予這些權利。詳情請瀏覽 <https://cla.opensource.microsoft.com>。當你開啟拉取要求時，機械人會檢查你是否需要簽署，並告訴你應如何處理。你只需簽署一次，即可適用於所有採用 Microsoft CLA 的儲存庫。

**行為守則.** 本專案遵循 [Microsoft 開源行為守則](./CODE_OF_CONDUCT.md)。如有疑問或關注事項，請電郵至 [opencode@microsoft.com](mailto:opencode@microsoft.com).

**提問及求助.** 請參閱 [SUPPORT.md](./SUPPORT.md)。如要私下報告安全漏洞，請按照 [SECURITY.md](./SECURITY.md) 中的說明處理。請勿為此開啟公開議題。

## 翻譯會自動產生

> **請勿編輯已翻譯的檔案.** 所有翻譯均由以下工具根據英文原文自動完成： [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) 。我們不接受對翻譯作手動修改，而且翻譯工具會覆寫這些修改。

- 請勿在 `translations/`, `translated_images/` 或任何其他名為 `translations`.
- 的資料夾中新增、編輯、重新命名或刪除任何內容。要修正每種語言都會出現的錯誤，請修改此儲存庫中的英文檔案。翻譯會自動更新。
- 如要報告只影響一種語言的問題，例如措辭錯誤、格式損壞或文字未翻譯，或要求新增語言，請在 [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- 中開啟議題。修改已翻譯檔案的拉取要求會被關閉，並附上指向本節的連結。

更多詳情請參閱 [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## 可以貢獻甚麼

有幫助的貢獻包括：

- 修正錯別字、文法錯誤，以及失效或已移動的連結。
- 修復因程式庫變更、模型停用或資料集移動而無法執行的程式碼。
- 更清晰地解釋概念，或加入替代文字、描述性連結文字及圖片說明。
- 從以下位置的「徵求貢獻」清單中選擇一個主題： [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

如要製作新課堂或專案、新增依賴項或工具、修改網站、建置流程或 CI，或重寫多個課堂內容，請先開啟議題並等候維護者回覆，再開始工作。

## 指引

### 保持精簡，並說明原因

每個拉取要求只作一項合乎邏輯的變更。請說明變更內容及原因 (例如「連結回傳 404」、「筆記本無法在目前版本的 Keras 上執行」)。審閱者會先閱讀說明。請連結相關議題。

### 確保程式碼可執行

請在全新環境中由頭到尾執行你修改過的每個筆記本或指令碼，並在拉取要求中說明執行了甚麼。請使用 Python 3.11 或 3.12 (請參閱 [troubleshoot.md](./troubleshoot.md))）。請為每項檢查標示 `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` 或 `NOT RUN`，並註明指令及環境；不要把簡單測試說成完整測試。 [AGENTS.md](./AGENTS.md) 會定義這些標示，而 [etc/notebook-tests](./etc/notebook-tests/README.md) 則可執行筆記本並儲存證明。

### 使用目前受支援的模型

範例、練習或實驗要求學習者使用的模型，不得已棄用、停用、過時或處於預覽階段。理想情況下，模型已公布的可用期限至少還有六個月。

如發現已棄用的模型，請將其替換。然後重新執行並修正所有使用該模型的程式碼範例及練習，並更新提及該模型的文字、輸出、螢幕截圖及測驗題目。請執行 [model preflight](./etc/model-preflight/README.md) ，並將其記錄貼到拉取要求中。對模型的歷史性提及，例如「GPT-3 於 2020 年推出」，則保留原有名稱。完整規則載於 [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### 固定並同步依賴項

將套件版本固定為公開套件登錄中的確切版本 (PyPI 和 npm)。請保持 `requirements.txt` 和 `.devcontainer/requirements.txt` 一致。Binder 有自己的 `binder/requirements.txt`。請在拉取要求中說明任何新增的依賴項，並且絕不可提交憑證或私有套件來源網址。

### 測驗

請編輯英文測驗原始檔 `etc/quiz-src/questions-en.txt`。請勿編輯 `etc/quiz-app/src/assets/translations/`中的自動產生 JSON。請在拉取要求中說明測驗原始檔已變更，以便維護者重新產生 JSON。修改測驗應用程式前，請先執行 `npm run lint` （位於 `etc/quiz-app`.

### 連結、圖片及無障礙設計

在儲存庫內使用相對連結及描述性連結文字。請檢查新增或保留的每個連結是否仍然有效。為每張圖片提供描述其內容的替代文字。

### 不得包含機密或個人資料

請勿提交金鑰、權杖、端點、個人資料或私有套件來源網址，並檢查筆記本輸出中是否也包含這些資料。

## 拉取要求檢查清單

以下 [拉取要求範本](./.github/PULL_REQUEST_TEMPLATE.md) 亦有相同清單。

- [ ] 只作一項合乎邏輯的變更，並在說明中交代原因。
- [ ] 只修改英文檔案。不得修改 `translations/`, `translated_images/` 或任何其他名為 `translations`.
- [ ] 我已執行修改過的每個筆記本或指令碼，並說明哪些已執行、哪些未執行。
- [ ] 修改範例中的所有模型均為目前版本。如有替換模型，我已重新執行所有使用該模型的內容，並附上預檢記錄。
- [ ] 連結均有效，圖片均有替代文字。
- [ ] 依賴項已固定版本，兩個 requirements 檔案內容一致。
- [ ] 沒有機密資料、端點或個人資料。
- [ ] 如學習者會留意到這項變更，我已在 [changelog.md](./changelog.md) 中加入一行。

## 編輯範圍及第三方產品

本課程教授概念，而非產品。當工具、程式庫、模型或服務有助學習者理解概念或完成練習時，課堂會提及該項目，並連結至官方文件。除非維護者已在議題中事先同意，否則推廣課堂不需要的產品、服務、課程、電子報或個人專案的拉取要求均不在本課程範圍內。請勿加入聯盟行銷或追蹤連結。

## 審閱及自動化檢查

每個拉取要求都會由維護者審閱。自動化檢查包括 CodeQL、筆記本安全掃描，以及測驗應用程式的安全性和瀏覽器測試。Dependabot 會提出依賴項更新。修改 `.github/`以及 `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` 和 `CODE_OF_CONDUCT.md`的內容，一律需要維護者審閱。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->