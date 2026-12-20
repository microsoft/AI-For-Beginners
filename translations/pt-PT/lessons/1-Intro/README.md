# Introdução à IA

![Resumo da introdução à IA em forma de desenho](../../../../translated_images/pt-PT/ai-intro.bf28d1ac4235881c.webp)

> Esquema visual por [Tomomi Imura](https://twitter.com/girlie_mac)

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Inteligência Artificial** (abreviada como IA) é uma disciplina científica fascinante que estuda como podemos fazer com que os computadores exibam comportamentos inteligentes, por exemplo, executem tarefas em que os seres humanos são bons.

Originalmente, os computadores foram inventados por [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) para operar com números seguindo um procedimento bem definido — um algoritmo. Os computadores modernos, apesar de serem significativamente mais avançados do que o modelo original proposto no século XIX, continuam a seguir a mesma ideia de cálculos controlados. Assim, é possível programar um computador para fazer algo se conhecermos a sequência exata de passos que temos de executar para atingir o objetivo.

![Fotografia de uma pessoa](../../../../translated_images/pt-PT/dsh_age.d212a30d4e54fb5f.webp)

> Fotografia de [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ É difícil expressar a estimativa da idade de uma pessoa a partir de uma fotografia como um conjunto completo de regras explícitas. Uma estimativa pode estar errada ou ser enviesada, pelo que não deve ser tratada como a idade confirmada de uma pessoa.

---

No entanto, há tarefas para as quais é difícil escrever regras completas. Pensemos na estimativa da idade de uma pessoa a partir de uma fotografia. Em vez de escrever as regras à mão, um computador pode aprender com muitas fotografias acompanhadas da idade correta. Esta abordagem chama-se **aprendizagem automática**, e irá conhecê-la mais à frente nesta lição. Ainda assim, as estimativas podem ser imprecisas.

✅ Pense em algumas tarefas que poderia delegar num computador e que beneficiariam da IA. Pense nas áreas das finanças, da medicina e das artes: de que forma estão estas áreas a beneficiar da IA atualmente?

## IA fraca vs. IA forte

IA fraca | IA forte
---------------------------------------|-------------------------------------
A IA fraca refere-se a sistemas de IA concebidos e treinados para uma tarefa específica ou um conjunto restrito de tarefas.|A IA forte, ou Inteligência Artificial Geral (AGI), refere-se a sistemas de IA com inteligência e compreensão ao nível humano.
Estes sistemas de IA conseguem executar as tarefas para as quais foram concebidos ou treinados, muitas vezes muito bem, mas isso, por si só, não demonstra uma inteligência geral ao nível humano.|As definições variam, mas a AGI refere-se geralmente à capacidade de aprender e executar uma vasta gama de tarefas intelectuais. A consciência é uma questão distinta e debatida, e não um requisito consensual.
Entre os exemplos de IA fraca contam-se assistentes virtuais como a Siri ou a Alexa, algoritmos de recomendação utilizados por serviços de streaming e chatbots concebidos para tarefas específicas de atendimento ao cliente.|Alcançar a IA forte é um objetivo a longo prazo da investigação em IA e exigiria o desenvolvimento de sistemas de IA capazes de raciocinar, aprender, compreender e adaptar-se a uma vasta gama de tarefas e contextos.
A IA fraca é altamente especializada e não possui capacidades cognitivas semelhantes às humanas nem capacidades gerais de resolução de problemas para além do seu domínio restrito.|A IA forte é atualmente um conceito teórico e nenhum sistema de IA atingiu este nível de inteligência geral.

Para mais informações, consulte **[Inteligência Artificial Geral](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## A definição de inteligência e o Teste de Turing

Um dos problemas relacionados com o termo **[inteligência](https://en.wikipedia.org/wiki/Intelligence)** é não haver uma definição clara deste termo. Pode argumentar-se que a inteligência está relacionada com o **pensamento abstrato**, ou com a **autoconsciência**, mas não conseguimos defini-la corretamente.

![Fotografia de um gato](../../../../translated_images/pt-PT/photo-cat.8c8e8fb760ffe457.webp)

> [Fotografia](https://unsplash.com/photos/75715CVEJhI) de [Amber Kipp](https://unsplash.com/@sadmax) no Unsplash

Para perceber a ambiguidade do termo *inteligência*, tente responder a esta pergunta: «Um gato é inteligente?». Pessoas diferentes tendem a dar respostas diferentes, pois não existe um teste universalmente aceite que prove se a afirmação é verdadeira ou não. E, se acha que existe, experimente submeter o seu gato a um teste de QI...

✅ Pense durante um minuto na forma como define inteligência. Um corvo que consegue resolver um labirinto e chegar a alguma comida é inteligente? E uma criança?

---

Ao discutir a AGI, os investigadores ponderam como avaliar as capacidades de um sistema. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) propôs um jogo da imitação, hoje geralmente chamado **[Teste de Turing](https://en.wikipedia.org/wiki/Turing_test)**. Numa das versões, um juiz humano conversa por texto para tentar distinguir um computador de uma pessoa. O resultado mede o desempenho nesse contexto; por si só, não demonstra inteligência geral nem consciência.

> Um chatbot chamado [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), desenvolvido em São Petersburgo, esteve perto de passar o Teste de Turing em 2014, recorrendo a um engenhoso truque de personalidade. Anunciava logo de início que era um rapaz ucraniano de 13 anos, o que explicaria a falta de conhecimentos e algumas incoerências no texto. O bot convenceu 30% dos juízes de que era humano após um diálogo de 5 minutos, uma métrica que Turing acreditava que uma máquina conseguiria superar até ao ano 2000. No entanto, é importante compreender que isto não indica que tenhamos criado um sistema inteligente, nem que um sistema informático tenha enganado o interrogador humano: o sistema não enganou as pessoas; foram antes os criadores do bot que o fizeram!

✅ Alguma vez foi levado por um chatbot a pensar que estava a falar com um ser humano? Como é que o convenceu?

## Diferentes abordagens à IA

Se quisermos que um computador se comporte como um ser humano, temos de modelar de alguma forma, dentro do computador, a nossa maneira de pensar. Por conseguinte, temos de tentar compreender o que torna um ser humano inteligente.

> Para conseguirmos programar inteligência numa máquina, temos de compreender como funcionam os nossos próprios processos de tomada de decisão. Se fizer um pouco de introspeção, perceberá que alguns processos ocorrem subconscientemente — por exemplo, conseguimos distinguir um gato de um cão sem pensar nisso —, enquanto outros envolvem raciocínio.

Há duas abordagens possíveis para este problema:

Abordagem descendente (Raciocínio simbólico) | Abordagem ascendente (Redes neuronais)
---------------------------------------|-------------------------------------
Uma abordagem descendente modela a forma como uma pessoa raciocina para resolver um problema. Envolve extrair **conhecimento** de um ser humano e representá-lo num formato legível por computador. Também temos de desenvolver uma forma de modelar o **raciocínio** dentro de um computador. | Uma abordagem ascendente modela a estrutura do cérebro humano, constituído por um enorme número de unidades simples chamadas **neurónios**. Cada neurónio funciona como uma média ponderada das suas entradas e podemos treinar uma rede de neurónios para resolver problemas úteis, fornecendo-lhe **dados de treino**.

Existem ainda outras abordagens possíveis à inteligência:

* Uma abordagem **emergente**, **sinergética** ou **multiagente** baseia-se no facto de que se pode obter um comportamento inteligente complexo através da interação de um grande número de agentes simples. Segundo a [cibernética evolutiva](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics), a inteligência pode *emergir* de comportamentos mais simples e reativos, no processo de *transição metasistémica*.

* Uma abordagem **evolutiva**, ou um **algoritmo genético** é um processo de otimização baseado nos princípios da evolução.

Iremos abordar estas abordagens mais à frente no curso, mas, por agora, vamos concentrar-nos em duas direções principais: descendente e ascendente.

### A abordagem descendente

Numa **abordagem descendente**, tentamos modelar o nosso raciocínio. Como conseguimos acompanhar os nossos pensamentos quando raciocinamos, podemos tentar formalizar este processo e programá-lo no computador. A isto chama-se **raciocínio simbólico**.

As pessoas tendem a ter regras na cabeça que orientam os seus processos de tomada de decisão. Por exemplo, ao diagnosticar um paciente, um médico pode verificar que a pessoa tem febre e, por isso, poderá haver uma inflamação no organismo. Ao aplicar um grande conjunto de regras a um problema específico, um médico poderá chegar a um diagnóstico final.

Esta abordagem depende fortemente da **representação do conhecimento** e do **raciocínio**. A extração de conhecimento de um especialista humano pode ser difícil, porque as pessoas nem sempre conseguem explicar cada etapa de uma decisão. Em tarefas como estimar a idade a partir de uma fotografia, pode ser especialmente difícil escrever um conjunto de regras completo e fiável.

### Abordagem ascendente

Em alternativa, podemos tentar modelar os elementos mais simples do nosso cérebro: um neurónio. Podemos construir aquilo a que se chama uma **rede neuronal artificial** dentro de um computador e, em seguida, tentar ensiná-lo a resolver problemas, fornecendo-lhe exemplos. Este processo é semelhante à forma como um bebé aprende sobre o que o rodeia através da observação.

✅ Pesquise um pouco sobre a forma como os bebés aprendem. Quais são os elementos básicos do cérebro de um bebé?

> | E a aprendizagem automática?         |      |
> |--------------|-----------|
> | A parte da Inteligência Artificial que se baseia na aprendizagem por computador para resolver um problema a partir de dados chama-se **Aprendizagem automática**. Não iremos abordar a aprendizagem automática clássica neste curso — recomendamos antes um programa de estudos separado: [Aprendizagem automática para principiantes](http://aka.ms/ml-beginners) . |   ![Aprendizagem automática para principiantes](../../../../translated_images/pt-PT/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Breve história da IA

A Inteligência Artificial surgiu como área de estudo em meados do século XX. Inicialmente, o raciocínio simbólico era uma abordagem predominante e levou a vários êxitos importantes, como os sistemas periciais — programas informáticos capazes de atuar como especialistas em domínios problemáticos limitados. No entanto, depressa se tornou claro que esta abordagem não era facilmente escalável. Extrair o conhecimento de um especialista, representá-lo num computador e manter essa base de conhecimento atualizada revelou-se uma tarefa muito complexa e demasiado dispendiosa para ser prática em muitos casos. Isto levou ao chamado [inverno da IA](https://en.wikipedia.org/wiki/AI_winter) na década de 1970.

<img alt="Brief History of AI" src="../../../../translated_images/pt-PT/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

Com o passar do tempo, os recursos informáticos tornaram-se mais baratos e passaram a estar disponíveis mais dados, pelo que as abordagens baseadas em redes neuronais começaram a demonstrar um desempenho notável em comparação com os seres humanos em muitas áreas, como a visão por computador e a compreensão da fala. Na última década, o termo Inteligência Artificial tem sido usado sobretudo como sinónimo de redes neuronais, porque muitos dos êxitos da IA de que ouvimos falar se baseiam nelas.

Podemos observar a mudança de abordagens, por exemplo, na criação de um programa informático para jogar xadrez:

* Os primeiros programas de xadrez baseavam-se na pesquisa: o programa tentava explicitamente estimar as jogadas possíveis de um adversário para um determinado número de jogadas seguintes e selecionava uma jogada ótima com base na posição mais favorável que se poderia alcançar em poucas jogadas. Isto levou ao desenvolvimento do chamado algoritmo de pesquisa [com poda alfa-beta](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) .
* As estratégias de pesquisa funcionam bem no final do jogo, quando o espaço de pesquisa é limitado por um pequeno número de jogadas possíveis. No entanto, no início do jogo, o espaço de pesquisa é enorme e o algoritmo pode ser melhorado aprendendo com partidas entre jogadores humanos. As experiências seguintes recorreram ao chamado [raciocínio baseado em casos](https://en.wikipedia.org/wiki/Case-based_reasoning), em que o programa procurava na base de conhecimento casos muito semelhantes à posição atual do jogo.
* Os programas modernos que vencem jogadores humanos baseiam-se em redes neuronais e na [aprendizagem por reforço](https://en.wikipedia.org/wiki/Reinforcement_learning), em que os programas aprendem a jogar jogando durante muito tempo contra si próprios e aprendendo com os seus erros — tal como os seres humanos aprendem a jogar xadrez. No entanto, um programa informático consegue jogar muito mais partidas em muito menos tempo e, por isso, pode aprender muito mais depressa.

✅ Pesquise um pouco sobre outros jogos que tenham sido jogados por IA.

De forma semelhante, podemos observar como mudou a abordagem à criação de «programas falantes» (que possam passar no Teste de Turing) :

* Os primeiros programas deste tipo, como o [Eliza](https://en.wikipedia.org/wiki/ELIZA), baseavam-se em regras gramaticais muito simples e na reformulação da frase de entrada sob a forma de uma pergunta.
* Os assistentes de voz, como a Siri ou a Alexa, são sistemas híbridos. Utilizam redes neuronais para converter a fala em texto e reconhecer a nossa intenção e, em seguida, recorrem a algum raciocínio ou a algoritmos explícitos para executar as ações necessárias. Os produtos nesta área evoluem rapidamente: a Microsoft descontinuou a Cortana em 2023 e 2024, e a Google começou a substituir o Google Assistant pelo Gemini nos telemóveis em setembro de 2026.
* Os grandes modelos de linguagem modernos conseguem gerar diálogos sobre muitos temas. As aplicações podem combiná-los com ferramentas ou outros componentes, mas as respostas fluentes podem continuar a estar incorretas.

<img alt="the Turing test's evolution" src="../../../../translated_images/pt-PT/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Imagem de Dmitry Soshnikov, [fotografia](https://unsplash.com/photos/r8LmVbUKgns) de [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Investigação recente em IA

O enorme crescimento recente da investigação em redes neuronais começou por volta de 2010, quando começaram a ficar disponíveis grandes conjuntos de dados públicos. Uma enorme coleção de imagens chamada [ImageNet](https://en.wikipedia.org/wiki/ImageNet), que contém cerca de 14 milhões de imagens anotadas, deu origem ao [Desafio de reconhecimento visual em larga escala ImageNet](https://image-net.org/challenges/LSVRC/).

![Precisão do ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

Em 2012, [o AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) demonstrou a eficácia das redes neuronais [convolucionais profundas](../4-ComputerVision/07-ConvNets/README.md) na classificação de imagens no ImageNet. As CNN já eram utilizadas na classificação de imagens antes de 2012. Em 2015, a arquitetura ResNet alcançou uma melhoria adicional no benchmark de classificação de imagens do ImageNet ([artigo sobre o ResNet](https://doi.org/10.1109/CVPR.2016.90)).

Desde então, as redes neuronais demonstraram resultados muito bons em muitas tarefas:

---

Ano | Comparações de benchmark publicadas com seres humanos
-----|--------
2015 | [Classificação de imagens](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Reconhecimento automático de fala conversacional](https://arxiv.org/abs/1610.05256)
2018 | [Tradução automática](https://arxiv.org/abs/1803.05567) (do chinês para o inglês)
2020 | [Geração de legendas para imagens](https://arxiv.org/abs/2009.13682)

Estas comparações aplicam-se a conjuntos de dados, métodos de avaliação e tarefas específicos; não significam que um sistema iguale a capacidade humana em todas as situações.

Os grandes modelos de linguagem, como o BERT e o GPT, são treinados com grandes coleções de texto e podem ser adaptados a tarefas mais específicas. Os seus resultados têm de ser avaliados, sobretudo quando os erros podem causar danos. Aprenderemos mais sobre [Processamento de Linguagem Natural](../5-NLP/README.md) mais adiante neste curso.

## 🚀 Desafio

Explore a Internet para determinar onde, na sua opinião, a IA é utilizada de forma mais eficaz. Será numa aplicação de mapas, num serviço de conversão de voz em texto ou num videojogo? Pesquise como o sistema foi desenvolvido.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Revisão e estudo autónomo

Reveja a história da IA e da aprendizagem automática lendo [esta lição](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Escolha um elemento do sketchnote no início dessa lição ou desta e pesquise-o mais aprofundadamente para compreender o contexto cultural que influenciou a sua evolução.

**Trabalho**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->