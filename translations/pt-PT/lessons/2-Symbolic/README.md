# Representação do Conhecimento e Sistemas Periciais

![Resumo dos conteúdos de IA simbólica](../../../../translated_images/pt-PT/ai-symbolic.715a30cb610411a6.webp)

> Esquema visual de [Tomomi Imura](https://twitter.com/girlie_mac)

A busca pela inteligência artificial assenta na procura de conhecimento, para compreender o mundo de forma semelhante aos seres humanos. Mas como podemos fazê-lo?

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Nos primórdios da IA, a abordagem descendente para criar sistemas inteligentes (abordada na aula anterior) era popular. A ideia consistia em extrair o conhecimento das pessoas para uma forma legível por máquina e, em seguida, utilizá-lo para resolver problemas automaticamente. Esta abordagem baseava-se em duas ideias importantes:

* Representação do conhecimento
* Raciocínio

## Representação do conhecimento

Um dos conceitos importantes da IA simbólica é o **conhecimento**. É importante distinguir o conhecimento da *informação* ou dos *dados*. Por exemplo, podemos dizer que os livros contêm conhecimento, porque podemos estudá-los e tornar-nos especialistas. No entanto, aquilo que os livros contêm chama-se, na realidade, *dados*, e, ao ler livros e integrar esses dados no nosso modelo do mundo, convertemos esses dados em conhecimento.

> ✅ **O conhecimento** é algo que está contido na nossa mente e representa a nossa compreensão do mundo. É obtido através de um processo ativo de **aprendizagem** , que integra as informações que recebemos no nosso modelo ativo do mundo.

Na maioria das vezes, não definimos o conhecimento de forma rigorosa, mas relacionamo-lo com outros conceitos afins através da [Pirâmide DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Esta inclui os seguintes conceitos:

* **Dados** são algo representado em suportes físicos, como texto escrito ou palavras faladas. Os dados existem independentemente dos seres humanos e podem ser transmitidos entre pessoas.
* **Informação** é a forma como interpretamos os dados na nossa mente. Por exemplo, quando ouvimos a palavra *computador*, temos alguma noção do que é.
* **Conhecimento** é a informação integrada no nosso modelo do mundo. Por exemplo, depois de aprendermos o que é um computador, começamos a ter algumas ideias sobre como funciona, quanto custa e para que pode ser utilizado. Esta rede de conceitos inter-relacionados constitui o nosso conhecimento.
* **Sabedoria** é ainda outro nível da nossa compreensão do mundo e representa o *metaconhecimento*, por exemplo, alguma noção de como e quando o conhecimento deve ser utilizado.

<img src="../../../../translated_images/pt-PT/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Imagem [da Wikipédia](https://commons.wikimedia.org/w/index.php?curid=37705247), por Longlivetheux — trabalho próprio, CC BY-SA 4.0*

Assim, o problema da **representação do conhecimento** consiste em encontrar uma forma eficaz de representar o conhecimento num computador sob a forma de dados, para que possa ser utilizado automaticamente. Podemos encará-lo como um espetro:

![Espetro da representação do conhecimento](../../../../translated_images/pt-PT/knowledge-spectrum.b60df631852c0217.webp)

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

* À esquerda, encontram-se tipos muito simples de representação do conhecimento que podem ser utilizados eficazmente por computadores. O mais simples é o algorítmico, em que o conhecimento é representado por um programa de computador. No entanto, esta não é a melhor forma de representar o conhecimento, pois não é flexível. O conhecimento na nossa mente é muitas vezes não algorítmico.
* À direita, encontram-se representações como o texto em linguagem natural. É a mais poderosa, mas não pode ser utilizada para raciocínio automático.

> ✅ Pense durante um minuto em como representa o conhecimento na sua mente e o transforma em apontamentos. Há algum formato específico que funcione bem para ajudar a reter a informação?

## Classificação das representações do conhecimento em computadores

Podemos classificar os diferentes métodos de representação do conhecimento em computadores nas seguintes categorias:

* **Representações em rede** baseiam-se no facto de termos uma rede de conceitos inter-relacionados na nossa mente. Podemos tentar reproduzir essas mesmas redes como um grafo num computador — a chamada **rede semântica**.

1. **Triplos Objeto-Atributo-Valor** ou **pares atributo-valor**. Como um grafo pode ser representado num computador como uma lista de nós e arestas, podemos representar uma rede semântica através de uma lista de triplos, que contêm objetos, atributos e valores. Por exemplo, construímos os seguintes triplos sobre linguagens de programação:

Objeto | Atributo | Valor
-------|-----------|------
Python | é | Dynamically-Typed-Language
Python | inventado-por | Guido van Rossum
Python | sintaxe-de-blocos | indentação
Dynamically-Typed-Language | associa | tipos a valores em tempo de execução

> ✅ Pense em como os triplos podem ser utilizados para representar outros tipos de conhecimento.

2. **Representações hierárquicas** realçam o facto de criarmos muitas vezes uma hierarquia de objetos na nossa mente. Por exemplo, sabemos que o canário é uma ave e que todas as aves têm asas. Também temos uma ideia da cor habitual de um canário e da sua velocidade de voo.

   - **A representação por frames** baseia-se em representar cada objeto ou classe de objetos como um **frame** que contém **slots**. Os slots podem ter valores predefinidos, restrições de valores ou procedimentos armazenados que podem ser chamados para obter o valor de um slot. Todos os frames formam uma hierarquia semelhante à hierarquia de objetos das linguagens de programação orientadas para objetos.
   - **Cenários** são um tipo especial de frames que representam situações complexas que podem desenrolar-se ao longo do tempo.

**Python**

Slot | Valor | Valor predefinido | Intervalo |
-----|-------|---------------|----------|
Nome | Python | | |
É-Um | Dynamically-Typed-Language | | |
Capitalização das variáveis | | CamelCase | |
Comprimento do programa | | | 5–5000 linhas |
Sintaxe de blocos | Indentação | | |

3. **Representações procedimentais** baseiam-se em representar o conhecimento através de uma lista de ações que podem ser executadas quando ocorre uma determinada condição.
   - As regras de produção são instruções se-então que nos permitem tirar conclusões. Por exemplo, uma regra simples poderia dizer: **SE** um animal tem penas **ENTÃO** classificá-lo como uma ave. As regras do mundo real costumam ter exceções, pelo que os especialistas têm de as rever antes de um sistema se basear nelas.
   - Os algoritmos podem ser considerados outra forma de representação procedimental, embora quase nunca sejam utilizados diretamente em sistemas baseados no conhecimento.

4. **A lógica** foi originalmente proposta por Aristóteles como forma de representar o conhecimento humano universal.
   - A lógica de predicados, enquanto teoria matemática, é demasiado rica para ser computável; por isso, utiliza-se normalmente um subconjunto seu, como as cláusulas de Horn usadas em Prolog.
   - A lógica de descrição é uma família de sistemas lógicos utilizada para representar e raciocinar sobre hierarquias de objetos e representações distribuídas do conhecimento, como a *Web Semântica*.

## Sistemas periciais

Um dos primeiros êxitos da IA simbólica foram os chamados **sistemas periciais** — sistemas informáticos concebidos para atuar como especialistas num domínio de problemas limitado. Baseavam-se numa **base de conhecimento** extraída de um ou mais especialistas humanos e continham um **motor de inferência** que efetuava algum raciocínio com base nela.

![Arquitetura humana](../../../../translated_images/pt-PT/arch-human.5d4d35f1bba3ab1c.webp) | ![Sistema baseado no conhecimento](../../../../translated_images/pt-PT/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Estrutura simplificada do sistema neuronal humano | Arquitetura de um sistema baseado no conhecimento

Os sistemas periciais são construídos à semelhança do sistema de raciocínio humano, que contém **memória de curto prazo** e **memória de longo prazo**. De forma semelhante, nos sistemas baseados no conhecimento distinguimos os seguintes componentes:

* **Memória do problema**: contém o conhecimento sobre o problema que está a ser resolvido, como a temperatura ou a tensão arterial de um doente, se tem ou não uma inflamação, etc. Este conhecimento também se chama **conhecimento estático**, porque contém um instantâneo do que sabemos atualmente sobre o problema — o chamado *estado do problema*.
* **Base de conhecimento**: representa o conhecimento de longo prazo sobre um domínio de problemas. É extraída manualmente de especialistas humanos e não muda de consulta para consulta. Como nos permite passar de um estado do problema para outro, também se chama **conhecimento dinâmico**.
* **Motor de inferência**: coordena todo o processo de pesquisa no espaço de estados do problema, fazendo perguntas ao utilizador quando necessário. Também é responsável por encontrar as regras adequadas a aplicar a cada estado.

Como exemplo, consideremos o seguinte sistema pericial para determinar um animal com base nas suas características físicas:

![Árvore AND-OR](../../../../translated_images/pt-PT/AND-OR-Tree.5592d2c70187f283.webp)

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

Este diagrama chama-se **árvore AND-OR**, e é uma representação gráfica de um conjunto de regras de produção. Desenhar uma árvore é útil na fase inicial da extração de conhecimento do especialista. Para representar o conhecimento no computador, é mais conveniente utilizar regras:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Pode notar-se que cada condição do lado esquerdo da regra e a ação são, essencialmente, triplos objeto-atributo-valor (OAV) . **A memória de trabalho** contém o conjunto de triplos OAV que correspondem ao problema que está a ser resolvido. Um **motor de regras** procura regras cuja condição esteja satisfeita e aplica-as, acrescentando outro triplo à memória de trabalho.

> ✅ Crie a sua própria árvore AND-OR sobre um tema de que goste!

### Inferência para a frente e para trás

O processo descrito acima chama-se **inferência para a frente**. Começa com alguns dados iniciais sobre o problema disponíveis na memória de trabalho e, em seguida, executa o seguinte ciclo de raciocínio:

1. Se o atributo pretendido estiver presente na memória de trabalho, parar e apresentar o resultado
2. Procurar todas as regras cuja condição esteja satisfeita no momento — obter o **conjunto de conflito** de regras.
3. Efetuar a **resolução de conflitos** — selecionar uma regra a executar nesta etapa. Existem várias estratégias de resolução de conflitos:
   - Selecionar a primeira regra aplicável na base de conhecimento
   - Selecionar uma regra aleatória
   - Selecionar uma regra *mais específica* ou seja, a que satisfaz o maior número de condições do «lado esquerdo» (LHS)
4. Aplicar a regra selecionada e inserir um novo elemento de conhecimento no estado do problema
5. Repetir a partir da etapa 1.

No entanto, nalguns casos, podemos querer começar sem conhecimento sobre o problema e fazer perguntas que nos ajudem a chegar a uma conclusão. Por exemplo, ao fazer um diagnóstico médico, normalmente não realizamos todas as análises médicas antes de começar a diagnosticar o doente. Preferimos realizar análises quando é necessário tomar uma decisão.

Este processo pode ser modelado através da **inferência para trás**. É orientado pelo **objetivo** — o valor do atributo que procuramos encontrar:

1. Selecionar todas as regras que podem fornecer o valor de um objetivo (isto é, com o objetivo no RHS («lado direito»)) — um conjunto de conflito
1. Se não houver regras para este atributo, ou se houver uma regra que indique que devemos perguntar o valor ao utilizador, pedi-lo; caso contrário:
1. Utilizar a estratégia de resolução de conflitos para selecionar uma regra que utilizaremos como *hipótese* — tentaremos prová-la
1. Repetir recursivamente o processo para todos os atributos no LHS da regra, tentando prová-los como objetivos
1. Se o processo falhar em qualquer momento, utilizar outra regra na etapa 3.

> ✅ Em que situações é mais adequada a inferência para a frente? E a inferência para trás?

### Implementação de sistemas periciais

Os sistemas periciais podem ser implementados utilizando diferentes ferramentas:

* Programando-os diretamente numa linguagem de programação de alto nível. Esta não é a melhor ideia, porque a principal vantagem de um sistema baseado no conhecimento é separar o conhecimento da inferência e, potencialmente, permitir que um especialista no domínio do problema escreva regras sem compreender os pormenores do processo de inferência
* Utilizando uma **shell de sistemas periciais**, ou seja, um sistema especificamente concebido para ser preenchido com conhecimento através de uma linguagem de representação do conhecimento.

## ✍️ Exercício: inferência sobre animais

Consulte [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) para ver um exemplo de implementação de um sistema pericial com inferência para a frente e para trás.

> **Nota**: Este exemplo é bastante simples e serve apenas para dar uma ideia do aspeto de um sistema pericial. Quando começar a criar um sistema deste tipo, só notará um comportamento *inteligente* quando atingir um determinado número de regras, cerca de 200 ou mais. A certa altura, as regras tornam-se demasiado complexas para as manter todas em mente, e poderá começar a perguntar-se porque é que o sistema toma determinadas decisões. No entanto, uma característica importante dos sistemas baseados no conhecimento é que pode sempre *explicar* exatamente como foi tomada qualquer decisão.

## Ontologias e a Web Semântica

No final do século XX, houve uma iniciativa para utilizar a representação do conhecimento para anotar recursos da Internet, de modo a ser possível encontrar recursos que correspondessem a consultas muito específicas. Esta iniciativa chamava-se **Web Semântica**, e assentava em vários conceitos:

- Uma representação especial do conhecimento baseada em **[lógicas de descrição](https://en.wikipedia.org/wiki/Description_logic)** (DL). É semelhante à representação do conhecimento por frames, pois constrói uma hierarquia de objetos com propriedades, mas tem semântica lógica formal e inferência. Existe toda uma família de DL que procura equilibrar a expressividade e a complexidade algorítmica da inferência.
- Representação distribuída do conhecimento, em que todos os conceitos são representados por um identificador global chamado IRI, o que permite criar hierarquias de conhecimento que abrangem toda a Internet.
- Uma família de normas para a descrição do conhecimento: RDF (Resource Description Framework), RDFS (RDF Schema), e OWL (Web Ontology Language). O RDF pode ser escrito em vários formatos de texto, como Turtle e RDF/XML, pelo que não se limita a XML.

Um conceito fundamental da Web Semântica é o conceito de **Ontologia**. Refere-se a uma especificação explícita de um domínio de problema que utiliza uma representação formal do conhecimento. A ontologia mais simples pode ser apenas uma hierarquia de objetos num domínio de problema, mas as ontologias mais complexas incluirão regras que podem ser utilizadas para fazer inferências.

O RDF armazena cada facto como um **triplo**: sujeito, predicado, objeto. Os sujeitos e os predicados são normalmente identificados por IRIs, que se parecem com endereços Web. O objeto pode ser um IRI ou um valor simples, como uma data. Por exemplo, estes triplos ilustrativos indicam uma data de criação e um criador:

<img src="../../../../translated_images/pt-PT/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ O `example.com` identificador da data de criação é ilustrativo, não é um termo normalizado. O identificador do criador é um termo do vocabulário Dublin Core.

Os triplos RDF são semelhantes aos triplos objeto-atributo-valor apresentados anteriormente nesta lição, mas com nomes diferentes. O sujeito RDF desempenha o papel do objeto anterior, o predicado desempenha o papel do atributo e o objeto RDF desempenha o papel do valor.

Num caso mais complexo, se quisermos definir uma lista de criadores, podemos utilizar algumas estruturas de dados definidas no RDF.

<img src="../../../../translated_images/pt-PT/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagramas acima da autoria de [Dmitry Soshnikov](http://soshnikov.com)

O progresso da construção da Web Semântica foi, de alguma forma, abrandado pelo sucesso dos motores de busca e das técnicas de processamento de linguagem natural, que permitem extrair dados estruturados de texto. No entanto, em algumas áreas, continuam a existir esforços significativos para manter ontologias e bases de conhecimento. Alguns projetos que vale a pena destacar:

* [WikiData](https://wikidata.org/) é uma coleção de bases de conhecimento legíveis por máquina associadas à Wikipédia. A maior parte dos dados é extraída da Wikipédia, a partir das suas *InfoBoxes*, peças de conteúdo estruturado nas páginas da Wikipédia. Pode [consultar](https://query.wikidata.org/) o Wikidata em SPARQL, uma linguagem de consulta especial para a Web Semântica. Eis um exemplo de consulta que apresenta as cores dos olhos mais comuns entre os seres humanos:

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

* [DBpedia](https://www.dbpedia.org/) é outro projeto semelhante ao WikiData.

> ✅ Se quiser experimentar criar as suas próprias ontologias ou abrir ontologias existentes, existe um excelente editor visual de ontologias chamado [Protégé](https://protege.stanford.edu/). Descarregue-o ou utilize-o online.

<img src="../../../../translated_images/pt-PT/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Exercício: Uma ontologia familiar*

## ✍️ Exercício: Uma ontologia familiar


Consulte o [bloco de notas sobre a ontologia familiar](FamilyOntology.ipynb) para ver um exemplo da utilização de técnicas da Web Semântica para raciocinar sobre relações familiares. Vamos utilizar uma árvore genealógica representada no formato GEDCOM comum e uma ontologia de relações familiares para construir um grafo de todas as relações familiares de um determinado conjunto de indivíduos.

## Microsoft Concept Graph

Na maioria dos casos, as ontologias são cuidadosamente criadas à mão. No entanto, também é possível **extrair** ontologias a partir de dados não estruturados, por exemplo, de textos em linguagem natural.

Uma dessas tentativas foi realizada pela Microsoft Research e deu origem ao [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (o projeto de investigação Probase).

É uma grande coleção de entidades agrupadas através de uma relação de `is-a` herança. Permite responder a perguntas como «O que é a Microsoft?», com uma resposta do género «uma empresa, com uma probabilidade de 0,87, e uma marca, com uma probabilidade de 0,75».

O projeto original também disponibilizou um ficheiro de texto transferível com pares de entidades. O exercício abaixo utiliza o ConceptNet, em vez da API original do Microsoft Concept Graph.

## ✍️ Exercício: Um grafo de conceitos

Experimente o [bloco de notas do Concept Graph](MSConceptGraph.ipynb) para explorar como as relações do ConceptNet podem ajudar a agrupar artigos noticiosos em várias categorias.

## Conclusão

Atualmente, a IA é frequentemente considerada sinónimo de *Machine Learning* ou de *Neural Networks*. No entanto, os seres humanos também são capazes de raciocínio explícito, algo que atualmente não é tratado pelas redes neuronais. Em projetos do mundo real, o raciocínio explícito continua a ser utilizado para realizar tarefas que exigem explicações ou a capacidade de alterar o comportamento do sistema de forma controlada.

## 🚀 Desafio

No bloco de notas Family Ontology associado a esta lição, pode experimentar outras relações familiares. Tente descobrir novas ligações entre pessoas na árvore genealógica.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Revisão e estudo autónomo

Pesquise na Internet para descobrir áreas em que os seres humanos tentaram quantificar e codificar o conhecimento. Consulte a Taxonomia de Bloom e recue na história para descobrir como os seres humanos tentaram compreender o mundo. Explore o trabalho de Linnaeus para criar uma taxonomia dos organismos e observe como Dmitri Mendeleev criou uma forma de descrever e agrupar os elementos químicos. Que outros exemplos interessantes consegue encontrar?

**Trabalho**: [Crie uma ontologia](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->