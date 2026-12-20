# Treinando o Mountain Car para escapar

Atividade de laboratório do [Currículo de IA para Iniciantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Seu objetivo é treinar um agente de aprendizado por reforço para controlar [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) no Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/pt-BR/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## O ambiente

Mountain Car consiste em um carro preso dentro de um vale. O objetivo é alcançar a bandeira na colina à direita. As ações são acelerar para a esquerda, acelerar para a direita ou não acelerar. As observações são posição e velocidade. Cada passo tem uma recompensa de -1; um episódio termina ao atingir o objetivo ou é truncado ao atingir o limite de tempo.

## Notebook inicial

Comece o laboratório abrindo [MountainCar.ipynb](MountainCar.ipynb)

## O que fazer

Adapte o código de CartPole da aula para Mountain Car. O Gymnasium oferece a mesma interface para todos os ambientes, mas seu algoritmo ainda precisa se adequar às observações, ações, recompensas e condições de término de cada ambiente. Mountain Car tem duas observações (posição e velocidade) e três ações, e suas recompensas são diferentes das de CartPole.

Ao terminar, teste sua política treinada em muitos episódios separados e compare-a com a linha de base aleatória do notebook. Anote as sementes e as configurações para que outras pessoas possam repetir sua execução.

## Conclusão

O Gymnasium oferece a mesma interface para todos os ambientes, então geralmente é simples experimentar um algoritmo de aprendizado por reforço em um novo ambiente. Ainda assim, é preciso verificar se o algoritmo é adequado às observações, ações e recompensas do ambiente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->