# Python 兼容性检查器

在更改
课程中的 Python 版本之前，使用此文件夹回答一个问题： **某个配置通道中的每个需求文件，是否都能在
该 Python 版本上通过 wheel 包安装?**

检查器会询问 pip 的解析器。它不会安装任何软件包，不会从源代码构建
任何内容，也不会运行 notebook 代码。因此，只有一个 Python 版本的笔记本电脑
也可以检查 Windows 和 Linux 上的 Python 3.11、3.12、3.13、3.14 和
3.15。目标 Python 版本只是告知 pip 的一个数字。

> **供维护者审核的草案.** 此文件夹中的任何内容都不会在 CI 中运行。
> 中的工作流 `ci-draft/` 特意不放在 `.github/` 中。

## 此文件夹包含什么

| 路径 | 用途 |
|---|---|
| `check_lane.py` | 检查器。它只使用 Python 标准库。 |
| `lanes.json` | 配置通道定义、需求集、平台和预期失败列表。 |
| `fixtures/` | 记录下来的解析器运行结果，因此测试和 `--from-fixtures` 可离线运行。 |
| `tests/` | 离线单元测试。它们不会启动 pip。 |
| `ci-draft/lane-checks.yml` | GitHub Actions 工作流草案，尚未启用。 |

## 运行一个配置通道

1. 在仓库根目录下，为检查器创建一个小型环境。使用
   Python 3.10 或更新版本：单元测试已在 3.10、3.11、3.12、3.13、3.14
   和 3.15 上通过测试，未测试更早的版本。无需安装该配置通道对应的
   Python 版本。

   ```powershell
   python -m venv .venv-compat
   ```

   在 Linux 或 macOS 上使用 `python3 -m venv .venv-compat`，并运行
   `./.venv-compat/bin/python` 下方命令中显示
   `.\.venv-compat\Scripts\python.exe`的位置。检查器需要 pip 的 `--report`
   选项；它只在 pip 26.1 和 26.3 上测试过，因此请使用 pip 26 或更新版本。

2. 检查一个或全部配置通道：

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. 查看每个需求文件对应的状态行 (见下表)。
   退出代码为 `0` 表示每个文件都成功解析或属于预期失败， `1`
   表示配置通道检查失败， `2` 表示工具、
   索引或 `lanes.json`出现问题。 `2` 这并不能说明配置通道有问题：请重新运行。

pip 从 **你自己的 pip 配置中读取软件包索引。检查器**. 不接受索引选项，不会打印索引地址，也不会
将其写入文件。不要将索引地址、令牌或凭据添加到此文件夹中的任何
文件里。
读取结果

## 状态

| 含义 | pip 在此 Python 版本和平台上为每个软件包都找到了 wheel 包。 |
|---|---|
| `RESOLVES` | 至少有一项需求没有可安装的 wheel 包。阻塞原因行会列出软件包、版本和原因 |
| `NO WHEEL FOR <platform>` | 例如 (、此标签没有 wheel 包，或只有候选发行版 `Requires-Python`每个软件包都有 wheel 包，但这些固定版本无法同时满足。结果会列出冲突的软件包。). |
| `CONFLICT` | 该需求集按 |
| `EXPECTED-FAIL` | 中的预期失败，但原因已打印出来。 `lanes.json` 原本列为预期失败的需求集现在可以解析。请将其从 |
| `UNEXPECTED-PASS` | 中移除，并庆祝一下。 `expected_fail` 工具或索引出现问题 |
| `ERROR` | 超时、HTTP 错误 (。请重试。)软件包表列出了每个已解析软件包的版本和 wheel 标签。 |

标记表示需求文件中明确写出的软件包。其他软件包则作为依赖项
被引入。 `*` 标记为
的阻塞项是 pip 通过

另一个软件包解决的依赖项。pip 关于跳过的发行版的说明不会指出每个 `(needed by <package>)` 发行版属于哪个项目，因此检查器不会将该说明用于此类阻塞项，也不会用于
在包含多项需求的运行中发现的任何阻塞项。除非 pip 本身指出该软件包需要
不同的
Python 版本，否则检查器会报告
`no-wheel` 。检查器仅在单独询问 pip 某一项需求时才使用该说明。
这就是为什么
会跳过这些单项需求运行的原因； `--no-diagnose`会将最新发行版需要另一个 Python 版本的软件包显示为
要了解某个 Python 版本的完整情况，请直接检查需求文件： `no-wheel`.

要填充涵盖多个 Python 版本和平台的矩阵

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

这需要一些时间； (会保存每个单元格的结果，而
`--record` 会跳过已保存的单元格 `--reuse` 使用):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

可查看所有需求集、平台和配置通道。 `--list` 工作原理

## 对于每个单元格

即一个需求集、一个 Python 版本和一个平台 (检查器会运行) 并读取 pip 输出中的 JSON 报告。它不会安装任何内容；

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

报告
其中包含下载地址 (会在内存中删减，因此这些) 地址不会写入任何文件。
为什么成本低

- **索引提供软件包元数据，因此 pip 解析依赖时不会:** 下载大型 wheel 包。
  为什么
- **课程不应在学习者的笔记本电脑上编译软件包。只有源代码发行版的软件包会被视为“没有 wheel 包”。 `--only-binary=:all:`:** 环境标记
  检查器会告知 pip 哪些
- **以及类似值适用于目标平台。只有:** 中列出的标记可以覆盖。 `sys_platform`,
  `os_name` 跳过的行
  如果某一行自身的标记在目标 Python 版本上为 false `allowed_marker_overrides` 例如
- **在 3.15 上检查:** pip 会跳过该行而不报错。检查器会为每个跳过的行打印一条 (信息，因此标记不会意外地掩盖 wheel 包缺失的问题。若要让 pip 明确报错，请保留一个不带标记的最低版本限制。
  查找问题根源 `foundry-local-sdk>=2.5.0; python_version < "3.15"` 整个文件检查失败时，检查器会逐项单独测试),
  需求，移除失败的项，然后再次解析剩余项。 `note:` 因此，一次配置通道运行就能列出多个阻塞项
  也能区分真正的冲突
  和缺少 wheel 包
- **候选发行版:** 如果只有预发行版可以安装，状态
  为
  除非该需求集在 (中要求使用
  平台).
- **名称:** 对应平台
  Windows x86-64。 `NO WHEEL` 采用最旧通用 wheel 标签的 Linux。 `pre` 使用当前 glibc 的 Linux。Linux 配置通道请使用此平台：NumPy 2.3 及更新版本只发布 `lanes.json`.

### 和

| wheel 包，因此 `lanes.json` | 会错误地显示“没有 wheel 包”。 |
|---|---|
| `win_amd64` | Apple 芯片上的 macOS。 |
| `manylinux2014_x86_64` | 更改配置通道 |
| `manylinux_2_28_x86_64` | 所有内容都位于 `manylinux_2_27` 中。 `manylinux_2_28` 要添加需求集，请在 `manylinux2014_x86_64` 下添加一项。将其指向 |
| `macosx_14_0_arm64` | 某个文件 |

## 、conda 文件中的

列表，或内联列出的各行 `lanes.json`.

1. 要在配置通道中使用它，请将其名称添加到该配置通道的 `requirement_sets`中。这些需求集必须能够解析。
   要记录已知问题，请将该需求集移至 (`"file": "requirements.txt"`)，并附上 `pip:` 相关软件包和至少一句话的原因：
   (`"file": "environment.yml", "section": "pip"`)再次运行配置通道。当某个阻塞项解决后，你会看到
   (`"inline": ["numpy>=2"]`).
2. ，这表示应更新 `sets`和计划。
3. 记录测试所用的运行结果 `expected_fail` 测试数据是解析器的答案，其中已移除所有地址。每次 pip
   运行都会保存需求行、退出代码、pip 的错误文本，以及经过删减的报告：软件包名称、版本、wheel 文件名，以及该软件包是否为

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. 明确要求、已撤回或受 `UNEXPECTED-PASS`,
   限制。它不会保存任何下载 `lanes.json` 地址、文件哈希、索引地址或本地路径。更改

## 或需求文件后，请重新记录：

无需 pip 或网络即可重放：
当需求行、Python 版本、平台或标记覆盖项发生变化时，测试数据会被视为“过期”。检查器会明确指出这一点，而不是进行猜测。
运行测试
测试无需联网。它们还会检查所有随附文件中是否包含 URL、 `Requires-Python`下载链接、文件哈希或本地路径。
检查器无法判断的事项
Conda 软件包 `lanes.json` 以及 conda 文件中的

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

都不是 pip 软件包，因此不会被检查。该

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

需求集只会让 pip 检查相同的版本固定项
等内容
。conda

## 构建是独立的，因此应将该需求集视为参考，而非证明。

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

代码是否能运行
即使需求集解析成功，导入或运行

## 时仍可能失败。请使用

- **来运行 notebook。.** `pytorch`, `torchvision` 上游实际情况 `opencv` 结果反映的是你的 pip 配置为使用的那个软件包索引。其他索引上可能已有更新的 wheel 包，而且某个索引
  可能落后于公共软件包注册表。
  `conda-pins-proxy` 公共 CI
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` GitHub 托管的运行器使用公共软件包注册表。在那里运行成功)说明公共软件包注册表提供了哪些内容，但不能证明你自己机器上的索引
  也提供相同的文件。
- **通过 Git 安装的软件包.** 包含 URL 或路径的需求行会被
  有意拒绝，因此需求文件无法将检查器指向其他索引。 `etc/notebook-tests` 如果提前停止某次运行，请删除它留下的
- **文件夹，或者选择另一个位置来存放.** 。
  切勿安装软件包，永远不会从源代码构建
  任何内容，也不会运行 notebook 代码。
- **可在 Windows 和 Linux 上检查 Python 3.11、3.12、3.13、3.14 和 3.15。目标 Python 版本只是告知 pip 的一个数字。.** 供维护者审核的草案
  此文件夹中的任何内容都不会在 CI 中运行。
  中的工作流
- **特意不放在.** 中。
  此文件夹包含什么

路径 `.compat-check-work` 用途
检查器。它只使用 Python 标准库。 `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->