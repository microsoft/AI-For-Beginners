# Opcional: gerar e editar imagens com um modelo de imagens MAI

> **Estado: testado em ambiente real com um modelo, com limitações.** Em 2026-12-11, as operações `generate` e `edit` , o início de sessão com Microsoft Entra ID, as verificações de tamanho, o orçamento de imagens e as mensagens de erro para um nome de implementação incorreto e para demasiados pedidos (429) foram testados numa implementação de teste privada de um modelo de imagens MAI. O início de sessão com chave de API, os erros do filtro de conteúdo, os redirecionamentos, as edições JPEG e de várias imagens, e os tamanhos superiores a 1,048,576 píxeis **não** foram testados em ambiente real (apenas alguns foram testados com um servidor local simulado). Esse modelo de teste será retirado em 2027-05-01, pelo que não cumpre a regra de seis meses deste curso; este laboratório não indica nenhum modelo predefinido nem recomenda qualquer modelo. Consulte [Antes de começar](#before-you-start).

Este é um laboratório **opcional** alojado. As restantes lições sobre visão computacional são executadas no seu próprio computador. Esta chama um modelo alojado na cloud, por isso precisa de uma conta do Azure e de um modelo implementado, e tem um custo por imagem.

## O que vai aprender

- Como pedir a um modelo de imagens para **gerar** uma imagem a partir de texto.
- Como pedir-lhe para **editar** uma imagem que lhe fornecer.
- Como manter um laboratório pequeno e barato com um orçamento de imagens incorporado.
- Como utilizar responsavelmente as imagens geradas.

## O que os modelos de imagens MAI podem e não podem fazer

Os modelos de imagens MAI recebem **texto e imagens e produzem uma imagem**. Criam e editam imagens.

Não **conseguem** analisar uma imagem e dizer-lhe o que contém. Tanto quanto indicam as páginas do Microsoft Learn que consultámos em 2026-12-11, nenhum modelo MAI faz classificação de imagens, deteção de objetos ou segmentação. Por isso, as lições sobre classificação, deteção e segmentação desta secção mantêm-se como estão. O objetivo dessas lições é aprender como esses modelos funcionam.

## Antes de começar

### Verifique primeiro o ciclo de vida do modelo

A disponibilidade dos modelos muda rapidamente. Em **2026-12-11** encontrámos o seguinte:

| Família de modelos | O que dizia o Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Pré-visualização, **retirados em 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Indicados como GA no [calendário de retirada](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) com retirada em **2027-05-01**. A página de [modelos](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) classifica-os como Pré-visualização. O Learn contradiz-se neste ponto. |
| MAI-Image-2.7, 2.7-Flash | Pré-visualização. Ainda não constam do calendário de retirada. |

Assim, **nenhum modelo de imagens MAI estava simultaneamente disponível em geral e suficientemente longe da retirada** quando esta lição foi escrita. Abra o calendário de retirada, escolha um modelo que ainda esteja disponível e utilize o respetivo nome de implementação onde esta lição indica `<your-deployment-name>`. O calendário é a fonte de verdade, não esta tabela.

### Custo

Cada imagem tem um custo. Não conseguimos consultar o preço atual, porque (a página de preços do Azure carrega os valores através de scripts). Consulte a [página de preços do Azure](https://azure.microsoft.com/pricing/) antes de começar. Um exemplo da Microsoft indicava $0.05 por imagem para o MAI-Image-2.5, que foi retirado, por isso não se baseie nesse valor.

O bloco de notas utiliza **5 imagens** e para ao atingir **10**. Altere o orçamento apenas se compreender o custo.

### Limites de taxa

As contas novas podem deparar-se com limites baixos. O Learn indica 6 pedidos por minuto para o escalão 1 dos modelos 2.6 e 2 pedidos por minuto para os modelos 2.5, e, no escalão 0, (gratuito,) 0. Se receber um erro de «demasiados pedidos» (HTTP 429, código `RateLimitReached`), aguarde o tempo indicado pelo serviço no `retry-after-ms` cabeçalho (a mensagem apresenta-o em segundos) e tente novamente. Uma implementação com capacidade muito reduzida devolve este erro com frequência, mesmo com pedidos únicos consecutivos. O código não volta a tentar automaticamente, deliberadamente, para que nunca pague por uma tentativa repetida oculta. Um erro 429 não produziu uma imagem, pelo que não é contabilizado no orçamento de imagens.

Foram observados outros dois aspetos no teste em ambiente real: um nome de implementação incorreto devolve HTTP 404 com o código `DeploymentNotFound`, e uma edição devolve um PNG cujo tamanho nem sempre corresponde ao da imagem de entrada (uma imagem de entrada de 768 x 768 foi devolvida como 1024 x 1024), por isso leia o tamanho do resultado em vez de o presumir.

### O que precisa

- De uma subscrição do Azure e de um recurso do Microsoft Foundry.
- De um modelo de imagens MAI implementado. Para implementar, é necessária uma função como Cognitive Services Contributor.
- De permissão para chamar o modelo. Não conseguimos determinar que função de plano de dados é necessária para o Entra ID, por isso pergunte ao proprietário do recurso.
- Python 3 (os testes offline foram executados com a versão 3.13).

## Configuração

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Defina estas variáveis de ambiente. O bloco de notas lê-as e nunca as apresenta.

| Variável | Significado |
|---|---|
| `MAI_ENDPOINT` | O endereço do seu recurso, por exemplo `https://<resource>.services.ai.azure.com` (sem caminho no final) |
| `MAI_IMAGE_DEPLOYMENT` | O nome que atribuiu à sua implementação. Não existe nenhum valor predefinido. |
| `MAI_API_KEY` | Opcional. Se não estiver definida, o código inicia sessão com o Microsoft Entra ID. |

**Prefira o Entra ID.** Utiliza a sua própria sessão (por exemplo, depois de `az login`) e não há nenhum segredo que possa ser divulgado. Utilize uma chave apenas se for necessário, mantenha-a numa variável de ambiente e nunca a cole num bloco de notas nem a inclua num commit.

## Executar o laboratório

Abra [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) e execute as células uma a uma. O laboratório irá:

1. Estabelecer ligação e verificar as suas definições antes de enviar qualquer coisa.
2. Gerar uma imagem de uma caneca.
3. Editar essa imagem.
4. Desenhar um esboço simples com Pillow e transformá-lo numa imagem.
5. Comparar um pedido vago com um pedido específico.
6. Mostrar quanto resta do seu orçamento.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) é um pequeno cliente que pode consultar. Verifica os tamanhos das imagens **antes de** enviar: cada lado tem de ter pelo menos 768 píxeis e, por predefinição, o total não pode ultrapassar 1,048,576 píxeis (o limite documentado mais restritivo, para que funcione em todo o lado). Alguns modelos permitem tamanhos maiores; o cartão do modelo MAI Image 2.7 indica 4,194,304. Pode passar valores maiores com `Limits` se o seu modelo o permitir.

Para executar os testes offline (não é necessário Azure):

```bash
python -m unittest discover -s tests -v
```

## Utilize as imagens com responsabilidade

Os modelos de imagens podem continuar a produzir imagens prejudiciais ou injustas, mesmo com os filtros de segurança da Microsoft. O Learn identifica a violência, o conteúdo sexual, as figuras públicas e as marcas registadas como áreas de risco.

- **Não** gere nem edite imagens de pessoas reais sem o seu consentimento, nem para imitar alguém.
- **Não** edite fotografias de crianças. Por predefinição, as edições fotorrealistas de menores são bloqueadas.
- **Não** utilize dados pessoais sensíveis nos pedidos nem como imagens de entrada.
- As pessoas geradas podem refletir enviesamentos presentes nos dados de treino. Analise o conjunto completo, não apenas uma imagem.
- **Indique que foi gerada por IA** quando partilhar uma imagem. Não encontrámos qualquer descrição de proveniência ou metadados de marca de água incorporados no artigo que consultámos, por isso não presuma que o próprio ficheiro o indica.

Se um pedido for bloqueado por um filtro, o código gera `MAIContentFilterError`. O formato real do erro não está documentado, por isso o código deteta-o analisando a mensagem. Considere esta deteção uma estimativa.

## Leitura adicional

- [Implementar e utilizar modelos de imagens MAI no Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Calendário de retirada de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Exemplos de IA da Microsoft](https://github.com/microsoft-foundry/microsoft-ai-samples) (procure as pastas `mai-image` «»)
- Lições relacionadas: [GANs](../10-GANs/README.md) e [Redes multimodais](../../X-Extras/X1-MultiModal/README.md)

## Trabalho prático

Faça o [trabalho prático](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->