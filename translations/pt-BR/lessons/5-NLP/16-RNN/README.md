# Redes neurais recorrentes

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Nas seções anteriores, usamos representações semânticas ricas do texto e um classificador linear simples sobre os embeddings. Essa arquitetura captura o significado agregado das palavras em uma frase, mas não leva em conta a **ordem** das palavras, pois a operação de agregação sobre os embeddings removeu essa informação do texto original. Como esses modelos não conseguem modelar a ordem das palavras, não podem resolver tarefas mais complexas ou ambíguas, como geração de texto ou resposta a perguntas.

Para capturar o significado de uma sequência de texto, precisamos usar outra arquitetura de rede neural, chamada **rede neural recorrente**, ou RNN. Em uma RNN, passamos a frase pela rede um símbolo por vez, e a rede produz um **estado**, que então passamos novamente à rede junto com o próximo símbolo.

![RNN](../../../../../translated_images/pt-BR/rnn.27f5c29c53d727b5.webp)

> Imagem do autor

Dada a sequência de tokens de entrada X<sub>0</sub>,...,X<sub>n</sub>, a RNN cria uma sequência de blocos de rede neural e treina essa sequência de ponta a ponta usando retropropagação. Cada bloco da rede recebe um par (X<sub>i</sub>,S<sub>i</sub>) como entrada e produz S<sub>i+1</sub> como resultado. O estado final S<sub>n</sub> ou (saída Y<sub>n</sub>) é encaminhado a um classificador linear para produzir o resultado. Todos os blocos da rede compartilham os mesmos pesos e são treinados de ponta a ponta usando uma única passagem de retropropagação.

Como os vetores de estado S<sub>0</sub>,...,S<sub>n</sub> são passados pela rede, ela consegue aprender as dependências sequenciais entre as palavras. Por exemplo, quando a palavra *não* aparece em algum ponto da sequência, ela pode aprender a negar certos elementos do vetor de estado, resultando em uma negação.

> ✅ Como os pesos de todos os blocos da RNN na imagem acima são compartilhados, a mesma imagem pode ser representada como um único bloco (à direita) com um ciclo de realimentação recorrente, que passa o estado de saída da rede de volta à entrada.

## Anatomia de uma célula RNN

Vamos ver como uma célula RNN simples é organizada. Ela recebe o estado anterior S<sub>i-1</sub> e o símbolo atual X<sub>i</sub> como entradas e precisa produzir o estado de saída S<sub>i</sub> (e, às vezes, também nos interessa outra saída Y<sub>i</sub>, como no caso das redes generativas).

Uma célula RNN simples contém duas matrizes de pesos: uma transforma um símbolo de entrada (vamos chamá-la de W), e outra transforma um estado de entrada (H). Nesse caso, a saída da rede é calculada como &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), em que &sigma; é a função de ativação e b é um viés adicional.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/pt-BR/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Imagem do autor

Em muitos casos, os tokens de entrada passam por uma camada de embedding antes de entrar na RNN, para reduzir a dimensionalidade. Nesse caso, se a dimensão dos vetores de entrada for *emb_size*, e a dimensão do vetor de estado for *hid_size* — o tamanho de W é *emb_size*&times;*hid_size*, e o tamanho de H é *hid_size*&times;*hid_size*.

## Memória de longo e curto prazo (LSTM)

Um dos principais problemas das RNNs clássicas é o chamado problema do **desvanecimento do gradiente** . Como as RNNs são treinadas de ponta a ponta em uma única passagem de retropropagação, é difícil propagar o erro até as primeiras camadas da rede e, assim, a rede não consegue aprender relações entre tokens distantes. Uma das maneiras de evitar esse problema é introduzir o **gerenciamento explícito de estado** por meio das chamadas **portas**. Há duas arquiteturas bastante conhecidas desse tipo: **Memória de longo e curto prazo** (LSTM) e **Unidade de retransmissão com portas** (GRU).

![Imagem que mostra um exemplo de célula de memória de longo e curto prazo](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Fonte da imagem a definir

A rede LSTM é organizada de maneira semelhante a uma RNN, mas dois estados são passados de uma camada para outra: o estado propriamente dito C e o vetor oculto H. Em cada unidade, o vetor oculto H<sub>i</sub> é concatenado com a entrada X<sub>i</sub>, e ambos controlam o que acontece com o estado C por meio de **portas**. Cada porta é uma rede neural com ativação sigmoide e (saída no intervalo [0,1]), que pode ser entendida como uma máscara bit a bit quando multiplicada pelo vetor de estado. Há as seguintes portas (da esquerda para a direita na imagem acima):

* A **porta de esquecimento** recebe um vetor oculto e determina quais componentes do vetor C devemos esquecer e quais devemos manter.
* A **porta de entrada** recebe algumas informações dos vetores de entrada e oculto e as insere no estado.
* A **porta de saída** transforma o estado por meio de uma camada linear com ativação *tanh* e, em seguida, seleciona alguns de seus componentes usando um vetor oculto H<sub>i</sub> para produzir um novo estado C<sub>i+1</sub>.

Os componentes do estado C podem ser entendidos como sinalizadores que podem ser ativados e desativados. Por exemplo, quando encontramos um nome como *Alice* na sequência, podemos presumir que ele se refere a uma personagem feminina e ativar o sinalizador no estado indicando que há um substantivo feminino na frase. Quando encontramos mais adiante expressões como *e Tom*, ativamos o sinalizador indicando que há um substantivo plural. Assim, manipulando o estado, podemos supostamente acompanhar as propriedades gramaticais das partes da frase.

> ✅ Um excelente recurso para entender o funcionamento interno das LSTMs é este ótimo artigo [Entendendo as redes LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) de Christopher Olah.

## RNNs bidirecionais e multicamadas

Discutimos redes recorrentes que operam em uma direção, do início ao fim de uma sequência. Isso parece natural, pois se assemelha à maneira como lemos e ouvimos a fala. No entanto, como em muitos casos práticos temos acesso aleatório à sequência de entrada, pode fazer sentido executar o cálculo recorrente nas duas direções. Essas redes são chamadas de **bidirecionais** RNNs. Ao lidar com uma rede bidirecional, precisamos de dois vetores de estado oculto, um para cada direção.

Uma rede recorrente, unidirecional ou bidirecional, captura determinados padrões em uma sequência e pode armazená-los em um vetor de estado ou passá-los para a saída. Assim como nas redes convolucionais, podemos adicionar outra camada recorrente sobre a primeira para capturar padrões de nível mais alto e construir sobre os padrões de baixo nível extraídos pela primeira camada. Isso nos leva à ideia de uma **RNN multicamada** composta por duas ou mais redes recorrentes, em que a saída da camada anterior é passada como entrada para a próxima camada.

![Imagem que mostra uma RNN LSTM multicamada](../../../../../translated_images/pt-BR/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Imagem de [esta ótima publicação](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) de Fernando López*

## ✍️ Exercícios: embeddings

Continue seu aprendizado nos seguintes notebooks:

* [RNNs com PyTorch](RNNPyTorch.ipynb)
* [RNNs com TensorFlow](RNNTF.ipynb)

## Conclusão

Nesta unidade, vimos que as RNNs podem ser usadas para classificação de sequências, mas, na verdade, podem lidar com muitas outras tarefas, como geração de texto, tradução automática e muito mais. Vamos considerar essas tarefas na próxima unidade.

## 🚀 Desafio

Leia alguns materiais sobre LSTMs e pense em suas aplicações:

- [Memória de longo e curto prazo em grade](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Mostrar, atender e contar: legenda de imagens neurais
Geração com atenção visual](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Revisão e estudo autodirigido

- [Entendendo as redes LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) de Christopher Olah.

## [Tarefa: notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->