# Training Mountain Car to Escape

Lab Assignment from [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Task

Your goal is to train an RL agent to control [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) in Gymnasium.

<img alt="Mountain Car" src="images/mountaincar.png" width="300"/>

## The Environment

Mountain Car consists of a car trapped inside a valley. The goal is to reach the flag on the right hill. The actions are to accelerate left, accelerate right, or not accelerate. The observations are position and velocity. Each step has a reward of -1; an episode terminates on reaching the goal or is truncated at the time limit.

## Starting Notebook

Start the lab by opening [MountainCar.ipynb](MountainCar.ipynb)

## What to do

Adapt the CartPole code from the lesson to Mountain Car. Gymnasium gives every environment the same interface, but your algorithm must still fit each environment's observations, actions, rewards and ending conditions. Mountain Car has two observations (position and velocity) and three actions, and its rewards differ from CartPole's.

When you finish, test your trained policy on many separate episodes and compare it with the random baseline from the notebook. Note your seeds and settings so that others can repeat your run.

## Takeaway

Gymnasium gives every environment the same interface, so trying an RL algorithm on a new environment is often straightforward. You still have to check that the algorithm fits the environment's observations, actions and rewards.

