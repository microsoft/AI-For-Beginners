# Sistemas multiagente

Uma das formas possíveis de alcançar inteligência é a chamada **emergente** (ou **sinergética**) abordagem, que se baseia no facto de o comportamento combinado de muitos agentes relativamente simples poder resultar num comportamento global mais complexo (ou inteligente) do sistema como um todo. Em teoria, isto baseia-se nos princípios da [Inteligência Coletiva](https://en.wikipedia.org/wiki/Collective_intelligence), [Emergentismo](https://en.wikipedia.org/wiki/Emergentism) e [Cibernética Evolutiva](https://en.wikipedia.org/wiki/Global_brain), que afirmam que os sistemas de nível superior adquirem algum tipo de valor acrescentado quando são devidamente combinados a partir de sistemas de nível inferior (chamado *princípio da transição de metasistemas*).

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/45)

A área dos **Sistemas multiagente** surgiu na IA na década de 1990, em resposta ao crescimento da Internet e dos sistemas distribuídos. Um dos manuais clássicos de IA, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), apresenta uma perspetiva da IA clássica do ponto de vista dos sistemas multiagente.

Um conceito central na abordagem multiagente é o de **Agente** — uma entidade que vive num **ambiente**, que consegue percecionar e sobre o qual pode agir. Esta é uma definição muito abrangente, podendo existir muitos tipos e classificações diferentes de agentes:

* De acordo com a sua capacidade de raciocínio:
   - **Reativos** os agentes têm, geralmente, um comportamento simples do tipo pedido-resposta
   - **Deliberativos** os agentes utilizam algum tipo de raciocínio lógico e/ou capacidades de planeamento
* De acordo com o local onde o agente executa o seu código:
   - **Estáticos** os agentes funcionam num nó de rede dedicado
   - **Móveis** os agentes podem mover o seu código entre nós de rede
* De acordo com o seu comportamento:
   - **Agentes passivos** não têm objetivos específicos. Estes agentes podem reagir a estímulos externos, mas não iniciam ações por si próprios. 
   - **Agentes ativos** têm objetivos que procuram alcançar
   - **Agentes cognitivos** envolvem planeamento e raciocínio complexos

Atualmente, os sistemas multiagente são utilizados em várias aplicações:

* Nos jogos, muitas personagens não jogáveis utilizam algum tipo de IA e podem ser consideradas agentes inteligentes
* Na produção de vídeo, a renderização de cenas 3D complexas que incluem multidões é normalmente feita com simulações multiagente
* Na modelação de sistemas, a abordagem multiagente é utilizada para simular o comportamento de um modelo complexo. Por exemplo, a abordagem multiagente foi utilizada com sucesso para prever a propagação da COVID-19 a nível mundial. Uma abordagem semelhante pode ser utilizada para modelar o trânsito numa cidade e ver como reage a alterações nas regras de trânsito.
* Em sistemas de automatização complexos, cada dispositivo pode funcionar como um agente independente, o que torna o sistema como um todo menos monolítico e mais robusto.

Não vamos aprofundar muito os sistemas multiagente, mas vamos considerar um exemplo de **Modelação multiagente**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) é um ambiente de modelação multiagente baseado numa versão modificada da linguagem de programação [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Esta linguagem foi desenvolvida para ensinar conceitos de programação a crianças e permite controlar um agente chamado **tartaruga**, que se pode mover, deixando um rasto. Isto permite criar figuras geométricas complexas, sendo uma forma muito visual de compreender o comportamento de um agente.

No NetLogo, podemos criar muitas tartarugas utilizando o comando `create-turtles` . Depois, podemos ordenar a todas as tartarugas que realizem algumas ações (no exemplo abaixo, cada tartaruga avança 10 passos):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Claro que não é interessante quando todas as tartarugas fazem o mesmo, por isso podemos agrupar `ask` grupos de tartarugas, por exemplo, as que se encontram perto de um determinado ponto. Também podemos criar tartarugas de diferentes *raças* utilizando o comando `breed [cats cat]` . Aqui `cat` é o nome de uma raça, e temos de especificar tanto a palavra no singular como no plural, porque comandos diferentes utilizam formas diferentes para maior clareza.

> ✅ Não vamos aprender a própria linguagem NetLogo — pode consultar o excelente recurso [Beginner's Interactive NetLogo Dictionary](https://ccl.northwestern.edu/netlogo/bind/) se tiver interesse em saber mais.

Pode [transferir](https://ccl.northwestern.edu/netlogo/download.shtml) e instalar o NetLogo para o experimentar.

### Biblioteca de modelos

Uma das grandes vantagens do NetLogo é incluir uma biblioteca de modelos funcionais que pode experimentar. Aceda a **File &rightarrow; Models Library**, para escolher entre várias categorias de modelos.

<img alt="NetLogo Models Library" src="../../../../../translated_images/pt-PT/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Captura de ecrã da biblioteca de modelos, por Dmitry Soshnikov

Pode abrir um dos modelos, por exemplo **Biology &rightarrow; Flocking**.

### Princípios principais

Depois de abrir o modelo, é apresentado o ecrã principal do NetLogo. Aqui está um modelo de exemplo que descreve a população de lobos e ovelhas, tendo em conta recursos limitados: (relva).

![Ecrã principal do NetLogo](../../../../../translated_images/pt-PT/NetLogo-Main.32653711ec1a01b3.webp)

> Captura de ecrã por Dmitry Soshnikov

Neste ecrã, pode ver:

* A secção **Interface** que inclui:
  - O campo principal, onde vivem todos os agentes
  - Vários controlos: botões, controlos deslizantes, etc.
  - Gráficos que pode utilizar para apresentar os parâmetros da simulação
* O separador **Code** que contém o editor, onde pode escrever programas em NetLogo

Na maioria dos casos, a interface terá um botão **Setup** , que inicializa o estado da simulação, e um botão **Go** , que inicia a execução. Estes são controlados pelos manipuladores correspondentes no código, que têm o seguinte aspeto:

```netlogo
to go
...
end
```

O mundo do NetLogo é constituído pelos seguintes objetos:

* **Agentes** (tartarugas) que se podem deslocar pelo campo e fazer algo. Os agentes são controlados através da sintaxe `ask turtles [...]` , e o código entre parênteses é executado por todos os agentes no *modo tartaruga*.
* **Parcelas** são áreas quadradas do campo onde vivem os agentes. Pode referir-se a todos os agentes na mesma parcela, ou alterar as cores das parcelas e algumas das suas outras propriedades. Também pode utilizar `ask patches` para fazer algo.
* **Observador** é um agente único que controla o mundo. Todos os manipuladores de botões são executados no *modo de observador*.

> **Nota:** No NetLogo, `ask` envia os comandos a cada agente de um grupo (como, por exemplo, todas as tartarugas) uma de cada vez, por uma ordem aleatória, e não todas em simultâneo. A ordem pode afetar os resultados (consulte o [NetLogo programming guide](https://docs.netlogo.org/programming.html#ask)). Ainda assim, escrever algum código para agentes individuais é suficiente para criar um comportamento complexo na simulação como um todo.

### Flocking

Como exemplo de comportamento multiagente, consideremos **[Flocking](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Flocking é um padrão complexo muito semelhante à forma como voam os bandos de aves. Ao observá-las a voar, pode pensar que seguem algum tipo de algoritmo coletivo ou que possuem uma forma de *inteligência coletiva*. No entanto, este comportamento complexo surge quando cada agente individual (neste caso, uma *ave*) observa apenas alguns outros agentes a uma curta distância e segue três regras simples:

* **Alinhamento** — orienta-se na direção média dos agentes vizinhos
* **Coesão** — tenta orientar-se para a posição média dos vizinhos (*atração de longo alcance*)
* **Separação** — quando se aproxima demasiado de outras aves, tenta afastar-se (*repulsão de curto alcance*)

Pode executar o exemplo de comportamento de bando e observar o comportamento. Também pode ajustar parâmetros, como o *grau de separação*, ou o *campo de visão*, , que define a distância a que cada ave consegue ver. Repare que, se reduzir o campo de visão para 0, todas as aves ficam cegas e o comportamento de bando para. Se reduzir a separação para 0, todas as aves se juntam numa linha reta.

> ✅ Mude para o separador **Code** e veja onde estão implementadas no código as três regras do comportamento de bando: (alinhamento, coesão e separação) . Repare que nos referimos apenas aos agentes que estão no campo de visão.

### Outros modelos para explorar

Existem mais alguns modelos interessantes que pode experimentar:

* **Art &rightarrow; Fireworks** mostra como um fogo de artifício pode ser considerado um comportamento coletivo de partículas individuais de fogo
* **Social Science &rightarrow; Traffic Basic** e **Social Science &rightarrow; Traffic Grid** mostram um modelo do trânsito numa cidade numa grelha 1D e 2D, com ou sem semáforos. Cada automóvel na simulação segue as seguintes regras:
   - Se o espaço à sua frente estiver livre, acelera (até atingir uma determinada velocidade máxima)
   - Se detetar um obstáculo à frente, trava (e pode ajustar a distância a que o condutor consegue ver)
* **Social Science &rightarrow; Party** mostra como as pessoas se agrupam durante uma festa. Pode encontrar a combinação de parâmetros que leva ao aumento mais rápido da felicidade do grupo.

Como pode ver nestes exemplos, as simulações multiagente podem ser uma forma bastante útil de compreender o comportamento de um sistema complexo constituído por indivíduos que seguem uma lógica igual ou semelhante. Também podem ser utilizadas para controlar agentes virtuais, como [NPCs](https://en.wikipedia.org/wiki/NPC) em jogos de computador ou agentes em mundos animados em 3D.

## Agentes deliberativos

Os agentes descritos acima são muito simples e reagem às alterações do ambiente através de algum tipo de algoritmo. Como tal, são **agentes reativos**. No entanto, por vezes, os agentes conseguem raciocinar e planear as suas ações; nesse caso, são chamados **deliberativos**.

Um exemplo hipotético seria um agente pessoal a quem é pedido que planeie uma viagem. Poderia contactar outros agentes que esteja autorizado a utilizar, como agentes de companhias aéreas e de hotéis, para encontrar voos disponíveis e preços de hotéis e tentar negociar um bom preço. Antes de reservar ou pagar qualquer coisa, deveria mostrar o plano ao seu proprietário e aguardar a sua aprovação explícita. O acesso e as ações do agente devem limitar-se ao que a tarefa exige.

Para o fazer, os agentes têm de **comunicar**. Para comunicarem com êxito, precisam de:

* Algumas **linguagens normalizadas para trocar conhecimentos**, como [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) e [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Estas linguagens foram concebidas com base na [teoria dos atos de fala](https://en.wikipedia.org/wiki/Speech_act).
* Estas linguagens também devem incluir alguns **protocolos de negociação**, baseados em diferentes **tipos de leilão**.
* Uma **ontologia comum** a utilizar, para que se refiram aos mesmos conceitos e conheçam a sua semântica
* Uma forma de **descobrir** o que os diferentes agentes podem fazer, também com base em algum tipo de ontologia

Os agentes deliberativos são muito mais complexos do que os reativos, porque não se limitam a reagir às alterações do ambiente; também têm de ser capazes de *iniciar* ações. Uma das arquiteturas propostas para agentes deliberativos é a chamada arquitetura Crenças-Desejos-Intenções (BDI) do agente:

* **Crenças** constituem um conjunto de conhecimentos sobre o ambiente do agente. Podem ser estruturadas como uma base de conhecimentos ou um conjunto de regras que o agente pode aplicar a uma situação específica no ambiente.
* **Desejos** definem aquilo que um agente pretende fazer, ou seja, os seus objetivos. Por exemplo, o objetivo do agente assistente pessoal acima é planear uma viagem que o seu proprietário aprove, enquanto o objetivo de um agente de hotel é maximizar o lucro.
* **Intenções** são ações específicas que um agente planeia realizar para alcançar os seus objetivos. Normalmente, as ações alteram o ambiente e dão origem a comunicações com outros agentes.

Existem algumas plataformas disponíveis para criar sistemas multiagente, como [JADE](https://jade.tilab.com/). [Este artigo](https://arxiv.org/pdf/2007.08961) apresenta uma análise das plataformas multiagente, juntamente com uma breve história dos sistemas multiagente e dos seus diferentes cenários de utilização.

## Conclusão

Os sistemas multiagente podem assumir formas muito diferentes e ser utilizados em muitas aplicações distintas. 
Todos tendem a centrar-se no comportamento mais simples de cada agente individual e a alcançar um comportamento mais complexo do sistema global graças ao **efeito sinergético**.

## 🚀 Desafio

Leve esta lição para o mundo real e tente conceptualizar um sistema multiagente capaz de resolver um problema. Por exemplo, o que teria de fazer um sistema multiagente para otimizar o percurso de um autocarro escolar? Como poderia funcionar numa padaria?

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Revisão e estudo autónomo

Analise a utilização deste tipo de sistema na indústria. Escolha uma área, como a indústria transformadora ou a indústria dos videojogos, e descubra como os sistemas multiagente podem ser utilizados para resolver problemas específicos.

## [Trabalho de NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->