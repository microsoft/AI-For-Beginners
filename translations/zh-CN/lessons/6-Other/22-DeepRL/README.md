# 深度强化学习

强化学习 (RL) 被视为机器学习的基本范式之一，与监督学习和无监督学习并列。在监督学习中，我们依赖结果已知的数据集，而 RL 则基于 <strong>从实践中学习</strong>. 例如，当我们第一次接触一款电脑游戏时，即使还不知道规则，也会开始玩；很快，我们就能通过不断尝试和调整行为来提升技巧。

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/43)

要执行 RL，我们需要：

* 一个 <strong>环境</strong> 或 <strong>模拟器</strong> 来设定游戏规则。我们应该能够在模拟器中运行实验并观察结果。
* 一个 <strong>奖励函数</strong>, 用于指示实验的成功程度。比如，学习玩一款电脑游戏时，奖励就是最终得分。

智能体会在多个回合中利用奖励来调整行为，不过单个回合的表现不一定会有所改善。有些环境会在每次行动后提供反馈，另一些环境则只会提供稀疏或延迟的奖励。单次奖励并不总能体现之前的某个行动对最终结果有多大影响。

在 RL 过程中，我们通常会进行许多次实验。每次实验中，我们都需要在遵循目前学到的最优策略 (<strong>利用</strong>) 和探索新的可能状态 (<strong>探索</strong>).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) 是 OpenAI Gym 的持续维护后继项目。它为 CartPole 和 Mountain Car 等环境提供了通用接口；某些环境需要额外安装软件包。设置方法请参阅 [基本使用指南](https://gymnasium.farama.org/introduction/basic_usage/) 。

> 下面的 CartPole 笔记本使用 Gymnasium。其中一个使用 TensorFlow，另外两个使用 PyTorch。可选的可视化功能需要安装 `classic-control` 额外依赖 (`pip install "gymnasium[classic-control]"`) 并具备显示设备。训练结果会因运行而异，智能体可能需要更多训练才能持续保持杆子平衡。

## CartPole 平衡问题

你们可能都见过 Segway 等现代平衡设备， <em>赛格威</em> 或 <em>自平衡滑板车</em>. 它们能够根据加速度计或陀螺仪发出的信号调整车轮，从而自动保持平衡。本节将学习如何解决一个类似的问题——平衡一根杆子。这类似于马戏团表演者用手平衡一根杆子的情形，但这里的杆子平衡只发生在一维空间中。

一种简化的平衡问题称为 **CartPole** 问题。在 CartPole 环境中，有一个可以左右移动的水平滑块，目标是在滑块移动时，让竖直杆子在其顶部保持平衡。

<img alt="a cartpole" src="../../../../../translated_images/zh-CN/cartpole.f52a67f27e058170.webp" width="200"/>

要创建并使用这个环境，我们只需要几行 Python 代码：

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

每个环境的访问方式完全相同：
* `env.reset()` 开始一个回合。它会返回第一条观测，以及一个 `info` 包含额外信息的字典。
* `env.step(action)` 执行一个动作并返回五个值：下一条观测、奖励、 `terminated`, `truncated` 以及 `info`.
  * `terminated` 表示 `True` 任务是否到达终止状态。在 CartPole 中，如果杆子倾斜过大，或小车离中心太远，就会发生这种情况。
  * `truncated` 表示 `True` 某个外部限制（例如最大步数）是否结束了该回合。
  * 这两种情况都会结束回合，因此我们会循环执行，直到 `terminated or truncated`.

为什么有两个标志？达到时间限制时，杆子可能本来还能继续保持平衡，因此学习算法可以使用自己的估计来预测未来还能获得多少奖励。使用自己对未来奖励的估计来学习，而不是等待实际奖励，这称为 <strong>自举</strong>. 摔倒后就无法再获得奖励，因此也没有什么可估计的。你会在 actor-critic 笔记本中再次遇到这个概念。

此示例不使用显示设备，并采用随机策略，因此不会训练智能体。若要打开可视化窗口，请创建一个独立的环境并使用 `render_mode="human"`；渲染需要兼容的显示设备和 classic-control 依赖项。

> 许多较早的教程是针对更早版本的 `gym` 软件包编写的，在该版本中， `step()` 会返回四个值。如果你看到 `ValueError: too many values to unpack (expected 4)`，说明代码预期返回四个值；如上所示，Gymnasium 会返回五个值。

在上面的示例中，我们每一步都执行随机动作，因此实验很快就会结束：

![无法保持平衡的 CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

RL 算法的目标是训练一个模型，也就是所谓的 <strong>策略</strong> &pi; ，它会根据给定状态返回动作。我们也可以将策略视为概率分布，例如对于任意状态 *s* 和动作 *a* 它会返回采取动作 &pi;(*a*|*s*) 的概率 *a* 在状态 *s*.

## 策略梯度算法

最直观的策略建模方法是创建一个神经网络，将状态作为输入，并返回相应的动作， (或者更准确地说，返回所有动作的概率)。从某种意义上说，这类似于普通的分类任务，主要区别在于：我们事先并不知道每一步应该采取哪些动作。

这里的思路是估计这些概率。对于每一步，我们都会计算一个 <strong>折扣回报</strong>: 即该步的奖励加上未来奖励，并按连续幂次的 &gamma; (进行加权，例如 0.99)。因此，从该步的视角来看，越远的未来奖励权重越低。策略更新会提高与较高回报相关联的动作的概率。

> 了解更多关于策略梯度算法的信息，并在以下 [示例笔记本](CartPole-RL-TF.ipynb).

## 中查看其运行效果。

对策略梯度方法的一种改进称为 **Actor-Critic**. 其核心思路是训练神经网络，使其返回两项内容：

* 决定采取哪个动作的策略。这部分称为 <strong>演员</strong>
* 对当前状态下预期总奖励的估计——这部分称为 <strong>评论家</strong>.

与 [GAN](../../4-ComputerVision/10-GANs/README.md)中相互对抗的角色不同，演员和评论家会协作：评论家估计期望回报，并帮助训练演员。它们可以共享部分网络层。

由于我们在实验中既知道实际累计奖励，也知道评论家返回的结果，因此很容易构建一个损失函数来最小化两者之间的差异。这样就得到了 <strong>评论家损失</strong>. 我们可以用与策略梯度算法相同的方法计算 <strong>演员损失</strong> 。

运行其中一种算法后，我们可以期待 CartPole 呈现出这样的行为：

![能够保持平衡的 CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## 基于价值的 RL：深度 Q 网络 (DQN)

包括 actor-critic 在内的策略梯度方法会直接学习 <strong>策略</strong> 。另一类 RL 算法学习每个动作的 <strong>价值</strong> ，然后根据这些价值推导出策略。

核心对象是 **Q 函数** (Q 代表 <em>质量</em>). *Q*(*s*, *a*) 表示如果我们采取动作 *a* 处于状态 *s*, ，然后尽可能好地继续行动，预期可获得的总折扣奖励。如果我们知道 *Q*, ，策略就很简单——在每个状态下，只需选择价值最高的动作：

```
π(s) = argmax over a of Q(s, a)
```

> ✅ 在 Actor-Critic 一节中， <em>评论家</em> 会估计 <strong>状态</strong> *V*(*s*)的价值。Q 函数与之类似，但它估计的是 **状态-动作对**, 的价值，因此我们无需单独的演员也能在动作之间做出选择。

### 贝尔曼方程

Q 函数有一个很好的递归性质。采取动作 *a* 处于状态 *s* 时的价值，等于立即获得的奖励 *r* 加上下一状态下最佳动作的折扣价值 *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

这里的 &gamma; 是我们在策略梯度中使用的同一个折扣因子。经典的 **Q-learning** 会将 *Q* 存储在一个表中 (每个状态占一行，每个动作占一列) 并不断调整每个表项，使其趋近于该方程右侧的值。学习率 &alpha; 控制每次更新的幅度：

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

只有在状态数量较少时，表格才可行。在 CartPole 中，状态由 4 个连续数值组成，因此状态数量是无限的。于是就有了 **深度 Q 网络 (DQN)** ：用一个神经网络取代表格，输入状态并返回每个动作对应的一个 Q 值 (对于 CartPole，就是两个数值：“向左推”和“向右推”)。我们像训练回归模型一样训练它，目标值由贝尔曼方程计算得出：

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

该笔记本使用 **Huber 损失** (`smooth_l1_loss` ，默认阈值为 1)：误差较小时使用二次函数，误差较大时使用线性函数，因此与平方误差相比，偶尔出现的大误差影响较小。只有 `terminated` 会截断未来奖励。时间限制截断会结束回合循环，但仍允许从最终观测进行自举。

### 让 DQN 发挥作用的技巧

在网络自己的预测上训练网络并不稳定，因为学习过程中目标值会不断变化，而且同一回合中连续步骤之间高度相关， (这与普通数据集中打乱后的样本不同)。DQN 算法因 [DeepMind 在 Atari 游戏上的成果](https://www.nature.com/articles/nature14236)而广为人知，它使用了三项技巧来解决这个问题：

* <strong>经验回放缓冲区</strong>. 我们会存储每个转移 (*s*, *a*, *r*, *s'<em>, </em>终止状态*) 在一个大型存储区中，并从中随机抽取小批量数据进行训练。这降低了批次中样本之间的相关性，也使每条经验都能被重复利用多次。
* <strong>目标网络</strong>. 我们保留网络的第二个副本，专门用于计算目标值，并缓慢更新它 (每隔一段时间复制一次权重，或者在每一步稍微混合更新)。这样目标值会在一段时间内保持不变，从而大幅提高回归问题的稳定性。
* **&epsilon;-贪心探索**. 以概率 &epsilon; 采取随机动作，否则采取 Q 值最高的动作。我们一开始会让 &epsilon; 接近 1 (主要进行 <strong>探索</strong>) 并逐渐降低这一概率 (逐渐转向更多 <strong>利用</strong>)，这正是本课开始时讨论过的平衡。

### 基于价值的方法与基于策略的方法

| | <strong>基于价值</strong> (Q-learning、DQN) | <strong>基于策略</strong> (策略梯度、Actor-Critic) |
|---|---|---|
| 网络学习的内容 | 每个动作的 Q 值 | 每个动作的概率 (对于 actor-critic，还包括状态价值) |
| 动作的选择方式 | 最高 Q 值 (策略是 <em>隐式的</em>) | 从策略网络中采样 (策略是 <em>显式的</em>) |
| 动作空间 | 仅限离散动作 (需要对动作取最大值) | 离散或连续 |
| 探索 | &epsilon;-贪心，由人为添加 | 源自策略本身的随机性 |
| 数据重用 | 高——旧经验仍然有用 (经验回放缓冲区) | 低——通常每条经验只用于一次更新 |
| 典型弱点 | 可能不稳定，且对超参数较敏感 | 方差较高，需要许多回合 |

**该选择哪一种？?** 对于少量离散动作（例如将 CartPole 小车向左或向右推），DQN 是一种可选方法。对于连续动作（例如控制机器人关节的扭矩），可以考虑专为连续动作设计的策略梯度或 actor-critic 方法。表格描述的是这些方法的入门实现，并不涵盖每种方法的所有变体。

## ✍️ 练习：策略梯度、Actor-Critic 和 DQN

通过以下笔记本继续学习：

* [TensorFlow 中的 RL](CartPole-RL-TF.ipynb)
* [PyTorch 中的 RL](CartPole-RL-PyTorch.ipynb)
* [深度 Q 网络 (DQN) （PyTorch 版）](CartPole-DQN-PyTorch.ipynb)

### DQN 执行记录

**已完整执行，2026 年 12 月 12 日:** 在一个全新的 Linux Docker 容器中，无网络访问的情况下，11 个代码单元格全部运行成功。环境使用 Python 3.12.16、PyTorch 2.15.0+cu132 (仅使用 CPU)，Gymnasium 1.4.0、NumPy 1.26.4 和 Matplotlib 3.9.4。容器限制为两个 CPU；PyTorch 使用一个 CPU 线程。训练随机种子为 0，共运行全部 400 个回合和 46,301 个环境步。训练耗时 83.2 秒；整个笔记本耗时 89.688 秒。

所选检查点在训练期间的最佳 20 回合平均值为 282.4。在另外 10 个评估回合中 (种子 10000-10009)，贪心策略获得的平均奖励为 277.6，标准差为 60.3，范围为 188-420。使用 (种子 10000-10049) 的 50 回合随机基线平均奖励为 20.2，标准差为 8.0，范围为 9-50。笔记本包含实际输出和训练图表。这次运行优于随机动作，但确实 <strong>没有</strong> 在 500 步限制内解决 CartPole。

**未运行:** GPU 执行、交互式渲染、其他操作系统以及可选的挑战实验。这些结果仅描述一次训练所用的种子，并不代表不同种子下的可靠性，也不保证在另一台计算机上得到相同结果。

## 其他强化学习任务

如今，强化学习是一个快速发展的研究领域。以下是一些有趣的强化学习示例：

* 教计算机玩 **Atari 游戏**. 智能体可以将屏幕图像作为观察结果，并使用 CNN 提取特征；环境则提供奖励。Atari 环境需要单独安装 `ale-py` 软件包；请参阅 [Arcade Learning Environment 安装指南](https://ale.farama.org/getting-started/).
* 教计算机玩棋类游戏，例如国际象棋和围棋。2017 年， **AlphaZero** 通过与自己对弈，从零开始学习国际象棋、日本将棋和围棋，并在每一步中不断进步。
* 在工业领域，强化学习被用于根据仿真创建控制系统。Microsoft 的 Project Bonsai 曾为此而构建，但现已不再提供 (其产品页面已被移除).

## 结论

我们介绍了三种通过奖励训练智能体的方法：策略梯度、Actor-Critic 学习和深度 Q 网络。结果取决于环境、算法和随机选择，因此一次训练并不总能成功。这在强化学习中很正常；通过更多训练或调整其他设置再次尝试，也是工作的一部分。

要公平地评估智能体：

* 记录你使用的库版本、超参数、环境和随机种子。
* 在单独的回合中测试训练好的策略，并使用训练时未用过的种子。
* 将它与随机选择动作的智能体进行比较。
* 在多个回合和多次训练运行中报告回报的平均值和离散程度，而不只是最高分。

种子有助于重现一次运行，但在其他硬件或软件上，结果仍可能不同。

这只是你强化学习之旅的开始。下面的挑战和作业可以让你练习，而深入学习的最佳方式是参加一门独立课程。

## 🚀 挑战

探索“其他强化学习任务”一节中列出的应用，并尝试实现其中一个!

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## 复习与自主学习

在我们的课程中进一步了解经典强化学习： [面向初学者的机器学习课程](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

观看 [这个精彩的视频](https://www.youtube.com/watch?v=qv6UVOQ0F44) 了解计算机如何学会玩超级马里奥。

## 作业： [训练 Mountain Car](lab/README.md)

本次作业的目标是在另一个 Gymnasium 环境中训练一个智能体： [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->