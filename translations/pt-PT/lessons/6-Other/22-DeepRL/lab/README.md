# Treinar o Mountain Car para escapar

Trabalho prático do [Currículo de IA para Principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

O seu objetivo é treinar um agente de aprendizagem por reforço para controlar [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) no Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/pt-PT/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## O ambiente

O Mountain Car consiste num carro preso dentro de um vale. O objetivo é chegar à bandeira na colina à direita. As ações são acelerar para a esquerda, acelerar para a direita ou não acelerar. As observações são a posição e a velocidade. Cada passo tem uma recompensa de -1; um episódio termina quando se alcança o objetivo ou é truncado ao atingir o limite de tempo.

## Caderno inicial

Comece o trabalho prático abrindo [MountainCar.ipynb](MountainCar.ipynb)

## O que fazer

Adapte o código do CartPole da aula ao Mountain Car. O Gymnasium fornece a mesma interface a todos os ambientes, mas o seu algoritmo continua a ter de se adequar às observações, ações, recompensas e condições de término de cada ambiente. O Mountain Car tem duas observações (posição e velocidade) e três ações, e as recompensas são diferentes das do CartPole.

Quando terminar, teste a sua política treinada em muitos episódios separados e compare-a com a referência aleatória do caderno. Registe as sementes e as definições para que outras pessoas possam repetir a sua execução.

## Conclusão

O Gymnasium fornece a mesma interface a todos os ambientes, pelo que experimentar um algoritmo de aprendizagem por reforço num novo ambiente é muitas vezes simples. Ainda assim, tem de verificar se o algoritmo se adequa às observações, ações e recompensas do ambiente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->