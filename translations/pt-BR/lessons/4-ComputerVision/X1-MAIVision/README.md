# Opcional: gerar e editar imagens com um modelo de imagem MAI

> **Status: testado ao vivo em um modelo, com limitações.** Em 2026-12-11, as operações `generate` e `edit` de geração e edição, o login com Microsoft Entra ID, as verificações de tamanho, o orçamento de imagens e as mensagens de erro para um nome de implantação incorreto e para excesso de solicitações (429) foram executados em uma implantação de teste privada de um modelo de imagem MAI. O login com chave de API, os erros de filtro de conteúdo, os redirecionamentos, as edições de JPEG e de várias imagens, e os tamanhos acima de 1.048.576 pixels não foram **testados** ao vivo (apenas alguns foram testados em um servidor simulado local). Esse modelo de teste será desativado em 2027-05-01, portanto não atende à regra de seis meses deste curso; este laboratório não indica um modelo padrão nem recomenda um. Consulte [Antes de começar](#before-you-start).

Este é um laboratório hospedado **opcional** . As demais aulas de visão computacional são executadas no seu próprio computador. Esta usa um modelo na nuvem, portanto requer uma conta do Azure e um modelo implantado, e custa dinheiro por imagem.

## O que você vai aprender

- Como pedir a um modelo de imagem para **gerar** uma imagem a partir de texto.
- Como pedir para ele **editar** uma imagem que você fornecer.
- Como manter um laboratório pequeno e barato com um orçamento de imagens integrado.
- Como usar imagens geradas com responsabilidade.

## O que os modelos de imagem MAI podem e não podem fazer

Os modelos de imagem MAI recebem **texto e imagens como entrada e produzem uma imagem como saída**. Eles criam e editam imagens.

Eles **não** analisam uma imagem para dizer o que há nela. De acordo com as páginas do Microsoft Learn que consultamos em 2026-12-11, nenhum modelo MAI faz classificação de imagens, detecção de objetos ou segmentação. É por isso que as aulas sobre classificação, detecção e segmentação desta seção continuam como estão. O objetivo dessas aulas é aprender como esses modelos funcionam.

## Antes de começar

### Verifique primeiro o ciclo de vida do modelo

A disponibilidade dos modelos muda rapidamente. Em **2026-12-11** encontramos o seguinte:

| Família de modelos | O que dizia o Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Em versão prévia, **desativados em 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Listados como GA na [programação de desativação](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) com desativação em **2027-05-01**. A página de [modelos](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) os chama de versão prévia. O Learn se contradiz nesse ponto. |
| MAI-Image-2.7, 2.7-Flash | Em versão prévia. Ainda não constam na programação de desativação. |

Portanto, **nenhum modelo de imagem MAI estava disponível ao público em geral e suficientemente distante da desativação** quando esta aula foi escrita. Abra a programação de desativação, escolha um modelo que ainda esteja disponível e use o nome da implantação onde esta aula indicar `<your-deployment-name>`. A programação é a fonte oficial, não esta tabela.

### Custo

Cada imagem custa dinheiro. Não conseguimos consultar o preço atual (a página de preços do Azure carrega os valores com scripts). Consulte a [página de preços do Azure](https://azure.microsoft.com/pricing/) antes de começar. Um exemplo da Microsoft indicava $0.05 por imagem para MAI-Image-2.5, que está desativado; portanto, não confie nesse valor.

O notebook usa **5 imagens** e para em **10**. Altere o orçamento somente se entender o custo.

### Limites de taxa

Contas novas podem se deparar com limites baixos. O Learn lista o nível 1 com 6 solicitações por minuto para os modelos 2.6 e 2 por minuto para os modelos 2.5, e o nível 0 (gratuito) com 0. Se você receber um erro de "excesso de solicitações" (HTTP 429, código `RateLimitReached`), aguarde o tempo indicado pelo serviço no `retry-after-ms` cabeçalho (a mensagem mostra o tempo em segundos) e tente novamente. Uma implantação com capacidade muito pequena retorna esse erro com frequência, até mesmo em solicitações individuais consecutivas. O código não tenta novamente, de propósito, para que você nunca pague por uma nova tentativa oculta. Um erro 429 não produz uma imagem, portanto não é descontado do orçamento de imagens.

Duas outras coisas observadas no teste ao vivo: um nome de implantação incorreto gera HTTP 404 com o código `DeploymentNotFound`, e uma edição retorna um PNG cujo tamanho nem sempre é igual ao da imagem de entrada (uma imagem de entrada de 768 x 768 voltou como 1024 x 1024), portanto consulte o tamanho do resultado em vez de presumir qual será.

### O que você precisa

- Uma assinatura do Azure e um recurso do Microsoft Foundry.
- Um modelo de imagem MAI implantado. Para implantá-lo, é necessária uma função como Cognitive Services Contributor.
- Permissão para chamar o modelo. Não conseguimos descobrir qual função do plano de dados o Entra ID exige, então pergunte ao proprietário do recurso.
- Python 3 (os testes offline foram executados na versão 3.13).

## Configuração

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Defina estas variáveis de ambiente. O notebook as lê e nunca as exibe.

| Variável | Significado |
|---|---|
| `MAI_ENDPOINT` | O endereço do seu recurso, como `https://<resource>.services.ai.azure.com` (sem caminho no final) |
| `MAI_IMAGE_DEPLOYMENT` | O nome que você deu à implantação. Não há valor padrão. |
| `MAI_API_KEY` | Opcional. Se não estiver definida, o código usará o Microsoft Entra ID para fazer login. |

**Prefira o Entra ID.** Ele usa seu próprio login (por exemplo, após `az login`) e não há segredo que possa vazar. Use uma chave somente se necessário, mantenha-a em uma variável de ambiente e nunca a cole em um notebook nem a inclua em um commit.

## Executar o laboratório

Abra [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) e execute célula por célula. Ele vai:

1. Conectar-se e verificar suas configurações antes de enviar qualquer coisa.
2. Gerar a imagem de uma caneca.
3. Editar essa imagem.
4. Desenhar um esboço simples com Pillow e transformá-lo em uma imagem.
5. Comparar um prompt vago com um específico.
6. Mostrar quanto resta do seu orçamento.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) é um cliente pequeno que você pode ler. Ele verifica os tamanhos das imagens **antes** de enviá-las: cada lado deve ter pelo menos 768 pixels e, por padrão, o total não pode ultrapassar 1.048.576 pixels (o limite documentado mais restritivo, para funcionar em qualquer lugar). Alguns modelos permitem mais; o cartão do modelo MAI Image 2.7 especifica 4.194.304. Você pode passar tamanhos maiores `Limits` se o seu modelo permitir.

Para executar os testes offline (não é necessário usar o Azure):

```bash
python -m unittest discover -s tests -v
```

## Use imagens com responsabilidade

Mesmo com os filtros de segurança da Microsoft, os modelos de imagem ainda podem produzir imagens prejudiciais ou injustas. O Learn aponta violência, conteúdo sexual, figuras públicas e marcas registradas como áreas de risco.

- **Não** gere nem edite imagens de pessoas reais sem o consentimento delas, nem para imitar alguém.
- **Não** edite fotos de crianças. Por padrão, edições fotorrealistas de menores são bloqueadas.
- **Não** use dados pessoais confidenciais como prompts ou imagens de entrada.
- As pessoas geradas podem refletir vieses presentes nos dados de treinamento. Avalie o conjunto inteiro, não apenas uma imagem.
- **Informe que a imagem foi gerada por IA** ao compartilhá-la. Não encontramos nenhuma descrição de procedência integrada ou metadados de marca d'água no artigo que lemos, portanto não presuma que o próprio arquivo indique isso.

Se uma solicitação for bloqueada por um filtro, o código gera `MAIContentFilterError`. O formato real do erro não está documentado, portanto o código o detecta examinando a mensagem. Considere isso uma estimativa.

## Para saber mais

- [Implantar e usar modelos de imagem MAI no Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Programação de desativação de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Exemplos de IA da Microsoft](https://github.com/microsoft-foundry/microsoft-ai-samples) (procure as pastas `mai-image` de)
- Aulas relacionadas: [GANs](../10-GANs/README.md) e [Redes multimodais](../../X-Extras/X1-MultiModal/README.md)

## Tarefa

Faça a [tarefa](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->