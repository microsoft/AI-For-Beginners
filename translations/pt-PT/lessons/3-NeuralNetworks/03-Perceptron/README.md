# Introdução às redes neuronais: Perceptrão

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Uma das primeiras tentativas de implementar algo semelhante a uma rede neuronal moderna foi feita por Frank Rosenblatt, do Cornell Aeronautical Laboratory, em 1957. Tratava-se de uma implementação em hardware chamada «Mark-1», concebida para reconhecer figuras geométricas simples, como triângulos, quadrados e círculos.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/pt-PT/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/pt-PT/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Imagens [da Wikipédia](https://en.wikipedia.org/wiki/Perceptron)

Uma imagem de entrada era representada por uma matriz de células fotoelétricas de 20x20, pelo que a rede neuronal tinha 400 entradas e uma saída binária. Uma rede simples continha um neurónio, também chamado **unidade lógica de limiar**. Os pesos da rede neuronal funcionavam como potenciómetros que tinham de ser ajustados manualmente durante a fase de treino.

> ✅ Um potenciómetro é um dispositivo que permite ao utilizador ajustar a resistência de um circuito.

> O The New York Times escreveu sobre o perceptrão na altura: *o embrião de um computador eletrónico que [the Navy] se espera que consiga andar, falar, ver, escrever, reproduzir-se e ter consciência da sua existência.*

## Modelo do perceptrão

Suponhamos que temos N características no nosso modelo; nesse caso, o vetor de entrada teria dimensão N. Um perceptrão é um **modelo de classificação binária** ou seja, consegue distinguir entre duas classes de dados de entrada. Vamos assumir que, para cada vetor de entrada x, a saída do perceptrão será +1 ou -1, dependendo da classe. A saída será calculada através da fórmula:

y(x) = f(w<sup>T</sup>x)

em que f é uma função de ativação em degrau

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/pt-PT/activation-func.b4924007c7ce7764.webp"/>

## Treino do perceptrão

Para treinar um perceptrão, precisamos de encontrar um vetor de pesos w que classifique corretamente a maioria dos valores, ou seja, que resulte no menor **erro**. Este erro E é definido pelo **critério do perceptrão** da seguinte forma:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

em que:

* a soma é feita sobre os pontos de dados de treino i que são classificados incorretamente
* x<sub>i</sub> é o dado de entrada, e t<sub>i</sub> é -1 ou +1 para exemplos negativos e positivos, respetivamente.

Este critério é considerado uma função dos pesos w, e precisamos de o minimizar. É frequente utilizar um método chamado **descida do gradiente** é utilizado, começando com alguns pesos iniciais w<sup>(0)</sup>e, em cada passo, atualizamos os pesos de acordo com a fórmula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Aqui &eta; é a chamada **taxa de aprendizagem**, e &nabla;E(w) denota o **gradiente** de E. Depois de calcularmos o gradiente, obtemos

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

O algoritmo em Python é o seguinte:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Conclusão

Nesta aula, aprendeu o que é um perceptrão, um modelo de classificação binária, e como treiná-lo utilizando um vetor de pesos.

## 🚀 Desafio

Se quiser experimentar criar o seu próprio perceptrão, consulte a [referência do componente Perceptrão Médio de Duas Classes](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) no [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Revisão e estudo autónomo

Para ver como podemos utilizar o perceptrão para resolver um problema simples, bem como problemas da vida real, e para continuar a aprender, consulte o [Perceptrão](Perceptron.ipynb) bloco de notas.

Eis um [artigo interessante sobre perceptrões](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) também.

## [Trabalho](lab/README.md)

Nesta aula, implementámos um perceptrão para uma tarefa de classificação binária e utilizámo-lo para classificar dois algarismos manuscritos. Neste laboratório, pede-se que resolva o problema da classificação de algarismos na sua totalidade, ou seja, que determine qual o algarismo que tem maior probabilidade de corresponder a uma determinada imagem.

* [Instruções](lab/README.md)
* [Bloco de notas](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->