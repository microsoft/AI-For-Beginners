# Python 相容性檢查器

使用此資料夾，在你更改課程中的 Python 版本前，先回答一個問題：
課程中： **每個組合中的所有需求檔，是否都能在
該 Python 版本上透過 wheel 安裝?**

檢查器會查詢 pip 的解析器。它不會安裝任何套件、不會從原始碼建置任何內容，亦不會執行筆記簿程式碼。因此，只有一個 Python 版本的手提電腦，也可以檢查 Windows 和 Linux 上的 Python 3.11、3.12、3.13、3.14 及 3.15。目標 Python 版本只是一個傳給 pip 的數字。
檢查器會查詢 pip 的解析器。它不會安裝任何套件、不會從原始碼建置任何內容，亦不會執行筆記簿程式碼。因此，只有一個 Python 版本的手提電腦，也可以檢查 Windows 和 Linux 上的 Python 3.11、3.12、3.13、3.14 及 3.15。目標 Python 版本只是一個傳給 pip 的數字。
檢查器會查詢 pip 的解析器。它不會安裝任何套件、不會從原始碼建置任何內容，亦不會執行筆記簿程式碼。因此，只有一個 Python 版本的手提電腦，也可以檢查 Windows 和 Linux 上的 Python 3.11、3.12、3.13、3.14 及 3.15。目標 Python 版本只是一個傳給 pip 的數字。
檢查器會查詢 pip 的解析器。它不會安裝任何套件、不會從原始碼建置任何內容，亦不會執行筆記簿程式碼。因此，只有一個 Python 版本的手提電腦，也可以檢查 Windows 和 Linux 上的 Python 3.11、3.12、3.13、3.14 及 3.15。目標 Python 版本只是一個傳給 pip 的數字。

> **供維護者審閱的草稿.** 此資料夾中的任何內容都不會在 CI 中執行。
> 工作流程位於 `ci-draft/` 刻意放在 `.github/` 之外。

## 此資料夾的內容

| 路徑 | 用途 |
|---|---|
| `check_lane.py` | 檢查器，只使用 Python 標準程式庫。 |
| `lanes.json` | 組合定義、需求集合、平台及預期失敗清單。 |
| `fixtures/` | 已記錄的解析器執行結果，讓測試和 `--from-fixtures` 可離線運作。 |
| `tests/` | 離線單元測試，不會啟動 pip。 |
| `ci-draft/lane-checks.yml` | GitHub Actions 工作流程草稿，尚未啟用。 |

## 執行組合

1. 在儲存庫根目錄中，為檢查器建立一個小型環境。使用
   Python 3.10 或更新版本：單元測試在 3.10、3.11、3.12、3.13、3.14
   及 3.15 上均可通過；較舊版本則未有測試。無須安裝組合所用的
   Python 版本。

   ```powershell
   python -m venv .venv-compat
   ```

   在 Linux 或 macOS 上，使用 `python3 -m venv .venv-compat`，並在
   `./.venv-compat/bin/python` 以下指令顯示的位置執行
   `.\.venv-compat\Scripts\python.exe`。檢查器需要 pip 的 `--report`
   選項；只在 pip 26.1 和 26.3 上測試過，因此請使用 pip 26 或更新版本。

2. 檢查單一組合或所有組合：

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. 查看每個需求檔的狀態行 (請參閱下表)。
   退出代碼為 `0` 表示所有檔案均成功解析，或屬預期失敗； `1`
   表示組合檢查失敗； `2` 表示工具、
   索引或 `lanes.json`出現問題。 `2` 不代表組合有問題：請重新執行。

pip 會從 **你自己的 pip 設定讀取套件索引**. 檢查器
不接受索引選項、不會列印索引地址，亦不會將其寫入檔案。請勿在此資料夾的任何檔案中加入索引地址、權杖或憑證。
不接受索引選項、不會列印索引地址，亦不會將其寫入檔案。請勿在此資料夾的任何檔案中加入索引地址、權杖或憑證。
不接受索引選項、不會列印索引地址，亦不會將其寫入檔案。請勿在此資料夾的任何檔案中加入索引地址、權杖或憑證。

## 查看結果

| 狀態 | 意思 |
|---|---|
| `RESOLVES` | pip 在此 Python 版本和平台上，為每個套件都找到 wheel。 |
| `NO WHEEL FOR <platform>` | 至少一項需求沒有可安裝的 wheel。阻礙項目行會列出套件、版本和原因 (例如 `Requires-Python`沒有符合此標籤的 wheel，或只有候選版本). |
| `CONFLICT` | 每個套件都有 wheel，但無法同時滿足所有固定版本。系統會列出有衝突的套件。 |
| `EXPECTED-FAIL` | 此集合如 `lanes.json` 所述般失敗，並會列印原因。 |
| `UNEXPECTED-PASS` | 列為預期失敗的集合現在可以解析。請從 `expected_fail` 中移除它，然後慶祝。 |
| `ERROR` | 工具或索引發生問題 (逾時、HTTP 錯誤)。請重新執行。 |

套件表會列出每個已解析套件及其版本和 wheel 標籤。
一個 `*` 標記表示該套件列於需求檔中。其他套件則是
作為相依項目引入。

標記為 `(needed by <package>)` 的阻礙項目，是 pip 透過
另一個套件遇到的相依項目。pip 關於略過版本的提示不會指出每個版本所屬的專案，因此檢查器不會將該提示用於這類阻礙項目，亦不會用於在一次檢查多項需求時找到的任何阻礙項目。它會回報
另一個套件遇到的相依項目。pip 關於略過版本的提示不會指出每個版本所屬的專案，因此檢查器不會將該提示用於這類阻礙項目，亦不會用於在一次檢查多項需求時找到的任何阻礙項目。它會回報
另一個套件遇到的相依項目。pip 關於略過版本的提示不會指出每個版本所屬的專案，因此檢查器不會將該提示用於這類阻礙項目，亦不會用於在一次檢查多項需求時找到的任何阻礙項目。它會回報
`no-wheel` ，除非 pip 本身指出該套件需要另一個
Python 版本。檢查器只會在單獨查詢一項需求時使用此提示。
這就是為何 `--no-diagnose`會略過這些單項需求檢查，
會將最新版本需要另一個 Python 版本的套件顯示為 `no-wheel`.

如要全面了解某個 Python 版本的情況，請直接檢查需求檔：

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

如要填寫涵蓋多個 Python 版本及平台的矩陣 (這會花上一段時間；
`--record` 會儲存每個儲存格，而 `--reuse` 會略過已儲存的儲存格):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

使用 `--list` 查看所有需求集合、平台及組合。

## 運作原理

對於每個儲存格 (一個需求集合、一個 Python 版本、一個平台) 檢查器會執行

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

並讀取 pip 輸出中的 JSON 報告。它不會安裝任何內容，而且
報告 (當中包含下載地址) 會在記憶體中經過修剪，因此這些
地址不會寫入任何檔案。

- **為何成本低:** 索引會提供套件中繼資料，因此 pip 不會為了解析需求而
  下載大型 wheel。
- **為何 `--only-binary=:all:`:** 課程不應在學員的手提電腦上編譯套件。
  只有原始碼發行版本的套件，會被視為「沒有 wheel」。
- **環境標記:** 檢查器會告訴 pip 哪些 `sys_platform`,
  `os_name` 及類似值適用於目標平台。只有
  列出的標記 `allowed_marker_overrides` 可以覆寫。
- **略過的行:** 若某行自身的標記在目標 Python 版本上為 false (例如
  例子 `foundry-local-sdk>=2.5.0; python_version < "3.15"` 在 3.15 上檢查),
  pip 會略過該行而不報錯。檢查器會為每個略過的行列印 `note:` ，因此標記不會意外地隱藏缺少 wheel 的問題。如要讓
  pip 明確報錯，請保留純粹的最低版本限制，並不要加上標記。
  pip 明確報錯，請保留純粹的最低版本限制，並不要加上標記。
- **找出問題所在:** 整個檔案失敗時，檢查器會逐一測試每項
  需求，移除失敗的項目，然後重新解析其餘項目。
  因此，單次組合執行就能列出多個阻礙項目 (，亦能分辨真正的衝突
  與缺少 wheel).
- **候選版本:** 如果只有預發佈版本可以安裝，狀態
  會是 `NO WHEEL` 除非該集合要求 `pre` 在 `lanes.json`.

### 平台

| 中的名稱 `lanes.json` | 代表的意思 |
|---|---|
| `win_amd64` | x86-64 上的 Windows。 |
| `manylinux2014_x86_64` | 使用最舊常見 wheel 標籤的 Linux。 |
| `manylinux_2_28_x86_64` | 使用目前 glibc 版本的 Linux。Linux 組合請使用此平台：NumPy 2.3 及更新版本只會發佈 `manylinux_2_27` 及 `manylinux_2_28` wheel，因此 `manylinux2014_x86_64` 會將它們錯誤地顯示為「沒有 wheel」。 |
| `macosx_14_0_arm64` | Apple 晶片上的 macOS。 |

## 更改組合

所有內容都位於 `lanes.json`.

1. 如要新增需求集合，請在 `requirement_sets`下新增一個項目，並將它指向
   一個檔案 (`"file": "requirements.txt"`)、 `pip:` conda 檔案中的清單
   (`"file": "environment.yml", "section": "pip"`)，或內嵌列出的行
   (`"inline": ["numpy>=2"]`).
2. 如要在組合中使用該集合，請將其名稱加到組合的 `sets`。這些集合必須成功解析。
3. 如要記錄已知問題，請將集合移至 `expected_fail` ，並附上
   相關套件和至少一句原因說明：

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. 重新執行組合。當阻礙項目解決後，你會看到 `UNEXPECTED-PASS`,
   ，這表示應更新 `lanes.json` 和計劃。

## 記錄測試執行結果

測試資料是解析器的答案，所有地址均已移除。每次 pip
執行的測試資料都會保留需求行、退出代碼、pip 的錯誤文字，以及
經修剪的報告：套件名稱、版本、wheel 檔案名稱，以及套件是否
由使用者要求、已撤回或受 `Requires-Python`限制。它不會保留下載
地址、檔案雜湊、索引地址或本機路徑。更改
或需求檔後，請重新記錄： `lanes.json` 地址、檔案雜湊、索引地址或本機路徑。更改

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

不使用 pip 或網絡，直接重播：

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

當需求行、Python 版本、平台或標記覆寫有所變更時，測試資料便會「過時」。檢查器會指出這一點，而不會自行猜測。
當需求行、Python 版本、平台或標記覆寫有所變更時，測試資料便會「過時」。檢查器會指出這一點，而不會自行猜測。
當需求行、Python 版本、平台或標記覆寫有所變更時，測試資料便會「過時」。檢查器會指出這一點，而不會自行猜測。

## 執行測試

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

測試無須連線。測試亦會檢查已發佈的檔案是否包含 URL、下載連結、檔案雜湊或本機路徑。
測試無須連線。測試亦會檢查已發佈的檔案是否包含 URL、下載連結、檔案雜湊或本機路徑。

## 檢查器無法告訴你的事

- **Conda 套件.** `pytorch`, `torchvision` 和 `opencv` conda 檔案中的套件
  不是 pip 套件，因此不會檢查。
  `conda-pins-proxy` 集合只會要求 pip 檢查相同的版本固定值
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` 等等)。Conda
  建置流程各自獨立，因此請將該集合視為提示，而非證明。
- **程式碼是否能執行.** 已成功解析的集合，仍可能在匯入或執行
  時失敗。請使用 `etc/notebook-tests` 執行筆記簿。
- **上游實際情況.** 結果描述的是你的 pip 設定使用的套件索引。
  其他索引可能有更新的 wheel，而某個索引也可能落後於公開套件庫。
  結果描述的是你的 pip 設定使用的套件索引。其他索引可能有更新的 wheel，而某個索引也可能落後於公開套件庫。
- **公開 CI.** GitHub 託管的執行器會使用公開套件庫。在那裏成功執行
  所顯示的是公開套件庫提供的內容，但不能證明你自己機器上的索引
  會提供相同檔案。
- **從 Git 安裝的套件.** 包含 URL 或路徑的需求行會
  刻意遭到拒絕，以免需求檔將檢查器導向其他索引。

如果提早停止執行，請刪除它留下的 `.compat-check-work` 資料夾
，或選擇其他位置 `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->