# Python 相容性檢查器

在更改課程中的 Python 版本之前，使用此資料夾回答一個問題：
在這個平台組合中，是否 **每個需求檔案都能透過 wheel 安裝，
而且使用該 Python 版本？?**

檢查器會向 pip 的解析器查詢。它不會安裝套件、不會從原始碼建置
任何內容，也不會執行筆記本程式碼。因此，只安裝了一個 Python 版本的
電腦也可以檢查 Windows 和 Linux 上的 Python 3.11、3.12、3.13、3.14
和 3.15。目標 Python 只是一個提供給 pip 的版本號。

> **供維護者審閱的草稿.** 此資料夾中的任何內容都不會在 CI 中執行。
> 中的工作流程 `ci-draft/` 刻意放在 `.github/` 之外。

## 此資料夾包含甚麼

| 路徑 | 用途 |
|---|---|
| `check_lane.py` | 檢查器。只使用 Python 標準程式庫。 |
| `lanes.json` | 平台組合定義、需求套件組合、平台和預期失敗清單。 |
| `fixtures/` | 已記錄的解析器執行結果，因此測試和 `--from-fixtures` 可以離線運作。 |
| `tests/` | 離線單元測試。它們不會啟動 pip。 |
| `ci-draft/lane-checks.yml` | GitHub Actions 工作流程草稿，尚未啟用。 |

## 執行平台組合

1. 在儲存庫根目錄建立一個供檢查器使用的小型環境。使用
   Python 3.10 或更新版本：單元測試已在 3.10、3.11、3.12、3.13、3.14
   和 3.15 上通過測試，較舊版本則未經測試。無須安裝平台組合所用的
   Python 版本。

   ```powershell
   python -m venv .venv-compat
   ```

   在 Linux 或 macOS 上使用 `python3 -m venv .venv-compat`，並在
   `./.venv-compat/bin/python` 下方指令所示的位置執行
   `.\.venv-compat\Scripts\python.exe`。檢查器需要 pip 的 `--report`
   選項，而且只以 pip 26.1 和 26.3 測試過，因此請使用 pip 26 或更新版本。

2. 檢查一個或全部平台組合：

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. 查看每個需求檔案的狀態行 (請參閱下表)。
   結束代碼為 `0` （每個檔案都成功解析或屬於預期失敗時）、 `1`
   （平台組合檢查失敗時），以及 `2` （工具、
   索引或 `lanes.json`發生問題時）。 `2` 不代表平台組合有問題：請重新執行。

pip 會從 **你的 pip 設定**. 讀取套件索引。檢查器
不接受索引選項、不會顯示索引地址，也不會將其
寫入檔案。請勿將索引地址、權杖或憑證加入此資料夾中的任何
檔案。

## 讀取結果

| 狀態 | 含義 |
|---|---|
| `RESOLVES` | pip 在此 Python 版本和平台上，為每個套件都找到了 wheel。 |
| `NO WHEEL FOR <platform>` | 至少有一項需求沒有可安裝的 wheel。阻擋原因各行會列出套件、版本和原因 (例如 `Requires-Python`、沒有符合此標籤的 wheel，或只有候選版本). |
| `CONFLICT` | 每個套件都有 wheel，但無法同時滿足所有固定版本。系統會列出互相衝突的套件。 |
| `EXPECTED-FAIL` | 此套件組合如 `lanes.json` 所述未能成功解析，並會顯示原因。 |
| `UNEXPECTED-PASS` | 列為預期失敗的套件組合現在已成功解析。請將其從 `expected_fail` 中移除，並為此慶祝。 |
| `ERROR` | 工具或索引發生問題 (逾時、HTTP 錯誤)。請重新執行。 |

套件表會列出每個成功解析的套件、其版本和 wheel 標籤。
標記表示 `*` 該套件明確寫在需求檔案中。其他套件則是
以相依套件的形式安裝。

標記為 `(needed by <package>)` 的阻擋原因，是 pip 透過
另一個套件遇到的相依套件。pip 關於略過版本的備註不會指出每個
版本所屬的專案，因此檢查器不會在這類阻擋原因中使用該備註，
也不會用於在多項需求的執行中找到的任何阻擋原因。除非 pip 本身指出該套件
`no-wheel` 需要不同的 Python 版本，否則檢查器會回報
。檢查器只會在單獨查詢一項需求時使用該備註。
因此， `--no-diagnose`會略過這些單項需求執行，
會顯示最新版本需要不同 Python 版本的套件，並標示為 `no-wheel`.

若要全面了解某個 Python 版本的情況，請直接檢查需求檔案：

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

若要填寫多個 Python 版本和平台的矩陣 (這需要一些時間；
`--record` 會儲存每個儲存格，而 `--reuse` 會略過已儲存的儲存格):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

使用 `--list` 以查看所有需求套件組合、平台和平台組合。

## 運作方式

對於每個儲存格 (即一個需求套件組合、一個 Python 版本和一個平台) 檢查器會執行

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

，並從 pip 的輸出讀取 JSON 報告。程式不會安裝任何內容，而
報告 (（其中包含下載地址）) 會在記憶體中精簡處理，因此這些
地址不會寫入檔案。

- **為何成本低:** 索引會提供套件中繼資料，因此 pip 不會為了解析而
  下載大型 wheel。
- **為何 `--only-binary=:all:`:** 課程不應在學員的筆記型電腦上編譯套件。只有原始碼版本的套件會被視為「沒有 wheel」。
  。
- **環境標記:** 檢查器會告知 pip 哪些 `sys_platform`,
  `os_name` 及類似值適用於目標平台。只有
  中列出的標記 `allowed_marker_overrides` 可以覆寫。
- **略過的行:** 如果某行自身的標記在目標 Python 版本上為 false， (例如
  在 `foundry-local-sdk>=2.5.0; python_version < "3.15"` 3.15 上檢查),
  pip 會略過該行而不報錯。檢查器會為每一行略過的需求顯示 `note:` ，因此標記不會意外掩蓋缺少 wheel 的問題。若要讓
  pip 明確報錯，請保留不帶標記的最低版本限制。
  。
- **找出問題所在:** 整個檔案檢查失敗時，檢查器會逐一測試每項
  需求，移除失敗的項目，然後重新解析其餘項目。
  因此，一次平台組合執行便能指出多個阻擋原因 (，以及如何將真正的衝突
  與缺少 wheel 區分開來).
- **候選版本:** 如果只有預發佈版本可以安裝，狀態
  會是 `NO WHEEL` 除非該套件組合要求使用 `pre` 。 `lanes.json`.

### 平台

| 中的名稱 `lanes.json` | 代表的平台 |
|---|---|
| `win_amd64` | x86-64 架構的 Windows。 |
| `manylinux2014_x86_64` | 使用最舊的常見 wheel 標籤的 Linux。 |
| `manylinux_2_28_x86_64` | 使用目前版本 glibc 的 Linux。Linux 平台組合請使用此項：NumPy 2.3 及更新版本只會發佈 `manylinux_2_27` 和 `manylinux_2_28` wheel，因此 `manylinux2014_x86_64` 會對這些版本顯示錯誤的「沒有 wheel」結果。 |
| `macosx_14_0_arm64` | Apple 晶片上的 macOS。 |

## 更改平台組合

所有內容都位於 `lanes.json`.

1. 若要新增需求套件組合，請在 `requirement_sets`下新增一個項目。將其指向
   一個檔案 (`"file": "requirements.txt"`)、一個 conda 檔案中的 `pip:` 清單
   (`"file": "environment.yml", "section": "pip"`)，或直接列出各行內容
   (`"inline": ["numpy>=2"]`).
2. 若要在平台組合中使用，請將其名稱加入該平台組合的 `sets`。這些套件組合必須成功解析。
3. 若要記錄已知問題，請將套件組合移至 `expected_fail` ，並附上
   受影響的套件，以及至少一句說明原因的文字：

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. 再次執行平台組合。阻擋問題解除後，你會看到 `UNEXPECTED-PASS`,
   ，這表示應更新 `lanes.json` 及計劃。

## 記錄測試執行結果

固定資料是解析器的回答，其中已移除所有地址。對於每次 pip
執行，固定資料會保留需求行、結束代碼、pip 錯誤文字，以及精簡後的報告：套件名稱、版本、wheel 檔案名稱，以及套件是否
為明確要求、已撤回，或受
限制。它絕不會保留下載 `Requires-Python`地址、檔案雜湊值、索引地址或本機路徑。修改
或需求檔案後，請重新記錄
： `lanes.json` 。

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

不使用 pip 或網絡重新執行：

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

需求行、Python 版本、平台或標記覆寫項目有所變更時，固定資料便會被視為「過時」。檢查器會指出此情況，而不會
猜測。
。

## 執行測試

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

測試會離線執行。此外，測試也會檢查已提供的檔案中是否含有 URL、
下載連結、檔案雜湊值或本機路徑。

## 檢查器無法告訴你的事

- **Conda 套件.** `pytorch`, `torchvision` 以及 `opencv` conda 檔案中的項目
  不是 pip 套件，因此不會檢查。
  `conda-pins-proxy` 套件組合只會要求 pip 檢查相同的固定版本
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` 等)。Conda
  建置是獨立的，因此請將該套件組合視為參考，而非證明。
- **程式是否能執行.** 成功解析的套件組合仍可能在匯入或執行
  時失敗。請使用 `etc/notebook-tests` 執行筆記本。
- **上游實際情況.** 結果反映的是你的 pip
  所設定使用的套件索引。其他索引可能有更新的 wheel，而索引
  亦可能落後於公共套件庫。
- **公共 CI.** GitHub 託管的執行器會使用公共套件庫。在那裡通過
  測試，表示公共套件庫提供了這些檔案，但不代表你自己電腦上的索引
  也提供相同檔案。
- **從 Git 安裝的套件.** 含有 URL 或路徑的需求行會
  被刻意拒絕，因此需求檔案無法將檢查器指向其他索引。

如果提早停止執行，請刪除留下的 `.compat-check-work` 資料夾，
或選擇其他位置。 `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->