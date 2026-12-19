# 深度強化學習

強化學習 (RL) 被視為機器學習的基本範式之一，與監督式學習和非監督式學習並列。在監督式學習中，我們依靠已知結果的資料集；而 RL 則建基於 <strong>從實踐中學習</strong>. 例如，當我們初次接觸一款電腦遊戲時，即使不知道遊戲規則，也會開始遊玩；很快便能單靠遊玩的過程，以及調整自己的行為來提升技巧。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/43)

要進行 RL，我們需要：

* 一個 <strong>環境</strong> 或 <strong>模擬器</strong> 用來設定遊戲規則。我們應該能夠在模擬器中進行實驗並觀察結果。
* 一個 <strong>獎勵函數</strong>, 用來指出我們的實驗有多成功。以學習玩電腦遊戲為例，獎勵便是我們最後的得分。

代理會利用獎勵，在多個回合中調整自己的行為，但每個回合未必都會有所進步。有些環境會在每次行動後提供回饋，另一些則只會提供稀疏或延遲的獎勵。單一獎勵未必能反映較早前的行動對最終結果有多大貢獻。

在 RL 過程中，我們通常會進行多次實驗。在每次實驗中，我們都要在遵循目前已學到的最佳策略 (<strong>利用</strong>) 與探索新的可能狀態 (<strong>探索</strong>).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) 是 OpenAI Gym 的持續維護後繼版本。它為 CartPole 和 Mountain Car 等環境提供通用介面；部分環境需要額外套件。設定方法請參閱 [基本使用指南](https://gymnasium.farama.org/introduction/basic_usage/) 。

> 以下 CartPole 筆記本使用 Gymnasium。其中一個使用 TensorFlow，另外兩個使用 PyTorch。選用的視覺化功能需要安裝 `classic-control` 額外套件 (`pip install "gymnasium[classic-control]"`) 並具備顯示器。訓練結果每次執行都可能不同；代理可能需要更多訓練，才能持續保持桿子平衡。

## CartPole 平衡

大家大概都見過現代的平衡裝置，例如 *Segway* 或 <em>電動平衡車</em>. 它們會根據加速計或陀螺儀發出的訊號調整車輪，從而自動保持平衡。在本節中，我們會學習如何解決一個類似問題——平衡一支桿子。這有點像馬戲團表演者需要把一支桿子平衡地放在手上，但這裏的桿子平衡只發生在一維空間中。

一種簡化版的平衡問題稱為 **CartPole** 問題。在 CartPole 環境中，我們有一個可以向左或向右移動的水平滑台，目標是在滑台移動時，讓垂直桿子保持平衡。

<img alt="a cartpole" src="../../../../../translated_images/zh-HK/cartpole.f52a67f27e058170.webp" width="200"/>

要建立和使用這個環境，我們只需要幾行 Python 程式碼：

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

每個環境的存取方式完全相同：
* `env.reset()` 會開始一個回合，並傳回第一個觀察結果及一個 `info` 包含額外資訊的字典。
* `env.step(action)` 會執行一個動作，並傳回五個值：下一個觀察結果、獎勵、 `terminated`, `truncated` 以及 `info`.
  * `terminated` 表示 `True` 任務到達終止狀態。在 CartPole 中，當桿子傾斜過度或手推車離開中心太遠時，就會發生這種情況。
  * `truncated` 表示 `True` 外部限制（例如步數上限）令回合停止。
  * 兩者任何一個都會結束回合，因此我們會一直循環，直到 `terminated or truncated`.

為甚麼要有兩個旗標？時間限制結束時，桿子本來可能仍能繼續保持平衡，因此學習演算法可能會使用自己的估算，來推算之後還能獲得多少獎勵。這種不等待實際獎勵，而是根據自己對未來獎勵的估算來學習的方法，稱為 <strong>自舉</strong>. 桿子倒下後便不可能再獲得獎勵，因此也就無須估算。你會在演員－評論家筆記本中再次遇到這個概念。

這個範例不需要顯示器，並使用隨機策略，因此不會訓練代理。如要開啟視覺化視窗，請另外建立一個環境並使用 `render_mode="human"`；算繪需要相容的顯示器和 classic-control 相依套件。

> 許多較舊的教學文章都是為較早版本的 `gym` 套件編寫，當時 `step()` 會傳回四個值。如果你看到 `ValueError: too many values to unpack (expected 4)`，表示程式碼預期會有四個值；如上所示，Gymnasium 會傳回五個值。

在上面的範例中，每一步都會執行隨機動作，因此實驗很快便會結束：

![無法保持平衡的 CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

RL 演算法的目標是訓練一個模型，即所謂的 <strong>策略</strong> &pi; ，用來根據給定狀態傳回動作。我們也可以把策略視為機率分佈，例如，對於任何狀態 *s* 和動作 *a* ，它會傳回我們應該採取 &pi;(*a*|*s*) 的機率 *a* （處於狀態 *s*.

## 策略梯度演算法

建立策略最直接的方法，是建立一個以狀態作為輸入，並傳回相應動作 (，或更準確而言，傳回所有動作的機率)的神經網絡。某程度上，這與一般分類任務相似，主要分別在於我們事先不知道每一步應該採取哪些動作。

這裏的構想是估算這些機率。每一步我們都會計算一個 <strong>折扣回報</strong>: ，即該步的獎勵加上未來獎勵，並以 &gamma; (（例如 0.99）)的連續次方加權。因此，從該步的角度來看，越遠的未來所佔權重越低。策略更新會提高與較高回報相關聯的動作機率。

> 如要深入了解策略梯度演算法並觀看實際示範，請參閱 [範例筆記本](CartPole-RL-TF.ipynb).

## 演員－評論家演算法

策略梯度方法的改良版本稱為 **演員－評論家**. 其背後的主要構想是訓練神經網絡傳回兩項結果：

* 決定要採取哪個動作的策略。這部分稱為 <strong>演員</strong>
* 對我們在此狀態下預期可獲得的總獎勵的估算——這部分稱為 <strong>評論家</strong>.

與 [GAN](../../4-ComputerVision/10-GANs/README.md)中的對抗角色不同，演員和評論家會互相合作：評論家估算預期回報，並協助訓練演員。兩者可以共用部分網絡層。

由於我們同時知道實際累積獎勵，以及實驗期間評論家傳回的結果，因此相對容易建立一個損失函數，令兩者之間的差異最小。這樣便能得到 <strong>評論家損失</strong>. 我們可以使用 <strong>演員損失</strong> ，並採用與策略梯度演算法相同的方法計算。

執行其中一種演算法後，我們可以預期 CartPole 會呈現以下行為：

![能保持平衡的 CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## 基於價值的 RL：深度 Q 網絡 (DQN)

包括演員－評論家在內的策略梯度方法會直接學習 <strong>策略</strong> 。另一類 RL 演算法則會學習每個動作的 <strong>價值</strong> ，然後根據這些價值推導策略。

核心概念是 **Q 函數** (Q 代表 <em>品質</em>). *Q*(*s*, *a*) 表示如果我們採取動作 *a* ，在狀態 *s*, 下，然後盡可能好地繼續遊玩，預期可獲得的總折扣獎勵。如果我們知道 *Q*, 策略便很簡單——在每個狀態下，只要選取價值最高的動作即可：

```
π(s) = argmax over a of Q(s, a)
```

> ✅ 在「演員－評論家」一節中， <em>評論家</em> 估算了 <strong>狀態</strong> *V*(*s*)的價值。Q 函數與此類似，但它估算的是 **狀態－動作組合**, 的價值，這樣我們便無須另設演員，也能在不同動作之間作出選擇。

### 貝爾曼方程式

Q 函數具有一個簡潔的遞迴特性。採取動作 *a* 時，在狀態 *s* 下的價值等於我們即時獲得的獎勵 *r* ，加上下一個狀態下最佳動作的折扣價值 *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

這裏的 &gamma; 是我們在策略梯度中使用的相同折扣因子。傳統的 **Q-learning** 會把 *Q* 儲存在表格中 (每個狀態一列，每個動作一欄) ，並反覆把每個項目微調至接近這條方程式右側的數值。學習率 &alpha; 會控制每次更新的幅度：

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

只有在狀態數目不多時，表格才可行。在 CartPole 中，狀態由 4 個連續數字組成，因此狀態有無限多個。 **深度 Q 網絡 (DQN)** 的構想是以神經網絡取代表格，輸入狀態並為每個動作傳回一個 Q 值 (在 CartPole 中，即兩個數值：「向左推」和「向右推」)。我們會像訓練回歸模型一樣訓練它，而目標值則來自貝爾曼方程式：

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

這個筆記本使用 **Huber 損失** (`smooth_l1_loss` ，並採用預設閾值 1)：誤差較小時採用二次函數，誤差較大時採用線性函數，因此與平方誤差相比，偶爾出現的大誤差影響較小。只有 `terminated` 會截斷未來獎勵。時間限制截斷會結束回合循環，但仍可根據最後的觀察結果進行自舉。

### 令 DQN 可行的技巧

網絡若根據自己的預測進行訓練，會不穩定，因為學習期間目標會不斷變動，而且同一回合中連續步驟之間高度相關 (不像一般資料集中的已洗牌樣本)。DQN 演算法因 [DeepMind 在 Atari 遊戲上的成果](https://www.nature.com/articles/nature14236)而廣為人知，它採用三種方法來處理這個問題：

* <strong>回放緩衝區</strong>. 我們會把每次狀態轉移 (*s*, *a*, *r*, *s'<em>, </em>終止*) 儲存在大型記憶體中，再從中抽取小批隨機資料進行訓練。這會減低一批樣本之間的相關性，亦能讓我們重複使用每次經驗多次。
* <strong>目標網絡</strong>. 我們會保留網絡的第二個副本，專門用來計算目標值，並逐步更新它 (偶爾複製一次權重，或在每一步稍微混合更新)。目標會暫時保持不變，令回歸問題穩定得多。
* **&epsilon;貪婪探索**. 以機率 &epsilon; 採取隨機動作，否則便採取 Q 值最高的動作。我們會從 &epsilon; 接近 1 (大多進行 <strong>探索</strong>) 開始，並逐漸降低這個機率 (越來越多地 <strong>利用</strong>)，這正是我們在本課開始時討論過的平衡。

### 基於價值與基於策略的方法

| | <strong>基於價值</strong> (Q-learning、DQN) | <strong>基於策略</strong> (策略梯度、演員－評論家) |
|---|---|---|
| 網絡學習的內容 | 每個動作的 Q 值 | 每個動作的機率 (以及演員－評論家中的狀態價值) |
| 如何選擇動作 | Q 值最高者 (策略是 <em>隱式</em>) | 從策略網絡中抽樣 (策略是 <em>顯式</em>) |
| 動作空間 | 只支援離散動作 (需要對動作取最大值) | 離散或連續 |
| 探索 | &epsilon;手動加入的貪婪探索 | 源自策略本身的隨機性 |
| 資料重用 | 高——舊經驗仍然有用 (回放緩衝區) | 低——通常每次經驗只用於一次更新 |
| 常見弱點 | 可能不穩定，而且對超參數敏感 | 方差高，需要大量回合 |

**應該選用哪一種?** 對於少量離散動作（例如讓 CartPole 手推車向左或向右移動），DQN 是一個選項。對於連續動作（例如控制機械人關節的扭矩），可以考慮專為連續動作設計的策略梯度或演員－評論家方法。此表介紹的是這些方法的入門實作，並不涵蓋每種方法的所有變體。

## ✍️ 練習：策略梯度、演員－評論家與 DQN

請繼續透過以下筆記本學習：

* [TensorFlow 中的 RL](CartPole-RL-TF.ipynb)
* [PyTorch 中的 RL](CartPole-RL-PyTorch.ipynb)
* [深度 Q 網絡 (DQN) （使用 PyTorch）](CartPole-DQN-PyTorch.ipynb)

### DQN 執行記錄

**完整執行，2026 年 12 月 12 日:** 全部 11 個程式碼儲存格均在沒有網絡存取的全新 Linux Docker 容器中執行，使用 Python 3.12.16、PyTorch 2.15.0+cu132 (僅使用 CPU)、Gymnasium 1.4.0、NumPy 1.26.4 和 Matplotlib 3.9.4。容器的 CPU 限制為兩個；PyTorch 使用一個 CPU 執行緒。訓練使用種子 0，完成全部 400 個回合及 46,301 個環境步驟。訓練耗時 83.2 秒；整本筆記本共耗時 89.688 秒。

所選檢查點的最佳 20 集訓練平均獎勵為 282.4。在 10 個獨立的評估回合中 (隨機種子 10000-10009)，貪婪策略獲得的平均獎勵為 277.6，標準差為 60.3，範圍為 188-420。50 回合的隨機基準 (隨機種子 10000-10049) 獲得的平均獎勵為 20.2，標準差為 8.0，範圍為 9-50。Notebook 包含實際輸出和訓練圖表。這次訓練的表現勝過隨機動作，但 <strong>未能</strong> 在 500 步上限內解決 CartPole。

**未有執行:** GPU 執行、互動式渲染、其他作業系統，以及可選的挑戰實驗。這些結果只反映一次訓練所用的隨機種子，並不代表不同隨機種子下的可靠性，也不保證在其他電腦上會得到相同結果。

## 其他 RL 任務

強化學習現今是發展迅速的研究領域。以下是一些有趣的強化學習例子：

* 教導電腦玩 **Atari 遊戲**. 智能體可以使用螢幕影像作為觀察，並以 CNN 擷取特徵；環境則會提供獎勵。Atari 環境需要另外安裝 `ale-py` 套件；請參閱 [Arcade Learning Environment 安裝指南](https://ale.farama.org/getting-started/).
* 教導電腦玩棋類遊戲，例如西洋棋和圍棋。2017 年， **AlphaZero** 透過與自己對弈，從零開始學會了西洋棋、日本將棋和圍棋，並在每一步不斷改進。
* 在業界，RL 用於透過模擬建立控制系統。Microsoft 的 Project Bonsai 就是為此而建，但現已不再提供 (其產品頁面已被移除).

## 總結

我們介紹了三種根據獎勵訓練智能體的方法：策略梯度、演員評論家學習和深度 Q 網絡。結果取決於環境、演算法和隨機因素，因此訓練並非每次都會成功。這在強化學習中很正常；增加訓練時間或嘗試其他設定再訓練，也是工作的一部分。

要公平地評估智能體：

* 記錄你使用的程式庫版本、超參數、環境和隨機種子。
* 在獨立回合中測試訓練好的策略，並使用訓練時未用過的隨機種子。
* 與會隨機選擇動作的智能體作比較。
* 在多個回合和幾次訓練中，報告回報的平均值及其離散程度，而不只是最高分。

隨機種子令訓練過程更容易重現，但在其他硬件或軟件上，結果仍可能有所不同。

這只是你探索 RL 之旅的開始。以下的挑戰和作業讓你有機會練習；想深入學習，最好修讀一門專門課程。

## 🚀 挑戰

探索「其他 RL 任務」一節所列的應用，並嘗試實作其中一項!

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## 溫習及自學

在我們的 [初學者機器學習課程](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

觀看 [這段精彩影片](https://www.youtube.com/watch?v=qv6UVOQ0F44) 了解電腦如何學會玩 Super Mario。

## 作業： [訓練 Mountain Car](lab/README.md)

本次作業的目標是在另一個 Gymnasium 環境中訓練智能體： [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->