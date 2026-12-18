# 知识表示与专家系统

![符号 AI 内容概要](../../../../translated_images/zh-CN/ai-symbolic.715a30cb610411a6.webp)

> 手绘笔记作者： [Tomomi Imura](https://twitter.com/girlie_mac)

人工智能的探索建立在对知识的追寻之上，旨在像人类一样理解世界。但要如何做到这一点呢？

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/3)

在 AI 发展的早期，自上而下创建智能系统的方法 (在上一课中讨论过) 曾经很流行。其想法是将人们掌握的知识提取出来，转换为某种机器可读的形式，然后用它自动解决问题。这种方法基于两个重要理念：

* 知识表示
* 推理

## 知识表示

符号 AI 中的一个重要概念是 <strong>知识</strong>. 区分知识与 <em>信息</em> 或 <em>数据</em>. 非常重要。例如，可以说书籍包含知识，因为人们可以研读书籍并成为专家。然而，书籍实际包含的内容称为 <em>数据</em>, 通过阅读书籍并将这些数据整合到我们的世界模型中，我们便能把数据转化为知识。

> ✅ <strong>知识</strong> 是存在于我们头脑中的内容，代表我们对世界的理解。它通过主动的 <strong>学习</strong> 过程获得；这个过程会将我们接收到的信息片段整合到我们主动构建的世界模型中。

我们通常不会严格定义知识，而是借助其他相关概念来说明它，例如 [DIKW 金字塔](https://en.wikipedia.org/wiki/DIKW_pyramid)。它包含以下概念：

* <strong>数据</strong> 是以物理媒介呈现的内容，例如书面文字或口头语言。数据独立于人类而存在，并且可以在人与人之间传递。
* <strong>信息</strong> 是我们在头脑中对数据的解读。例如，当我们听到 *computer*, 这个词时，我们会对它是什么有所了解。
* <strong>知识</strong> 是融入我们世界模型的信息。例如，一旦我们了解了计算机是什么，就会开始了解它的工作原理、价格以及用途。这种相互关联的概念网络构成了我们的知识。
<em> <strong>智慧</strong> 是我们对世界理解的更高层次，代表着 </em>元知识*, 例如，对知识应该在何时以及如何使用的某种认识。

<img src="../../../../translated_images/zh-CN/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*图片 [来自维基百科](https://commons.wikimedia.org/w/index.php?curid=37705247)，作者 Longlivetheux，原创作品，CC BY-SA 4.0*

因此， <strong>知识表示</strong> 问题在于，如何在计算机中以数据的形式有效地表示知识，使其能够自动用于解决问题。这可以看作一个连续谱：

![知识表示连续谱](../../../../translated_images/zh-CN/knowledge-spectrum.b60df631852c0217.webp)

> 图片作者： [Dmitry Soshnikov](http://soshnikov.com)

* 左侧是非常简单、计算机能够有效使用的知识表示形式。最简单的是算法式表示，即用计算机程序表示知识。然而，这并不是表示知识的最佳方式，因为它缺乏灵活性。我们头脑中的知识往往不是算法式的。
* 右侧是自然文本等表示形式。它的表达能力最强，但无法用于自动推理。

> ✅ 花一分钟想想你是如何在头脑中表示知识并将其转化为笔记的。有没有某种特别适合你的格式，能帮助你记住内容？

## 计算机知识表示方法的分类

我们可以将不同的计算机知识表示方法分为以下几类：

* <strong>网络表示</strong> 基于这样一个事实：我们的头脑中存在着相互关联的概念网络。我们可以尝试在计算机中用图来复现同样的网络，这种图也称为 <strong>语义网络</strong>.

1. **对象-属性-值三元组** 或 **属性-值对**. 由于图可以在计算机中表示为节点和边的列表，因此我们可以用三元组列表来表示语义网络，其中包含对象、属性和值。例如，我们可以为编程语言构建以下三元组：

对象 | 属性 | 值
-------|-----------|------
Python | 是 | 动态类型语言
Python | 发明者 | Guido van Rossum
Python | 代码块语法 | 缩进
动态类型语言 | 将……关联起来 | 运行时的类型和值

> ✅ 想一想，如何用三元组表示其他类型的知识。

2. <strong>层次表示</strong> 强调我们常常会在头脑中构建对象的层次结构。例如，我们知道金丝雀是一种鸟，而所有鸟都有翅膀。我们也大致了解金丝雀通常是什么颜色，以及它们的飞行速度。

   - <strong>框架表示</strong> 通过将每个对象或对象类表示为一个 <strong>框架</strong> 来表示；框架中包含 <strong>槽位</strong>. 槽位可以有可能的默认值、值限制，或可调用以获取槽位值的存储过程。所有框架共同构成一个层次结构，类似于面向对象编程语言中的对象层次结构。
   - <strong>情景</strong> 是一种特殊类型的框架，用于表示可能随时间展开的复杂情境。

**Python**

槽位 | 值 | 默认值 | 范围 |
-----|-------|---------------|----------|
名称 | Python | | |
是一种 | 动态类型语言 | | |
变量命名方式 | | 驼峰命名法 | |
程序长度 | | | 5-5000 行 |
代码块语法 | 缩进 | | |

3. <strong>过程表示</strong> 通过表示一系列操作来表示知识，这些操作会在特定条件出现时执行。
   - 产生式规则是允许我们得出结论的 if-then 语句。例如，一条玩具规则可以这样说： <strong>如果</strong> 一种动物有羽毛 <strong>那么</strong> 就将它归类为鸟类。现实世界中的规则通常有例外，因此在系统依赖这些规则之前，专家需要对其进行审核。
   - 算法也可以被视为另一种过程表示形式，不过它们几乎不会直接用于基于知识的系统。

4. <strong>逻辑</strong> 最初由亚里士多德提出，用于表示人类普遍知识。
   - 作为数学理论的谓词逻辑过于丰富，无法计算，因此通常只使用它的某个子集，例如 Prolog 中使用的 Horn 子句。
   - 描述逻辑是一类逻辑系统，用于表示并推理对象层次结构以及分布式知识表示，例如 <em>语义网</em>.

## 专家系统

符号 AI 早期的成功应用之一是所谓的 <strong>专家系统</strong> ——旨在特定有限问题领域内发挥专家作用的计算机系统。它们基于 <strong>知识库</strong> 知识库从一位或多位人类专家处提取，并包含一个 <strong>推理引擎</strong> 用于在知识库之上进行推理。

![人类结构](../../../../translated_images/zh-CN/arch-human.5d4d35f1bba3ab1c.webp) | ![基于知识的系统](../../../../translated_images/zh-CN/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
人类神经系统的简化结构 | 基于知识的系统的架构

专家系统的构建方式类似于人类的推理系统，其中包含 <strong>短期记忆</strong> 和 <strong>长期记忆</strong>. 类似地，在基于知识的系统中，我们区分以下组件：

<em> <strong>问题记忆</strong>: 包含当前正在解决的问题相关知识，即患者的体温或血压、是否有炎症等。这类知识也称为 <strong>静态知识</strong>, 因为它记录了我们当前对问题的了解情况，即所谓的 </em>问题状态*.
* <strong>知识库</strong>: 表示关于某个问题领域的长期知识。它由人工从人类专家处提取，不会因一次次咨询而改变。由于它允许我们从一个问题状态转移到另一个问题状态，因此也称为 <strong>动态知识</strong>.
* <strong>推理引擎</strong>: 负责协调在问题状态空间中搜索的整个过程，并在必要时向用户提问。它还负责为每个状态找到应当应用的正确规则。

例如，下面我们来看一个根据动物的身体特征判断其种类的专家系统：

![与或树](../../../../translated_images/zh-CN/AND-OR-Tree.5592d2c70187f283.webp)

> 图片作者： [Dmitry Soshnikov](http://soshnikov.com)

这张图称为 <strong>与或树</strong>, 它是产生式规则集合的图形表示。在从专家处提取知识的初期，绘制树形图很有用。要在计算机中表示知识，使用规则会更加方便：

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

可以看到，每条规则左侧的条件和操作本质上都是对象-属性-值 (OAV) 三元组。 <strong>工作内存</strong> 包含与当前待解决问题相对应的一组三元组 OAV。 <strong>规则引擎</strong> 会查找条件已满足的规则并应用它们，同时向工作内存中添加另一个三元组。

> ✅ 选择一个你喜欢的主题，自己画一棵与或树!

### 正向推理与反向推理

上述过程称为 <strong>正向推理</strong>. 它从工作内存中已有的一些问题初始数据开始，然后执行以下推理循环：

1. 如果工作内存中已有目标属性，则停止并给出结果
2. 查找所有当前条件已满足的规则，得到 <strong>冲突集</strong> 。
3. 执行 <strong>冲突消解</strong> ——选择一条将在此步骤中执行的规则。冲突消解策略可以有多种：
   - 选择知识库中第一条适用的规则
   - 随机选择一条规则
   - 选择一条 <em>更具体的</em> 规则，即满足“左侧”中最多条件的规则 (LHS)
4. 应用所选规则，并将新的知识片段插入问题状态
5. 从第 1 步开始重复。

不过，在某些情况下，我们可能希望从对问题一无所知的状态开始，提出一些有助于得出结论的问题。例如，在进行医疗诊断时，我们通常不会在开始诊断患者之前就完成所有医学检查。相反，我们更希望在需要作出决定时再进行检查。

这个过程可以通过 <strong>反向推理</strong>. 来建模。它由 <strong>目标</strong> 驱动——也就是我们要查找的属性值：

1. 选择所有能够给出目标值的规则 (即目标位于 RHS 中的规则 (“右侧”)) ——构成一个冲突集
1. 如果该属性没有对应的规则，或者某条规则指出应向用户询问该值，就向用户询问；否则：
1. 使用冲突消解策略选择一条规则，并将其作为 <em>假设</em> ——我们将尝试证明它
1. 对规则 LHS 中的所有属性重复这一过程，尝试将它们作为目标加以证明
1. 如果过程中任何一步失败，则在第 3 步使用另一条规则。

> ✅ 在哪些情况下正向推理更合适？反向推理呢？

### 实现专家系统

专家系统可以使用不同工具来实现：

* 直接用某种高级编程语言编写。这并不是最佳做法，因为基于知识的系统的主要优势在于知识与推理相分离，而且问题领域的专家原则上应该能够编写规则，而无需理解推理过程的细节
* 使用 <strong>专家系统外壳</strong>, 即专门设计的系统，能够使用某种知识表示语言来填充知识。

## ✍️ 练习：动物推理

请参阅 [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) 查看实现正向和反向推理专家系统的示例。

> <strong>注意</strong>: 这个示例相当简单，只是展示了专家系统的大致样子。开始创建这样的系统后，你会发现，只有当规则数量达到一定规模（约 200 条以上）时，系统才会表现出一些 <em>智能</em> 行为。规则有时会变得过于复杂，以至于难以全部记住；这时你可能会开始疑惑系统为何作出某些决定。不过，基于知识的系统的一个重要特点是，你始终可以 <em>解释</em> 每个决定究竟是如何作出的。

## 本体与语义网

20 世纪末曾有一项倡议，旨在使用知识表示来标注互联网资源，以便人们能够找到符合非常具体查询条件的资源。这项倡议称为 <strong>语义网</strong>, 它依赖于几个概念：

- 一种基于 **[描述逻辑](https://en.wikipedia.org/wiki/Description_logic)** (DL)的特殊知识表示。它类似于框架知识表示，因为它通过属性构建对象层次结构，但它具有形式逻辑语义和推理能力。DL 有一整个体系，能够在表达能力与推理的算法复杂度之间进行权衡。
- 分布式知识表示，其中所有概念都由一个称为 IRI 的全局标识符表示，因此可以创建覆盖整个互联网的知识层次结构。
- 一组用于知识描述的标准：RDF (资源描述框架)，RDFS (RDF 架构)，以及 OWL (Web 本体语言)。RDF 可以用多种文本格式编写，例如 Turtle 和 RDF/XML，因此它并不局限于 XML。

语义网的一个核心概念是 <strong>本体</strong>. 它指的是使用某种形式化知识表示，对问题领域进行明确说明。最简单的本体可以只是问题领域中对象的层级结构，而更复杂的本体还会包含可用于推理的规则。

RDF 将每个事实存储为一个 <strong>三元组</strong>: 主体、谓词和客体。主体和谓词通常由 IRI 标识，其形式类似网址。客体可以是 IRI，也可以是普通值，例如日期。以下示例三元组给出了创建日期和创建者：

<img src="../../../../translated_images/zh-CN/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ 该 `example.com` 创建日期标识符仅作示例，并非标准化术语。创建者标识符是取自 Dublin Core 词汇表的术语。

RDF 三元组与本课前面介绍的对象-属性-值三元组类似，只是名称不同。RDF 主体对应前面的对象，谓词对应属性，而 RDF 客体对应值。

在更复杂的情况下，如果我们想定义一个创建者列表，可以使用 RDF 中定义的一些数据结构。

<img src="../../../../translated_images/zh-CN/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> 上方图示由 [德米特里·索什尼科夫](http://soshnikov.com)

搜索引擎和自然语言处理技术的成功在一定程度上减缓了语义网的发展进程，因为这些技术可以从文本中提取结构化数据。不过，在一些领域，维护本体和知识库的工作仍在持续进行。以下是几个值得关注的项目：

<em> [WikiData](https://wikidata.org/) 是与维基百科相关联的机器可读知识库集合。其中大部分数据是从维基百科中提取的 </em>信息框*, 维基百科页面中的结构化内容片段。你可以 [查询](https://query.wikidata.org/) 使用 SPARQL（一种面向语义网的特殊查询语言）查询 wikidata。以下是一个示例查询，用于展示人类中最常见的眼睛颜色：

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

* [DBpedia](https://www.dbpedia.org/) 是另一个类似于 WikiData 的项目。

> ✅ 如果你想尝试构建自己的本体，或打开现有本体，可以使用一款很棒的可视化本体编辑器，它叫作 [Protégé](https://protege.stanford.edu/)。下载它，或在线使用。

<img src="../../../../translated_images/zh-CN/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé 编辑器中打开的罗曼诺夫家族本体。截图由德米特里·索什尼科夫提供*

## ✍️ 练习：家族本体


请参阅 [家族本体笔记本](FamilyOntology.ipynb) ，了解如何使用语义网技术推理家族关系。我们将采用通用 GEDCOM 格式表示的家谱，以及家族关系本体，为给定的一组人员构建一张包含所有家族关系的图。

## 微软概念图谱

在大多数情况下，本体都是经过精心手动创建的。不过，也可以从非结构化数据中 <strong>挖掘</strong> 本体，例如从自然语言文本中挖掘。

微软研究院曾进行过这样一次尝试，并由此产生了 [微软概念图谱](https://www.microsoft.com/en-us/research/project/probase/) (即 Probase 研究项目).

这是一个大型实体集合，这些实体通过 `is-a` 继承关系进行分组。它可以回答诸如“Microsoft 是什么？”之类的问题，答案可能是“一个概率为 0.87 的公司，以及一个概率为 0.75 的品牌”。

原始项目还发布了可下载的实体对文本文件。下面的练习使用的是 ConceptNet，而不是原始的 Microsoft Concept Graph API。

## ✍️ 练习：概念图谱

试试 [概念图谱笔记本](MSConceptGraph.ipynb) ，探索 ConceptNet 关系如何帮助将新闻文章归入若干类别。

## 结语

如今，人工智能常被视为 <em>机器学习</em> 或 <em>神经网络</em>. 的同义词。然而，人类也具备显式推理能力，而这是目前神经网络尚未处理的能力。在实际项目中，显式推理仍用于执行需要提供解释，或需要以受控方式修改系统行为的任务。

## 🚀 挑战

与本课配套的“家族本体”笔记本提供了尝试其他家族关系的机会。试着在家谱中发现人物之间的新联系。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## 复习与自主学习

上网做一些研究，了解人们尝试量化和编码知识的领域。看看布鲁姆分类法，再回顾历史，了解人类如何尝试理解世界。探索林奈创建生物分类体系的工作，并看看德米特里·门捷列夫如何提出描述和归类化学元素的方法。你还能找到哪些有趣的例子？

<strong>作业</strong>: [构建本体](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->