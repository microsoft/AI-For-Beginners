# AGENTS.md

## Visão geral do projeto

AI for Beginners é um currículo abrangente de 12 semanas e 24 aulas que aborda os fundamentos da Inteligência Artificial. Este repositório educacional inclui aulas práticas com Jupyter Notebooks, questionários e atividades práticas. O currículo aborda:

- IA simbólica com representação do conhecimento e sistemas especialistas
- Redes neurais e aprendizado profundo com TensorFlow e PyTorch
- Técnicas e arquiteturas de visão computacional
- Processamento de linguagem natural (PLN) incluindo transformers e BERT
- Tópicos especializados: algoritmos genéticos, aprendizado por reforço, sistemas multiagentes
- Ética em IA e princípios de IA responsável

**Principais tecnologias:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (para o aplicativo de questionários)

**Arquitetura:** Repositório de conteúdo educacional com Jupyter Notebooks organizados por áreas temáticas, complementado por um aplicativo de questionários baseado em Vue.js e amplo suporte a vários idiomas.

## Comandos de configuração

### Ambiente de desenvolvimento principal (Python/Jupyter)

O currículo foi projetado para ser executado com Python e Jupyter Notebooks. A abordagem recomendada é usar miniconda:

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

### Alternativa: usando devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Configuração do aplicativo de questionários

O aplicativo de questionários é um aplicativo Vue.js separado, localizado em `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Fluxo de trabalho de desenvolvimento

### Trabalhando com Jupyter Notebooks

1. **Desenvolvimento local:**
   - Ative o ambiente conda: `conda activate ai4beg`
   - Inicie o Jupyter: `jupyter notebook` ou `jupyter lab`
   - Acesse as pastas das aulas e abra os `.ipynb` arquivos
   - Execute as células interativamente para acompanhar as aulas

2. **VS Code com a extensão Python:**
   - Abra o repositório no VS Code
   - Instale a extensão Python
   - O VS Code detecta e usa automaticamente o ambiente conda
   - Abra os `.ipynb` arquivos diretamente no VS Code

3. **Desenvolvimento na nuvem:**
   - **GitHub Codespaces:** Clique em "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Use o selo do Binder no README para iniciar no navegador
   - Observação: o Binder tem recursos limitados e algumas restrições de acesso à web

### Suporte a GPU para aulas avançadas

As aulas mais avançadas se beneficiam significativamente da aceleração por GPU:

- **Azure Data Science VM:** Use VMs da série NC com suporte a GPU
- **Azure Machine Learning:** Use os recursos de notebook com computação por GPU
- **Google Colab:** Faça upload dos notebooks individualmente (tem suporte gratuito a GPU)

### Desenvolvimento do aplicativo de questionários

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Instruções de teste

Este é um repositório educacional voltado ao aprendizado, não ao teste de software. Não há uma suíte de testes tradicional.

### Abordagens de validação:

1. **Jupyter Notebooks:** Execute as células em sequência para verificar se os exemplos de código funcionam
2. **Testes do aplicativo de questionários:** Testes manuais usando o servidor de desenvolvimento
3. **Validação das traduções:** Confira o conteúdo traduzido na `translations/` pasta
4. **Lint do aplicativo de questionários:** `npm run lint` em `etc/quiz-app/`

### Execução dos exemplos de código:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Estilo de código

### Estilo de código Python

- Convenções padrão de Python para código educacional
- Código claro e legível, priorizando o aprendizado em vez da otimização
- Comentários que explicam conceitos importantes
- Compatível com Jupyter Notebook: sempre que possível, as células devem ser autocontidas
- Não há requisitos rigorosos de lint para o conteúdo das aulas

### JavaScript/Vue.js (Aplicativo de questionários)

- Configuração do ESLint em `etc/quiz-app/eslint.config.js`
- Execute `npm run lint` para verificar problemas ou `npm run lint -- --fix` para aplicar correções
- Convenções da API de Opções do Vue 3 com Vite e Node.js 24 LTS
- Arquitetura baseada em componentes

### Organização de arquivos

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

## Compilação e implantação

### Conteúdo do Jupyter

Não é necessário um processo de compilação: os Jupyter Notebooks são executados diretamente.

### Aplicativo de questionários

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

O repositório usa o Docsify para a documentação:
- `index.html` serve como ponto de entrada
- Não é necessário compilar: o conteúdo é servido diretamente pelo GitHub Pages
- Acesse em: https://microsoft.github.io/AI-For-Beginners/

## Diretrizes de contribuição

### Processo de pull request

1. **Formato do título:** Títulos claros e descritivos que descrevam a alteração
2. **Requisito do CLA:** O CLA da Microsoft deve ser assinado (verificação automatizada)
3. **Diretrizes de conteúdo:**
   - Mantenha o foco educacional e uma abordagem acessível para iniciantes
   - Teste todos os exemplos de código nos notebooks
   - Garanta que os notebooks sejam executados do início ao fim
   - Atualize as traduções se modificar o conteúdo em inglês
4. **Alterações no aplicativo de questionários:** Execute `npm run lint` antes de fazer o commit

### Contribuições de tradução

- As traduções são automatizadas pelo GitHub Actions usando o co-op-translator
- As traduções manuais devem ser colocadas em `translations/<language-code>/`
- As traduções do questionário ficam em `etc/quiz-app/src/assets/translations/`
- Idiomas compatíveis: mais de 40 idiomas (consulte a lista completa no README)

### Áreas ativas de contribuição

Consulte `etc/CONTRIBUTING.md` para ver as necessidades atuais:
- Seções sobre aprendizado profundo por reforço
- Melhorias na detecção de objetos
- Exemplos de reconhecimento de entidades nomeadas
- Exemplos de treinamento de embeddings personalizados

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

Não são necessárias variáveis de ambiente especiais para o uso básico.

Para implantações no Azure (aplicativo de questionários):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (definido automaticamente pelo Azure)

## Depuração e solução de problemas

### Problemas comuns

**Problema:** Falha ao criar o ambiente conda
- **Solução:** Atualize o conda primeiro: `conda update conda -y`
- Verifique se há espaço suficiente em disco (Recomendamos 50 GB)

**Problema:** Kernel do Jupyter não encontrado
- **Solução:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problema:** GPU não detectada nos notebooks
- **Solução:** 
  - Verifique a instalação do CUDA: `nvidia-smi`
  - Verifique a GPU do PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Verifique a GPU do TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problema:** O aplicativo de questionários não inicia
- **Solução:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problema:** O Binder expira ou bloqueia downloads
- **Solução:** Use o GitHub Codespaces ou uma configuração local para ter melhor acesso a recursos

### Problemas de memória

Algumas aulas exigem bastante RAM (Recomendamos 8 GB ou mais):
- Use VMs na nuvem para aulas que exigem muitos recursos
- Feche outros aplicativos ao treinar modelos
- Reduza o tamanho dos lotes nos notebooks se a memória estiver acabando

## Observações adicionais

### Para instrutores do curso

- Consulte `lessons/0-course-setup/for-teachers.md` para obter orientações de ensino
- As aulas são autocontidas e podem ser ensinadas em sequência ou selecionadas individualmente
- Tempo estimado: 12 semanas, com 2 aulas por semana

### Recursos na nuvem

- **Azure para Estudantes:** Créditos gratuitos disponíveis para estudantes
- **Microsoft Learn:** Trilhas de aprendizado complementares vinculadas ao longo do material
- **Binder:** Gratuito, mas com recursos limitados e algumas restrições de rede

### Opções de execução de código

1. **Local (Recomendado):** Controle total, melhor desempenho e suporte a GPU
2. **GitHub Codespaces:** VS Code na nuvem, bom para acesso rápido
3. **Binder:** Jupyter no navegador, gratuito, mas limitado
4. **Azure ML Notebooks:** Opção empresarial com suporte a GPU
5. **Google Colab:** Faça upload dos notebooks individualmente; há uma opção gratuita com GPU

### Trabalhando com notebooks

- Os notebooks foram projetados para serem executados célula por célula durante o aprendizado
- Muitos notebooks baixam conjuntos de dados na primeira execução (isso pode levar algum tempo)
- Alguns modelos exigem uma GPU para que o treinamento seja concluído em um tempo razoável
- Sempre que possível, são usados modelos pré-treinados para reduzir os requisitos computacionais

### Considerações sobre desempenho

- As aulas mais avançadas de visão computacional (CNNs, GANs) se beneficiam de GPU
- As aulas de PLN sobre transformers podem exigir bastante RAM
- Treinar do zero é educativo, mas demorado
- Os exemplos de aprendizado por transferência reduzem o tempo de treinamento

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->