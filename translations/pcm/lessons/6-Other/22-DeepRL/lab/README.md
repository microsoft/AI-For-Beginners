# Train Mountain Car make e fit escape

Lab assignment from [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Task

Your goal na to train one RL agent make e control [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) inside Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/pcm/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Di Environment

Mountain Car na car wey dey trapped inside one valley. Di goal na to reach di flag for di hill on di right. Di actions na to accelerate go left, accelerate go right, or no accelerate. Di observations na position and velocity. Every step get reward of -1; episode go end when e reach di goal, or dem go cut am short when di time limit reach.

## Notebook to Start With

Start di lab by opening [MountainCar.ipynb](MountainCar.ipynb)

## Wetin to Do

Adapt di CartPole code from di lesson make e work for Mountain Car. Gymnasium dey give every environment di same interface, but your algorithm still gats fit di environment observations, actions, rewards, and conditions wey make am end. Mountain Car get two observations (position and velocity) and three actions, and di rewards no be di same as CartPole own.

When you finish, test your trained policy for plenty separate episodes and compare am with di random baseline from di notebook. Write down your seeds and settings so other people fit repeat your run.

## Main Point

Gymnasium dey give every environment di same interface, so e often dey straightforward to try an RL algorithm for new environment. You still gats check say di algorithm fit di environment observations, actions, and rewards.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->