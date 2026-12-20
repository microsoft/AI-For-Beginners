# Mecanismos de atenção e Transformers

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Um dos problemas mais importantes no domínio do PLN é a **tradução automática**, uma tarefa essencial subjacente a ferramentas como o Google Tradutor. Nesta secção, iremos focar-nos na tradução automática ou, de forma mais geral, em qualquer tarefa de *sequência para sequência* tarefa (também designada por **transdução de frases**).

Com RNNs, a tarefa de sequência para sequência é implementada por duas redes recorrentes, em que uma rede, o **codificador**, condensa uma sequência de entrada num estado oculto, enquanto outra rede, o **descodificador**, desdobra este estado oculto num resultado traduzido. Esta abordagem tem alguns problemas:

* O estado final da rede codificadora tem dificuldade em reter o início de uma frase, o que resulta numa qualidade inferior do modelo para frases longas
* Todas as palavras de uma sequência têm o mesmo impacto no resultado. No entanto, na realidade, certas palavras da sequência de entrada têm frequentemente mais impacto nas saídas sequenciais do que outras.

**Os mecanismos de atenção** permitem ponderar o impacto contextual de cada vetor de entrada em cada previsão de saída da RNN. A implementação consiste em criar atalhos entre estados intermédios da RNN de entrada e da RNN de saída. Deste modo, ao gerar o símbolo de saída y<sub>t</sub>, teremos em conta todos os estados ocultos de entrada h<sub>i</sub>, com diferentes coeficientes de ponderação &alpha;<sub>t,i</sub>.

![Imagem de um codificador/descodificador com uma camada de atenção aditiva](../../../../../translated_images/pt-PT/encoder-decoder-attention.7a726296894fb567.webp)

> O modelo codificador-descodificador com mecanismo de atenção aditiva em [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), citado de [esta publicação de blogue](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

A matriz de atenção {&alpha;<sub>i,j</sub>} representaria o grau em que determinadas palavras de entrada contribuem para a geração de uma dada palavra na sequência de saída. Segue-se um exemplo deste tipo de matriz:

![Imagem de um alinhamento de exemplo encontrado pelo RNNsearch-50, retirada de Bahdanau - arviz.org](../../../../../translated_images/pt-PT/bahdanau-fig3.09ba2d37f202a6af.webp)

> Figura de [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig.3)

Os mecanismos de atenção são responsáveis por grande parte do estado da arte atual, ou quase atual, em PLN. No entanto, a adição de atenção aumenta significativamente o número de parâmetros do modelo, o que levou a problemas de escalabilidade com as RNNs. Uma limitação fundamental à escalabilidade das RNNs é a natureza recorrente dos modelos, que dificulta o processamento em lotes e a paralelização do treino. Numa RNN, cada elemento de uma sequência tem de ser processado por ordem, o que significa que não é fácil paralelizá-lo.

![Um codificador lê carateres chineses enquanto um descodificador produz a expressão inglesa "Knowledge is power".](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Figura de [o blogue da Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

A adoção de mecanismos de atenção, aliada a esta limitação, levou à criação dos modelos Transformer que conhecemos e utilizamos atualmente, desde o BERT (2018) até à família GPT de grandes modelos de linguagem.

## Modelos Transformer

Uma das principais ideias subjacentes aos Transformers é evitar a natureza sequencial das RNNs e criar um modelo que possa ser paralelizado durante o treino. Isto é conseguido através da implementação de duas ideias:

* codificação posicional
* utilizar mecanismos de autoatenção para captar padrões em vez de RNNs (ou CNNs) (por isso, o artigo que introduz os Transformers se chama *[Attention Is All You Need](https://arxiv.org/abs/1706.03762)*

### Codificação posicional/Incorporação

A ideia da codificação posicional é a seguinte. 
1. Ao utilizar RNNs, a posição relativa dos tokens é representada pelo número de passos e, por isso, não precisa de ser representada explicitamente. 
2. No entanto, quando passamos a utilizar atenção, precisamos de conhecer as posições relativas dos tokens numa sequência. 
3. Para obter a codificação posicional, acrescentamos à nossa sequência de tokens uma sequência com as posições dos tokens na sequência (ou seja, uma sequência de números 0, 1, 2, ...; a figura abaixo começa a contagem em 1, o que funciona da mesma forma).
4. Em seguida, combinamos a posição do token com um vetor de incorporação do token. Para transformar a posição (inteira) num vetor, podemos utilizar diferentes abordagens:

* Incorporação treinável, semelhante à incorporação dos tokens. Esta é a abordagem que consideramos aqui. Aplicamos camadas de incorporação aos tokens e às respetivas posições, obtendo vetores de incorporação com as mesmas dimensões, que depois somamos.
* Função fixa de codificação posicional, conforme proposto no artigo original.

<img src="../../../../../translated_images/pt-PT/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Imagem do autor

O resultado obtido com a incorporação posicional representa tanto o token original como a sua posição numa sequência.

### Autoatenção multi-cabeça

Em seguida, precisamos de captar alguns padrões na nossa sequência. Para isso, os Transformers utilizam um mecanismo de **autoatenção** , que consiste essencialmente em aplicar atenção à mesma sequência como entrada e saída. A aplicação da autoatenção permite-nos ter em conta o **contexto** na frase e perceber quais as palavras que estão relacionadas entre si. Por exemplo, permite-nos perceber a que palavras se referem as correferências, como *it*, e também ter em conta o contexto:

![Em "The animal didn't cross the street because it was too tired" (O animal não atravessou a rua porque estava demasiado cansado), a atenção de "it" incide sobretudo em "animal". Quando "tired" muda para "wide", incide sobretudo em "street".](../../../../../translated_images/pt-PT/CoreferenceResolution.861924d6d384a7d6.webp)

> Imagem do [blogue da Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Nos Transformers, utilizamos a **atenção multi-cabeça** para dar à rede a capacidade de captar vários tipos diferentes de dependências, por exemplo, relações entre palavras de curto e longo prazo, correferência ou outros tipos de relações, etc.

[O notebook do TensorFlow](TransformersTF.ipynb) contém mais pormenores sobre a implementação de camadas Transformer.

### Atenção do codificador-descodificador

Nos Transformers, a atenção é utilizada em dois locais:

* Para captar padrões no texto de entrada através da autoatenção
* Para efetuar a tradução de sequências: é a camada de atenção entre o codificador e o descodificador.

A atenção do codificador-descodificador é muito semelhante ao mecanismo de atenção utilizado nas RNNs, tal como descrito no início desta secção. Este diagrama animado explica o papel da atenção do codificador-descodificador.

![GIF animado que mostra como são efetuadas as avaliações nos modelos Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Como cada posição de entrada é mapeada de forma independente para cada posição de saída, os Transformers conseguem paralelizar melhor do que as RNNs, o que permite criar modelos de linguagem muito maiores e mais expressivos. Cada cabeça de atenção pode ser utilizada para aprender diferentes relações entre palavras, melhorando as tarefas de processamento de linguagem natural a jusante.

## BERT

**BERT** (Representações bidirecionais de codificadores a partir de Transformers) é uma rede Transformer muito grande, com várias camadas: 12 camadas para o *BERT-base*, e 24 para o *BERT-large*. O modelo é primeiro pré-treinado num grande corpus de dados de texto (Wikipedia + livros) utilizando aprendizagem não supervisionada (para prever palavras ocultas numa frase). Durante o pré-treino, o modelo assimila um nível considerável de compreensão da linguagem, que pode depois ser aproveitado com outros conjuntos de dados através do ajuste fino. Este processo chama-se **aprendizagem por transferência**.

![O BERT recebe uma frase com uma palavra mascarada e prevê essa palavra a partir da saída na posição mascarada.](../../../../../translated_images/pt-PT/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Imagem [fonte](http://jalammar.github.io/illustrated-bert/)

## ✍️ Exercícios: Transformers

Continue a sua aprendizagem nos seguintes notebooks:

* [Transformers em PyTorch](TransformersPyTorch.ipynb)
* [Transformers em TensorFlow](TransformersTF.ipynb)

## Conclusão

Nesta lição, aprendeu sobre Transformers e mecanismos de atenção, ferramentas essenciais no conjunto de ferramentas de PLN. Existem muitas variantes de arquiteturas Transformer, incluindo BERT, DistilBERT, BigBird, GPT e outras, que podem ser ajustadas. O pacote [HuggingFace](https://github.com/huggingface/) disponibiliza um repositório para treinar muitas destas arquiteturas com PyTorch. O Transformers v5 já não é compatível com TensorFlow, pelo que o notebook de [TensorFlow](TransformersTF.ipynb) implementa um bloco Transformer com Keras e não utiliza modelos da Hugging Face.

## 🚀 Desafio

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Revisão e estudo autónomo

* [Publicação de blogue](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), que explica o clássico artigo [Attention Is All You Need](https://arxiv.org/abs/1706.03762) sobre Transformers.
* [Uma série de publicações de blogue](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) sobre Transformers, que explica a arquitetura em pormenor.

## [Trabalho prático](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->