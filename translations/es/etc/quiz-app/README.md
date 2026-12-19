# Cuestionarios

Estos cuestionarios son los cuestionarios previos y posteriores a las clases del plan de estudios de IA en https://aka.ms/ai-beginners

## Añadir un conjunto de cuestionarios traducido

Añade una traducción de los cuestionarios creando estructuras de cuestionarios equivalentes en las `assets/translations` carpetas. Los cuestionarios canónicos están en `assets/translations/en`. Los cuestionarios están divididos en varios grupos según la lección. Asegúrate de que la numeración coincida con la sección correcta del cuestionario. Este plan de estudios incluye 48 cuestionarios: uno previo y otro posterior a cada una de las 24 lecciones.

Después de editar las traducciones, edita el archivo index.js en la carpeta de traducción para importar todos los archivos siguiendo las convenciones de `en`.

Edita el archivo `index.js` en `assets/translations` para importar los nuevos archivos traducidos.

A continuación, edita el menú desplegable de `App.vue` en esta aplicación para añadir tu idioma. Haz coincidir la abreviatura localizada con el nombre de la carpeta de tu idioma.

Por último, edita todos los enlaces a los cuestionarios en las lecciones traducidas, si los hay, para incluir esta localización como parámetro de consulta: `?loc=fr` por ejemplo.

## Configuración del proyecto

Usa Node.js 24 LTS. La aplicación usa Vue 3 y Vite. El texto de los cuestionarios se mantiene en los
archivos de traducción existentes; no se necesita Vue I18n para seleccionar estos archivos.

```
npm ci
```

### Compila y vuelve a cargar automáticamente para el desarrollo

```
npm run serve
```

### Compila y minimiza para producción

```
npm run build
```

### Comprueba el código

```
npm run lint
```

Para aplicar las correcciones disponibles, ejecuta `npm run lint -- --fix`.

### Prueba la aplicación de producción

```
npx playwright install chromium
npm run build
npm test
```

Las pruebas del navegador cubren la navegación por los cuestionarios, la puntuación, la selección de idioma y los parámetros de idioma
no admitidos. Ejecuta `npm audit --audit-level=low` para comprobar
si las dependencias de ejecución y de desarrollo tienen vulnerabilidades conocidas.

### Personalizar la configuración

Consulta la [referencia de configuración de Vite](https://vite.dev/config/).

Créditos: Gracias a la versión original de esta aplicación de cuestionarios: https://github.com/arpan45/simple-quiz-vue

## Implementación en Azure

Aquí tienes una guía paso a paso para empezar:

1. Haz una bifurcación del repositorio de GitHub
Asegúrate de que el código de tu aplicación web estática esté en tu repositorio de GitHub. Haz una bifurcación de este repositorio.

2. Crear una aplicación web estática de Azure
- Crea una [cuenta de Azure](http://azure.microsoft.com)
- Ve al [portal de Azure](https://portal.azure.com) 
- Haz clic en «Crear un recurso» y busca «Static Web App».
- Haz clic en «Crear».

3. Configurar la aplicación web estática
- Datos básicos: Suscripción: selecciona tu suscripción de Azure.
- Grupo de recursos: crea un grupo de recursos nuevo o usa uno existente.
- Nombre: asigna un nombre a tu aplicación web estática.
- Región: elige la región más cercana a tus usuarios.

- #### Detalles de implementación:
- Origen: selecciona «GitHub».
- Cuenta de GitHub: autoriza a Azure a acceder a tu cuenta de GitHub.
- Organización: selecciona tu organización de GitHub.
- Repositorio: elige el repositorio que contiene tu aplicación web estática.
- Rama: selecciona la rama desde la que quieres implementar.

- #### Detalles de compilación:
- Ajustes preestablecidos de compilación: elige el framework con el que está creada tu aplicación (p. ej., React, Angular, Vue, etc.).
- Ubicación de la aplicación: especifica la carpeta que contiene el código de tu aplicación (p. ej., / si está en la raíz).
- Ubicación de la API: si tienes una API, especifica su ubicación (opcional).
- Ubicación de salida: especifica la carpeta donde se genera la salida de la compilación (p. ej., build o dist).

4. Revisar y crear
Revisa la configuración y haz clic en «Crear». Azure configurará los recursos necesarios y creará un flujo de trabajo de GitHub Actions en tu repositorio.

5. Flujo de trabajo de GitHub Actions
Azure creará automáticamente un archivo de flujo de trabajo de GitHub Actions en tu repositorio (.github/workflows/azure-static-web-apps-<name>.yml). Este flujo de trabajo se encargará del proceso de compilación e implementación.

6. Supervisar la implementación
Ve a la pestaña «Actions» de tu repositorio de GitHub.
Deberías ver un flujo de trabajo en ejecución. Este flujo de trabajo compilará e implementará tu aplicación web estática en Azure.
Cuando finalice el flujo de trabajo, tu aplicación estará disponible en la URL de Azure proporcionada.

### Ejemplo de archivo de flujo de trabajo

Este es un ejemplo de cómo podría verse el archivo de flujo de trabajo de GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "etc/quiz-app # App source code path"
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Recursos adicionales
- [Documentación de Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentación de GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->