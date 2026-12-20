# Genetic Algorithms

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetic Algorithms** (GA) dey base on one **evolutionary approach** to AI, wey population of possible solutions dey change to find good solution. Genetic algorithms no dey guarantee say dem go get the best result. Dem propose dis method for 1975 by [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetic Algorithms dey base on dis ideas:

* We fit represent correct solutions to the problem as **genes**
* **Crossover** dey allow us join two solutions together to get one new correct solution
* **Selection** dey help us choose better solutions using some **fitness function**
* **Mutations** dey enter to disturb optimization and help us comot from local minimum

If you wan implement Genetic Algorithm, you need dis things:

 * Find one way to code our problem solutions using **genes** g&in;&Gamma;
 * For di set of genes &Gamma; we need define **fitness function** fit: &Gamma;&rightarrow;**R**. Smaller function values mean say di solutions better.
 * Define **crossover** mechanism to join two genes together make we get one new correct solution crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Define **mutation** mechanism mutate: &Gamma;&rightarrow;&Gamma;.

For plenty cases, crossover and mutation na simple algorithms wey dey change genes as number sequences or bit vectors.

Di way dem implement genetic algorithm fit change from one case to another, but di general structure be dis:

1. Choose one starting population G&subset;&Gamma;
2. Randomly choose one of di operations wey go happen for dis step: crossover or mutation
3. **Crossover**:
  * Randomly choose two genes g<sub>1</sub>, g<sub>2</sub> &in; G
  * Calculate crossover g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * If fit(g)<fit(g<sub>1</sub>) or fit(g)<fit(g<sub>2</sub>) - replace di matching gene for di population with g.
4. **Mutation** - choose random gene g&in;G and replace am with mutate(g)
5. Repeat from step 2 until we get fit value wey small enough, or reach di limit for number of steps.

## Wetin Dem Dey Use Am Do

Tasks wey Genetic Algorithms dey solve usually include:

1. Schedule optimization
1. Best way to pack things
1. Best way to cut things
1. Make exhaustive search faster

## ✍️ Exercises: Genetic Algorithms

Continue your learning for dis notebooks:

Go [dis notebook](Genetic.ipynb) to see two examples of how to use Genetic Algorithms:

1. Fair division of treasure
1. 8 Queens Problem

## Conclusion

Dem dey use Genetic Algorithms to solve plenty problems, including logistics and search problems. Research wey join Psychology and Computer Science inspire dis field. 

## 🚀 Challenge

"Genetic algorithms easy to implement, but e hard to understand how dem dey behave." [source](https://wikipedia.org/wiki/Genetic_algorithm) Do some research find one implementation of genetic algorithm, like one wey solve Sudoku puzzle, then explain how e work with sketch or flowchart.

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Review & Self Study

Watch [dis fine video](https://www.youtube.com/watch?v=qv6UVOQ0F44) wey dey talk about how computer fit learn to play Super Mario using neural networks wey genetic algorithms train. We go learn more about how computer fit learn to play games like dat [for di next section](../22-DeepRL/README.md).

## [Assignment: Diophantine Equation](Diophantine.ipynb)

Your goal na to solve wetin dem dey call **Diophantine equation** - equation wey get integer roots. For example, consider equation a+2b+3c+4d=30. You need find integer roots wey satisfy dis equation.

*Dis assignment get inspiration from [dis post](https://habr.com/post/128704/).*

Hints:

1. You fit assume say di roots dey inside di interval [0;30]
1. For gene, try use di list of root values

Use [Diophantine.ipynb](Diophantine.ipynb) as starting point.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->