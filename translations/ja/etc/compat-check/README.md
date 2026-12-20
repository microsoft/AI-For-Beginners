# Python互換性チェッカー

コースでPythonのバージョンを変更する前に、
次の点を確認するには、このフォルダーを使います。 **あるレーンのすべての要件ファイルを、
そのPython用のwheelからインストールできるか?**

このチェッカーはpipのリゾルバーに問い合わせます。パッケージのインストールも、
ソースからのビルドも、ノートブックのコードの実行もしません。そのため、Pythonが1つだけの
ノートPCでも、WindowsとLinux上のPython 3.11、3.12、3.13、3.14、3.15を判定できます。
対象のPythonは、pipに指定する数値にすぎません。

> **メンテナーによるレビュー用の草案.** このフォルダー内のものは、CIでは実行されません。
> ワークフローは `ci-draft/` の外に `.github/` 意図的に置かれています。

## このフォルダーの内容

| パス | 用途 |
|---|---|
| `check_lane.py` | チェッカー本体。Python標準ライブラリのみを使用します。 |
| `lanes.json` | レーン定義、要件セット、プラットフォーム、想定される失敗の一覧。 |
| `fixtures/` | 記録済みのリゾルバー実行結果。テストと `--from-fixtures` をオフラインで実行できます。 |
| `tests/` | オフラインの単体テスト。pipは起動しません。 |
| `ci-draft/lane-checks.yml` | GitHub Actionsワークフローの草案。現在は有効ではありません。 |

## レーンを実行する

1. リポジトリのルートで、チェッカー用の小さな環境を作成します。
   Python 3.10以降を使ってください。単体テストは3.10、3.11、3.12、3.13、3.14、3.15でパスします。
   それより古いバージョンは試していません。レーンのPythonを
   インストールする必要はありません。

   ```powershell
   python -m venv .venv-compat
   ```

   LinuxまたはmacOSでは `python3 -m venv .venv-compat`を使い、
   `./.venv-compat/bin/python` 以下のコマンドで示されている箇所で実行します
   `.\.venv-compat\Scripts\python.exe`。このチェッカーにはpipの `--report`
   オプションが必要です。テスト済みのpipは26.1と26.3のみなので、pip 26以降を使ってください。

2. 1つのレーン、またはすべてのレーンを確認します。

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. 各要件ファイルのステータス行を確認します (下の表を参照)してください。
   終了コードは、 `0` すべてのファイルの解決に成功した場合、または想定どおり失敗した場合は `1`
   、レーンの確認に失敗した場合は `2` 、ツール、
   インデックス、または `lanes.json`に問題がある場合は `2` です。これはレーンの結果を示すものではありません。もう一度実行してください。

pipはパッケージインデックスを **各自のpip設定から読み込みます。**. このチェッカーは
インデックスオプションを受け付けず、インデックスのアドレスを表示したりファイルに書き込んだりすることもありません。
このフォルダー内のファイルに、インデックスアドレス、トークン、認証情報を追加しないでください。
結果を読む

## ステータス

| 意味 | このPythonとプラットフォーム向けに、すべてのパッケージのwheelが見つかりました。 |
|---|---|
| `RESOLVES` | 少なくとも1つの要件に、インストール可能なwheelがありません。ブロッカー行にはパッケージ、バージョン、理由が示されます |
| `NO WHEEL FOR <platform>` | たとえば (、このタグに対応するwheelがない、またはリリース候補しかない、などです。 `Requires-Python`すべてのパッケージにwheelはありますが、指定されたバージョンをすべて同時に満たせません。競合するパッケージが示されます。). |
| `CONFLICT` | このセットは、 |
| `EXPECTED-FAIL` | で失敗するとされており、その理由が表示されます。 `lanes.json` 想定される失敗として記載されたセットが解決できるようになりました。 |
| `UNEXPECTED-PASS` | から削除して、成功を祝いましょう。 `expected_fail` ツールまたはインデックスに問題がありました |
| `ERROR` | （タイムアウト、HTTPエラーなど） (。もう一度実行してください。)パッケージ表には、解決された各パッケージのバージョンとwheelタグが表示されます。 |

要件ファイルに記載されているパッケージには、
が付いています。それ以外のパッケージは `*` 依存関係として取得されました。
ブロッカーに

が付いている場合、その依存パッケージはpipが `(needed by <package>)` 別のパッケージを介して満たしたものです。pipがリリースをスキップしたという注記には、
各リリースがどのプロジェクトに属するかは記載されません。そのためチェッカーは、その注記をこの種のブロッカーには使用しません。また、複数の要件をまとめて実行した際に見つかったブロッカーにも使用しません。代わりに
そのパッケージに別のPythonが必要だとpip自体が示した場合を除き、
を報告します。チェッカーがこの注記を使うのは、要件を1つだけpipに問い合わせた場合です。
`no-wheel` 単一要件の実行を省略する
がその理由です。
したがって、最新リリースに別のPythonが必要なパッケージは、 `--no-diagnose`として表示されます。
あるPythonでの全体像を把握するには、要件ファイルを直接確認してください。 `no-wheel`.

複数のPythonとプラットフォームのマトリックスを埋めるには

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

時間がかかりますが、 (各セルを保存し、
`--record` すでに保存済みのセルはスキップします `--reuse` 。):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

すべての要件セット、プラットフォーム、レーンを表示するには、 `--list` を使います。

## 仕組み

各セル（ (要件セット1つ、Python 1つ、プラットフォーム1つ）ごとに、) チェッカーは

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

を実行し、pipの出力からJSONレポートを読み取ります。インストールは行わず、
ダウンロードアドレスを含む (レポートはメモリー上で加工されるため、) アドレスがファイルに書き込まれることはありません。
低コストで済む理由

- **インデックスから取得するのはパッケージのメタデータだけなので、:** pipは解決のために大きなwheelをダウンロードしません。
  パッケージを
- **受講者のノートPC上でコンパイルすべきではない理由。ソース配布しかないパッケージは「wheelなし」とみなされます。 `--only-binary=:all:`:** 環境マーカー
  チェッカーは、対象プラットフォームに適用される
- **などの値をpipに伝えます。上書きできるのは、:** に記載されたマーカーのみです。 `sys_platform`,
  `os_name` スキップされた行
  たとえば `allowed_marker_overrides` 、対象のPythonでその行自体のマーカーが偽の場合（
- **3.15で確認した場合など）、:** pipはエラーを出さずにその行をスキップします。チェッカーはスキップされた行ごとに (を表示するため、マーカーによってwheel不足が誤って隠されることはありません。pipに明確に失敗させるには、
  下限バージョンを通常の指定として残し、マーカーは付けないでください。 `foundry-local-sdk>=2.5.0; python_version < "3.15"` 原因を特定する),
  ファイル全体の解決に失敗した場合、チェッカーは各要件を `note:` 単独でテストし、失敗したものを取り除いて、残りを再度解決します。
  この方法で、1回のレーン実行で複数のブロッカーを示せます
  また、実際の競合と
- **wheel不足を区別できます。:** リリース候補
  プレリリース版しかインストールできない場合、セットが
  で (を要求している場合を除き、ステータスは
  になります。).
- **プラットフォーム:** 「名前」の欄にある
  名称 `NO WHEEL` 意味 `pre` x86-64のWindows。 `lanes.json`.

### 最も古い一般的なwheelタグを使うLinux。

| 現在のglibcを使うLinux。Linuxのレーンではこちらを使用してください。NumPy 2.3以降は `lanes.json` | と |
|---|---|
| `win_amd64` | のwheelのみを公開しているため、 |
| `manylinux2014_x86_64` | では誤って「wheelなし」と判定されます。 |
| `manylinux_2_28_x86_64` | Appleシリコン搭載Mac。 `manylinux_2_27` レーンを変更する `manylinux_2_28` すべての設定は `manylinux2014_x86_64` にあります。 |
| `macosx_14_0_arm64` | 要件セットを追加するには、 |

## の下に項目を追加します。

それを `lanes.json`.

1. ファイル、 `requirement_sets`condaファイルの
   リスト、または行を直接並べたリストのいずれかに指定します。 (`"file": "requirements.txt"`)レーンで使うには、その名前をレーンの `pip:` に追加します。これらのセットは解決できる必要があります。
   (`"file": "environment.yml", "section": "pip"`)既知の問題を記録するには、セットを
   (`"inline": ["numpy>=2"]`).
2. に移し、 `sets`パッケージと少なくとも1文の理由を記載します。
3. もう一度レーンを実行します。ブロッカーが解消されると、 `expected_fail` が表示されます。これは
   と計画を更新する合図です。

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. テスト用に実行結果を記録する `UNEXPECTED-PASS`,
   フィクスチャは、すべてのアドレスを削除したリゾルバーの応答です。pipを実行するたびに、フィクスチャには要件行、終了コード、pipのエラーテキスト、 `lanes.json` 加工済みレポートが保存されます。レポートにはパッケージ名、バージョン、wheelファイル名、およびそのパッケージが

## 直接指定されたか、yankedか、

による制限を受けたかが記録されます。ダウンロード
アドレス、ファイルハッシュ、インデックスアドレス、ローカルパスは保存されません。
または要件ファイルを変更した後に、再記録してください。
pipやネットワークを使わずに再生できます。 `Requires-Python`要件行、Pythonバージョン、プラットフォーム、マーカーの上書きが変更されると、フィクスチャは「古い」とみなされます。チェッカーは推測せず、そのことを通知します。
テストを実行する
テストはオフラインで実行されます。また、配布されるファイルにURL、 `lanes.json` ダウンロードリンク、ファイルハッシュ、ローカルパスが含まれていないことも確認します。

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

チェッカーで判断できないこと

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Condaパッケージ
およびcondaファイル内の
はpipパッケージではないため、確認対象外です。この

## セットは、同じバージョン指定についてpipに問い合わせるだけです

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

など。condaの
ビルドは別個のものなので、このセットは証明ではなく参考として扱ってください。

## コードが実行できるかどうか

- **解決できたセットでも、インポート時や実行.** `pytorch`, `torchvision` 時に失敗することがあります。ノートブックを実行するには `opencv` を使ってください。
  上流の実情
  `conda-pins-proxy` 結果は、pipの
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` 設定先のパッケージインデックスについてのものです。別のインデックスにはより新しいwheelがある可能性があり、)インデックスの内容が公開レジストリに追いついていない場合もあります。
  公開CI
- **GitHubホスト型ランナーは公開レジストリを使います。そこでの成功は、公開レジストリから取得できる内容を示します。.** ただし、各自のマシン上のインデックスから同じファイルを取得できることを証明するものではありません。
  Gitからインストールするパッケージ `etc/notebook-tests` URLやパスを含む要件行は、
- **チェッカーが別のインデックスに誘導されないよう、意図的に拒否されます。.** 実行を途中で止めた場合、残された
  フォルダーを削除するか、
  別の保存先を選んでください。
- **後から.** を実行してください。
  行うには
  を選んでください。
- **使う.** 指定する
  にする

確認する `.compat-check-work` を残す
設定できます。 `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->