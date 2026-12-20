# Execução reproduzível de notebooks

Esta ferramenta ajuda os contribuidores a mostrar que células de um notebook foram efetivamente executadas, utilizando
que revisão do código-fonte e ambiente Python. Guarda cópias dos notebooks executados
e um relatório JSON sem substituir os notebooks originais.

Uma execução bem-sucedida não é prova da qualidade do modelo. Analise os objetivos
de aprendizagem, o método de avaliação e os resultados medidos, bem como o relatório
de execução. As pastas de tradução são sempre excluídas.

## Preparar um ambiente isolado

Utilize a versão do Python suportada pela lição que está a analisar. Um ambiente
virtual mantém os respetivos pacotes separados dos de outras lições e do Python
do sistema. Instale primeiro as dependências compatíveis da lição e depois as ferramentas
de teste desta pasta.

Por exemplo, a partir da raiz do repositório no PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Para as instalações, utilize a fonte de pacotes ou o intermediário de encaminhamento aprovado pela sua organização.
Não coloque URLs de repositórios internos de pacotes nem credenciais em ficheiros de requisitos.
A ferramenta não instala pacotes nem descarrega o código da PR por si.

As ferramentas de teste não incluem PyTorch, TensorFlow, conjuntos de dados nem pesos de modelos.
Utilize um ambiente separado para cada conjunto de dependências incompatível. Não misture
os ambientes das lições de TensorFlow e PyTorch apenas para executar todas as suites num único
comando.

## Executar um notebook completo

Analise primeiro o código do notebook: a sua execução pode descarregar dados, criar ficheiros
no diretório da lição e aceder ao seu ambiente. A ferramenta não é uma sandbox.
Cada notebook recebe um kernel novo que utiliza o mesmo executável Python que inicia
a ferramenta, independentemente do nome do kernel guardado no notebook.

A raiz do código-fonte pode ser esta cópia de trabalho ou uma cópia separada da revisão exata
da PR. Escolha um novo diretório de evidências **fora** dessa cópia de trabalho:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Utilize `--notebook` mais de uma vez para executar vários notebooks. Em alternativa, selecione
uma suite predefinida:

| Suite | Cobertura do código-fonte | PR relacionada |
|---|---|---|
| `nlp` | Sete notebooks de NLP com PyTorch, incluindo GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER com PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Introdução ao Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Embeddings com Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Estas suites identificam caminhos, não implementações aprovadas ou integradas. Um notebook
ausente da cópia de trabalho selecionada provoca uma falha explícita em vez de ser ignorado.
Aponte `--root` para a cópia de trabalho apropriada da PR analisada ao testar uma adição.
Mantenha o script de teste neste branch e execute-o sobre esse código-fonte separado:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` é um limite em segundos **por célula**, incluindo células de treino/descarregamento
. Um erro ou exceder o tempo limite faz com que o comando termine com um código diferente de zero e preserva o
notebook parcialmente executado. Os diretórios de evidências existentes nunca são substituídos.
As etiquetas de notebook, como `skip-execution` ou `raises-exception` não ocultam falhas.

## Utilizar os resultados de testes preliminares de forma responsável

Um teste preliminar executa apenas as primeiras células de código não vazias. Pode revelar rapidamente
um erro de importação ou de configuração, mas não demonstra que o treino,
a avaliação ou os exercícios posteriores funcionam.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

O relatório indica `smoke_passed`, nunca `passed`, mesmo que o notebook tenha menos células
do que o limite do teste preliminar. Uma execução completa nunca aceita `--max-cells`. Nenhum dos modos
reescreve modelos, reduz épocas ou substitui recursos indisponíveis sem aviso.

## Interpretar as evidências

Leia `report.json` juntamente com os notebooks executados em `notebooks/`.
Os relatórios incluem a revisão Git e o indicador de alterações não guardadas em commit, os hashes SHA-256 do código-fonte, o
executável/versão do Python, as versões dos pacotes instalados, a seed solicitada/dispositivo, as contagens
de células, o tempo decorrido, a consistência das dependências e os erros de execução.

A ferramenta limpa os resultados guardados antes da execução, exige que `pip check` seja bem-sucedido,
utiliza por predefinição definições de visibilidade do CUDA limitadas à CPU e define a seed do Python e de quaisquer
pacotes NumPy/PyTorch instalados antes de cada notebook. Utilize `--device auto` para manter a
visibilidade da GPU do seu ambiente e `--seed` para alterar a seed inicial. O código
do notebook pode sobrepor-se a essas definições; documente o seu comportamento. As seeds, por si só,
não garantem resultados idênticos entre diferentes equipamentos, versões de pacotes ou conjuntos de dados.

Para garantir a reprodutibilidade, utilize uma cópia de trabalho sem alterações e conserve a especificação
do ambiente compatível, bem como o inventário de versões. Um indicador de alterações é um aviso de que
o commit, por si só, não permite reproduzir o código-fonte: conserve também o patch analisado.
Os inventários de pacotes contêm nomes/versões, não URLs de registos privados.
Os resultados da execução e as mensagens de erro podem ainda conter informações sensíveis;
analise os artefactos antes de os partilhar.

Utilize estas verificações adicionais para as contribuições analisadas:

| Área | Evidências a examinar para além da execução bem-sucedida |
|---|---|
| Dependências de NLP | Versão suportada do Python, resolução de dependências sem conflitos, modelos efetivamente utilizados e quaisquer descarregamentos omitidos de vetores pré-treinados. Uma execução modificada ou parcial não é uma execução completa sem alterações. |
| DQN | Recompensas de treino/avaliação, número de episódios, seed e tempo de execução medido na CPU. Não infira convergência pela ausência de exceções. |
| NER | Tratamento consistente de etiquetas BIO inválidas/órfãs entre o descodificador de entidades e a avaliação; um pequeno exemplo explícito e pontuações ao nível das entidades num conjunto de avaliação reservado. |
| Lightning | Chamadas efetivas aos ciclos de treino, validação e teste; resultados do logger/geração de gráficos. `trainer.fit(...)` não exercita o ciclo de teste. |
| Gensim | Artigos compostos apenas por elementos desconhecidos, criação de lotes vazios e embeddings iniciais independentes para cada comparação. |

A ferramenta regista o que aconteceu; não certifica automaticamente estas
verificações científicas nem declara seguras combinações de pacotes não suportadas.

## Testar a ferramenta

Os testes da ferramenta executam pequenos notebooks gerados em repositórios Git temporários.
Testes adicionais da lógica das lições carregam definições reais dos notebooks de introdução
ao PyTorch e de algoritmos genéticos, utilizando substitutos leves de tensores
quando necessário. Precisam das dependências da ferramenta, mas não de pacotes de ML,
conjuntos de dados ou modelos descarregados.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Os testes abrangem a preservação do código-fonte, a seleção do interpretador/diretório de trabalho,
kernels novos, falhas visíveis de células e tempos limite, notebooks em falta,
relatórios explícitos de testes preliminares, conflitos de dependências e caminhos excluídos.
As verificações das lições abrangem atualizações de parâmetros/gradientes, retrocesso no problema das N rainhas e
o resultado dos modelos de segmentação do PyTorch. Para este último, leem o código-fonte
do notebook e verificam se os modelos devolvem pontuações em bruto, conforme esperado pela função de perda e
pelo limiar da máscara. Não demonstram a execução real do PyTorch nem
a convergência do treino.

Os testes de regressão das funções auxiliares de NLP e de NER exigem ainda o NumPy das dependências
da lição, mas não PyTorch, TensorFlow, conjuntos de dados ou modelos descarregados:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Estes carregam as funções auxiliares reais e as células de preparação/avaliação
do notebook. Substitutos leves das frameworks verificam perdas ponderadas por amostra, tokens
desconhecidos, divisões de frases reservadas para avaliação e máscaras de padding; a execução completa das frameworks
continua a ser uma etapa de validação separada.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->