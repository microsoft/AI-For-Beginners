# Treinando um modelo Skip-Gram

Atividade de laboratório do [Currículo de IA para Iniciantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Neste laboratório, desafiamos você a treinar um modelo Word2Vec usando a técnica Skip-Gram. Treine uma rede com embeddings para prever palavras vizinhas em $N$tokens na janela Skip-Gram. Você pode usar o [código desta lição](../CBoW-TF.ipynb), e modificá-lo um pouco.

## O conjunto de dados

Você pode usar qualquer livro. É possível encontrar muitos textos gratuitos em [Project Gutenberg](https://www.gutenberg.org/), por exemplo, aqui está um link direto para [Alice no País das Maravilhas](https://www.gutenberg.org/files/11/11-0.txt)) de Lewis Carroll. Ou você pode usar as peças de Shakespeare, que pode obter com o seguinte código:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Explore!

Se tiver tempo e quiser se aprofundar no assunto, tente explorar algumas coisas:

* Como o tamanho dos embeddings afeta os resultados?
* Como diferentes estilos de texto afetam o resultado?
* Escolha vários tipos de palavras bem diferentes e seus sinônimos, obtenha suas representações vetoriais, aplique PCA para reduzir as dimensões a 2 e plote-as em um espaço 2D. Você percebe algum padrão?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->