# Algoritmos Genéticos

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Algoritmos Genéticos** (AG) baseiam-se numa **abordagem evolutiva** à IA, na qual uma população de soluções candidatas evolui em busca de uma boa solução. Os algoritmos genéticos não garantem um resultado ótimo. O método foi proposto em 1975 por [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Os algoritmos genéticos baseiam-se nas seguintes ideias:

* As soluções válidas para o problema podem ser representadas como **genes**
* **O cruzamento** permite combinar duas soluções para obter uma nova solução válida
* **A seleção** é utilizada para selecionar soluções mais ótimas através de alguma **função de aptidão**
* **As mutações** são introduzidas para desestabilizar a otimização e evitar que fiquemos presos num mínimo local

Se quiser implementar um algoritmo genético, precisa do seguinte:

 * Encontrar um método para codificar as soluções do nosso problema utilizando **genes** g&in;&Gamma;
 * No conjunto de genes &Gamma; temos de definir uma **função de aptidão** fit: &Gamma;&rightarrow;**R**. Valores mais baixos da função correspondem a melhores soluções.
 * Definir um **cruzamento** mecanismo para combinar dois genes e obter uma nova solução válida cruzamento: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Definir um **mecanismo de** mutação mutate: &Gamma;&rightarrow;&Gamma;.

Em muitos casos, o cruzamento e a mutação são algoritmos bastante simples para manipular genes como sequências numéricas ou vetores de bits.

A implementação específica de um algoritmo genético pode variar de caso para caso, mas a estrutura geral é a seguinte:

1. Selecione uma população inicial G&subset;&Gamma;
2. Selecione aleatoriamente uma das operações a realizar neste passo: cruzamento ou mutação
3. **Cruzamento**:
  * Selecione aleatoriamente dois genes g<sub>1</sub>, g<sub>2</sub> &in; G
  * Calcule o cruzamento g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Se fit(g)<fit(g<sub>1</sub>) ou fit(g)<fit(g<sub>2</sub>) - substitua o gene correspondente na população por g.
4. **Mutação** - selecione um gene aleatório g&in;G e substitua-o por mutate(g)
5. Repita a partir do passo 2 até obtermos um valor suficientemente baixo de fit ou até atingir o limite do número de passos.

## Tarefas típicas

Entre as tarefas normalmente resolvidas por algoritmos genéticos incluem-se:

1. Otimização de horários
1. Empacotamento ótimo
1. Corte ótimo
1. Aceleração da pesquisa exaustiva

## ✍️ Exercícios: Algoritmos Genéticos

Continue a sua aprendizagem nos seguintes notebooks:

Aceda a [este notebook](Genetic.ipynb) para ver dois exemplos da utilização de algoritmos genéticos:

1. Divisão justa de um tesouro
1. Problema das 8 rainhas

## Conclusão

Os algoritmos genéticos são utilizados para resolver muitos problemas, incluindo problemas de logística e de pesquisa. Este campo inspira-se em investigações que combinaram temas da Psicologia e da Ciência da Computação. 

## 🚀 Desafio

«Os algoritmos genéticos são simples de implementar, mas o seu comportamento é difícil de compreender.» [fonte](https://wikipedia.org/wiki/Genetic_algorithm) Pesquise para encontrar uma implementação de um algoritmo genético, por exemplo, para resolver um puzzle de Sudoku, e explique como funciona através de um esboço ou fluxograma.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Revisão e estudo autónomo

Veja [este excelente vídeo](https://www.youtube.com/watch?v=qv6UVOQ0F44) sobre como um computador pode aprender a jogar Super Mario utilizando redes neuronais treinadas por algoritmos genéticos. Aprenderemos mais sobre como os computadores podem aprender a jogar jogos desse tipo [na próxima secção](../22-DeepRL/README.md).

## [Trabalho: Equação diofantina](Diophantine.ipynb)

O seu objetivo é resolver uma chamada **equação diofantina** - uma equação com raízes inteiras. Por exemplo, considere a equação a+2b+3c+4d=30. Tem de encontrar as raízes inteiras que satisfazem esta equação.

*Este trabalho é inspirado por [esta publicação](https://habr.com/post/128704/).*

Sugestões:

1. Pode considerar que as raízes pertencem ao intervalo [0;30]
1. Como gene, considere utilizar a lista de valores das raízes

Utilize [Diophantine.ipynb](Diophantine.ipynb) como ponto de partida.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->