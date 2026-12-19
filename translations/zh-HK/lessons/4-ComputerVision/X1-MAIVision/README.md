# 選擇性：使用 MAI 圖像模型生成及編輯圖像

> **狀態：已在一個模型上進行即時測試，但有以下限制.** 在 2026-12-11，我們使用 `generate` 及 `edit` 操作、Microsoft Entra ID 登入、大小檢查、圖像預算，以及部署名稱錯誤和請求過多時顯示的錯誤訊息 (429) 測試了一個 MAI 圖像模型的私人測試部署。API 金鑰登入、內容篩選錯誤、重新導向、JPEG 及多圖像編輯，以及大於 1,048,576 像素的圖像大小，則 <strong>並</strong> 未進行即時測試 (只有部分項目曾使用本機模擬伺服器測試)。該測試模型將於 2027-05-01 停用，因此不符合本課程的六個月規則；本實驗不會指定預設模型，也不會推薦任何模型。請參閱 [開始之前](#before-you-start).

這是一個 <strong>選擇性</strong> 的雲端實驗。其餘視覺課程會在你自己的電腦上進行。這個實驗會呼叫雲端模型，因此需要 Azure 帳戶及已部署的模型，而且每張圖像都會產生費用。

## 你將學到的內容

- 如何要求圖像模型從文字 <strong>生成</strong> 圖片。
- 如何要求它 <strong>編輯</strong> 你提供的圖片。
- 如何透過內置圖像預算，控制實驗規模及成本。
- 如何負責任地使用生成的圖像。

## MAI 圖像模型的功能與限制

MAI 圖像模型會接收 **文字和圖像，並輸出圖像**. 它們可以創作及編輯圖片。

它們 <strong>不會</strong> 查看圖片並告訴你圖片中有甚麼。根據我們在 2026-12-11 查閱的 Microsoft Learn 網頁，沒有 MAI 模型能執行圖像分類、物件偵測或分割。因此，本節的分類、偵測及分割課程會維持原樣。了解這些模型的運作方式，正是這些課程的重點。

## 開始之前

### 先檢查模型生命週期

模型的供應情況變化很快。在 **2026-12-11** 我們找到以下資料：

| 模型系列 | Microsoft Learn 的說明 |
|---|---|
| MAI-Image-2.5、2.5-Flash、2.5-Pro | 預覽版， **已於 2026-11-24 停用** |
| MAI-Image-2.6、2.6-Flash | 在 [停用時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 中列為正式推出，停用日期為 **2027-05-01**. 但 [模型頁面](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) 則稱它們為預覽版。Learn 在這方面的說法互相矛盾。 |
| MAI-Image-2.7、2.7-Flash | 預覽版。停用時間表上尚未列出。 |

因此， **撰寫本課程時，沒有任何 MAI 圖像模型同時符合正式推出且距離停用日期仍有充足時間這兩項條件** 。請開啟停用時間表，選取仍可使用的模型，並在本課程提及 `<your-deployment-name>`之處使用其部署名稱。停用時間表才是準則，而不是此表格。

### 費用

每張圖像都會產生費用。我們無法讀取目前價格， (因為 Azure 定價頁面使用指令碼載入價格數字)。開始之前請查看 [Azure 定價頁面](https://azure.microsoft.com/pricing/) 。Microsoft 提供的一個範例列出 $MAI-Image-2.5 每張圖像 0.05，但該模型已停用，因此不要依賴這個價格。

筆記本會使用 **5 張圖像** 並在 **10**. 只有在了解費用的情況下，才更改預算。

### 速率限制

新帳戶可能會遇到較低的限制。Learn 列出 2.6 模型的第 1 層每分鐘 6 個請求，2.5 模型每分鐘 2 個請求，而第 0 層 (免費) 方案的限制為 0。如果你看到「請求過多」錯誤 (HTTP 429，代碼 `RateLimitReached`)，請等待服務在 `retry-after-ms` 標頭 (中以秒數顯示的時間) ，然後再試一次。容量非常低的部署經常會傳回此錯誤，即使只是連續發出單一請求也一樣。程式碼刻意不會替你重試，這樣你就不會因隱藏的重試而付費。429 錯誤不會產生圖像，因此不會計入圖像預算。

即時測試還觀察到另外兩件事：部署名稱錯誤會傳回 HTTP 404，代碼為 `DeploymentNotFound`；而編輯操作傳回的 PNG 大小，不一定與輸入圖像相同 (一張 768 x 768 的輸入圖像，傳回的大小為 1024 x 1024)，因此請讀取結果的大小，不要自行假設。

### 所需項目

- Azure 訂用帳戶及 Microsoft Foundry 資源。
- 已部署的 MAI 圖像模型。部署模型需要 Cognitive Services Contributor 等角色。
- 呼叫模型的權限。我們無法確定 Entra ID 需要哪個資料平面角色，因此請詢問資源擁有者。
- Python 3 (離線測試使用 3.13 執行).

## 設定

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

設定以下環境變數。筆記本會讀取這些變數，而且不會顯示其值。

| 變數 | 用途 |
|---|---|
| `MAI_ENDPOINT` | 你的資源網址，例如 `https://<resource>.services.ai.azure.com` (結尾不應有路徑) |
| `MAI_IMAGE_DEPLOYMENT` | 你為部署指定的名稱。沒有預設值。 |
| `MAI_API_KEY` | 選擇性。如果沒有設定，程式碼會改用 Microsoft Entra ID 登入。 |

**建議使用 Entra ID.** 它會使用你自己的登入資料 (例如在 `az login`) 之後，而且不會有任何機密資料外洩。只有在必須使用金鑰時才使用，並將金鑰保存在環境變數中，切勿將它貼到筆記本或提交至存放庫。

## 執行實驗

開啟 [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) 並逐個儲存格執行。它會：

1. 連線，並在傳送任何內容前檢查你的設定。
2. 生成一張馬克杯的圖像。
3. 編輯該圖像。
4. 使用 Pillow 繪製簡單草圖，並將它轉換成圖片。
5. 比較模糊提示與具體提示。
6. 顯示剩餘預算。

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) 是一個簡單易讀的用戶端。它會在 <strong>傳送</strong> 前檢查圖像大小：每邊至少 768 像素，預設總像素數上限為 1,048,576 (這是有文件記錄的最嚴格限制，因此適用於所有地方)。某些模型容許更大的圖像；MAI Image 2.7 模型卡列出的上限為 4,194,304。若模型容許，你可以傳入較大的 `Limits` 圖像。

如要執行離線測試， (不需要 Azure):

```bash
python -m unittest discover -s tests -v
```

## 負責任地使用圖像

即使有 Microsoft 的安全篩選器，圖像模型仍可能生成有害或不公平的圖片。Learn 將暴力、色情內容、公众人物及商標列為風險範疇。

- <strong>切勿</strong> 未經同意便生成或編輯真人的圖片，亦不要用來模仿他人。
- <strong>切勿</strong> 編輯兒童的照片。系統預設會封鎖未成年人的寫實編輯圖像。
- <strong>切勿</strong> 在提示或輸入圖像中使用敏感個人資料。
- 生成的人物可能反映訓練資料中的偏見。請檢視整組圖像，而非只看一張。
- **表明圖像由 AI 生成** ，並在分享圖像時說明。我們在閱讀的文章中找不到有關內置來源資訊或浮水印中繼資料的說明，因此不要假設檔案本身會標明這一點。

如果篩選器封鎖請求，程式碼會引發 `MAIContentFilterError`。實際錯誤格式並無文件記錄，因此程式碼會檢查錯誤訊息來偵測。這只是最佳推測，請自行判斷。

## 延伸閱讀

- [在 Microsoft Foundry 中部署及使用 MAI 圖像模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [模型停用時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI 範例](https://github.com/microsoft-foundry/microsoft-ai-samples) (請尋找 `mai-image` 資料夾)
- 相關課程： [GAN](../10-GANs/README.md) 及 [多模態網絡](../../X-Extras/X1-MultiModal/README.md)

## 作業

完成 [作業](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->