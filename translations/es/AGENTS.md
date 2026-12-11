# AGENTS.md

## Descripción general del proyecto

AI for Beginners es un plan de estudios integral de 12 semanas y 24 lecciones que abarca los fundamentos de la inteligencia artificial. Este repositorio educativo incluye lecciones prácticas con Jupyter Notebooks, cuestionarios y laboratorios prácticos. El plan de estudios abarca:

- IA simbólica con representación del conocimiento y sistemas expertos
- Redes neuronales y aprendizaje profundo con TensorFlow y PyTorch
- Técnicas y arquitecturas de visión artificial
- Procesamiento del lenguaje natural (NLP) incluidos los transformadores y BERT
- Temas especializados: algoritmos genéticos, aprendizaje por refuerzo y sistemas multiagente
- Ética de la IA y principios de IA responsable

**Tecnologías clave:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (para la aplicación de cuestionarios)

**Arquitectura:** Repositorio de contenido educativo con Jupyter Notebooks organizados por áreas temáticas, complementado por una aplicación de cuestionarios basada en Vue.js y una amplia compatibilidad con varios idiomas.

## Comandos de configuración

### Entorno de desarrollo principal (Python/Jupyter)

El plan de estudios está diseñado para ejecutarse con Python y Jupyter Notebooks. Se recomienda usar miniconda:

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

### Alternativa: uso de devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Configuración de la aplicación de cuestionarios

La aplicación de cuestionarios es una aplicación Vue.js independiente ubicada en `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Flujo de trabajo de desarrollo

### Trabajar con Jupyter Notebooks

1. **Desarrollo local:**
   - Activa el entorno de conda: `conda activate ai4beg`
   - Inicia Jupyter: `jupyter notebook` o `jupyter lab`
   - Ve a las carpetas de las lecciones y abre `.ipynb` archivos
   - Ejecuta las celdas de forma interactiva para seguir las lecciones

2. **VS Code con la extensión de Python:**
   - Abre el repositorio en VS Code
   - Instala la extensión de Python
   - VS Code detecta y usa automáticamente el entorno de conda
   - Abre `.ipynb` archivos directamente en VS Code

3. **Desarrollo en la nube:**
   - **GitHub Codespaces:** Haz clic en "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Usa la insignia de Binder en README para abrirlo en el navegador
   - Nota: Binder tiene recursos limitados y algunas restricciones de acceso a la web

### Compatibilidad con GPU para lecciones avanzadas

Las lecciones posteriores se benefician considerablemente de la aceleración por GPU:

- **Azure Data Science VM:** Usa máquinas virtuales de la serie NC con compatibilidad con GPU
- **Azure Machine Learning:** Usa las funciones de notebooks con recursos de GPU
- **Google Colab:** Carga los notebooks individualmente (ofrece compatibilidad gratuita con GPU)

### Desarrollo de la aplicación de cuestionarios

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Instrucciones de prueba

Este es un repositorio educativo centrado en el contenido de aprendizaje, no en las pruebas de software. No hay una suite de pruebas tradicional.

### Métodos de validación:

1. **Jupyter Notebooks:** Ejecuta las celdas en orden para verificar que los ejemplos de código funcionen
2. **Pruebas de la aplicación de cuestionarios:** Pruebas manuales mediante el servidor de desarrollo
3. **Validación de traducciones:** Comprueba el contenido traducido en la `translations/` carpeta
4. **Análisis estático de la aplicación de cuestionarios:** `npm run lint` en `etc/quiz-app/`

### Ejecución de ejemplos de código:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Estilo del código

### Estilo del código Python

- Convenciones estándar de Python para código educativo
- Código claro y legible que prioriza el aprendizaje sobre la optimización
- Comentarios que explican conceptos clave
- Adecuado para Jupyter Notebook: las celdas deben ser autónomas siempre que sea posible
- No hay requisitos estrictos de análisis estático para el contenido de las lecciones

### JavaScript/Vue.js (Aplicación de cuestionarios)

- Configuración de ESLint en `etc/quiz-app/eslint.config.js`
- Ejecuta `npm run lint` para comprobar si hay problemas o `npm run lint -- --fix` para aplicar correcciones
- Convenciones de la API de opciones de Vue 3 con Vite y Node.js 24 LTS
- Arquitectura basada en componentes

### Organización de archivos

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

## Compilación y despliegue

### Contenido de Jupyter

No se requiere ningún proceso de compilación: los Jupyter Notebooks se ejecutan directamente.

### Aplicación de cuestionarios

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

### Sitio de documentación

El repositorio usa Docsify para la documentación:
- `index.html` sirve como punto de entrada
- No requiere compilación: se publica directamente mediante GitHub Pages
- Accede en: https://microsoft.github.io/AI-For-Beginners/

## Pautas para contribuir

### Proceso de solicitud de incorporación de cambios

1. **Formato del título:** Títulos claros y descriptivos que expliquen el cambio
2. **Requisito del CLA:** Se debe firmar el CLA de Microsoft (comprobación automatizada)
3. **Pautas para el contenido:**
   - Mantén el enfoque educativo y un estilo accesible para principiantes
   - Prueba todos los ejemplos de código en los notebooks
   - Asegúrate de que los notebooks se ejecuten de principio a fin
   - Actualiza las traducciones si modificas el contenido en inglés
4. **Cambios en la aplicación de cuestionarios:** Ejecuta `npm run lint` antes de confirmar los cambios

### Colaboraciones con las traducciones

- Las traducciones se automatizan mediante GitHub Actions con co-op-translator
- Las traducciones manuales van en `translations/<language-code>/`
- Las traducciones de la aplicación de cuestionarios van en `etc/quiz-app/src/assets/translations/`
- Idiomas compatibles: más de 40 (consulta la lista completa en README)

### Áreas de contribución activas

Consulta `etc/CONTRIBUTING.md` para ver las necesidades actuales:
- Secciones de aprendizaje profundo por refuerzo
- Mejoras en la detección de objetos
- Ejemplos de reconocimiento de entidades con nombre
- Ejemplos de entrenamiento de incrustaciones personalizadas

## Configuración del entorno

### Dependencias requeridas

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

### Variables de entorno

No se requieren variables de entorno especiales para el uso básico.

Para despliegues en Azure (la aplicación de cuestionarios):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (se configura automáticamente en Azure)

## Depuración y solución de problemas

### Problemas comunes

**Problema:** No se puede crear el entorno de conda
- **Solución:** Actualiza conda primero: `conda update conda -y`
- Asegúrate de tener suficiente espacio en disco (Se recomiendan 50 GB)

**Problema:** No se encuentra el kernel de Jupyter
- **Solución:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problema:** No se detecta la GPU en los notebooks
- **Solución:** 
  - Verifica la instalación de CUDA: `nvidia-smi`
  - Comprueba la GPU de PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Comprueba la GPU de TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problema:** La aplicación de cuestionarios no se inicia
- **Solución:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problema:** Binder agota el tiempo de espera o bloquea las descargas
- **Solución:** Usa GitHub Codespaces o una configuración local para disponer de un mejor acceso a los recursos

### Problemas de memoria

Algunas lecciones requieren mucha memoria RAM (Se recomiendan 8 GB o más):
- Usa máquinas virtuales en la nube para las lecciones que requieren muchos recursos
- Cierra otras aplicaciones al entrenar modelos
- Reduce el tamaño de los lotes en los notebooks si te quedas sin memoria

## Notas adicionales

### Para instructores del curso

- Consulta `lessons/0-course-setup/for-teachers.md` para obtener orientación docente
- Las lecciones son autónomas y se pueden impartir en orden o seleccionarse individualmente
- Tiempo estimado: 12 semanas, con 2 lecciones por semana

### Recursos en la nube

- **Azure for Students:** Créditos gratuitos disponibles para estudiantes
- **Microsoft Learn:** Rutas de aprendizaje complementarias enlazadas a lo largo del material
- **Binder:** Gratuito, pero con recursos limitados y algunas restricciones de red

### Opciones de ejecución del código

1. **Local (Recomendado):** Control total, mejor rendimiento y compatibilidad con GPU
2. **GitHub Codespaces:** VS Code en la nube, adecuado para acceder rápidamente
3. **Binder:** Jupyter en el navegador, gratuito pero limitado
4. **Azure ML Notebooks:** Opción empresarial con compatibilidad con GPU
5. **Google Colab:** Carga los notebooks individualmente; hay disponible un nivel gratuito con GPU

### Trabajar con notebooks

- Los notebooks están diseñados para ejecutarse celda por celda con fines de aprendizaje
- Muchos notebooks descargan conjuntos de datos la primera vez que se ejecutan (puede tardar)
- Algunos modelos requieren una GPU para entrenarse en un tiempo razonable
- Cuando es posible, se usan modelos preentrenados para reducir los requisitos de cómputo

### Consideraciones de rendimiento

- Las lecciones posteriores de visión artificial (CNN, GAN) se benefician de una GPU
- Las lecciones de transformadores de NLP pueden requerir mucha memoria RAM
- Entrenar desde cero es educativo, pero lleva mucho tiempo
- Los ejemplos de aprendizaje por transferencia reducen el tiempo de entrenamiento

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->