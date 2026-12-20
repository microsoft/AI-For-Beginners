# Execução reproduzível de notebooks

Este executor ajuda os colaboradores a mostrar quais células do notebook realmente foram executadas, usando
qual revisão do código-fonte e ambiente Python. Ele salva cópias dos notebooks executados
e um relatório JSON sem substituir os notebooks de origem.

Uma execução bem-sucedida não comprova a qualidade do modelo. Analise os objetivos
de aprendizagem, o método de avaliação e os resultados medidos, além do
relatório de execução. As pastas de tradução são sempre excluídas.

## Prepare um ambiente isolado

Use a versão do Python compatível com a lição que você está analisando. Um ambiente
virtual mantém seus pacotes separados dos de outras lições e do Python
do sistema. Instale primeiro as dependências compatíveis da lição e depois as ferramentas
do ambiente de testes desta pasta.

Por exemplo, na raiz do repositório, no PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Use a fonte de pacotes ou o wrapper de roteamento aprovado pela sua organização para as instalações.
Não coloque URLs ou credenciais de repositórios internos de pacotes em arquivos de requisitos.
O executor não instala pacotes nem baixa o código do PR para você.

As ferramentas do ambiente de testes não incluem PyTorch, TensorFlow, conjuntos de dados ou pesos de modelos.
Use um ambiente separado para cada conjunto incompatível de dependências. Não misture
os ambientes das lições de TensorFlow e PyTorch apenas para executar todas as suítes em um
único comando.

## Execute um notebook completo

Primeiro, analise o código do notebook: sua execução pode baixar dados, criar arquivos no
diretório da lição e acessar seu ambiente. O executor não é uma sandbox.
Cada notebook recebe um kernel novo, usando o mesmo executável Python que inicia
o executor, independentemente do nome do kernel salvo no notebook.

A raiz do código-fonte pode ser este checkout ou um checkout separado da revisão exata
do PR. Escolha um novo diretório de evidências **fora** desse checkout:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Use `--notebook` mais de uma vez para executar vários notebooks. Como alternativa, selecione
uma suíte predefinida:

| Suíte | Cobertura do código-fonte | PR relacionado |
|---|---|---|
| `nlp` | Sete notebooks de NLP com PyTorch, incluindo GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER com PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Introdução ao Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Embeddings com Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Essas suítes identificam caminhos, não implementações aprovadas ou mescladas. Um notebook
ausente do checkout selecionado gera uma falha explícita em vez de ser ignorado.
Aponte `--root` para o checkout apropriado e revisado do PR ao testar uma adição.
Mantenha o script do ambiente de testes nesta branch e execute-o usando esse código-fonte separado:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` é um limite em segundos **por célula**, incluindo células de treinamento/download
. Um erro ou tempo limite faz o comando terminar com código diferente de zero e preserva o
notebook parcialmente executado. Diretórios de evidências existentes nunca são sobrescritos.
Tags de notebook como `skip-execution` ou `raises-exception` não ocultam falhas.

## Use os resultados de testes de fumaça com honestidade

Um teste de fumaça executa apenas as primeiras células de código não vazias. Ele pode revelar rapidamente
um erro de importação ou configuração, mas não comprova que o treinamento,
a avaliação ou os exercícios posteriores funcionam.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

O relatório indica `smoke_passed`, nunca `passed`, mesmo que o notebook tenha menos células
do que o limite do teste de fumaça. Uma execução completa nunca aceita `--max-cells`. Nenhum dos modos
reescreve modelos, reduz épocas ou substitui recursos indisponíveis silenciosamente.

## Interprete as evidências

Leia `report.json` junto com os notebooks executados em `notebooks/`.
Os relatórios incluem a revisão Git e o indicador de alterações não salvas no commit, hashes SHA-256 do código-fonte,
executável/versão do Python, versões dos pacotes instalados, semente/dispositivo solicitados, contagem de
células, tempo decorrido, consistência das dependências e erros de execução.

O executor limpa as saídas salvas antes da execução, exige que `pip check` seja bem-sucedido,
usa configurações CUDA que tornam apenas a CPU visível por padrão e define sementes para o Python e quaisquer
pacotes NumPy/PyTorch instalados antes de cada notebook. Use `--device auto` para manter a
visibilidade da GPU no seu ambiente e `--seed` para alterar a semente inicial. O código do notebook
pode sobrescrever essas configurações; documente seu comportamento. Sementes aleatórias, por si só,
não garantem resultados idênticos entre diferentes hardwares, versões de pacotes ou conjuntos de dados.

Para garantir a reprodutibilidade, use um checkout sem alterações e mantenha a especificação
do ambiente compatível, além do inventário de versões. O indicador de alterações avisa que
o commit sozinho não pode reproduzir o código-fonte: preserve também o patch revisado.
Os inventários de pacotes contêm nomes/versões, e não URLs de registros privados.
As saídas executadas e mensagens de erro ainda podem conter informações sensíveis;
revise os artefatos antes de compartilhá-los.

Use estas verificações adicionais para as contribuições revisadas:

| Área | Evidências a inspecionar além da execução bem-sucedida |
|---|---|
| Dependências de NLP | Versão compatível do Python, resolução de dependências sem conflitos, modelos efetivamente usados e eventuais downloads de vetores pré-treinados omitidos. Uma execução modificada ou parcial não é uma execução completa sem alterações. |
| DQN | Recompensas de treinamento/avaliação, número de episódios, semente e tempo de execução medido na CPU. Não infira convergência pela ausência de exceções. |
| NER | Tratamento consistente de tags BIO inválidas/órfãs entre o decodificador de entidades e a avaliação; um pequeno exemplo explícito e pontuações no nível de entidade em dados reservados para avaliação. |
| Lightning | Chamadas efetivas aos loops de treinamento, validação e teste; saída do logger/dos gráficos. `trainer.fit(...)` não exercita o loop de teste. |
| Gensim | Artigos contendo apenas elementos desconhecidos, formação de lotes vazios e embeddings iniciais independentes para cada comparação. |

O executor registra o que aconteceu; ele não certifica automaticamente essas
verificações científicas nem declara seguras combinações de pacotes sem suporte.

## Teste o ambiente de testes

Os testes do executor executam pequenos notebooks gerados em repositórios Git temporários.
Testes adicionais da lógica das lições carregam definições reais dos notebooks de introdução
ao PyTorch e de algoritmos genéticos, usando substitutos leves de tensores
quando necessário. Eles precisam das dependências do ambiente de testes, mas não de pacotes de ML,
conjuntos de dados ou downloads de modelos.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Os testes abrangem a preservação do código-fonte, a seleção do interpretador/diretório de trabalho,
kernels novos, falhas e tempos limites visíveis nas células, notebooks ausentes,
relatórios explícitos de testes de fumaça, conflitos de dependências e caminhos excluídos.
As verificações das lições abrangem atualizações de parâmetros/gradientes, backtracking no problema das N rainhas e
a saída dos modelos de segmentação do PyTorch. Para esta última, elas leem o código-fonte do
notebook e verificam se os modelos retornam pontuações brutas, conforme esperado pela função de perda e
pelo limiar da máscara. Elas não comprovam a execução real do PyTorch nem a
convergência do treinamento.

Os testes de regressão dos auxiliares de NLP e de NER também exigem o NumPy das dependências
da lição, mas não PyTorch, TensorFlow, conjuntos de dados ou downloads de modelos:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Eles carregam as funções auxiliares reais e as células de preparação/avaliação
do notebook. Substitutos leves dos frameworks verificam perdas ponderadas por amostra, tokens
desconhecidos, divisão de frases reservadas para avaliação e máscaras de preenchimento; a execução completa dos frameworks
continua sendo uma etapa separada de validação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->