# Algoritmos genéticos

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Algoritmos genéticos** (AG) se baseiam em uma **abordagem evolucionária** para IA, na qual uma população de soluções candidatas evolui em busca de uma boa solução. Os algoritmos genéticos não garantem um resultado ótimo. O método foi proposto em 1975 por [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Os algoritmos genéticos se baseiam nas seguintes ideias:

* As soluções válidas para o problema podem ser representadas como **genes**
* **O cruzamento** permite combinar duas soluções para obter uma nova solução válida
* **A seleção** é usada para selecionar soluções mais ótimas usando alguma **função de aptidão**
* **As mutações** são introduzidas para desestabilizar a otimização e nos tirar de um mínimo local

Se você quiser implementar um algoritmo genético, precisará do seguinte:

 * Encontrar uma maneira de codificar as soluções do nosso problema usando **genes** g&in;&Gamma;
 * No conjunto de genes &Gamma; precisamos definir uma **função de aptidão** fit: &Gamma;&rightarrow;**R**. Valores menores da função correspondem a soluções melhores.
 * Definir um mecanismo de **cruzamento** para combinar dois genes e obter uma nova solução válida, crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Definir um mecanismo de **mutação** mutate: &Gamma;&rightarrow;&Gamma;.

Em muitos casos, o cruzamento e a mutação são algoritmos bastante simples para manipular genes como sequências numéricas ou vetores de bits.

A implementação específica de um algoritmo genético pode variar de caso para caso, mas a estrutura geral é a seguinte:

1. Selecione uma população inicial G&subset;&Gamma;
2. Selecione aleatoriamente uma das operações que serão realizadas nesta etapa: cruzamento ou mutação
3. **Cruzamento**:
  * Selecione aleatoriamente dois genes g<sub>1</sub>, g<sub>2</sub> &in; G
  * Calcule o cruzamento g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Se fit(g)<fit(g<sub>1</sub>) ou fit(g)<fit(g<sub>2</sub>) - substitua o gene correspondente na população por g.
4. **Mutação** - selecione um gene aleatório g&in;G e substitua-o por mutate(g)
5. Repita a partir da etapa 2 até obtermos um valor de fit suficientemente pequeno ou até que o limite de etapas seja atingido.

## Tarefas típicas

Entre as tarefas normalmente resolvidas por algoritmos genéticos estão:

1. Otimização de cronogramas
1. Empacotamento ideal
1. Corte ideal
1. Aceleração da busca exaustiva

## ✍️ Exercícios: algoritmos genéticos

Continue seus estudos nos seguintes notebooks:

Acesse [este notebook](Genetic.ipynb) para ver dois exemplos de uso de algoritmos genéticos:

1. Divisão justa de um tesouro
1. Problema das 8 rainhas

## Conclusão

Os algoritmos genéticos são usados para resolver muitos problemas, incluindo problemas de logística e busca. A área é inspirada por pesquisas que combinaram temas da psicologia e da ciência da computação. 

## 🚀 Desafio

"Algoritmos genéticos são simples de implementar, mas seu comportamento é difícil de compreender." [fonte](https://wikipedia.org/wiki/Genetic_algorithm) Pesquise uma implementação de um algoritmo genético, como uma que resolva um quebra-cabeça de Sudoku, e explique como ela funciona usando um esboço ou fluxograma.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Revisão e estudo individual

Assista a [este ótimo vídeo](https://www.youtube.com/watch?v=qv6UVOQ0F44) que mostra como um computador pode aprender a jogar Super Mario usando redes neurais treinadas por algoritmos genéticos. Aprenderemos mais sobre computadores que aprendem a jogar jogos assim [na próxima seção](../22-DeepRL/README.md).

## [Tarefa: equação diofantina](Diophantine.ipynb)

Seu objetivo é resolver a chamada **equação diofantina** — uma equação com raízes inteiras. Por exemplo, considere a equação a+2b+3c+4d=30. Você precisa encontrar as raízes inteiras que satisfazem essa equação.

*Esta tarefa foi inspirada por [esta publicação](https://habr.com/post/128704/).*

Dicas:

1. Você pode considerar que as raízes estejam no intervalo [0;30]
1. Como gene, considere usar a lista de valores das raízes

Use [Diophantine.ipynb](Diophantine.ipynb) como ponto de partida.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->