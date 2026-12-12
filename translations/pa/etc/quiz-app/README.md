# ਕਵਿਜ਼

ਇਹ ਕਵਿਜ਼ AI ਪਾਠਕ੍ਰਮ ਲਈ ਲੈਕਚਰ ਤੋਂ ਪਹਿਲਾਂ ਅਤੇ ਬਾਅਦ ਦੇ ਕਵਿਜ਼ ਹਨ, ਜੋ ਇੱਥੇ ਉਪਲਬਧ ਹਨ https://aka.ms/ai-beginners

## ਅਨੁਵਾਦਿਤ ਕਵਿਜ਼ ਸੈੱਟ ਸ਼ਾਮਲ ਕਰਨਾ

ਕਵਿਜ਼ ਦਾ ਅਨੁਵਾਦ ਜੋੜਨ ਲਈ, ਵਿੱਚ ਮੇਲ ਖਾਂਦੇ ਕਵਿਜ਼ ਢਾਂਚੇ ਬਣਾਓ `assets/translations` ਫੋਲਡਰਾਂ ਵਿੱਚ। ਮੂਲ ਕਵਿਜ਼ ਇੱਥੇ ਹਨ `assets/translations/en`. ਕਵਿਜ਼ਾਂ ਨੂੰ ਪਾਠ ਅਨੁਸਾਰ ਕਈ ਸਮੂਹਾਂ ਵਿੱਚ ਵੰਡਿਆ ਗਿਆ ਹੈ। ਨੰਬਰਿੰਗ ਨੂੰ ਸਹੀ ਕਵਿਜ਼ ਭਾਗ ਨਾਲ ਮਿਲਾਉਣਾ ਯਕੀਨੀ ਬਣਾਓ। ਇਸ ਪਾਠਕ੍ਰਮ ਵਿੱਚ ਕੁੱਲ 40 ਕਵਿਜ਼ ਹਨ, ਜਿਨ੍ਹਾਂ ਦੀ ਗਿਣਤੀ 0 ਤੋਂ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ।

ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਸੋਧ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਅਨੁਵਾਦ ਫੋਲਡਰ ਵਿੱਚ index.js ਫਾਈਲ ਸੋਧੋ, ਤਾਂ ਜੋ ਨਿਯਮਾਂ ਅਨੁਸਾਰ ਸਾਰੀਆਂ ਫਾਈਲਾਂ ਇੰਪੋਰਟ ਕੀਤੀਆਂ ਜਾ ਸਕਣ `en`.

ਵਿੱਚ `index.js` ਫਾਈਲ ਨੂੰ `assets/translations` ਨਵੀਆਂ ਅਨੁਵਾਦਿਤ ਫਾਈਲਾਂ ਇੰਪੋਰਟ ਕਰਨ ਲਈ ਸੋਧੋ।

ਫਿਰ, ਇਸ ਐਪ ਵਿੱਚ `App.vue` ਵਿੱਚ ਡ੍ਰੌਪਡਾਊਨ ਸੋਧ ਕੇ ਆਪਣੀ ਭਾਸ਼ਾ ਸ਼ਾਮਲ ਕਰੋ। ਆਪਣੀ ਭਾਸ਼ਾ ਲਈ ਸਥਾਨਕੀਕ੍ਰਿਤ ਸੰਖੇਪ ਰੂਪ ਨੂੰ ਫੋਲਡਰ ਦੇ ਨਾਮ ਨਾਲ ਮਿਲਾਓ।

ਅੰਤ ਵਿੱਚ, ਅਨੁਵਾਦ ਕੀਤੇ ਪਾਠਾਂ ਵਿੱਚ ਸਾਰੇ ਕਵਿਜ਼ ਲਿੰਕ—ਜੇ ਮੌਜੂਦ ਹੋਣ—ਸੋਧੋ, ਤਾਂ ਜੋ ਇਸ ਸਥਾਨਕੀਕਰਨ ਨੂੰ ਕਵੇਰੀ ਪੈਰਾਮੀਟਰ ਵਜੋਂ ਸ਼ਾਮਲ ਕੀਤਾ ਜਾ ਸਕੇ: `?loc=fr` ਮਿਸਾਲ ਵਜੋਂ।

## ਪ੍ਰੋਜੈਕਟ ਸੈੱਟਅੱਪ

Node.js 24 LTS ਵਰਤੋ। ਐਪ Vue 3 ਅਤੇ Vite ਵਰਤਦੀ ਹੈ। ਕਵਿਜ਼ ਦਾ ਟੈਕਸਟ
ਮੌਜੂਦਾ ਅਨੁਵਾਦ ਫਾਈਲਾਂ ਵਿੱਚ ਹੀ ਰਹਿੰਦਾ ਹੈ; ਇਨ੍ਹਾਂ ਫਾਈਲਾਂ ਦੀ ਚੋਣ ਲਈ Vue I18n ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

```
npm ci
```

### ਵਿਕਾਸ ਲਈ ਕੰਪਾਇਲ ਕਰਦਾ ਹੈ ਅਤੇ ਤਬਦੀਲੀਆਂ ਨੂੰ ਤੁਰੰਤ ਰੀਲੋਡ ਕਰਦਾ ਹੈ

```
npm run serve
```

### ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਕੰਪਾਇਲ ਕਰਦਾ ਹੈ ਅਤੇ ਮਿਨੀਫਾਈ ਕਰਦਾ ਹੈ

```
npm run build
```

### ਕੋਡ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ

```
npm run lint
```

ਉਪਲਬਧ ਸੁਧਾਰ ਲਾਗੂ ਕਰਨ ਲਈ, ਇਹ ਚਲਾਓ `npm run lint -- --fix`.

### ਪ੍ਰੋਡਕਸ਼ਨ ਐਪ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ

```
npx playwright install chromium
npm run build
npm test
```

ਬ੍ਰਾਊਜ਼ਰ ਟੈਸਟ ਕਵਿਜ਼ ਨੈਵੀਗੇਸ਼ਨ, ਸਕੋਰਿੰਗ, ਭਾਸ਼ਾ ਦੀ ਚੋਣ ਅਤੇ
ਅਸਮਰਥਿਤ ਭਾਸ਼ਾ ਪੈਰਾਮੀਟਰਾਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ। ਜਾਂਚ ਕਰਨ ਲਈ ਇਹ ਚਲਾਓ `npm audit --audit-level=low` ਜਾਂਚਣ ਲਈ
ਰਨਟਾਈਮ ਅਤੇ ਵਿਕਾਸ ਦੋਵਾਂ ਦੀਆਂ ਡਿਪੈਂਡੈਂਸੀਆਂ ਵਿੱਚ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਕਮਜ਼ੋਰੀਆਂ।

### ਸੰਰਚਨਾ ਨੂੰ ਆਪਣੀ ਲੋੜ ਅਨੁਸਾਰ ਬਦਲੋ

ਵੇਖੋ [Vite ਸੰਰਚਨਾ ਸੰਦਰਭ](https://vite.dev/config/).

ਸਿਹਰਾ: ਇਸ ਕਵਿਜ਼ ਐਪ ਦੇ ਮੂਲ ਰੂਪ ਲਈ ਧੰਨਵਾਦ: https://github.com/arpan45/simple-quiz-vue

## Azure ਉੱਤੇ ਡਿਪਲੌਇ ਕਰਨਾ

ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਿੱਚ ਮਦਦ ਲਈ ਇਹ ਕਦਮ-ਦਰ-ਕਦਮ ਗਾਈਡ ਹੈ:

1. GitHub ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਫੋਰਕ ਬਣਾਓ
ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡਾ ਸਥਿਰ ਵੈੱਬ ਐਪ ਕੋਡ ਤੁਹਾਡੀ GitHub ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਹੈ। ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਫੋਰਕ ਬਣਾਓ।

2. Azure Static Web App ਬਣਾਓ
- ਬਣਾਓ ਅਤੇ [Azure ਖਾਤਾ](http://azure.microsoft.com)
- 'ਤੇ ਜਾਓ [Azure ਪੋਰਟਲ](https://portal.azure.com) 
- “Create a resource” ਉੱਤੇ ਕਲਿੱਕ ਕਰੋ ਅਤੇ “Static Web App” ਖੋਜੋ।
- “Create” ਉੱਤੇ ਕਲਿੱਕ ਕਰੋ।

3. Static Web App ਸੰਰਚਿਤ ਕਰੋ
- ਮੂਲ ਸੈਟਿੰਗਾਂ: ਸਬਸਕ੍ਰਿਪਸ਼ਨ: ਆਪਣੀ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਚੁਣੋ।
- ਰਿਸੋਰਸ ਗਰੁੱਪ: ਨਵਾਂ ਰਿਸੋਰਸ ਗਰੁੱਪ ਬਣਾਓ ਜਾਂ ਮੌਜੂਦਾ ਗਰੁੱਪ ਵਰਤੋ।
- ਨਾਮ: ਆਪਣੇ ਸਥਿਰ ਵੈੱਬ ਐਪ ਲਈ ਇੱਕ ਨਾਮ ਦਿਓ।
- ਖੇਤਰ: ਆਪਣੇ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਸਭ ਤੋਂ ਨੇੜੇ ਵਾਲਾ ਖੇਤਰ ਚੁਣੋ।

- #### ਡਿਪਲੌਇਮੈਂਟ ਵੇਰਵੇ:
- ਸਰੋਤ: “GitHub” ਚੁਣੋ।
- GitHub ਖਾਤਾ: Azure ਨੂੰ ਆਪਣੇ GitHub ਖਾਤੇ ਤੱਕ ਪਹੁੰਚ ਦੀ ਇਜਾਜ਼ਤ ਦਿਓ।
- ਸੰਗਠਨ: ਆਪਣਾ GitHub ਸੰਗਠਨ ਚੁਣੋ।
- ਰਿਪੋਜ਼ਟਰੀ: ਉਹ ਰਿਪੋਜ਼ਟਰੀ ਚੁਣੋ ਜਿਸ ਵਿੱਚ ਤੁਹਾਡਾ ਸਥਿਰ ਵੈੱਬ ਐਪ ਹੈ।
- ਬ੍ਰਾਂਚ: ਉਹ ਬ੍ਰਾਂਚ ਚੁਣੋ ਜਿਸ ਤੋਂ ਤੁਸੀਂ ਡਿਪਲੌਇ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ।

- #### ਬਿਲਡ ਵੇਰਵੇ:
- ਬਿਲਡ ਪ੍ਰੀਸੈੱਟ: ਉਹ ਫ੍ਰੇਮਵਰਕ ਚੁਣੋ ਜਿਸ ਨਾਲ ਤੁਹਾਡੀ ਐਪ ਬਣਾਈ ਗਈ ਹੈ (ਜਿਵੇਂ React, Angular, Vue ਆਦਿ।).
- ਐਪ ਟਿਕਾਣਾ: ਉਹ ਫੋਲਡਰ ਦੱਸੋ ਜਿਸ ਵਿੱਚ ਤੁਹਾਡਾ ਐਪ ਕੋਡ ਹੈ (ਜਿਵੇਂ / ਜੇ ਇਹ ਰੂਟ ਵਿੱਚ ਹੈ).
- API ਟਿਕਾਣਾ: ਜੇ ਤੁਹਾਡੇ ਕੋਲ API ਹੈ, ਤਾਂ ਉਸਦਾ ਟਿਕਾਣਾ ਦੱਸੋ (ਵਿਕਲਪਿਕ).
- ਆਉਟਪੁੱਟ ਟਿਕਾਣਾ: ਉਹ ਫੋਲਡਰ ਦੱਸੋ ਜਿੱਥੇ ਬਿਲਡ ਆਉਟਪੁੱਟ ਤਿਆਰ ਹੁੰਦੀ ਹੈ (ਜਿਵੇਂ build ਜਾਂ dist).

4. ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਬਣਾਓ
ਆਪਣੀਆਂ ਸੈਟਿੰਗਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ “Create” ਉੱਤੇ ਕਲਿੱਕ ਕਰੋ। Azure ਲੋੜੀਂਦੇ ਸਰੋਤ ਸੈੱਟ ਅੱਪ ਕਰੇਗਾ ਅਤੇ ਤੁਹਾਡੀ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ GitHub Actions ਵਰਕਫਲੋ ਬਣਾਏਗਾ।

5. GitHub Actions ਵਰਕਫਲੋ
Azure ਤੁਹਾਡੀ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਆਪਣੇ ਆਪ GitHub Actions ਵਰਕਫਲੋ ਫਾਈਲ ਬਣਾਏਗਾ (.github/workflows/azure-static-web-apps-<name>.yml). ਇਹ ਵਰਕਫਲੋ ਬਿਲਡ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਪ੍ਰਕਿਰਿਆ ਸੰਭਾਲੇਗਾ।

6. ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ
ਆਪਣੀ GitHub ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ “Actions” ਟੈਬ ਉੱਤੇ ਜਾਓ।
ਤੁਹਾਨੂੰ ਇੱਕ ਵਰਕਫਲੋ ਚੱਲਦਾ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ। ਇਹ ਵਰਕਫਲੋ ਤੁਹਾਡੀ ਸਥਿਰ ਵੈੱਬ ਐਪ ਨੂੰ ਬਿਲਡ ਕਰਕੇ Azure ਉੱਤੇ ਡਿਪਲੌਇ ਕਰੇਗਾ।
ਵਰਕਫਲੋ ਪੂਰਾ ਹੋਣ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਡੀ ਐਪ ਦਿੱਤੇ ਗਏ Azure URL ਉੱਤੇ ਲਾਈਵ ਹੋ ਜਾਵੇਗੀ।

### ਵਰਕਫਲੋ ਫਾਈਲ ਦੀ ਉਦਾਹਰਨ

GitHub Actions ਵਰਕਫਲੋ ਫਾਈਲ ਕੁਝ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਈ ਦੇ ਸਕਦੀ ਹੈ:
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

### ਵਾਧੂ ਸਰੋਤ
- [Azure Static Web Apps ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions ਦਸਤਾਵੇਜ਼](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->