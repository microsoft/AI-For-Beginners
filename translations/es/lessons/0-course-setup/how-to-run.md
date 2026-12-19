# Cómo ejecutar el código

Este plan de estudios contiene muchos ejemplos ejecutables y laboratorios que quizá quieras ejecutar. Para ello, necesitas poder ejecutar código Python en los cuadernos de Jupyter incluidos en este plan de estudios. Tienes varias opciones para ejecutar el código:

## Ejecutarlo localmente en tu computadora

Para ejecutar el código localmente en tu computadora, necesitas tener Python instalado. Una opción recomendada es instalar **[miniconda](https://conda.io/en/latest/miniconda.html)** : es una instalación bastante ligera que admite el `conda` administrador de paquetes para distintos entornos virtuales de Python **entornos virtuales**.

Después de instalar miniconda, clona el repositorio y crea un entorno virtual para este curso:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

El curso usa TensorFlow 2.21 con NumPy 1.26, SciPy 1.13 y pandas 2.2.2. El `environment.yml` archivo fija Python 3.12, y el entorno de Binder usa 3.11. Si creas tu propio entorno, usa Python 3.11 o 3.12 para que se pueda instalar todo el conjunto de paquetes fijados.

Algunas lecciones se escribieron para otras versiones de TensorFlow o PyTorch, y algunas lo indican en su README o cuaderno. Lee cualquier nota de este tipo antes de instalar paquetes adicionales. Si una lección necesita versiones diferentes, crea un entorno separado para ella en lugar de actualizar paquetes en `ai4beg`.

> **Nota para Windows**: Si falla la creación del entorno al instalar `gdk-pixbuf` con un `UnicodeDecodeError` que menciona el `gbk` códec, habilita el modo UTF-8 de Python en tu terminal e inténtalo de nuevo. Usa la sintaxis correspondiente a la terminal que estés utilizando:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Símbolo del sistema (`cmd.exe`) o Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, incluido Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Si un intento fallido dejó el entorno `ai4beg` creado, desactívalo y elimínalo antes de volver a intentarlo. Si hay un entorno activo, usa primero `conda deactivate` :
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Usar Visual Studio Code con la extensión Python

Abre el plan de estudios en [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) con la [extensión Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) y la [extensión Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Abre un cuaderno y usa **Seleccionar kernel** en la esquina superior derecha para elegir
tu `ai4beg` entorno. Un kernel es el proceso de Python que ejecuta las
celdas; si seleccionas el correcto, tendrás disponibles los paquetes que instalaste.
Consulta la [guía de cuadernos de VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) si no aparece el entorno.

> **Nota**: Si VS Code te sugiere volver a abrir el repositorio en un contenedor, rechaza la sugerencia para usar la instalación local de Python. 

### Usar Jupyter en el navegador

También puedes usar Jupyter Notebook o JupyterLab en un navegador en tu propia computadora.
Ambos proporcionan un entorno interactivo para editar y ejecutar celdas de cuadernos.

Para iniciar Jupyter localmente, activa tu entorno con `conda activate ai4beg`, ve al directorio del curso y ejecuta:

```bash
jupyter notebook
```
o
```bash
jupyter lab
```
Luego puedes ir a cualquiera de los `.ipynb` archivos, abrirlos y empezar a trabajar.

Al comprobar un ejemplo, ejecuta las celdas de arriba abajo en un kernel nuevo. Los resultados antiguos no indican si el código actual funciona. Revisa el código antes de ejecutarlo y no abras cuadernos ni modelos descargados de fuentes en las que no confíes.

> **Para colaboradores**: que quieran probar cuadernos y registrar los resultados, consulta la [guía para ejecutar cuadernos](../../etc/notebook-tests/README.md).

### Ejecutar en un contenedor

Otra alternativa a instalar Python es ejecutar el código en un contenedor. Como nuestro repositorio incluye una `.devcontainer` carpeta especial que indica cómo crear un contenedor para este repositorio, VS Code ofrece la opción de volver a abrir el código en un contenedor. Esto requiere instalar Docker y también es más complejo, así que lo recomendamos a usuarios con más experiencia.

## Ejecutar en la nube

Si no quieres instalar Python localmente y tienes acceso a recursos en la nube, una buena alternativa es ejecutar el código en la nube. Hay varias formas de hacerlo:

* Usar **[GitHub Codespaces](https://github.com/features/codespaces)**, que es un entorno virtual creado para ti en GitHub, accesible mediante una interfaz de navegador de VS Code. Si tienes acceso a Codespaces, solo tienes que hacer clic en el botón **Código** del repositorio, iniciar un codespace y empezar a trabajar enseguida.
* Usar **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) ofrece recursos informáticos gratuitos en la nube para que personas como tú prueben código en GitHub. En la página principal hay un botón para abrir el repositorio en Binder; esto debería llevarte rápidamente al sitio de Binder, que creará un contenedor y abrirá una interfaz web de Jupyter sin complicaciones.

> **Nota**: Binder bloquea el acceso a algunos recursos web, por lo que puede que los cuadernos que descargan modelos o conjuntos de datos no funcionen allí. En lugar de intentar eludir las restricciones, usa un entorno local compatible o un servicio en la nube al que tengas acceso. Binder también tiene recursos informáticos limitados, así que el entrenamiento puede ser lento en las lecciones posteriores.

## Ejecutar en la nube con GPU

Algunas de las lecciones posteriores de este plan de estudios se beneficiarían mucho de la compatibilidad con GPU. Por ejemplo, el entrenamiento de modelos puede ser desesperadamente lento si no se dispone de ella. Hay varias opciones que puedes seguir, especialmente si tienes acceso a la nube a través de [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)o de tu institución:

* Crea una [máquina virtual de ciencia de datos](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) y conéctate a ella mediante Jupyter. Luego puedes clonar el repositorio directamente en la máquina y empezar a aprender. Las máquinas virtuales de la serie NC son compatibles con GPU.

> **Nota**: Algunas suscripciones, incluida Azure for Students, no ofrecen compatibilidad con GPU de forma predeterminada. Quizá tengas que solicitar núcleos de GPU adicionales mediante una solicitud de soporte técnico.

* Crea un [área de trabajo de Azure Machine Learning](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) y utiliza allí la función de cuaderno. [Este video](https://azure-for-academics.github.io/quickstart/azureml-papers/) muestra cómo clonar un repositorio en un cuaderno de Azure ML y empezar a usarlo.

También puedes usar Google Colab, que ofrece cierta compatibilidad gratuita con GPU, y cargar allí cuadernos de Jupyter para ejecutarlos uno por uno.

**Antes de depender de una GPU**

* La disponibilidad de GPU depende del hardware, las cuotas del servicio y la suscripción. Comprueba los precios y detén los recursos informáticos en la nube cuando termines.
* TensorFlow 2.11 y versiones posteriores no pueden usar una GPU CUDA en Windows nativo. Usa WSL2 o Linux, o ejecuta en la CPU.
* Sigue la [guía de instalación de TensorFlow](https://www.tensorflow.org/install/pip) o el [selector de instalación de PyTorch](https://pytorch.org/get-started/locally/) correspondiente a tu plataforma. No mezcles versiones de paquetes CUDA.

## Opcional: complementos de modelos de lenguaje

El lugar donde se ejecuta Jupyter y el lugar donde se ejecuta un modelo de lenguaje son opciones independientes. Puedes seguir el curso principal en tu propia computadora sin una cuenta de Azure, una suscripción ni una clave de API de modelo. Si quieres probar un modelo de lenguaje junto con las lecciones, hay dos complementos opcionales disponibles: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) ejecuta un modelo en tu computadora, y [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) usa una implementación de modelo en tu propia suscripción de Azure, lo que puede tener un costo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->