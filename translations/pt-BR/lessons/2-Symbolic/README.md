# Representação do Conhecimento e Sistemas Especialistas

![Resumo do conteúdo de IA Simbólica](../../../../translated_images/pt-BR/ai-symbolic.715a30cb610411a6.webp)

> Esquete de [Tomomi Imura](https://twitter.com/girlie_mac)

A busca pela inteligência artificial se baseia na busca pelo conhecimento, para compreender o mundo de maneira semelhante à dos seres humanos. Mas como fazer isso?

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Nos primórdios da IA, a abordagem de cima para baixo para criar sistemas inteligentes (discutida na aula anterior) era popular. A ideia era extrair o conhecimento das pessoas e colocá-lo em algum formato legível por máquina para, então, usá-lo para resolver problemas automaticamente. Essa abordagem se baseava em duas grandes ideias:

* Representação do Conhecimento
* Raciocínio

## Representação do Conhecimento

Um dos conceitos importantes da IA Simbólica é o **conhecimento**. É importante diferenciar conhecimento de *informação* ou *dados*. Por exemplo, podemos dizer que os livros contêm conhecimento, pois podemos estudá-los e nos tornar especialistas. No entanto, o que os livros contêm é, na verdade, chamado de *dados*, e, ao ler livros e integrar esses dados ao nosso modelo de mundo, transformamos esses dados em conhecimento.

> ✅ **Conhecimento** é algo que está contido em nossa mente e representa nossa compreensão do mundo. Ele é obtido por meio de um processo ativo de **aprendizagem** , que integra as informações que recebemos ao nosso modelo ativo do mundo.

Na maioria das vezes, não definimos conhecimento de forma estrita, mas o relacionamos a outros conceitos afins usando a [Pirâmide DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Ela contém os seguintes conceitos:

* **Dados** são algo representado em meios físicos, como texto escrito ou palavras faladas. Os dados existem independentemente dos seres humanos e podem ser transmitidos entre pessoas.
* **Informação** é a maneira como interpretamos os dados em nossa mente. Por exemplo, quando ouvimos a palavra *computador*, , temos alguma compreensão do que ela significa.
* **Conhecimento** é a informação integrada ao nosso modelo de mundo. Por exemplo, depois que aprendemos o que é um computador, começamos a ter algumas ideias sobre como ele funciona, quanto custa e para que pode ser usado. Essa rede de conceitos inter-relacionados forma nosso conhecimento.
* **Sabedoria** é mais um nível da nossa compreensão do mundo e representa o *metaconhecimento*, por exemplo, alguma noção de como e quando o conhecimento deve ser usado.

<img src="../../../../translated_images/pt-BR/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Imagem [da Wikipédia](https://commons.wikimedia.org/w/index.php?curid=37705247), por Longlivetheux - trabalho próprio, CC BY-SA 4.0*

Assim, o problema da **representação do conhecimento** é encontrar uma maneira eficaz de representar o conhecimento dentro de um computador na forma de dados, para que possa ser usado automaticamente. Isso pode ser visto como um espectro:

![Espectro da representação do conhecimento](../../../../translated_images/pt-BR/knowledge-spectrum.b60df631852c0217.webp)

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

* À esquerda, há tipos muito simples de representação do conhecimento que podem ser usados com eficácia por computadores. O mais simples é o algorítmico, em que o conhecimento é representado por um programa de computador. No entanto, essa não é a melhor maneira de representar conhecimento, pois não é flexível. O conhecimento em nossa mente muitas vezes não é algorítmico.
* À direita, há representações como o texto em linguagem natural. É a mais poderosa, mas não pode ser usada para raciocínio automático.

> ✅ Pense por um minuto em como você representa o conhecimento em sua mente e o transforma em anotações. Existe algum formato específico que funcione bem para ajudar você a reter informações?

## Classificação das Representações do Conhecimento em Computadores

Podemos classificar os diferentes métodos de representação do conhecimento em computadores nas seguintes categorias:

* **Representações em rede** baseiam-se no fato de que temos uma rede de conceitos inter-relacionados em nossa mente. Podemos tentar reproduzir as mesmas redes como um grafo em um computador: uma chamada **rede semântica**.

1. **Trincas Objeto-Atributo-Valor** ou **pares atributo-valor**. Como um grafo pode ser representado em um computador como uma lista de nós e arestas, podemos representar uma rede semântica por uma lista de trincas contendo objetos, atributos e valores. Por exemplo, montamos as seguintes trincas sobre linguagens de programação:

Objeto | Atributo | Valor
-------|-----------|------
Python | é | Linguagem de Tipagem Dinâmica
Python | inventado por | Guido van Rossum
Python | sintaxe de bloco | indentação
Linguagem de Tipagem Dinâmica | associa | tipos a valores em tempo de execução

> ✅ Pense em como as trincas podem ser usadas para representar outros tipos de conhecimento.

2. **Representações hierárquicas** enfatizam o fato de que muitas vezes criamos uma hierarquia de objetos em nossa mente. Por exemplo, sabemos que o canário é uma ave e que todas as aves têm asas. Também temos alguma ideia da cor que um canário costuma ter e de sua velocidade de voo.

   - **Representação por frames** baseia-se em representar cada objeto ou classe de objetos como um **frame** que contém **slots**. Os slots podem ter valores padrão, restrições de valor ou procedimentos armazenados que podem ser chamados para obter o valor de um slot. Todos os frames formam uma hierarquia semelhante a uma hierarquia de objetos em linguagens de programação orientadas a objetos.
   - **Cenários** são um tipo especial de frame que representa situações complexas que podem se desenrolar ao longo do tempo.

**Python**

Slot | Valor | Valor padrão | Intervalo |
-----|-------|---------------|----------|
Nome | Python | | |
É-Um | Linguagem de Tipagem Dinâmica | | |
Formato das Variáveis | | CamelCase | |
Tamanho do Programa | | | 5 a 5000 linhas |
Sintaxe de Bloco | Indentação | | |

3. **Representações procedurais** baseiam-se em representar o conhecimento por uma lista de ações que podem ser executadas quando ocorre uma determinada condição.
   - Regras de produção são declarações se-então que nos permitem tirar conclusões. Por exemplo, uma regra hipotética poderia dizer **SE** um animal tem penas **ENTÃO** classifique-o como uma ave. As regras do mundo real geralmente têm exceções, por isso os especialistas precisam revisá-las antes que um sistema passe a depender delas.
   - Algoritmos podem ser considerados outra forma de representação procedural, embora quase nunca sejam usados diretamente em sistemas baseados em conhecimento.

4. **A lógica** foi proposta originalmente por Aristóteles como uma maneira de representar o conhecimento humano universal.
   - A Lógica de Predicados, como teoria matemática, é rica demais para ser computável; por isso, normalmente se usa algum subconjunto dela, como as cláusulas de Horn usadas em Prolog.
   - Lógica de Descrição é uma família de sistemas lógicos usada para representar e raciocinar sobre hierarquias de objetos e representações distribuídas do conhecimento, como a *web semântica*.

## Sistemas Especialistas

Um dos primeiros sucessos da IA simbólica foram os chamados **sistemas especialistas** — sistemas computacionais projetados para agir como especialistas em algum domínio limitado de problemas. Eles se baseavam em uma **base de conhecimento** extraída de um ou mais especialistas humanos e continham um **mecanismo de inferência** que realizava algum raciocínio com base nela.

![Arquitetura Humana](../../../../translated_images/pt-BR/arch-human.5d4d35f1bba3ab1c.webp) | ![Sistema Baseado em Conhecimento](../../../../translated_images/pt-BR/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Estrutura simplificada de um sistema neural humano | Arquitetura de um sistema baseado em conhecimento

Os sistemas especialistas são construídos à semelhança do sistema de raciocínio humano, que contém **memória de curto prazo** e **memória de longo prazo**. Da mesma forma, nos sistemas baseados em conhecimento, distinguimos os seguintes componentes:

* **Memória do problema**: contém o conhecimento sobre o problema que está sendo resolvido no momento, ou seja, a temperatura ou a pressão arterial de um paciente, se ele tem inflamação ou não etc. Esse conhecimento também é chamado de **conhecimento estático**, porque contém um retrato do que sabemos atualmente sobre o problema: o chamado *estado do problema*.
* **Base de conhecimento**: representa o conhecimento de longo prazo sobre um domínio de problemas. Ele é extraído manualmente de especialistas humanos e não muda de uma consulta para outra. Como nos permite navegar de um estado do problema a outro, também é chamado de **conhecimento dinâmico**.
* **Mecanismo de inferência**: coordena todo o processo de busca no espaço de estados do problema, fazendo perguntas ao usuário quando necessário. Também é responsável por encontrar as regras certas a serem aplicadas a cada estado.

Como exemplo, vamos considerar o seguinte sistema especialista para identificar um animal com base em suas características físicas:

![Árvore E-OU](../../../../translated_images/pt-BR/AND-OR-Tree.5592d2c70187f283.webp)

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

Este diagrama é chamado de **árvore AND-OR**, e é uma representação gráfica de um conjunto de regras de produção. Desenhar uma árvore é útil no início da extração de conhecimento do especialista. Para representar o conhecimento dentro do computador, é mais conveniente usar regras:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Você pode notar que cada condição no lado esquerdo da regra e a ação são, essencialmente, trincas objeto-atributo-valor (OAV) . **A memória de trabalho** contém o conjunto de trincas OAV que correspondem ao problema que está sendo resolvido no momento. Um **mecanismo de regras** procura regras cuja condição seja satisfeita e as aplica, adicionando outra trinca à memória de trabalho.

> ✅ Crie sua própria árvore AND-OR sobre um tema de que você goste!

### Inferência para a Frente vs. para Trás

O processo descrito acima é chamado de **inferência para a frente**. . Ele começa com alguns dados iniciais sobre o problema disponíveis na memória de trabalho e, em seguida, executa o seguinte ciclo de raciocínio:

1. Se o atributo-alvo estiver presente na memória de trabalho, pare e forneça o resultado
2. Procure todas as regras cuja condição esteja satisfeita no momento e obtenha o **conjunto de conflito** de regras.
3. Faça a **resolução de conflitos** — selecione uma regra que será executada nesta etapa. Pode haver diferentes estratégias de resolução de conflitos:
   - Selecione a primeira regra aplicável na base de conhecimento
   - Selecione uma regra aleatória
   - Selecione uma regra *mais específica* ou seja, aquela que satisfaz o maior número de condições no "lado esquerdo" (LHS)
4. Aplique a regra selecionada e insira uma nova informação no estado do problema
5. Repita a partir da etapa 1.

No entanto, em alguns casos, podemos querer começar sem nenhum conhecimento sobre o problema e fazer perguntas que nos ajudem a chegar a uma conclusão. Por exemplo, ao fazer um diagnóstico médico, geralmente não realizamos todos os exames médicos com antecedência antes de começar a diagnosticar o paciente. Preferimos realizar exames quando é necessário tomar uma decisão.

Esse processo pode ser modelado usando a **inferência para trás**. Ela é orientada pelo **objetivo** — o valor do atributo que estamos tentando encontrar:

1. Selecione todas as regras que podem fornecer o valor de um objetivo (ou seja, com o objetivo no RHS ("lado direito")) — um conjunto de conflito
1. Se não houver regras para esse atributo, ou se houver uma regra dizendo que devemos perguntar o valor ao usuário, pergunte-o. Caso contrário:
1. Use uma estratégia de resolução de conflitos para selecionar uma regra que usaremos como *hipótese* — tentaremos prová-la
1. Repita recursivamente o processo para todos os atributos no LHS da regra, tentando prová-los como objetivos
1. Se o processo falhar em qualquer momento, use outra regra na etapa 3.

> ✅ Em quais situações a inferência para a frente é mais adequada? E a inferência para trás?

### Implementação de Sistemas Especialistas

Os sistemas especialistas podem ser implementados usando diferentes ferramentas:

* Programando-os diretamente em alguma linguagem de programação de alto nível. Essa não é a melhor ideia, pois a principal vantagem de um sistema baseado em conhecimento é que o conhecimento fica separado da inferência e, potencialmente, um especialista do domínio do problema deve poder escrever regras sem entender os detalhes do processo de inferência.
* Usando um **shell de sistema especialista**, ou seja, um sistema projetado especificamente para ser preenchido com conhecimento usando alguma linguagem de representação do conhecimento.

## ✍️ Exercício: Inferência sobre Animais

Veja [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) para um exemplo de implementação de um sistema especialista com inferência para a frente e para trás.

> **Observação**: Este exemplo é bastante simples e apenas dá uma ideia de como é um sistema especialista. Quando você começar a criar um sistema desse tipo, só perceberá um comportamento *inteligente* quando alcançar certo número de regras, por volta de 200 ou mais. Em determinado momento, as regras se tornam complexas demais para serem mantidas todas em mente, e você pode começar a se perguntar por que o sistema toma certas decisões. No entanto, uma característica importante dos sistemas baseados em conhecimento é que você sempre pode *explicar* exatamente como cada decisão foi tomada.

## Ontologias e a Web Semântica

No final do século XX, houve uma iniciativa para usar a representação do conhecimento para anotar recursos da Internet, de modo que fosse possível encontrar recursos correspondentes a consultas muito específicas. Essa iniciativa foi chamada de **Web Semântica**, e se baseava em vários conceitos:

- Uma representação especial do conhecimento baseada em **[lógicas de descrição](https://en.wikipedia.org/wiki/Description_logic)** (DL). Ela é semelhante à representação de conhecimento por frames, pois constrói uma hierarquia de objetos com propriedades, mas possui semântica lógica formal e inferência. Há toda uma família de DLs que equilibra expressividade e complexidade algorítmica da inferência.
- Representação distribuída do conhecimento, em que todos os conceitos são representados por um identificador global chamado IRI, possibilitando criar hierarquias de conhecimento que se estendem pela internet.
- Uma família de padrões para descrição do conhecimento: RDF (Estrutura de Descrição de Recursos), RDFS (Esquema RDF)e OWL (Linguagem de Ontologia da Web). O RDF pode ser escrito em vários formatos de texto, como Turtle e RDF/XML, portanto, não se limita a XML.

Um conceito central na Web Semântica é o conceito de **ontologia**. Ela se refere a uma especificação explícita de um domínio do problema usando alguma representação formal do conhecimento. A ontologia mais simples pode ser apenas uma hierarquia de objetos em um domínio do problema, mas ontologias mais complexas incluem regras que podem ser usadas para fazer inferências.

O RDF armazena cada fato como uma **tripla**: sujeito, predicado, objeto. Sujeitos e predicados geralmente são identificados por IRIs, que se parecem com endereços da Web. O objeto pode ser um IRI ou um valor simples, como uma data. Por exemplo, estas triplas ilustrativas indicam uma data de criação e um criador:

<img src="../../../../translated_images/pt-BR/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ O `example.com` identificador de data de criação é ilustrativo, não é um termo padronizado. O identificador do criador é um termo do vocabulário Dublin Core.

As triplas RDF se parecem com as triplas objeto-atributo-valor apresentadas anteriormente nesta lição, mas usam nomes diferentes. O sujeito RDF desempenha o papel do objeto apresentado anteriormente, o predicado desempenha o papel do atributo e o objeto RDF desempenha o papel do valor.

Em um caso mais complexo, se quisermos definir uma lista de criadores, podemos usar algumas estruturas de dados definidas no RDF.

<img src="../../../../translated_images/pt-BR/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagramas acima por [Dmitry Soshnikov](http://soshnikov.com)

O avanço da construção da Web Semântica foi de certa forma desacelerado pelo sucesso dos mecanismos de busca e das técnicas de processamento de linguagem natural, que permitem extrair dados estruturados de textos. No entanto, em algumas áreas ainda há esforços significativos para manter ontologias e bases de conhecimento. Alguns projetos que vale a pena destacar:

* [WikiData](https://wikidata.org/) é uma coleção de bases de conhecimento legíveis por máquina associadas à Wikipédia. A maior parte dos dados é extraída da Wikipédia, de suas *caixas de informação*, — trechos de conteúdo estruturado dentro das páginas da Wikipédia. Você pode [consultar](https://query.wikidata.org/) o Wikidata em SPARQL, uma linguagem de consulta especial para a Web Semântica. Veja uma consulta de exemplo que mostra as cores de olhos mais comuns entre seres humanos:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) é outra iniciativa semelhante ao WikiData.

> ✅ Se você quiser experimentar criar suas próprias ontologias ou abrir ontologias existentes, há um excelente editor visual de ontologias chamado [Protégé](https://protege.stanford.edu/). Baixe-o ou use-o online.

<img src="../../../../translated_images/pt-BR/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Editor Web Protégé aberto com a ontologia da família Romanov. Captura de tela de Dmitry Soshnikov*

## ✍️ Exercício: uma ontologia de família


Veja o [notebook de ontologia de família](FamilyOntology.ipynb) para ver um exemplo de uso de técnicas da Web Semântica para raciocinar sobre relações familiares. Usaremos uma árvore genealógica representada no formato GEDCOM, de uso comum, e uma ontologia de relações familiares para construir um grafo com todas as relações familiares de um determinado conjunto de indivíduos.

## Microsoft Concept Graph

Na maioria dos casos, as ontologias são cuidadosamente criadas à mão. No entanto, também é possível **extrair** ontologias de dados não estruturados, por exemplo, de textos em linguagem natural.

Uma tentativa desse tipo foi realizada pela Microsoft Research e resultou no [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (o projeto de pesquisa Probase).

É uma grande coleção de entidades agrupadas por meio de uma `is-a` relação de herança. Ela permite responder a perguntas como “O que é a Microsoft?” — a resposta poderia ser algo como “uma empresa, com probabilidade de 0,87, e uma marca, com probabilidade de 0,75”.

O projeto original também disponibilizou para download um arquivo de texto com pares de entidades. O exercício abaixo usa o ConceptNet, em vez da API original do Microsoft Concept Graph.

## ✍️ Exercício: um grafo de conceitos

Experimente o [notebook do Concept Graph](MSConceptGraph.ipynb) para explorar como as relações do ConceptNet podem ajudar a agrupar artigos de notícias em várias categorias.

## Conclusão

Hoje em dia, a IA costuma ser considerada sinônimo de *aprendizado de máquina* ou de *redes neurais*. No entanto, os seres humanos também demonstram raciocínio explícito, algo que atualmente não é tratado pelas redes neurais. Em projetos do mundo real, o raciocínio explícito ainda é usado para realizar tarefas que exigem explicações ou a capacidade de modificar o comportamento do sistema de maneira controlada.

## 🚀 Desafio

No notebook de Ontologia de Família associado a esta lição, você pode experimentar outras relações familiares. Tente descobrir novas conexões entre as pessoas da árvore genealógica.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Revisão e estudo autônomo

Pesquise na internet para descobrir áreas em que as pessoas tentaram quantificar e codificar o conhecimento. Dê uma olhada na Taxonomia de Bloom e volte no tempo para aprender como as pessoas tentaram compreender o mundo. Explore o trabalho de Linnaeus para criar uma taxonomia de organismos e observe como Dmitri Mendeleev criou uma forma de descrever e agrupar os elementos químicos. Que outros exemplos interessantes você consegue encontrar?

**Tarefa**: [Crie uma ontologia](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->