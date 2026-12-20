# Segmentação do corpo humano

Trabalho de laboratório do [Currículo de IA para Iniciantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Na produção de vídeos, por exemplo, em previsões do tempo, muitas vezes precisamos recortar a imagem de uma pessoa da câmera e colocá-la sobre outras imagens. Isso geralmente é feito usando **chroma key** técnicas, nas quais uma pessoa é filmada diante de um fundo de cor uniforme, que depois é removido. Neste laboratório, treinaremos um modelo de rede neural para recortar a silhueta humana.

## O conjunto de dados

Usaremos o [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) do Kaggle. Baixe o conjunto de dados manualmente no Kaggle.

## Notebook inicial

Comece o laboratório abrindo [BodySegmentation.ipynb](BodySegmentation.ipynb)

## Conclusão

A segmentação do corpo é apenas uma das tarefas comuns que podemos realizar com imagens de pessoas. Outras tarefas importantes incluem **detecção de esqueleto** e **detecção de pose**. Consulte a biblioteca [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) para ver como essas tarefas podem ser implementadas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->