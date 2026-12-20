# Classificação multiclasse com perceptrão

Trabalho prático do [Currículo de IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Utilizando o código que desenvolvemos nesta lição para a classificação binária de algarismos manuscritos do MNIST, crie um classificador multiclasse capaz de reconhecer qualquer algarismo. Calcule a precisão da classificação nos conjuntos de treino e de teste e imprima a matriz de confusão.

## Sugestões

1. Para cada algarismo, crie um conjunto de dados para um classificador binário de «este algarismo vs. todos os outros»
1. Treine 10 perceptrões diferentes para classificação binária (um para cada algarismo)
1. Defina uma função que classifique um algarismo de entrada

> **Sugestão**: Se combinarmos os pesos de todos os 10 perceptrões numa única matriz, deveremos conseguir aplicar os 10 perceptrões aos algarismos de entrada através de uma única multiplicação de matrizes. O algarismo mais provável pode então ser encontrado aplicando apenas `argmax` a operação à saída.

## Iniciar o Notebook

Comece o laboratório abrindo [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->