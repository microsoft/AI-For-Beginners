# Introdução às redes neurais. Perceptron multicamadas

Na seção anterior, você aprendeu sobre o modelo de rede neural mais simples: o perceptron de uma camada, um modelo linear de classificação em duas classes.

Nesta seção, vamos ampliar esse modelo para um framework mais flexível, que nos permitirá:

* realizar **classificação multiclasse** além da classificação em duas classes
* resolver **problemas de regressão** além dos problemas de classificação
* separar classes que não são linearmente separáveis

Também desenvolveremos nosso próprio framework modular em Python, que nos permitirá construir diferentes arquiteturas de redes neurais.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalização do aprendizado de máquina

Vamos começar formalizando o problema de aprendizado de máquina. Suponha que temos um conjunto de dados de treinamento **X** com rótulos **Y**, e precisamos construir um modelo *f* que faça as previsões mais precisas possíveis. A qualidade das previsões é medida pela **função de perda** &lagran;. As seguintes funções de perda são frequentemente usadas:

* Para problemas de regressão, quando precisamos prever um número, podemos usar o **erro absoluto** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ou o **erro quadrático** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Para classificação, podemos medir a **perda 0-1**, proporção de previsões incorretas. Na classificação comum de rótulo único, ela equivale a 1 menos a acurácia. Para treinar com descida do gradiente, costuma-se usar uma função de perda diferenciável, como a **perda logística** .

Para o perceptron de uma camada, a função *f* foi definida como uma função linear *f(x)=wx+b* (em que *w* é a matriz de pesos, *x* é o vetor de características de entrada e *b* é o vetor de viés). Para diferentes arquiteturas de redes neurais, essa função pode assumir uma forma mais complexa.

> No caso da classificação, muitas vezes é desejável obter as probabilidades das classes correspondentes como saída da rede. Para converter números arbitrários em probabilidades (por exemplo, para normalizar a saída), geralmente usamos a função **softmax** e a função &sigma;, *f* passa a ser *f(x)=&sigma;(wx+b)*

Na definição de *f* acima, *w* e *b* são chamados de **parâmetros** &theta;=⟨*w,b*⟩. Dado o conjunto de dados ⟨**X**,**Y**⟩, podemos calcular o erro geral em todo o conjunto de dados como uma função dos parâmetros &theta;.

> ✅ **O objetivo do treinamento de redes neurais é minimizar o erro variando os parâmetros &theta;**

## Otimização por descida do gradiente

Existe um método bem conhecido de otimização de funções chamado **descida do gradiente**. A ideia é que podemos calcular uma derivada (chamada, no caso multidimensional, de **gradiente**) da função de perda em relação aos parâmetros e variá-los de modo que o erro diminua. Isso pode ser formalizado da seguinte maneira:

* Inicialize os parâmetros com alguns valores aleatórios w<sup>(0)</sup>, b<sup>(0)</sup>
* Repita várias vezes a seguinte etapa:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Durante o treinamento, as etapas de otimização devem ser calculadas considerando todo o conjunto de dados (lembre-se de que a perda é calculada como uma soma sobre todas as amostras de treinamento). No entanto, na prática, usamos pequenas partes do conjunto de dados, chamadas de **minilotes**, , e calculamos os gradientes com base em um subconjunto dos dados. Como o subconjunto é escolhido aleatoriamente a cada vez, esse método é chamado de **descida estocástica do gradiente** (SGD).

## Perceptrons multicamadas e retropropagação

Como vimos acima, uma rede de uma camada é capaz de classificar classes linearmente separáveis. Para construir um modelo mais rico, podemos combinar várias camadas da rede. Matematicamente, isso significa que a função *f* teria uma forma mais complexa e seria calculada em várias etapas:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Aqui, &alpha; é uma **função de ativação não linear**, &sigma; é uma função softmax, e os parâmetros &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

O algoritmo de descida do gradiente permaneceria o mesmo, mas seria mais difícil calcular os gradientes. Usando a regra da cadeia para derivação, podemos calcular as derivadas da seguinte forma:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ A regra da cadeia para derivação é usada para calcular as derivadas da função de perda em relação aos parâmetros.

Observe que a parte mais à esquerda de todas essas expressões é a mesma; portanto, podemos calcular as derivadas de forma eficiente começando pela função de perda e percorrendo o grafo computacional "de trás para frente". Esse cálculo do gradiente é chamado de **retropropagação**, ou “backprop”; em seguida, um otimizador, como a descida do gradiente, usa os gradientes para atualizar os parâmetros.

<img alt="compute graph" src="../../../../../translated_images/pt-BR/ComputeGraphGrad.4626252c0de03507.webp"/>

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Vamos abordar a retropropagação com muito mais detalhes no exemplo do nosso notebook.  

## Conclusão

Nesta lição, criamos nossa própria biblioteca de redes neurais e a usamos em uma tarefa simples de classificação bidimensional.

## 🚀 Desafio

No notebook complementar, você implementará seu próprio framework para construir e treinar perceptrons multicamadas. Você poderá ver em detalhes como as redes neurais modernas funcionam.

Acesse o [OwnFramework](OwnFramework.ipynb) notebook e faça as atividades propostas.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Revisão e estudo autônomo

A retropropagação é um algoritmo comum usado em IA e aprendizado de máquina, que vale a pena estudar [com mais detalhes](https://wikipedia.org/wiki/Backpropagation)

## [Tarefa](lab/README.md)

Neste laboratório, você deverá usar o framework construído nesta lição para resolver a tarefa de classificação de dígitos manuscritos MNIST.

* [Instruções](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->