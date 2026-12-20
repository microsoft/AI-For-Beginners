# Guia de solução de problemas do AI-For-Beginners

Este guia ajuda você a resolver problemas comuns encontrados ao usar ou contribuir com o [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repositório. Cada problema inclui contexto, sintomas, explicações e soluções passo a passo.

---

## Sumário

- [Problemas gerais](#general-issues)
- [Problemas de instalação](#installation-issues)
- [Problemas de configuração](#configuration-issues)
- [Execução de notebooks](#running-notebooks)
- [Problemas de desempenho](#performance-problems)
- [Problemas com o site do livro didático](#textbook-website-problems)
- [Problemas ao contribuir](#contributing-issues)
- [Perguntas frequentes](#faq)
- [Como obter ajuda](#getting-help)

---

## Problemas gerais

### 1. O repositório não é clonado corretamente

**Contexto:** Clonar permite copiar o repositório para sua máquina.

**Sintomas:**
- Erro: `fatal: repository not found`
- Erro: `Permission denied (publickey)`

**Possíveis causas:**
- URL incorreta do repositório
- Permissões insuficientes
- Chaves SSH não configuradas

**Soluções:**
1. **Verifique a URL do repositório.**  
   Use a URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Mude para HTTPS se o SSH falhar.**  
   Se você vir `Permission denied (publickey)`, use o link HTTPS acima em vez do SSH.
3. **Configure as chaves SSH (opcional).**  
   Se quiser usar SSH, siga [o guia de SSH do GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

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
   Use Python 3.11 ou 3.12. Keras 3.15 e Transformers 5.27 precisam do Python 3.11 ou mais recente. As versões fixadas do NumPy 1.26, SciPy 1.13 e pandas 2.2.2 do curso não oferecem pacotes prontos para Python 3.13 ou mais recente, embora versões mais novas do TensorFlow sejam compatíveis.
   ```bash
   python --version
   ```

### 3. Jupyter não está instalado

**Contexto:** Os notebooks são um recurso essencial de aprendizagem.

**Sintomas:**
- Erro: `jupyter: command not found`
- Os notebooks não iniciam

**Possíveis causas:**
- Jupyter não instalado

**Soluções:**
1. **Instale o Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   ou, se estiver usando Anaconda:
   ```bash
   conda install notebook
   ```
2. **Inicie o Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Conflitos entre versões de dependências

**Contexto:** Os projetos podem apresentar problemas se as versões dos pacotes forem incompatíveis.

**Sintomas:**
- Erros ou avisos sobre versões incompatíveis

**Possíveis causas:**
- Pacotes Python antigos ou conflitantes

**Soluções:**
1. **Instale em um ambiente limpo.**  
   Exclua o ambiente virtual antigo/ambiente conda e crie um novo.
2. **Use as versões exatas.**  
   Sempre execute:
   ```bash
   pip install -r requirements.txt
   ```
   Se isso falhar, instale manualmente os pacotes ausentes conforme descrito no README.
3. **`No module named 'importlib_resources'` quando um notebook chama `tfds.load`.**
   `tensorflow-datasets` importa este pacote, mas o declara apenas para Python anterior à versão 3.9. Os requisitos atualizados do curso e do TensorFlow para NLP incluem esse pacote. Reinstale esses requisitos ou execute:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` quando você importa `tensorflow_datasets`.**
   Ambientes mais antigos do curso usavam TensorFlow 2.17, que mantinha o protobuf abaixo da versão 5 e entrava em conflito com os metadados de versões mais novas do TensorFlow Datasets. Crie um ambiente novo com os requisitos atualizados, em vez de atualizar apenas o protobuf. O TensorFlow agora permanece na versão 2.21 para corresponder à do Binder; os requisitos separados de NLP também mantêm `requirements.txt`, em vez de atualizar apenas o protobuf. O TensorFlow agora permanece na versão 2.21 para corresponder à do Binder; os requisitos separados de NLP também mantêm `tensorflow-text==2.21.1`na versão 2.21. Não atualize nenhum deles para a versão 2.22 separadamente. `tf-keras` na versão 2.21. Não atualize nenhum deles para a versão 2.22 separadamente.
5. **`ValueError: NoneType copy mode not allowed` ao salvar um modelo Keras.**
   O Keras 3.16 passa `copy=None` ao NumPy ao salvar pesos, mas o NumPy 1.26 do curso não aceita esse valor de argumento. Os requisitos fixam o Keras 3.15, que salva e recarrega modelos com o NumPy 1.26. Reinstale os requisitos atualizados em vez de alterar o NumPy em um ambiente existente do curso.

---

## Problemas de configuração

### 5. Variáveis de ambiente não definidas

**Contexto:** Alguns módulos podem exigir chaves, tokens ou configurações.

**Sintomas:**
- Erro: `KeyError` ou avisos sobre configurações ausentes

**Possíveis causas:**
- Variáveis de ambiente necessárias não definidas

**Soluções:**
1. **Verifique se há arquivos `.env.example` ou semelhantes.**
2. **Crie um arquivo `.env` e preencha os valores necessários.**
3. **Recarregue o terminal ou o IDE depois de definir as variáveis de ambiente.**

---

## Execução de notebooks

### 6. O notebook não abre ou não executa

**Contexto:** Os notebooks Jupyter precisam de configuração adequada.

**Sintomas:**
- O notebook não inicia
- O navegador não abre automaticamente

**Possíveis causas:**
- Jupyter não instalado
- Problemas na configuração do navegador

**Soluções:**
1. **Instale o Jupyter (consulte a seção Problemas de instalação acima).**
2. **Abra os notebooks manualmente.**
   - Copie a URL do terminal (por exemplo, `http://localhost:8888/?token=...`) e cole-a no navegador.

### 7. O kernel trava ou congela

**Contexto:** Os kernels dos notebooks podem travar devido a limites de recursos ou erros no código.

**Sintomas:**
- O kernel para ou reinicia repetidamente
- Erros de falta de memória

**Possíveis causas:**
- Conjuntos de dados grandes
- Código ou pacotes incompatíveis

**Soluções:**
1. **Reinicie o kernel.**  
   Use o botão "Reiniciar kernel" no Jupyter.
2. **Verifique o uso de memória.**  
   Feche os aplicativos que não estiver usando.
3. **Execute notebooks em plataformas na nuvem.**  
   Use os notebooks do [Google Colab](https://colab.research.google.com/) ou os [Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Problemas de desempenho

### 8. Os notebooks estão lentos

**Contexto:** Algumas tarefas de IA exigem bastante memória e capacidade de processamento.

**Sintomas:**
- Execução lenta
- A ventoinha do laptop funciona em alta rotação

**Possíveis causas:**
- Conjuntos de dados ou modelos grandes
- Recursos limitados do sistema

**Soluções:**
1. **Use uma plataforma na nuvem.**
   - Envie o notebook para o Colab ou execute-o nos notebooks do Azure Machine Learning.
2. **Reduza o tamanho do conjunto de dados.**
   - Use dados de amostra para praticar.
3. **Feche programas desnecessários.**
   - Libere memória RAM do sistema.

### 9. Um notebook do TensorFlow parece travado em uma convolução

**Contexto:** O TensorFlow pode usar a biblioteca oneDNN da Intel para acelerar algumas operações na CPU. Ela vem ativada por padrão, e o TensorFlow imprime uma linha que começa com `oneDNN custom operations are on` ao iniciar.

**Sintomas:**
- Uma célula que executa uma rede convolucional na CPU, por exemplo, a primeira previsão do VGG16 no `AdversarialCat_TF` notebook da aula sobre aprendizado por transferência, demora muitos minutos enquanto um ou dois núcleos da CPU ficam ocupados
- A mesma célula termina em segundos em outro computador

**Possíveis causas:**
- No único computador Windows em que medimos isso, o TensorFlow 2.22.0 levou 281 segundos para fazer a primeira previsão do VGG16 com a configuração padrão e 0,5 segundo com o oneDNN desativado. Não sabemos quais processadores e versões do TensorFlow são afetados; portanto, considere isso uma opção a testar, não uma regra.
- Uma primeira importação lenta ou um modelo que ainda está sendo baixado. Esse é outro problema: primeiro, aguarde o fim do download.

**Soluções:**
1. **Interrompa o notebook e reinicie o kernel.**
2. **Desative o oneDNN antes de importar o TensorFlow.** Coloque estas linhas na primeira célula, antes da primeira `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Se o TensorFlow já tiver sido importado neste kernel, reinicie-o primeiro, pois a configuração é lida apenas uma vez.
3. **Não altere nada se seus notebooks estiverem executando na velocidade normal.** As duas configurações executam os cálculos em uma ordem diferente; por isso, os números exibidos podem variar um pouco.

---

## Problemas com o site do livro didático

### 10. Um capítulo não carrega

**Contexto:** O livro didático on-line apresenta aulas e capítulos.

**Sintomas:**
- Um capítulo (por exemplo, Transformers/BERT) está ausente ou não abre

**Problema conhecido:**  
- [Problema #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “18 Transformers. BERT. não pode ser aberto no site do livro didático.” Causado por um erro no nome do arquivo (`READMEtransformers.md` em vez de `README.md`).

**Soluções:**
1. **Verifique se há erros na renomeação de arquivos.**  
   Se você contribui com o projeto, verifique se os arquivos dos capítulos têm o nome `README.md`.
2. **Relate arquivos ausentes.**  
   Abra uma issue no GitHub com o nome do capítulo e os detalhes do erro.

---

## Problemas ao contribuir

### 11. PR não aceita ou as compilações falham

**Contexto:** As contribuições precisam passar nos testes e seguir as diretrizes.

**Sintomas:**
- Pull request rejeitada
- Erros no pipeline de/CI/CD

**Possíveis causas:**
- Testes com falha
- Padrões de código não seguidos

**Soluções:**
1. **Leia as diretrizes de contribuição.**
   - Siga as diretrizes do repositório em [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Execute os testes localmente antes de enviar as alterações.**
3. **Verifique as regras de lint ou os requisitos de formatação.**

---

## Perguntas frequentes

### Onde posso encontrar ajuda para módulos específicos?
- Cada módulo geralmente tem seu próprio README. Comece por ele para obter dicas de configuração e uso.

### Como faço para relatar um bug ou solicitar um recurso?
- [Abra uma issue no GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) com uma descrição clara e etapas para reproduzir o problema.

### Posso pedir ajuda se meu problema não estiver listado?
- Sim! Primeiro, pesquise nas issues existentes. Se não encontrar seu problema, crie uma nova issue.

---

## Como obter ajuda

- **Consulte as issues:** [Issues do GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Faça perguntas:** Use as discussões do GitHub ou abra uma issue.
- **Comunidade:** Consulte os links do repositório para opções de/chat/fórum.

---

_Última atualização: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->