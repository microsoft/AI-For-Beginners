# Exemplos de IA para iniciantes

Bem-vindo! Este diretório contém exemplos simples e independentes para ajudar você a começar a trabalhar com IA e aprendizado de máquina. Cada exemplo foi desenvolvido para iniciantes, com comentários detalhados e explicações passo a passo.

## 📚 Visão geral dos exemplos

| Exemplo | Descrição | Dificuldade | Pré-requisitos |
|---------|-------------|------------|---------------|
| [Olá, mundo da IA](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Seu primeiro programa de IA — reconhecimento simples de padrões | ⭐ Iniciante | Noções básicas de Python |
| [Rede neural simples](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Crie uma rede neural do zero | ⭐⭐ Iniciante+ | Python, matemática básica |
| [Classificador de imagens](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Classifique imagens com um modelo pré-treinado | ⭐⭐ Iniciante+ | Python, numpy |
| [Sentimento de texto](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analise o sentimento de um texto (positivo/negativo) | ⭐⭐ Iniciante+ | Python |

## 🚀 Primeiros passos

### Pré-requisitos

Certifique-se de ter o Python instalado ((recomenda-se a versão 3.8 ou superior)). Instale os pacotes necessários:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Ou use o ambiente conda do currículo principal:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Como executar os exemplos

**Para scripts Python (arquivos .py):**
```bash
python 01-hello-ai-world.py
```

**Para notebooks Jupyter (arquivos .ipynb):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Roteiro de aprendizado

Recomendamos seguir os exemplos na ordem:

1. **Comece com "Olá, mundo da IA"** - Aprenda os conceitos básicos de reconhecimento de padrões
2. **Crie uma rede neural simples** - Entenda como as redes neurais funcionam
3. **Experimente o classificador de imagens** - Veja a IA em ação com imagens reais
4. **Analise o sentimento de um texto** - Explore o processamento de linguagem natural

## 💡 Dicas para iniciantes

- **Leia atentamente os comentários do código** - Eles explicam o que cada linha faz
- **Experimente!** - Tente alterar os valores e veja o que acontece
- **Não se preocupe em entender tudo** - Aprender leva tempo
- **Faça perguntas** - Use o [fórum de discussão](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Próximos passos

Depois de concluir estes exemplos, explore o currículo completo:
- [Introdução à IA](../lessons/1-Intro/README.md)
- [Redes neurais](../lessons/3-NeuralNetworks/README.md)
- [Visão computacional](../lessons/4-ComputerVision/README.md)
- [Processamento de linguagem natural](../lessons/5-NLP/README.md)

## 🤝 Como contribuir

Achou estes exemplos úteis? Ajude-nos a melhorá-los:
- Relate problemas ou sugira melhorias
- Adicione mais exemplos para iniciantes
- Melhore a documentação e os comentários

---

*Lembre-se: todo especialista já foi iniciante. Bons estudos! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->