# 深度強化學習

強化學習 (RL) 被視為基本機器學習範式之一，與監督式學習及非監督式學習並列。在監督式學習中，我們依賴具有已知結果的資料集；而 RL 則建基於 <strong>從實踐中學習</strong>. 例如，當我們第一次接觸一款電腦遊戲時，即使不知道遊戲規則，也會開始玩；很快便能單靠遊玩和調整行為的過程，提升自己的技巧。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/43)

要執行 RL，我們需要：

* 一個 <strong>環境</strong> 或 <strong>模擬器</strong> 用來設定遊戲規則。我們應能在模擬器中進行實驗，並觀察結果。
* 一個 <strong>獎勵函數</strong>, 用來指出實驗進行得有多成功。以學習玩電腦遊戲為例，獎勵便是我們的最終分數。

代理會利用獎勵，在多個回合中調整自己的行為，但個別回合未必會有所改善。有些環境會在每次動作後提供回饋，另一些則只會提供稀疏或延遲的獎勵。單一獎勵未必能反映較早前的動作對最終結果有多大影響。

在 RL 過程中，我們通常會進行許多實驗。每次實驗中，我們都需要在遵循目前已學會的最佳策略 (<strong>利用</strong>) 和探索新的可能狀態 (<strong>探索</strong>).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) 是 OpenAI Gym 的持續維護後繼版本。它為 CartPole 和 Mountain Car 等環境提供通用介面；部分環境需要額外套件。設定方法請參閱 [基本使用指南](https://gymnasium.farama.org/introduction/basic_usage/) 。

> 以下 CartPole 筆記本使用 Gymnasium。當中一個使用 TensorFlow，另外兩個使用 PyTorch。選擇性視覺化功能需要 `classic-control` 額外套件 (`pip install "gymnasium[classic-control]"`) 及顯示器。訓練結果會因執行而異，代理可能需要更多訓練，才能持續讓杆保持平衡。

## 平衡 CartPole

大家大概都見過現代平衡裝置，例如 *Segway* 或 <em>電動平衡車</em>. 它們會根據加速計或陀螺儀發出的訊號調整車輪，自動保持平衡。在本節中，我們會學習如何解決一個類似問題——平衡一根杆。這就像馬戲團表演者需要用手平衡一根杆，但這裡的杆只會在一維方向上傾斜。

平衡問題的簡化版本稱為 **CartPole** 問題。在 CartPole 世界中，我們有一個可以向左或向右移動的水平滑車，目標是在滑車移動時，讓其頂部的垂直杆保持平衡。

<img alt="a cartpole" src="../../../../../translated_images/zh-MO/cartpole.f52a67f27e058170.webp" width="200"/>

要建立和使用這個環境，只需要幾行 Python 程式碼：

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

每個環境都可以用完全相同的方式存取：
* `env.reset()` 會開始一個回合，並傳回第一個觀察值及一個 `info` 包含額外資訊的字典。
* `env.step(action)` 會採取一個動作，並傳回五個值：下一個觀察值、獎勵、 `terminated`, `truncated` 以及 `info`.
  * `terminated` 表示 `True` 任務到達終止狀態。對 CartPole 而言，當杆傾斜過大，或滑車離中心太遠時，就會發生這種情況。
  * `truncated` 表示 `True` 外部限制（例如最大步數）令回合停止。
  * 任何一種情況都會結束回合，因此我們會不斷迴圈，直到 `terminated or truncated`.

為甚麼有兩個旗標？達到時間限制時，杆可能仍能繼續保持平衡，因此學習演算法可以使用自身的估算，估計尚未取得的獎勵。以自己對未來獎勵的估算來學習，而不是等待實際獎勵，稱為 <strong>自舉法</strong>. 跌倒後便不可能再取得獎勵，因此也沒有東西需要估算。你會在演員－評論家筆記本中再次見到這個概念。

這個範例不使用顯示器，並採用隨機策略，因此不會訓練代理。如要開啟視覺視窗，請建立一個獨立環境，並使用 `render_mode="human"`；渲染需要相容的顯示器及 classic-control 相依套件。

> 許多較舊的教學內容都是為早期版本的 `gym` 套件編寫，當時 `step()` 會傳回四個值。如果你看到 `ValueError: too many values to unpack (expected 4)`，表示程式碼預期會有四個值；如上所示，Gymnasium 會傳回五個值。

在上面的範例中，我們每一步都會採取隨機動作，因此實驗很快便結束：

![失衡的 CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

RL 演算法的目標是訓練一個模型，即所謂的 <strong>策略</strong> &pi; ，用來根據指定狀態傳回相應動作。我們亦可以將策略視為機率分佈，例如，對任何狀態 *s* 及動作 *a* ，它會傳回應採取動作 &pi;(*a*|<em>時處於狀態</em>) s <em>的機率</em> ，也就是在狀態 *s*.

## 策略梯度演算法

建立策略最直觀的方法，是建立一個以狀態作為輸入，並傳回相應動作的神經網絡 (更準確來說，是傳回所有動作的機率)。從某種意義上說，這類似一般的分類任務，但有一個重大分別：我們事先不知道每一步應該採取哪些動作。

這裡的想法是估算這些機率。每一步我們都會計算一個 <strong>折扣回報</strong>: 即該步的獎勵加上未來獎勵，並按連續次方的 &gamma; (折扣因子（例如 0.99）)加權。因此，從該步的角度來看，越遠的未來獎勵權重越低。策略更新會提高與較高回報相關動作的可能性。

> 如要深入了解策略梯度演算法並查看實際示範，請參閱 [範例筆記本](CartPole-RL-TF.ipynb).

## 演員－評論家演算法

策略梯度方法的改良版本稱為 **演員－評論家**. 其背後的主要想法是訓練神經網絡，讓它傳回兩項內容：

* 決定採取哪個動作的策略。這部分稱為 <strong>演員</strong>
* 對我們在此狀態下預期可取得的總獎勵的估算——這部分稱為 <strong>評論家</strong>.

與 [GAN](../../4-ComputerVision/10-GANs/README.md)中的對抗角色不同，演員和評論家會互相合作：評論家估算預期回報，並協助訓練演員。它們可以共用部分網絡層。

由於我們同時知道實驗中的實際累積獎勵，以及評論家傳回的結果，因此很容易建立一個損失函數，以盡量減少兩者之間的差異。這樣便會得到 <strong>評論家損失</strong>. 我們可以用相同的方法計算 <strong>演員損失</strong> ，就像策略梯度演算法一樣。

執行其中一種演算法後，我們可以預期 CartPole 會有以下表現：

![保持平衡的 CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## 基於價值的 RL：深度 Q 網絡 (DQN)

包括演員－評論家在內的策略梯度方法會直接學習 <strong>策略</strong> 。另一類 RL 演算法則會學習每個動作的 <strong>價值</strong> ，然後根據這些價值推導出策略。

核心概念是 **Q 函數** (Q 代表 <em>品質</em>). *Q*(*s*, *a*) 是我們採取動作 *a* 時，在狀態 *s*, 之後盡可能繼續遊玩，預期可取得的折扣總獎勵。如果我們知道 *Q*, ，策略便十分簡單——在每個狀態下，只需選擇價值最高的動作：

```
π(s) = argmax over a of Q(s, a)
```

> ✅ 在演員－評論家一節中， <em>評論家</em> 會估算 <strong>狀態</strong> *V*(*s*)的價值。Q 函數與此相似，但它估算的是 **狀態－動作配對**, 的價值，讓我們無須另外設置演員，便能在不同動作之間作出選擇。

### 貝爾曼方程

Q 函數具有很好的遞迴特性。採取動作 *a* 時處於狀態 *s* 的價值，是我們即時取得的獎勵 *r* ，加上下個狀態中最佳動作的折扣價值 *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

這裡的 &gamma; 是我們在策略梯度中使用的相同折扣因子。傳統的 **Q-learning** 會把 *Q* 儲存在表格中 (每個狀態佔一列，每個動作佔一欄) ，並不斷將每個表格項目微調至接近此方程右側的值。學習率 &alpha; 會控制每次更新的幅度：

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

只有狀態數目很少時，表格才行得通。CartPole 的狀態由 4 個連續數值組成，因此有無限多個狀態。 **深度 Q 網絡 (DQN)** 的概念，就是以神經網絡取代表格，輸入狀態並傳回每個動作各自的 Q 值 (對 CartPole 而言是兩個數值：「向左推」和「向右推」)。我們會像訓練迴歸模型一樣訓練它，目標值則來自貝爾曼方程：

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

此筆記本使用 **Huber 損失** (`smooth_l1_loss` 及其預設閾值 1)：誤差較小時採用二次函數，誤差較大時採用線性函數，因此偶爾出現的大誤差不會像平方誤差那樣造成太大影響。只有 `terminated` 會截斷未來獎勵。時間限制截斷會結束回合迴圈，但仍可根據最後的觀察值進行自舉。

### 令 DQN 能夠運作的技巧

以網絡自身的預測來訓練網絡並不穩定，因為學習期間目標值會不斷變動，而且同一回合中連續的步驟高度相關 (不像一般資料集中經過隨機打亂的範例)。因 Atari 遊戲成果而聞名的 DQN 演算法 [DeepMind 在 Atari 遊戲上的成果](https://www.nature.com/articles/nature14236)採用三項方法來處理這個問題：

* <strong>重播緩衝區</strong>. 我們會把每次狀態轉移 (*s*, *a*, *r*, *s'*, *terminated*) 儲存在大型記憶體中，再從中隨機抽取小批次進行訓練。這樣可以減少批次中範例之間的相關性，也讓每次經驗能重複使用多次。
* <strong>目標網絡</strong>. 我們會保留網絡的第二個副本，只用來計算目標，並緩慢更新它 (不時複製權重，或在每一步稍微混合權重)。目標值會在一段時間內保持不變，令迴歸問題穩定得多。
* **&epsilon;-貪婪探索**. 我們會以 &epsilon; 的機率採取隨機動作，否則便採取 Q 值最高的動作。我們會從 &epsilon; 接近 1 (（即大部分時間進行 <strong>探索</strong>) ）開始，並逐漸降低這個機率，讓我們愈來愈多地 (利用 <strong>已知結果</strong>)，這正是本課開始時討論的平衡取捨。

### 基於價值與基於策略的方法

| | <strong>基於價值</strong> (Q-learning、DQN) | <strong>基於策略</strong> (策略梯度、演員－評論家) |
|---|---|---|
| 網絡學習的內容 | 每個動作的 Q 值 | 每個動作的機率 (演員－評論家方法還會學習狀態價值) |
| 動作的選擇方式 | Q 值最高的動作 (策略是 <em>隱含的</em>) | 從策略網絡中抽樣 (策略是 <em>明確的</em>) |
| 動作空間 | 只支援離散動作 (需要對動作取最大值) | 支援離散或連續動作 |
| 探索 | &epsilon;-貪婪，需自行加入 | 來自策略本身的隨機性 |
| 資料重用 | 高——舊經驗仍然有用 (重播緩衝區) | 低——通常每次經驗只用於一次更新 |
| 常見弱點 | 可能不穩定，且對超參數十分敏感 | 方差較高，需要許多回合 |

**應該選哪一種?** 對於少量離散動作，例如將 CartPole 滑車向左或向右推，DQN 是一個可行選項。對於連續動作，例如機械人關節的扭矩，可考慮專為連續動作設計的策略梯度或演員－評論家方法。此表描述的是這些方法的入門實作，並非每種方法的所有變體。

## ✍️ 練習：策略梯度、演員－評論家及 DQN

請在以下筆記本中繼續學習：

* [TensorFlow 中的 RL](CartPole-RL-TF.ipynb)
* [PyTorch 中的 RL](CartPole-RL-PyTorch.ipynb)
* [深度 Q 網絡 (DQN) （PyTorch）](CartPole-DQN-PyTorch.ipynb)

### DQN 執行紀錄

**完整執行，2026 年 12 月 12 日:** 全部 11 個程式碼儲存格均在全新的 Linux Docker 容器中成功執行，期間沒有網絡存取；使用 Python 3.12.16、PyTorch 2.15.0+cu132 (僅使用 CPU)、Gymnasium 1.4.0、NumPy 1.26.4 及 Matplotlib 3.9.4。容器限制為兩個 CPU；PyTorch 使用一個 CPU 執行緒。訓練使用種子 0，完成全部 400 個回合及 46,301 個環境步驟。訓練耗時 83.2 秒；整本筆記本耗時 89.688 秒。

所選檢查點的最佳 20 集訓練平均回報為 282.4。在 10 個獨立評估回合 (隨機種子 10000-10009)中，貪婪策略的平均回報為 277.6，標準差為 60.3，範圍為 188-420。50 回合隨機基準策略使用 (隨機種子 10000-10049) 所得的平均回報為 20.2，標準差為 8.0，範圍為 9-50。Notebook 中包含實際輸出和訓練圖表。這次執行的表現優於隨機動作，但並 <strong>未能</strong> 在 500 步上限內解決 CartPole。

**未執行:** GPU 執行、互動式呈現、其他作業系統，以及可選的挑戰實驗。這些結果只反映一次訓練所用的隨機種子，並不代表不同種子下的可靠性，也不保證在其他電腦上能取得相同結果。

## 其他強化學習任務

強化學習現時是快速發展的研究領域。以下是一些有趣的強化學習例子：

* 教電腦玩 **Atari 遊戲**. 智能體可以使用畫面影像作為觀測資料，並以 CNN 擷取特徵；環境則提供獎勵。Atari 環境需要另外安裝 `ale-py` 套件；請參閱 [Arcade Learning Environment 安裝指南](https://ale.farama.org/getting-started/).
* 教電腦玩棋類遊戲，例如國際象棋和圍棋。2017 年， **AlphaZero** 透過與自己對弈，從零開始學會了國際象棋、日本將棋和圍棋，並在每一步中不斷進步。
* 在業界，強化學習用於根據模擬建立控制系統。Microsoft 的 Project Bonsai 原本就是為此而建，但現已不再提供 (其產品頁面已被移除).

## 結論

我們介紹了三種根據獎勵訓練智能體的方法：策略梯度、演員—評論家學習和深度 Q 網絡。結果取決於環境、演算法和隨機選擇，因此訓練不一定每次都能成功。這在強化學習中很正常；增加訓練次數或嘗試其他設定，也是研究的一部分。

要公平地評估智能體：

* 記錄所用的程式庫版本、超參數、環境和隨機種子。
* 使用未曾用於訓練的種子，在獨立回合中測試已訓練的策略。
* 將其與採取隨機動作的智能體作比較。
* 在多個回合和多次訓練中，報告回報的平均值和分佈範圍，而不只報告最佳分數。

隨機種子令訓練過程更容易重現，但在其他硬件或軟件上，結果仍可能有所不同。

這只是你探索強化學習之旅的起點。以下的挑戰和作業讓你有機會練習；若想深入學習，參加專門課程是最佳方法。

## 🚀 挑戰

探索「其他強化學習任務」一節所列的應用，並嘗試實作其中一項!

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## 複習及自學

透過我們的課程進一步了解傳統強化學習： [初學者機器學習課程](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

觀看 [這段精彩影片](https://www.youtube.com/watch?v=qv6UVOQ0F44) 了解電腦如何學會玩 Super Mario。

## 作業： [訓練 Mountain Car](lab/README.md)

在這份作業中，你的目標是在另一個 Gymnasium 環境中訓練智能體： [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->