# Sistemas multiagentes

Uma das maneiras possíveis de alcançar inteligência é a chamada abordagem **emergente** (ou **sinérgica**) , baseada no fato de que o comportamento combinado de muitos agentes relativamente simples pode resultar em um comportamento geral mais complexo (ou inteligente) do sistema como um todo. Em teoria, isso se baseia nos princípios da [Inteligência Coletiva](https://en.wikipedia.org/wiki/Collective_intelligence), [Emergentismo](https://en.wikipedia.org/wiki/Emergentism) e [Cibernética Evolutiva](https://en.wikipedia.org/wiki/Global_brain), que afirmam que sistemas de nível mais alto obtêm algum tipo de valor agregado quando são combinados adequadamente a partir de sistemas de nível mais baixo (o chamado *princípio da transição metasistêmica*).

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/45)

A área de **Sistemas Multiagentes** surgiu na IA na década de 1990, em resposta ao crescimento da Internet e dos sistemas distribuídos. Um dos livros clássicos de IA, [Inteligência Artificial: Uma Abordagem Moderna](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), aborda a IA clássica sob a perspectiva dos sistemas multiagentes.

Um conceito central da abordagem multiagente é o de **agente** — uma entidade que vive em algum **ambiente**, que pode perceber e sobre o qual pode agir. Essa é uma definição bastante ampla, e há muitos tipos e classificações diferentes de agentes:

* De acordo com sua capacidade de raciocínio:
   - **Reativos** agentes geralmente têm um comportamento simples do tipo solicitação-resposta
   - **Deliberativos** agentes usam algum tipo de raciocínio lógico e/ou capacidade de planejamento
* De acordo com o local em que o agente executa seu código:
   - **Estáticos** agentes funcionam em um nó de rede dedicado
   - **Móveis** agentes podem mover seu código entre nós da rede
* De acordo com seu comportamento:
   - **Agentes passivos** não têm objetivos específicos. Esses agentes podem reagir a estímulos externos, mas não iniciam ações por conta própria. 
   - **Agentes ativos** têm objetivos que buscam alcançar
   - **Agentes cognitivos** envolvem planejamento e raciocínio complexos

Atualmente, os sistemas multiagentes são usados em diversas aplicações:

* Em jogos, muitos personagens não jogáveis usam algum tipo de IA e podem ser considerados agentes inteligentes
* Na produção de vídeo, a renderização de cenas 3D complexas com multidões normalmente é feita usando simulação multiagente
* Na modelagem de sistemas, a abordagem multiagente é usada para simular o comportamento de um modelo complexo. Por exemplo, ela foi usada com sucesso para prever a disseminação da COVID-19 no mundo todo. Uma abordagem semelhante pode ser usada para modelar o trânsito em uma cidade e observar como ele reage a mudanças nas regras de trânsito.
* Em sistemas complexos de automação, cada dispositivo pode atuar como um agente independente, o que torna o sistema como um todo menos monolítico e mais robusto.

Não vamos nos aprofundar muito nos sistemas multiagentes, mas vamos considerar um exemplo de **Modelagem Multiagente**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) é um ambiente de modelagem multiagente baseado em uma versão modificada da linguagem de programação [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Essa linguagem foi desenvolvida para ensinar conceitos de programação a crianças e permite controlar um agente chamado **turtle**, , que pode se mover deixando um rastro. Isso permite criar figuras geométricas complexas, uma maneira bastante visual de entender o comportamento de um agente.

No NetLogo, podemos criar muitas turtles usando o `create-turtles` comando. Em seguida, podemos instruir todas as turtles a realizar algumas ações (no exemplo abaixo, cada turtle avança 10 passos):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

É claro que não há muito interesse quando todas as turtles fazem a mesma coisa, então podemos `ask` agrupar turtles, por exemplo, as que estão próximas de um determinado ponto. Também podemos criar turtles de diferentes *raças* usando o comando `breed [cats cat]` . Aqui, `cat` é o nome de uma raça, e precisamos especificar as formas singular e plural, pois comandos diferentes usam formas diferentes para maior clareza.

> ✅ Não vamos aprender a linguagem NetLogo em si — você pode consultar o excelente recurso [Dicionário Interativo de NetLogo para Iniciantes](https://ccl.northwestern.edu/netlogo/bind/) se tiver interesse em saber mais.

Você pode [baixar](https://ccl.northwestern.edu/netlogo/download.shtml) e instalar o NetLogo para experimentá-lo.

### Biblioteca de modelos

Uma ótima característica do NetLogo é que ele contém uma biblioteca de modelos funcionais que você pode experimentar. Acesse **Arquivo &rightarrow; Biblioteca de modelos**, para escolher entre diversas categorias de modelos.

<img alt="NetLogo Models Library" src="../../../../../translated_images/pt-BR/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Captura de tela da biblioteca de modelos, por Dmitry Soshnikov

Você pode abrir um dos modelos, por exemplo, **Biologia &rightarrow; Movimento em bando**.

### Princípios básicos

Depois de abrir o modelo, você verá a tela principal do NetLogo. Aqui está um exemplo de modelo que descreve a população de lobos e ovelhas, considerando recursos limitados (grama).

![Tela principal do NetLogo](../../../../../translated_images/pt-BR/NetLogo-Main.32653711ec1a01b3.webp)

> Captura de tela por Dmitry Soshnikov

Nesta tela, você pode ver:

* A seção **Interface** , que contém:
  - O campo principal, onde vivem todos os agentes
  - Diferentes controles: botões, controles deslizantes etc.
  - Gráficos que você pode usar para exibir parâmetros da simulação
* A aba **Código** , que contém o editor onde você pode digitar um programa em NetLogo

Na maioria dos casos, a interface terá um botão **Setup** , que inicializa o estado da simulação, e um botão **Go** , que inicia a execução. Eles são controlados por manipuladores correspondentes no código, como estes:

```netlogo
to go
...
end
```

O mundo do NetLogo é composto pelos seguintes objetos:

* **Agentes** (turtles) que podem se mover pelo campo e fazer algo. Você comanda os agentes usando a `ask turtles [...]` sintaxe, e o código entre colchetes é executado por todos os agentes no modo *turtle*.
* **Patches** são áreas quadradas do campo onde vivem os agentes. Você pode se referir a todos os agentes no mesmo patch ou alterar as cores dos patches e algumas outras propriedades. Também pode usar `ask patches` para fazer algo.
* **Observer** é um agente único que controla o mundo. Todos os manipuladores de botões são executados no modo *observer*.

> **Observação:** No NetLogo, `ask` envia os comandos a cada agente de um grupo (como todas as turtles) um de cada vez, em ordem aleatória, e não todos ao mesmo tempo. A ordem pode afetar os resultados (consulte o [guia de programação do NetLogo](https://docs.netlogo.org/programming.html#ask)). Ainda assim, escrever um pouco de código para agentes individuais é suficiente para criar um comportamento complexo na simulação como um todo.

### Movimento em bando

Como exemplo de comportamento multiagente, vamos considerar o **[movimento em bando](https://en.wikipedia.org/wiki/Flocking_(behavior))**. . Trata-se de um padrão complexo, muito parecido com o voo de bandos de pássaros. Ao observá-los voar, você pode pensar que seguem algum tipo de algoritmo coletivo ou que possuem alguma forma de *inteligência coletiva*. . No entanto, esse comportamento complexo surge quando cada agente individual (neste caso, um *pássaro*) observa apenas alguns outros agentes que estão a uma curta distância e segue três regras simples:

* **Alinhamento** — direciona-se para a orientação média dos agentes vizinhos
* **Coesão** — tenta se direcionar para a posição média dos vizinhos (*atração de longo alcance*)
* **Separação** — quando se aproxima demais de outros pássaros, tenta se afastar (*repulsão de curto alcance*)

Você pode executar o exemplo de movimento em bando e observar o comportamento. Também pode ajustar parâmetros, como o *grau de separação*, ou o *alcance da visão*, , que define a distância que cada pássaro consegue enxergar. Observe que, se você reduzir o alcance da visão a 0, todos os pássaros ficam cegos e o movimento em bando para. Se reduzir a separação a 0, todos os pássaros se reúnem em uma linha reta.

> ✅ Acesse a aba **Código** e veja onde as três regras do movimento em bando — (alinhamento, coesão e separação —) são implementadas no código. Observe que nos referimos apenas aos agentes que estão no campo de visão.

### Outros modelos para conhecer

Há mais alguns modelos interessantes que você pode experimentar:

* **Arte &rightarrow; Fogos de artifício** mostra como um fogo de artifício pode ser considerado um comportamento coletivo de fluxos individuais de faíscas
* **Ciências Sociais &rightarrow; Trânsito básico** e **Ciências Sociais &rightarrow; Trânsito em grade** apresentam um modelo do trânsito urbano em uma grade unidimensional e bidimensional, com ou sem semáforos. Cada carro na simulação segue estas regras:
   - Se o espaço à frente estiver livre, acelera (até uma velocidade máxima determinada)
   - Se detectar um obstáculo à frente, freia (e você pode ajustar a distância que o motorista consegue enxergar)
* **Ciências Sociais &rightarrow; Festa** mostra como as pessoas se agrupam durante uma festa. Você pode encontrar a combinação de parâmetros que leva ao aumento mais rápido da felicidade do grupo.

Como você pode ver nesses exemplos, as simulações multiagentes podem ser bastante úteis para entender o comportamento de um sistema complexo formado por indivíduos que seguem uma lógica igual ou semelhante. Elas também podem ser usadas para controlar agentes virtuais, como [NPCs](https://en.wikipedia.org/wiki/NPC) em jogos de computador ou agentes em mundos animados em 3D.

## Agentes deliberativos

Os agentes descritos acima são muito simples e reagem a mudanças no ambiente usando algum tipo de algoritmo. Por isso, são **agentes reativos**. . No entanto, às vezes os agentes conseguem raciocinar e planejar suas ações; nesse caso, são chamados de agentes **deliberativos**.

Um exemplo hipotético é um agente pessoal encarregado de planejar uma viagem. Ele poderia entrar em contato com outros agentes que tem permissão para usar, como agentes de companhias aéreas e hotéis, para encontrar voos disponíveis e preços de hospedagem e tentar negociar um bom preço. Antes de reservar ou pagar qualquer coisa, deveria mostrar o plano ao proprietário e aguardar uma aprovação explícita. Seu acesso e suas ações deveriam se limitar ao que a tarefa exige.

Para isso, os agentes precisam **se comunicar**. . Para uma comunicação bem-sucedida, eles precisam de:

* Algumas **linguagens padrão para trocar conhecimento**, como [Formato de Intercâmbio de Conhecimento](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) e [Linguagem de Consulta e Manipulação de Conhecimento](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Essas linguagens são projetadas com base na [teoria dos atos de fala](https://en.wikipedia.org/wiki/Speech_act).
* Essas linguagens também devem incluir alguns **protocolos de negociação**, baseados em diferentes **tipos de leilão**.
* Uma **ontologia comum** a ser usada, para que todos se refiram aos mesmos conceitos conhecendo sua semântica
* Uma maneira de **descobrir** o que diferentes agentes podem fazer, também com base em algum tipo de ontologia

Agentes deliberativos são muito mais complexos do que os reativos, pois não apenas reagem a mudanças no ambiente: também devem ser capazes de *iniciar* ações. Uma das arquiteturas propostas para agentes deliberativos é a chamada arquitetura Crença-Desejo-Intenção (BDI) :

* **Crenças** formam um conjunto de conhecimentos sobre o ambiente do agente. Podem ser estruturadas como uma base de conhecimento ou um conjunto de regras que o agente pode aplicar a uma situação específica do ambiente.
* **Desejos** definem o que um agente quer fazer, ou seja, seus objetivos. Por exemplo, o objetivo do agente assistente pessoal mencionado acima é planejar uma viagem aprovada por seu proprietário, e o objetivo de um agente de hotel é maximizar o lucro.
* **Intenções** são ações específicas que um agente planeja realizar para alcançar seus objetivos. As ações normalmente alteram o ambiente e provocam comunicação com outros agentes.

Há algumas plataformas disponíveis para criar sistemas multiagentes, como [JADE](https://jade.tilab.com/). [Este artigo](https://arxiv.org/pdf/2007.08961) apresenta uma análise das plataformas multiagentes, além de um breve histórico dos sistemas multiagentes e de seus diferentes cenários de uso.

## Conclusão

Os sistemas multiagentes podem assumir formas muito diferentes e ser usados em muitas aplicações distintas. 
Todos tendem a se concentrar no comportamento mais simples de cada agente individual e a alcançar um comportamento mais complexo do sistema como um todo graças ao **efeito sinérgico**.

## 🚀 Desafio

Leve esta lição para o mundo real e tente conceber um sistema multiagente capaz de resolver um problema. O que, por exemplo, um sistema multiagente precisaria fazer para otimizar o trajeto de um ônibus escolar? Como poderia funcionar em uma padaria?

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Revisão e estudo individual

Pesquise o uso desse tipo de sistema na indústria. Escolha um setor, como o de manufatura ou o de videogames, e descubra como os sistemas multiagentes podem ser usados para resolver problemas específicos.

## [Atividade de NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->