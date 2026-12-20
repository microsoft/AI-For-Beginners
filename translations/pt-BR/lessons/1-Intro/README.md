# Introdução à IA

![Resumo do conteúdo da introdução à IA em um doodle](../../../../translated_images/pt-BR/ai-intro.bf28d1ac4235881c.webp)

> Esquema visual por [Tomomi Imura](https://twitter.com/girlie_mac)

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Inteligência artificial** (IA, abreviadamente) é uma disciplina científica fascinante que estuda como podemos fazer com que os computadores apresentem comportamento inteligente, por exemplo, realizando tarefas que os seres humanos sabem fazer bem.

Originalmente, os computadores foram inventados por [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) para operar com números seguindo um procedimento bem definido — um algoritmo. Os computadores modernos, embora sejam significativamente mais avançados do que o modelo original proposto no século XIX, ainda seguem a mesma ideia de cálculos controlados. Assim, é possível programar um computador para fazer algo se conhecermos a sequência exata de etapas necessárias para atingir o objetivo.

![Foto de uma pessoa](../../../../translated_images/pt-BR/dsh_age.d212a30d4e54fb5f.webp)

> Foto de [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ É difícil expressar a estimativa da idade de uma pessoa a partir de uma foto como um conjunto completo de regras explícitas. A estimativa pode estar errada ou ser enviesada, por isso não deve ser considerada a idade confirmada da pessoa.

---

No entanto, há algumas tarefas para as quais é difícil escrever regras completas. Pense em estimar a idade de uma pessoa a partir de uma foto. Em vez de regras escritas à mão, um computador pode aprender com muitas fotos que indiquem a idade correta. Essa abordagem é chamada de **aprendizado de máquina**, e você conhecerá esse conceito mais adiante nesta aula. As estimativas ainda podem ser imprecisas.

✅ Pense em algumas tarefas que você poderia delegar a um computador e que se beneficiariam da IA. Considere as áreas de finanças, medicina e artes: como elas estão se beneficiando da IA atualmente?

## IA fraca vs. IA forte

IA fraca | IA forte
---------------------------------------|-------------------------------------
IA fraca se refere a sistemas de IA projetados e treinados para uma tarefa específica ou um conjunto restrito de tarefas.|IA forte, ou inteligência artificial geral (IAG), refere-se a sistemas de IA com inteligência e compreensão no nível humano.
Esses sistemas de IA conseguem realizar as tarefas para as quais foram criados ou treinados, muitas vezes muito bem, mas isso, por si só, não demonstra uma inteligência geral no nível humano.|As definições variam, mas IAG geralmente se refere à capacidade de aprender e realizar uma ampla variedade de tarefas intelectuais. A consciência é uma questão distinta e debatida, e não um requisito consensual.
Exemplos de IA fraca incluem assistentes virtuais como Siri ou Alexa, algoritmos de recomendação usados por serviços de streaming e chatbots projetados para tarefas específicas de atendimento ao cliente.|Alcançar a IA forte é um objetivo de longo prazo da pesquisa em IA e exigiria o desenvolvimento de sistemas capazes de raciocinar, aprender, compreender e se adaptar a uma ampla variedade de tarefas e contextos.
A IA fraca é altamente especializada e não possui habilidades cognitivas semelhantes às humanas nem capacidade geral de resolução de problemas além de seu domínio restrito.|A IA forte é atualmente um conceito teórico, e nenhum sistema de IA atingiu esse nível de inteligência geral.

Para saber mais, consulte **[Inteligência Artificial Geral](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (IAG).
## A definição de inteligência e o teste de Turing

Um dos problemas ao lidar com o termo **[inteligência](https://en.wikipedia.org/wiki/Intelligence)** é que não há uma definição clara para esse termo. Pode-se argumentar que a inteligência está relacionada ao **pensamento abstrato**, ou à **autoconsciência**, mas não conseguimos defini-la adequadamente.

![Foto de um gato](../../../../translated_images/pt-BR/photo-cat.8c8e8fb760ffe457.webp)

> [Foto](https://unsplash.com/photos/75715CVEJhI) de [Amber Kipp](https://unsplash.com/@sadmax) no Unsplash

Para perceber a ambiguidade do termo *inteligência*, tente responder a uma pergunta: “Um gato é inteligente?”. Pessoas diferentes tendem a dar respostas diferentes, pois não há um teste universalmente aceito para comprovar se essa afirmação é verdadeira ou não. E se você acha que existe um teste assim, tente submeter seu gato a um teste de QI...

✅ Pense por um minuto em como você define inteligência. Um corvo que consegue sair de um labirinto e alcançar comida é inteligente? E uma criança?

---

Ao discutir a IAG, pesquisadores consideram como avaliar as capacidades de um sistema. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) propôs um jogo de imitação, hoje geralmente chamado de **[Teste de Turing](https://en.wikipedia.org/wiki/Turing_test)**. Em uma das versões, um juiz humano conversa por texto para tentar distinguir um computador de uma pessoa. O resultado mede o desempenho nesse contexto; por si só, não comprova inteligência geral nem consciência.

> Um chatbot chamado [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), desenvolvido em São Petersburgo, chegou perto de passar no teste de Turing em 2014 usando um truque inteligente de personalidade. Ele se apresentava desde o início como um garoto ucraniano de 13 anos, o que explicaria a falta de conhecimento e algumas inconsistências no texto. Após um diálogo de 5 minutos, o bot convenceu 30% dos juízes de que era humano — uma métrica que Turing acreditava que uma máquina conseguiria alcançar até o ano 2000. No entanto, é importante entender que isso não indica que tenhamos criado um sistema inteligente nem que um sistema computacional tenha enganado o interrogador humano: o sistema não enganou os humanos; foram os criadores do bot que o fizeram.!

✅ Você já foi enganado por um chatbot e pensou que estava conversando com uma pessoa? Como ele convenceu você?

## Diferentes abordagens de IA

Se quisermos que um computador se comporte como um ser humano, precisamos, de alguma forma, modelar dentro dele nossa maneira de pensar. Consequentemente, precisamos tentar entender o que torna uma pessoa inteligente.

> Para conseguir programar inteligência em uma máquina, precisamos entender como funcionam nossos próprios processos de tomada de decisão. Se você fizer uma pequena auto-observação, perceberá que alguns processos acontecem subconscientemente — por exemplo, conseguimos distinguir um gato de um cachorro sem pensar nisso — enquanto outros envolvem raciocínio.

Há duas abordagens possíveis para esse problema:

Abordagem de cima para baixo (Raciocínio simbólico) | Abordagem de baixo para cima (Redes neurais)
---------------------------------------|-------------------------------------
Uma abordagem de cima para baixo modela a maneira como uma pessoa raciocina para resolver um problema. Ela envolve extrair **conhecimento** de uma pessoa e representá-lo em um formato legível por computador. Também precisamos desenvolver uma maneira de modelar o **raciocínio** dentro de um computador. | Uma abordagem de baixo para cima modela a estrutura do cérebro humano, composto por um enorme número de unidades simples chamadas **neurônios**. Cada neurônio funciona como uma média ponderada de suas entradas, e podemos treinar uma rede de neurônios para resolver problemas úteis fornecendo **dados de treinamento**.

Há também outras abordagens possíveis para a inteligência:

* Uma abordagem **emergente**, **sinérgica** ou **multiagente** baseia-se no fato de que um comportamento inteligente complexo pode surgir da interação de um grande número de agentes simples. De acordo com a [cibernética evolutiva](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics), a inteligência pode *emergir* de comportamentos reativos mais simples no processo de *transição de metassistemas*.

* Uma abordagem **evolutiva**, ou um **algoritmo genético** é um processo de otimização baseado nos princípios da evolução.

Abordaremos essas abordagens mais adiante no curso, mas, por enquanto, vamos nos concentrar em duas direções principais: de cima para baixo e de baixo para cima.

### A abordagem de cima para baixo

Em uma **abordagem de cima para baixo**, tentamos modelar nosso raciocínio. Como conseguimos acompanhar nossos pensamentos enquanto raciocinamos, podemos tentar formalizar esse processo e programá-lo no computador. Isso é chamado de **raciocínio simbólico**.

As pessoas tendem a ter algumas regras na cabeça que orientam seus processos de tomada de decisão. Por exemplo, ao diagnosticar um paciente, um médico pode perceber que a pessoa está com febre e, portanto, talvez haja alguma inflamação no organismo. Ao aplicar um grande conjunto de regras a um problema específico, o médico pode chegar a um diagnóstico final.

Essa abordagem depende muito da **representação do conhecimento** e do **raciocínio**. Extrair conhecimento de um especialista humano pode ser difícil, porque as pessoas nem sempre conseguem explicar cada etapa de uma decisão. Em tarefas como estimar a idade de alguém a partir de uma foto, pode ser especialmente desafiador escrever um conjunto completo e confiável de regras.

### Abordagem de baixo para cima

Como alternativa, podemos tentar modelar os elementos mais simples do nosso cérebro: um neurônio. Podemos construir uma chamada **rede neural artificial** dentro de um computador e, então, tentar ensiná-la a resolver problemas fornecendo exemplos. Esse processo é semelhante à forma como um bebê aprende sobre o ambiente ao seu redor por meio de observações.

✅ Pesquise um pouco sobre como os bebês aprendem. Quais são os elementos básicos do cérebro de um bebê?

> | E quanto ao aprendizado de máquina?         |      |
> |--------------|-----------|
> | A parte da inteligência artificial que se baseia no aprendizado do computador para resolver um problema com dados é chamada de **aprendizado de máquina**. Não abordaremos o aprendizado de máquina clássico neste curso — recomendamos um currículo separado de [Aprendizado de Máquina para Iniciantes](http://aka.ms/ml-beginners) . |   ![Aprendizado de máquina para iniciantes](../../../../translated_images/pt-BR/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Um breve histórico da IA

A inteligência artificial surgiu como área em meados do século XX. Inicialmente, o raciocínio simbólico era uma abordagem predominante e levou a vários avanços importantes, como os sistemas especialistas — programas de computador capazes de atuar como especialistas em domínios limitados. No entanto, logo ficou claro que essa abordagem não podia ser ampliada com facilidade. Extrair o conhecimento de um especialista, representá-lo em um computador e manter essa base de conhecimento precisa revelou-se uma tarefa muito complexa e cara demais para ser viável em muitos casos. Isso levou ao chamado [inverno da IA](https://en.wikipedia.org/wiki/AI_winter) na década de 1970.

<img alt="Brief History of AI" src="../../../../translated_images/pt-BR/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

Com o passar do tempo, os recursos computacionais ficaram mais baratos e mais dados se tornaram disponíveis, então as abordagens com redes neurais começaram a demonstrar um desempenho excelente em tarefas nas quais competiam com seres humanos, como visão computacional e compreensão da fala. Na última década, o termo inteligência artificial tem sido usado principalmente como sinônimo de redes neurais, porque a maioria dos avanços em IA de que ouvimos falar se baseia nelas.

Podemos observar como as abordagens mudaram, por exemplo, na criação de um programa de computador para jogar xadrez:

* Os primeiros programas de xadrez se baseavam em busca: o programa tentava estimar explicitamente os possíveis movimentos do oponente por um determinado número de jogadas seguintes e selecionava a jogada ideal com base na melhor posição que poderia ser alcançada em poucas jogadas. Isso levou ao desenvolvimento do chamado algoritmo de [poda alfa-beta](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) de busca.
* As estratégias de busca funcionam bem no final da partida, quando o espaço de busca é limitado por um pequeno número de jogadas possíveis. No entanto, no início da partida, o espaço de busca é enorme, e o algoritmo pode ser aprimorado aprendendo com partidas existentes entre jogadores humanos. Experimentos posteriores empregaram o chamado [raciocínio baseado em casos](https://en.wikipedia.org/wiki/Case-based_reasoning), no qual o programa procurava na base de conhecimento situações muito semelhantes à posição atual no jogo.
* Os programas modernos que vencem jogadores humanos se baseiam em redes neurais e [aprendizado por reforço](https://en.wikipedia.org/wiki/Reinforcement_learning), em que os programas aprendem a jogar apenas jogando por muito tempo contra si mesmos e aprendendo com os próprios erros — assim como as pessoas fazem ao aprender xadrez. No entanto, um programa de computador pode jogar muito mais partidas em muito menos tempo e, assim, aprender muito mais rápido.

✅ Pesquise um pouco sobre outros jogos que já foram disputados por IA.

Da mesma forma, podemos observar como mudou a abordagem para criar “programas que conversam” (que talvez passem no teste de Turing) :

* Os primeiros programas desse tipo, como [Eliza](https://en.wikipedia.org/wiki/ELIZA), baseavam-se em regras gramaticais muito simples e na reformulação da frase de entrada como uma pergunta.
* Assistentes de voz, como Siri ou Alexa, são sistemas híbridos. Eles usam redes neurais para converter a fala em texto e reconhecer nossa intenção e, em seguida, empregam algum raciocínio ou algoritmos explícitos para executar as ações solicitadas. Os produtos dessa área mudam rapidamente: a Microsoft descontinuou a Cortana em 2023 e 2024, e o Google começou a substituir o Google Assistente pelo Gemini em celulares em setembro de 2026.
* Os grandes modelos de linguagem modernos conseguem gerar diálogos sobre muitos assuntos. Os aplicativos podem combiná-los com ferramentas ou outros componentes, e suas respostas fluentes ainda podem estar incorretas.

<img alt="the Turing test's evolution" src="../../../../translated_images/pt-BR/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Imagem de Dmitry Soshnikov, [foto](https://unsplash.com/photos/r8LmVbUKgns) de [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Pesquisas recentes em IA

O grande crescimento recente da pesquisa em redes neurais começou por volta de 2010, quando grandes conjuntos de dados públicos começaram a ficar disponíveis. Uma enorme coleção de imagens chamada [ImageNet](https://en.wikipedia.org/wiki/ImageNet), que contém cerca de 14 milhões de imagens anotadas, deu origem ao [Desafio de Reconhecimento Visual em Grande Escala da ImageNet](https://image-net.org/challenges/LSVRC/).

![Precisão do ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

Em 2012, [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) demonstrou a eficácia das redes [neurais convolucionais](../4-ComputerVision/07-ConvNets/README.md) na classificação do ImageNet. As CNNs já eram usadas para classificação de imagens antes de 2012. Em 2015, a arquitetura ResNet alcançou uma melhoria adicional no benchmark de classificação do ImageNet ([artigo sobre a ResNet](https://doi.org/10.1109/CVPR.2016.90)).

Desde então, as redes neurais demonstraram um desempenho muito bem-sucedido em muitas tarefas:

---

Ano | Comparações de benchmark relatadas com humanos
-----|--------
2015 | [Classificação de imagens](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Reconhecimento de fala conversacional](https://arxiv.org/abs/1610.05256)
2018 | [Tradução automática](https://arxiv.org/abs/1803.05567) (do chinês para o inglês)
2020 | [Geração de legendas para imagens](https://arxiv.org/abs/2009.13682)

Essas comparações se aplicam a conjuntos de dados, métodos de avaliação e tarefas específicos; elas não implicam que um sistema iguale a capacidade humana em todas as situações.

Modelos de linguagem grandes, como BERT e GPT, são treinados com grandes coleções de textos e podem ser adaptados para tarefas mais específicas. Seus resultados precisam ser avaliados, especialmente quando erros podem causar danos. Vamos aprender mais sobre [Processamento de Linguagem Natural](../5-NLP/README.md) mais adiante neste curso.

## 🚀 Desafio

Explore a internet para descobrir onde, na sua opinião, a IA é usada de forma mais eficaz. É em um aplicativo de mapas, em algum serviço de conversão de fala em texto ou em um videogame? Pesquise como o sistema foi desenvolvido.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Revisão e estudo individual

Revise a história da IA e do aprendizado de máquina lendo [esta lição](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Escolha um elemento do sketchnote no início desta lição ou desta outra e pesquise-o mais a fundo para compreender o contexto cultural que influenciou sua evolução.

**Tarefa**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->