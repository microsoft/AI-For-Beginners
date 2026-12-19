# 翻譯

AI 初學者的所有翻譯均由 [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) 根據英文原文自動完成。此存放庫中的課程並非由人手翻譯。

## 請勿手動修改

請勿在以下位置建立、編輯、重新命名、移動或刪除檔案：

- `translations/` 和 `translated_images/` 在存放庫根目錄。
- 任何其他名為 `translations`的資料夾，包括 `etc/quiz-app/src/assets/translations/`。該資料夾亦存放英文的已產生測驗資料。
- 任何名稱包含語言代碼的檔案，例如 `README.ja.md`.

翻譯工具會根據英文原文重新產生這些檔案，因此手動修改會被覆寫，而且各種語言的內容會逐漸不一致。任何修改這些檔案的拉取請求都會被關閉，並附上指向本頁的連結。

## 替代做法

| 你發現了 | 請這樣做 |
|---|---|
| 英文課程、筆記本、作業或測驗題目有錯誤 | 在此提交拉取請求，修正英文原文。翻譯會自動更新。請參閱 [CONTRIBUTING.md](../CONTRIBUTING.md). |
| 某種語言中的措辭有誤或不自然、格式錯誤，或文字未翻譯 | 在 [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) 提交問題，並使用 <strong>翻譯意見</strong> 表格。 |
| 要求新增語言 | 在 Azure/co-op-translator 提交問題，並使用 <strong>語言支援要求</strong> 表格。 [支援的語言](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) 已在該處列出。 |
| 測驗應用程式中的測驗內容有誤或已過時 | 編輯英文原文 `etc/quiz-src/questions-en.txt` 並在拉取請求中說明，以便維護人員重新產生測驗資料。 |

## 下載不含翻譯的課程

翻譯佔用了此存放庫中的大部分檔案。若要複製存放庫時不包含這些檔案，請使用「多語言支援」一節所述的 sparse checkout 功能，詳見 [README](../README.md).

感謝你協助所有語言的學習者。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->