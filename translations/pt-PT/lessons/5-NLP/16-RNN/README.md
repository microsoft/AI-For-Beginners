# Redes neuronais recorrentes

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Nas secções anteriores, temos utilizado representações semânticas ricas do texto e um classificador linear simples sobre as incorporações. Esta arquitetura capta o significado agregado das palavras numa frase, mas não tem em conta a **ordem** das palavras, porque a operação de agregação aplicada às incorporações removeu esta informação do texto original. Como estes modelos não conseguem modelar a ordem das palavras, não podem resolver tarefas mais complexas ou ambíguas, como a geração de texto ou a resposta a perguntas.

Para captar o significado de uma sequência de texto, precisamos de utilizar outra arquitetura de rede neuronal, chamada **rede neuronal recorrente**, ou RNN. Numa RNN, passamos a frase pela rede símbolo a símbolo, e a rede produz um **estado**, que voltamos a passar à rede juntamente com o símbolo seguinte.

![RNN](../../../../../translated_images/pt-PT/rnn.27f5c29c53d727b5.webp)

> Imagem do autor

Dada a sequência de tokens de entrada X<sub>0</sub>,...,X<sub>n</sub>, a RNN cria uma sequência de blocos de rede neuronal e treina-a de ponta a ponta através da retropropagação. Cada bloco da rede recebe um par (X<sub>i</sub>,S<sub>i</sub>) como entrada e produz S<sub>i+1</sub> como resultado. O estado final S<sub>n</sub> ou (saída Y<sub>n</sub>) é passado a um classificador linear para produzir o resultado. Todos os blocos da rede partilham os mesmos pesos e são treinados de ponta a ponta numa única passagem de retropropagação.

Como os vetores de estado S<sub>0</sub>,...,S<sub>n</sub> são passados pela rede, esta consegue aprender as dependências sequenciais entre palavras. Por exemplo, quando a palavra *não* aparece algures na sequência, a rede pode aprender a negar certos elementos do vetor de estado, resultando numa negação.

> ✅ Como os pesos de todos os blocos RNN na imagem acima são partilhados, a mesma imagem pode ser representada por um único bloco (à direita) com um ciclo de realimentação recorrente, que passa o estado de saída da rede de volta à entrada.

## Anatomia de uma célula RNN

Vejamos como está organizada uma célula RNN simples. Recebe como entradas o estado anterior S<sub>i-1</sub> e o símbolo atual X<sub>i</sub> e tem de produzir o estado de saída S<sub>i</sub> (e, por vezes, também nos interessa outra saída Y<sub>i</sub>, como no caso das redes generativas).

Uma célula RNN simples tem duas matrizes de pesos: uma transforma um símbolo de entrada (a que chamaremos W)e outra transforma um estado de entrada (H). Neste caso, a saída da rede é calculada como &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), em que &sigma; é a função de ativação e b é um termo de enviesamento adicional.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/pt-PT/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Imagem do autor

Em muitos casos, os tokens de entrada passam pela camada de embeddings antes de entrar na RNN, para reduzir a dimensionalidade. Neste caso, se a dimensão dos vetores de entrada for *emb_size*, e a dimensão do vetor de estado for *hid_size* — o tamanho de W é *emb_size*&times;*hid_size*, e o tamanho de H é *hid_size*&times;*hid_size*.

## Memória de longo e curto prazo (LSTM)

Um dos principais problemas das RNN clássicas é o chamado **desvanecimento dos gradientes** . Como as RNN são treinadas de ponta a ponta numa única passagem de retropropagação, é difícil propagar o erro até às primeiras camadas da rede, pelo que esta não consegue aprender relações entre tokens distantes. Uma das formas de evitar este problema é introduzir uma **gestão explícita do estado** através das chamadas **portas**. Existem duas arquiteturas deste tipo bem conhecidas: **Memória de longo e curto prazo** (LSTM) e **Unidade de retransmissão controlada** (GRU).

![Imagem de exemplo de uma célula de memória de longo e curto prazo](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Fonte da imagem por determinar

A rede LSTM está organizada de forma semelhante à RNN, mas são transmitidos dois estados de camada para camada: o estado propriamente dito C e o vetor oculto H. Em cada unidade, o vetor oculto H<sub>i</sub> é concatenado com a entrada X<sub>i</sub>, e ambos controlam o que acontece ao estado C através de **portas**. Cada porta é uma rede neuronal com ativação sigmoide, cuja (saída se encontra no intervalo [0,1]), podendo ser entendida como uma máscara bit a bit quando multiplicada pelo vetor de estado. As portas são as seguintes (da esquerda para a direita na imagem acima):

* A porta de **esquecimento** recebe um vetor oculto e determina que componentes do vetor C devemos esquecer e quais devemos manter.
* A porta de **entrada** retira alguma informação dos vetores de entrada e oculto e introdu-la no estado.
* A porta de **saída** transforma o estado através de uma camada linear com ativação *tanh* , e depois seleciona alguns dos seus componentes utilizando um vetor oculto H<sub>i</sub> para produzir um novo estado C<sub>i+1</sub>.

Os componentes do estado C podem ser vistos como sinalizadores que podem ser ativados e desativados. Por exemplo, quando encontramos um nome *Alice* na sequência, podemos assumir que se refere a uma personagem feminina e ativar o sinalizador de que há um substantivo feminino na frase. Quando encontramos mais à frente expressões como *e Tom*, ativamos o sinalizador de que há um substantivo no plural. Assim, manipulando o estado, podemos, em princípio, acompanhar as propriedades gramaticais das partes da frase.

> ✅ Um excelente recurso para compreender o funcionamento interno das LSTM é este ótimo artigo [Compreender as redes LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) de Christopher Olah.

## RNN bidirecionais e multicamada

Abordámos redes recorrentes que operam numa única direção, do início ao fim de uma sequência. Isto parece natural, pois assemelha-se à forma como lemos e ouvimos a fala. No entanto, como em muitos casos práticos temos acesso aleatório à sequência de entrada, pode fazer sentido executar o cálculo recorrente em ambas as direções. Estas redes são designadas **bidirecionais** RNN. Ao trabalhar com uma rede bidirecional, precisamos de dois vetores de estado oculto, um para cada direção.

Uma rede recorrente, unidirecional ou bidirecional, capta determinados padrões numa sequência e pode armazená-los num vetor de estado ou transmiti-los à saída. Tal como acontece com as redes convolucionais, podemos construir outra camada recorrente sobre a primeira para captar padrões de nível superior, partindo dos padrões de baixo nível extraídos pela primeira camada. Isto leva-nos à noção de uma **RNN multicamada** que consiste em duas ou mais redes recorrentes, em que a saída da camada anterior é passada como entrada à camada seguinte.

![Imagem de uma RNN LSTM multicamada](../../../../../translated_images/pt-PT/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Imagem de [esta publicação excelente](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) de Fernando López*

## ✍️ Exercícios: embeddings

Continue a aprendizagem nos seguintes notebooks:

* [RNN com PyTorch](RNNPyTorch.ipynb)
* [RNN com TensorFlow](RNNTF.ipynb)

## Conclusão

Nesta unidade, vimos que as RNN podem ser utilizadas para a classificação de sequências, mas, na verdade, podem realizar muitas outras tarefas, como a geração de texto, a tradução automática e outras. Abordaremos essas tarefas na próxima unidade.

## 🚀 Desafio

Leia alguns textos sobre LSTM e considere as suas aplicações:

- [Memória de longo e curto prazo em grelha](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Mostrar, prestar atenção e descrever: geração de legendas para imagens neuronais
com atenção visual](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Revisão e estudo autónomo

- [Compreender as redes LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) de Christopher Olah.

## [Trabalho: notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->