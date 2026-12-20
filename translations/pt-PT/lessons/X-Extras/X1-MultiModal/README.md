# Redes multimodais

Após o sucesso dos modelos Transformer na resolução de tarefas de PLN, foram aplicadas arquiteturas semelhantes à visão por computador. Os modelos multimodais combinam diferentes tipos de dados, como imagens e texto. Esta lição apresenta o CLIP, que associa imagens a texto, e, em seguida, os geradores que criam imagens a partir de texto: DALL·E (um modelo descontinuado, mantido como registo histórico) e os modelos alojados de geração de imagens a partir de texto que o substituíram.

## Pré-treino contrastivo de linguagem e imagem (CLIP)

A ideia principal do CLIP é permitir comparar instruções de texto com uma imagem e determinar até que ponto a imagem corresponde à instrução.

![O CLIP utiliza codificadores separados para imagens e texto, para comparar representações emparelhadas](../../../../../translated_images/pt-PT/clip-arch.b3dbf20b4e8ed8be.webp)

> *Imagem de [a publicação do CLIP da OpenAI](https://openai.com/index/clip/)*

O modelo é treinado com imagens obtidas na Internet e as respetivas legendas. Para cada lote, consideramos N pares de (imagem, texto), e convertemo-los em representações vetoriais I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Em seguida, essas representações são associadas. A função de perda é definida para maximizar a semelhança do cosseno entre os vetores correspondentes a um par (por exemplo, I<sub>i</sub> e T<sub>i</sub>), e minimizar a semelhança do cosseno entre todos os outros pares. É por isso que esta abordagem se chama **contrastiva**.

O modelo CLIP e a biblioteca estão disponíveis no [repositório GitHub da OpenAI](https://github.com/openai/CLIP). A abordagem é descrita na [publicação do CLIP da OpenAI](https://openai.com/index/clip/)e, com mais detalhe, no artigo [Aprender modelos visuais transferíveis a partir da supervisão da linguagem natural](https://arxiv.org/pdf/2103.00020.pdf).

Depois de pré-treinado, podemos fornecer imagens e instruções de texto ao modelo para obter pontuações de semelhança. A aplicação da função softmax às pontuações produz valores relativos para os candidatos fornecidos, não probabilidades calibradas de que uma descrição seja verdadeira. As pontuações e previsões dependem das instruções e das alternativas escolhidas. O CLIP pode ser utilizado em várias tarefas:

**Classificação de imagens**

Suponhamos que precisamos de classificar imagens em categorias como gatos, cães e pessoas. Neste caso, podemos fornecer ao modelo uma imagem e uma série de instruções de texto: "*uma imagem de um gato*", "*uma imagem de um cão*", "*uma imagem de uma pessoa*". Selecione a instrução com a pontuação de semelhança mais elevada, tendo em conta que a descrição correta pode não estar entre as opções.

![O mesmo diagrama do CLIP: cada imagem é pontuada em relação a todas as instruções de texto numa grelha; a classificação seleciona a pontuação mais elevada na linha de cada imagem](../../../../../translated_images/pt-PT/clip-class.3af42ef0b2b19369.webp)

> *Imagem de [a publicação do CLIP da OpenAI](https://openai.com/index/clip/)*

**Pesquisa de imagens baseada em texto**

Também podemos fazer o inverso. Se tivermos uma coleção de imagens, podemos fornecê-la ao modelo, juntamente com uma instrução de texto — o que nos dará a imagem mais semelhante a essa instrução.

## ✍️ Exemplo: [Utilizar o CLIP para classificação e pesquisa de imagens](Clip.ipynb)

Abra o [Clip.ipynb](Clip.ipynb) notebook para ver o CLIP em ação.

## Geração de imagens com VQGAN+CLIP

O CLIP também pode ser utilizado para a **geração de imagens** a partir de uma instrução de texto. Para tal, precisamos de um **modelo gerador** capaz de gerar imagens com base num vetor de entrada. Um desses modelos chama-se [VQGAN](https://compvis.github.io/taming-transformers/) (GAN quantificada por vetores).

A abordagem VQGAN combina um codificador e um descodificador convolucionais de imagens com um **livro de códigos**, aprendido, uma coleção de partes de imagens reutilizáveis. Durante o treino, um **discriminador** baseado em patches ajuda o descodificador a produzir detalhes realistas. O discriminador é uma rede que avalia se cada patch de uma imagem parece real. Em seguida, um Transformer autorregressivo aprende a prever sequências de entradas do livro de códigos, que é a forma como o trabalho original gera novas imagens. Uma otimização separada, guiada pelo CLIP, pode utilizar o descodificador sem amostrar a partir desse Transformer.

Saiba mais sobre o VQGAN no [Taming Transformers](https://compvis.github.io/taming-transformers/) site.

Nem um VQGAN nem um GAN convencional garantem uma imagem coerente para cada entrada. A orientação do CLIP permite direcionar a geração para uma descrição de texto, mas não garante que o resultado corresponda a essa descrição.

![Um gerador produz uma imagem que o CLIP compara com uma instrução de texto; a comparação orienta a otimização](../../../../../translated_images/pt-PT/vqgan.5027fe05051dfa31.webp)

Para gerar uma imagem correspondente a uma instrução de texto, começamos com um vetor de codificação aleatório, que é passado pelo VQGAN para produzir uma imagem. Em seguida, o CLIP é utilizado para produzir uma função de perda que indica até que ponto a imagem corresponde à instrução de texto. O objetivo é minimizar esta perda, utilizando retropropagação para ajustar os parâmetros do vetor de entrada.

Uma biblioteca que implementava o VQGAN+CLIP era a [Pixray](https://github.com/pixray/pixray). O ramo principal não sofre alterações desde 2022, por isso, considere-a um exemplo histórico e não uma ferramenta para começar a utilizar.

![Imagem produzida pelo Pixray](../../../../../translated_images/pt-PT/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Imagem produzida pelo Pixray](../../../../../translated_images/pt-PT/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Imagem produzida pelo Pixray](../../../../../translated_images/pt-PT/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Imagem gerada a partir da instrução *um retrato em aguarela, em grande plano, de um jovem professor de literatura com um livro* | Imagem gerada a partir da instrução *um retrato a óleo, em grande plano, de uma jovem professora de informática com um computador* | Imagem gerada a partir da instrução *um retrato a óleo, em grande plano, de um professor de matemática idoso em frente a um quadro negro*

> Imagens da coleção **Professores artificiais** de [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (descontinuado) e o que o substituiu

O DALL·E foi a primeira família de modelos de geração de imagens a partir de texto da OpenAI amplamente conhecida. Está **descontinuado**, pelo que já não é possível executá-lo. Ainda vale a pena conhecê-lo como registo histórico, porque as duas versões utilizaram duas ideias diferentes.

* **DALL·E 1** ([anúncio](https://openai.com/index/dall-e/)) era uma versão do GPT-3 com 12 mil milhões de parâmetros. Lia o texto e a imagem como um único fluxo de tokens, pelo que podia continuar uma instrução de texto com os tokens de uma imagem.
* **DALL·E 2** ([anúncio](https://openai.com/index/dall-e-2/)) utilizava um **modelo de difusão** orientado por embeddings de imagem do CLIP, em vez de um único fluxo de tokens. Um modelo de difusão começa com ruído aleatório e remove-o passo a passo. Consulte a [descrição da investigação dos autores](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

A página de [descontinuação](https://developers.openai.com/api/docs/deprecations) (consultada em 2026-12-11) indica `dall-e-2` e `dall-e-3` com uma data de encerramento de 12 de maio de 2026, e remete para o respetivo guia de geração de imagens como substituto. A [lista de modelos vendidos diretamente pelo Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (consultada em 2026-12-11) já não inclui nenhum modelo DALL·E. Não foi possível confirmar quando é que o DALL·E 1 deixou de estar disponível.

### Modelos atuais de geração de imagens a partir de texto

No Microsoft Foundry, os modelos de geração de imagens a partir de texto pertencem agora sobretudo a duas famílias: os modelos **gpt-image** da OpenAI e os modelos **MAI-Image** da Microsoft. A página do Learn acima lista os modelos gpt-image, e o laboratório opcional de [modelos de imagem MAI](../../4-ComputerVision/X1-MAIVision/README.md) utiliza a API MAI-Image.

Em que diferem das abordagens de 2021 e 2022? A difusão, a ideia subjacente ao DALL·E 2, é agora uma base comum para geradores de imagens, e a Microsoft descreve o MAI-Image 2.7 como baseado em difusão no seu [cartão do modelo](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (o PDF que consultámos tem a data de novembro de 2026). Não encontrámos uma descrição comparável da arquitetura dos modelos gpt-image, pelo que não fazemos qualquer afirmação a esse respeito. Há duas diferenças práticas mais fáceis de verificar: os modelos atuais também podem **editar** uma imagem que forneça e são utilizados como serviços alojados, com a sua própria implementação, em vez de executar o modelo por conta própria.

Os nomes e as datas dos modelos mudam rapidamente; por isso, esta tabela é uma imagem do estado atual, não uma recomendação. Consulte o [calendário de descontinuação de modelos do Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) antes de utilizar qualquer modelo.

**Modelos de imagem em dezembro de 2026** (Microsoft Learn, consultado em 2026-12-11)

| Modelo | Estado | Data de descontinuação |
|---|---|---|
| gpt-image-1 | Pré-visualização | 2026-10-28 (já descontinuado) |
| gpt-image-1-mini | Disponibilidade geral | 2027-04-07 |
| gpt-image-1.5 | Disponibilidade geral | 2027-06-16 |
| gpt-image-2 | Disponibilidade geral | 2027-10-21 |
| gpt-image-2.5-flare | Disponibilidade geral | 2027-09-09 |
| gpt-image-2.5-sunburst | Disponibilidade geral | 2027-09-09 |
| MAI-Image-2.6 e 2.6-Flash | Disponibilidade geral no calendário de descontinuação, pré-visualização na página dos modelos | 2027-05-01 |
| MAI-Image-2.7 e 2.7-Flash | Pré-visualização | não listado |

As datas da própria API da OpenAI podem diferir das datas do Azure. Por exemplo, a página de descontinuação da OpenAI indica `gpt-image-2` com uma data de encerramento de 10 de fevereiro de 2027, anterior à data do Azure acima. Verifique sempre a plataforma que vai utilizar. Também não foi possível confirmar se todos os modelos estão disponíveis para novos utilizadores ou se é necessário registar-se; a [página de acesso limitado](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) da Microsoft indica que só é necessário registar-se para os modelos assinalados como de acesso limitado.

### Geração de vídeo a partir de texto

Os modelos também podem gerar vídeos curtos a partir de texto. O Sora da OpenAI é o mais conhecido. O [artigo de ajuda](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (consultado em 2026-12-11) da OpenAI indica que as experiências do Sora na Web e na aplicação foram descontinuadas em 26 de abril de 2026 e que a API do Sora foi descontinuada em 24 de setembro de 2026. A mesma página de descontinuação indica `sora-2` sem substituto equivalente. No entanto, a página de modelos do Microsoft Learn ainda descrevia `sora-2` como «em pré-visualização» na mesma data, e não foi possível verificar a data de encerramento no Azure. Como as fontes são contraditórias, esta lição não utiliza nem recomenda um modelo de vídeo.

## Imagens de 2023

Estas três imagens foram criadas em junho de 2023 com o DALL·E 2, que já foi descontinuado. Mostram o que os geradores de imagens conseguiam fazer na altura; utilize um modelo atual se quiser repetir a experiência.

![Retrato em aguarela, em grande plano, de um jovem professor de literatura com um livro](../../../../../translated_images/pt-PT/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Retrato a óleo, em grande plano, de uma jovem professora de informática com um computador](../../../../../translated_images/pt-PT/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Retrato a óleo de um professor de matemática mais velho, em frente a um quadro negro](../../../../../translated_images/pt-PT/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Junho de 2023, DALL·E 2 (descontinuado). Instrução: *um retrato em aguarela, em grande plano, de um jovem professor de literatura com um livro* | Junho de 2023, DALL·E 2 (descontinuado). Instrução: *um retrato a óleo, em grande plano, de uma jovem professora de informática com um computador* | Junho de 2023, DALL·E 2 (descontinuado). Instrução: *um retrato a óleo, em grande plano, de um professor de matemática idoso em frente a um quadro negro*

As imagens geradas podem refletir enviesamentos dos dados de treino ou representar incorretamente pessoas e detalhes. Avalie os resultados tendo em conta a utilização pretendida, informe as pessoas quando uma imagem é gerada por IA e não trate o conteúdo gerado como prova.

## Experimentar um modelo alojado de geração de imagens a partir de texto

Se quiser gerar e editar imagens com um modelo alojado atual, consulte o laboratório opcional de [modelos de imagem MAI](../../4-ComputerVision/X1-MAIVision/README.md). É necessária uma conta Azure, cada imagem tem um custo e o modelo foi testado em funcionamento em 2026-12-11.

## Referências

* Artigo sobre VQGAN: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Artigo sobre CLIP: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->