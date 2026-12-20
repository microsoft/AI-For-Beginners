# בדיקות מקדימות למודלים

שתי בדיקות קטנות שעוזרות לתורם להראות, באמצעות ראיות מתוארכות, ש
אפשר להשתמש במודל בשיעור. הריצו אחת לפני שמיזוג או פרסום של דוגמה התלויה במודל
מתבצעים, ושמרו את הפלט עם בקשת המשיכה.

| כלי | על איזו שאלה הוא עונה | קובץ |
|---|---|---|
| בדיקה מקדימה של מחזור החיים | האם מודל הענן הזה, בגרסה, באזור ובסוג הפריסה המדויקים האלה, עדיין יסופק כעבור שישה חודשים קלנדריים מתאריך הבדיקה? | `lifecycle_preflight.py` |
| בדיקה מקדימה של Foundry Local | האם מותר להשתמש בכינוי הזה של Foundry Local בשיעור במחשב שבו מותקן ה-SDK שהוצמד? | `foundry_local_preflight.py` |

שני הכלים משתמשים בספרייה הסטנדרטית של Python בלבד. כל אחד מהם הוא אוסף של
פונקציות פשוטות שמקבלות תאריך ייחוס ונתונים ומחזירות החלטה עם
נימוקים, וכן ממשק שורת פקודה דק. בדיקת מחזור החיים המקדימה קוראת שני קובצי JSON
שאתם מספקים לה, ואינה מבצעת קריאות רשת. בדיקת Foundry Local המקדימה קוראת
קובצי קטלוג שמורים; רק בדיקת הגישוש האופציונלית `--live` משתמשת ב-SDK המותקן.
אף אחד מהכלים אינו מוריד מודל או מפעיל את השירות של Foundry Local.

| קוד יציאה | החלטה | משמעות |
|---|---|---|
| 0 | התקבל | כל פריט עבר את כל הכללים. |
| 1 | נדחה | לפחות כלל אחד דחה פריט. |
| 2 | לא בוצע | לא הוכח דבר: לא היו נתונים, לא היו כלי עבודה או שלא בוצעה התחברות. אין פירוש הדבר כישלון או אישור. גם שורת פקודה שאי אפשר לנתח מסתיימת בקוד 2. |

כל כלי מדפיס את תוצאת ה-JSON שלו ל-stdout וסיכום קצר ל-stderr. ב-
PowerShell קראו את קוד היציאה באמצעות `$LASTEXITCODE`. `--output PATH` כותב גם
את ה-JSON לקובץ בקידוד UTF-8.

תוצאה שהתקבלה היא רשומה מתוארכת, לא ערובה. ספקים יכולים לשנות לוח
זמנים, לרבות פרישה דחופה. הריצו שוב את הבדיקה המקדימה
לפני המיזוג ולפני הפרסום, לאחר מכן מדי חודש, ומיד
לאחר הודעה על מחזור החיים. בכוונה אין רשימה של מודלים "בטוחים":
הראיות הן ההחלטה. הבדיקות המקדימות אינן בודקות הרשאות, מכסות,
חיבורים או תמיכה בכלים של פריסת ענן.

## הרצת הבדיקות

משורש המאגר:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

הבדיקות אינן דורשות רשת, מינוי Azure או Foundry Local. הן משתמשות
בקבצים שבתיקייה `fixtures/` ובאובייקטים מדומים לבדיקה, ונכשלות אם בדיקה מקדימה פותחת
חיבור רשת. הן עוברות ב-Python 3.10, 3.11, 3.12, 3.13, 3.14 ו-3.15.2
(הופעלו רק ב-Windows, בתאריך 2026-12-12). חלק מהבדיקות כותבות תיקיות זמניות `scratch-*`
לצד קובצי הבדיקה ומסירות אותן; מחקו תיקיות שנותרו לאחר
הרצה שנקטעה.

## בדיקה מקדימה של מחזור החיים

### מה היא קובעת

עבור כל דוגמה שמופצת, הבדיקה המקדימה לוקחת את הצירוף של מודל, גרסה מדויקת,
מיקום, סוג פריסה ומדיניות שדרוג, ובודקת אותו מול רשומת מחזור חיים.
תלויות נסתרות (מעריך, מודל של כלי, הגדרת סוכן או
נתב) כפופים לאותם כללים, ותלות שנכשלת גורמת לדחיית הדוגמה. שם
פריסה או משתנה סביבה אינם מזהים של מודל: כתבו במפורש
למה הם נפתרים.

תאריך הסף הוא תאריך הייחוס בתוספת שישה חודשים קלנדריים, תוך הגבלה ליום האחרון
בחודש: 2026-12-11 נותן 2027-06-11 ו-2026-08-31 נותן 2027-02-28. דוגמה
מתקבלת רק כאשר גם ההוצאה משימוש וגם הפרישה מתרחשות
לאחר תאריך הסף. ציון דרך בתאריך הסף גורר דחייה. לאחר
הפרישה, בקשות למודל מחזירות `410 Gone`.

הכלי נכשל באופן סגור. יש שני סוגים של דחייה:

| סוג | מתי | מה התורם יכול לעשות |
|---|---|---|
| הוחרג | הראיות מצביעות על כך שהמודל אינו מתאים: שלב תצוגה מקדימה, מדור קודם, בתהליך הוצאה משימוש, הוצא משימוש או פרש; ציון דרך בתוך החלון; או מדיניות שדרוג או פריסה שעלולות לעבור לגרסה אחרת. | בחרו מודל אחר. |
| לא מאומת | הראיות חסרות, מיושנות, סותרות או מתייחסות לאזור, לסוג פריסה או לגרסה אחרים; או שהתאריך הוא גבול תחתון בלבד שאינו מאוחר מתאריך הסף. | תקנו את הראיות, או הציעו רק את התרגיל המקומי. |

### גבולות תחתונים ושלבים

רשומה יכולה לסמן תאריך כגבול תחתון, שמשמעותו "לא מוקדם יותר מ-". גבול תחתון
שמאוחר מתאריך הסף עובר; גבול שמצוין בתאריך הסף או לפניו אינו מאומת, כי
לא ידוע אם התאריך האמיתי מאוחר יותר. גבולות תחתונים מותרים רק כאשר
הרשומה מציינת ש `cloud` הוא `public` וש `fine_tuned` הוא `false`. השאלה אם
מפרסם פועל בהתאם למחזור חיים חריג היא החלטת הבודק, לא החלטת
הכלי.

אל תגזרו גבול תחתון מחישובי מדיניות בלבד. תאריך הפרישה שפורסם עבור
של `gpt-5.2` גרסה `2025-12-11` הוא 2027-06-08, שלושה ימים לפני
תאריך הגרסה בתוספת 18 חודשים (2027-06-11), ולכן תאריך שמחושב על סמך
המדיניות עשוי להיות מאוחר מהתאריך האמיתי. רשמו גבול תחתון רק כאשר
מסמך מבטיח אותו, וציינו את המסמך בראיות.

רק `GenerallyAvailable` (או `GA`) עוברים. גם Models API עשוי לדווח על
`Stable`, שהבדיקה המקדימה מתייחסת אליו כאל לא מאומת: אשרו את השלב בלוח
הפרישה ותעדו את `GenerallyAvailable` בצירוף הראיות.

### קלטים

שני קובצי JSON. קובצי הדוגמה שבתיקייה `fixtures/lifecycle/` מציגים את כל השדות.

המלאי הוא אובייקט עם רשימת `samples` פריטים (גם רשימה רגילה עובדת), פריט אחד
לכל דוגמה שמופצת:

| שדה | משמעות |
|---|---|
| `sample_path` | קובץ המחברת, הסקריפט או השיעור שמשתמש במודל. |
| `publisher` | אופציונלי. מפרסם המודל. |
| `model` | שם המודל כפי שהספק מפרסם אותו. |
| `version` | הגרסה המדויקת שנבדקה. `latest`, `default`, `auto` וערך ריק נדחים. |
| `location` | אזור Azure של הפריסה. |
| `deployment_type` | מק"ט הפריסה, לדוגמה `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` מתקבל גם). מדיניות שמאפשרת להעביר את הפריסה לגרסה אחרת נדחית. |
| `resolved_version` | אופציונלי. הגרסה שהפריסה מספקת כרגע. ערך השונה מ- `version` נדחה ככינוי שהועבר. |
| `dependencies` | אופציונלי. תלויות נסתרות, כל אחת עם `role` ושדות הצירוף הזהים, למשל מודל של מעריך. |

נתוני מחזור החיים הם אובייקט עם רשימת `records` רשומות (גם רשימה רגילה עובדת)
ו- `authenticated`:

| שדה | משמעות |
|---|---|
| `model`, `version`, `location`, `deployment_type` | הצירוף שהרשומה מתארת. רשומה של אזור או סוג פריסה אחרים אינה ראיה עבור המקרה הזה. |
| `cloud`, `fine_tuned` | נדרשים שניהם כדי לאפשר גבול תחתון: `public` ו- `false`. |
| `stage` | `GenerallyAvailable` או `GA` עוברים. `Preview` ו- `Legacy` מוחרגים, וכך גם `Deprecating`, `Deprecated` ו- `Retired`. |
| `deprecation_date`, `retirement_date` | תאריך כגון `2027-06-08` או תאריך ושעה. ערך חסר או לא תקין אינו מאומת. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` כאשר התאריך הוא גבול תחתון בלבד. |
| `deprecation_evidence`, `retirement_evidence` | טקסט המציין מה מקורו של כל תאריך. חובה. |
| `sources` | נדרש מקור אחד לפחות: קישור לתיעוד או הפקודה שהורצה. |
| `checked_utc` | תאריך UTC שבו הנתונים נקראו. בדיקה שקדמה לתאריך הייחוס ביותר מחודש קלנדרי אחד נחשבת מיושנת. |
| `authenticated` | הצהרה עצמית: הבדיקה המקדימה אינה יכולה לאמת זאת. `false` פירושו שהנתונים יוצאו ללא התחברות; הם אינם ראיה וההרצה היא לא בוצעה. |

### הריצו אותה

העבירו `--reference-date` כדי לקבל פלט זהה בכל יום; השמיטו אותו
כדי להשתמש בתאריך של היום לפי UTC.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

מלאי הרגרסיה מכיל את `gpt-5.2` הגרסה `2025-12-11`, `gpt-4o-mini`
גרסה `2024-07-18` ומודל של Mistral שההוצאה שלו משימוש מופיעה רק בהערת שוליים של
לוח הזמנים. שלושתם נדחים בתאריך הזה:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

נתונים שיוצאו ללא התחברות אינם ראיה. ההרצה היא לא
בוצעה ואינה מבצעת קריאת רשת:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

כדי לבדוק דוגמאות משלכם, הפנו את אותה פקודה לקבצים שלכם:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

גם מלאי ריק, קובץ חסר או בלתי קריא, וקובץ מחזור חיים ללא
רשומות מסומנים כלא בוצע, כי דבר לא נבדק.

### קריאת התוצאה

לכל דוגמה נוצרת רשומת בדיקה אחת ברשימת ה-JSON של `review_records` פריטים. הדביקו
את הרשומה בבקשת המשיכה.

| שדה ברשומת הבדיקה | מפתח JSON |
|---|---|
| נתיב לדוגמה | `sample_path` |
| מודל וגרסה | `model`, `version` ו- `resolved_version` |
| מיקום | `location` ו- `deployment_type` |
| שלב | `stage` |
| ראיות לשני ציוני הדרך | `deprecation.evidence` ו- `retirement.evidence`, כל אחד עם `date` ו- `basis` (`exact` או `lower_bound`) |
| מקורות | `sources` |
| תאריך בדיקה ב-UTC | `checked_utc` |
| בודק | `reviewer` |
| תאריך סף | `cutoff` |
| החלטה | `decision`, `rejection_kind` ו- `reasons` |
| הבדיקה הבאה | `next_review`: חודש אחד לאחר תאריך הייחוס, או מוקדם יותר כשציון דרך עומד להיכנס לחלון. רק לדוגמה שהתקבלה יש תאריך כזה. |

המפתח ברמה העליונה `network_calls` הוא תמיד `0`. זהו ערך קבוע, לא
מדידה: בדיקות ההגנה מוודאות שאף אחד מהכלים אינו מייבא מודול רשת
ושהרצה אינה פותחת שקע.

### איסוף נתונים לקריאה בלבד

השתמשו במקורות לקריאה בלבד וציינו אותם ב- `sources`:

- לוח הפרישה של המודלים ומדיניות הפרישה ב-Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  ו-
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- רשימת המודלים האזורית (Models - List, API 2024-10-01), המדווח על
  `lifecycleStatus` ו- `deprecation.inference`, תאריך הפרישה:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  שאילתת Azure CLI `az cognitiveservices model list --location <region>`
  קוראת מטא-נתונים של מודלים אזוריים. מבנה הפלט שלה לא אומת עבור
  הכלי הזה, ולכן העתיקו את הערכים ידנית ל-JSON וציינו את הפקודה
  כמקור.

לפי הפניה להרשאות של Learn, הצגת רשימת מודלים דורשת
`Microsoft.CognitiveServices/locations/models/read` והצגת רשימת פריסות
דורשת `Microsoft.CognitiveServices/accounts/deployments/read`. לתפקיד המובנה
Reader יש הרשאת `*/read` במישור הבקרה, ולכן הוא מכסה את שניהם. המידע הזה
מבוסס על התיעוד; הוא לא נבדק מול מינוי.

לעולם אל תכללו בקבצים האלה מפתחות, אסימונים, מזהי דייר או מינוי, או נקודות קצה.
הבדיקות סורקות את הקבצים שבתיקייה הזאת ומחפשות מזהי GUID, נתיבי משאבי Azure
ושמות מארחים של נקודות קצה, אסימוני bearer, מחרוזות דמויות מפתח ונתיבי פרופיל משתמש,
אך הן אינן יכולות לסרוק את הקבצים שלכם.

### אימות פריסה משותפת (מדריכים)

פריסה משותפת היא פריסה שכיתה ניגשת אליה דרך חיבור של פרויקט או
שער. השלבים האלה קוראים מטא-נתונים בלבד:

1. קראו את שם המודל, הגרסה והמפרסם של הפריסה (`properties.model`),
   את ה-SKU שלה (`sku.name`) ואת אפשרות השדרוג שלה (`properties.versionUpgradeOption`).
   ההפניה Deployments - List (API 2024-10-01) מתארת אותם:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   פקודת Azure CLI לרישום הפריסות לא אומתה כאן.
2. כתבו רשומת מלאי אחת. `deployment_type` הוא שם ה-SKU. ציינו את
   הגרסה שבדקתם ב `version` ואת הגרסה שהפריסה מגישה כעת
   ב `resolved_version`; אי-התאמה נדחית. מדיניות השדרוג חייבת להיות
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` ו
   `OnceCurrentVersionExpired` עשויה להעביר את הפריסה לגרסה אחרת, ו
   לפריסה ללא גרסה מפורשת מוגדרת ברירת מחדל שעשויה להשתנות.
3. פרטו את התלויות הנסתרות (מעריכי ציונים, מודלי כלים, הגדרות סוכנים,
   נתבים) בתור `dependencies`.
4. כשחיבור פרויקט או שער עומדים לפני המודל, בדקו
   את שני הקצוות ואת גרסת הקצה העורפי בפועל. חיבור פעיל אינו אישור
   למודל.
5. הריצו שוב את בדיקת הקדם לאחר כל שינוי בגרסה, באזור או ב-SKU, לאחר
   הודעה מהספק, ובכל חודש.

## בדיקת הקדם של Foundry Local

### מה נבדק

הבדיקות מתבצעות בסדר הזה. Python וה-SDK מגיעים מהסביבה, בדיקות הקטלוג
משני קובצי קטלוג שמורים, והבדיקה מגיעה מהרצה פעילה:

1. גרסת Python היא 3.11 עד 3.14, טווח הגרסאות של ה-SDK המקובע.
2. הגרסה המותקנת של `foundry-local-sdk` היא בדיוק הגרסה המקובעת.
3. הכינוי נמצא בקטלוג. לא מוחלף במודל אחר.
4. הכינוי וריאנט ה-CPU שלו מגיעים ממקור `Public` עם רישיון
   `apache-2.0` או `MIT` ; וברשומת וריאנט ה-CPU מופיע גודל להורדה. ה
   גודל מדווח כדי שהלומד יוכל לראות אותו לפני כל הורדה.
5. שיעור על סוכן מחייב שדגל הקריאה לכלים בקטלוג יהיה true. דגל false
   וגם דגל שאינו מדווח בקטלוג אינם כשירים.
6. הבדיקה עוברת. קבילות של מודל נקבעת לפי התנהגותו, לא לפי דגל: מודל
   עשוי לדווח שהדגל הוא true ועדיין להיכשל בסבב הקריאה לכלי. שיעור צ'אט
   מחייב תשובה קצרה, ושיעור על סוכן מחייב סבב קריאה לכלי.

ללא `--live` אין בדיקה, ולכן התוצאה הטובה ביותר היא NOT EXECUTED
(`probe_not_run`, או `sdk_not_installed` כאשר ה-SDK חסר). רק בדיקה שעברה היא
ACCEPTED. דחייה תמיד גוברת על סיבה של NOT EXECUTED, ושתיהן
מפורטות.

כינוי חסר נחשב כאן לדחייה. בשיעור, פִּתרו את הכינוי בקוד בזמן
הריצה ודלגו עם הודעה ברורה; לעולם אל תחליפו אותו במודל אחר.

### שמירת הקטלוג

הכלי קורא את הקטלוג משני קבצים שנשמרו מ-Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

ההרצה הראשונה של אותו CLI מפעילה את שירות Foundry Local ועשויה להוריד
ספקי ביצוע. בדיקת הקדם לעולם אינה מריצה את ה-CLI. Windows PowerShell 5.1
כותב בקידוד UTF-16 כשמפנים פלט באמצעות `>`; הכלי קורא UTF-8 בלבד ומדווח על
`catalog_unreadable` במקום לנחש.

### הרצת הבדיקה

שיעור על סוכן עם כינוי שדגל הקטלוג שלו הוא false:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

תאריך הבדיקה הוא התאריך של היום לפי UTC. במחשב הזה אין Foundry Local, ולכן
הדחייה מופיעה לצד הסיבה NOT EXECUTED. כינוי שעובר
כל בדיקות הקטלוג במחשב ללא Foundry Local הוא NOT EXECUTED, כלומר
לעולם לא כישלון ולעולם לא הורדה:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python וה-SDK

| Python | SDK מותקן | תוצאה |
|---|---|---|
| 3.11 עד 3.14 | `foundry-local-sdk` 2.4.1 | המשיכו לבדיקות הקטלוג. |
| 3.11 עד 3.14 | כל גרסה אחרת | REJECTED, `sdk_outside_pin`. |
| 3.11 עד 3.14 | אין | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ואילך, או גרסה נמוכה מ-3.11 | כל גרסה | REJECTED, `python_version_unsupported`. |

קבעו את גרסת ה-SDK בקובץ requirements של שיעור, כך:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

החבילות המוכנות להתקנה בגרסאות 2.4.1 ו-2.5.0 מצהירות על `Requires-Python: <3.15,>=3.11`. ללא
הסמן, pip ב-Python 3.15 פותר בשקט לגרסת 1.2.x הישנה (גרסה 1.2.4 נצפתה
במקום להיכשל. איתו, pip נכשל באופן מפורש. לעולם אל תריצו) : השם הזה הוא מציין מקום לא קשור של צד שלישי.
`pip install foundry-local`התקינו ממקור החבילות המאושר של הארגון שלכם. בדיקת הקדם מחמירה יותר
מ-pip's
: גרסת טרום-הפצה, גרסת פוסט-הפצה או גרסה מקומית כגון `==`היא
`2.4.1+cpu` בדיקות עשן שנרשמו בעת בחירת הגרסה המקובעת הראו שזרימת העבודה הרשמית של כלי מזג האוויר `sdk_outside_pin`.

השיבה נכון עם
ב-SDK בגרסאות 2.2.1, 2.3.0, 2.3.1, 2.4.0 `qwen2.5-0.5b` ו-2.4.1, וש-SDK 2.5.0 סירב לה. הריצו את הבדיקה הפעילה לפני שתשנו את
הגרסה המקובעת.
בדיקה פעילה

### עם

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

וללא קובצי קטלוג, רשימות הכינויים והווריאנטים מגיעות מה-SDK `--live` המותקן. כששני קובצי הקטלוג קיימים, הקבצים מספקים את הקטלוג וה-SDK
משמש רק לבדיקה.
מכוון את ה-SDK למטמון מודלים. `--cache-dir` הווריאנט חייב כבר להיות במטמון המקומי. וריאנט שאינו במטמון

- מדולג
  NOT EXECUTED, (ואינו מורד לעולם. `probe_skipped`) שיעור צ'אט עובר עם תשובה בת 1 עד 40 מילים.
- שיעור על סוכן עובר סבב עם כלי לקריאה בלבד,
- : המודל חייב לקרוא לכלי, להשתמש בשם הנכון וב
  `lookup_course_topic`ארגומנטים תקינים, החיפוש חייב למצוא את הנושא, והתשובה הסופית חייבת
  להשתמש בתוצאה.
  טקסט השגיאה של הבדיקה נחתך ל-500 תווים. הוא עשוי להכיל נתיבים מקומיים, לכן
- קראו אותו לפני שתשתפו אותו.
  בדיקת הקדם לעולם אינה קוראת לפונקציות SDK שמורידות מודל או
- ספקי ביצוע, רושמות מודל או מפעילות שירות אינטרנט. בדיקה נכשלת אם
  אחד מהשמות האלה מופיע בקוד.
  הנתיב הפעיל לא הורץ מול SDK אמיתי. ראו בסוף הקובץ הזה.
- מחזור החיים של מודלים מקומיים

### לא נמצאו מדיניות מחזור חיים או מדיניות הוצאה משימוש של Foundry Local. תעדו "לא נמצאה הודעה

כזו" יחד עם התאריך והמקורות שבדקתם בבקשת המיזוג, ובדקו שוב לפני הפרסום ובכל חודש. בדיקת הקדם אינה יכולה לעשות זאת
עבורכם. היא יכולה רק לזהות שכינוי הוסר מהקטלוג
כינוי
מוסיף את האזהרה (`alias_missing`).

: העדיפו משפחה חדשה יותר בדוגמאות `phi-3` חדשות. זו העדפת עדכניות, לא הודעת הוצאה משימוש, ואזהרה `older_family`לעולם אינה משנה את ההחלטה.
כללים והבדיקות שלהם
לכל כלל, סיבה של NOT EXECUTED ואזהרה יש בדיקה בשם

## ובתוספת קוד ה

. בדיקת הגנה ב `test_` נכשלת כאשר הטבלאות האלה וקוד ה
אינם תואמים. `tests/test_guards.py` כללי מחזור חיים
כלל

### סוג

| משמעות | בדיקה | לא מאומת | נתיב הדוגמה, המודל, המיקום או סוג הפריסה חסרים. |
|---|---|---|---|
| `inventory_incomplete` | לא מאומת | הגרסה ריקה, latest, default או auto, ולא הגרסה המדויקת שנבדקה. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | לא נכלל | הפריסה נפתרת לגרסה שונה מזו שנבדקה. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | לא נכלל | מדיניות השדרוג יכולה להעביר את הפריסה לגרסה אחרת. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | לא מאומת | לא מתועדת מדיניות שדרוג. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | לא מאומת | אין רשומת מחזור חיים עבור המודל והגרסה. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | לא מאומת | הרשומות מכסות מיקום אחר, ולכן אין ראיות עבור המיקום הזה. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | לא מאומת | הרשומות מכסות סוג פריסה אחר, ולכן אין ראיות עבור סוג זה. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | לא מאומת | שתי רשומות עבור אותה קבוצת ערכים אינן מסכימות לגבי השלב או התאריכים. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | לא נכלל | השלב הוא תצוגה מקדימה. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | לא נכלל | השלב הוא מדור קודם. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | לא נכלל | השלב הוא בתהליך הוצאה משימוש, הוצא משימוש או הוצא משירות. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | לא מאומת | השלב אינו זמינות כללית ואינו שלב שבדיקת הקדם מכירה | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | למשל Stable | לא מאומת (תאריך ההוצאה משימוש חסר או אינו תאריך.). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | לא מאומת | תאריך ההוצאה משירות חסר או אינו תאריך. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | לא נכלל | ההוצאה משימוש חלה בתאריך הסף או לפניו | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | לא מאומת כאשר התאריך הוא גבול תחתון | לא נכלל (ההוצאה משירות חלה בתאריך הסף או לפניו). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | לא מאומת כאשר התאריך הוא גבול תחתון | לא מאומת (גבול תחתון תקף רק עבור הענן הציבורי ומודל שאינו מכוונן-עדין.). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | לא מאומת | לאבן דרך אין טקסט ראיות המציין מהיכן הגיע התאריך שלה. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | לא מאומת | הרשומה אינה מפרטת מקור. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | לא מאומת | תאריך הבדיקה לפי UTC חסר, אינו תאריך או מאוחר מתאריך הייחוס. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | לא מאומת | הבדיקה ישנה ביותר מחודש קלנדרי אחד מתאריך הייחוס. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | לא נכלל, או לא מאומת כאשר התלות היא | תלות נסתרת | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | מעריך ציונים, מודל כלי, הגדרת סוכן, נתב | נכשלו באותם כללים. (מחזור חיים: NOT EXECUTED) סיבה | `LifecycleRuleTests.test_ineligible_dependency` |

### סוג

| משמעות | בדיקה | לא בוצע | המלאי אינו מפרט דוגמה שסופקה, ולכן שום דבר לא נבדק. |
|---|---|---|---|
| `no_inventory` | לא בוצע | אין רשומות מחזור חיים, ולכן אין ראיות שניתן לספק. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | לא בוצע | נתוני מחזור החיים יוצאו ללא כניסה לחשבון; הם אינם ראיות. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | לא בוצע | קובץ נתונים חסר, אינו JSON בקידוד UTF-8 או שמבנהו שגוי. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | כללי Foundry Local | כלל | `LifecycleNotExecutedTests.test_data_unreadable` |

### סוג

| משמעות | בדיקה | נדחה | גרסת Python מחוץ לטווח 3.11 עד 3.14, טווח הגרסאות של ה-SDK המקובע. |
|---|---|---|---|
| `python_version_unsupported` | נדחה | הגרסה המותקנת של foundry-local-sdk אינה בדיוק הגרסה המקובעת. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | נדחה | הכינוי אינו בקטלוג. לא מוחלף במודל אחר. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | נדחה | רשומת הכינוי או וריאנט ה-CPU שלו אינם ממקור Public. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | נדחה | הרישיון חסר או אינו apache-2.0 או MIT. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | נדחה | לכינוי אין וריאנט CPU. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | נדחה | ברשומת וריאנט ה-CPU לא מצוין גודל להורדה. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | נדחה | ברשומת וריאנט ה-CPU לא מצוין גודל להורדה. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | נדחה | שיעור לסוכנים דורש קריאה לכלים, ודגל הקטלוג הוא false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | נדחה | שיעור לסוכנים דורש קריאה לכלים, ובקטלוג אין דגל. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | נדחה | הבדיקה הורצה והמודל לא עבר אותה, בלי קשר לערך הדגל. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: לא הורץ

| סיבה | סוג | מה המשמעות | בדיקה |
|---|---|---|---|
| `sdk_not_installed` | לא הורץ | החבילה foundry-local-sdk אינה מותקנת, ולכן אין כאן Foundry Local. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | לא הורץ | לא סופקו נתוני קטלוג. יש להעביר את שני קובצי הקטלוג או להשתמש ב-‎--live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | לא הורץ | קובץ קטלוג חסר, אינו JSON בקידוד UTF-8 או שמבנהו שגוי. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | לא הורץ | לא התבקשה בדיקה חיה. יש להעביר ‎--live כשהווריאנט שמור במטמון. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | לא הורץ | הווריאנט אינו נמצא במטמון המודלים המקומי; בדיקת הקדם הזאת אינה מורידה דבר. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | לא הורץ | לא ניתן היה לפתוח את סביבת הריצה החיה. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: אזהרות

| אזהרה | סוג | מה המשמעות | בדיקה |
|---|---|---|---|
| `older_family` | אזהרה | משפחת phi-3 ישנה יותר; בדוגמאות חדשות עדיף להשתמש במשפחה חדשה יותר. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | אזהרה | הבדיקה הסתיימה, אך סגירת ה-SDK נכשלה. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## מקרים נוספים והבדיקות שלהם

| מקרה | בדיקה |
|---|---|
| צירוף זכאי שיש לו ראיות ושני אבני הדרך שלו מאוחרות יותר מתקבל | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| אבן דרך שחלה בתאריך הסף נדחית | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| גבול תחתון שחל יום אחד אחרי תאריך הסף מתקבל | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| אם אחת מאבני הדרך חלה בתוך החלון, הדוגמה נדחית | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| תאריך הסף מוגבל ליום האחרון בחודש | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` גרסה 2025-12-11, שהוצאה משימוש ב-2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` גרסה 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| הוצאה משימוש שמופיעה רק בהערת שוליים | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| כל נתון בדיקה לדחייה מפעיל כלל משלו | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| מדגם שהמעריך שלו כבר הוצא משימוש נדחה | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| ייצוא ללא אימות: לא הורץ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| כל תוצאת מחזור חיים מדווחת על אפס קריאות רשת | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| שיעור צ'אט מתקבל רק לאחר בדיקה מוצלחת | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| שיעור לסוכנים מתקבל רק לאחר הלוך ושוב מוצלח עם כלי | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| במחשב ללא Foundry Local, הבדיקה אינה מורצת ושום דבר לא נפתח | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| הרצה חיה משאירה וריאנט שאינו במטמון ללא שינוי | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## נתוני בדיקה

כל נתוני הבדיקה הם JSON לא מקוון עם `description`. אף אחד מהם אינו מכיל דייר,
מינוי, שם פריסה, מפתח או נקודת קצה.

| נתון בדיקה | תוכן |
|---|---|
| `lifecycle/records.json` | רשומות מחזור החיים. ה- `gpt-5.2`, `gpt-4o-mini` ו- `mistral-document-ai-2512` רשומות מכילות ערכים שנקראו מרשימת המודלים האזורית ומלוח הזמנים להוצאה משימוש ב-2026-12-11 (ה- `gpt-5.2` ההוצאה משימוש היא גבול תחתון). כל `example-*` רשומה היא סינתטית. |
| `lifecycle/records_unauthenticated.json` | ייצוא שנעשה ניסיון לבצע ללא כניסה לחשבון. |
| `lifecycle/inventory_eligible.json` | דוגמאות סינתטיות שמתקבלות ב-2026-12-11. |
| `lifecycle/inventory_regression.json` | שלוש דוגמאות הרגרסיה, כולן נדחות ב-2026-12-11. |
| `lifecycle/inventory_rejections.json` | דוגמאות סינתטיות, שכל אחת מהן מפעילה כלל אחד. |
| `lifecycle/inventory_empty.json` | אין דוגמאות: לא הורץ. |
| `foundry_local/aliases.json` | המבנה של `foundry model list -o json`: תשע רשומות שהועתקו מייצוא אמיתי ושלוש רשומות סינתטיות `example-*` עבור כללי המקור, הרישיון והגודל. |
| `foundry_local/variants.json` | המבנה של `foundry model list --variants -o json`, עם אותה חלוקה בין רשומות אמיתיות לסינתטיות. |
| `foundry_local/environments.json` | צירופים מוגדרים של Python ו-SDK, כולל Python 3.15 ו-SDK בגרסאות 2.5.0 ו-1.2.4. אלה תיאורים, לא מפרשי Python אמיתיים. |
| `foundry_local/probe_results.json` | תוצאות בדיקה ששימשו כתחליפים בבדיקות. שתי הכשלונות תועדו ב-SDK 2.5.0; התצורות של הצלחה ושל היעדר מטמון נבנו לצורך הבדיקה. |

הנתיבים ברשימות הם מצייני מקום, לא קבצים במאגר הזה.
התאריכים ברשומות האמיתיות נקראו ב-2026-12-11 ויתיישנו: יש לרענן
אותם מהמקורות לפני שמסתמכים עליהם לצורך החלטה חדשה.

## מה לא אומת

- בדיקת Foundry Local החיה לא הורצה מול SDK אמיתי. הבדיקות
  בודקות אותה רק באמצעות SDK מדומה (`tests/_fake_sdk.py`).
- לא אומת אם אתחול ה-SDK או הצגת הקטלוג שלו יוצרים
  בקשות רשת. יש להתייחס אל `--live` כאילו הוא עשוי להשתמש ברשת.
- לא אומת האופן שבו קטלוג ה-SDK ממופה ל- `Public` מקור. בהרצה מתועדת אחת ה-SDK הציג 52 כינויים, בעוד ה-CLI הציג 53, ללא
  . קטלוג חי מדווח על הכינוי הזה כ-
  `deepseek-r1-1.5b`וייצוא `alias_missing` של CLI כ-
  . שניהם נדחים. `no_cpu_variant`נבדק.
- תצורות הפלט של `az cognitiveservices model list` ושל פקודה ש-
  מציגה פריסות אינן מאומתות.
- הכשלונות שתועדו השתמשו ב-SDK 2.5.0, ולא בגרסה 2.4.1 המקובעת. בדיקת ה-
  `lookup_course_topic` לא הורצה בגרסה 2.4.1.
- מניחים וריאנט CPU אחד לכל כינוי: הראשון שמופיע ברשימה.
- תאריך ושעה ללא היסט נקראים כ-UTC.
- בדיקות ההגנה הן אמצעי התראה, לא הוכחות. הן בוחנות ייבואים ושמות, ו
  אינן יכולות להראות שאף נתיב קוד אינו מגיע לרשת.
- הבדיקות הורצו רק ב-Windows, ב-Python מגרסה 3.10 עד 3.15.2. מקרה Python 3.15
  של בדיקת הקדם של Foundry Local נבדק באמצעות סביבת עבודה מתוארת,
  ולא באמצעות SDK במפרש Python 3.15 אמיתי, מכיוון שה-SDK המקובע אינו
  תומך ב-3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->