# Aprendizagem por reforço profundo

Aprendizagem por reforço (RL) é considerada um dos paradigmas fundamentais da aprendizagem automática, a par da aprendizagem supervisionada e da aprendizagem não supervisionada. Enquanto na aprendizagem supervisionada nos baseamos num conjunto de dados com resultados conhecidos, a RL baseia-se em **aprender fazendo**. Por exemplo, quando vemos um jogo de computador pela primeira vez, começamos a jogar, mesmo sem conhecer as regras, e em breve conseguimos melhorar as nossas capacidades simplesmente jogando e ajustando o nosso comportamento.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Para realizar RL, precisamos de:

* Um **ambiente** ou **simulador** que define as regras do jogo. Devemos conseguir realizar experiências no simulador e observar os resultados.
* Uma **função de recompensa**, que indica o sucesso da nossa experiência. No caso de aprender a jogar um jogo de computador, a recompensa seria a pontuação final.

Um agente utiliza as recompensas para ajustar o seu comportamento ao longo de muitos episódios, embora os episódios individuais não tenham necessariamente de melhorar. Alguns ambientes fornecem feedback após cada ação, enquanto outros disponibilizam recompensas esparsas ou tardias. Uma única recompensa nem sempre revela em que medida uma ação anterior contribuiu para o resultado final.

Durante a RL, realizamos normalmente muitas experiências. Em cada experiência, temos de encontrar um equilíbrio entre seguir a estratégia ótima que aprendemos até ao momento (**exploração**) e explorar novos estados possíveis (**exploração**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) é um sucessor mantido do OpenAI Gym. Disponibiliza uma interface comum para ambientes como CartPole e Mountain Car; alguns ambientes requerem pacotes adicionais. Consulte o [guia de utilização básica](https://gymnasium.farama.org/introduction/basic_usage/) para obter instruções de configuração.

> Os notebooks de CartPole abaixo utilizam Gymnasium. Um utiliza TensorFlow e dois utilizam PyTorch. A visualização opcional requer o `classic-control` complemento (`pip install "gymnasium[classic-control]"`) e um ecrã. Os resultados do treino variam de uma execução para outra e o agente poderá precisar de mais treino antes de conseguir manter o poste equilibrado.

## Equilíbrio do CartPole

Provavelmente já viram todos dispositivos modernos de equilíbrio, como o *Segway* ou as *trotinetes giroscópicas*. Conseguem equilibrar-se automaticamente ajustando as rodas em resposta a um sinal de um acelerómetro ou giroscópio. Nesta secção, vamos aprender a resolver um problema semelhante: equilibrar um poste. É semelhante à situação em que um artista de circo tem de equilibrar um poste na mão, mas, neste caso, o equilíbrio do poste ocorre apenas numa dimensão.

Uma versão simplificada do equilíbrio é conhecida como problema de **CartPole** No mundo do CartPole, temos uma plataforma deslizante horizontal que pode mover-se para a esquerda ou para a direita, e o objetivo é equilibrar um poste vertical sobre a plataforma enquanto esta se move.

<img alt="a cartpole" src="../../../../../translated_images/pt-PT/cartpole.f52a67f27e058170.webp" width="200"/>

Para criar e utilizar este ambiente, precisamos de algumas linhas de código Python:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

É possível aceder a cada ambiente exatamente da mesma forma:
* `env.reset()` inicia um episódio. Devolve a primeira observação e um `info` dicionário com informações adicionais.
* `env.step(action)` executa uma ação e devolve cinco valores: a observação seguinte, a recompensa, `terminated`, `truncated` e `info`.
  * `terminated` é `True` quando a tarefa atinge um estado final. No CartPole, isso acontece quando o poste se inclina demasiado ou o carrinho se afasta demasiado do centro.
  * `truncated` é `True` quando um limite externo, como um número máximo de passos, interrompe o episódio.
  * Qualquer um deles termina o episódio, por isso repetimos o ciclo até `terminated or truncated`.

Porquê duas flags? Após um limite de tempo, o poste poderia continuar equilibrado, pelo que um algoritmo de aprendizagem poderá utilizar a sua própria estimativa da recompensa ainda por receber. Aprender com a própria estimativa da recompensa futura, em vez de esperar pelas recompensas reais, chama-se **aprendizagem por bootstrap**. Depois de uma queda, já não é possível obter mais recompensas, pelo que não há nada a estimar. Voltará a encontrar esta ideia nos notebooks de ator-crítico.

Este exemplo é executado sem ecrã e utiliza uma política aleatória, por isso não treina um agente. Para abrir uma janela visual, crie um ambiente separado com `render_mode="human"`; a representação gráfica requer um ecrã compatível e as dependências classic-control.

> Muitos tutoriais antigos foram escritos para versões anteriores do `gym` pacote, em que `step()` devolve quatro valores. Se vir `ValueError: too many values to unpack (expected 4)`, o código espera quatro valores; o Gymnasium devolve cinco, como mostrado acima.

No exemplo acima, executamos uma ação aleatória em cada passo, razão pela qual o episódio experimental é muito curto:

![CartPole desequilibrado](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

O objetivo de um algoritmo de RL é treinar um modelo, a chamada **política** &pi; que devolve a ação em resposta a um determinado estado. Também podemos considerar a política probabilística; por exemplo, para qualquer estado *s* e ação *a* devolverá a probabilidade &pi;(*a*|*s*) de devermos executar *a* no estado *s*.

## Algoritmo de gradientes da política

A forma mais óbvia de modelar uma política é criar uma rede neuronal que receba os estados como entrada e devolva as ações correspondentes (ou, mais precisamente, as probabilidades de todas as ações). De certa forma, seria semelhante a uma tarefa normal de classificação, com uma diferença importante: não sabemos antecipadamente que ações devemos executar em cada passo.

A ideia aqui é estimar essas probabilidades. Em cada passo, calculamos um **retorno descontado**: a recompensa nesse passo mais as recompensas futuras, ponderadas por potências sucessivas de &gamma; (por exemplo, 0,99). Assim, as recompensas mais distantes no futuro têm menos peso do ponto de vista desse passo. A atualização da política aumenta a probabilidade das ações associadas a retornos mais elevados.

> Saiba mais sobre o algoritmo de gradientes da política e veja-o em ação no [notebook de exemplo](CartPole-RL-TF.ipynb).

## Algoritmo de ator-crítico

Uma versão melhorada da abordagem de gradientes da política chama-se **ator-crítico**. A ideia principal é treinar a rede neuronal para devolver duas coisas:

* A política, que determina que ação executar. Esta componente chama-se **ator**
* A estimativa da recompensa total que podemos esperar obter neste estado: esta componente chama-se **crítico**.

Ao contrário dos papéis antagónicos numa [GAN](../../4-ComputerVision/10-GANs/README.md), o ator e o crítico colaboram: o crítico estima o retorno esperado e ajuda a treinar o ator. Podem partilhar algumas camadas da rede.

Como conhecemos tanto as recompensas cumulativas reais como os resultados devolvidos pelo crítico durante a experiência, é relativamente fácil criar uma função de perda que minimize a diferença entre eles. Isso dar-nos-ia a **perda do crítico**. Podemos calcular a **perda do ator** utilizando a mesma abordagem que no algoritmo de gradientes da política.

Depois de executar um destes algoritmos, podemos esperar que o nosso CartPole se comporte assim:

![um CartPole equilibrado](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL baseada em valores: redes Q profundas (DQN)

Os métodos de gradientes da política, incluindo o ator-crítico, aprendem a **política** diretamente. Outra família de algoritmos de RL aprende o quão **valiosa** é cada ação e, em seguida, deriva a política desses valores.

O elemento central é a **função Q** (Q significa *qualidade*). *Q*(*s*, *a*) é a recompensa total descontada que esperamos acumular se executarmos a ação *a* no estado *s*, e depois continuarmos a jogar o melhor possível. Se conhecêssemos *Q*, a política seria trivial: em cada estado, bastaria escolher a ação com o valor mais elevado:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Na secção de ator-crítico, o *crítico* estimava o valor de um **estado** *V*(*s*). A função Q é semelhante, mas estima o valor de um **par estado-ação**, o que nos permite escolher entre ações sem um ator separado.

### A equação de Bellman

A função Q tem uma propriedade recursiva interessante. O valor de executar a ação *a* no estado *s* é a recompensa *r* que recebemos imediatamente, mais o valor descontado da melhor ação no estado seguinte *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Aqui, &gamma; é o mesmo fator de desconto que utilizámos nos gradientes da política. A aprendizagem Q **clássica** armazena *Q* numa tabela (uma linha por estado e uma coluna por ação) e ajusta repetidamente cada entrada para a aproximar do lado direito desta equação. A taxa de aprendizagem &alpha; controla a dimensão de cada atualização:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Uma tabela só funciona quando há poucos estados. No CartPole, o estado é composto por 4 números contínuos, pelo que existem infinitos estados. A ideia da **rede Q profunda (DQN)** é substituir a tabela por uma rede neuronal que recebe um estado e devolve um valor Q por ação (no CartPole, dois números: «empurrar para a esquerda» e «empurrar para a direita»). Treinamo-la como um modelo de regressão, em que o valor-alvo provém da equação de Bellman:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

O notebook utiliza a **perda de Huber** (`smooth_l1_loss` com o limiar predefinido de 1): é quadrática para erros pequenos e linear para erros grandes, pelo que erros grandes ocasionais têm menos influência do que com o erro quadrático. Apenas `terminated` corta as recompensas futuras. Uma truncagem por limite de tempo termina o ciclo do episódio, mas continua a permitir o bootstrap a partir da observação final.

### Técnicas que fazem a DQN funcionar

Treinar uma rede com as suas próprias previsões é instável, porque o valor-alvo está sempre a mudar enquanto aprendemos e porque os passos consecutivos de um episódio são altamente correlacionados (ao contrário dos exemplos aleatorizados num conjunto de dados normal). O algoritmo DQN, que se tornou famoso pelos [resultados da DeepMind em jogos Atari](https://www.nature.com/articles/nature14236), utiliza três elementos para lidar com este problema:

* **Memória de repetição**. Armazenamos cada transição (*s*, *a*, *r*, *s'*, *terminado*) numa memória de grandes dimensões e treinamos com pequenos lotes aleatórios retirados dessa memória. Isto reduz a correlação entre os exemplos de cada lote e permite reutilizar cada experiência muitas vezes.
* **Rede-alvo**. Mantemos uma segunda cópia da rede, utilizada apenas para calcular os valores-alvo, e atualizamo-la lentamente (copiamos os pesos de vez em quando ou misturamo-los gradualmente a cada passo). O valor-alvo mantém-se estável durante algum tempo, o que torna o problema de regressão muito mais estável.
* **&epsilon;Exploração épsilon-gulosa**. Com probabilidade &epsilon; executamos uma ação aleatória; caso contrário, executamos a ação com o valor Q mais elevado. Começamos com &epsilon; próximo de 1 (sobretudo **exploração**) e diminuímo-la gradualmente (cada vez mais **exploração**), que é precisamente o equilíbrio de que falámos no início desta aula.

### Métodos baseados em valores vs. métodos baseados em políticas

| | **Baseados em valores** (aprendizagem Q, DQN) | **Baseados em políticas** (gradientes da política, ator-crítico) |
|---|---|---|
| O que a rede aprende | O valor Q de cada ação | A probabilidade de cada ação (e, no caso do ator-crítico, o valor do estado) |
| Como escolhemos uma ação | O valor Q mais elevado (a política é *implícita*) | Amostra da rede da política (a política é *explícita*) |
| Espaço de ações | Apenas ações discretas (é necessário calcular o máximo entre as ações) | Discretas ou contínuas |
| Exploração | &epsilon;épsilon-gulosa, definida manualmente | Resulta da aleatoriedade da própria política |
| Reutilização dos dados | Elevada — a experiência anterior continua a ser útil (memória de repetição) | Reduzida — normalmente, cada experiência é utilizada numa única atualização |
| Desvantagem típica | Pode ser instável e sensível aos hiperparâmetros | Variância elevada; são necessários muitos episódios |

**Qual deles deve escolher?** A DQN é uma opção para um conjunto pequeno de ações discretas, como empurrar o carrinho do CartPole para a esquerda ou para a direita. Para ações contínuas, como o binário de uma articulação robótica, considere um método de gradientes da política ou de ator-crítico concebido para ações contínuas. A tabela descreve estas implementações introdutórias, não todas as variantes de cada método.

## ✍️ Exercícios: gradientes da política, ator-crítico e DQN

Continue a aprender nos seguintes notebooks:

* [RL em TensorFlow](CartPole-RL-TF.ipynb)
* [RL em PyTorch](CartPole-RL-PyTorch.ipynb)
* [Rede Q profunda (DQN) em PyTorch](CartPole-DQN-PyTorch.ipynb)

### Registo de execução da DQN

**EXECUTADO-COMPLETAMENTE, 12 de dezembro de 2026:** As 11 células de código foram executadas num contentor Docker Linux limpo, sem acesso à rede, com Python 3.12.16, PyTorch 2.15.0+cu132 (apenas CPU), Gymnasium 1.4.0, NumPy 1.26.4 e Matplotlib 3.9.4. O contentor tinha um limite de duas CPUs; o PyTorch utilizou uma thread de CPU. O treino com a semente 0 executou os 400 episódios e 46 301 passos no ambiente. O tempo de execução do treino foi de 83,2 segundos; o notebook completo demorou 89,688 segundos.

A melhor média de treino de 20 episódios do checkpoint selecionado foi 282,4. Em 10 episódios de avaliação separados (seeds 10000-10009), a política gulosa obteve uma recompensa média de 277,6, um desvio-padrão de 60,3 e valores entre 188 e 420. A baseline aleatória de 50 episódios (seeds 10000-10049) obteve uma média de 20,2, um desvio-padrão de 8,0 e valores entre 9 e 50. O notebook inclui os resultados reais e o gráfico de treino. Esta execução teve melhores resultados do que as ações aleatórias, mas **não** resolveu o CartPole no limite de 500 passos.

**NÃO EXECUTADO:** Execução em GPU, renderização interativa, outros sistemas operativos e experiências opcionais do desafio. Estes resultados descrevem uma única seed de treino, não a fiabilidade entre seeds nem uma garantia de resultados noutro computador.

## Outras tarefas de RL

Atualmente, a aprendizagem por reforço é uma área de investigação em rápido crescimento. Eis alguns exemplos interessantes de aprendizagem por reforço:

* Ensinar um computador a jogar **jogos Atari**. Um agente pode usar imagens do ecrã como observações e uma CNN para extrair características; o ambiente fornece a recompensa. Os ambientes Atari requerem o `ale-py` como pacote separado; consulte o [guia de instalação do Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Ensinar um computador a jogar jogos de tabuleiro, como xadrez e Go. Em 2017, **AlphaZero** aprendeu xadrez, shogi e Go de raiz, jogando contra si próprio e melhorando a cada passo.
* Na indústria, a aprendizagem por reforço é utilizada para criar sistemas de controlo a partir de simulações. O Project Bonsai da Microsoft foi criado para esse fim, mas já não está disponível (a página do produto foi removida).

## Conclusão

Apresentámos três formas de treinar agentes com base em recompensas: gradientes de política, aprendizagem ator-crítico e redes Q profundas. Os resultados dependem do ambiente, do algoritmo e de escolhas aleatórias, pelo que uma execução de treino nem sempre é bem-sucedida. Isso é normal na aprendizagem por reforço, e voltar a tentar com mais treino ou outras definições faz parte do trabalho.

Para avaliar um agente de forma justa:

* Registe as versões das bibliotecas, os hiperparâmetros, o ambiente e as seeds aleatórias que utilizou.
* Teste a política treinada em episódios separados, com seeds que não tenha utilizado no treino.
* Compare-a com um agente que escolha ações aleatórias.
* Apresente a média e a dispersão dos retornos ao longo de muitos episódios e de várias execuções de treino, e não apenas a sua melhor pontuação.

As seeds facilitam a repetição de uma execução, mas os resultados podem continuar a variar noutro hardware ou software.

Este é apenas o início da sua jornada na aprendizagem por reforço. O desafio e o trabalho abaixo permitem-lhe praticar, e um curso dedicado é a melhor forma de aprofundar o tema.

## 🚀 Desafio

Explore as aplicações enumeradas na secção «Outras tarefas de RL» e tente implementar uma!

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Revisão e estudo autónomo

Saiba mais sobre a aprendizagem por reforço clássica no nosso [Currículo de aprendizagem automática para principiantes](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Veja [este excelente vídeo](https://www.youtube.com/watch?v=qv6UVOQ0F44) sobre como um computador pode aprender a jogar Super Mario.

## Trabalho: [Treinar um Mountain Car](lab/README.md)

O seu objetivo neste trabalho é treinar um agente noutro ambiente do Gymnasium: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->