# Modellvorabprüfungen

Zwei kleine Prüfungen, mit denen Mitwirkende anhand datierter Nachweise zeigen können, dass ein
Modell in einer Lektion verwendet werden darf. Führen Sie eine Prüfung aus, bevor ein davon abhängiges Beispiel
zusammengeführt oder veröffentlicht wird, und bewahren Sie die Ausgabe beim Pull Request auf.

| Tool | Beantwortete Frage | Datei |
|---|---|---|
| Lebenszyklus-Vorabprüfung | Wird dieses Cloudmodell in genau dieser Version, Region und diesem Bereitstellungstyp sechs Kalendermonate nach dem Prüftermin noch bereitgestellt? | `lifecycle_preflight.py` |
| Foundry-Local-Vorabprüfung | Darf dieser Foundry-Local-Alias in einer Lektion auf einem Rechner mit dem festgelegten SDK verwendet werden? | `foundry_local_preflight.py` |

Beide Tools verwenden ausschließlich die Python-Standardbibliothek. Jedes besteht aus einfachen
Funktionen, die ein Referenzdatum und Daten entgegennehmen und eine Entscheidung mit
Begründungen zurückgeben, sowie einer schlanken Befehlszeilenschnittstelle. Die Lebenszyklus-Vorabprüfung liest zwei JSON-Dateien,
die Sie bereitstellen, und stellt keine Netzwerkverbindung her. Die Foundry-Local-Vorabprüfung liest
gespeicherte Katalogdateien; nur die optionale `--live` Prüfung verwendet das installierte SDK.
Keines der Tools lädt ein Modell herunter oder startet den Foundry-Local-Dienst.

| Exitcode | Entscheidung | Bedeutung |
|---|---|---|
| 0 | AKZEPTIERT | Jeder Eintrag hat alle Regeln erfüllt. |
| 1 | ABGELEHNT | Mindestens eine Regel hat einen Eintrag abgelehnt. |
| 2 | NICHT AUSGEFÜHRT | Es wurde nichts nachgewiesen: Es gab keine Daten, keine Tools oder keine Anmeldung. Dies ist weder ein Fehler noch eine Genehmigung. Auch eine nicht parsebare Befehlszeile führt zum Exitcode 2. |

Jedes Tool gibt sein JSON-Ergebnis auf stdout und eine kurze Zusammenfassung auf stderr aus. In
PowerShell lesen Sie den Exitcode aus `$LASTEXITCODE`. `--output PATH` schreibt außerdem
das JSON in eine UTF-8-Datei.

Ein akzeptiertes Ergebnis ist ein datierter Nachweis, keine Garantie. Anbieter können einen
Zeitplan ändern, auch durch eine Notfallabkündigung. Führen Sie die Vorabprüfung erneut
vor dem Zusammenführen und vor der Veröffentlichung, danach monatlich und unmittelbar
nach einer Lebenszyklusmitteilung aus. Bewusst gibt es keine Liste „sicherer“ Modelle: Der
Nachweis ist die Entscheidung. Die Vorabprüfungen prüfen weder Berechtigungen noch Kontingent,
Verbindungen oder Toolunterstützung einer Cloudbereitstellung.

## Tests ausführen

Führen Sie im Stammverzeichnis des Repositorys Folgendes aus:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Die Tests benötigen weder Netzwerk noch Azure-Abonnement noch Foundry Local. Sie verwenden
die Dateien in `fixtures/` und Test-Doubles und schlagen fehl, wenn eine Vorabprüfung eine
Netzwerkverbindung öffnet. Sie bestehen unter Python 3.10, 3.11, 3.12, 3.13, 3.14 und 3.15.2
(nur unter Windows ausgeführt, am 2026-12-12). Einige Tests erstellen kurzlebige `scratch-*`
Ordner neben den Testdateien und entfernen sie. Löschen Sie Ordner, die nach einem
unterbrochenen Lauf zurückbleiben.

## Lebenszyklus-Vorabprüfung

### Was sie entscheidet

Für jedes ausgelieferte Beispiel nimmt die Vorabprüfung das Tupel aus Modell, genauer Version,
Standort, Bereitstellungstyp und Aktualisierungsrichtlinie und prüft es anhand eines Lebenszyklus-
eintrags. Verborgene Abhängigkeiten (wie ein Bewertungsmodell, ein Toolmodell, eine Agentendefinition oder ein
Router) unterliegen denselben Regeln, und eine Abhängigkeit, die eine Prüfung nicht besteht, führt zur Ablehnung des Beispiels. Ein
Bereitstellungsname oder eine Umgebungsvariable ist keine Modellidentität: Halten Sie fest,
worauf sie aufgelöst wird.

Der Stichtag ist das Referenzdatum plus sechs Kalendermonate, begrenzt auf den letzten Tag
des Monats: Aus 2026-12-11 wird 2027-06-11 und aus 2026-08-31 wird 2027-02-28. Ein
Beispiel wird nur akzeptiert, wenn sowohl die Veraltung als auch die Außerbetriebnahme
nach dem Stichtag liegen. Ein Meilenstein am Stichtag wird abgelehnt. Nach der
Außerbetriebnahme geben Anfragen an das Modell `410 Gone`.

Das Tool lehnt im Zweifel ab. Es gibt zwei Arten der Ablehnung:

| Art | Wann | Was der Mitwirkende tun kann |
|---|---|---|
| ausgeschlossen | Die Nachweise zeigen, dass das Modell ungeeignet ist: eine Preview-, Legacy-, Veraltungs-, abgekündigte oder außer Betrieb genommene Phase, ein Meilenstein innerhalb des Zeitraums oder eine Aktualisierungsrichtlinie bzw. Bereitstellung, die zu einer anderen Version führen kann. | Wählen Sie ein anderes Modell. |
| nicht verifiziert | Die Nachweise fehlen, sind veraltet oder widersprüchlich, beziehen sich auf eine andere Region, einen anderen Bereitstellungstyp oder eine andere Version, oder ein Datum ist nur eine Untergrenze, die nicht nach dem Stichtag liegt. | Korrigieren Sie die Nachweise oder bieten Sie nur die lokale Übung an. |

### Untergrenzen und Phasen

Ein Eintrag kann ein Datum als Untergrenze kennzeichnen, also als „nicht früher als“. Eine
Untergrenze nach dem Stichtag besteht die Prüfung; eine Untergrenze am oder vor dem Stichtag ist nicht verifiziert, weil
das tatsächliche Datum bekanntermaßen nicht später liegt. Untergrenzen sind nur zulässig, wenn der
Eintrag angibt, dass `cloud` ist `public` und `fine_tuned` ist `false`. Ob ein
Anbieter einem außergewöhnlichen Lebenszyklus folgt, entscheidet der Prüfer, nicht
das Tool.

Leiten Sie eine Untergrenze nicht allein aus Richtlinienberechnungen ab. Das veröffentlichte
Außerbetriebnahmedatum von `gpt-5.2` Version `2025-12-11` ist der 2027-06-08, drei Tage vor
dem Datum, das sich aus dem Versionsdatum plus 18 Monaten ergibt (2027-06-11), sodass ein anhand der
Richtlinie berechnetes Datum später als das tatsächliche liegen kann. Erfassen Sie eine Untergrenze nur, wenn ein
Dokument sie garantiert, und nennen Sie dieses Dokument in den Nachweisen.

Nur `GenerallyAvailable` (oder `GA`) wird akzeptiert. Die Models API kann auch
`Stable`melden, was die Vorabprüfung als nicht verifiziert behandelt: Bestätigen Sie die Phase im
Außerbetriebnahmezeitplan und erfassen Sie `GenerallyAvailable` zusammen mit den Nachweisen.

### Eingaben

Zwei JSON-Dateien. Die Beispieldateien in `fixtures/lifecycle/` zeigen alle Felder.

Das Inventar ist ein Objekt mit einer `samples` Liste (Auch eine einfache Liste ist zulässig), mit jeweils einem
Eintrag pro ausgeliefertem Beispiel:

| Feld | Bedeutung |
|---|---|
| `sample_path` | Das Notebook, Skript oder die Unterrichtsdatei, in der das Modell verwendet wird. |
| `publisher` | Optional. Der Modellanbieter. |
| `model` | Der Modellname, unter dem der Anbieter das Modell veröffentlicht. |
| `version` | Die genau geprüfte Version. `latest`, `default`, `auto` und ein leerer Wert werden abgelehnt. |
| `location` | Die Azure-Region der Bereitstellung. |
| `deployment_type` | Die Bereitstellungs-SKU, zum Beispiel `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` wird ebenfalls akzeptiert). Eine Richtlinie, die die Bereitstellung auf eine andere Version umstellen kann, wird abgelehnt. |
| `resolved_version` | Optional. Die Version, die die Bereitstellung derzeit bereitstellt. Ein anderer Wert als `version` wird als verschobener Alias abgelehnt. |
| `dependencies` | Optional. Verborgene Abhängigkeiten, jeweils mit einem `role` und denselben Tupelfeldern, zum Beispiel einem Bewertungsmodell. |

Die Lebenszyklusdaten sind ein Objekt mit einer `records` Liste (Auch eine einfache Liste ist zulässig)
und `authenticated`:

| Feld | Bedeutung |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Das Tupel, auf das sich der Eintrag bezieht. Ein Eintrag für eine andere Region oder einen anderen Bereitstellungstyp ist hierfür kein Nachweis. |
| `cloud`, `fine_tuned` | Beides ist erforderlich, damit eine Untergrenze zulässig ist: `public` und `false`. |
| `stage` | `GenerallyAvailable` oder `GA` wird akzeptiert. `Preview` und `Legacy` werden ausgeschlossen, ebenso wie `Deprecating`, `Deprecated` und `Retired`. |
| `deprecation_date`, `retirement_date` | Ein Datum wie `2027-06-08` oder ein Datum mit Uhrzeit. Ein fehlender oder ungültiger Wert gilt als nicht verifiziert. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` wenn das Datum nur eine Untergrenze ist. |
| `deprecation_evidence`, `retirement_evidence` | Text, der angibt, woher die einzelnen Daten stammen. Erforderlich. |
| `sources` | Mindestens eine Quelle: ein Dokumentationslink oder der ausgeführte Befehl. |
| `checked_utc` | Das UTC-Datum, an dem die Daten gelesen wurden. Eine Prüfung, die mehr als einen Kalendermonat vor dem Referenzdatum liegt, gilt als veraltet. |
| `authenticated` | Selbst deklariert: Die Vorabprüfung kann dies nicht überprüfen. `false` bedeutet, dass die Daten ohne Anmeldung exportiert wurden; sie sind kein Nachweis und der Lauf gilt als NICHT AUSGEFÜHRT. |

### Ausführen

Übergeben Sie `--reference-date` , damit die Ausgabe an jedem Tag gleich bleibt; lassen Sie es weg,
um das heutige Datum in UTC zu verwenden.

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

Das Regressionstest-Inventar enthält `gpt-5.2` Version `2025-12-11`, `gpt-4o-mini`
Version `2024-07-18` und ein Mistral-Modell, dessen Veraltung nur in einer Fußnote des
Zeitplans erwähnt wird. Alle drei werden an diesem Datum abgelehnt:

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

Daten, die ohne Anmeldung exportiert wurden, sind kein Nachweis. Der Lauf gilt als NICHT
AUSGEFÜHRT und stellt keine Netzwerkverbindung her:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Um Ihre eigenen Beispiele zu prüfen, geben Sie dem gleichen Befehl Ihre eigenen Dateien:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Ein leeres Inventar, eine fehlende oder nicht lesbare Datei und eine Lebenszyklusdatei ohne
Einträge gelten ebenfalls als NICHT AUSGEFÜHRT, da nichts überprüft wurde.

### Ergebnis lesen

Für jedes Beispiel wird in der JSON- `review_records` Liste ein Prüfdatensatz erstellt. Fügen Sie
den Datensatz in den Pull Request ein.

| Feld des Prüfdatensatzes | JSON-Schlüssel |
|---|---|
| Beispielpfad | `sample_path` |
| Modell und Version | `model`, `version` und `resolved_version` |
| Standort | `location` und `deployment_type` |
| Phase | `stage` |
| Nachweise für beide Meilensteine | `deprecation.evidence` und `retirement.evidence`, jeweils mit `date` und `basis` (`exact` oder `lower_bound`) |
| Quellen | `sources` |
| Prüfdatum in UTC | `checked_utc` |
| Prüfer | `reviewer` |
| Stichtag | `cutoff` |
| Entscheidung | `decision`, `rejection_kind` und `reasons` |
| Nächste Prüfung | `next_review`: einen Monat nach dem Referenzdatum oder früher, wenn ein Meilenstein kurz davorsteht, in den Zeitraum zu fallen. Nur ein akzeptiertes Beispiel hat einen solchen Termin. |

Der Schlüssel der obersten Ebene `network_calls` lautet immer `0`. Er ist eine Konstante, keine
Messung: Schutztests prüfen, dass keines der Tools ein Netzwerkmodul importiert
und dass bei einem Lauf kein Socket geöffnet wird.

### Daten schreibgeschützt erfassen

Verwenden Sie schreibgeschützte Quellen und nennen Sie sie in `sources`:

- dem Außerbetriebnahmezeitplan für Modelle und der Außerbetriebnahmerichtlinie auf Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  und
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- der regionalen Modellliste (Models - List, API 2024-10-01), die
  `lifecycleStatus` und `deprecation.inference`, das Außerbetriebnahmedatum, meldet:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Die Azure-CLI-Abfrage `az cognitiveservices model list --location <region>`
  liest regionale Modellmetadaten. Ihr Ausgabeformat wurde für dieses
  Tool nicht überprüft; übertragen Sie die Werte daher manuell in die JSON-Datei und nennen Sie den Befehl als
  Quelle.

Laut der Berechtigungsreferenz von Learn erfordert das Auflisten von Modellen
`Microsoft.CognitiveServices/locations/models/read` und das Auflisten von Bereitstellungen
die Berechtigung `Microsoft.CognitiveServices/accounts/deployments/read`. Die integrierte Rolle
Reader verfügt über `*/read` auf der Steuerungsebene und deckt daher beides ab. Diese Angabe
stammt aus der Dokumentation; sie wurde nicht anhand eines Abonnements überprüft.

Geben Sie niemals Schlüssel, Token, Mandanten- oder Abonnement-IDs oder Endpunkte in diese Dateien ein.
Die Tests durchsuchen die Dateien in diesem Ordner nach GUIDs, Azure-Ressourcenpfaden und
Endpunkthostnamen, Bearer-Token, schlüsselähnlichen Zeichenfolgen und Benutzerprofilpfaden,
können Ihre eigenen Dateien jedoch nicht durchsuchen.

### Freigegebene Bereitstellung validieren (Unterrichtende)

Eine freigegebene Bereitstellung ist eine, auf die eine Klasse über eine Projektverbindung oder
ein Gateway zugreift. Diese Schritte lesen nur Metadaten:

1. Lies den Modellnamen, die Version und den Herausgeber der Bereitstellung (`properties.model`),
   deren SKU (`sku.name`) und deren Upgradeoption (`properties.versionUpgradeOption`).
   Die Referenz „Deployments – List“ (API 2024-10-01) beschreibt sie:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Der Azure-CLI-Befehl zum Auflisten von Bereitstellungen wurde hier nicht überprüft.
2. Schreibe einen Inventareintrag. `deployment_type` ist der SKU-Name. Trage die
   von dir geprüfte Version in `version` und die Version, die die Bereitstellung derzeit bereitstellt,
   in `resolved_version`ein; eine Abweichung wird abgelehnt. Die Upgrade-Richtlinie muss
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` lauten und
   `OnceCurrentVersionExpired` kann die Bereitstellung auf eine andere Version umstellen, und
   eine Bereitstellung ohne explizite Version erhält einen Standardwert, der sich ändern kann.
3. Führe die verborgenen Abhängigkeiten auf (Grader, Toolmodelle, Agentendefinitionen,
   Router) als `dependencies`.
4. Wenn eine Projektverbindung oder ein Gateway dem Modell vorgeschaltet ist, prüfe
   beide Enden und die tatsächliche Backend-Version. Eine funktionierende Verbindung ist keine Modell
   freigabe.
5. Führe die Vorabprüfung nach jeder Änderung an Version, Region oder SKU erneut aus, nach einer
   Mitteilung des Anbieters und monatlich.

## Foundry-Local-Vorabprüfung

### Was sie prüft

Die Prüfungen werden in dieser Reihenfolge ausgeführt. Python und das SDK stammen aus der Umgebung, die
Katalogprüfungen aus zwei gespeicherten Katalogdateien und die Probe aus einem Live-Lauf:

1. Python hat Version 3.11 bis 3.14, den Bereich des festgelegten SDKs.
2. Die installierte `foundry-local-sdk` entspricht genau der festgelegten Version.
3. Der Alias ist im Katalog enthalten. Es wird kein anderes Modell eingesetzt.
4. Der Alias und seine CPU-Variante stammen aus der `Public` Quelle mit einer
   `apache-2.0` oder `MIT` Lizenz, und für die CPU-Variante ist eine Downloadgröße angegeben. Die
   Größe wird angegeben, damit Lernende sie vor dem Herunterladen sehen können.
5. Bei einer Agentenlektion muss das Tool-Calling-Flag im Katalog auf „true“ gesetzt sein. Ein „false“-Wert
   und ein Flag, das im Katalog nicht angegeben ist, bedeuten beide, dass das Modell nicht geeignet ist.
6. Die Probe ist erfolgreich. Ob ein Modell zugelassen wird, hängt von seinem Verhalten ab, nicht von einem Flag: Ein Modell
   kann das Flag als „true“ melden und trotzdem den Tool-Roundtrip nicht bestehen. Eine Chatlektion
   erfordert eine kurze Antwort, eine Agentenlektion einen Tool-Roundtrip.

Ohne `--live` gibt es keine Probe; das bestmögliche Ergebnis ist daher NOT EXECUTED
(`probe_not_run`, oder `sdk_not_installed` wenn das SDK fehlt). Nur eine erfolgreiche
Probe erhält den Status ACCEPTED. Eine Ablehnung hat immer Vorrang vor einem NOT EXECUTED-Grund; beide
werden aufgeführt.

Ein fehlender Alias führt hier zu einer Ablehnung. Löse den Alias in einer Lektion zur Laufzeit im Code auf und überspringe sie mit einer klaren Meldung; setze niemals ein anderes Modell ein.
Ein fehlender Alias führt hier zu einer Ablehnung. Löse den Alias in einer Lektion zur Laufzeit im Code auf und überspringe sie mit einer klaren Meldung; setze niemals ein anderes Modell ein.

### Katalog speichern

Das Tool liest den Katalog aus zwei Dateien, die mit der Foundry-Local-CLI gespeichert wurden:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Bei der ersten Ausführung startet diese CLI den Foundry-Local-Dienst und lädt möglicherweise
Ausführungsanbieter herunter. Die Vorabprüfung führt die CLI niemals aus. Windows PowerShell 5.1
schreibt beim Umleiten mit `>`UTF-16; das Tool liest ausschließlich UTF-8 und meldet
`catalog_unreadable` statt zu raten.

### Ausführen

Eine Agentenlektion mit einem Alias, dessen Katalog-Flag „false“ ist:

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

Das Prüfdatum ist das heutige Datum in UTC. Auf diesem Computer ist Foundry Local nicht installiert, daher
wird die Ablehnung neben dem NOT EXECUTED-Grund aufgeführt. Ein Alias, der
alle Katalogprüfungen auf einem Computer ohne Foundry Local besteht, erhält den Status NOT EXECUTED. Das ist
niemals ein Fehler und führt niemals zu einem Download:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python und das SDK

| Python | Installiertes SDK | Ergebnis |
|---|---|---|
| 3.11 bis 3.14 | `foundry-local-sdk` 2.4.1 | Fahre mit den Katalogprüfungen fort. |
| 3.11 bis 3.14 | Jede andere Version | REJECTED, `sdk_outside_pin`. |
| 3.11 bis 3.14 | Keines | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 oder höher oder niedriger als 3.11 | Beliebig | REJECTED, `python_version_unsupported`. |

Lege die SDK-Version in den Anforderungen einer Lektion beispielsweise so fest:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Die Wheels 2.4.1 und 2.5.0 deklarieren `Requires-Python: <3.15,>=3.11`. Ohne den
Marker löst pip unter Python 3.15 stillschweigend auf die alte 1.2.x-Reihe auf (1.2.4 wurde
gefunden) statt mit einem Fehler abzubrechen. Mit dem Marker bricht pip deutlich sichtbar ab. Führe niemals
`pip install foundry-local`aus: Dieser Name ist ein nicht zugehöriger Platzhalter eines Drittanbieters.
Installiere das Paket aus der genehmigten Paketquelle deiner Organisation. Die Vorabprüfung ist
strenger als die Versionsprüfung von pip `==`: Eine Vorabversion, Nachversion oder lokale Version wie
`2.4.1+cpu` wird `sdk_outside_pin`.

Bei den zum Zeitpunkt der Festlegung der Version aufgezeichneten Rauchtests wurde der offizielle Weather-Tool-Ablauf erfolgreich
mit `qwen2.5-0.5b` unter den SDK-Versionen 2.2.1, 2.3.0, 2.3.1, 2.4.0
und 2.4.1 ausgeführt; SDK 2.5.0 verweigerte die Ausführung. Führe die Live-Probe aus, bevor du die
festgelegte Version änderst.

### Live-Probe

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Mit `--live` und ohne Katalogdateien stammen die Alias- und Variantenlisten aus dem
installierten SDK. Sind beide Katalogdateien vorhanden, liefern die Dateien den Katalog; das SDK
wird nur für die Probe verwendet. `--cache-dir` weist das SDK auf einen Modell-Cache hin.

- Die Variante muss sich bereits im lokalen Cache befinden. Eine nicht zwischengespeicherte Variante wird
  übersprungen ((NOT EXECUTED) `probe_skipped`) und niemals heruntergeladen.
- Eine Chatlektion ist erfolgreich, wenn die Antwort 1 bis 40 Wörter umfasst.
- Eine Agentenlektion ist erfolgreich, wenn ein Roundtrip mit einem schreibgeschützten Tool gelingt;
  `lookup_course_topic`: Das Modell muss das Tool aufrufen, den richtigen Namen und
  gültige Argumente verwenden, die Suche muss das Thema finden und die endgültige Antwort muss
  das Ergebnis verwenden.
- Der Text des Probe-Fehlers wird auf 500 Zeichen gekürzt. Er kann lokale Pfade enthalten;
  lies ihn daher durch, bevor du ihn weitergibst.
- Die Vorabprüfung ruft niemals SDK-Funktionen auf, die ein Modell oder
  Ausführungsanbieter herunterladen, ein Modell registrieren oder einen Webdienst starten. Ein Test schlägt fehl, wenn
  einer dieser Namen im Code vorkommt.
- Der Live-Pfad wurde noch nicht mit einem echten SDK ausgeführt. Siehe das Ende dieser Datei.

### Lebenszyklus lokaler Modelle

Es wurde keine Lebenszyklus- oder Ausmusterungsrichtlinie für Foundry Local gefunden. Halte im Pull Request „keine Mitteilung
gefunden“ samt Datum und den geprüften Quellen fest und
prüfe vor der Veröffentlichung sowie monatlich erneut. Die Vorabprüfung kann dies nicht für
dich erledigen. Sie kann lediglich erkennen, wenn ein Alias nicht mehr im Katalog enthalten ist (`alias_missing`).

Ein `phi-3` Alias fügt die Warnung hinzu `older_family`: Bevorzuge in neuen
Beispielen eine neuere Modellfamilie. Dies ist eine Präferenz für Aktualität, keine Ausmusterungsmitteilung; eine Warnung
ändert niemals die Entscheidung.

## Regeln und ihre Tests

Für jede Regel, jeden NOT EXECUTED-Grund und jede Warnung gibt es einen Test namens `test_` sowie dessen
Code. Ein Guard-Test in `tests/test_guards.py` schlägt fehl, wenn diese Tabellen und der
Code nicht übereinstimmen.

### Lebenszyklusregeln

| Regel | Typ | Bedeutung | Test |
|---|---|---|---|
| `inventory_incomplete` | nicht verifiziert | Der Beispielpfad, das Modell, der Standort oder der Bereitstellungstyp fehlt. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | nicht verifiziert | Die Version ist leer oder lautet „latest“, „default“ oder „auto“; es handelt sich nicht um die genau geprüfte Version. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | ausgeschlossen | Die Bereitstellung wird auf eine andere Version als die geprüfte aufgelöst. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | ausgeschlossen | Die Upgrade-Richtlinie kann die Bereitstellung auf eine andere Version umstellen. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | nicht verifiziert | Es ist keine Upgrade-Richtlinie erfasst. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | nicht verifiziert | Für das Modell und die Version liegt kein Lebenszyklusdatensatz vor. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | nicht verifiziert | Die Datensätze beziehen sich auf einen anderen Standort; für diesen Standort liegen somit keine Belege vor. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | nicht verifiziert | Die Datensätze beziehen sich auf einen anderen Bereitstellungstyp; für diesen Typ liegen somit keine Belege vor. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | nicht verifiziert | Zwei Datensätze für dieselbe Kombination widersprechen sich hinsichtlich Phase oder Datumsangaben. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | ausgeschlossen | Die Phase ist eine Vorschauversion. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | ausgeschlossen | Die Phase ist veraltet. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | ausgeschlossen | Die Phase ist in der Ausmusterung, wurde als veraltet markiert oder ist außer Betrieb genommen. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | nicht verifiziert | Die Phase ist nicht allgemein verfügbar und keine Phase, die der Vorabprüfung bekannt ist (zum Beispiel „Stable“). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | nicht verifiziert | Das Einstellungsdatum fehlt oder ist kein Datum. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | nicht verifiziert | Das Ausmusterungsdatum fehlt oder ist kein Datum. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | ausgeschlossen | Die Einstellung erfolgt am oder vor dem Stichtag (nicht verifiziert, wenn das Datum eine Untergrenze ist). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | ausgeschlossen | Die Außerbetriebnahme erfolgt am oder vor dem Stichtag (nicht verifiziert, wenn das Datum eine Untergrenze ist). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | nicht verifiziert | Eine Untergrenze ist nur für die Public Cloud und ein nicht feinabgestimmtes Modell gültig. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | nicht verifiziert | Für einen Meilenstein fehlt ein Belegtext, der angibt, woher sein Datum stammt. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | nicht verifiziert | Der Datensatz führt keine Quelle auf. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | nicht verifiziert | Das UTC-Prüfdatum fehlt, ist kein Datum oder liegt nach dem Referenzdatum. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | nicht verifiziert | Die Prüfung liegt mehr als einen Kalendermonat vor dem Referenzdatum. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | ausgeschlossen oder nicht verifiziert, wenn die Abhängigkeit | Eine verborgene Abhängigkeit (Grader, Toolmodell, Agentendefinition, Router) hat dieselben Regeln nicht bestanden. | `LifecycleRuleTests.test_ineligible_dependency` |

### Lebenszyklus: NOT EXECUTED

| Grund | Typ | Bedeutung | Test |
|---|---|---|---|
| `no_inventory` | nicht ausgeführt | Das Inventar führt kein ausgeliefertes Beispiel auf; daher wurde nichts geprüft. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | nicht ausgeführt | Es liegen keine Lebenszyklusdatensätze vor; daher kann nichts belegt werden. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | nicht ausgeführt | Die Lebenszyklusdaten wurden ohne Anmeldung exportiert und sind daher kein Beleg. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | nicht ausgeführt | Eine Datendatei fehlt, ist kein UTF-8-JSON oder hat ein falsches Format. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry-Local-Regeln

| Regel | Typ | Bedeutung | Test |
|---|---|---|---|
| `python_version_unsupported` | abgelehnt | Python liegt außerhalb von Version 3.11 bis 3.14, dem Versionsbereich des festgelegten SDKs. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | abgelehnt | Das installierte foundry-local-sdk entspricht nicht genau der festgelegten Version. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | abgelehnt | Der Alias ist nicht im Katalog enthalten. Es wird kein anderes Modell eingesetzt. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | abgelehnt | Der Aliasdatensatz oder seine CPU-Variante stammt nicht aus der Quelle „Public“. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | abgelehnt | Die Lizenz fehlt oder ist nicht apache-2.0 oder MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | abgelehnt | Für den Alias ist keine CPU-Variante vorhanden. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | abgelehnt | Für die CPU-Variante ist keine Downloadgröße angegeben. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | abgelehnt | Eine Agenten-Lektion erfordert Tool-Aufrufe, und das Katalog-Flag ist false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | abgelehnt | Eine Agenten-Lektion erfordert Tool-Aufrufe, und im Katalog ist kein Flag vorhanden. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | abgelehnt | Die Probe wurde ausgeführt, und das Modell hat sie nicht bestanden, unabhängig vom Flag. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NICHT AUSGEFÜHRT

| Grund | Art | Bedeutung | Test |
|---|---|---|---|
| `sdk_not_installed` | nicht ausgeführt | foundry-local-sdk ist nicht installiert, daher ist Foundry Local hier nicht verfügbar. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | nicht ausgeführt | Es wurden keine Katalogdaten angegeben. Übergib beide Katalogdateien oder verwende --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | nicht ausgeführt | Eine Katalogdatei fehlt, ist kein UTF-8-JSON oder hat die falsche Struktur. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | nicht ausgeführt | Es wurde keine Live-Probe angefordert. Übergib --live, wenn die Variante im Cache liegt. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | nicht ausgeführt | Die Variante befindet sich nicht im lokalen Modellcache; diese Vorabprüfung lädt nichts herunter. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | nicht ausgeführt | Die Live-Laufzeitumgebung konnte nicht geöffnet werden. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: Warnungen

| Warnung | Art | Bedeutung | Test |
|---|---|---|---|
| `older_family` | Warnung | Die phi-3-Familie ist älter; für neue Beispiele sollte eine neuere Familie bevorzugt werden. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | Warnung | Die Probe wurde abgeschlossen, aber beim Schließen des SDKs ist ein Fehler aufgetreten. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Weitere Fälle und ihre Tests

| Fall | Test |
|---|---|
| Ein belegtes, geeignetes Tupel mit beiden späteren Meilensteinen wird akzeptiert | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Ein Meilenstein am Stichtag wird abgelehnt | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Eine Untergrenze, die einen Tag nach dem Stichtag liegt, wird akzeptiert | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Die Probe wird abgelehnt, wenn einer der Meilensteine innerhalb des Zeitraums liegt | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Der Stichtag wird auf das Monatsende begrenzt | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` Version 2025-12-11, außer Betrieb ab 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` Version 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Eine Einstellung, die nur in einer Fußnote zu sehen ist | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Jede Ablehnungs-Fixture löst ihre eigene Regel aus | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Ein bereits veralteter Grader führt zur Ablehnung der Probe | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Ein nicht authentifizierter Export wird NICHT AUSGEFÜHRT | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Jedes Lifecycle-Ergebnis meldet null Netzwerkaufrufe | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Eine Chat-Lektion wird erst nach einer erfolgreichen Probe akzeptiert | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Eine Agenten-Lektion wird erst nach einem erfolgreichen Tool-Roundtrip akzeptiert | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Auf einem Rechner ohne Foundry Local wird NICHTS AUSGEFÜHRT und nichts geöffnet | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Ein Live-Lauf lässt eine nicht im Cache befindliche Variante unangetastet | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixtures

Alle Fixtures sind Offline-JSON-Dateien mit einer `description`. Keine enthält einen Mandanten,
ein Abonnement, einen Deployment-Namen, einen Schlüssel oder einen Endpunkt.

| Fixture | Inhalt |
|---|---|
| `lifecycle/records.json` | Lifecycle-Datensätze. Die `gpt-5.2`, `gpt-4o-mini` und `mistral-document-ai-2512` Datensätze enthalten Werte aus der regionalen Modellliste und dem Auslaufplan, ausgelesen am 2026-12-11 (die `gpt-5.2` Einstellung ist eine Untergrenze). Jeder `example-*` Datensatz ist SYNTHETISCH. |
| `lifecycle/records_unauthenticated.json` | Ein Exportversuch ohne Anmeldung. |
| `lifecycle/inventory_eligible.json` | SYNTHETISCHE Proben, die am 2026-12-11 akzeptiert werden. |
| `lifecycle/inventory_regression.json` | Die drei Regressionproben, alle am 2026-12-11 abgelehnt. |
| `lifecycle/inventory_rejections.json` | SYNTHETISCHE Proben, die jeweils eine Regel auslösen. |
| `lifecycle/inventory_empty.json` | Keine Proben: NICHT AUSGEFÜHRT. |
| `foundry_local/aliases.json` | Die Struktur von `foundry model list -o json`: neun Datensätze aus einem echten Export und drei SYNTHETISCHE `example-*` Datensätze für die Regeln zu Quelle, Lizenz und Größe. |
| `foundry_local/variants.json` | Die Struktur von `foundry model list --variants -o json`, mit derselben Aufteilung in echte und SYNTHETISCHE Datensätze. |
| `foundry_local/environments.json` | Benannte Python- und SDK-Kombinationen, einschließlich Python 3.15 sowie der SDKs 2.5.0 und 1.2.4. Dies sind Beschreibungen, keine echten Interpreter. |
| `foundry_local/probe_results.json` | Probe-Ergebnisse, die als Test-Doubles verwendet werden. Die beiden Fehler stammen aus SDK 2.5.0; die erfolgreichen und nicht im Cache befindlichen Formen sind konstruiert. |

Die Pfade in den Inventaren sind Platzhalter und keine Dateien in diesem Repository.
Die Daten in den echten Datensätzen wurden am 2026-12-11 ausgelesen und veralten: Aktualisiere
sie anhand der Quellen, bevor du dich bei einer neuen Entscheidung darauf verlässt.

## Was nicht verifiziert wurde

- Die Live-Probe von Foundry Local wurde nicht mit einem echten SDK ausgeführt. Die Tests
  prüfen sie ausschließlich mit einem gefälschten SDK (`tests/_fake_sdk.py`).
- Es ist nicht verifiziert, ob die Initialisierung des SDK oder das Auflisten seines Katalogs
  Netzwerkanfragen auslöst. Behandle `--live` so, als würde es möglicherweise auf das Netzwerk zugreifen.
- Die Zuordnung des SDK-Katalogs zur `Public` Quelle ist nicht verifiziert. Bei einem
  aufgezeichneten Lauf listete das SDK 52 Aliase auf, während die CLI 53 aufführte, ohne
  `deepseek-r1-1.5b`. Ein Live-Katalog meldet diesen Alias als `alias_missing` und einen
  CLI-Export als `no_cpu_variant`. Beide werden abgelehnt.
- Die Ausgabeformate von `az cognitiveservices model list` und von einem Befehl, der
  Deployments auflistet, sind nicht verifiziert.
- Die aufgezeichneten Fehler stammen von SDK 2.5.0, nicht von der festgelegten Version 2.4.1. Die
  `lookup_course_topic` Probe wurde nicht mit 2.4.1 ausgeführt.
- Es wird eine CPU-Variante pro Alias angenommen: die zuerst aufgeführte.
- Ein Datum und eine Uhrzeit ohne Offset werden als UTC interpretiert.
- Die Guard-Tests sind Warnsysteme, keine Beweise. Sie untersuchen Imports und Namen und
  können nicht zeigen, dass kein Codepfad auf das Netzwerk zugreift.
- Die Tests wurden nur unter Windows mit Python 3.10 bis 3.15.2 ausgeführt. Der Python-3.15
  Fall der Foundry-Local-Vorabprüfung wird mit einer beschriebenen Umgebung geprüft,
  nicht mit einem SDK auf einem echten Python-3.15-Interpreter, da das festgelegte SDK
  Python 3.15 nicht unterstützt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->