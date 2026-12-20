# Aprendizado por reforço profundo

Aprendizado por reforço (AR) é considerado um dos paradigmas básicos do aprendizado de máquina, ao lado do aprendizado supervisionado e do não supervisionado. Enquanto no aprendizado supervisionado contamos com um conjunto de dados com resultados conhecidos, o AR se baseia em **aprender fazendo**. Por exemplo, quando vemos um jogo de computador pela primeira vez, começamos a jogar, mesmo sem conhecer as regras, e logo conseguimos melhorar nossas habilidades simplesmente jogando e ajustando nosso comportamento.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Para realizar o AR, precisamos de:

* Um **ambiente** ou **simulador** que define as regras do jogo. Devemos conseguir executar experimentos no simulador e observar os resultados.
* Uma **função de recompensa**, que indique o grau de sucesso do nosso experimento. No caso de aprender a jogar um jogo de computador, a recompensa seria nossa pontuação final.

Um agente usa as recompensas para ajustar seu comportamento ao longo de muitos episódios, embora não seja necessário que cada episódio individual apresente melhora. Alguns ambientes fornecem feedback após cada ação, enquanto outros oferecem recompensas esparsas ou atrasadas. Uma única recompensa nem sempre revela quanto uma ação anterior contribuiu para o resultado final.

Durante o AR, normalmente realizamos muitos experimentos. Em cada experimento, precisamos equilibrar seguir a estratégia ideal que aprendemos até então (**aproveitamento**) e explorar novos estados possíveis (**exploração**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) é o sucessor mantido pela comunidade do OpenAI Gym. Ele oferece uma interface comum para ambientes como CartPole e Mountain Car; alguns ambientes exigem pacotes adicionais. Consulte o [guia básico de uso](https://gymnasium.farama.org/introduction/basic_usage/) para ver como configurar.

> Os notebooks de CartPole abaixo usam Gymnasium. Um usa TensorFlow e dois usam PyTorch. A visualização opcional requer o pacote `classic-control` extra (`pip install "gymnasium[classic-control]"`) e uma tela. Os resultados do treinamento variam de uma execução para outra, e o agente pode precisar de mais treinamento antes de conseguir manter o poste equilibrado.

## Equilíbrio do CartPole

Provavelmente todos vocês já viram dispositivos modernos de equilíbrio, como o *Segway* ou os *patinetes giroscópicos*. Eles conseguem se equilibrar automaticamente ajustando as rodas em resposta a um sinal de um acelerômetro ou giroscópio. Nesta seção, aprenderemos a resolver um problema semelhante: equilibrar um poste. É parecido com uma situação em que um artista de circo precisa equilibrar um poste na mão, mas este problema de equilíbrio do poste ocorre apenas em 1D.

Uma versão simplificada do equilíbrio é conhecida como problema **CartPole** . No mundo do CartPole, temos um carrinho horizontal que pode se mover para a esquerda ou para a direita, e o objetivo é equilibrar um poste vertical sobre ele enquanto se move.

<img alt="a cartpole" src="../../../../../translated_images/pt-BR/cartpole.f52a67f27e058170.webp" width="200"/>

Para criar e usar esse ambiente, precisamos de algumas linhas de código Python:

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

Cada ambiente pode ser acessado exatamente da mesma maneira:
* `env.reset()` inicia um episódio. Ele retorna a primeira observação e um `info` dicionário com informações adicionais.
* `env.step(action)` executa uma ação e retorna cinco valores: a próxima observação, a recompensa, `terminated`, `truncated` e `info`.
  * `terminated` indica `True` que a tarefa chegou a um estado final. No CartPole, isso acontece quando o poste se inclina demais ou o carrinho se afasta demais do centro.
  * `truncated` indica `True` que um limite externo, como um número máximo de etapas, encerrou o episódio.
  * Qualquer um dos dois encerra o episódio, então repetimos o loop até `terminated or truncated`.

Por que duas flags? Após o limite de tempo, o poste poderia continuar equilibrado, então um algoritmo de aprendizado pode usar sua própria estimativa da recompensa que ainda está por vir. Aprender com sua própria estimativa da recompensa futura, em vez de esperar pelas recompensas reais, é chamado de **bootstrapping**. Depois de uma queda, não é possível ganhar mais nada, então não há nada a estimar. Você verá essa ideia novamente nos notebooks de ator-crítico.

Este exemplo é executado sem uma tela e usa uma política aleatória, portanto não treina um agente. Para abrir uma janela visual, crie um ambiente separado com `render_mode="human"`; a renderização requer uma tela compatível e as dependências de classic-control.

> Muitos tutoriais antigos foram escritos para versões anteriores do pacote `gym` , nas quais `step()` retorna quatro valores. Se você vir `ValueError: too many values to unpack (expected 4)`, o código espera quatro valores; o Gymnasium retorna cinco, como mostrado acima.

No exemplo acima, executamos uma ação aleatória a cada etapa, e é por isso que a duração do experimento é muito curta:

![CartPole sem equilíbrio](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

O objetivo de um algoritmo de AR é treinar um modelo, a chamada **política** &pi; — que retorna uma ação em resposta a um estado. Também podemos considerar a política probabilística; por exemplo, para qualquer estado *s* e ação *a* ela retornará a probabilidade &pi;(*a*|*s*) de que devemos executar *a* no estado *s*.

## Algoritmo de gradientes de política

A maneira mais óbvia de modelar uma política é criar uma rede neural que receba estados como entrada e retorne as ações correspondentes (ou, mais precisamente, as probabilidades de todas as ações). Em certo sentido, seria semelhante a uma tarefa normal de classificação, com uma grande diferença: não sabemos de antemão quais ações devemos executar em cada etapa.

A ideia aqui é estimar essas probabilidades. Para cada etapa, calculamos um **retorno descontado**: , que é a recompensa naquela etapa mais as recompensas futuras ponderadas por potências sucessivas de &gamma; (por exemplo, 0,99). Assim, as recompensas mais distantes no futuro têm menos peso do ponto de vista daquela etapa. A atualização da política aumenta a probabilidade das ações associadas a retornos maiores.

> Saiba mais sobre o algoritmo de gradientes de política e veja-o em ação no [notebook de exemplo](CartPole-RL-TF.ipynb).

## Algoritmo de ator-crítico

Uma versão aprimorada da abordagem de gradientes de política é chamada de **ator-crítico**. . A ideia principal é treinar a rede neural para retornar duas coisas:

* A política, que determina qual ação executar. Essa parte é chamada de **ator**
* A estimativa da recompensa total que podemos esperar obter nesse estado — essa parte é chamada de **crítico**.

Ao contrário dos papéis adversários em uma [GAN](../../4-ComputerVision/10-GANs/README.md), o ator e o crítico cooperam: o crítico estima o retorno esperado e ajuda a treinar o ator. Eles podem compartilhar algumas camadas da rede.

Como conhecemos tanto as recompensas cumulativas reais quanto os resultados retornados pelo crítico durante o experimento, é relativamente fácil criar uma função de perda que minimize a diferença entre eles. Isso nos daria a **perda do crítico**. Podemos calcular a **perda do ator** usando a mesma abordagem do algoritmo de gradientes de política.

Após executar um desses algoritmos, podemos esperar que nosso CartPole se comporte assim:

![um CartPole equilibrado](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## AR baseado em valores: redes Q profundas (DQN)

Os métodos de gradientes de política, incluindo o ator-crítico, aprendem a **política** diretamente. Outra família de algoritmos de AR aprende o quanto cada ação é **valiosa** e, em seguida, deriva a política desses valores.

O elemento central é a **função Q** (Q significa *qualidade*). *Q*(*s*, *a*) é a recompensa total descontada que esperamos acumular se executarmos a ação *a* no estado *s*, e depois continuarmos jogando da melhor maneira possível. Se conhecêssemos *Q*, , a política seria trivial: em cada estado, bastaria escolher a ação com o maior valor:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Na seção de ator-crítico, o *crítico* estimava o valor de um **estado** *V*(*s*). A função Q é semelhante, mas estima o valor de um **par estado-ação**, , o que nos permite escolher entre ações sem um ator separado.

### A equação de Bellman

A função Q tem uma propriedade recursiva interessante. O valor de executar a ação *a* no estado *s* é a recompensa *r* que recebemos imediatamente, mais o valor descontado da melhor ação no próximo estado *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Aqui, &gamma; é o mesmo fator de desconto que usamos nos gradientes de política. O **Q-learning** clássico armazena *Q* em uma tabela (com uma linha por estado e uma coluna por ação) e ajusta repetidamente cada entrada em direção ao lado direito desta equação. A taxa de aprendizado &alpha; controla o tamanho de cada atualização:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Uma tabela só funciona quando há poucos estados. No CartPole, o estado consiste em 4 números contínuos, portanto há infinitos estados. A ideia da **rede Q profunda (DQN)** é substituir a tabela por uma rede neural que recebe um estado e retorna um valor Q para cada ação (no CartPole, dois números: "empurrar para a esquerda" e "empurrar para a direita"). Nós a treinamos como um modelo de regressão, em que o alvo vem da equação de Bellman:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

O notebook usa a **perda de Huber** (`smooth_l1_loss` com seu limiar padrão de 1): ela é quadrática para erros pequenos e linear para erros grandes, então erros grandes ocasionais têm menos influência do que com o erro quadrático. Apenas `terminated` limita a recompensa futura. Uma truncagem por limite de tempo encerra o loop do episódio, mas ainda permite o bootstrapping a partir da observação final.

### Técnicas que fazem o DQN funcionar

Treinar uma rede com suas próprias previsões é instável, porque o alvo continua mudando enquanto aprendemos e porque etapas consecutivas de um mesmo episódio são altamente correlacionadas (ao contrário de exemplos embaralhados em um conjunto de dados normal). O algoritmo DQN, que ganhou fama com os [resultados da DeepMind em jogos de Atari](https://www.nature.com/articles/nature14236), usa três ingredientes para lidar com isso:

* **Buffer de replay**. Armazenamos cada transição (*s*, *a*, *r*, *s'*, *terminated*) em uma memória grande e treinamos com pequenos lotes aleatórios retirados dela. Isso reduz a correlação entre os exemplos de um lote e nos permite reutilizar cada experiência várias vezes.
* **Rede-alvo**. Mantemos uma segunda cópia da rede, usada apenas para calcular os alvos, e a atualizamos lentamente (copiamos os pesos de vez em quando ou os ajustamos um pouco a cada etapa). O alvo permanece estável por algum tempo, o que torna o problema de regressão muito mais estável.
* **&epsilon;-gulosa**. Com probabilidade &epsilon; , executamos uma ação aleatória; caso contrário, executamos a ação com o maior valor Q. Começamos com &epsilon; próximo de 1 (principalmente **exploração**) e a diminuímos gradualmente (cada vez mais **aproveitamento**), que é exatamente o equilíbrio que discutimos no início desta aula.

### Métodos baseados em valor versus métodos baseados em política

| | **Baseado em valor** (Q-learning, DQN) | **Baseado em política** (Gradientes de política, ator-crítico) |
|---|---|---|
| O que a rede aprende | Valor Q de cada ação | Probabilidade de cada ação (e, no caso do ator-crítico, o valor do estado) |
| Como escolhemos uma ação | Maior valor Q (a política é *implícita*) | Amostra da rede de políticas (a política é *explícita*) |
| Espaço de ações | Somente ações discretas (precisamos calcular o máximo entre as ações) | Discretas ou contínuas |
| Exploração | &epsilon;-gulosa, adicionada manualmente | Vem da aleatoriedade da própria política |
| Reutilização de dados | Alta: experiências antigas continuam sendo úteis (buffer de replay) | Baixa: normalmente cada experiência é usada em uma atualização |
| Desvantagem típica | Pode ser instável e sensível aos hiperparâmetros | Alta variância; são necessários muitos episódios |

**Qual deles você deve escolher?** O DQN é uma opção para um conjunto pequeno de ações discretas, como empurrar o carrinho do CartPole para a esquerda ou para a direita. Para ações contínuas, como o torque de uma articulação robótica, considere um método de gradientes de política ou ator-crítico projetado para ações contínuas. A tabela descreve essas implementações introdutórias, não todas as variantes de cada método.

## ✍️ Exercícios: gradientes de política, ator-crítico e DQN

Continue seu aprendizado nos seguintes notebooks:

* [AR em TensorFlow](CartPole-RL-TF.ipynb)
* [AR em PyTorch](CartPole-RL-PyTorch.ipynb)
* [Rede Q profunda (DQN) em PyTorch](CartPole-DQN-PyTorch.ipynb)

### Registro de execução do DQN

**EXECUTADO-COMPLETAMENTE, 12 de dezembro de 2026:** As 11 células de código foram executadas em um contêiner Docker Linux novo, sem acesso à rede, com Python 3.12.16 e PyTorch 2.15.0+cu132 (somente CPU), Gymnasium 1.4.0, NumPy 1.26.4 e Matplotlib 3.9.4. O contêiner tinha um limite de duas CPUs; o PyTorch usou uma thread de CPU. O treinamento com a semente 0 executou os 400 episódios e 46.301 etapas do ambiente. O tempo de execução do treinamento foi de 83,2 segundos; o notebook completo levou 89,688 segundos.

A melhor média de treinamento em 20 episódios do checkpoint selecionado foi 282,4. Em 10 episódios de avaliação separados (sementes 10000-10009), a política gulosa obteve recompensa média de 277,6, desvio padrão de 60,3 e intervalo de 188 a 420. A linha de base aleatória de 50 episódios (sementes 10000-10049) obteve média de 20,2, desvio padrão de 8,0 e intervalo de 9 a 50. O notebook inclui as saídas reais e o gráfico de treinamento. Esta execução superou ações aleatórias, mas não chegou a **não** resolver o CartPole em seu limite de 500 passos.

**NÃO EXECUTADO:** Execução em GPU, renderização interativa, outros sistemas operacionais e os experimentos opcionais do desafio. Esses resultados descrevem uma única semente de treinamento, não a confiabilidade entre sementes nem uma garantia de desempenho em outro computador.

## Outras tarefas de RL

Atualmente, o aprendizado por reforço é um campo de pesquisa em rápido crescimento. Alguns exemplos interessantes de aprendizado por reforço são:

* Ensinar um computador a jogar **jogos Atari**. Um agente pode usar imagens da tela como observações e uma CNN para extrair características; o ambiente fornece a recompensa. Os ambientes Atari precisam do `ale-py` pacote separado; consulte o [guia de instalação do Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Ensinar um computador a jogar jogos de tabuleiro, como xadrez e Go. Em 2017, **AlphaZero** aprendeu xadrez, shogi e Go do zero, jogando contra si mesmo e melhorando a cada etapa.
* Na indústria, o RL é usado para criar sistemas de controle a partir de simulações. O Project Bonsai, da Microsoft, foi criado para isso, mas não está mais disponível (a página do produto foi removida).

## Conclusão

Apresentamos três maneiras de treinar agentes com base em recompensas: gradientes de política, aprendizado ator-crítico e Deep Q-Networks. Os resultados dependem do ambiente, do algoritmo e de escolhas aleatórias, portanto uma execução de treinamento nem sempre é bem-sucedida. Isso é normal no aprendizado por reforço, e tentar novamente com mais treinamento ou outras configurações faz parte do trabalho.

Para avaliar um agente de maneira justa:

* Anote as versões das bibliotecas, os hiperparâmetros, o ambiente e as sementes aleatórias que você usou.
* Teste a política treinada em episódios separados, com sementes que não foram usadas no treinamento.
* Compare-a com um agente que escolhe ações aleatoriamente.
* Relate a média e a variação dos retornos ao longo de muitos episódios e várias execuções de treinamento, e não apenas sua melhor pontuação.

As sementes facilitam a repetição de uma execução, mas os resultados ainda podem variar em outros hardwares ou softwares.

Este é apenas o começo da sua jornada no RL. O Desafio e a Atividade abaixo permitem que você pratique, e um curso separado é a melhor maneira de se aprofundar.

## 🚀 Desafio

Explore as aplicações listadas na seção 'Outras tarefas de RL' e tente implementar uma delas!

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Revisão e estudo individual

Saiba mais sobre o aprendizado por reforço clássico em nosso [Currículo de Machine Learning para Iniciantes](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Assista a [este ótimo vídeo](https://www.youtube.com/watch?v=qv6UVOQ0F44) sobre como um computador pode aprender a jogar Super Mario.

## Atividade: [Treine um Mountain Car](lab/README.md)

Seu objetivo nesta atividade é treinar um agente em um ambiente diferente do Gymnasium: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->