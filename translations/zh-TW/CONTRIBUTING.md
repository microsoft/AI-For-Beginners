# 為初學者貢獻 AI 教材

感謝您協助初學者學習。您可以改進課程、修正筆記本、修復連結，或讓說明更清楚。本指南說明如何提出變更，以及審查者會檢視哪些內容。AI 程式碼代理也應遵循 [AGENTS.md](./AGENTS.md).

## 開始之前

**貢獻者授權協議 (CLA).** 大多數貢獻都需要簽署 CLA，聲明您有權授予我們使用您貢獻的權利，並確實授予我們這些權利。如需詳細資訊，請造訪 <https://cla.opensource.microsoft.com>。當您開啟提取要求時，機器人會檢查您是否需要簽署，並告訴您該怎麼做。您只需簽署一次，即可適用於所有採用 Microsoft CLA 的存放庫。

**行為準則.** 本專案遵循 [Microsoft 開放原始碼行為準則](./CODE_OF_CONDUCT.md)。如有疑問或疑慮，請寄信至 [opencode@microsoft.com](mailto:opencode@microsoft.com).

**問題與協助.** 請參閱 [SUPPORT.md](./SUPPORT.md)。如需私下回報安全漏洞，請依照 [SECURITY.md](./SECURITY.md) 中的說明辦理。請勿公開建立議題回報安全漏洞。

## 翻譯會自動產生

> **請勿編輯已翻譯的檔案.** 所有翻譯皆由 [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) 根據英文原文自動完成。不接受手動修改翻譯，且翻譯工具會覆寫這些修改。

- 請勿在 `translations/`, `translated_images/` 或任何其他名稱中含有 `translations`.
- 的資料夾中新增、編輯、重新命名或刪除任何內容
- 如果每種語言都出現相同錯誤，請修正此存放庫中的英文檔案。翻譯會自動更新。 [如果要回報單一語言中的問題，例如措辭錯誤、格式損毀或文字未翻譯，或要申請新增語言，請在/Azure](https://github.com/Azure/co-op-translator/issues/new/choose).
- co-op-translator

中建立議題。變更翻譯檔案的提取要求將會被關閉，並附上指向本節的連結。 [更多詳細資訊請參閱/etc](./etc/TRANSLATIONS.md).

## TRANSLATIONS.md

可貢獻的內容

- 適合貢獻的內容：
- 修正錯字、文法，以及失效或移動過的連結。
- 修復因程式庫變更、模型退役或資料集移動而無法執行的程式碼。
- 更清楚地說明概念，或新增替代文字、描述性連結文字和圖片說明。 [從「徵求貢獻」清單中選擇一個主題來處理，清單位於/etc](./etc/CONTRIBUTING.md).

CONTRIBUTING.md

## 開始處理新課程或專案、新增相依性或工具、變更網站、建置流程或 CI，或大幅改寫多個課程之前，請先建立議題並等待維護者回覆。

### 準則

保持變更精簡，並說明原因 (每個提取要求只處理一項合乎邏輯的變更。請說明變更內容及原因，例如)「連結回傳 404」、「筆記本無法在目前的 Keras 版本上執行」

### 。審查者會先閱讀說明。請連結相關議題。

確保程式碼能執行 (請在全新環境中從頭到尾執行每個有變更的筆記本或指令碼，並在提取要求中說明您執行了哪些內容。請使用 Python 3.11 或 3.12 [請參閱](./troubleshoot.md))troubleshoot.md `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` 。為每項檢查 `NOT RUN`或 [加上標籤](./AGENTS.md) ，註明命令和環境，且不要將冒煙測試說成完整執行。 [AGENTS.md/定義了這些標籤，而](./etc/notebook-tests/README.md) etc

### notebook-tests

可以執行筆記本並儲存證明。

使用目前受支援的模型 [範例、練習或實驗要求學習者使用的每個模型，都不得已棄用、退役、屬於舊版或仍處於預覽階段。理想情況下，模型的已公告供應期間至少還有六個月。](./etc/model-preflight/README.md) 如果發現已棄用的模型，請予以替換。接著重新執行並修正所有使用該模型的程式碼範例和練習，並更新提及該模型的文字、輸出、螢幕擷圖和測驗題目。請執行 [模型預檢](./AGENTS.md#models-must-be-current-and-supported).

### ，並將其記錄貼到提取要求中。屬於歷史敘述的提及，例如「GPT-3 於 2020 年問世」，則保留原名稱。完整規則請參閱

AGENTS.md (鎖定並同步相依性)將套件鎖定為公開套件登錄檔中的確切版本 `requirements.txt` PyPI 和 npm `.devcontainer/requirements.txt` 。請確保 `binder/requirements.txt`與

### 完全一致。Binder 有自己的

。請在提取要求中說明任何新增相依性，且絕不要提交認證資訊或私人套件來源 URL。 `etc/quiz-src/questions-en.txt`測驗 `etc/quiz-app/src/assets/translations/`編輯英文測驗原始檔 `npm run lint` 。請勿編輯 `etc/quiz-app`.

### 中的產生式 JSON。請在提取要求中說明已變更測驗原始檔，讓維護者可以重新產生 JSON。變更測驗應用程式之前，請先執行

於

### 連結、圖片與無障礙功能

在存放庫內使用相對連結和描述性連結文字。請確認新增或保留的每個連結都仍可正常連線。為每張圖片加上說明其內容的替代文字。

## 不得包含機密或個人資料

請勿提交金鑰、權杖、端點、個人資料或私人套件來源 URL，並確認筆記本輸出也未包含這些資訊。 [提取要求檢查清單](./.github/PULL_REQUEST_TEMPLATE.md) 提取要求範本

- [ ] 包含相同的清單。
- [ ] 僅修改英文檔案。不得變更 `translations/`, `translated_images/` 或任何其他名稱中含有 `translations`.
- [ ] 的資料夾內容
- [ ] 我已執行所有變更過的筆記本或指令碼，並說明哪些內容有執行、哪些沒有。
- [ ] 變更範例中的所有模型都是目前版本。若我替換了模型，已重新執行所有使用該模型的內容，並附上預檢記錄。
- [ ] 連結均可正常使用，且圖片都有替代文字。
- [ ] 相依性均已鎖定，且兩個 requirements 檔案相符。
- [ ] 沒有機密、端點或個人資料。 [我已在](./changelog.md) changelog.md

## 中新增一行（如果學習者會注意到這項變更）。

編輯範圍與第三方產品

## 本課程教授的是概念，而非產品。當工具、程式庫、模型或服務有助於學習者理解概念或完成練習時，課程才會提及，並連結至官方文件。若課程不需要某項產品、服務、課程、電子報或個人專案，則宣傳這些項目的提取要求不在本課程範圍內，除非維護者已先在議題中同意。請勿新增聯盟行銷連結或追蹤連結。

審查與自動化檢查 `.github/`維護者會審查每個提取要求。自動化檢查包括 CodeQL、筆記本安全掃描，以及測驗應用程式的安全性和瀏覽器測試。Dependabot 會提出相依性更新。對 `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` 以及 `CODE_OF_CONDUCT.md`的變更，一律須由維護者審查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->