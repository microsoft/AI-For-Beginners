# Guía de solución de problemas de AI-For-Beginners

Esta guía te ayuda a resolver problemas comunes que surgen al usar el repositorio [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) o al contribuir a él. Cada problema incluye antecedentes, síntomas, explicaciones y soluciones paso a paso.

---

## Índice

- [Problemas generales](#general-issues)
- [Problemas de instalación](#installation-issues)
- [Problemas de configuración](#configuration-issues)
- [Ejecución de notebooks](#running-notebooks)
- [Problemas de rendimiento](#performance-problems)
- [Problemas con el sitio web del libro de texto](#textbook-website-problems)
- [Problemas al contribuir](#contributing-issues)
- [Preguntas frecuentes](#faq)
- [Obtener ayuda](#getting-help)

---

## Problemas generales

### 1. El repositorio no se clona correctamente

**Antecedentes:** Clonar te permite copiar el repositorio a tu equipo.

**Síntomas:**
- Error: `fatal: repository not found`
- Error: `Permission denied (publickey)`

**Posibles causas:**
- URL incorrecta del repositorio
- Permisos insuficientes
- Claves SSH sin configurar

**Soluciones:**
1. **Comprueba la URL del repositorio.**  
   Usa la URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Cambia a HTTPS si SSH falla.**  
   Si ves `Permission denied (publickey)`, usa el enlace HTTPS de arriba en lugar de SSH.
3. **Configura las claves SSH (opcional).**  
   Si quieres usar SSH, sigue [la guía de SSH de GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Problemas de instalación

### 2. Problemas con el entorno de Python

**Antecedentes:** El repositorio depende de Python y de varias bibliotecas.

**Síntomas:**
- Error: `ModuleNotFoundError: No module named '<package>'`
- Errores de importación al ejecutar scripts o notebooks

**Posibles causas:**
- Dependencias sin instalar
- Versión incorrecta de Python

**Soluciones:**
1. **Configura un entorno virtual.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Instala las dependencias.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Comprueba la versión de Python.**  
   Usa Python 3.11 o 3.12. Keras 3.15 y Transformers 5.27 requieren Python 3.11 o posterior. Las versiones fijadas en el curso (NumPy 1.26, SciPy 1.13 y pandas 2.2.2) no ofrecen paquetes precompilados para Python 3.13 o posterior, aunque las versiones más recientes de TensorFlow sí sean compatibles.
   ```bash
   python --version
   ```

### 3. Jupyter no está instalado

**Antecedentes:** Los notebooks son un recurso de aprendizaje fundamental.

**Síntomas:**
- Error: `jupyter: command not found`
- Los notebooks no se inician

**Posibles causas:**
- Jupyter no está instalado

**Soluciones:**
1. **Instala Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   o, si usas Anaconda:
   ```bash
   conda install notebook
   ```
2. **Inicia Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Conflictos entre versiones de dependencias

**Antecedentes:** Los proyectos pueden dejar de funcionar si las versiones de los paquetes no coinciden.

**Síntomas:**
- Errores o advertencias sobre versiones incompatibles

**Posibles causas:**
- Paquetes de Python antiguos o en conflicto

**Soluciones:**
1. **Instala en un entorno limpio.**  
   Elimina el entorno virtual antiguo/o el entorno de conda y crea uno nuevo.
2. **Usa las versiones exactas.**  
   Ejecuta siempre:
   ```bash
   pip install -r requirements.txt
   ```
   Si esto falla, instala manualmente los paquetes que falten, como se describe en README.
3. **`No module named 'importlib_resources'` cuando un notebook llama a `tfds.load`.**
   `tensorflow-datasets` importa este paquete, pero solo lo declara para Python anterior a la versión 3.9. Los requisitos actualizados del curso y de NLP para TensorFlow lo incluyen. Vuelve a instalar esos requisitos o ejecuta:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` cuando importas `tensorflow_datasets`.**
   Los entornos antiguos del curso usaban TensorFlow 2.17, que mantenía protobuf por debajo de la versión 5 y entraba en conflicto con los metadatos de TensorFlow Datasets más reciente. Crea un entorno nuevo con `requirements.txt`, en lugar de actualizar solo protobuf. TensorFlow ahora se mantiene en la versión 2.21 para coincidir con la de Binder, `tensorflow-text==2.21.1`; los requisitos independientes de NLP también mantienen `tf-keras` en la versión 2.21. No actualices uno de estos paquetes a la versión 2.22 por separado.
5. **`ValueError: NoneType copy mode not allowed` al guardar un modelo de Keras.**
   Keras 3.16 pasa `copy=None` a NumPy al guardar los pesos, pero NumPy 1.26, la versión fijada en el curso, no admite ese valor del argumento. Los requisitos fijan Keras 3.15, que guarda y vuelve a cargar modelos con NumPy 1.26. Vuelve a instalar los requisitos actualizados en lugar de cambiar NumPy en un entorno existente del curso.

---

## Problemas de configuración

### 5. Variables de entorno sin configurar

**Antecedentes:** Algunos módulos pueden requerir claves, tokens o ajustes de configuración.

**Síntomas:**
- Error: `KeyError` o advertencias sobre la falta de configuración

**Posibles causas:**
- Variables de entorno obligatorias sin configurar

**Soluciones:**
1. **Comprueba si hay `.env.example` o archivos similares.**
2. **Crea un archivo `.env` y rellena los valores necesarios.**
3. **Vuelve a cargar el terminal o el IDE después de configurar las variables de entorno.**

---

## Ejecución de notebooks

### 6. El notebook no se abre o no se ejecuta

**Antecedentes:** Los notebooks de Jupyter necesitan una configuración adecuada.

**Síntomas:**
- El notebook no se inicia
- El navegador no se abre automáticamente

**Posibles causas:**
- Jupyter no está instalado
- Problemas de configuración del navegador

**Soluciones:**
1. **Instala Jupyter (consulta arriba la sección Problemas de instalación).**
2. **Abre los notebooks manualmente.**
   - Copia la URL del terminal (por ejemplo, `http://localhost:8888/?token=...`) y pégala en el navegador.

### 7. El kernel se bloquea o se congela

**Antecedentes:** Los kernels de los notebooks pueden bloquearse debido a límites de recursos o errores en el código.

**Síntomas:**
- El kernel se detiene o se reinicia repetidamente
- Errores por falta de memoria

**Posibles causas:**
- Conjuntos de datos grandes
- Código o paquetes incompatibles

**Soluciones:**
1. **Reinicia el kernel.**  
   Usa el botón «Restart Kernel» en Jupyter.
2. **Comprueba el uso de memoria.**  
   Cierra las aplicaciones que no uses.
3. **Ejecuta los notebooks en plataformas en la nube.**  
   Usa [Google Colab](https://colab.research.google.com/) o los [notebooks de Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Problemas de rendimiento

### 8. Los notebooks se ejecutan lentamente

**Antecedentes:** Algunas tareas de IA requieren mucha memoria y capacidad de CPU.

**Síntomas:**
- Ejecución lenta
- El ventilador del portátil funciona a gran velocidad

**Posibles causas:**
- Conjuntos de datos o modelos grandes
- Recursos del sistema limitados

**Soluciones:**
1. **Usa una plataforma en la nube.**
   - Sube el notebook a Colab o ejecútalo en los notebooks de Azure Machine Learning.
2. **Reduce el tamaño del conjunto de datos.**
   - Usa datos de muestra para practicar.
3. **Cierra los programas innecesarios.**
   - Libera memoria RAM del sistema.

### 9. Un notebook de TensorFlow parece atascado durante una convolución

**Antecedentes:** TensorFlow puede usar la biblioteca oneDNN de Intel para acelerar algunas operaciones en una CPU. Está activada de forma predeterminada, y TensorFlow imprime una línea que comienza con `oneDNN custom operations are on` cuando se inicia.

**Síntomas:**
- Una celda que ejecuta una red convolucional en la CPU —por ejemplo, la primera predicción de VGG16 en el `AdversarialCat_TF` notebook de la lección sobre aprendizaje por transferencia— tarda muchos minutos y mantiene uno o dos núcleos de CPU ocupados
- La misma celda termina en segundos en otro equipo

**Posibles causas:**
- En el único equipo Windows donde lo medimos, TensorFlow 2.22.0 tardó 281 segundos en realizar la primera predicción de VGG16 con la configuración predeterminada y 0,5 segundos con oneDNN desactivado. No sabemos qué procesadores y versiones de TensorFlow se ven afectados, así que considéralo algo que puedes probar, no una regla.
- Una primera importación lenta o un modelo que todavía se está descargando. Ese es otro problema: espera primero a que termine la descarga.

**Soluciones:**
1. **Detén el notebook y reinicia el kernel.**
2. **Desactiva oneDNN antes de importar TensorFlow.** Pon estas líneas en la primera celda, antes de la primera `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Si TensorFlow ya se había importado en este kernel, reinícialo primero, porque el ajuste solo se lee una vez.
3. **No cambies nada si tus notebooks se ejecutan a una velocidad normal.** Los dos ajustes ejecutan los cálculos en un orden diferente, por lo que los números que ves pueden variar ligeramente.

---

## Problemas con el sitio web del libro de texto

### 10. El capítulo no se carga

**Antecedentes:** El libro de texto en línea muestra lecciones y capítulos.

**Síntomas:**
- Falta un capítulo (por ejemplo, Transformers/BERT) o no se abre

**Problema conocido:**  
- [Problema #303](https://github.com/microsoft/AI-For-Beginners/issues/303): «18 Transformers. BERT. no se puede abrir en el sitio web del libro de texto». Se debe a un error en el nombre del archivo (`READMEtransformers.md` en lugar de `README.md`).

**Soluciones:**
1. **Comprueba si hay errores al cambiar el nombre de los archivos.**  
   Si contribuyes al proyecto, asegúrate de que los archivos de los capítulos se llamen `README.md`.
2. **Informa sobre los archivos que faltan.**  
   Abre un issue en GitHub con el nombre del capítulo y los detalles del error.

---

## Problemas al contribuir

### 11. PR no aceptado o compilaciones fallidas

**Antecedentes:** Las contribuciones deben superar las pruebas y seguir las pautas.

**Síntomas:**
- Solicitud de incorporación de cambios rechazada
- Errores en la canalización de/CI/CD

**Posibles causas:**
- Pruebas fallidas
- Incumplimiento de los estándares de código

**Soluciones:**
1. **Lee las pautas para contribuir.**
   - Sigue las pautas del repositorio en [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Ejecuta las pruebas localmente antes de subir los cambios.**
3. **Comprueba las reglas de linting o los requisitos de formato.**

---

## Preguntas frecuentes

### ¿Dónde puedo encontrar ayuda para módulos específicos?
- Cada módulo suele tener su propio README. Empieza por ahí para consultar consejos de configuración y uso.

### ¿Cómo informo de un error o solicito una función?
- [Abre un issue en GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) con una descripción clara y los pasos para reproducirlo.

### ¿Puedo pedir ayuda si mi problema no aparece en la lista?
- Sí! Busca primero en los issues existentes y, si no encuentras tu problema, crea uno nuevo.

---

## Obtener ayuda

- **Consulta los issues:** [Issues de GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Haz preguntas:** Usa GitHub Discussions o abre un issue.
- **Comunidad:** Consulta los enlaces del repositorio para ver las opciones de/chat y foro.

---

_Última actualización: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->