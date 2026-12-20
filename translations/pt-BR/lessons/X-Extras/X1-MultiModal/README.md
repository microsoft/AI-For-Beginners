# Redes multimodais

Após o sucesso dos modelos transformer na resolução de tarefas de PLN, arquiteturas semelhantes foram aplicadas à visão computacional. Modelos multimodais combinam diferentes tipos de dados, como imagens e texto. Esta lição apresenta o CLIP, que associa imagens a textos, e depois os geradores que criam imagens a partir de texto: DALL·E (um modelo descontinuado, mantido como registro histórico) e os modelos hospedados de texto para imagem que o substituíram.

## Pré-treinamento Contrastivo de Linguagem e Imagem (CLIP)

A ideia principal do CLIP é comparar comandos de texto com uma imagem e determinar o quanto a imagem corresponde ao comando.

![O CLIP usa codificadores separados para imagens e textos para comparar representações pareadas](../../../../../translated_images/pt-BR/clip-arch.b3dbf20b4e8ed8be.webp)

> *Imagem de [a publicação do CLIP da OpenAI](https://openai.com/index/clip/)*

O modelo é treinado com imagens obtidas da Internet e suas legendas. Para cada lote, usamos N pares de (imagem, texto), e os convertemos em algumas representações vetoriais I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Em seguida, essas representações são pareadas. A função de perda é definida para maximizar a similaridade de cosseno entre os vetores correspondentes a um par (por exemplo, I<sub>i</sub> e T<sub>i</sub>), e minimizar a similaridade de cosseno entre todos os outros pares. Por esse motivo, essa abordagem é chamada de **contrastiva**.

O modelo e a biblioteca CLIP estão disponíveis no [repositório da OpenAI no GitHub](https://github.com/openai/CLIP). A abordagem é descrita na [publicação do CLIP da OpenAI](https://openai.com/index/clip/)e, com mais detalhes, no artigo [Aprendendo modelos visuais transferíveis a partir da supervisão de linguagem natural](https://arxiv.org/pdf/2103.00020.pdf).

Depois que esse modelo é pré-treinado, podemos fornecer imagens e comandos de texto para obter pontuações de similaridade. Aplicar softmax às pontuações produz valores relativos para as opções fornecidas, não probabilidades calibradas de que uma descrição seja verdadeira. As pontuações e previsões dependem dos comandos e das alternativas escolhidos. O CLIP pode ser usado em várias tarefas:

**Classificação de imagens**

Suponha que precisemos classificar imagens em categorias como gatos, cachorros e pessoas. Nesse caso, podemos fornecer ao modelo uma imagem e uma série de comandos de texto: "*uma imagem de um gato*", "*uma imagem de um cachorro*", "*uma imagem de uma pessoa*". Selecione o comando com a maior pontuação de similaridade, lembrando que a descrição correta pode não estar entre as opções.

![O mesmo diagrama do CLIP: cada imagem é pontuada em relação a todos os comandos de texto em uma grade; a classificação seleciona a pontuação mais alta na linha de cada imagem](../../../../../translated_images/pt-BR/clip-class.3af42ef0b2b19369.webp)

> *Imagem de [a publicação do CLIP da OpenAI](https://openai.com/index/clip/)*

**Busca de imagens baseada em texto**

Também podemos fazer o contrário. Se tivermos uma coleção de imagens, podemos passá-la ao modelo junto com um comando de texto — isso nos dará a imagem mais semelhante ao comando fornecido.

## ✍️ Exemplo: [Usando o CLIP para classificação e busca de imagens](Clip.ipynb)

Abra o [Clip.ipynb](Clip.ipynb) notebook para ver o CLIP em ação.

## Geração de imagens com VQGAN+CLIP

O CLIP também pode ser usado para **geração de imagens** a partir de um comando de texto. Para fazer isso, precisamos de um **modelo gerador** capaz de gerar imagens com base em uma entrada vetorial. Um desses modelos é chamado [VQGAN](https://compvis.github.io/taming-transformers/) (GAN vetorialmente quantificada).

A abordagem VQGAN combina um codificador e um decodificador convolucionais de imagens com um **livro de códigos**, uma coleção de partes de imagens reutilizáveis. Durante o treinamento, um **discriminador** baseado em patches ajuda o decodificador a produzir detalhes realistas. O discriminador é uma rede que avalia se cada patch de uma imagem parece real. Em seguida, um transformer autorregressivo aprende a prever sequências de entradas do livro de códigos, que é como o trabalho original gera novas imagens. Uma otimização separada guiada pelo CLIP pode usar o decodificador sem amostrar desse transformer.

Saiba mais sobre o VQGAN no [site Taming Transformers](https://compvis.github.io/taming-transformers/) .

Nem o VQGAN nem um GAN convencional garantem uma imagem coerente para toda entrada. A orientação do CLIP oferece uma maneira de direcionar a geração para uma descrição de texto, sem garantir que o resultado corresponda a ela.

![Um gerador produz uma imagem que o CLIP compara com um comando de texto; a comparação orienta a otimização](../../../../../translated_images/pt-BR/vqgan.5027fe05051dfa31.webp)

Para gerar uma imagem correspondente a um comando de texto, começamos com um vetor de codificação aleatório que é passado pelo VQGAN para produzir uma imagem. Em seguida, o CLIP é usado para produzir uma função de perda que indica o quanto a imagem corresponde ao comando de texto. O objetivo é minimizar essa perda, usando retropropagação para ajustar os parâmetros do vetor de entrada.

Uma biblioteca que implementava VQGAN+CLIP era a [Pixray](https://github.com/pixray/pixray). Sua ramificação principal não muda desde 2022, então considere-a um exemplo histórico, e não uma ferramenta para começar a usar.

![Imagem produzida pelo Pixray](../../../../../translated_images/pt-BR/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Imagem produzida pelo Pixray](../../../../../translated_images/pt-BR/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Imagem produzida pelo Pixray](../../../../../translated_images/pt-BR/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Imagem gerada a partir do comando *retrato em aquarela em close de um jovem professor de literatura com um livro* | Imagem gerada a partir do comando *retrato a óleo em close de uma jovem professora de ciência da computação com um computador* | Imagem gerada a partir do comando *retrato a óleo em close de um professor de matemática idoso diante de um quadro-negro*

> Imagens da coleção **Professores artificiais** de [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (descontinuado) e o que o substituiu

DALL·E foi a primeira família de texto para imagem amplamente conhecida da OpenAI. Ela está **descontinuada**, e não pode mais ser executada hoje. Ainda vale a pena conhecê-la como registro histórico, pois as duas versões usavam ideias diferentes.

* **DALL·E 1** ([anúncio](https://openai.com/index/dall-e/)) era uma versão do GPT-3 com 12 bilhões de parâmetros. Ela lia o texto e a imagem como um único fluxo de tokens, de modo que podia continuar um comando de texto com os tokens de uma imagem.
* **DALL·E 2** ([anúncio](https://openai.com/index/dall-e-2/)) usava um **modelo de difusão** guiado por incorporações de imagens do CLIP, em vez de um único fluxo de tokens. Um modelo de difusão começa com ruído aleatório e o remove passo a passo. Consulte a [descrição da pesquisa dos autores](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

A página de [descontinuação da OpenAI](https://developers.openai.com/api/docs/deprecations) (consultada em 2026-12-11) lista `dall-e-2` e `dall-e-3` com data de encerramento em 12 de maio de 2026, e indica como substituto seu guia de geração de imagens. A página do Microsoft Learn com a [lista de modelos vendidos diretamente pelo Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (consultada em 2026-12-11) já não lista nenhum modelo DALL·E. Não conseguimos confirmar quando o DALL·E 1 deixou de estar disponível.

### Modelos atuais de texto para imagem

No Microsoft Foundry, os modelos de texto para imagem agora vêm principalmente de duas famílias: os modelos **gpt-image** da OpenAI e os modelos **MAI-Image** da Microsoft. A página do Learn mencionada acima lista os modelos gpt-image, e o laboratório opcional de [modelos MAI de imagem](../../4-ComputerVision/X1-MAIVision/README.md) usa a API MAI-Image.

Como eles diferem das abordagens de 2021 e 2022? A difusão, ideia por trás do DALL·E 2, agora é uma base comum para geradores de imagens, e a Microsoft descreve o MAI-Image 2.7 como baseado em difusão em seu [cartão do modelo](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (o PDF consultado tem data de novembro de 2026). Não encontramos uma descrição comparável da arquitetura dos modelos gpt-image, então não afirmamos que eles usam essa arquitetura. Duas diferenças práticas são mais fáceis de verificar: os modelos atuais também podem **editar** uma imagem fornecida por você, e são acessados como um serviço hospedado com sua própria implantação, em vez de você executar o modelo.

Os nomes e as datas dos modelos mudam rapidamente, então esta tabela é uma fotografia do momento, não uma recomendação. Consulte o [cronograma de descontinuação de modelos do Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) antes de usar qualquer modelo.

**Modelos de imagem em dezembro de 2026** (Microsoft Learn, consultado em 2026-12-11)

| Modelo | Estágio | Data de descontinuação |
|---|---|---|
| gpt-image-1 | Versão prévia | 2026-10-28 (já descontinuado) |
| gpt-image-1-mini | Disponibilidade geral | 2027-04-07 |
| gpt-image-1.5 | Disponibilidade geral | 2027-06-16 |
| gpt-image-2 | Disponibilidade geral | 2027-10-21 |
| gpt-image-2.5-flare | Disponibilidade geral | 2027-09-09 |
| gpt-image-2.5-sunburst | Disponibilidade geral | 2027-09-09 |
| MAI-Image-2.6 e 2.6-Flash | Disponibilidade geral no cronograma de descontinuação, versão prévia na página de modelos | 2027-05-01 |
| MAI-Image-2.7 e 2.7-Flash | Versão prévia | não listado |

As datas da própria API da OpenAI podem ser diferentes das datas do Azure. Por exemplo, a página de descontinuação da OpenAI lista `gpt-image-2` com data de encerramento em 10 de fevereiro de 2027, anterior à data do Azure acima. Sempre verifique a plataforma que você usará. Também não conseguimos confirmar se todos os modelos estão disponíveis para novos usuários ou se exigem cadastro; a [página de acesso limitado](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) informa que o cadastro é necessário apenas para os modelos marcados como de acesso limitado.

### Texto para vídeo

Os modelos também podem gerar vídeos curtos a partir de texto. O Sora da OpenAI é o mais conhecido. O [artigo de ajuda](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (consultado em 2026-12-11) informa que as experiências do Sora na Web e no aplicativo foram descontinuadas em 26 de abril de 2026 e que a API do Sora foi descontinuada em 24 de setembro de 2026. A mesma página de descontinuação lista `sora-2` como “em versão prévia” `sora-2` no mesmo dia, e não conseguimos verificar a data de encerramento no Azure. Como as fontes divergem, esta lição não usa nem recomenda um modelo de vídeo.

## Imagens de 2023

Estas três imagens foram criadas em junho de 2023 com o DALL·E 2, que agora está descontinuado. Elas mostram o que os geradores de imagens conseguiam fazer naquela época; use um modelo atual se quiser repetir o experimento.

![Retrato em aquarela em close de um jovem professor de literatura segurando um livro](../../../../../translated_images/pt-BR/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Retrato a óleo em close de uma jovem professora de ciência da computação com um computador](../../../../../translated_images/pt-BR/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Retrato a óleo de um professor de matemática mais velho em pé diante de um quadro-negro](../../../../../translated_images/pt-BR/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Junho de 2023, DALL·E 2 (descontinuado). Comando: *retrato em aquarela em close de um jovem professor de literatura com um livro* | Junho de 2023, DALL·E 2 (descontinuado). Comando: *retrato a óleo em close de uma jovem professora de ciência da computação com um computador* | Junho de 2023, DALL·E 2 (descontinuado). Comando: *retrato a óleo em close de um professor de matemática idoso diante de um quadro-negro*

Imagens geradas podem refletir vieses dos dados de treinamento ou representar incorretamente pessoas e detalhes. Avalie os resultados considerando o uso pretendido, informe às pessoas quando uma imagem for gerada por IA e não trate conteúdo gerado como evidência.

## Experimentar um modelo hospedado de texto para imagem

Se quiser gerar e editar imagens com um modelo hospedado atual, consulte o laboratório opcional de [modelos MAI de imagem](../../4-ComputerVision/X1-MAIVision/README.md). É necessário ter uma conta do Azure, há um custo por imagem e o modelo foi testado ao vivo em 2026-12-11.

## Referências

* Artigo sobre VQGAN: [Taming Transformers para síntese de imagens em alta resolução](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Artigo sobre CLIP: [Aprendendo modelos visuais transferíveis a partir da supervisão de linguagem natural](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->