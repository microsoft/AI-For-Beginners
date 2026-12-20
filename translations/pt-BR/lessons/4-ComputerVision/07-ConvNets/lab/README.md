# Classificação de rostos de animais de estimação

Atividade de laboratório do [Currículo de IA para Iniciantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Imagine que você precisa desenvolver um aplicativo para um hotelzinho de animais que catalogue todos os pets. Um dos excelentes recursos desse aplicativo seria identificar automaticamente a raça a partir de uma fotografia. Isso pode ser feito com sucesso usando redes neurais.

Você precisa treinar uma rede neural convolucional para classificar diferentes raças de gatos e cães usando **Pet Faces** como conjunto de dados.

## O conjunto de dados

Usaremos o [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), que contém imagens de 37 raças diferentes de cães e gatos.

![Conjunto de dados com que trabalharemos](../../../../../../translated_images/pt-BR/data.50b2a9d5484bdbf0.webp)

Para baixar o conjunto de dados, use este trecho de código:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Observação:** As imagens do Oxford-IIIT Pet Dataset são organizadas pelo nome do arquivo (por exemplo, `Abyssinian_1.jpg`, `Bengal_2.jpg`). O notebook inclui código para organizar essas imagens em subdiretórios específicos para cada raça, facilitando a classificação.

## Iniciando o notebook

Inicie o laboratório abrindo [PetFaces.ipynb](PetFaces.ipynb)

## Principais aprendizados

Você resolveu do zero um problema relativamente complexo de classificação de imagens! Havia muitas classes, e ainda assim você conseguiu obter uma precisão razoável! Também faz sentido medir a precisão top-k, pois é fácil confundir algumas classes que não são claramente diferentes nem mesmo para os seres humanos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->