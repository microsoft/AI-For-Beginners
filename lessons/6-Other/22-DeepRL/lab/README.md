# Training Mountain Car to Escape

Lab Assignment from [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Task

Your goal is to train an RL agent to control [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) in Gymnasium.

<img alt="Mountain Car" src="images/mountaincar.png" width="300"/>

## The Environment

Mountain Car consists of a car trapped inside a valley. The goal is to reach the flag on the right hill. The actions are to accelerate left, accelerate right, or not accelerate. The observations are position and velocity. Each step has a reward of -1; an episode terminates on reaching the goal or is truncated at the time limit.

## Starting Notebook

Start the lab by opening [MountainCar.ipynb](MountainCar.ipynb)

## Takeaway

Gymnasium provides a common interface, but algorithms still need to handle each environment's observation and action spaces, rewards, and ending conditions. Adapt the CartPole examples to Mountain Car's two observations, three actions, and different reward structure. Compare the trained policy with the random baseline over multiple evaluation episodes, and record seeds and settings.

