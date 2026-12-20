# Classificação de Faces de Animais de Estimação

Trabalho prático do currículo [IA para Principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Imagine que precisa de desenvolver uma aplicação para uma creche de animais, para catalogar todos os animais. Uma das funcionalidades mais interessantes dessa aplicação seria identificar automaticamente a raça a partir de uma fotografia. As redes neuronais permitem fazê-lo com bons resultados.

Tem de treinar uma rede neuronal convolucional para classificar diferentes raças de gatos e cães utilizando **Pet Faces** conjunto de dados.

## O conjunto de dados

Vamos utilizar o [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), que contém imagens de 37 raças diferentes de cães e gatos.

![Conjunto de dados com que vamos trabalhar](../../../../../../translated_images/pt-PT/data.50b2a9d5484bdbf0.webp)

Para transferir o conjunto de dados, utilize este excerto de código:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Nota:** As imagens do Oxford-IIIT Pet Dataset estão organizadas por nome de ficheiro (por exemplo, `Abyssinian_1.jpg`, `Bengal_2.jpg`). O notebook inclui código para organizar estas imagens em subdiretórios específicos de cada raça, facilitando a classificação.

## Iniciar o notebook

Comece o trabalho prático abrindo [PetFaces.ipynb](PetFaces.ipynb)

## Conclusão

Resolveu um problema relativamente complexo de classificação de imagens a partir do zero! Havia bastantes classes e, ainda assim, conseguiu obter uma precisão razoável! Também faz sentido medir a precisão top-k, porque é fácil confundir algumas classes que não são claramente diferentes, nem mesmo para os seres humanos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->