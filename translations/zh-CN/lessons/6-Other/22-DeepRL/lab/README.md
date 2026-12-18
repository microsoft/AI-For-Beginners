# 训练山地车以逃出山谷

实验作业，来自 [AI for Beginners课程](https://github.com/microsoft/ai-for-beginners).

## 任务

你的目标是训练一个强化学习智能体来控制 [山地车](https://gymnasium.farama.org/environments/classic_control/mountain_car/) （Gymnasium 环境）。

<img alt="Mountain Car" src="../../../../../../translated_images/zh-CN/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## 环境

山地车环境中，一辆车被困在山谷里。目标是到达右侧山坡上的旗帜处。可执行的动作包括向左加速、向右加速或不加速。观测值包括位置和速度。每一步的奖励为 -1；到达目标时，回合结束；达到时间限制时，回合则会被截断。

## 入门 Notebook

打开 [MountainCar.ipynb](MountainCar.ipynb)

## 任务要求

将课程中的 CartPole 代码改编用于山地车。Gymnasium 为每个环境提供相同的接口，但你的算法仍必须适应该环境的观测值、动作、奖励和结束条件。山地车有两项观测值： (位置和速度) ，有三种动作，其奖励也与 CartPole 不同。

完成后，在许多独立回合中测试你训练好的策略，并将其与 Notebook 中的随机基线进行比较。记录随机种子和设置，以便他人能够重现你的运行结果。

## 要点

Gymnasium 为每个环境提供相同的接口，因此在新环境中尝试强化学习算法通常很简单。不过，你仍需检查算法是否适应该环境的观测值、动作和奖励。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->