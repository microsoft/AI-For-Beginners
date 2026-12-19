# חידונים

החידונים האלה הם החידונים שלפני ההרצאה ואחריה בתוכנית הלימודים של AI בכתובת https://aka.ms/ai-beginners

## הוספת קבוצת חידונים מתורגמת

כדי להוסיף תרגום לחידון, צרו מבני חידון תואמים בתיקיות `assets/translations` התיקיות. החידונים הקנוניים נמצאים ב- `assets/translations/en`. החידונים מחולקים לכמה קבוצות לפי שיעור. הקפידו להתאים את המספור למקטע החידון המתאים. בתוכנית הלימודים יש 48 חידונים: חידון לפני ההרצאה וחידון אחריה לכל אחד מ-24 השיעורים.

לאחר עריכת התרגומים, ערכו את הקובץ index.js בתיקיית התרגום כדי לייבא את כל הקבצים בהתאם למוסכמות שב- `en`.

ערכו את הקובץ `index.js` שנמצא ב- `assets/translations` כדי לייבא את הקבצים המתורגמים החדשים.

לאחר מכן, ערכו את הרשימה הנפתחת שב- `App.vue` באפליקציה הזו כדי להוסיף את השפה שלכם. התאימו את הקיצור המקומי לשם התיקייה של השפה שלכם.

לבסוף, ערכו את כל הקישורים לחידונים בשיעורים המתורגמים, אם יש כאלה, כדי לכלול את ההתאמה המקומית הזו כפרמטר שאילתה: `?loc=fr` לדוגמה.

## הגדרת הפרויקט

השתמשו ב-Node.js 24 LTS. האפליקציה משתמשת ב-Vue 3 וב-Vite. טקסט החידונים נשמר בקובצי התרגום
הקיימים; אין צורך ב-Vue I18n כדי לבחור את הקבצים האלה.

```
npm ci
```

### קומפילציה וטעינה מחדש אוטומטית לצורכי פיתוח

```
npm run serve
```

### קומפילציה ומזעור לצורכי הפקה

```
npm run build
```

### בדיקת קוד

```
npm run lint
```

כדי להחיל תיקונים זמינים, הריצו `npm run lint -- --fix`.

### בדיקת אפליקציית ההפקה

```
npx playwright install chromium
npm run build
npm test
```

בדיקות הדפדפן מכסות ניווט בחידון, ניקוד, בחירת שפה ופרמטרים של שפות
שאינן נתמכות. הריצו `npm audit --audit-level=low` כדי לבדוק אם יש פגיעויות ידועות בתלויות זמן הריצה ובתלויות הפיתוח.
גם את התלויות בזמן הריצה וגם את תלויות הפיתוח לאיתור פגיעויות ידועות.

### התאמה אישית של התצורה

עיינו ב- [מדריך העזר לתצורת Vite](https://vite.dev/config/).

תודות: תודה ליוצרים של הגרסה המקורית של אפליקציית החידונים הזו: https://github.com/arpan45/simple-quiz-vue

## פריסה ב-Azure

הנה מדריך שלב אחר שלב שיעזור לכם להתחיל:

1. צרו הסתעפות ממאגר GitHub
ודאו שקוד אפליקציית האינטרנט הסטטית נמצא במאגר GitHub שלכם. צרו הסתעפות של המאגר הזה.

2. יצירת אפליקציית אינטרנט סטטית ב-Azure
- צרו גם [חשבון Azure](http://azure.microsoft.com)
- עברו אל [פורטל Azure](https://portal.azure.com) 
- לחצו על “Create a resource” וחפשו “Static Web App”.
- לחצו על “Create”.

3. הגדרת אפליקציית האינטרנט הסטטית
- פרטים בסיסיים: מנוי: בחרו את מנוי Azure שלכם.
- קבוצת משאבים: צרו קבוצת משאבים חדשה או השתמשו בקבוצה קיימת.
- שם: תנו שם לאפליקציית האינטרנט הסטטית שלכם.
- אזור: בחרו את האזור הקרוב ביותר למשתמשים שלכם.

- #### פרטי פריסה:
- מקור: בחרו “GitHub”.
- חשבון GitHub: העניקו ל-Azure הרשאה לגשת לחשבון GitHub שלכם.
- ארגון: בחרו את ארגון GitHub שלכם.
- מאגר: בחרו את המאגר שמכיל את אפליקציית האינטרנט הסטטית שלכם.
- ענף: בחרו את הענף שממנו תרצו לפרוס.

- #### פרטי בנייה:
- הגדרות בנייה מראש: בחרו את המסגרת שעליה מבוססת האפליקציה שלכם (לדוגמה, React, Angular, Vue וכדומה.).
- מיקום האפליקציה: ציינו את התיקייה שמכילה את קוד האפליקציה שלכם (לדוגמה, / אם הוא נמצא בתיקיית השורש).
- מיקום ה-API: אם יש לכם API, ציינו את המיקום שלו (אופציונלי).
- מיקום הפלט: ציינו את התיקייה שבה נוצר פלט הבנייה (לדוגמה, build או dist).

4. סקירה ויצירה
בדקו את ההגדרות ולחצו על “Create”. Azure תגדיר את המשאבים הנחוצים ותיצור תהליך עבודה של GitHub Actions במאגר שלכם.

5. תהליך עבודה של GitHub Actions
Azure תיצור אוטומטית קובץ של תהליך עבודה ב-GitHub Actions במאגר שלכם (.github/workflows/azure-static-web-apps-<name>.yml). תהליך העבודה הזה יטפל בתהליך הבנייה והפריסה.

6. מעקב אחר הפריסה
עברו אל הכרטיסייה “Actions” במאגר GitHub שלכם.
אתם אמורים לראות תהליך עבודה שפועל. תהליך העבודה הזה יבנה את אפליקציית האינטרנט הסטטית שלכם ויפרוס אותה ב-Azure.
כשתהליך העבודה יסתיים, האפליקציה שלכם תהיה זמינה בכתובת Azure שסופקה.

### דוגמה לקובץ תהליך עבודה

הנה דוגמה לאופן שבו עשוי להיראות קובץ תהליך העבודה של GitHub Actions:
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

### משאבים נוספים
- [תיעוד Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [תיעוד GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->