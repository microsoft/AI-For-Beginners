# Classificação de animais de estimação de Oxford através da aprendizagem por transferência

Trabalho de laboratório do [Currículo de IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Imagine que precisa de desenvolver uma aplicação para uma creche de animais de estimação, para catalogar todos os animais. Uma das grandes funcionalidades de uma aplicação deste tipo seria identificar automaticamente a raça a partir de uma fotografia. Nesta tarefa, vamos utilizar a aprendizagem por transferência para classificar imagens de animais de estimação reais do [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) conjunto de dados de animais de estimação.

## O conjunto de dados

Vamos utilizar o conjunto de dados original [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) de animais de estimação, que contém 37 raças diferentes de cães e gatos.

Para transferir o conjunto de dados, utilize este excerto de código:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Caderno de início

Comece o laboratório abrindo o ficheiro [OxfordPets.ipynb](OxfordPets.ipynb)

## Conclusão

A aprendizagem por transferência e as redes pré-treinadas permitem-nos resolver problemas reais de classificação de imagens com relativa facilidade. No entanto, as redes pré-treinadas funcionam bem com imagens de tipos semelhantes e, se começarmos a classificar imagens muito diferentes (por exemplo, imagens médicas), é provável que obtenhamos resultados muito piores.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->