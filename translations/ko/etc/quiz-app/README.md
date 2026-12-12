# 퀴즈

이 퀴즈는 AI 커리큘럼의 강의 전·후 퀴즈이며, 다음 위치에서 확인할 수 있습니다 https://aka.ms/ai-beginners

## 번역된 퀴즈 세트 추가

퀴즈 번역을 추가하려면 다음 폴더에 이에 대응하는 퀴즈 구조를 만드세요: `assets/translations` 폴더. 기준 퀴즈는 다음 위치에 있습니다: `assets/translations/en`. 퀴즈는 수업별로 여러 그룹으로 나뉩니다. 번호가 올바른 퀴즈 섹션과 일치하는지 확인하세요. 이 커리큘럼에는 총 40개의 퀴즈가 있으며, 번호는 0부터 시작합니다.

번역을 수정한 후 번역 폴더의 index.js 파일을 수정하여 다음 규칙에 따라 모든 파일을 가져오세요: `en`.

다음 파일을 수정하세요: `index.js` 다음 위치에 있는 `assets/translations` 새로 번역한 파일을 가져오도록 하세요.

그런 다음 다음 위치의 드롭다운을 수정하세요: `App.vue` 이 앱에 언어를 추가하세요. 현지화된 약어를 해당 언어의 폴더 이름과 일치시키세요.

마지막으로 번역된 강의에 퀴즈 링크가 있다면, 다음 현지화 값을 쿼리 매개변수로 포함하도록 모두 수정하세요: `?loc=fr` 예를 들면 다음과 같습니다.

## 프로젝트 설정

Node.js 24 LTS를 사용하세요. 이 앱은 Vue 3와 Vite를 사용합니다. 퀴즈 텍스트는
기존 번역 파일에 저장되며, 이 파일을 선택하는 데 Vue I18n은 필요하지 않습니다.

```
npm ci
```

### 개발용 컴파일 및 핫 리로드

```
npm run serve
```

### 프로덕션용 컴파일 및 최소화

```
npm run build
```

### 코드 검사

```
npm run lint
```

사용 가능한 수정 사항을 적용하려면 다음을 실행하세요: `npm run lint -- --fix`.

### 프로덕션 앱 테스트

```
npx playwright install chromium
npm run build
npm test
```

브라우저 테스트는 퀴즈 탐색, 점수 계산, 언어 선택 및
지원되지 않는 언어 매개변수를 다룹니다. 다음을 실행하여 `npm audit --audit-level=low` 확인하세요
런타임 및 개발 종속성 모두에 알려진 취약점이 있는지 확인합니다.

### 구성 사용자 지정

다음을 참조하세요: [Vite 구성 참고 자료](https://vite.dev/config/).

감사의 말: 이 퀴즈 앱의 원본 버전을 제공해 주신 분께 감사드립니다: https://github.com/arpan45/simple-quiz-vue

## Azure에 배포

시작하는 데 도움이 되는 단계별 안내입니다:

1. GitHub 리포지토리를 포크합니다
정적 웹 앱 코드가 GitHub 리포지토리에 있는지 확인하세요. 이 리포지토리를 포크하세요.

2. Azure Static Web App 만들기
- 다음을 만들고 [Azure 계정](http://azure.microsoft.com)
- 다음으로 이동합니다: [Azure 포털](https://portal.azure.com) 
- “리소스 만들기”를 클릭하고 “Static Web App”을 검색합니다.
- “만들기”를 클릭합니다.

3. Static Web App 구성
- 기본 사항: 구독: Azure 구독을 선택합니다.
- 리소스 그룹: 새 리소스 그룹을 만들거나 기존 리소스 그룹을 사용합니다.
- 이름: 정적 웹 앱의 이름을 입력합니다.
- 지역: 사용자와 가장 가까운 지역을 선택합니다.

- #### 배포 세부 정보:
- 원본: “GitHub”를 선택합니다.
- GitHub 계정: Azure가 GitHub 계정에 액세스하도록 권한을 부여합니다.
- 조직: GitHub 조직을 선택합니다.
- 리포지토리: 정적 웹 앱이 포함된 리포지토리를 선택합니다.
- 브랜치: 배포할 브랜치를 선택합니다.

- #### 빌드 세부 정보:
- 빌드 사전 설정: 앱을 빌드하는 데 사용한 프레임워크를 선택합니다 (예: React, Angular, Vue 등).
- 앱 위치: 앱 코드가 들어 있는 폴더를 지정합니다 (예: / 루트 폴더에 있는 경우).
- API 위치: API가 있는 경우 해당 위치를 지정합니다 (선택 사항).
- 출력 위치: 빌드 출력이 생성되는 폴더를 지정합니다 (예: build 또는 dist).

4. 검토 및 만들기
설정을 검토하고 “만들기”를 클릭합니다. Azure가 필요한 리소스를 설정하고 리포지토리에 GitHub Actions 워크플로를 만듭니다.

5. GitHub Actions 워크플로
Azure가 리포지토리에 GitHub Actions 워크플로 파일을 자동으로 만듭니다 (.github/workflows/azure-static-web-apps-<name>.yml). 이 워크플로가 빌드 및 배포 프로세스를 처리합니다.

6. 배포 모니터링
GitHub 리포지토리의 “Actions” 탭으로 이동합니다.
워크플로가 실행 중인 것을 확인할 수 있습니다. 이 워크플로는 정적 웹 앱을 빌드하여 Azure에 배포합니다.
워크플로가 완료되면 제공된 Azure URL에서 앱을 이용할 수 있습니다.

### 워크플로 파일 예시

GitHub Actions 워크플로 파일은 다음과 같은 형태일 수 있습니다:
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

### 추가 리소스
- [Azure Static Web Apps 문서](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions 문서](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->