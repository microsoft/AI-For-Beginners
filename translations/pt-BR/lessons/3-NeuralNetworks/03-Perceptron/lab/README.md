# Classificação multiclasse com Perceptron

Atividade de laboratório do [Currículo de IA para Iniciantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Usando o código que desenvolvemos nesta lição para a classificação binária de dígitos manuscritos do MNIST, crie um classificador multiclasse capaz de reconhecer qualquer dígito. Calcule a precisão da classificação nos conjuntos de dados de treinamento e teste e imprima a matriz de confusão.

## Dicas

1. Para cada dígito, crie um conjunto de dados para um classificador binário de “este dígito versus todos os outros dígitos”
1. Treine 10 perceptrons diferentes para classificação binária (um para cada dígito)
1. Defina uma função que classifique um dígito de entrada

> **Dica**: Se combinarmos os pesos de todos os 10 perceptrons em uma única matriz, poderemos aplicar todos os 10 perceptrons aos dígitos de entrada com uma única multiplicação de matrizes. O dígito mais provável pode então ser encontrado simplesmente aplicando `argmax` a operação à saída.

## Iniciando o Notebook

Comece o laboratório abrindo [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->