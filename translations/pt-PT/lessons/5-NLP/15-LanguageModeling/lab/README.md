# Treinar um modelo Skip-Gram

Trabalho prático do [Currículo de IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Neste laboratório, desafiamos-te a treinar um modelo Word2Vec utilizando a técnica Skip-Gram. Treina uma rede com uma camada de incorporação para prever palavras vizinhas numa janela Skip-Gram de $N$-tokens. Podes utilizar o [código desta lição](../CBoW-TF.ipynb)e modificá-lo ligeiramente.

## O conjunto de dados

Podes utilizar qualquer livro. Podes encontrar muitos textos gratuitos em [Project Gutenberg](https://www.gutenberg.org/), por exemplo, aqui tens uma ligação direta para [As Aventuras de Alice no País das Maravilhas](https://www.gutenberg.org/files/11/11-0.txt)) de Lewis Carroll. Em alternativa, podes utilizar as peças de Shakespeare, que podes obter com o seguinte código:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Explora!

Se tiveres tempo e quiseres aprofundar o tema, tenta explorar algumas questões:

* Como é que a dimensão da incorporação afeta os resultados?
* Como é que diferentes estilos de texto afetam o resultado?
* Escolhe vários tipos de palavras muito diferentes e os seus sinónimos, obtém as respetivas representações vetoriais, aplica PCA para reduzir as dimensões a 2 e representa-as num gráfico bidimensional. Consegues identificar algum padrão?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->