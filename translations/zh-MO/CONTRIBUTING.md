# 為初學者的 AI 作出貢獻

感謝你幫助初學者。你可以改善課程、修正筆記簿、修復連結，或令解說更清晰。本指南說明如何提出變更，以及審閱者會留意甚麼。AI 編碼代理亦應遵循 [AGENTS.md](./AGENTS.md).

## 開始之前

**貢獻者授權協議 (CLA).** 大部分貢獻都需要簽署 CLA，表明你有權將貢獻的使用權授予我們，並且確實授予我們相關權利。詳情請瀏覽 <https://cla.opensource.microsoft.com>。當你開啟合併要求時，機械人會檢查你是否需要簽署，並告訴你該怎樣做。你只需為所有採用 Microsoft CLA 的儲存庫簽署一次。

**行為守則.** 本專案遵循 [Microsoft 開源行為守則](./CODE_OF_CONDUCT.md)。如有疑問或疑慮，請電郵至 [opencode@microsoft.com](mailto:opencode@microsoft.com).

**問題及協助.** 請參閱 [SUPPORT.md](./SUPPORT.md)。如要私下報告安全漏洞，請按照 [SECURITY.md](./SECURITY.md) 中的說明處理。請勿公開提交相關問題。

## 翻譯會自動產生

> **請勿編輯已翻譯的檔案.** 所有翻譯均由 [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) 根據英文原文自動完成。不接受對翻譯作手動修改，而且翻譯工具會覆寫這些修改。

- 請勿新增、編輯、重新命名或刪除 `translations/`, `translated_images/` 或任何其他名稱為 `translations`.
- 的資料夾中的任何內容。如要修正所有語言都會出現的錯誤，請修改此儲存庫中的英文檔案。翻譯會自動更新。
- 如要回報某種語言中的問題，例如措辭錯誤、格式損壞或文字未翻譯，或要求新增語言，請在 [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- 中提交問題。修改已翻譯檔案的合併要求會被關閉，並附上指向本節的說明。

詳情請參閱 [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## 可貢獻的內容

適合貢獻的內容：

- 修正錯別字、文法，以及損壞或已移動的連結。
- 修復因程式庫變更、模型停用或資料集移動而無法執行的程式碼。
- 更清晰地解釋概念，或加入替代文字、描述性連結文字及說明文字。
- 從 [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

中的「尋求貢獻」清單選擇一個主題。

## 指引

### 保持精簡並說明原因

每個合併要求只作出一項合乎邏輯的變更。說明變更內容及原因 (例如「連結回傳 404」、「筆記簿無法在目前的 Keras 上執行」)。審閱者會先閱讀說明。請連結相關問題。

### 確保程式碼可以執行

在全新環境中，從頭到尾執行每個已修改的筆記簿或指令碼，並在合併要求中說明你執行了甚麼。請使用 Python 3.11 或 3.12 (請參閱 [troubleshoot.md](./troubleshoot.md))。為每項檢查標明 `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` 或 `NOT RUN`，並註明指令及環境；不要把冒煙測試當成完整測試。 [AGENTS.md](./AGENTS.md) 會定義標籤，而 [etc/notebook-tests](./etc/notebook-tests/README.md) 可以執行筆記簿並儲存證據。

### 使用目前受支援的模型

範例、練習或實驗要求學員使用的所有模型，均不得已棄用、停用、列為舊版或仍處於預覽階段。理想情況下，模型已公布可用的時間至少還有六個月。

如發現已棄用的模型，請將其替換。然後重新執行並修正所有使用該模型的程式碼範例及練習，並更新提及該模型的文字、輸出、螢幕截圖及測驗題目。請執行 [model preflight](./etc/model-preflight/README.md) ，並將其記錄貼到合併要求中。若提及內容屬於歷史記錄，例如「GPT-3 於 2020 年推出」，則保留原有名稱。完整規則載於 [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### 鎖定並同步相依項目

將套件版本鎖定為公開套件登錄中的確切版本 (PyPI 及 npm)。請確保 `requirements.txt` 及 `.devcontainer/requirements.txt` 保持一致。Binder 有自己的 `binder/requirements.txt`。在合併要求中解釋任何新增的相依項目，並且絕不要提交憑證或私人套件來源網址。

### 測驗

編輯英文測驗原始檔 `etc/quiz-src/questions-en.txt`。請勿編輯在 `etc/quiz-app/src/assets/translations/`中產生的 JSON。請在合併要求中說明測驗原始檔已變更，讓維護人員可以重新產生 JSON。修改測驗應用程式之前，請先執行 `npm run lint` ，位置在 `etc/quiz-app`.

### 連結、圖片及無障礙功能

在儲存庫內使用相對連結及描述性連結文字。檢查新增或保留的每個連結仍然有效。為每張圖片加入說明其內容的替代文字。

### 不得包含機密資料或個人資料

請勿提交金鑰、權杖、端點、個人資料或私人套件來源網址，並檢查筆記簿輸出也不含這些內容。

## 合併要求檢查清單

此處的 [合併要求範本](./.github/PULL_REQUEST_TEMPLATE.md) 載有相同清單。

- [ ] 只作出一項合乎邏輯的變更，並在說明中交代原因。
- [ ] 只修改英文檔案。不得修改 `translations/`, `translated_images/` 或任何其他名稱為 `translations`.
- [ ] 的資料夾中的內容。我已執行所有修改過的筆記簿或指令碼，並說明執行了甚麼及沒有執行甚麼。
- [ ] 已修改範例中的所有模型均為目前版本。如有替換模型，我已重新執行所有使用該模型的內容，並附上 preflight 記錄。
- [ ] 連結有效，圖片均有替代文字。
- [ ] 相依項目均已鎖定版本，而且兩個 requirements 檔案內容一致。
- [ ] 不含機密資料、端點或個人資料。
- [ ] 如學員會留意到這項變更，我已在 [changelog.md](./changelog.md) 中加入一行。

## 編輯範圍及第三方產品

本課程教授的是概念，而非產品。當工具、程式庫、模型或服務有助學員理解概念或完成練習時，課程才會提及該項目，並連結至官方文件。除非維護人員事先在問題中同意，否則推廣課程不需要的產品、服務、課程、電子報或個人專案的合併要求均不在範圍內。請勿加入聯盟行銷或追蹤連結。

## 審閱及自動檢查

維護人員會審閱每個合併要求。自動檢查包括 CodeQL、筆記簿安全掃描，以及測驗應用程式的安全性和瀏覽器測試。Dependabot 會提出相依項目更新。在 `.github/`中的變更，以及對 `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` 及 `CODE_OF_CONDUCT.md`的變更，一律需要維護人員審閱。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->