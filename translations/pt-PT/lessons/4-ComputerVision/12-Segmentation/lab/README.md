# Segmentação do Corpo Humano

Trabalho prático do [Currículo de IA para Principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Na produção de vídeo, por exemplo, nas previsões meteorológicas, precisamos muitas vezes de recortar uma imagem de uma pessoa captada pela câmara e colocá-la sobre outras imagens. Isto é normalmente feito com recurso a **chroma key** , uma técnica em que uma pessoa é filmada diante de um fundo de cor uniforme, que é depois removido. Neste laboratório, vamos treinar um modelo de rede neuronal para recortar a silhueta humana.

## O Conjunto de Dados

Vamos utilizar o [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) do Kaggle. Transfira manualmente o conjunto de dados do Kaggle.

## Caderno Inicial

Comece o laboratório abrindo [BodySegmentation.ipynb](BodySegmentation.ipynb)

## Conclusão

A segmentação do corpo é apenas uma das tarefas comuns que podemos realizar com imagens de pessoas. Outras tarefas importantes incluem **deteção do esqueleto** e **deteção da pose**. Consulte a biblioteca [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) para ver como estas tarefas podem ser implementadas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->