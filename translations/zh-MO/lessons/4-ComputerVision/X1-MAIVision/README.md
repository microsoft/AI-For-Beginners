# 可選：使用 MAI 圖像模型生成及編輯圖像

> **狀態：已在一個模型上進行即時測試，但有所限制.** 在 2026-12-11，我們把 `generate` 及 `edit` 操作、Microsoft Entra ID 登入、尺寸檢查、圖像預算，以及部署名稱錯誤和請求過多時的錯誤訊息 (429) 放到一個 MAI 圖像模型的私人測試部署上進行測試。API 金鑰登入、內容篩選器錯誤、重新導向、JPEG 和多圖像編輯，以及超過 1,048,576 像素的尺寸，均 <strong>沒有</strong> 進行即時測試 (其中只有部分在本機模擬伺服器上進行測試)。該測試模型將於 2027-05-01 退役，因此不符合本課程的六個月規則；本實驗不指定預設模型，也不作推薦。請參閱 [開始之前](#before-you-start).

這是一個 <strong>可選的</strong> 雲端實驗。其餘視覺課程均在你自己的電腦上執行。本實驗會呼叫一個位於雲端的模型，因此需要 Azure 帳戶和已部署的模型，而且每張圖像都會產生費用。

## 你將學到甚麼

- 如何要求圖像模型根據文字 <strong>生成</strong> 圖片。
- 如何要求它 <strong>編輯</strong> 你提供的圖片。
- 如何使用內置圖像預算，讓實驗規模精簡且費用低廉。
- 如何負責任地使用生成的圖像。

## MAI 圖像模型能做和不能做的事

MAI 圖像模型會接收 **文字和圖像，並輸出圖像**. 它們可以建立和編輯圖片。

它們 <strong>不會</strong> 查看圖片並告訴你其中有甚麼。根據我們在 2026-12-11 查閱的 Microsoft Learn 頁面，沒有任何 MAI 模型能進行圖像分類、物件偵測或分割。因此，本部分的分類、偵測和分割課程維持原樣。這些課程的重點正是學習這些模型如何運作。

## 開始之前

### 先查看模型生命週期

模型供應情況變化很快。在 **2026-12-11** 我們發現以下資料：

| 模型系列 | Microsoft Learn 所述內容 |
|---|---|
| MAI-Image-2.5、2.5-Flash、2.5-Pro | 預覽版， **已於 2026-11-24 退役** |
| MAI-Image-2.6、2.6-Flash | 在 [退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 上列為正式推出（GA），退役日期為 **2027-05-01**. 而 [模型頁面](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) 則稱它們為預覽版。Learn 在這方面的說法互相矛盾。 |
| MAI-Image-2.7、2.7-Flash | 預覽版。目前尚未列入退役時間表。 |

因此， **撰寫本課程時，沒有 MAI 圖像模型同時符合正式推出且距離退役仍有充足時間的條件** 請打開退役時間表，選擇仍可使用的模型，並在本課程提到 `<your-deployment-name>`的位置填上該模型的部署名稱。時間表才是準則，並非此表格。

### 費用

每張圖像都會產生費用。我們無法讀取目前的價格，因為 (Azure 價格頁面使用指令碼載入數值)。開始之前，請查看 [Azure 價格頁面](https://azure.microsoft.com/pricing/) 。Microsoft 曾列出 $MAI-Image-2.5 每張圖像 0.05 的價格，但該模型已退役，因此請勿依賴此價格。

筆記本使用 **5 張圖像** 並在達到 **10**. 只有在你了解費用的情況下，才更改預算。

### 速率限制

新帳戶可能會遇到較低的限制。Learn 列出的 2.6 模型第 1 層限制為每分鐘 6 個請求，2.5 模型為每分鐘 2 個請求，而第 0 層 (免費) 限制為 0。如果你遇到「請求過多」錯誤 (HTTP 429，代碼 `RateLimitReached`)，請等待服務在 `retry-after-ms` 標頭 (（訊息會以秒為單位顯示等待時間）) 中指定的時間，然後再試一次。容量非常小的部署經常會傳回此錯誤，即使只是連續發出單一請求亦然。程式碼刻意不會自動重試，以免你為不知情的重試付費。429 錯誤不會產生圖像，因此不計入圖像預算。

即時測試還發現另外兩件事：部署名稱錯誤會傳回 HTTP 404，代碼為 `DeploymentNotFound`；編輯操作傳回的 PNG 尺寸則不一定與輸入圖像相同 (例如，輸入尺寸為 768 x 768，傳回的圖像尺寸是 1024 x 1024)，因此請讀取結果的尺寸，不要自行假設。

### 所需項目

- Azure 訂用帳戶及 Microsoft Foundry 資源。
- 已部署的 MAI 圖像模型。部署模型需要 Cognitive Services Contributor 等角色。
- 呼叫模型的權限。我們未能找到 Entra ID 所需的資料平面角色，請向資源擁有人查詢。
- Python 3 (離線測試使用 3.13 執行).

## 設定

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

設定以下環境變數。筆記本會讀取這些變數，但不會顯示其值。

| 變數 | 含義 |
|---|---|
| `MAI_ENDPOINT` | 你的資源網址，例如 `https://<resource>.services.ai.azure.com` (結尾不帶路徑) |
| `MAI_IMAGE_DEPLOYMENT` | 你為部署設定的名稱。沒有預設值。 |
| `MAI_API_KEY` | 可選。如果未設定，程式碼會改用 Microsoft Entra ID 登入。 |

**優先使用 Entra ID.** 它會使用你自己的登入資料 (例如在 `az login`) 之後，而且不會有需要外洩的密碼。只有在不得已時才使用金鑰，並將其存放在環境變數中；切勿將金鑰貼到筆記本或提交到版本控制。

## 執行實驗

開啟 [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) 並逐個儲存格執行。它會：

1. 連線，並在傳送任何內容前檢查你的設定。
2. 生成一張馬克杯圖像。
3. 編輯該圖像。
4. 使用 Pillow 繪製簡單草圖，並將其轉換成圖片。
5. 比較含糊的提示與具體的提示。
6. 顯示剩餘預算。

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) 是一個可供閱讀的小型用戶端。它會在 <strong>傳送</strong> 之前檢查圖像尺寸：預設要求每邊至少 768 像素，總計最多 1,048,576 像素 (這是文件記載中最嚴格的限制，因此適用於所有情況)。部分模型容許更大的尺寸；MAI Image 2.7 模型卡列出的上限為 4,194,304。若模型容許，你可以傳入較大的 `Limits` 圖像尺寸。

若要執行離線測試 (無需 Azure):

```bash
python -m unittest discover -s tests -v
```

## 負責任地使用圖像

即使有 Microsoft 的安全篩選器，圖像模型仍可能生成有害或不公平的圖片。Learn 將暴力、色情內容、知名人士及商標列為風險範疇。

- <strong>不要</strong> 未經同意生成或編輯真人的圖片，也不要用來模仿他人。
- <strong>不要</strong> 編輯兒童的照片。系統預設會封鎖未成年人的寫實編輯圖像。
- <strong>不要</strong> 將敏感個人資料用作提示或輸入圖像。
- 生成的人物可能反映訓練資料中的偏見。請檢視整組圖像，而非只看一張。
- **說明圖像由 AI 生成** 分享圖像時，請註明它由 AI 生成。我們在閱讀的文章中找不到內置來源資訊或浮水印中繼資料的說明，因此不要假設檔案本身會標示這一點。

如果請求被篩選器封鎖，程式碼會引發 `MAIContentFilterError`。實際的錯誤格式並無文件記載，因此程式碼會透過檢查訊息來偵測。這只是最佳推測，請審慎看待。

## 延伸閱讀

- [在 Microsoft Foundry 部署及使用 MAI 圖像模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI 範例](https://github.com/microsoft-foundry/microsoft-ai-samples) (搜尋 `mai-image` 資料夾)
- 相關課程： [GAN](../10-GANs/README.md) 和 [多模態網絡](../../X-Extras/X1-MultiModal/README.md)

## 作業

完成 [作業](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->