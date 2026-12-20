# Deep Reinforcement Learning

Reinforcement learning (RL) dem dey see am as one of the basic machine learning methods, together with supervised learning and unsupervised learning. For supervised learning, we dey use dataset wey get known results, but RL dey based on **learning by doing**. For example, when we first see computer game, we go start to play, even if we no know the rules. Before long, we fit improve our skills just by playing and adjusting how we dey behave.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/43)

To do RL, we need:

* One **environment** or **simulator** wey set the rules of the game. We suppose fit run experiments for the simulator and observe the results.
* One **Reward function**, wey dey show how successful our experiment be. If na to learn how to play computer game, the reward go be our final score.

Agent dey use rewards to adjust how e dey behave over plenty episodes, even though every single episode no need improve. Some environments dey give feedback after every action, while others dey give sparse or delayed rewards. One reward no always show how much earlier action contribute to the final result.

During RL, we dey usually run plenty experiments. For each experiment, we need balance between following the best strategy wey we don learn so far (**exploitation**) and exploring new states wey fit happen (**exploration**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) na maintained successor to OpenAI Gym. E get common interface for environments like CartPole and Mountain Car; some environments need extra packages. Check the [basic usage guide](https://gymnasium.farama.org/introduction/basic_usage/) for setup.

> The CartPole notebooks wey dey below dey use Gymnasium. One dey use TensorFlow and two dey use PyTorch. The optional visualization need the `classic-control` extra (`pip install "gymnasium[classic-control]"`) and display. Training results dey change from one run to another, and agent fit need more training before e fit keep the pole balanced.

## Balancing CartPole

Una don probably see modern balancing devices like *Segway* or *Gyroscooters*. Dem fit balance by themselves by adjusting their wheels in response to signal from accelerometer or gyroscope. For this section, we go learn how to solve similar problem—balancing pole. E resemble when circus performer need balance pole for im hand, but this pole balancing dey happen only for 1D.

Dem dey call simplified version of balancing **CartPole** problem. For CartPole world, we get horizontal slider wey fit move left or right, and the goal na to balance vertical pole on top the slider as e dey move.

<img alt="a cartpole" src="../../../../../translated_images/pcm/cartpole.f52a67f27e058170.webp" width="200"/>

To create and use this environment, we need just small number of Python code lines:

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

We fit access every environment the exact same way:
* `env.reset()` dey start episode. E dey return the first observation and `info` dictionary wey get extra information.
* `env.step(action)` dey take action and return five values: the next observation, the reward, `terminated`, `truncated` and `info`.
  * `terminated` na `True` when the task reach end state. For CartPole, this dey happen when the pole lean too far or the cart move too far from the centre.
  * `truncated` na `True` when outside limit, like maximum number of steps, stop the episode.
  * Any one of them go end the episode, so we go loop until `terminated or truncated`.

Why two flags? After time limit, the pole fit don continue to balance, so learning algorithm fit use im own estimate of the reward wey still dey come. Learning from your own estimate of future reward, instead of waiting for the real rewards, dem dey call am **bootstrapping**. After e fall, nothing more fit be earned, so nothing dey to estimate. You go see this idea again for the actor-critic notebooks.

This example dey run without display and e dey use random policy, so e no dey train agent. To open visual window, create separate environment with `render_mode="human"`; rendering need compatible display and the classic-control dependencies.

> Plenty old tutorials na for earlier versions of the `gym` package, where `step()` dey return four values. If you see `ValueError: too many values to unpack (expected 4)`, the code dey expect four values; Gymnasium dey return five, as e show above.

For the example above, we dey perform random action for every step, na why the experiment no last long:

![CartPole wey no dey balance](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

The goal of RL algorithm na to train model—wey dem dey call **policy** &pi; —wey go return action in response to given state. We fit also see policy as something wey get probabilities, for example, for any state *s* and action *a* e go return the probability &pi;(*a*|*s*) wey show say we suppose take *a* for state *s*.

## Policy Gradients Algorithm

The most obvious way to model policy na to create neural network wey go take states as input and return the actions wey match am (or rather the probabilities for all actions). In one way, e go resemble normal classification task, but one big difference dey—beforehand, we no know which actions we suppose take for every step.

The idea for here na to estimate those probabilities. For every step, we calculate **discounted return**: the reward for that step plus future rewards, weighted by powers of &gamma; (for example, 0.99). So, rewards wey dey further for future get less weight from the point of view of that step. The policy update dey increase the chance of actions wey connect to higher returns.

> Learn more about Policy Gradient algorithm and see am in action for the [example notebook](CartPole-RL-TF.ipynb).

## Actor-Critic Algorithm

Dem dey call improved version of Policy Gradients method **Actor-Critic**. The main idea na say dem go train neural network to return two things:

* The policy, wey dey decide which action to take. Dem dey call this part **actor**
* The estimate of the total reward we fit expect to get for this state—dem dey call this part **critic**.

Unlike the opposing roles for [GAN](../../4-ComputerVision/10-GANs/README.md), the actor and critic dey work together: the critic dey estimate expected return and help train the actor. Dem fit share some network layers.

Since we know both the real cumulative rewards and the results wey the critic return during the experiment, e dey fairly easy to build loss function wey go minimize the difference between them. That one go give us **critic loss**. We fit calculate **actor loss** by using the same method as for policy gradient algorithm.

After we run one of those algorithms, we fit expect our CartPole to behave like this:

![CartPole wey dey balance](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Value-Based RL: Deep Q-Networks (DQN)

Policy-gradient methods, including actor-critic, dey learn the **policy** directly. Another group of RL algorithms dey learn how **valuable** every action be, then dem dey get the policy from those values.

The main thing na the **Q-function** (Q mean *quality*). *Q*(*s*, *a*) na the total discounted reward we expect to collect if we take action *a* for state *s*, and then continue to play as well as we fit. If we know *Q*, the policy go dey straightforward—we go simply choose the action wey get the highest value for every state:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ For the Actor-Critic section, the *critic* estimate the value of one **state** *V*(*s*). The Q-function resemble am, but e dey estimate the value of one **state-action pair**, and na this one dey let us choose between actions without separate actor.

### The Bellman equation

The Q-function get one useful recursive property. The value of taking action *a* for state *s* na the reward *r* wey we get straight away, plus the discounted value of the best action for the next state *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

For here, &gamma; na the same discount factor we use for policy gradients. Traditional **Q-learning** dey store *Q* inside table (one row for every state, one column for every action) and dey repeatedly move every entry small-small towards the right side of this equation. The learning rate &alpha; dey control how big every update go be:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Table dey work only when states no plenty. For CartPole, the state get 4 continuous numbers, so states dey infinite. The idea behind **Deep Q-Network (DQN)** na to replace the table with neural network wey dey take state and return one Q-value for every action (for CartPole, two numbers: "push left" and "push right"). We dey train am like regression model, where the target dey come from Bellman equation:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

The notebook dey use **Huber loss** (`smooth_l1_loss` with im default threshold of 1): e dey quadratic for small errors and linear for big ones, so occasional big errors no get as much influence as dem go get with squared error. Only `terminated` dey cut off future reward. Time-limit truncation dey end the episode loop, but e still dey allow bootstrapping from the final observation.

### Tricks wey dey make DQN work

To train network with im own predictions dey unstable, because the target dey move as we dey learn, and because consecutive steps inside one episode dey highly connected (unlike shuffled examples for normal dataset). The DQN algorithm, wey DeepMind make famous through [im results for Atari games](https://www.nature.com/articles/nature14236), dey use three things to handle this:

* **Replay buffer**. We dey store every transition (*s*, *a*, *r*, *s'*, *terminated*) inside big memory and train with small random batches from am. This dey reduce how connected examples inside one batch be, and e dey let us use every experience plenty times.
* **Target network**. We dey keep second copy of the network wey we dey use only to calculate targets, and we dey update am slowly (copy the weights once in a while, or blend small amount of them at every step). The target no dey change for some time, and this dey make regression problem much more stable.
* **&epsilon;-greedy exploration**. With probability &epsilon; we go take random action; otherwise, we go take the action wey get the highest Q-value. We dey start with &epsilon; close to 1 (mostly **exploration**) and gradually dey reduce am (more and more **exploitation**), and na exactly the balance we discuss for the beginning of this lesson.

### Value-based vs. policy-based methods

| | **Value-based** (Q-learning, DQN) | **Policy-based** (Policy Gradients, Actor-Critic) |
|---|---|---|
| Wetin the network dey learn | Q-value for every action | Probability for every action (and, for actor-critic, the value of the state) |
| How we dey choose action | Highest Q-value (the policy na *implicit*) | Choose sample from the policy network (the policy na *explicit*) |
| Action space | Na discrete actions only (we need to find the maximum across actions) | Discrete or continuous |
| Exploration | &epsilon;-greedy, wey dem add by hand | E dey come from the policy imself being random |
| Re-use of data | High—old experience still dey useful (replay buffer) | Low—usually dem dey use every experience for one update |
| Common weakness | E fit dey unstable and sensitive to hyper-parameters | High variance; e need plenty episodes |

**Which one you suppose choose?** DQN fit work for small set of discrete actions, like pushing the CartPole cart left or right. For continuous actions, like the torque of robot joint, think about policy-gradient or actor-critic method wey dem design for continuous actions. The table dey describe these introductory implementations, no be every version of each method.

## ✍️ Exercises: Policy Gradients, Actor-Critic and DQN

Continue your learning with these notebooks:

* [RL for TensorFlow](CartPole-RL-TF.ipynb)
* [RL for PyTorch](CartPole-RL-PyTorch.ipynb)
* [Deep Q-Network (DQN) for PyTorch](CartPole-DQN-PyTorch.ipynb)

### DQN execution record

**EXECUTED-FULL, December 12, 2026:** All 11 code cells run inside fresh Linux Docker container without network access, with Python 3.12.16, PyTorch 2.15.0+cu132 (CPU only), Gymnasium 1.4.0, NumPy 1.26.4 and Matplotlib 3.9.4. The container get limit of two CPUs; PyTorch use one CPU thread. Training seed 0 run all 400 episodes and 46,301 environment steps. Training wall time na 83.2 seconds; the full notebook take 89.688 seconds.

Checkpoint wey dem select get im best average reward for 20 training episodes na 282.4. For 10 separate evaluation episodes (seeds 10000-10009), greedy policy get mean reward of 277.6, standard deviation of 60.3, and range of 188-420. Random baseline for 50 episodes (seeds 10000-10049) get mean reward of 20.2, standard deviation of 8.0, and range of 9-50. The notebook get the real outputs and training plot. This run do better pass random actions, but e **no** solve CartPole within im 500-step limit.

**DEM NO RUN AM:** GPU execution, interactive rendering, other operating systems, and the optional challenge experiments. These results na for one training seed, no be proof say e go work reliably across seeds or guarantee say e go work for another computer.

## Other RL Tasks

Nowadays, Reinforcement Learning na field of research wey dey grow fast. Some interesting examples of reinforcement learning na:

* Teaching computer to play **Atari Games**. Agent fit use images from screen as observations, and CNN fit extract features; environment go provide the reward. Atari environments need separate `ale-py` package; check [Arcade Learning Environment installation guide](https://ale.farama.org/getting-started/).
* Teaching computer to play board games, like Chess and Go. For 2017, **AlphaZero** learn chess, shogi, and Go from scratch by playing against itself, and e dey improve every step.
* For industry, dem dey use RL to create control systems from simulation. Dem build Microsoft's Project Bonsai for that, but e no dey available again (dem don remove im product page).

## Conclusion

We don introduce three ways to train agents from rewards: policy gradients, actor-critic learning, and Deep Q-Networks. Results depend on the environment, algorithm, and random choices, so one training run no always succeed. Na normal thing for reinforcement learning, and part of the work na to try again with more training or different settings.

To judge agent fairly:

* Write down the library versions, hyperparameters, environment, and random seeds wey you use.
* Test the trained policy for separate episodes, using seeds wey you no use for training.
* Compare am with agent wey dey choose random actions.
* Report the average and spread of the returns across plenty episodes and different training runs, no be only your best score.

Seeds make am easier to repeat one run, but results fit still differ for other hardware or software.

Na just the beginning of your journey into RL. The Challenge and Assignment wey dey below go let you practise, and separate course na the best way to learn more.

## 🚀 Challenge

Explore the applications wey dem list for the 'Other RL Tasks' section, and try to implement one!

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Review & Self Study

Learn more about classical reinforcement learning for our [Machine Learning for Beginners Curriculum](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Watch [this great video](https://www.youtube.com/watch?v=qv6UVOQ0F44) wey dey talk about how computer fit learn to play Super Mario.

## Assignment: [Train a Mountain Car](lab/README.md)

Your goal for this assignment na to train agent for another Gymnasium environment: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->