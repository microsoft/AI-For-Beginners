# Questionários

Estes questionários são os questionários pré-aula e pós-aula do currículo de IA em https://aka.ms/ai-beginners

## Como adicionar um conjunto de questionários traduzidos

Adicione uma tradução dos questionários criando estruturas correspondentes nas pastas `assets/translations` Os questionários canônicos estão em `assets/translations/en`. Os questionários são divididos em vários grupos por aula. Alinhe a numeração à seção correta dos questionários. Há 48 questionários neste currículo: um questionário pré-aula e um pós-aula para cada uma das 24 aulas.

Após editar as traduções, edite o arquivo index.js na pasta de tradução para importar todos os arquivos seguindo as convenções em `en`.

Edite o arquivo `index.js` em `assets/translations` para importar os novos arquivos traduzidos.

Em seguida, edite o menu suspenso em `App.vue` neste app para adicionar seu idioma. Faça a abreviação localizada corresponder ao nome da pasta do seu idioma.

Por fim, edite todos os links dos questionários nas aulas traduzidas, se houver, para incluir esta localização como um parâmetro de consulta: `?loc=fr` por exemplo.

## Configuração do projeto

Use o Node.js 24 LTS. O app usa Vue 3 e Vite. O texto dos questionários permanece nos
arquivos de tradução existentes; o Vue I18n não é necessário para selecionar esses arquivos.

```
npm ci
```

### Compila e recarrega automaticamente durante o desenvolvimento

```
npm run serve
```

### Compila e minimiza para produção

```
npm run build
```

### Verifica o código

```
npm run lint
```

Para aplicar as correções disponíveis, execute `npm run lint -- --fix`.

### Testa o app de produção

```
npx playwright install chromium
npm run build
npm test
```

Os testes do navegador abrangem a navegação pelos questionários, a pontuação, a seleção de idioma e os parâmetros de idioma
não compatíveis. Execute `npm audit --audit-level=low` para verificar
as dependências de execução e de desenvolvimento em busca de vulnerabilidades conhecidas.

### Personalizar a configuração

Consulte a [referência de configuração do Vite](https://vite.dev/config/).

Agradecimentos: agradecemos à versão original deste app de questionários: https://github.com/arpan45/simple-quiz-vue

## Implantação no Azure

Veja um guia passo a passo para começar:

1. Faça um fork do repositório do GitHub
Verifique se o código do seu aplicativo Web estático está no seu repositório do GitHub. Faça um fork deste repositório.

2. Criar um aplicativo Web estático do Azure
- Crie uma [conta do Azure](http://azure.microsoft.com)
- Acesse o [portal do Azure](https://portal.azure.com) 
- Clique em “Criar um recurso” e pesquise “Aplicativo Web estático”.
- Clique em “Criar”.

3. Configurar o aplicativo Web estático
- Noções básicas: Assinatura: selecione sua assinatura do Azure.
- Grupo de recursos: crie um novo grupo de recursos ou use um existente.
- Nome: forneça um nome para seu aplicativo Web estático.
- Região: escolha a região mais próxima dos seus usuários.

- #### Detalhes da implantação:
- Origem: selecione “GitHub”.
- Conta do GitHub: autorize o Azure a acessar sua conta do GitHub.
- Organização: selecione sua organização do GitHub.
- Repositório: escolha o repositório que contém seu aplicativo Web estático.
- Branch: selecione a branch da qual deseja fazer a implantação.

- #### Detalhes da compilação:
- Predefinições de compilação: escolha a estrutura com a qual seu app foi criado (por exemplo, React, Angular, Vue etc.).
- Local do app: especifique a pasta que contém o código do app (por exemplo, / se estiver na raiz).
- Local da API: se você tiver uma API, especifique o local dela (opcional).
- Local de saída: especifique a pasta onde a saída da compilação é gerada (por exemplo, build ou dist).

4. Revisar e criar
Revise suas configurações e clique em “Criar”. O Azure configurará os recursos necessários e criará um fluxo de trabalho do GitHub Actions no seu repositório.

5. Fluxo de trabalho do GitHub Actions
O Azure criará automaticamente um arquivo de fluxo de trabalho do GitHub Actions no seu repositório (.github/workflows/azure-static-web-apps-<name>.yml). Esse fluxo de trabalho cuidará do processo de compilação e implantação.

6. Monitorar a implantação
Acesse a guia “Actions” no seu repositório do GitHub.
Você deverá ver um fluxo de trabalho em execução. Esse fluxo de trabalho compilará e implantará seu aplicativo Web estático no Azure.
Quando o fluxo de trabalho for concluído, seu app estará disponível no URL do Azure fornecido.

### Exemplo de arquivo de fluxo de trabalho

Veja um exemplo de como o arquivo de fluxo de trabalho do GitHub Actions poderia ser:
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

### Recursos adicionais
- [Documentação do Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentação do GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->