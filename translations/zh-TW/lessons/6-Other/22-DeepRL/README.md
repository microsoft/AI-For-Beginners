# 深度強化學習

強化學習 (RL) 被視為基本的機器學習典範之一，與監督式學習和非監督式學習並列。在監督式學習中，我們依賴已知結果的資料集；而 RL 則是以 <strong>從實作中學習</strong>. 為基礎。例如，第一次接觸電腦遊戲時，即使不知道遊戲規則，我們還是會開始玩；很快就能透過遊玩並調整行為來提升技巧。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/43)

若要執行 RL，我們需要：

* 一個 <strong>環境</strong> 或 <strong>模擬器</strong> 來設定遊戲規則。我們應該能在模擬器中進行實驗並觀察結果。
* 一個 <strong>獎勵函數</strong>, 用來指出實驗的成效。在學習遊玩電腦遊戲時，獎勵就是我們的最終分數。

代理程式會在多個回合中利用獎勵調整行為，但個別回合的表現不一定會改善。有些環境會在每次動作後提供回饋，其他環境則只提供稀疏或延遲的獎勵。單一獎勵不一定能反映較早的某個動作對最終結果的貢獻程度。

在 RL 中，我們通常會進行許多實驗。在每次實驗中，我們需要在遵循目前已學會的最佳策略 (<strong>利用</strong>) 與探索新的可能狀態 (<strong>探索</strong>).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) 是 OpenAI Gym 的持續維護後繼版本。它提供 CartPole 和 Mountain Car 等環境的通用介面；有些環境需要額外套件。請參閱 [基本使用指南](https://gymnasium.farama.org/introduction/basic_usage/) 以進行設定。

> 以下 CartPole 筆記本使用 Gymnasium，其中一個使用 TensorFlow，另外兩個使用 PyTorch。選用的視覺化功能需要安裝 `classic-control` 額外套件 (`pip install "gymnasium[classic-control]"`) 並具備顯示器。訓練結果會因執行而異，代理程式可能需要更多訓練，才能持續保持桿子平衡。

## CartPole 平衡

你們大概都看過像 *Segway* 或 <em>電動平衡車</em>. 這類現代平衡裝置。它們會根據加速度計或陀螺儀的訊號調整輪子，自動維持平衡。在本節中，我們將學習如何解決類似的問題——讓桿子保持平衡。這類似於馬戲團表演者在手上平衡一根桿子的情境，不過這裡的桿子只在一維方向上平衡。

簡化版的平衡問題稱為 **CartPole** 問題。在 CartPole 環境中，有一個可左右移動的水平滑塊，而目標是在滑塊移動時，讓立在滑塊上的垂直桿子保持平衡。

<img alt="a cartpole" src="../../../../../translated_images/zh-TW/cartpole.f52a67f27e058170.webp" width="200"/>

若要建立並使用這個環境，我們只需要幾行 Python 程式碼：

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
* `env.reset()` 會開始一個回合，並傳回第一個觀察值以及一個 `info` 包含額外資訊的字典。
* `env.step(action)` 會執行一個動作，並傳回五個值：下一個觀察值、獎勵、 `terminated`, `truncated` 以及 `info`.
  * `terminated` 表示 `True` 任務是否進入結束狀態。在 CartPole 中，當桿子傾斜過度或推車偏離中心太遠時，就會發生這種情況。
  * `truncated` 表示 `True` 外部限制（例如步數上限）是否讓回合停止。
  * 兩者任一成立都會結束回合，因此我們會持續迴圈，直到 `terminated or truncated`.

為什麼有兩個旗標？超過時間限制時，桿子原本可能還能繼續保持平衡，因此學習演算法可以使用自己的估計來預測未來仍可獲得的獎勵。以自己對未來獎勵的估計來學習，而不是等待實際獎勵，稱為 <strong>自舉</strong>. 跌倒後就無法再獲得任何獎勵，因此也沒有東西需要估計。你會在 Actor-Critic 筆記本中再次看到這個概念。

這個範例不需要顯示器，並使用隨機策略，因此不會訓練代理程式。若要開啟視覺化視窗，請另外建立一個環境，並使用 `render_mode="human"`；渲染需要相容的顯示器和 classic-control 相依套件。

> 許多較舊的教學內容是依據較早版本的 `gym` 套件撰寫，該版本的 `step()` 會傳回四個值。如果你看到 `ValueError: too many values to unpack (expected 4)`，表示程式碼預期會收到四個值；如上所示，Gymnasium 會傳回五個值。

在上面的範例中，每一步都會執行隨機動作，因此實驗很快就結束：

![無法保持平衡的 CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

RL 演算法的目標是訓練一個模型，也就是所謂的 <strong>策略</strong> &pi; ，根據給定的狀態傳回動作。我們也可以將策略視為機率分布，例如，對於任意狀態 *s* 和動作 *a* 它會傳回應採取動作 &pi;(*a*|*時，狀態*) 所對應的機率，也就是我們應該在 *a* 狀態下採取動作 *s*.

## 策略梯度演算法

建立策略最直觀的方法，是建立一個以狀態為輸入並傳回對應動作的神經網路 (更精確地說，是傳回所有動作的機率)。從某種角度來看，這類似一般的分類任務，主要差異在於我們事先不知道每一步應該採取哪些動作。

這裡的想法是估計這些機率。每一步我們都會計算 <strong>折扣回報</strong>: 也就是該步的獎勵加上未來獎勵，並以連續遞增次方的 &gamma; (加權，例如 0.99)。因此，從該步來看，越遠的未來獎勵權重越低。策略更新會提高與較高回報相關的動作機率。

> 若要進一步了解策略梯度演算法並觀看實際範例，請參閱 [範例筆記本](CartPole-RL-TF.ipynb).

## Actor-Critic 演算法

策略梯度方法的改良版本稱為 **Actor-Critic**. 其核心概念是訓練神經網路，讓它傳回兩項結果：

* 決定採取哪個動作的策略。這個部分稱為 **Actor（行動者）**
* 估計我們在此狀態下可獲得的總獎勵；這個部分稱為 **Critic（評論者）**.

不同於 [GAN](../../4-ComputerVision/10-GANs/README.md)中互相對抗的角色，Actor 和 Critic 會彼此合作：Critic 估計預期回報並協助訓練 Actor。它們也可以共用部分網路層。

由於我們同時知道實驗中的實際累積獎勵，以及 Critic 傳回的結果，因此很容易建立一個損失函數來最小化兩者之間的差異。這會得到 <strong>評論者損失</strong>. 我們可以使用與策略梯度演算法相同的方法計算 <strong>行動者損失</strong> 。

執行其中一種演算法後，CartPole 預期會有如下表現：

![能保持平衡的 CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## 基於價值的 RL：深度 Q 網路 (DQN)

包含 Actor-Critic 在內的策略梯度方法會直接學習 <strong>策略</strong> 。另一類 RL 演算法則會學習每個動作的 <strong>價值</strong> ，再根據這些價值推導策略。

核心概念是 **Q 函數** (Q 代表 <em>品質</em>). *Q*(*s*, *a*) 表示我們在狀態 *a* 下採取動作 *s*, ，然後盡可能持續遊玩時，預期能獲得的折扣總獎勵。如果我們知道 *Q*, ，策略就很簡單：在每個狀態中，只要選擇價值最高的動作即可：

```
π(s) = argmax over a of Q(s, a)
```

> ✅ 在 Actor-Critic 一節中， *Critic* 會估計 <strong>狀態</strong> *V*(*s*)的價值。Q 函數的概念類似，但它估計的是 **狀態－動作配對**, 的價值，因此我們不需要另外使用 Actor，也能在動作之間做選擇。

### 貝爾曼方程式

Q 函數具有良好的遞迴特性。在狀態 *a* 下採取動作 *s* 的價值，是立即獲得的獎勵 *r* 加上下一個狀態中最佳動作的折扣價值 *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

此處的 &gamma; 是我們在策略梯度中使用的相同折扣因子。傳統的 **Q-learning** 會將 *Q* 儲存在表格中 (每個狀態各一列，每個動作各一欄) ，並反覆將每個項目的值推近這個方程式右側的值。學習率 &alpha; 則會控制每次更新的幅度：

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

只有在狀態數量很少時，表格才適用。CartPole 的狀態由 4 個連續數值組成，因此狀態數量無限。 **深度 Q 網路 (DQN)** 的想法是以神經網路取代表格，將狀態作為輸入，並為每個動作輸出一個 Q 值 (以 CartPole 為例，就是兩個數值：「向左推」和「向右推」)。我們會像訓練迴歸模型一樣訓練它，目標值則來自貝爾曼方程式：

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

此筆記本使用 **Huber 損失** (`smooth_l1_loss` ，並採用預設閾值 1)：誤差較小時呈二次形式，誤差較大時呈線性形式，因此偶發的大誤差不會像平方誤差那樣造成太大影響。只有 `terminated` 會截斷未來獎勵。時間限制造成的截斷會結束回合迴圈，但仍可從最後的觀察值進行自舉。

### 讓 DQN 能夠運作的技巧

以網路自己的預測來訓練網路並不穩定，因為學習期間目標值會不斷變動，而且同一回合中連續的步驟高度相關 (不像一般資料集裡經過洗牌的範例)。由 DeepMind 在 [Atari 遊戲上的成果](https://www.nature.com/articles/nature14236)推廣的 DQN 演算法，使用三項技巧來處理這個問題：

* <strong>經驗回放緩衝區</strong>. 我們會儲存每一筆轉移 (*s*, *a*, *r*, *s'*, *terminated*) 到大型記憶體中，並從中隨機抽取小批次進行訓練。這能降低批次中範例之間的相關性，並讓每筆經驗重複使用多次。
* <strong>目標網路</strong>. 我們保留網路的第二份副本，僅用來計算目標值，並緩慢更新它 (每隔一段時間複製一次權重，或在每一步稍微調整權重)。目標值會暫時保持不變，讓迴歸問題穩定得多。
* **&epsilon;貪婪探索**. 以機率 &epsilon; 採取隨機動作，否則就採取 Q 值最高的動作。一開始我們會將 &epsilon; 設為接近 1 (，大多進行 <strong>探索</strong>) ，然後逐漸降低此值 (，愈來愈多地進行 <strong>利用</strong>)，這正是本課一開始討論的平衡取捨。

### 基於價值與基於策略的方法

| | <strong>基於價值</strong> (Q-learning、DQN) | <strong>基於策略</strong> (策略梯度、Actor-Critic) |
|---|---|---|
| 網路學習的內容 | 每個動作的 Q 值 | 每個動作的機率 (Actor-Critic 另會學習狀態價值) |
| 動作的選擇方式 | 選擇 Q 值最高的動作 (策略是 <em>隱含的</em>) | 從策略網路取樣 (策略是 <em>明確的</em>) |
| 動作空間 | 僅限離散動作 (需要對動作取最大值) | 離散或連續 |
| 探索 | &epsilon;手動加入的貪婪探索 | 來自策略本身的隨機性 |
| 資料重複使用 | 高——舊經驗仍然有用 (經驗回放緩衝區) | 低——通常每筆經驗只用於一次更新 |
| 典型弱點 | 可能不穩定，且對超參數敏感 | 變異數高，需要許多回合 |

**該選哪一種?** DQN 適用於動作數量少且離散的情況，例如讓 CartPole 推車向左或向右。若動作是連續的，例如機器人關節的扭矩，請考慮專為連續動作設計的策略梯度或 Actor-Critic 方法。此表描述的是這些入門實作，並非各方法的所有變體。

## ✍️ 練習：策略梯度、Actor-Critic 與 DQN

請透過以下筆記本繼續學習：

* [使用 TensorFlow 的 RL](CartPole-RL-TF.ipynb)
* [使用 PyTorch 的 RL](CartPole-RL-PyTorch.ipynb)
* [深度 Q 網路 (DQN) （使用 PyTorch）](CartPole-DQN-PyTorch.ipynb)

### DQN 執行紀錄

**完整執行，2026 年 12 月 12 日:** 全部 11 個程式碼儲存格均在全新且無網路連線的 Linux Docker 容器中執行，使用 Python 3.12.16、PyTorch 2.15.0+cu132 (僅使用 CPU)、Gymnasium 1.4.0、NumPy 1.26.4 和 Matplotlib 3.9.4。容器限制為使用兩個 CPU；PyTorch 使用一個 CPU 執行緒。訓練種子 0 執行了全部 400 個回合和 46,301 個環境步驟。訓練耗時 83.2 秒；整份筆記本執行時間為 89.688 秒。

所選檢查點在訓練期間的最佳 20 集平均值為 282.4。在 10 個獨立的評估回合中 (種子 10000-10009)，貪婪策略的平均獎勵為 277.6，標準差為 60.3，範圍為 188-420。50 回合的隨機基準 (種子 10000-10049) 平均獎勵為 20.2，標準差為 8.0，範圍為 9-50。筆記本中包含實際輸出和訓練圖表。本次執行的表現優於隨機動作，但 <strong>並未</strong> 在 500 步上限內解決 CartPole。

**未執行:** GPU 執行、互動式算繪、其他作業系統，以及選做的挑戰實驗。這些結果僅代表一次訓練所使用的隨機種子，不代表不同種子間的可靠性，也不保證在其他電腦上能得到相同結果。

## 其他強化學習任務

強化學習如今是快速發展的研究領域。以下是一些有趣的強化學習範例：

* 教電腦玩 **Atari 遊戲**. 智能體可以使用螢幕影像作為觀測，並透過 CNN 擷取特徵；環境則會提供獎勵。Atari 環境需要另外安裝 `ale-py` 套件；請參閱 [Arcade Learning Environment 安裝指南](https://ale.farama.org/getting-started/).
* 教電腦玩棋類遊戲，例如西洋棋和圍棋。2017 年， **AlphaZero** 透過與自己對弈，從零開始學會了西洋棋、將棋和圍棋，並在每一步持續進步。
* 在業界，強化學習會用於根據模擬建立控制系統。Microsoft 的 Project Bonsai 就是為此打造，但目前已不再提供 (其產品頁面已移除).

## 結論

我們介紹了三種根據獎勵訓練智能體的方法：策略梯度、演員評論家學習和深度 Q 網路。結果會受到環境、演算法和隨機因素影響，因此訓練不一定每次都會成功。這在強化學習中很正常；增加訓練次數或嘗試其他設定，都是訓練過程的一部分。

若要公平地評估智能體：

* 記錄你使用的程式庫版本、超參數、環境和隨機種子。
* 在不同的回合中測試訓練好的策略，並使用訓練時未用過的種子。
* 將它與隨機選擇動作的智能體進行比較。
* 使用多個回合和多次訓練執行，回報報酬的平均值和分布範圍，不要只報告最佳分數。

隨機種子可以讓訓練過程更容易重現，但在其他硬體或軟體上，結果仍可能有所不同。

這只是你踏上強化學習之旅的起點。以下的挑戰和作業能讓你練習，而參加專門的課程則是深入學習的最佳方式。

## 🚀 挑戰

探索「其他強化學習任務」一節中列出的應用，並嘗試實作其中一項!

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## 複習與自學

透過我們的課程進一步了解傳統強化學習： [初學者機器學習課程](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

觀看 [這部很棒的影片](https://www.youtube.com/watch?v=qv6UVOQ0F44) 了解電腦如何學會玩超級瑪利歐。

## 作業： [訓練 Mountain Car](lab/README.md)

這份作業的目標是在另一個 Gymnasium 環境中訓練智能體： [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->