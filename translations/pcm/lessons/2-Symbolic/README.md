# How Dem Represent Knowledge and Expert Systems

![Summary of Symbolic AI content](../../../../translated_images/pcm/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote wey [Tomomi Imura](https://twitter.com/girlie_mac)

Di search for artificial intelligence dey based on search for knowledge, make we fit understand di world like humans dey do. But how you fit do am?

## [Quiz before di lesson](https://ff-quizzes.netlify.app/en/ai/quiz/3)

For di early days of AI, di top-down approach to creating intelligent systems (wey we discuss for di lesson before) popular. Di idea na to extract knowledge from people put am for some form wey machine fit read, then use am to solve problems by itself. Dis approach dey based on two big ideas:

* How Dem Represent Knowledge
* Reasoning

## How Dem Represent Knowledge

One important concept for Symbolic AI na **knowledge**. E important to distinguish knowledge from *information* or *data*. For example, person fit talk say books get knowledge, because person fit study books and become expert. But wetin books really get na wetin dem dey call *data*, and when we read books and join dis data with our model of di world, we dey change di data to knowledge.

> ✅ **Knowledge** na wetin dey inside our head and e show how we understand di world. We dey get am through active **learning** process, wey dey join pieces of information wey we receive with our active model of di world.

Most times, we no dey define knowledge strictly, but we dey connect am with other related ideas using [DIKW Pyramid](https://en.wikipedia.org/wiki/DIKW_pyramid). E get dis concepts:

* **Data** na something wey dem represent for physical media, like written text or spoken words. Data dey exist whether human beings dey or no dey, and people fit pass am to each other.
* **Information** na how we dey interpret data for our head. For example, when we hear di word *computer*, we get some understanding of wetin e be.
* **Knowledge** na information wey don join our model of di world. For example, once we learn wetin computer be, we go begin get some ideas about how e dey work, how much e dey cost, and wetin dem fit use am do. Dis network of ideas wey connect together na our knowledge.
* **Wisdom** na one more level of how we understand di world, and e dey represent *meta-knowledge*, for example, some idea about how and when we suppose use di knowledge.

<img src="../../../../translated_images/pcm/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Image [from Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), By Longlivetheux - Own work, CC BY-SA 4.0*

So, di problem of **how dem represent knowledge** na to find some effective way to represent knowledge inside computer as data, so computer fit use am by itself. We fit see am as spectrum:

![Spectrum of how dem represent knowledge](../../../../translated_images/pcm/knowledge-spectrum.b60df631852c0217.webp)

> Image by [Dmitry Soshnikov](http://soshnikov.com)

* For di left side, different simple ways to represent knowledge dey wey computers fit use well. Di simplest one na algorithmic, where dem represent knowledge with computer program. But dis no be di best way to represent knowledge, because e no dey flexible. Knowledge inside our head plenty times no dey follow algorithm.
* For di right side, representations like natural text dey. E powerful pass, but dem no fit use am for automatic reasoning.

> ✅ Think small about how you dey represent knowledge for your head and change am to notes. E get one particular format wey dey help you remember well?

## How Dem Classify Ways to Represent Computer Knowledge

We fit classify different ways to represent computer knowledge into dis categories:

* **Network representations** dey based on di fact say network of ideas wey connect together dey inside our head. We fit try reproduce di same networks as graph inside computer - wetin dem dey call **semantic network**.

1. **Object-Attribute-Value triplets** or **attribute-value pairs**. Since dem fit represent graph inside computer as list of nodes and edges, we fit represent semantic network with list of triplets wey get objects, attributes, and values. For example, we fit create dis triplets about programming languages:

Object | Attribute | Value
-------|-----------|------
Python | is | Dynamically-Typed-Language
Python | invented-by | Guido van Rossum
Python | block-syntax | indentation
Dynamically-Typed-Language | associates | types with values at runtime

> ✅ Think about how we fit use triplets to represent other kinds of knowledge.

2. **Hierarchical representations** dey show say many times we dey create hierarchy of objects inside our head. For example, we know say canary na bird, and all birds get wings. We also get some idea about di colour wey canary dey usually get, and how fast dem dey fly.

   - **Frame representation** dey based on representing each object or class of objects as **frame** wey get **slots**. Slots fit get default values, value restrictions, or stored procedures wey person fit call to get di value of a slot. All frames form hierarchy wey be like object hierarchy for object-oriented programming languages.
   - **Scenarios** na special kind of frames wey dey represent complex situations wey fit happen over time.

**Python**

Slot | Value | Default value | Interval |
-----|-------|---------------|----------|
Name | Python | | |
Is-A | Dynamically-Typed-Language | | |
Variable Case | | CamelCase | |
Program Length | | | 5-5000 lines |
Block Syntax | Indent | | |

3. **Procedural representations** dey based on representing knowledge with list of actions wey fit run when particular condition happen.
   - Production rules na if-then statements wey dey help us draw conclusions. For example, one simple rule fit talk say **IF** animal get feathers **THEN** classify am as bird. Rules for real life usually get exceptions, so experts need to check dem before system begin rely on dem.
   - We fit see algorithms as another kind of procedural representation, even though dem almost never dey use dem directly for knowledge-based systems.

4. **Logic** Aristotle first propose am as way to represent all human knowledge.
   - Predicate Logic as mathematical theory too rich for computer to calculate, so dem normally dey use one part of am, like Horn clauses wey dem dey use for Prolog.
   - Description Logic na group of logical systems wey dem dey use to represent and reason about hierarchies of objects and distributed knowledge representations like *semantic web*.

## Expert Systems

One of di early successes of symbolic AI na wetin dem call **expert systems** - computer systems wey dem design to act as expert for one limited problem area. Dem dey based on **knowledge base** wey dem extract from one or more human experts, and dem get **inference engine** wey dey reason on top of am.

![Human Architecture](../../../../translated_images/pcm/arch-human.5d4d35f1bba3ab1c.webp) | ![Knowledge-Based System](../../../../translated_images/pcm/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Simple structure of human neural system | Architecture of knowledge-based system

Dem build expert systems like human reasoning system, wey get **short-term memory** and **long-term memory**. In di same way, for knowledge-based systems we dey separate dis parts:

* **Problem memory**: get knowledge about di problem wey dem dey solve at di moment, like di temperature or blood pressure of patient, whether e get inflammation or not, etc. Dem dey also call dis knowledge **static knowledge**, because e get snapshot of wetin we know about di problem now - wetin dem dey call *problem state*.
* **Knowledge base**: dey represent long-term knowledge about problem area. Dem dey manually extract am from human experts, and e no dey change from one consultation to another. Because e dey allow us move from one problem state go another, dem dey also call am **dynamic knowledge**.
* **Inference engine**: dey manage di whole process of searching through di problem state space, and e dey ask di user questions when e need to. E also dey responsible for finding di correct rules to apply to each state.

As example, make we look at dis expert system wey dey identify animal based on im physical features:

![AND-OR Tree](../../../../translated_images/pcm/AND-OR-Tree.5592d2c70187f283.webp)

> Image by [Dmitry Soshnikov](http://soshnikov.com)

Dem dey call dis diagram **AND-OR tree**, and e na graphical way to represent set of production rules. Drawing tree dey useful when you just begin to extract knowledge from expert. To represent di knowledge inside computer, e better to use rules:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

You fit notice say each condition for di left-hand-side of di rule and di action na basically object-attribute-value (OAV) triplets. **Working memory** get di set of OAV triplets wey match di problem wey dem dey solve now. One **rules engine** dey search for rules wey condition don meet, then e apply dem and add another triplet to di working memory.

> ✅ Draw your own AND-OR tree about any topic wey you like!

### Forward vs. Backward Inference

Dem dey call di process wey we describe above **forward inference**. E dey start with some beginning data about di problem wey dey available for working memory, then e dey run dis reasoning loop:

1. If di target attribute dey inside working memory - stop and give di result
2. Find all di rules wey condition don meet now - get di **conflict set** of rules.
3. Do **conflict resolution** - choose one rule wey go run for dis step. Different ways dey to resolve conflict:
   - Choose di first rule for di knowledge base wey fit apply
   - Choose any rule by chance
   - Choose one *wey specific pass* rule, in other words, di one wey meet most conditions for di "left-hand-side" (LHS)
4. Apply di rule wey dem choose and put new piece of knowledge inside di problem state
5. Start again from step 1.

But sometimes, we fit want to start without any knowledge about di problem, and ask questions wey go help us reach conclusion. For example, when doctor dey diagnose person, dem usually no dey do all medical tests before dem start di diagnosis. Instead, dem want to do tests when dem need to make decision.

We fit model dis process using **backward inference**. Na di **goal** wey dey guide am - di attribute value wey we dey try find:

1. Choose all di rules wey fit give us di value of one goal (in other words, wey get di goal for di RHS ("right-hand-side")) - na conflict set
1. If no rule dey for dis attribute, or one rule talk say make we ask di user for di value - ask am. If not:
1. Use conflict resolution strategy to choose one rule wey we go use as *hypothesis* - na wetin we go try prove
1. Repeat di process again and again for all attributes for di LHS of di rule, as we dey try prove dem as goals
1. If di process fail at any point - use another rule for step 3.

> ✅ For which kind situations forward inference dey better? Wetin about backward inference?

### How to Implement Expert Systems

Dem fit implement expert systems with different tools:

* Program dem directly with some high-level programming language. Dis no be di best idea, because di main advantage of knowledge-based system na say knowledge dey separate from inference, and expert for di problem area fit potentially write rules without understanding di details of di inference process
* Use **expert systems shell**, in other words, system wey dem design specifically to fill with knowledge using one knowledge representation language.

## ✍️ Exercise: Animal Inference

See [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) for example of how to implement forward and backward inference expert system.

> **Note**: Dis example simple well-well, and e just dey show how expert system dey look. Once you start to create dis kind system, you go only notice some *intelligent* behaviour from am when you get certain number of rules, around 200 or more. After some time, rules go become too complex to remember all of dem, and you fit begin wonder why system dey make particular decisions. But di important thing about knowledge-based systems be say you fit always *explain* exactly how dem make any of di decisions.

## Ontologies and di Semantic Web

For di end of di 20th century, one initiative start to use knowledge representation to add information tags to Internet resources, so people fit find resources wey match very specific questions. Dem call dis idea **Semantic Web**, and e dey depend on some concepts:

- Special knowledge representation wey dey based on **[description logics](https://en.wikipedia.org/wiki/Description_logic)** (DL). E be like frame knowledge representation, because e dey build hierarchy of objects with properties, but e get formal logical meaning and inference. Plenty kinds of DL dey, and dem balance how expressive dem be with how complex inference algorithms be.
- Distributed knowledge representation, where dem dey represent all concepts with one global identifier wey dem dey call IRI, so people fit create knowledge hierarchies wey stretch across di internet.
- Famili of standards for describing knowledge: RDF (Resource Description Framework), RDFS (RDF Schema), and OWL (Web Ontology Language). You fit write RDF for different text formats, like Turtle and RDF/XML, so e no dey limited to XML.

One main idea for Semantic Web na the idea of **Ontology**. E mean say na clear explanation of one problem area, using some formal way to represent knowledge. The simplest ontology fit just be hierarchy of objects for one problem area, but more complex ontologies go include rules wey person fit use make inferences.

RDF dey store each fact as one **triple**: subject, predicate, object. Dem dey usually identify subjects and predicates with IRIs, wey look like web addresses. The object fit be IRI or ordinary value, like date. For example, these sample triples show creation date and creator:

<img src="../../../../translated_images/pcm/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ The `example.com` creation-date identifier na just example, e no be standard term. The creator identifier na term from the Dublin Core vocabulary.

RDF triples be like the object-attribute-value triplets wey we see earlier for this lesson, but dem get different names. The RDF subject do the work of the earlier object, the predicate do the work of the attribute, and the RDF object do the work of the value.

For more complex example, if we wan define list of creators, we fit use some data structures wey RDF define.

<img src="../../../../translated_images/pcm/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagrams wey dey up na work by [Dmitry Soshnikov](http://soshnikov.com)

The progress to build Semantic Web slow down small because search engines and natural language processing techniques succeed. These techniques fit extract structured data from text. But for some areas, people still dey make serious effort to maintain ontologies and knowledge bases. Here be some projects wey worth mention:

* [WikiData](https://wikidata.org/) na collection of machine-readable knowledge bases wey connect to Wikipedia. Dem get most of the data from Wikipedia *InfoBoxes*, wey be structured content inside Wikipedia pages. You fit [do query](https://query.wikidata.org/) wikidata with SPARQL, one special query language for Semantic Web. Here be sample query wey show the eye colours wey dey most common among humans:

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

* [DBpedia](https://www.dbpedia.org/) na another effort wey be similar to WikiData.

> ✅ If you wan try to build your own ontologies, or open ones wey don already dey, one fine visual ontology editor dey wey dem call [Protégé](https://protege.stanford.edu/). Download am, or use am online.

<img src="../../../../translated_images/pcm/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé editor wey don open the Romanov Family ontology. Screenshot na by Dmitry Soshnikov*

## ✍️ Exercise: Family Ontology


Check [family ontology notebook](FamilyOntology.ipynb) for example of how to use Semantic Web techniques to reason about family relationships. We go take family tree wey dem represent with the common GEDCOM format and ontology of family relationships, then build graph of all family relationships for one set of people.

## Microsoft Concept Graph

For most cases, people dey carefully create ontologies by hand. But e still dey possible to **mine** ontologies from data wey no get structure, like natural language texts.

Microsoft Research try one such thing, and e lead to [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (the Probase research project).

Na big collection of entities wey dem group together using `is-a` inheritance relationship. E dey help answer questions like "Wetin be Microsoft?" — the answer fit be something like "company with probability 0.87, and brand with probability 0.75".

The original project also publish text file of entity pairs wey people fit download. The exercise below use ConceptNet, no be the original Microsoft Concept Graph API.

## ✍️ Exercise: Concept Graph

Try [Concept Graph notebook](MSConceptGraph.ipynb) to explore how ConceptNet relations fit help group news articles into different categories.

## Conclusion

Nowadays, people often see AI as another name for *Machine Learning* or *Neural Networks*. But human beings dey also reason in clear and direct ways, and neural networks no dey handle this kind of reasoning yet. For real-world projects, people still dey use explicit reasoning to do tasks wey need explanation, or tasks wey require people to change how the system dey behave in a controlled way.

## 🚀 Challenge

For the Family Ontology notebook wey connect to this lesson, you fit try other family relations. Try find new connections between people for the family tree.

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Review and study by yourself

Do some research online to find areas where people don try measure and write down knowledge in an organized way. Check Bloom's Taxonomy, then look back in history to learn how people try understand their world. Explore how Linnaeus create taxonomy of organisms, and see how Dmitri Mendeleev create a way to describe and group chemical elements. Wetin other interesting examples you fit find?

**Assignment**: [Build one Ontology](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->