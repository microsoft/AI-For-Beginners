# Classificação de animais de estimação de Oxford usando aprendizado por transferência

Atividade de laboratório de [Currículo de IA para Iniciantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Imagine que você precisa desenvolver um aplicativo para uma creche de animais de estimação, a fim de catalogar todos os animais. Um dos ótimos recursos desse aplicativo seria descobrir automaticamente a raça a partir de uma fotografia. Nesta atividade, usaremos aprendizado por transferência para classificar imagens de animais de estimação do mundo real do conjunto de dados [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) de animais de estimação.

## O conjunto de dados

Usaremos o conjunto de dados original de animais de estimação [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) , que contém 37 raças diferentes de cães e gatos.

Para baixar o conjunto de dados, use este trecho de código:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Notebook inicial

Comece o laboratório abrindo [OxfordPets.ipynb](OxfordPets.ipynb)

## Conclusão

O aprendizado por transferência e as redes pré-treinadas nos permitem resolver problemas reais de classificação de imagens com relativa facilidade. No entanto, as redes pré-treinadas funcionam bem com imagens de tipos semelhantes e, se começarmos a classificar imagens muito diferentes (por exemplo, imagens médicas), é provável que obtenhamos resultados muito piores.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->