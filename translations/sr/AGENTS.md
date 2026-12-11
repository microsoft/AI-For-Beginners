# AGENTS.md

## Преглед пројекта

AI for Beginners је свеобухватан наставни план и програм који траје 12 недеља и обухвата 24 лекције о основама вештачке интелигенције. Ово образовно спремиште садржи практичне лекције помоћу Jupyter Notebooks, квизове и практичне лабораторијске вежбе. Наставни план обухвата:

- Симболичку вештачку интелигенцију са представљањем знања и експертским системима
- Неуронске мреже и дубоко учење уз TensorFlow и PyTorch
- Технике и архитектуре рачунарског вида
- Обраду природног језика (NLP) укључујући трансформере и BERT
- Специјализоване теме: генетички алгоритми, учење поткрепљивањем, вишеструки агенти
- Етику вештачке интелигенције и принципе одговорне вештачке интелигенције

**Кључне технологије:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (за апликацију за квизове)

**Архитектура:** Спремиште образовног садржаја са Jupyter Notebooks организованим по тематским областима, допуњено апликацијом за квизове заснованом на Vue.js-у и широком подршком за више језика.

## Команде за подешавање

### Примарно развојно окружење (Python/Jupyter)

Наставни план је осмишљен за рад са програмским језиком Python и Jupyter Notebooks. Препоручује се употреба miniconda-е:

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

### Алтернатива: коришћење devcontainer-а

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Подешавање апликације за квизове

Апликација за квизове је засебна Vue.js апликација смештена у `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Ток развоја

### Рад са Jupyter Notebooks

1. **Локални развој:**
   - Активирајте conda окружење: `conda activate ai4beg`
   - Покрените Jupyter: `jupyter notebook` или `jupyter lab`
   - Идите у фасцикле са лекцијама и отворите `.ipynb` датотеке
   - Покрећите ћелије интерактивно да бисте пратили лекције

2. **VS Code са Python екстензијом:**
   - Отворите спремиште у VS Code-у
   - Инсталирајте Python екстензију
   - VS Code аутоматски препознаје conda окружење и користи га
   - Отворите `.ipynb` датотеке директно у VS Code-у

3. **Развој у облаку:**
   - **GitHub Codespaces:** Кликните на „Code“ → „Codespaces“ → „Create codespace on main“
   - **Binder:** Употребите Binder значку у README-у да бисте покренули окружење у прегледачу
   - Напомена: Binder има ограничене ресурсе и нека ограничења приступа вебу

### Подршка за GPU у напредним лекцијама

Касније лекције имају значајну корист од убрзања помоћу GPU-а:

- **Azure Data Science VM:** Користите виртуелне машине серије NC са подршком за GPU
- **Azure Machine Learning:** Користите функционалности за бележнице уз рачунарске ресурсе GPU-а
- **Google Colab:** Отпремите бележнице појединачно (има бесплатну подршку за GPU)

### Развој апликације за квизове

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Упутства за тестирање

Ово је образовно спремиште усмерено на наставне материјале, а не на тестирање софтвера. Не постоји уобичајени скуп тестова.

### Начини провере:

1. **Jupyter Notebooks:** Извршавајте ћелије редом да бисте проверили да ли примери кода раде
2. **Тестирање апликације за квизове:** Ручно тестирање помоћу развојног сервера
3. **Провера превода:** Проверите преведени садржај у фасцикли `translations/` фасцикли
4. **Провера стила кода апликације за квизове:** `npm run lint` у `etc/quiz-app/`

### Покретање примера кода:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Стил кода

### Стил Python кода

- Уобичајене конвенције за Python у образовном коду
- Јасан и читљив код, са приоритетом на учењу, а не на оптимизацији
- Коментари који објашњавају кључне концепте
- Прилагођено за Jupyter Notebook: ћелије треба да буду самосталне кад год је то могуће
- За садржај лекција не постоје строги захтеви за линтовање

### JavaScript/Vue.js (апликација за квизове)

- Конфигурација ESLint-а у `etc/quiz-app/eslint.config.js`
- Покрените `npm run lint` да бисте проверили проблеме или `npm run lint -- --fix` да бисте применили исправке
- Vue 3 Options API конвенције са Vite-ом и Node.js 24 LTS
- Архитектура заснована на компонентама

### Организација датотека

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

## Изградња и примена

### Jupyter садржај

Није потребан поступак изградње — Jupyter Notebooks се извршавају директно.

### Апликација за квизове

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

### Сајт са документацијом

Спремиште користи Docsify за документацију:
- `index.html` служи као улазна тачка
- Изградња није потребна — садржај се директно приказује преко GitHub Pages-а
- Доступно на: https://microsoft.github.io/AI-For-Beginners/

## Смернице за доприносе

### Поступак за захтеве за повлачење

1. **Формат наслова:** Јасни и описни наслови који описују измену
2. **Услов у вези са CLA-ом:** Microsoft CLA мора бити потписан (аутоматизована провера)
3. **Смернице за садржај:**
   - Задржите образовни фокус и приступ прилагођен почетницима
   - Тестирајте све примере кода у бележницама
   - Уверите се да се бележнице извршавају од почетка до краја
   - Ако мењате садржај на енглеском, ажурирајте преводе
4. **Измене апликације за квизове:** Покрените `npm run lint` пре комитовања

### Доприноси преводима

- Преводи се аутоматизују преко GitHub Actions-а помоћу co-op-translator-а
- Ручни преводи се смештају у `translations/<language-code>/`
- Преводи квизова се налазе у `etc/quiz-app/src/assets/translations/`
- Подржани језици: више од 40 језика (потпуни списак потражите у README-у)

### Области за активне доприносе

Погледајте `etc/CONTRIBUTING.md` за актуелне потребе:
- Одељци о дубоком учењу поткрепљивањем
- Побољшања детекције објеката
- Примери препознавања именованих ентитета
- Примери обучавања прилагођених уграђивања

## Конфигурација окружења

### Неопходне зависности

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

### Променљиве окружења

За основну употребу нису потребне посебне променљиве окружења.

За Azure примене (апликације за квизове):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (аутоматски подешава Azure)

## Отклањање грешака и решавање проблема

### Уобичајени проблеми

**Проблем:** Креирање conda окружења није успело
- **Решење:** Најпре ажурирајте conda: `conda update conda -y`
- Уверите се да има довољно простора на диску (Препоручује се 50 GB)

**Проблем:** Jupyter кернел није пронађен
- **Решење:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Проблем:** GPU није препознат у бележницама
- **Решење:** 
  - Проверите инсталацију CUDA-е: `nvidia-smi`
  - Проверите GPU подршку за PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Проверите GPU подршку за TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Проблем:** Апликација за квизове се не покреће
- **Решење:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Проблем:** Binder истиче или блокира преузимања
- **Решење:** Користите GitHub Codespaces или локално подешавање ради бољег приступа ресурсима

### Проблеми са меморијом

Неке лекције захтевају знатну количину RAM-а (Препоручује се најмање 8 GB):
- Користите виртуелне машине у облаку за лекције које захтевају много ресурса
- Затворите друге апликације током обучавања модела
- Смањите величину серија у бележницама ако вам понестаје меморије

## Додатне напомене

### За предаваче курса

- Погледајте `lessons/0-course-setup/for-teachers.md` за смернице за наставу
- Лекције су самосталне и могу се предавати редом или бирати појединачно
- Процењено трајање: 12 недеља, по 2 лекције недељно

### Ресурси у облаку

- **Azure for Students:** Студентима су доступни бесплатни кредити
- **Microsoft Learn:** Додатне путање за учење наведене су кроз материјале
- **Binder:** Бесплатни, али ограничени ресурси и одређена мрежна ограничења

### Опције за извршавање кода

1. **Локално (Препоручено):** Потпуна контрола, најбоље перформансе, подршка за GPU
2. **GitHub Codespaces:** VS Code у облаку, погодан за брз приступ
3. **Binder:** Jupyter у прегледачу, бесплатан, али ограничен
4. **Azure ML Notebooks:** Пословно решење са подршком за GPU
5. **Google Colab:** Отпремање бележница појединачно, доступан је бесплатан ниво са GPU-ом

### Рад са бележницама

- Бележнице су осмишљене тако да се ради у њима ћелију по ћелију
- Многе бележнице преузимају скупове података приликом првог покретања (може да потраје)
- Неки модели захтевају GPU да би се обучавали за разумно време
- Где год је могуће, користе се унапред обучени модели како би се смањили захтеви за рачунарским ресурсима

### Разматрања о перформансама

- Касније лекције из рачунарског вида (CNN-ови, GAN-ови) имају користи од GPU-а
- Лекције о NLP трансформерима могу захтевати знатну количину RAM-а
- Обучавање од почетка је образовно, али одузима много времена
- Примери трансферног учења скраћују време обучавања

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->