# Python 相容性檢查器

使用此資料夾，在變更
課程中的 Python 版本之前，先回答一個問題： **某個 lane 中的每個需求檔，是否都能在
該 Python 版本上使用 wheel 安裝?**

檢查器會詢問 pip 的解析器。它不會安裝套件、不會從原始碼建置
任何內容，也不會執行 notebook 程式碼。因此，只有一個 Python 版本的筆記型電腦
也能檢查 Windows 和
Linux 上的 Python 3.11、3.12、3.13、3.14 和 3.15。目標 Python 版本只是提供給 pip 的一個數字。

> **供維護者審閱的草稿.** 此資料夾中的任何內容都不會在 CI 中執行。
> 工作流程 `ci-draft/` 刻意保留在 `.github/` 之外。

## 此資料夾的內容

| 路徑 | 用途 |
|---|---|
| `check_lane.py` | 檢查器。只使用 Python 標準函式庫。 |
| `lanes.json` | lane 定義、需求集合、平台和預期失敗清單。 |
| `fixtures/` | 已記錄的解析器執行結果，讓測試和 `--from-fixtures` 可離線執行。 |
| `tests/` | 離線單元測試。絕不會啟動 pip。 |
| `ci-draft/lane-checks.yml` | GitHub Actions 工作流程草稿，尚未啟用。 |

## 執行 lane

1. 在儲存庫根目錄中，為檢查器建立一個小型環境。使用
   Python 3.10 或更新版本：單元測試已在 3.10、3.11、3.12、3.13、3.14
   和 3.15 上通過，且未測試更舊的版本。無須安裝 lane 使用的 Python
   版本。

   ```powershell
   python -m venv .venv-compat
   ```

   在 Linux 或 macOS 上使用 `python3 -m venv .venv-compat`，並執行
   `./.venv-compat/bin/python` 下方指令顯示的任何位置
   `.\.venv-compat\Scripts\python.exe`。檢查器需要 pip 的 `--report`
   選項，且僅使用 pip 26.1 和 26.3 測試過，因此請使用 pip 26 或更新版本。

2. 檢查一個 lane，或全部檢查：

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. 查看每個需求檔的狀態列 (請參閱下表)。
   結束代碼為 `0` 表示每個檔案都能解析，或屬於預期失敗； `1`
   表示 lane 檢查失敗； `2` 表示工具、
   索引或 `lanes.json`有問題。 `2` 並不代表 lane 有問題：請重新執行。

pip 會從 **你自己的 pip 設定讀取套件索引**. 檢查器
不接受索引選項、不會列印索引位址，也不會將其
寫入檔案。請勿將索引位址、權杖或憑證加入此資料夾中的任何
檔案。

## 讀取結果

| 狀態 | 意義 |
|---|---|
| `RESOLVES` | pip 在此 Python 版本和平台上，為每個套件都找到了 wheel。 |
| `NO WHEEL FOR <platform>` | 至少有一項需求沒有可安裝的 wheel。阻擋原因列出套件、版本和原因 (例如 `Requires-Python`、此標籤沒有 wheel，或只有候選版本). |
| `CONFLICT` | 每個套件都有 wheel，但無法同時符合所有固定版本。會列出衝突的套件。 |
| `EXPECTED-FAIL` | 此集合會如 `lanes.json` 所述失敗，並列印原因。 |
| `UNEXPECTED-PASS` | 列為預期失敗的集合現在可以解析。請將它從 `expected_fail` 移除並慶祝。 |
| `ERROR` | 工具或索引發生問題 (逾時、HTTP 錯誤)。請重新執行。 |

套件表會列出每個已解析套件的版本和 wheel 標籤。
標記表示 `*` 該套件是在需求檔中明確列出的。其他套件則是
作為相依套件引入。

標記為 `(needed by <package>)` 的阻擋套件，是 pip 透過
另一個套件找到的相依套件。pip 對略過版本的說明不會指出每個版本
所屬的專案，因此檢查器不會將該說明用於這類阻擋項目，
或在一次檢查多項需求時發現的任何阻擋項目。除非 pip 本身指出該套件需要
`no-wheel` 不同的 Python 版本，否則檢查器會回報
。檢查器只會在單獨詢問 pip 一項需求時使用該說明。
因此， `--no-diagnose`會略過這些單項需求檢查，
而顯示最新版本需要其他 Python 版本的套件，作為 `no-wheel`.

若要完整了解某個 Python 版本的情況，請直接檢查需求檔：

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

若要填入多個 Python 版本和平台的矩陣 (這需要一些時間；
`--record` 會儲存每個儲存格，而 `--reuse` 會略過已儲存的儲存格):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

使用 `--list` 查看每個需求集合、平台和 lane。

## 運作方式

對於每個儲存格 (（一個需求集合、一個 Python 版本、一個平台）) 檢查器會執行

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

並讀取 pip 輸出中的 JSON 報告。它不會安裝任何內容，而且
報告 (其中包含下載位址) 會在記憶體中裁剪，因此這些
位址不會寫入任何檔案。

- **為何成本低:** 索引會提供套件中繼資料，因此 pip 不會為了解析套件而
  下載大型 wheel。
- **為何 `--only-binary=:all:`:** 課程不應在學習者的筆記型電腦上編譯套件。只有原始碼發行版本的套件會被視為「沒有 wheel」。
  筆記型電腦上編譯套件。只有原始碼發行版本的套件會被視為「沒有 wheel」。
- **環境標記:** 檢查器會告知 pip 目標平台適用哪些 `sys_platform`,
  `os_name` 及類似值。只有
  中列出的標記 `allowed_marker_overrides` 可以覆寫。
- **略過的行:** 如果某行本身的標記在目標 Python 版本上為 false (例如
  的情況 `foundry-local-sdk>=2.5.0; python_version < "3.15"` 在 3.15 上檢查),
  pip 會略過該行，不會產生任何錯誤。檢查器會為每一行被略過的需求列印 `note:` ，因此標記不會意外掩蓋缺少 wheel 的問題。若要讓
  每一行被略過的需求列印警告，因此標記不會意外掩蓋缺少 wheel 的問題。若要讓
  pip 明確報錯，請保留一般的最低版本限制，並不要加上標記。
- **找出問題來源:** 整個檔案失敗時，檢查器會逐一測試每項
  需求，移除失敗的項目，再重新解析其餘需求。
  因此，一次 lane 執行就能列出多個阻擋項目 (，也能將真正的衝突
  與缺少 wheel 區分開來).
- **候選版本:** 如果只有預先發行版本可以安裝，狀態
  會是 `NO WHEEL` 除非集合要求使用 `pre` （位於 `lanes.json`.

### 平台

| 中的名稱 `lanes.json` | 代表的內容 |
|---|---|
| `win_amd64` | x86-64 架構的 Windows。 |
| `manylinux2014_x86_64` | 採用最舊常見 wheel 標籤的 Linux。 |
| `manylinux_2_28_x86_64` | 採用目前 glibc 的 Linux。Linux lane 請使用此項：NumPy 2.3 和更新版本只發布 `manylinux_2_27` 和 `manylinux_2_28` wheel，因此 `manylinux2014_x86_64` 會對這些版本顯示錯誤的「沒有 wheel」結果。 |
| `macosx_14_0_arm64` | 採用 Apple 晶片的 macOS。 |

## 變更 lane

所有內容都位於 `lanes.json`.

1. 若要新增需求集合，請在 `requirement_sets`下新增項目。將它指向
   某個檔案 (`"file": "requirements.txt"`)、 `pip:` conda 檔案中的清單
   (`"file": "environment.yml", "section": "pip"`)，或直接列出行內項目
   (`"inline": ["numpy>=2"]`).
2. 若要在 lane 中使用它，請將其名稱加入該 lane 的 `sets`。這些集合都必須能解析。
3. 若要記錄已知問題，請將集合移至 `expected_fail` ，並附上
   相關套件，以及至少一句話的原因：

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. 重新執行 lane。阻擋項目解除時，你會看到 `UNEXPECTED-PASS`,
   ，這表示應更新 `lanes.json` 和計畫。

## 記錄測試用的執行結果

測試資料是解析器的回答，所有位址都已移除。每次 pip
執行的測試資料都會保留需求行、結束代碼、pip 錯誤文字，以及
經裁剪的報告：套件名稱、版本、wheel 檔名，以及是否為
明確要求、已撤回或受 `Requires-Python`限制。它不會保留下載
位址、檔案雜湊、索引位址或本機路徑。變更
或需求檔後，請重新記錄： `lanes.json` 或需求檔後，請重新記錄：

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

不使用 pip 或網路，重播測試：

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

需求行、Python 版本、
平台或標記覆寫已變更時，測試資料就會「過期」。檢查器會明確指出，而不是
自行猜測。

## 執行測試

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

測試會離線執行。它們也會檢查所有隨附檔案中是否包含 URL、
下載連結、檔案雜湊或本機路徑。

## 檢查器無法告訴你的事

- **Conda 套件.** `pytorch`, `torchvision` 和 `opencv` conda 檔案中的項目
  不是 pip 套件，因此不會受檢查。
  `conda-pins-proxy` 集合只會要求 pip 檢查相同的版本固定值
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` 等等)。conda
  建置程序各自獨立，因此請將該集合視為參考，而非證明。
- **程式碼是否能執行.** 解析成功的集合仍可能在匯入或執行
  時失敗。請使用 `etc/notebook-tests` 執行 notebook。
- **上游實際狀況.** 結果描述的是你的 pip 設定使用的套件索引
  。其他索引上可能有更新的 wheel，而某個索引
  也可能落後於公開套件登錄檔。
- **公開 CI.** GitHub 託管的執行器會使用公開套件登錄檔。在那裡的綠燈執行結果
  顯示公開套件登錄檔提供哪些內容，但無法證明你自己電腦上的索引
  提供相同的檔案。
- **從 Git 安裝的套件.** 含有 URL 或路徑的需求行會
  遭到刻意拒絕，因此需求檔無法將檢查器導向其他索引。

如果提早停止執行，請刪除它留下的 `.compat-check-work` 資料夾
，或選擇其他位置，並將 `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->