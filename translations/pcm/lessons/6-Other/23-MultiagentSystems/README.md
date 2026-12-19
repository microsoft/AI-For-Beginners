# Sistɛm wetin get plenty agent

One way wey fit make intelligence happen na wetin dem dey call **emergent** (or **synergetic**) approach, wey dey based on di fact say di combined behavior of plenty simple agents fit lead to di whole system get more complex (or intelligent) behavior. For theory, dis one dey based on principles of [Collective Intelligence](https://en.wikipedia.org/wiki/Collective_intelligence), [Emergentism](https://en.wikipedia.org/wiki/Emergentism) and [Evolutionary Cybernetics](https://en.wikipedia.org/wiki/Global_brain), wey talk say higher-level systems gain some extra value wen dem combine lower-level systems well (di so-called *principle of metasystem transition*).

## [Quiz before di lecture](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Di area of **Multi-Agent Systems** come out for AI for di 1990s as response to how Internet and distributed systems dey grow. One classical AI textbook, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), dey look classical AI from di point of view of Multi-agent systems.

Di main idea for di Multi-agent approach na **Agent** - one thing wey dey inside some **environment**, wey e fit perceive and act on. Dis na broad definition well-well, and agents fit get plenty different types and classifications:

* According to how dem fit reason:
   - **Reactive** agents dey usually get simple request-response kind behavior
   - **Deliberative** agents dey use some kind logical reasoning/or planning ability
* According to where agent dey run im code:
   - **Static** agents dey work for one network node wey dem assign to dem
   - **Mobile** agents fit move dia code from one network node go another
* According to dia behavior:
   - **Passive agents** no get special goals. Dem fit react to things wey happen outside, but dem no go start any action by demself. 
   - **Active agents** get some goals wey dem dey try reach
   - **Cognitive agents** dey involve complex planning and reasoning

People dey use multi-agent systems for plenty applications today:

* For games, plenty characters wey no be player dey use some kind AI, and person fit consider dem intelligent agents
* For video production, dem dey usually use multi-agent simulation to render complex 3D scenes wey get plenty people
* For systems modeling, dem dey use multi-agent approach to simulate how complex model dey behave. For example, dem don successfully use multi-agent approach to predict how COVID-19 go spread for di whole world. Dem fit also use similar approach to model traffic for city, and see how e go react to changes for traffic rules.
* For complex automation systems, each device fit act as independent agent, wey make di whole system less monolithic and more strong.

We no go spend plenty time to go deep into multi-agent systems, but make we look one example of **Multi-Agent Modeling**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) na environment for multi-agent modeling wey dey based on one changed version of [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) programming language. Dem develop dis language to teach children programming ideas, and e dey let you control one agent wey dem call **turtle**, wey fit move and leave mark behind. Dis one dey make am possible to create complex geometric shapes, wey na visual way to understand how agent dey behave.

For NetLogo, we fit create plenty turtles by using di `create-turtles` command. Then we fit tell all di turtles to do some things (for di example below, every turtle dey move forward 10 steps):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Of course, e no interesting if all di turtles do di same thing, so we fit `ask` groups of turtles, for example, dem wey dey near one particular point. We fit also create turtles wey get different *breeds* by using di `breed [cats cat]` command. For dis case `cat` na di name of one breed, and we need to state both di singular and plural word, because different commands dey use different forms to make things clear.

> ✅ We no go learn di NetLogo language itself - you fit visit dis fine [Beginner's Interactive NetLogo Dictionary](https://ccl.northwestern.edu/netlogo/bind/) resource if you wan learn more.

You fit [download](https://ccl.northwestern.edu/netlogo/download.shtml) and install NetLogo make you try am.

### Models Library

One good thing about NetLogo na say e get library of working models wey you fit try. Go to **File &rightarrow; Models Library**, and you go see plenty model categories wey you fit choose from.

<img alt="NetLogo Models Library" src="../../../../../translated_images/pcm/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Screenshot of di models library by Dmitry Soshnikov

You fit open one of di models, for example **Biology &rightarrow; Flocking**.

### Main Principles

After you open di model, e go carry you go di main NetLogo screen. Dis na sample model wey dey describe di population of wolves and sheep when resources dey limited (grass).

![NetLogo Main Screen](../../../../../translated_images/pcm/NetLogo-Main.32653711ec1a01b3.webp)

> Screenshot by Dmitry Soshnikov

For dis screen, you fit see:

* Di **Interface** section wey get:
  - Di main area, where all agents dey live
  - Different controls: buttons, sliders, and so on
  - Graphs wey you fit use show simulation parameters
* Di **Code** tab wey get editor, where you fit type NetLogo program

Most times, di interface go get one **Setup** button, wey dey initialize di simulation state, and one **Go** button wey dey start di execution. Di code dey handle dem through handlers wey match dem, like dis:

```netlogo
to go
...
end
```

NetLogo world get dis kind objects:

* **Agents** (turtles) wey fit move across di area and do something. You dey tell agents wetin to do by using `ask turtles [...]` syntax, and all agents for *turtle mode*.
* **Patches** na square areas of di field where agents dey live. You fit refer to all agents wey dey on di same patch, or change patch colors and some other properties. You fit also `ask patches` make dem do something.
* **Observer** na one special agent wey dey control di world. All button handlers dey run for *observer mode*.

> **Note:** For NetLogo, `ask` dey give each agent for one group command (like all di turtles) one by one, in random order, no be all at once. Di order fit affect di results (see di [NetLogo programming guide](https://docs.netlogo.org/programming.html#ask)). Even so, small code for each agent fit create complex behavior for di whole simulation.

### Flocking

As example of multi-agent behavior, make we look **[Flocking](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Flocking na complex pattern wey resemble how flocks of birds dey fly. If you watch dem fly, you fit think say dem dey follow some kind group algorithm, or say dem get some kind *collective intelligence*. But dis complex behavior dey come out wen each individual agent (for dis case, one *bird*) dey only observe some other agents wey dey near am, and dey follow three simple rules:

* **Alignment** - e dey turn go di average direction wey nearby agents dey face
* **Cohesion** - e dey try turn go di average position of nearby agents (*long range attraction*)
* **Separation** - wen e dey too near other birds, e dey try move away (*short range repulsion*)

You fit run di flocking example and observe how e dey behave. You fit also adjust parameters like *how much dem dey separate*, or di *viewing range*, wey dey set how far each bird fit see. Notice say if you reduce viewing range to 0, all birds go blind and flocking go stop. If you reduce separation to 0, all birds go gather into one straight line.

> ✅ Go to di **Code** tab and see where dem put di three flocking rules (alignment, cohesion and separation) inside di code. Notice how we dey refer only to agents wey dey within view.

### Other Models to see

Get some other interesting models wey you fit try:

* **Art &rightarrow; Fireworks** dey show how person fit see firework as group behavior of individual streams of fire
* **Social Science &rightarrow; Traffic Basic** and **Social Science &rightarrow; Traffic Grid** dey show city traffic model for 1D and 2D Grid, with or without traffic lights. Each car for di simulation dey follow dis rules:
   - If space for front of am dey empty - e go speed up (reach some maximum speed)
   - If e see obstacle for front - e go brake (and you fit adjust how far driver fit see)
* **Social Science &rightarrow; Party** dey show how people dey gather during cocktail party. You fit find di combination of parameters wey go make happiness for di group increase fastest.

As you fit see from dis examples, multi-agent simulations fit help well-well to understand how complex system dey behave when e get individuals wey dey follow di same or similar logic. Person fit also use am to control virtual agents, like [NPCs](https://en.wikipedia.org/wiki/NPC) for computer games, or agents inside 3D animated worlds.

## Deliberative Agents

Di agents wey we describe above dey simple well-well, dem dey react to changes for environment by using some kind algorithm. So dem na **reactive agents**. But sometimes agents fit reason and plan wetin dem go do, and for dat case dem dey call dem **deliberative**.

One example wey fit happen na personal agent wey somebody ask to plan trip. E fit contact other agents wey e get permission to use, like airline and hotel agents, to find flights wey dey available and hotel prices, then try negotiate good price. Before e book or pay for anything, e suppose show di plan to im owner and wait for clear approval. Wetin e fit access and do suppose dey limited to wetin di task need.

To do dis, agents need to **communicate**. To communicate well, dem need:

* Some **standard languages to exchange knowledge**, like [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) and [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Dem design dis languages based on [Speech Act theory](https://en.wikipedia.org/wiki/Speech_act).
* Di languages suppose also get some **protocols for negotiations**, wey dey based on different **auction types**.
* One **common ontology** wey dem go use, so dem go refer to di same ideas and know wetin dem mean
* One way to **discover** wetin different agents fit do, wey also dey based on some kind ontology

Deliberative agents dey much more complex pass reactive agents, because dem no just dey react to changes for environment; dem suppose fit also *start* actions. One architecture wey dem propose for deliberative agents na di so-called Belief-Desire-Intention (BDI) agent:

* **Beliefs** dey form one set of knowledge about di agent environment. Person fit arrange am as knowledge base or set of rules wey agent fit use for one particular situation for di environment.
* **Desires** dey show wetin agent wan do, wey be im goals. For example, di goal of di personal assistant agent wey we mention above na to plan trip wey im owner go approve, and di hotel agent goal na to make di biggest profit.
* **Intentions** na particular actions wey agent plan to use reach im goals. Actions dey usually change di environment and make agent communicate with other agents.

Some platforms dey available to build multi-agent systems, like [JADE](https://jade.tilab.com/). [Dis paper](https://arxiv.org/pdf/2007.08961) get review of multi-agent platforms, plus short history of multi-agent systems and different ways people dey use dem.

## Conclusion

Multi-Agent systems fit get plenty different forms and people fit use dem for plenty applications. 
All of dem dey usually focus on di simpler behavior of one agent, then dem achieve more complex behavior for di whole system because of **synergetic effect**.

## 🚀 Challenge

Carry wetin you learn for dis lesson go real life and try plan one multi-agent system wey fit solve problem. For example, wetin multi-agent system go need to do to make school bus route better? How e fit work for bakery?

## [Quiz after di lecture](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Review & Self Study

Review how people dey use dis kind system for industry. Choose one area like manufacturing or video game industry, and find out how dem fit use multi-agent systems to solve special problems.

## [NetLogo Assignment](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->