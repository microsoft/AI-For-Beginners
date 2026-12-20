# Guia de resolução de problemas de AI-For-Beginners

Este guia ajuda a resolver problemas comuns encontrados ao utilizar ou contribuir para o [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repositório. Cada problema inclui contexto, sintomas, explicações e soluções passo a passo.

---

## Índice

- [Problemas gerais](#general-issues)
- [Problemas de instalação](#installation-issues)
- [Problemas de configuração](#configuration-issues)
- [Execução de notebooks](#running-notebooks)
- [Problemas de desempenho](#performance-problems)
- [Problemas com o site do manual](#textbook-website-problems)
- [Problemas ao contribuir](#contributing-issues)
- [Perguntas frequentes](#faq)
- [Obter ajuda](#getting-help)

---

## Problemas gerais

### 1. O repositório não é clonado corretamente

**Contexto:** Clonar permite copiar o repositório para o seu computador.

**Sintomas:**
- Erro: `fatal: repository not found`
- Erro: `Permission denied (publickey)`

**Possíveis causas:**
- URL incorreto do repositório
- Permissões insuficientes
- Chaves SSH não configuradas

**Soluções:**
1. **Verifique o URL do repositório.**  
   Utilize o URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Mude para HTTPS se o SSH falhar.**  
   Se vir `Permission denied (publickey)`, utilize antes a ligação HTTPS acima em vez de SSH.
3. **Configure as chaves SSH (opcional).**  
   Se quiser utilizar SSH, siga [o guia SSH do GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Problemas de instalação

### 2. Problemas com o ambiente Python

**Contexto:** O repositório depende do Python e de várias bibliotecas.

**Sintomas:**
- Erro: `ModuleNotFoundError: No module named '<package>'`
- Erros de importação ao executar scripts ou notebooks

**Possíveis causas:**
- Dependências não instaladas
- Versão incorreta do Python

**Soluções:**
1. **Configure um ambiente virtual.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Instale as dependências.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Verifique a versão do Python.**  
   Utilize Python 3.11 ou 3.12. Keras 3.15 e Transformers 5.27 necessitam do Python 3.11 ou posterior. As versões fixadas no curso — NumPy 1.26, SciPy 1.13 e pandas 2.2.2 — não disponibilizam pacotes pré-compilados para Python 3.13 ou posterior, apesar de as versões mais recentes do TensorFlow serem compatíveis.
   ```bash
   python --version
   ```

### 3. Jupyter não está instalado

**Contexto:** Os notebooks são um recurso de aprendizagem essencial.

**Sintomas:**
- Erro: `jupyter: command not found`
- Os notebooks não são iniciados

**Possíveis causas:**
- Jupyter não está instalado

**Soluções:**
1. **Instale o Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   ou, se estiver a utilizar o Anaconda:
   ```bash
   conda install notebook
   ```
2. **Inicie o Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Conflitos entre versões de dependências

**Contexto:** Os projetos podem deixar de funcionar se as versões dos pacotes forem incompatíveis.

**Sintomas:**
- Erros ou avisos sobre versões incompatíveis

**Possíveis causas:**
- Pacotes Python antigos ou em conflito

**Soluções:**
1. **Instale num ambiente limpo.**  
   Elimine o ambiente virtual antigo/o ambiente conda e crie um novo.
2. **Utilize versões exatas.**  
   Execute sempre:
   ```bash
   pip install -r requirements.txt
   ```
   Se isto falhar, instale manualmente os pacotes em falta conforme descrito no README.
3. **`No module named 'importlib_resources'` quando um notebook utiliza `tfds.load`.**
   `tensorflow-datasets` importa este pacote, mas declara-o apenas para versões do Python anteriores à 3.9. Os requisitos atualizados do curso e do TensorFlow para NLP incluem ambos este pacote. Reinstale esses requisitos ou execute:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` quando importar `tensorflow_datasets`.**
   Os ambientes mais antigos do curso utilizavam TensorFlow 2.17, que mantinha protobuf abaixo da versão 5 e entrava em conflito com os metadados mais recentes do TensorFlow Datasets. Crie um ambiente novo com o ficheiro de requisitos atualizado `requirements.txt`, em vez de atualizar apenas protobuf. O TensorFlow mantém-se agora na versão 2.21 para corresponder à versão do Binder `tensorflow-text==2.21.1`; os requisitos separados de NLP também mantêm `tf-keras` na versão 2.21. Não atualize apenas um destes para a versão 2.22.
5. **`ValueError: NoneType copy mode not allowed` ao guardar um modelo Keras.**
   Keras 3.16 passa `copy=None` ao NumPy ao guardar pesos, mas o NumPy 1.26 usado no curso não suporta esse valor do argumento. Os requisitos fixam a versão do Keras em 3.15, que guarda e volta a carregar modelos com o NumPy 1.26. Reinstale os requisitos atualizados em vez de alterar o NumPy num ambiente do curso existente.

---

## Problemas de configuração

### 5. Variáveis de ambiente não definidas

**Contexto:** Alguns módulos podem necessitar de chaves, tokens ou definições de configuração.

**Sintomas:**
- Erro: `KeyError` ou avisos sobre configurações em falta

**Possíveis causas:**
- Variáveis de ambiente necessárias não definidas

**Soluções:**
1. **Verifique se existem ficheiros `.env.example` ou semelhantes.**
2. **Crie um ficheiro `.env` e preencha os valores necessários.**
3. **Volte a carregar o terminal ou o IDE depois de definir as variáveis de ambiente.**

---

## Execução de notebooks

### 6. O notebook não abre ou não é executado

**Contexto:** Os notebooks Jupyter necessitam de uma configuração adequada.

**Sintomas:**
- O notebook não é iniciado
- O navegador não abre automaticamente

**Possíveis causas:**
- Jupyter não está instalado
- Problemas de configuração do navegador

**Soluções:**
1. **Instale o Jupyter (consulte acima a secção Problemas de instalação).**
2. **Abra os notebooks manualmente.**
   - Copie o URL do terminal (por exemplo, `http://localhost:8888/?token=...`) e cole-o no navegador.

### 7. O kernel falha ou bloqueia

**Contexto:** Os kernels dos notebooks podem falhar devido a limitações de recursos ou a erros no código.

**Sintomas:**
- O kernel termina ou reinicia repetidamente
- Erros de falta de memória

**Possíveis causas:**
- Conjuntos de dados grandes
- Código ou pacotes incompatíveis

**Soluções:**
1. **Reinicie o kernel.**  
   Utilize o botão "Restart Kernel" no Jupyter.
2. **Verifique a utilização da memória.**  
   Feche as aplicações que não está a utilizar.
3. **Execute notebooks em plataformas na nuvem.**  
   Utilize [Google Colab](https://colab.research.google.com/) ou [notebooks no Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Problemas de desempenho

### 8. Os notebooks são executados lentamente

**Contexto:** Algumas tarefas de IA necessitam de bastante memória e capacidade de processamento.

**Sintomas:**
- Execução lenta
- A ventoinha do portátil funciona ruidosamente

**Possíveis causas:**
- Conjuntos de dados ou modelos grandes
- Recursos do sistema limitados

**Soluções:**
1. **Utilize uma plataforma na nuvem.**
   - Carregue o notebook para o Colab ou execute-o nos notebooks do Azure Machine Learning.
2. **Reduza o tamanho do conjunto de dados.**
   - Utilize dados de amostra para praticar.
3. **Feche os programas desnecessários.**
   - Liberte memória RAM do sistema.

### 9. Um notebook do TensorFlow parece estar bloqueado numa convolução

**Contexto:** O TensorFlow pode utilizar a biblioteca oneDNN da Intel para acelerar algumas operações num CPU. Está ativada por predefinição, e o TensorFlow apresenta uma linha que começa por `oneDNN custom operations are on` ao iniciar.

**Sintomas:**
- Uma célula que executa uma rede convolucional no CPU, por exemplo, a primeira previsão do VGG16 no notebook `AdversarialCat_TF` da lição sobre aprendizagem por transferência, demora muitos minutos, com um ou dois núcleos do CPU ocupados
- A mesma célula termina em segundos noutro computador

**Possíveis causas:**
- No único computador Windows em que medimos esta situação, o TensorFlow 2.22.0 demorou 281 segundos a fazer a primeira previsão do VGG16 com a predefinição e 0,5 segundos com o oneDNN desativado. Não sabemos que processadores e versões do TensorFlow são afetados; por isso, experimente esta solução, mas não a considere uma regra.
- Uma primeira importação lenta ou um modelo que ainda está a ser transferido. Trata-se de um problema diferente: aguarde primeiro que a transferência termine.

**Soluções:**
1. **Pare o notebook e reinicie o kernel.**
2. **Desative o oneDNN antes de importar o TensorFlow.** Coloque estas linhas na primeira célula, antes da primeira `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Se o TensorFlow já tiver sido importado neste kernel, reinicie-o primeiro, pois a definição só é lida uma vez.
3. **Não altere nada se os seus notebooks forem executados à velocidade normal.** As duas definições executam os cálculos por uma ordem diferente, pelo que os valores apresentados podem variar ligeiramente.

---

## Problemas com o site do manual

### 10. O capítulo não carrega

**Contexto:** O manual online apresenta aulas e capítulos.

**Sintomas:**
- Um capítulo (por exemplo, Transformers/BERT) está em falta ou não abre

**Problema conhecido:**  
- [Problema #303](https://github.com/microsoft/AI-For-Beginners/issues/303): «18 Transformers. BERT. não pode ser aberto no site do manual.» Causado por um erro no nome do ficheiro (`READMEtransformers.md` em vez de `README.md`).

**Soluções:**
1. **Verifique se há erros na alteração dos nomes dos ficheiros.**  
   Se contribuir para o projeto, certifique-se de que os ficheiros dos capítulos têm o nome `README.md`.
2. **Comunique ficheiros em falta.**  
   Abra um issue no GitHub com o nome do capítulo e os detalhes do erro.

---

## Problemas ao contribuir

### 11. O PR não é aceite ou as compilações falham

**Contexto:** As contribuições têm de passar nos testes e seguir as diretrizes.

**Sintomas:**
- Pedido de pull rejeitado
- Erros no pipeline de CI//CD

**Possíveis causas:**
- Testes que falham
- Incumprimento das normas de programação

**Soluções:**
1. **Leia as diretrizes para contribuir.**
   - Siga as instruções do repositório em [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Execute os testes localmente antes de enviar as alterações.**
3. **Verifique as regras de lint ou os requisitos de formatação.**

---

## Perguntas frequentes

### Onde posso encontrar ajuda para módulos específicos?
- Cada módulo costuma ter o seu próprio README. Comece por aí para obter dicas de configuração e utilização.

### Como posso comunicar um erro ou pedir uma funcionalidade?
- [Abra um issue no GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) com uma descrição clara e os passos para reproduzir o problema.

### Posso pedir ajuda se o meu problema não estiver listado?
- Sim! Pesquise primeiro os issues existentes e, se não encontrar o seu problema, crie um novo issue.

---

## Obter ajuda

- **Consulte os issues:** [Issues do GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Faça perguntas:** Utilize as Discussões do GitHub ou abra um issue.
- **Comunidade:** Consulte as ligações do repositório para opções de chat/e fóruns.

---

_Última atualização: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->