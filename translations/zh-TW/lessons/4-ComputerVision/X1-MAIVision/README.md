# 選用：使用 MAI 圖像模型產生及編輯圖像

> **狀態：已在一個模型上實際測試，但有所限制.** 在 2026-12-11，我們將 `generate` 和 `edit` 操作、Microsoft Entra ID 登入、尺寸檢查、圖像預算，以及部署名稱錯誤和要求過多時顯示的錯誤訊息， (429) 與一個 MAI 圖像模型的私人測試部署進行了實際測試。API 金鑰登入、內容篩選器錯誤、重新導向、JPEG 和多圖像編輯，以及超過 1,048,576 像素的尺寸， <strong>都沒有</strong> 進行實際測試 (其中只有部分項目在本機模擬伺服器上測試)。該測試模型將於 2027-05-01 退役，因此不符合本課程的六個月規則；本實驗不指定預設模型，也不推薦任何模型。請參閱 [開始之前](#before-you-start).

這是一個 <strong>選用的</strong> 雲端實驗。其餘的視覺課程都在你自己的電腦上執行。本實驗會呼叫雲端中的模型，因此需要 Azure 帳戶和已部署的模型，而且每張圖像都會產生費用。

## 你將學到什麼

- 如何要求圖像模型根據文字 <strong>產生</strong> 圖片。
- 如何要求它 <strong>編輯</strong> 你提供的圖片。
- 如何使用內建的圖像預算，讓實驗保持精簡且費用低廉。
- 如何負責任地使用生成的圖像。

## MAI 圖像模型能做什麼與不能做什麼

MAI 圖像模型會接收 **文字和圖像，並輸出圖像**. 它們能建立和編輯圖片。

它們 <strong>不會</strong> 查看圖片並告訴你其中有什麼。根據我們在 2026-12-11 查閱的 Microsoft Learn 頁面，目前沒有 MAI 模型能執行圖像分類、物件偵測或分割。這就是本節中的分類、偵測和分割課程維持原樣的原因。學習這些模型的運作方式，正是那些課程的重點。

## 開始之前

### 先確認模型生命週期

模型的供應情況變化很快。在 **2026-12-11** 我們查到以下資訊：

| 模型系列 | Microsoft Learn 的說明 |
|---|---|
| MAI-Image-2.5、2.5-Flash、2.5-Pro | 預覽版， **已於 2026-11-24 退役** |
| MAI-Image-2.6、2.6-Flash | 在 [退役時程表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 中列為正式上市（GA），退役日期為 **2027-05-01**. 而 [模型頁面](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) 則稱其為預覽版。Learn 上的資訊彼此不一致。 |
| MAI-Image-2.7、2.7-Flash | 預覽版。退役時程表上尚未列出。 |

因此， **撰寫本課程時，沒有任何 MAI 圖像模型同時符合正式上市且距退役日期仍有足夠時間** 請開啟退役時程表，選擇仍可使用的模型，並在本課程提到 `<your-deployment-name>`的位置填入該模型的部署名稱。時程表才是準據，不是這張表。

### 費用

每張圖像都會產生費用。我們無法讀取目前的價格， (因為 Azure 定價頁面會透過指令碼載入價格數字)。開始之前，請先查看 [Azure 定價頁面](https://azure.microsoft.com/pricing/) 。Microsoft 的一份範例列出 $MAI-Image-2.5 每張圖像 0.05 的價格，但該模型已退役，請勿依賴此價格。

筆記本使用 **5 張圖像** 並在達到 **10**. 後停止。只有在你了解費用的情況下，才調整預算。

### 速率限制

新帳戶可能會遇到較低的限制。Learn 列出的第 1 層限制為：2.6 模型每分鐘 6 個要求，2.5 模型每分鐘 2 個要求；而第 0 層 (免費) 限制為 0。如果你收到「要求過多」錯誤 (HTTP 429，代碼為 `RateLimitReached`)，請等待服務在 `retry-after-ms` 標頭 (中傳回的時間（錯誤訊息會以秒為單位顯示）) 後再試一次。容量非常小的部署經常會傳回此錯誤，即使只是接連傳送單一要求也一樣。程式碼刻意不會自動重試，這樣你就不會為未顯示的重試付費。429 錯誤不會產生圖像，因此不會計入圖像預算。

實際測試中還發現另外兩件事：部署名稱錯誤時會傳回 HTTP 404，代碼為 `DeploymentNotFound`；編輯圖像時，傳回的 PNG 尺寸不一定與輸入圖像相同 (768 x 768 的輸入圖像傳回後變成 1024 x 1024)，因此請讀取結果的尺寸，不要自行假設。

### 你需要準備什麼

- Azure 訂用帳戶和 Microsoft Foundry 資源。
- 已部署的 MAI 圖像模型。部署模型需要 Cognitive Services Contributor 等角色。
- 呼叫模型的權限。我們找不到 Entra ID 所需的資料平面角色，因此請詢問資源擁有者。
- Python 3 (離線測試是在 3.13 上執行).

## 設定

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

設定這些環境變數。筆記本會讀取它們，但不會印出其值。

| 變數 | 用途 |
|---|---|
| `MAI_ENDPOINT` | 你的資源位址，例如 `https://<resource>.services.ai.azure.com` (結尾不含路徑) |
| `MAI_IMAGE_DEPLOYMENT` | 你為部署指定的名稱。沒有預設值。 |
| `MAI_API_KEY` | 選用。如果未設定，程式碼會改用 Microsoft Entra ID 登入。 |

**建議使用 Entra ID.** 它會使用你自己的登入資訊 (例如執行 `az login`) 之後，而且不會有機密資訊外洩的風險。只有在不得已時才使用金鑰，並將它存放在環境變數中，絕不要貼到筆記本或提交到版本控制。

## 執行實驗

開啟 [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) 並逐個執行儲存格。它會：

1. 連線，並在傳送任何內容之前檢查你的設定。
2. 產生一張馬克杯的圖像。
3. 編輯該圖像。
4. 使用 Pillow 繪製粗略草圖，並將它轉換成圖片。
5. 比較模糊提示與具體提示。
6. 顯示剩餘預算。

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) 是一個方便閱讀的小型用戶端。它會在傳送之前檢查圖像尺寸： <strong>傳送</strong> 前檢查：預設每邊至少 768 像素，總計最多 1,048,576 像素 (這是文件記載的最嚴格限制，因此適用於所有情況)。部分模型允許更大的尺寸；MAI Image 2.7 模型卡列出的上限為 4,194,304。若模型允許，你可以傳入更大的 `Limits` 值。

若要執行離線測試， (不需要 Azure):

```bash
python -m unittest discover -s tests -v
```

## 負責任地使用圖像

即使有 Microsoft 的安全性篩選器，圖像模型仍可能產生有害或不公平的圖片。Learn 將暴力、色情內容、知名公眾人物和商標列為風險領域。

- <strong>不要</strong> 未經同意就產生或編輯真人的圖片，也不要模仿他人。
- <strong>不要</strong> 編輯兒童的照片。系統預設會封鎖未成年人的寫實編輯圖像。
- <strong>不要</strong> 將敏感個人資料用作提示或輸入圖像。
- 生成的人物可能反映訓練資料中的偏見。請檢視整組圖像，而不是只看一張。
- **分享圖像時，請註明它是 AI 生成的** 。我們在閱讀的文章中找不到關於內建來源資訊或浮水印中繼資料的說明，因此不要假設檔案本身會標示這些資訊。

如果要求遭篩選器封鎖，程式碼會引發 `MAIContentFilterError`。實際的錯誤格式沒有文件說明，因此程式碼會透過檢查訊息來判斷。這只是最佳推測，請審慎看待。

## 延伸閱讀

- [在 Microsoft Foundry 中部署和使用 MAI 圖像模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [模型退役時程表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI 範例](https://github.com/microsoft-foundry/microsoft-ai-samples) (請尋找 `mai-image` 資料夾)
- 相關課程： [GAN](../10-GANs/README.md) 和 [多模態網路](../../X-Extras/X1-MultiModal/README.md)

## 作業

完成 [作業](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->