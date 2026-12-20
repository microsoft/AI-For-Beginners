# Redes generativas

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Redes neuronais recorrentes (RNNs) e as suas variantes com células com portas, como as células de memória de longo e curto prazo (LSTMs) e as unidades recorrentes com portas (GRUs) proporcionaram um mecanismo para a modelação da linguagem, na medida em que conseguem aprender a ordenação das palavras e prever a palavra seguinte numa sequência. Isto permite-nos utilizar RNNs para **tarefas generativas**, como a geração de texto comum, a tradução automática e até a descrição de imagens.

> ✅ Pense em todas as vezes em que beneficiou de tarefas generativas, como a conclusão de texto enquanto escreve. Pesquise as suas aplicações favoritas para descobrir se utilizam RNNs.

Na arquitetura RNN que discutimos na unidade anterior, cada unidade RNN produzia o estado oculto seguinte como resultado. No entanto, também podemos adicionar outro resultado a cada unidade recorrente, o que nos permitiria produzir uma **sequência** (com o mesmo comprimento da sequência original). Além disso, podemos utilizar unidades RNN que não recebem uma entrada em cada passo e que apenas recebem um vetor de estado inicial, produzindo depois uma sequência de resultados.

Isto permite diferentes arquiteturas neuronais, apresentadas na imagem abaixo:

![Imagem que mostra padrões comuns de redes neuronais recorrentes.](../../../../../translated_images/pt-PT/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Imagem do artigo de blogue [Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) de [Andrej Karpaty](http://karpathy.github.io/)

* **Um-para-um** é uma rede neuronal tradicional com uma entrada e uma saída
* **Um-para-muitos** é uma arquitetura generativa que recebe um valor de entrada e gera uma sequência de valores de saída. Por exemplo, se quisermos treinar uma rede de **descrição de imagens** que produza uma descrição textual de uma imagem, podemos usar a imagem como entrada, passá-la por uma CNN para obter o seu estado oculto e, em seguida, fazer com que uma cadeia recorrente gere a legenda palavra a palavra
* **Muitos-para-um** corresponde às arquiteturas RNN que descrevemos na unidade anterior, como a classificação de texto
* **Muitos-para-muitos**, ou **sequence-to-sequence** corresponde a tarefas como a **tradução automática**, em que uma primeira RNN recolhe toda a informação da sequência de entrada no estado oculto e outra cadeia RNN desenrola esse estado na sequência de saída.

Nesta unidade, vamos concentrar-nos em modelos generativos simples que nos ajudam a gerar texto. Para simplificar, vamos utilizar a tokenização ao nível dos caracteres.

Vamos treinar esta RNN para gerar texto passo a passo. Em cada passo, vamos utilizar uma sequência de caracteres com o comprimento de `nchars`e pedir à rede que gere o caráter de saída seguinte para cada caráter de entrada:

![Imagem que mostra um exemplo de geração com uma RNN da palavra «HELLO».](../../../../../translated_images/pt-PT/rnn-generate.56c54afb52f9781d.webp)

Ao gerar texto (durante a inferência), começamos com um **prompt**, que é passado pelas células RNN para gerar o seu estado intermédio; depois, a geração começa a partir desse estado. Geramos um caráter de cada vez e passamos o estado e o caráter gerado a outra célula RNN para gerar o seguinte, até gerarmos caracteres suficientes.

<img src="../../../../../translated_images/pt-PT/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Imagem do autor

## ✍️ Exercícios: Redes generativas

Continue a sua aprendizagem nos seguintes notebooks:

* [Redes generativas com PyTorch](GenerativePyTorch.ipynb)
* [Redes generativas com TensorFlow](GenerativeTF.ipynb)

## Geração de texto suave e temperatura

O resultado de cada célula RNN é uma distribuição de probabilidade dos caracteres. Se escolhermos sempre o caráter com a probabilidade mais elevada como caráter seguinte no texto gerado, o texto pode muitas vezes ficar «preso» a repetir as mesmas sequências de caracteres, como neste exemplo:

```
today of the second the company and a second the company ...
```

No entanto, se observarmos a distribuição de probabilidade do caráter seguinte, a diferença entre algumas das probabilidades mais elevadas pode não ser grande. Por exemplo, um caráter pode ter uma probabilidade de 0,2, outro de 0,19, etc. Por exemplo, ao procurar o caráter seguinte na sequência '*play*', o caráter seguinte pode perfeitamente ser um espaço ou **e** (como na palavra *player*).

Isto leva-nos a concluir que nem sempre é «justo» escolher o caráter com maior probabilidade, pois escolher o segundo com maior probabilidade ainda pode resultar num texto com significado. É mais sensato **amostrar** caracteres da distribuição de probabilidade fornecida pelo resultado da rede. Também podemos utilizar um parâmetro, a **temperatura**, que torna a distribuição de probabilidade mais uniforme, caso queiramos acrescentar mais aleatoriedade, ou mais acentuada, se quisermos dar maior preferência aos caracteres com maior probabilidade.

Explore a implementação desta geração de texto suave nos notebooks indicados acima.

## Conclusão

Embora a geração de texto possa ser útil por si só, os principais benefícios advêm da capacidade de gerar texto com RNNs a partir de um vetor de características inicial. Por exemplo, a geração de texto é utilizada na tradução automática (sequence-to-sequence; neste caso, o vetor de estado do *codificador* é utilizado para gerar ou *descodificar* a mensagem traduzida), ou na geração de uma descrição textual de uma imagem (caso em que o vetor de características seria obtido através de um extrator CNN).

## 🚀 Desafio

Faça alguns módulos de aprendizagem sobre este tópico no Microsoft Learn

* Geração de texto com [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Revisão e estudo autónomo

Eis alguns artigos para aprofundar os seus conhecimentos

* Diferentes abordagens à geração de texto com cadeias de Markov, LSTM e GPT-2: [artigo de blogue](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Exemplo de geração de texto na [documentação do Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Trabalho](lab/README.md)

Vimos como gerar texto caráter a caráter. No laboratório, vai explorar a geração de texto ao nível das palavras.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->