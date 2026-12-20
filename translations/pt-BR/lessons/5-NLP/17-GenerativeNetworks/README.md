# Redes generativas

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Redes neurais recorrentes (RNNs) e suas variantes de células com portas, como as células de memória de longo e curto prazo (LSTMs) e as unidades recorrentes com portas (GRUs) forneceram um mecanismo para modelagem de linguagem, pois conseguem aprender a ordem das palavras e prever a próxima palavra em uma sequência. Isso nos permite usar RNNs para **tarefas generativas**, como geração de texto comum, tradução automática e até geração de legendas para imagens.

> ✅ Pense em todas as vezes em que você se beneficiou de tarefas generativas, como o preenchimento de texto enquanto digita. Pesquise seus aplicativos favoritos para descobrir se eles usaram RNNs.

Na arquitetura RNN discutida na unidade anterior, cada unidade RNN produzia o próximo estado oculto como saída. No entanto, também podemos adicionar outra saída a cada unidade recorrente, o que nos permitiria gerar uma **sequência** (com o mesmo comprimento da sequência original). Além disso, podemos usar unidades RNN que não recebem uma entrada a cada etapa e apenas recebem algum vetor de estado inicial, produzindo então uma sequência de saídas.

Isso permite diferentes arquiteturas neurais, mostradas na imagem abaixo:

![Imagem que mostra padrões comuns de redes neurais recorrentes.](../../../../../translated_images/pt-BR/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Imagem da publicação do blog [A eficácia surpreendente das redes neurais recorrentes](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) por [Andrej Karpaty](http://karpathy.github.io/)

* **Um para um** é uma rede neural tradicional com uma entrada e uma saída
* **Um para muitos** é uma arquitetura generativa que recebe um valor de entrada e gera uma sequência de valores de saída. Por exemplo, se quisermos treinar uma rede de **geração de legendas para imagens** que produza uma descrição textual de uma imagem, podemos usar uma imagem como entrada, passá-la por uma CNN para obter seu estado oculto e, em seguida, usar uma cadeia recorrente para gerar a legenda palavra por palavra
* **Muitos para um** corresponde às arquiteturas RNN que descrevemos na unidade anterior, como a classificação de texto
* **Muitos para muitos**, ou **sequência para sequência** corresponde a tarefas como **tradução automática**, em que uma primeira RNN reúne todas as informações da sequência de entrada no estado oculto, e outra cadeia de RNNs desdobra esse estado na sequência de saída.

Nesta unidade, vamos nos concentrar em modelos generativos simples que nos ajudam a gerar texto. Para simplificar, usaremos a tokenização em nível de caractere.

Vamos treinar esta RNN para gerar texto passo a passo. Em cada etapa, usaremos uma sequência de caracteres com comprimento `nchars`, e pediremos à rede que gere o próximo caractere de saída para cada caractere de entrada:

![Imagem que mostra um exemplo da geração, por uma RNN, da palavra 'HELLO'.](../../../../../translated_images/pt-BR/rnn-generate.56c54afb52f9781d.webp)

Ao gerar texto (durante a inferência), começamos com algum **prompt**, que é passado pelas células RNN para gerar seu estado intermediário; então, a geração começa a partir desse estado. Geramos um caractere por vez e passamos o estado e o caractere gerado para outra célula RNN, que gera o próximo caractere, até gerarmos caracteres suficientes.

<img src="../../../../../translated_images/pt-BR/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Imagem do autor

## ✍️ Exercícios: Redes generativas

Continue seu aprendizado nos seguintes notebooks:

* [Redes generativas com PyTorch](GenerativePyTorch.ipynb)
* [Redes generativas com TensorFlow](GenerativeTF.ipynb)

## Geração de texto probabilística e temperatura

A saída de cada célula RNN é uma distribuição de probabilidade dos caracteres. Se sempre escolhermos o caractere com a maior probabilidade como próximo caractere do texto gerado, o texto muitas vezes pode ficar "preso" repetindo as mesmas sequências de caracteres várias vezes, como neste exemplo:

```
today of the second the company and a second the company ...
```

No entanto, se observarmos a distribuição de probabilidade do próximo caractere, a diferença entre algumas das maiores probabilidades pode não ser grande; por exemplo, um caractere pode ter probabilidade 0,2 e outro, 0,19 etc. Por exemplo, ao procurar o próximo caractere na sequência '*play*', o próximo caractere pode ser tanto um espaço quanto **e** (como na palavra *player*).

Isso nos leva à conclusão de que nem sempre é "justo" selecionar o caractere com maior probabilidade, pois escolher o segundo mais provável ainda pode resultar em um texto significativo. É mais sensato **sortear** caracteres da distribuição de probabilidade fornecida pela saída da rede. Também podemos usar um parâmetro, a **temperatura**, que achataria a distribuição de probabilidade, caso quiséssemos adicionar mais aleatoriedade, ou a tornaria mais acentuada, se quiséssemos favorecer os caracteres com maior probabilidade.

Explore como essa geração de texto probabilística é implementada nos notebooks indicados acima.

## Conclusão

Embora a geração de texto possa ser útil por si só, os principais benefícios vêm da capacidade de gerar texto com RNNs a partir de algum vetor de características inicial. Por exemplo, a geração de texto é usada como parte da tradução automática (sequência para sequência; neste caso, o vetor de estado do *codificador* é usado para gerar ou *decodificar* a mensagem traduzida), ou para gerar a descrição textual de uma imagem (caso em que o vetor de características viria de um extrator CNN).

## 🚀 Desafio

Faça algumas lições sobre este tópico no Microsoft Learn

* Geração de texto com [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Revisão e estudo individual

Aqui estão alguns artigos para ampliar seus conhecimentos

* Diferentes abordagens para geração de texto com cadeia de Markov, LSTM e GPT-2: [publicação do blog](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Exemplo de geração de texto na [documentação do Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Atividade](lab/README.md)

Vimos como gerar texto caractere por caractere. No laboratório, você explorará a geração de texto em nível de palavra.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->