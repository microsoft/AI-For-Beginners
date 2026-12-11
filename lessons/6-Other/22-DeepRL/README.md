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

> The CartPole notebooks below use Gymnasium. Their training examples require TensorFlow or PyTorch, respectively; optional visualization requires the classic-control rendering dependencies and a display. Their training performance has not been validated as part of this update.

## CartPole Balancing

You have probably all seen modern balancing devices such as the *Segway* or *Gyroscooters*. They are able to automatically balance by adjusting their wheels in response to a signal from an accelerometer or gyroscope. In this section, we will learn how to solve a similar problem - balancing a pole. It is similar to a situation when a circus performer needs to balance a pole on his hand - but this pole balancing only occurs in 1D.

A simplified version of balancing is known as a **CartPole** problem. In the cartpole world, we have a horizontal slider that can move left or right, and the goal is to balance a vertical pole on top of the slider as it moves.

<img alt="a cartpole" src="images/cartpole.png" width="200"/>

To create and use this environment, we need a couple of lines of Python code:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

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
* `env.reset` starts an episode and returns an observation and additional information.
* `env.step` takes an action and returns an observation, reward, `terminated`, `truncated`, and additional information. Termination means the task ended; truncation generally means an external limit, such as a time limit, ended the episode. Both end the loop, but value-based learning often bootstraps on truncation and not on termination.

This example runs without a display and uses a random policy, so it does not train an agent. For a visual window, create a separate environment with `render_mode="human"`; rendering requires a compatible display and the classic-control dependencies.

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

## ✍️ Exercises: Policy Gradients and Actor-Critic RL

Continue your learning in the following notebooks:

* [RL in TensorFlow](CartPole-RL-TF.ipynb)
* [RL in PyTorch](CartPole-RL-PyTorch.ipynb)

## Other RL Tasks

Reinforcement Learning nowadays is a fast growing field of research. Some of the interesting examples of reinforcement learning are:

* Teaching a computer to play **Atari Games**. An agent can use screen images as observations, with a CNN to extract features; the environment supplies the reward. Atari environments require additional packages; see the [Gymnasium Atari documentation](https://gymnasium.farama.org/environments/atari/).
* Teaching a computer to play board games, such as Chess and Go. Recently state-of-the-art programs like **Alpha Zero** were trained from scratch by two agents playing against each other, and improving at each step.
* In industry, RL is used to create control systems from simulation. A service called [Bonsai](https://azure.microsoft.com/services/project-bonsai/?WT.mc_id=academic-77998-cacaste) is specifically designed for that.

## Conclusion

We have introduced two ways to train agents from rewards. Results depend on the environment, algorithm, and random choices; a successful run is not guaranteed.

For a meaningful evaluation, record library versions, hyperparameters, environment and random seeds. Evaluate the trained policy in separate episodes with seeds not used for training, compare it with a random-action baseline, and report the distribution of returns over multiple episodes and training runs rather than a single best score. Seeding improves reproducibility but does not guarantee identical results across hardware or software.

## 🚀 Challenge

Explore the applications listed in the 'Other RL Tasks' section and try to implement one!

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Review & Self Study

Learn more about classical reinforcement learning in our [Machine Learning for Beginners Curriculum](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Watch [this great video](https://www.youtube.com/watch?v=qv6UVOQ0F44) talking about how a computer can learn to play Super Mario.

## Assignment: [Train a Mountain Car](lab/README.md)

Your goal during this assignment is to train an agent in a different Gymnasium environment: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).
