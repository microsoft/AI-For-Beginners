# AGENTS.md

## Descrição geral do projeto

AI for Beginners é um currículo abrangente de 12 semanas e 24 aulas que aborda os fundamentos da Inteligência Artificial. Este repositório educativo inclui aulas práticas com Jupyter Notebooks, questionários e laboratórios práticos. O currículo abrange:

- IA simbólica com representação do conhecimento e sistemas especialistas
- Redes neuronais e aprendizagem profunda com TensorFlow e PyTorch
- Técnicas e arquiteturas de visão por computador
- Processamento de linguagem natural (NLP) incluindo transformers e BERT
- Tópicos especializados: algoritmos genéticos, aprendizagem por reforço, sistemas multiagente
- Ética da IA e princípios de IA responsável

**Tecnologias principais:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (para a aplicação de questionários)

**Arquitetura:** Repositório de conteúdos educativos com Jupyter Notebooks organizados por áreas temáticas, complementado por uma aplicação de questionários baseada em Vue.js e amplo suporte multilingue.

## Comandos de configuração

### Ambiente de desenvolvimento principal (Python/Jupyter)

O currículo foi concebido para ser utilizado com Python e Jupyter Notebooks. A abordagem recomendada é utilizar miniconda:

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### Alternativa: utilizar um devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Configuração da aplicação de questionários

A aplicação de questionários é uma aplicação Vue.js independente, localizada em `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Fluxo de trabalho de desenvolvimento

### Trabalhar com Jupyter Notebooks

1. **Desenvolvimento local:**
   - Ative o ambiente conda: `conda activate ai4beg`
   - Inicie o Jupyter: `jupyter notebook` ou `jupyter lab`
   - Aceda às pastas das aulas e abra os `.ipynb` ficheiros
   - Execute as células interativamente para acompanhar as aulas

2. **VS Code com a extensão Python:**
   - Abra o repositório no VS Code
   - Instale a extensão Python
   - O VS Code deteta e utiliza automaticamente o ambiente conda
   - Abra os `.ipynb` ficheiros diretamente no VS Code

3. **Desenvolvimento na nuvem:**
   - **GitHub Codespaces:** Clique em "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Utilize o emblema do Binder no README para abrir no browser
   - Nota: o Binder tem recursos limitados e algumas restrições de acesso à Web

### Suporte de GPU para aulas avançadas

As aulas mais avançadas beneficiam bastante da aceleração por GPU:

- **VM de Ciência de Dados do Azure:** Utilize VMs da série NC com suporte de GPU
- **Azure Machine Learning:** Utilize as funcionalidades de notebooks com computação por GPU
- **Google Colab:** Carregue os notebooks individualmente (tem suporte gratuito de GPU)

### Desenvolvimento da aplicação de questionários

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Instruções de teste

Este é um repositório educativo centrado em conteúdos de aprendizagem, e não em testes de software. Não existe um conjunto de testes tradicional.

### Abordagens de validação:

1. **Jupyter Notebooks:** Execute as células sequencialmente para verificar se os exemplos de código funcionam
2. **Testes da aplicação de questionários:** Testes manuais através do servidor de desenvolvimento
3. **Validação das traduções:** Verifique os conteúdos traduzidos na `translations/` pasta
4. **Lint da aplicação de questionários:** `npm run lint` em `etc/quiz-app/`

### Execução dos exemplos de código:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Estilo do código

### Estilo do código Python

- Convenções padrão de Python para código educativo
- Código claro e legível, privilegiando a aprendizagem em vez da otimização
- Comentários que explicam os conceitos principais
- Adequado para Jupyter Notebooks: sempre que possível, as células devem ser autónomas
- Não existem requisitos rigorosos de lint para o conteúdo das aulas

### JavaScript/Vue.js (Aplicação de questionários)

- Configuração do ESLint em `etc/quiz-app/eslint.config.js`
- Execute `npm run lint` para verificar problemas ou `npm run lint -- --fix` para aplicar correções
- Convenções da API Options do Vue 3 com Vite e Node.js 24 LTS
- Arquitetura baseada em componentes

### Organização dos ficheiros

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## Compilação e implementação

### Conteúdo Jupyter

Não é necessário qualquer processo de compilação — os Jupyter Notebooks são executados diretamente.

### Aplicação de questionários

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### Site de documentação

O repositório utiliza Docsify para a documentação:
- `index.html` serve de ponto de entrada
- Não é necessária compilação — é servido diretamente através do GitHub Pages
- Aceda em: https://microsoft.github.io/AI-For-Beginners/

## Diretrizes para contribuições

### Processo de pull request

1. **Formato do título:** Títulos claros e descritivos que expliquem a alteração
2. **Requisito do CLA:** O CLA da Microsoft tem de ser assinado (verificação automatizada)
3. **Diretrizes para o conteúdo:**
   - Mantenha o foco educativo e uma abordagem adequada a principiantes
   - Teste todos os exemplos de código nos notebooks
   - Certifique-se de que os notebooks são executados do princípio ao fim
   - Atualize as traduções quando modificar conteúdo em inglês
4. **Alterações à aplicação de questionários:** Execute `npm run lint` antes de confirmar as alterações

### Contribuições para traduções

- As traduções são automatizadas através do GitHub Actions, utilizando co-op-translator
- As traduções manuais devem ser colocadas em `translations/<language-code>/`
- As traduções da aplicação de questionários devem ser colocadas em `etc/quiz-app/src/assets/translations/`
- Idiomas suportados: mais de 40 idiomas (consulte a lista completa no README)

### Áreas de contribuição ativas

Consulte `etc/CONTRIBUTING.md` para conhecer as necessidades atuais:
- Secções sobre aprendizagem profunda por reforço
- Melhorias na deteção de objetos
- Exemplos de reconhecimento de entidades nomeadas
- Exemplos de treino de embeddings personalizados

## Configuração do ambiente

### Dependências necessárias

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### Variáveis de ambiente

Não são necessárias variáveis de ambiente especiais para a utilização básica.

Para implementações no Azure (aplicação de questionários):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (definido automaticamente pelo Azure)

## Depuração e resolução de problemas

### Problemas comuns

**Problema:** Falha ao criar o ambiente conda
- **Solução:** Atualize primeiro o conda: `conda update conda -y`
- Certifique-se de que existe espaço em disco suficiente (Recomendam-se 50 GB)

**Problema:** Kernel do Jupyter não encontrado
- **Solução:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problema:** GPU não detetada nos notebooks
- **Solução:** 
  - Verifique a instalação do CUDA: `nvidia-smi`
  - Verifique a GPU do PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Verifique a GPU do TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problema:** A aplicação de questionários não inicia
- **Solução:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problema:** O Binder excede o tempo limite ou bloqueia as transferências
- **Solução:** Utilize o GitHub Codespaces ou a configuração local para obter melhor acesso aos recursos

### Problemas de memória

Algumas aulas requerem bastante RAM (Recomendam-se 8 GB ou mais):
- Utilize VMs na nuvem para aulas que exigem muitos recursos
- Feche outras aplicações durante o treino de modelos
- Reduza o tamanho dos lotes nos notebooks se ficar sem memória

## Notas adicionais

### Para docentes

- Consulte `lessons/0-course-setup/for-teachers.md` para obter orientações de ensino
- As aulas são autónomas e podem ser lecionadas em sequência ou selecionadas individualmente
- Duração estimada: 12 semanas, com 2 aulas por semana

### Recursos na nuvem

- **Azure para estudantes:** Créditos gratuitos disponíveis para estudantes
- **Microsoft Learn:** Percursos de aprendizagem complementares referenciados ao longo do currículo
- **Binder:** Recursos gratuitos, mas limitados, e algumas restrições de rede

### Opções de execução de código

1. **Local (Recomendado):** Controlo total, melhor desempenho e suporte de GPU
2. **GitHub Codespaces:** VS Code na nuvem, adequado para acesso rápido
3. **Binder:** Jupyter no browser, gratuito mas limitado
4. **Notebooks do Azure ML:** Opção empresarial com suporte de GPU
5. **Google Colab:** Carregue os notebooks individualmente; está disponível um escalão gratuito com GPU

### Trabalhar com notebooks

- Os notebooks foram concebidos para serem executados célula a célula, para facilitar a aprendizagem
- Muitos notebooks transferem conjuntos de dados na primeira execução (a transferência pode demorar)
- Alguns modelos requerem uma GPU para que os tempos de treino sejam razoáveis
- Sempre que possível, utilizam-se modelos pré-treinados para reduzir os requisitos de computação

### Considerações sobre o desempenho

- As aulas mais avançadas de visão por computador (CNNs, GANs) beneficiam de GPU
- As aulas de NLP sobre transformers podem exigir bastante RAM
- O treino de raiz tem valor educativo, mas demora bastante tempo
- Os exemplos de aprendizagem por transferência minimizam o tempo de treino

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->