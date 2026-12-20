# Mecanismos de atenção e Transformers

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Um dos problemas mais importantes no campo de PLN é a **tradução automática**, uma tarefa essencial que está por trás de ferramentas como o Google Tradutor. Nesta seção, vamos nos concentrar na tradução automática ou, de forma mais geral, em qualquer *tarefa de sequência para sequência* tarefa (também chamada de **transdução de sentenças**).

Com RNNs, a tarefa de sequência para sequência é implementada por duas redes recorrentes, em que uma rede, o **codificador**, condensa uma sequência de entrada em um estado oculto, enquanto outra rede, o **decodificador**, desdobra esse estado oculto em um resultado traduzido. Há alguns problemas com essa abordagem:

* O estado final da rede codificadora tem dificuldade para lembrar o início de uma frase, o que causa uma qualidade ruim do modelo para frases longas
* Todas as palavras de uma sequência têm o mesmo impacto no resultado. Na realidade, porém, palavras específicas da sequência de entrada costumam ter mais impacto nas saídas sequenciais do que outras.

**Mecanismos de atenção** oferecem uma maneira de ponderar o impacto contextual de cada vetor de entrada em cada previsão de saída da RNN. Isso é implementado criando conexões diretas entre os estados intermediários da RNN de entrada e os da RNN de saída. Dessa forma, ao gerar o símbolo de saída y<sub>t</sub>, levaremos em conta todos os estados ocultos de entrada h<sub>i</sub>, com diferentes coeficientes de ponderação &alpha;<sub>t,i</sub>.

![Imagem mostrando um modelo codificador/decodificador com uma camada de atenção aditiva](../../../../../translated_images/pt-BR/encoder-decoder-attention.7a726296894fb567.webp)

> O modelo codificador-decodificador com mecanismo de atenção aditiva de [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), citado nesta [publicação de blog](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

A matriz de atenção {&alpha;<sub>i,j</sub>} representaria o grau em que determinadas palavras de entrada participam da geração de uma determinada palavra na sequência de saída. Abaixo está um exemplo dessa matriz:

![Imagem mostrando um alinhamento de exemplo encontrado pelo RNNsearch-50, extraída de Bahdanau - arviz.org](../../../../../translated_images/pt-BR/bahdanau-fig3.09ba2d37f202a6af.webp)

> Figura de [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig.3)

Os mecanismos de atenção são responsáveis por boa parte do estado da arte atual ou quase atual em PLN. No entanto, adicionar atenção aumenta muito o número de parâmetros do modelo, o que levou a problemas de escalabilidade com RNNs. Uma restrição importante para escalar RNNs é que a natureza recorrente dos modelos torna difícil agrupar em lotes e paralelizar o treinamento. Em uma RNN, cada elemento de uma sequência precisa ser processado em ordem sequencial, o que significa que não é fácil paralelizá-lo.

![Um codificador lê caracteres chineses enquanto um decodificador produz a frase em inglês "Knowledge is power".](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Figura de [Blog do Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

A adoção de mecanismos de atenção, combinada com essa restrição, levou à criação dos modelos Transformer que conhecemos e usamos hoje, do BERT (2018) à família GPT de grandes modelos de linguagem.

## Modelos Transformer

Uma das principais ideias por trás dos Transformers é evitar a natureza sequencial das RNNs e criar um modelo que possa ser paralelizado durante o treinamento. Isso é alcançado pela implementação de duas ideias:

* codificação posicional
* usar o mecanismo de autoatenção para capturar padrões em vez de RNNs (ou CNNs) (por isso o artigo que apresenta os Transformers se chama *[Atenção é tudo de que você precisa](https://arxiv.org/abs/1706.03762)*

### Codificação posicional/Embeddings

A ideia da codificação posicional é a seguinte. 
1. Ao usar RNNs, a posição relativa dos tokens é representada pelo número de etapas e, portanto, não precisa ser representada explicitamente. 
2. No entanto, quando passamos a usar atenção, precisamos conhecer as posições relativas dos tokens em uma sequência. 
3. Para obter a codificação posicional, aumentamos nossa sequência de tokens com uma sequência das posições dos tokens na sequência (ou seja, uma sequência de números 0, 1, 2, ...; a figura abaixo começa a contagem em 1, o que funciona da mesma forma).
4. Em seguida, combinamos a posição do token com um vetor de embedding do token. Para transformar a posição (inteira) em um vetor, podemos usar diferentes abordagens:

* Embedding treinável, semelhante ao embedding de tokens. Esta é a abordagem considerada aqui. Aplicamos camadas de embedding tanto aos tokens quanto às suas posições, resultando em vetores de embedding com as mesmas dimensões, que então somamos.
* Função fixa de codificação posicional, conforme proposta no artigo original.

<img src="../../../../../translated_images/pt-BR/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Imagem do autor

O resultado obtido com o embedding posicional representa tanto o token original quanto sua posição na sequência.

### Autoatenção multi-head

Em seguida, precisamos capturar alguns padrões na sequência. Para isso, os Transformers usam um mecanismo de **autoatenção** , que é essencialmente a atenção aplicada à mesma sequência como entrada e saída. A aplicação da autoatenção nos permite levar em conta o **contexto** na frase e identificar quais palavras estão relacionadas entre si. Por exemplo, ela nos permite identificar quais palavras são retomadas por correferências, como *ele*, e também levar em conta o contexto:

![Em "The animal didn't cross the street because it was too tired", a atenção de "it" é mais forte em "animal". Quando "tired" muda para "wide", ela é mais forte em "street".](../../../../../translated_images/pt-BR/CoreferenceResolution.861924d6d384a7d6.webp)

> Imagem do [Blog do Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Nos Transformers, usamos **Atenção multi-head** para dar à rede a capacidade de capturar vários tipos diferentes de dependências, por exemplo, relações de palavras de longo prazo versus curto prazo, correferência versus outros tipos de relações etc.

[Notebook do TensorFlow](TransformersTF.ipynb) contém mais detalhes sobre a implementação das camadas Transformer.

### Atenção do codificador-decodificador

Nos Transformers, a atenção é usada em dois lugares:

* Para capturar padrões no texto de entrada usando autoatenção
* Para realizar a tradução de sequência — é a camada de atenção entre o codificador e o decodificador.

A atenção do codificador-decodificador é muito semelhante ao mecanismo de atenção usado em RNNs, conforme descrito no início desta seção. Este diagrama animado explica o papel da atenção do codificador-decodificador.

![GIF animado mostrando como as avaliações são realizadas em modelos Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Como cada posição de entrada é mapeada independentemente para cada posição de saída, os Transformers podem ser mais paralelizados do que as RNNs, o que possibilita modelos de linguagem muito maiores e mais expressivos. Cada cabeça de atenção pode ser usada para aprender diferentes relações entre palavras, melhorando as tarefas subsequentes de processamento de linguagem natural.

## BERT

**BERT** (Representações de codificador bidirecional de Transformers) é uma rede Transformer muito grande, com várias camadas: 12 camadas para o *BERT-base*, e 24 para o *BERT-large*. Primeiro, o modelo é pré-treinado em um grande corpus de dados textuais (Wikipedia + livros) usando treinamento não supervisionado (prevendo palavras mascaradas em uma frase). Durante o pré-treinamento, o modelo absorve níveis significativos de compreensão da linguagem, que podem então ser aproveitados com outros conjuntos de dados por meio do ajuste fino. Esse processo é chamado de **aprendizado por transferência**.

![O BERT recebe uma frase com uma palavra mascarada e prevê essa palavra a partir da saída na posição mascarada.](../../../../../translated_images/pt-BR/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Imagem [fonte](http://jalammar.github.io/illustrated-bert/)

## ✍️ Exercícios: Transformers

Continue seu aprendizado nos seguintes notebooks:

* [Transformers em PyTorch](TransformersPyTorch.ipynb)
* [Transformers em TensorFlow](TransformersTF.ipynb)

## Conclusão

Nesta aula, você aprendeu sobre Transformers e mecanismos de atenção, ferramentas essenciais no conjunto de recursos de PLN. Há muitas variações de arquiteturas Transformer, incluindo BERT, DistilBERT, BigBird, GPT e outras, que podem ser ajustadas finamente. O [pacote HuggingFace](https://github.com/huggingface/) oferece um repositório para treinar muitas dessas arquiteturas com PyTorch. O Transformers v5 não oferece mais suporte ao TensorFlow, então o [notebook do TensorFlow](TransformersTF.ipynb) implementa um bloco Transformer com Keras e não usa modelos do Hugging Face.

## 🚀 Desafio

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Revisão e estudo individual

* [Publicação de blog](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), que explica o artigo clássico [Atenção é tudo de que você precisa](https://arxiv.org/abs/1706.03762) sobre Transformers.
* [Uma série de publicações de blog](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) sobre Transformers, explicando a arquitetura em detalhes.

## [Tarefa](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->