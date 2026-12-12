# Deep Reinforcement Learning

Reinforcement learning (RL) is seen as one of the basic machine learning paradigms, next to supervised learning and unsupervised learning. While in supervised learning we rely on the dataset with known outcomes, RL is based on **learning by doing**. For example, when we first see a computer game, we start playing, even without knowing the rules, and soon we are able to improve our skills just by the process of playing and adjusting our behavior.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ai/quiz/43)

To perform RL, we need:

* An **environment** or **simulator** that sets the rules of the game. We should be able to run the experiments in the simulator and observe the results.
* Some **Reward function**, which indicate how successful our experiment was. In case of learning to play a computer game, the reward would be our final score.

An agent uses rewards to adjust its behavior over many episodes, although individual episodes need not improve. Some environments give feedback after every action, while others provide sparse or delayed rewards. A single reward does not always reveal how much an earlier action contributed to the final outcome.

During RL, we typically perform many experiments. During each experiment, we need to balance between following the optimal strategy that we have learned so far (**exploitation**) and exploring new possible states (**exploration**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) is a maintained successor to OpenAI Gym. It provides a common interface to environments such as CartPole and Mountain Car; some environments require extra packages. See the [basic usage guide](https://gymnasium.farama.org/introduction/basic_usage/) for setup.

> The CartPole notebooks below use Gymnasium. One uses TensorFlow and two use PyTorch. The optional visualization needs the `classic-control` extra (`pip install "gymnasium[classic-control]"`) and a display. Training results vary from run to run, and an agent may need more training before it keeps the pole balanced.

## CartPole Balancing

You have probably all seen modern balancing devices such as the *Segway* or *Gyroscooters*. They are able to automatically balance by adjusting their wheels in response to a signal from an accelerometer or gyroscope. In this section, we will learn how to solve a similar problem - balancing a pole. It is similar to a situation when a circus performer needs to balance a pole on his hand - but this pole balancing only occurs in 1D.

A simplified version of balancing is known as a **CartPole** problem. In the cartpole world, we have a horizontal slider that can move left or right, and the goal is to balance a vertical pole on top of the slider as it moves.

<img alt="a cartpole" src="images/cartpole.png" width="200"/>

To create and use this environment, we need a couple of lines of Python code:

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

Each environment can be accessed exactly in the same way:
* `env.reset()` starts an episode. It returns the first observation and an `info` dictionary with extra information.
* `env.step(action)` takes an action and returns five values: the next observation, the reward, `terminated`, `truncated` and `info`.
  * `terminated` is `True` when the task reaches an end state. In CartPole, this happens when the pole tilts too far or the cart moves too far from the centre.
  * `truncated` is `True` when an outside limit, such as a maximum number of steps, stops the episode.
  * Either one ends the episode, so we loop until `terminated or truncated`.

Why two flags? After a time limit, the pole could have kept balancing, so a learning algorithm may use its own estimate of the reward still to come. Learning from your own estimate of the future reward, instead of waiting for the real rewards, is called **bootstrapping**. After a fall nothing more can be earned, so there is nothing to estimate. You will meet this idea again in the actor-critic notebooks.

This example runs without a display and uses a random policy, so it does not train an agent. For a visual window, create a separate environment with `render_mode="human"`; rendering requires a compatible display and the classic-control dependencies.

> Many older tutorials were written for earlier versions of the `gym` package, where `step()` returns four values. If you see `ValueError: too many values to unpack (expected 4)`, the code expects four values; Gymnasium returns five, as shown above.

In the example above we perform a random action at each step, which is why the experiment life is very short:

![non-balancing cartpole](images/cartpole-nobalance.gif)

The goal of a RL algorithm is to train a model - the so called **policy** &pi; - which will return the action in response to a given state. We can also consider policy to be probabilistic, eg. for any state *s* and action *a* it will return the probability &pi;(*a*|*s*) that we should take *a* in state *s*.

## Policy Gradients Algorithm

The most obvious way to model a policy is by creating a neural network that will take states as input, and return corresponding actions (or rather the probabilities of all actions). In a sense, it would be similar to a normal classification task, with a major difference - we do not know in advance which actions should we take at each of the steps.

The idea here is to estimate those probabilities. For each step we calculate a **discounted return**: the reward at that step plus future rewards, weighted by successive powers of &gamma; (for example, 0.99). Thus, rewards further in the future have less weight from that step's perspective. The policy update increases the likelihood of actions associated with higher returns.

> Learn more about the Policy Gradient algorithm and see it in action in the [example notebook](CartPole-RL-TF.ipynb).

## Actor-Critic Algorithm

An improved version of the Policy Gradients approach is called **Actor-Critic**. The main idea behind it is that the neural network would be trained to return two things:

* The policy, which determines which action to take. This part is called **actor**
* The estimation of the total reward we can expect to get at this state - this part is called **critic**.

Unlike the adversarial roles in a [GAN](../../4-ComputerVision/10-GANs/README.md), the actor and critic cooperate: the critic estimates expected return and helps train the actor. They may share some network layers.

Because we know both the real cumulative rewards and the results returned by the critic during the experiment, it is relatively easy to build a loss function that will minimize the difference between them. That would give us **critic loss**. We can compute **actor loss** by using the same approach as in the policy gradient algorithm.

After running one of those algorithms, we can expect our CartPole to behave like this:

![a balancing cartpole](images/cartpole-balance.gif)

## Value-Based RL: Deep Q-Networks (DQN)

Policy-gradient methods, including actor-critic, learn the **policy** directly. Another family of RL algorithms learns how **valuable** each action is, and then derives the policy from those values.

The central object is the **Q-function** (Q stands for *quality*). *Q*(*s*, *a*) is the total discounted reward we expect to collect if we take action *a* in state *s*, and then keep playing as well as we can. If we knew *Q*, the policy would be trivial - in every state we simply pick the action with the highest value:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ In the Actor-Critic section the *critic* estimated the value of a **state** *V*(*s*). The Q-function is similar, but it estimates the value of a **state-action pair**, which is what lets us choose between actions without a separate actor.

### The Bellman equation

The Q-function has a nice recursive property. The value of taking action *a* in state *s* is the reward *r* we get right away, plus the discounted value of the best action in the next state *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Here &gamma; is the same discount factor we used for the policy gradients. Classical **Q-learning** stores *Q* in a table (one row per state, one column per action) and repeatedly nudges each entry towards the right-hand side of this equation. The learning rate &alpha; controls the size of each update:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

A table only works when there are few states. In CartPole the state consists of 4 continuous numbers, so there are infinitely many states. The idea of the **Deep Q-Network (DQN)** is to replace the table with a neural network that takes a state and returns one Q-value per action (for CartPole, two numbers: "push left" and "push right"). We train it like a regression model, where the target comes from the Bellman equation:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

The notebook uses **Huber loss** (`smooth_l1_loss` with its default threshold of 1): it is quadratic for small errors and linear for large ones, so occasional large errors have less influence than with squared error. Only `terminated` cuts off future reward. A time-limit truncation ends the episode loop, but still allows bootstrapping from the final observation.

### Tricks that make DQN work

Training a network on its own predictions is unstable, because the target keeps moving while we learn, and because consecutive steps of one episode are highly correlated (unlike shuffled examples in a normal dataset). The DQN algorithm, made famous by [DeepMind's results on Atari games](https://www.nature.com/articles/nature14236), uses three ingredients to deal with this:

* **Replay buffer**. We store every transition (*s*, *a*, *r*, *s'*, *terminated*) in a large memory and train on small random batches from it. This reduces the correlation between examples in a batch and lets us re-use each experience many times.
* **Target network**. We keep a second copy of the network that is used only to compute the targets, and update it slowly (copy the weights every once in a while, or blend them in a little at each step). The target stays still for a while, which makes the regression problem much more stable.
* **&epsilon;-greedy exploration**. With probability &epsilon; we take a random action, otherwise we take the action with the highest Q-value. We start with &epsilon; close to 1 (mostly **exploration**) and gradually decrease it (more and more **exploitation**), which is exactly the balance we discussed at the beginning of this lesson.

### Value-based vs. policy-based methods

| | **Value-based** (Q-learning, DQN) | **Policy-based** (Policy Gradients, Actor-Critic) |
|---|---|---|
| What the network learns | Q-value of each action | Probability of each action (and, for actor-critic, the state value) |
| How we choose an action | Highest Q-value (the policy is *implicit*) | Sample from the policy network (the policy is *explicit*) |
| Action space | Discrete actions only (we need to take a max over actions) | Discrete or continuous |
| Exploration | &epsilon;-greedy, added by hand | Comes from the randomness of the policy itself |
| Data re-use | High - old experience stays useful (replay buffer) | Low - typically each experience is used for one update |
| Typical weakness | Can be unstable and sensitive to hyper-parameters | High variance, many episodes are needed |

**Which one should you pick?** DQN is an option for a small set of discrete actions, such as pushing the CartPole cart left or right. For continuous actions, such as the torque of a robot joint, consider a policy-gradient or actor-critic method designed for continuous actions. The table describes these introductory implementations, not every variant of each method.

## ✍️ Exercises: Policy Gradients, Actor-Critic and DQN

Continue your learning in the following notebooks:

* [RL in TensorFlow](CartPole-RL-TF.ipynb)
* [RL in PyTorch](CartPole-RL-PyTorch.ipynb)
* [Deep Q-Network (DQN) in PyTorch](CartPole-DQN-PyTorch.ipynb)

### DQN execution record

**EXECUTED-FULL, December 12, 2026:** All 11 code cells ran in a fresh Linux Docker container without network access, with Python 3.12.16, PyTorch 2.15.0+cu132 (CPU only), Gymnasium 1.4.0, NumPy 1.26.4 and Matplotlib 3.9.4. The container had a two-CPU limit; PyTorch used one CPU thread. Training seed 0 ran all 400 episodes and 46,301 environment steps. Training wall time was 83.2 seconds; the full notebook took 89.688 seconds.

The selected checkpoint's best 20-episode training average was 282.4. On 10 separate evaluation episodes (seeds 10000-10009), the greedy policy earned a mean reward of 277.6, standard deviation 60.3 and range 188-420. The 50-episode random baseline (seeds 10000-10049) earned a mean of 20.2, standard deviation 8.0 and range 9-50. The notebook includes the real outputs and training plot. This run improved on random actions, but did **not** solve CartPole at its 500-step limit.

**NOT RUN:** GPU execution, interactive rendering, other operating systems and the optional challenge experiments. These results describe one training seed, not reliability across seeds or a guarantee for another computer.

## Other RL Tasks

Reinforcement Learning nowadays is a fast growing field of research. Some of the interesting examples of reinforcement learning are:

* Teaching a computer to play **Atari Games**. An agent can use screen images as observations, with a CNN to extract features; the environment supplies the reward. Atari environments need the separate `ale-py` package; see the [Arcade Learning Environment installation guide](https://ale.farama.org/getting-started/).
* Teaching a computer to play board games, such as Chess and Go. In 2017, **AlphaZero** learned chess, shogi and Go from scratch by playing against itself, improving at each step.
* In industry, RL is used to create control systems from simulation. Microsoft's Project Bonsai was built for that, but it is no longer available (its product page has been removed).

## Conclusion

We have introduced three ways to train agents from rewards: policy gradients, actor-critic learning and Deep Q-Networks. Results depend on the environment, the algorithm and random choices, so a training run does not always succeed. That is normal in reinforcement learning, and trying again with more training or other settings is part of the work.

To judge an agent fairly:

* Write down the library versions, hyperparameters, environment and random seeds you used.
* Test the trained policy in separate episodes, with seeds you did not use for training.
* Compare it with an agent that picks random actions.
* Report the average and the spread of the returns over many episodes and several training runs, not only your best score.

Seeds make a run easier to repeat, but results can still differ on other hardware or software.

This is just the beginning of your journey into RL. The Challenge and the Assignment below let you practise, and a separate course is the best way to dig deeper.

## 🚀 Challenge

Explore the applications listed in the 'Other RL Tasks' section and try to implement one!

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Review & Self Study

Learn more about classical reinforcement learning in our [Machine Learning for Beginners Curriculum](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Watch [this great video](https://www.youtube.com/watch?v=qv6UVOQ0F44) talking about how a computer can learn to play Super Mario.

## Assignment: [Train a Mountain Car](lab/README.md)

Your goal during this assignment is to train an agent in a different Gymnasium environment: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).
