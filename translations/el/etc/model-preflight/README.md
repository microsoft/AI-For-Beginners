# Προέλεγχοι μοντέλων

Δύο μικροί έλεγχοι που βοηθούν έναν συνεισφέροντα να αποδείξει, με τεκμηρίωση που φέρει ημερομηνία, ότι ένα
μοντέλο μπορεί να χρησιμοποιηθεί σε ένα μάθημα. Εκτελέστε τον έναν πριν συγχωνευτεί ή δημοσιευτεί ένα δείγμα που εξαρτάται από μοντέλο
και κρατήστε το αποτέλεσμά του μαζί με το αίτημα έλξης.

| Εργαλείο | Ερώτημα στο οποίο απαντά | Αρχείο |
|---|---|---|
| Προέλεγχος κύκλου ζωής | Εξακολουθεί να παρέχεται αυτό το μοντέλο cloud, σε αυτήν ακριβώς την έκδοση, περιοχή και τύπο ανάπτυξης, έξι ημερολογιακούς μήνες μετά την ημερομηνία ελέγχου; | `lifecycle_preflight.py` |
| Προέλεγχος Foundry Local | Μπορεί να χρησιμοποιηθεί αυτό το ψευδώνυμο Foundry Local σε ένα μάθημα, σε μηχάνημα με το καρφιτσωμένο SDK; | `foundry_local_preflight.py` |

Και τα δύο εργαλεία χρησιμοποιούν μόνο την τυπική βιβλιοθήκη της Python. Καθένα αποτελείται από απλές
συναρτήσεις που λαμβάνουν μια ημερομηνία αναφοράς και δεδομένα και επιστρέφουν μια απόφαση με
αιτιολογίες, καθώς και ένα λεπτό επίπεδο γραμμής εντολών. Ο προέλεγχος κύκλου ζωής διαβάζει δύο αρχεία JSON
που του παρέχετε και δεν πραγματοποιεί κλήσεις δικτύου. Ο προέλεγχος Foundry Local διαβάζει
αποθηκευμένα αρχεία καταλόγου· μόνο η προαιρετική `--live` δοκιμή χρησιμοποιεί το εγκατεστημένο SDK.
Κανένα από τα δύο εργαλεία δεν κατεβάζει μοντέλο ούτε εκκινεί την υπηρεσία Foundry Local.

| Κωδικός εξόδου | Απόφαση | Σημασία |
|---|---|---|
| 0 | ΑΠΟΔΕΚΤΟ | Κάθε στοιχείο πέρασε όλους τους κανόνες. |
| 1 | ΑΠΟΡΡΙΦΘΗΚΕ | Τουλάχιστον ένας κανόνας απέρριψε ένα στοιχείο. |
| 2 | ΔΕΝ ΕΚΤΕΛΕΣΤΗΚΕ | Δεν αποδείχθηκε τίποτα: δεν υπήρχαν δεδομένα, εργαλεία ή σύνδεση. Αυτό δεν συνιστά αποτυχία ούτε έγκριση. Μια γραμμή εντολών που δεν μπορεί να αναλυθεί τερματίζεται επίσης με κωδικό 2. |

Κάθε εργαλείο εκτυπώνει το αποτέλεσμα JSON στο stdout και μια σύντομη σύνοψη στο stderr. Στο
PowerShell, διαβάστε τον κωδικό εξόδου από το `$LASTEXITCODE`. `--output PATH` γράφει επίσης
το JSON σε αρχείο UTF-8.

Ένα αποδεκτό αποτέλεσμα είναι αρχείο καταγραφής με ημερομηνία, όχι εγγύηση. Οι πάροχοι μπορούν να αλλάξουν ένα
χρονοδιάγραμμα, ακόμη και με επείγουσα απόσυρση. Εκτελέστε ξανά τον προέλεγχο
πριν από τη συγχώνευση και πριν από τη δημοσίευση, έπειτα κάθε μήνα και αμέσως
μετά από ειδοποίηση κύκλου ζωής. Σκόπιμα δεν υπάρχει λίστα «ασφαλών» μοντέλων: τα
τεκμήρια είναι η απόφαση. Οι προέλεγχοι δεν ελέγχουν δικαιώματα, ποσόστωση,
συνδέσεις ή υποστήριξη εργαλείων μιας ανάπτυξης cloud.

## Εκτέλεση των δοκιμών

Από τον ριζικό κατάλογο του αποθετηρίου:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Οι δοκιμές δεν χρειάζονται δίκτυο, συνδρομή Azure ή Foundry Local. Χρησιμοποιούν
τα αρχεία στο `fixtures/` και αντικείμενα διπλής όψης δοκιμών, και αποτυγχάνουν αν κάποιος προέλεγχος ανοίξει
σύνδεση δικτύου. Περνούν σε Python 3.10, 3.11, 3.12, 3.13, 3.14 και 3.15.2
(εκτελέστηκαν μόνο σε Windows, στις 2026-12-12). Ορισμένες δοκιμές δημιουργούν προσωρινούς `scratch-*`
φακέλους δίπλα στα αρχεία δοκιμών και τους αφαιρούν· διαγράψτε όποιους παραμείνουν μετά από μια
διακοπείσα εκτέλεση.

## Προέλεγχος κύκλου ζωής

### Τι αποφασίζει

Για κάθε δείγμα που διανέμεται, ο προέλεγχος λαμβάνει την πλειάδα μοντέλου, ακριβούς έκδοσης,
τοποθεσίας, τύπου ανάπτυξης και πολιτικής αναβάθμισης και την ελέγχει έναντι μιας εγγραφής
κύκλου ζωής. Οι κρυφές εξαρτήσεις (ένας βαθμολογητής, ένα μοντέλο εργαλείου, ένας ορισμός πράκτορα ή ένας
δρομολογητής) υπόκεινται στους ίδιους κανόνες, και μια εξάρτηση που αποτυγχάνει απορρίπτει το δείγμα. Ένα
όνομα ανάπτυξης ή μια μεταβλητή περιβάλλοντος δεν αποτελεί ταυτότητα μοντέλου: καταγράψτε
σε τι αντιστοιχεί.

Το όριο είναι η ημερομηνία αναφοράς συν έξι ημερολογιακούς μήνες, με προσαρμογή στην τελευταία ημέρα
του μήνα: η 2026-12-11 δίνει 2027-06-11 και η 2026-08-31 δίνει 2027-02-28. Ένα
δείγμα γίνεται αποδεκτό μόνο όταν τόσο η απόσυρση όσο και η
λήξη υποστήριξης είναι αυστηρά μεταγενέστερες από το όριο. Ένα ορόσημο που συμπίπτει με το όριο απορρίπτεται. Μετά τη
λήξη υποστήριξης, τα αιτήματα προς το μοντέλο επιστρέφουν `410 Gone`.

Το εργαλείο εφαρμόζει πολιτική κλειστής αποτυχίας. Μια απόρριψη έχει έναν από δύο τύπους:

| Τύπος | Πότε | Τι μπορεί να κάνει ο συνεισφέρων |
|---|---|---|
| εξαιρείται | Τα τεκμήρια δείχνουν ότι το μοντέλο δεν είναι κατάλληλο: στάδιο προεπισκόπησης, παλαιού τύπου, υπό απόσυρση, αποσυρμένο ή με ληγμένη υποστήριξη, ορόσημο εντός του χρονικού διαστήματος ή πολιτική αναβάθμισης ή ανάπτυξη που μπορεί να καταλήξει σε άλλη έκδοση. | Επιλέξτε άλλο μοντέλο. |
| μη επαληθευμένο | Τα τεκμήρια λείπουν, είναι παρωχημένα, αντιφατικά ή αφορούν άλλη περιοχή, τύπο ανάπτυξης ή έκδοση, ή μια ημερομηνία είναι μόνο κατώτερο όριο που δεν είναι μεταγενέστερο από το όριο. | Διορθώστε τα τεκμήρια ή προσφέρετε μόνο την τοπική άσκηση. |

### Κατώτερα όρια και στάδια

Μια εγγραφή μπορεί να επισημάνει μια ημερομηνία ως κατώτερο όριο, δηλαδή «όχι νωρίτερα από». Ένα κατώτερο
όριο μεταγενέστερο από το όριο γίνεται δεκτό· ένα που συμπίπτει με αυτό ή είναι προγενέστερο παραμένει μη επαληθευμένο, επειδή
δεν είναι γνωστό αν η πραγματική ημερομηνία είναι μεταγενέστερη. Τα κατώτερα όρια επιτρέπονται μόνο όταν η
εγγραφή αναφέρει ότι `cloud` είναι `public` και `fine_tuned` είναι `false`. Το αν ένας
εκδότης ακολουθεί έναν εξαιρετικό κύκλο ζωής είναι απόφαση του αξιολογητή, όχι του
εργαλείου.

Μην υπολογίζετε ένα κατώτερο όριο μόνο από αριθμητικές πράξεις πάνω στην πολιτική. Η δημοσιευμένη
ημερομηνία λήξης υποστήριξης της `gpt-5.2` έκδοσης `2025-12-11` είναι 2027-06-08, τρεις ημέρες πριν από
την ημερομηνία της έκδοσης συν 18 μήνες (2027-06-11), επομένως μια ημερομηνία που υπολογίζεται βάσει της
πολιτικής μπορεί να είναι μεταγενέστερη από την πραγματική. Καταγράψτε κατώτερο όριο μόνο όταν το
εγγυάται κάποιο έγγραφο και αναφέρετε αυτό το έγγραφο στα τεκμήρια.

Μόνο τα `GenerallyAvailable` (ή τα `GA`) γίνονται δεκτά. Το Models API μπορεί επίσης να αναφέρει
`Stable`, το οποίο ο προέλεγχος θεωρεί μη επαληθευμένο: επιβεβαιώστε το στάδιο στο χρονοδιάγραμμα απόσυρσης και καταγράψτε
την ημερομηνία λήξης υποστήριξης `GenerallyAvailable` μαζί με τα τεκμήρια.

### Είσοδοι

Δύο αρχεία JSON. Τα παραδείγματα στο `fixtures/lifecycle/` παρουσιάζουν όλα τα πεδία.

Το απόθεμα είναι ένα αντικείμενο με μια `samples` λίστα (λειτουργεί επίσης και μια απλή λίστα), μία
εγγραφή για κάθε δείγμα που διανέμεται:

| Πεδίο | Σημασία |
|---|---|
| `sample_path` | Το αρχείο σημειωματάριου, δέσμης ενεργειών ή μαθήματος που χρησιμοποιεί το μοντέλο. |
| `publisher` | Προαιρετικό. Ο εκδότης του μοντέλου. |
| `model` | Το όνομα του μοντέλου όπως το δημοσιεύει ο πάροχος. |
| `version` | Η ακριβής έκδοση που ελέγχθηκε. `latest`, `default`, `auto` και μια κενή τιμή απορρίπτονται. |
| `location` | Η περιοχή Azure της ανάπτυξης. |
| `deployment_type` | Το SKU ανάπτυξης, για παράδειγμα `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` γίνεται επίσης δεκτό). Μια πολιτική που μπορεί να μετακινήσει την ανάπτυξη σε άλλη έκδοση απορρίπτεται. |
| `resolved_version` | Προαιρετικό. Η έκδοση που εξυπηρετεί τώρα η ανάπτυξη. Τιμή διαφορετική από την `version` απορρίπτεται ως ψευδώνυμο που έχει μετακινηθεί. |
| `dependencies` | Προαιρετικό. Κρυφές εξαρτήσεις, καθεμία με ένα `role` και τα ίδια πεδία πλειάδας, για παράδειγμα ένα μοντέλο βαθμολόγησης. |

Τα δεδομένα κύκλου ζωής είναι ένα αντικείμενο με μια `records` λίστα (λειτουργεί επίσης και μια απλή λίστα)
και `authenticated`:

| Πεδίο | Σημασία |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Η πλειάδα που περιγράφει η εγγραφή. Μια εγγραφή για άλλη περιοχή ή τύπο ανάπτυξης δεν αποτελεί τεκμήριο για αυτήν. |
| `cloud`, `fine_tuned` | Απαιτούνται και τα δύο για να επιτραπεί ένα κατώτερο όριο: `public` και `false`. |
| `stage` | `GenerallyAvailable` ή `GA` γίνεται δεκτό. `Preview` και `Legacy` εξαιρούνται, όπως και τα `Deprecating`, `Deprecated` και `Retired`. |
| `deprecation_date`, `retirement_date` | Μια ημερομηνία όπως η `2027-06-08` ή μια ημερομηνία και ώρα. Μια τιμή που λείπει ή δεν είναι έγκυρη θεωρείται μη επαληθευμένη. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` όταν η ημερομηνία είναι μόνο κατώτερο όριο. |
| `deprecation_evidence`, `retirement_evidence` | Κείμενο που δηλώνει την προέλευση κάθε ημερομηνίας. Απαιτείται. |
| `sources` | Τουλάχιστον μία πηγή: ένας σύνδεσμος τεκμηρίωσης ή η εντολή που εκτελέστηκε. |
| `checked_utc` | Η ημερομηνία UTC κατά την οποία διαβάστηκαν τα δεδομένα. Ένας έλεγχος παλαιότερος από την ημερομηνία αναφοράς κατά περισσότερο από έναν ημερολογιακό μήνα θεωρείται παρωχημένος. |
| `authenticated` | Δηλώνεται από τον χρήστη: ο προέλεγχος δεν μπορεί να το επαληθεύσει. `false` σημαίνει ότι τα δεδομένα εξήχθησαν χωρίς σύνδεση· δεν αποτελούν τεκμήριο και η εκτέλεση ΔΕΝ ΕΚΤΕΛΕΙΤΑΙ. |

### Εκτέλεσή του

Περάστε την τιμή `--reference-date` για να παραμένει η έξοδος ίδια κάθε μέρα· παραλείψτε την
για να χρησιμοποιηθεί η σημερινή ημερομηνία σε UTC.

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

Το απόθεμα δοκιμών παλινδρόμησης περιλαμβάνει `gpt-5.2` έκδοση `2025-12-11`, `gpt-4o-mini`
έκδοση `2024-07-18` και ένα μοντέλο Mistral του οποίου η απόσυρση αναφέρεται μόνο σε υποσημείωση του
χρονοδιαγράμματος. Και τα τρία απορρίπτονται εκείνη την ημερομηνία:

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

Τα δεδομένα που εξήχθησαν χωρίς σύνδεση δεν αποτελούν τεκμήριο. Η εκτέλεση ΔΕΝ
ΕΚΤΕΛΕΙΤΑΙ και δεν πραγματοποιεί κλήση δικτύου:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Για να ελέγξετε τα δικά σας δείγματα, κατευθύνετε την ίδια εντολή στα δικά σας αρχεία:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Ένα κενό απόθεμα, ένα αρχείο που λείπει ή δεν είναι αναγνώσιμο και ένα αρχείο κύκλου ζωής χωρίς
εγγραφές επίσης ΔΕΝ ΕΚΤΕΛΟΥΝΤΑΙ, επειδή δεν ελέγχθηκε τίποτα.

### Ανάγνωση του αποτελέσματος

Κάθε δείγμα λαμβάνει μία εγγραφή ελέγχου στη λίστα JSON `review_records` . Επικολλήστε
την εγγραφή στο αίτημα έλξης.

| Πεδίο εγγραφής ελέγχου | Κλειδί JSON |
|---|---|
| Διαδρομή δείγματος | `sample_path` |
| Μοντέλο και έκδοση | `model`, `version` και `resolved_version` |
| Τοποθεσία | `location` και `deployment_type` |
| Στάδιο | `stage` |
| Τεκμήρια και για τα δύο ορόσημα | `deprecation.evidence` και `retirement.evidence`, το καθένα με το δικό του `date` και `basis` (`exact` ή `lower_bound`) |
| Πηγές | `sources` |
| Ημερομηνία ελέγχου UTC | `checked_utc` |
| Αξιολογητής | `reviewer` |
| Όριο | `cutoff` |
| Απόφαση | `decision`, `rejection_kind` και `reasons` |
| Επόμενος έλεγχος | `next_review`: έναν μήνα μετά την ημερομηνία αναφοράς ή νωρίτερα, όταν ένα ορόσημο πρόκειται να εισέλθει στο χρονικό διάστημα. Μόνο ένα αποδεκτό δείγμα έχει τέτοια ημερομηνία. |

Το κλειδί ανώτατου επιπέδου `network_calls` είναι πάντα `0`. Είναι σταθερά, όχι
μέτρηση: οι δοκιμές προστασίας ελέγχουν ότι κανένα από τα δύο εργαλεία δεν εισάγει μονάδα δικτύωσης
και ότι μια εκτέλεση δεν ανοίγει υποδοχή δικτύου.

### Συλλογή δεδομένων μόνο για ανάγνωση

Χρησιμοποιήστε πηγές μόνο για ανάγνωση και αναφέρετέ τες στο `sources`:

- Το χρονοδιάγραμμα λήξης υποστήριξης μοντέλων και η πολιτική λήξης υποστήριξης στο Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  και
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Ο περιφερειακός κατάλογος μοντέλων (Models - List, API 2024-10-01), που αναφέρει
  `lifecycleStatus` και `deprecation.inference`, την ημερομηνία λήξης υποστήριξης:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Το ερώτημα Azure CLI `az cognitiveservices model list --location <region>`
  διαβάζει μεταδεδομένα μοντέλων ανά περιοχή. Η μορφή εξόδου του δεν επαληθεύτηκε για αυτό το
  εργαλείο, οπότε αντιγράψτε τις τιμές με μη αυτόματο τρόπο στο JSON και αναφέρετε την εντολή ως
  πηγή.

Σύμφωνα με την αναφορά δικαιωμάτων του Learn, η απαρίθμηση μοντέλων απαιτεί
`Microsoft.CognitiveServices/locations/models/read` και η απαρίθμηση αναπτύξεων
απαιτεί `Microsoft.CognitiveServices/accounts/deployments/read`. Ο ενσωματωμένος ρόλος
Reader έχει δικαιώματα `*/read` στο επίπεδο του επιπέδου ελέγχου, επομένως καλύπτει και τα δύο. Αυτό προέρχεται
από την τεκμηρίωση· δεν εκτελέστηκε έναντι συνδρομής.

Μην τοποθετείτε ποτέ κλειδιά, διακριτικά, αναγνωριστικά μισθωτή ή συνδρομής ή τελικά σημεία σε αυτά τα αρχεία.
Οι δοκιμές σαρώνουν τα αρχεία σε αυτόν τον φάκελο για GUID, διαδρομές πόρων Azure και
ονόματα κεντρικών υπολογιστών τελικών σημείων, διακριτικά bearer, συμβολοσειρές που μοιάζουν με κλειδιά και διαδρομές προφίλ χρηστών,
αλλά δεν μπορούν να σαρώσουν τα δικά σας αρχεία.

### Επαλήθευση κοινόχρηστης ανάπτυξης (εκπαιδευτές)

Κοινόχρηστη ανάπτυξη είναι εκείνη στην οποία μια τάξη αποκτά πρόσβαση μέσω σύνδεσης έργου ή
πύλης. Αυτά τα βήματα διαβάζουν μόνο μεταδεδομένα:

1. Διαβάστε το όνομα, την έκδοση και τον εκδότη του μοντέλου της ανάπτυξης (`properties.model`),
   το SKU του (`sku.name`) και την επιλογή αναβάθμισής του (`properties.versionUpgradeOption`).
   Η αναφορά Deployments - List (API 2024-10-01) τα περιγράφει:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Η εντολή Azure CLI για την καταχώριση των αναπτύξεων δεν επαληθεύτηκε εδώ.
2. Γράψτε μία καταχώριση απογραφής. `deployment_type` είναι το όνομα SKU. Καταχωρίστε την
   έκδοση που εξετάσατε στο `version` και την έκδοση που παρέχει τώρα η ανάπτυξη
   στο `resolved_version`· τυχόν ασυμφωνία απορρίπτεται. Η πολιτική αναβάθμισης πρέπει να είναι
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` και
   `OnceCurrentVersionExpired` μπορεί να μεταφέρει την ανάπτυξη σε άλλη έκδοση, ενώ
   μια ανάπτυξη χωρίς ρητή έκδοση λαμβάνει μια προεπιλεγμένη τιμή που μπορεί να αλλάξει.
3. Καταχωρίστε τις κρυφές εξαρτήσεις (βαθμολογητές, μοντέλα εργαλείων, ορισμούς agent,
   δρομολογητές) ως `dependencies`.
4. Όταν μια σύνδεση έργου ή μια πύλη βρίσκεται μπροστά από το μοντέλο, ελέγξτε
   και τα δύο άκρα και την πραγματική έκδοση του backend. Μια σύνδεση που λειτουργεί δεν σημαίνει έγκριση
   του μοντέλου.
5. Εκτελέστε ξανά τον προκαταρκτικό έλεγχο μετά από κάθε αλλαγή έκδοσης, περιοχής ή SKU, μετά από μια
   ειδοποίηση παρόχου και κάθε μήνα.

## Προκαταρκτικός έλεγχος του Foundry Local

### Τι ελέγχει

Οι έλεγχοι εκτελούνται με αυτή τη σειρά. Η Python και το SDK προέρχονται από το περιβάλλον, οι
έλεγχοι καταλόγου από δύο αποθηκευμένα αρχεία καταλόγου και η δοκιμή από μια ζωντανή εκτέλεση:

1. Η Python είναι από την έκδοση 3.11 έως και την 3.14, το εύρος του SDK που έχει καρφιτσωθεί.
2. Το εγκατεστημένο `foundry-local-sdk` είναι ακριβώς η καρφιτσωμένη έκδοση.
3. Το ψευδώνυμο υπάρχει στον κατάλογο. Δεν αντικαθίσταται από κανένα άλλο μοντέλο.
4. Το ψευδώνυμο και η παραλλαγή CPU προέρχονται από την `Public` πηγή με άδεια
   `apache-2.0` ή `MIT` . Η παραλλαγή CPU αναφέρει μέγεθος λήψης. Το
   μέγεθος εμφανίζεται ώστε ο εκπαιδευόμενος να το δει πριν από οποιαδήποτε λήψη.
5. Για ένα μάθημα agent, η σημαία κλήσης εργαλείων του καταλόγου πρέπει να είναι true. Μια false σημαία
   και μια σημαία που δεν αναφέρεται από τον κατάλογο καθιστούν το μοντέλο ακατάλληλο.
6. Η δοκιμή περνά. Η καταλληλότητα ενός μοντέλου κρίνεται από τη συμπεριφορά του και όχι από μια σημαία: ένα μοντέλο
   μπορεί να αναφέρει τη σημαία ως true και παρ' όλα αυτά να αποτύχει στην ανταλλαγή κλήσης εργαλείου. Ένα μάθημα συνομιλίας
   χρειάζεται σύντομη απάντηση, ενώ ένα μάθημα agent χρειάζεται ανταλλαγή κλήσης εργαλείου.

Χωρίς το `--live` δεν υπάρχει δοκιμή, επομένως το καλύτερο αποτέλεσμα είναι NOT EXECUTED
(`probe_not_run`, ή `sdk_not_installed` όταν λείπει το SDK). Μόνο μια επιτυχής
δοκιμή έχει αποτέλεσμα ACCEPTED. Η απόρριψη υπερισχύει πάντα ενός λόγου NOT EXECUTED, και εμφανίζονται
και τα δύο.

Ένα ψευδώνυμο που λείπει απορρίπτεται εδώ. Σε ένα μάθημα, επιλύστε το ψευδώνυμο στον κώδικα κατά
την εκτέλεση και παραλείψτε το με σαφές μήνυμα· μην το αντικαθιστάτε ποτέ με άλλο μοντέλο.

### Αποθήκευση του καταλόγου

Το εργαλείο διαβάζει τον κατάλογο από δύο αρχεία που αποθηκεύτηκαν από το Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Η πρώτη εκτέλεση αυτού του CLI εκκινεί την υπηρεσία Foundry Local και ενδέχεται να κατεβάσει
παρόχους εκτέλεσης. Ο προκαταρκτικός έλεγχος δεν εκτελεί ποτέ το CLI. Το Windows PowerShell 5.1
γράφει σε UTF-16 όταν ανακατευθύνετε την έξοδο με `>`· το εργαλείο διαβάζει μόνο UTF-8 και αναφέρει
`catalog_unreadable` αντί να κάνει υποθέσεις.

### Εκτέλεση

Ένα μάθημα agent με ψευδώνυμο του οποίου η σημαία καταλόγου είναι false:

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

Η ημερομηνία ελέγχου είναι η σημερινή ημερομηνία σε UTC. Αυτό το μηχάνημα δεν διαθέτει Foundry Local, επομένως
η απόρριψη εμφανίζεται δίπλα στον λόγο NOT EXECUTED. Ένα ψευδώνυμο που περνά
όλους τους ελέγχους καταλόγου σε μηχάνημα χωρίς Foundry Local έχει αποτέλεσμα NOT EXECUTED, κάτι που
δεν αποτελεί ποτέ αποτυχία ούτε προκαλεί λήψη:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python και SDK

| Python | Εγκατεστημένο SDK | Αποτέλεσμα |
|---|---|---|
| 3.11 έως 3.14 | `foundry-local-sdk` 2.4.1 | Συνεχίστε με τους ελέγχους καταλόγου. |
| 3.11 έως 3.14 | Οποιαδήποτε άλλη έκδοση | REJECTED, `sdk_outside_pin`. |
| 3.11 έως 3.14 | Κανένα | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ή νεότερη, ή παλαιότερη από την 3.11 | Οποιαδήποτε | REJECTED, `python_version_unsupported`. |

Καρφιτσώστε το SDK στις απαιτήσεις ενός μαθήματος ως εξής:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Τα wheel 2.4.1 και 2.5.0 δηλώνουν `Requires-Python: <3.15,>=3.11`. Χωρίς τον
δείκτη, το pip στην Python 3.15 επιλύει σιωπηρά στην παλιά σειρά 1.2.x (Η έκδοση 1.2.4
εντοπίστηκε) αντί να προκληθεί αποτυχία. Με αυτόν, το pip αποτυγχάνει εμφανώς. Μην εκτελείτε ποτέ το
`pip install foundry-local`: αυτό το όνομα είναι ένα άσχετο σύμβολο κράτησης θέσης τρίτου μέρους.
Εγκαταστήστε από την εγκεκριμένη πηγή πακέτων του οργανισμού σας. Ο προκαταρκτικός έλεγχος είναι
αυστηρότερος από το `==`του pip: μια έκδοση προέκδοσης, μεταγενέστερης έκδοσης ή τοπική έκδοση όπως η
`2.4.1+cpu` είναι `sdk_outside_pin`.

Οι δοκιμές καπνού που καταγράφηκαν όταν επιλέχθηκε η καρφιτσωμένη έκδοση έδειξαν ότι η επίσημη ροή εργαλείου καιρού
απαντούσε σωστά με `qwen2.5-0.5b` στα SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
και 2.4.1, ενώ το SDK 2.5.0 την απέρριπτε. Εκτελέστε τη ζωντανή δοκιμή πριν αλλάξετε την
καρφιτσωμένη έκδοση.

### Ζωντανή δοκιμή

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Με το `--live` και χωρίς αρχεία καταλόγου, οι λίστες ψευδωνύμων και παραλλαγών προέρχονται από το
εγκατεστημένο SDK. Όταν υπάρχουν και τα δύο αρχεία καταλόγου, τα αρχεία παρέχουν τον κατάλογο και το SDK
χρησιμοποιείται μόνο για τη δοκιμή. `--cache-dir` κατευθύνει το SDK σε μια προσωρινή μνήμη μοντέλων.

- Η παραλλαγή πρέπει να υπάρχει ήδη στην τοπική προσωρινή μνήμη. Μια παραλλαγή που δεν βρίσκεται στην προσωρινή μνήμη
  παραλείπεται (με αποτέλεσμα NOT EXECUTED, `probe_skipped`) και δεν γίνεται ποτέ λήψη της.
- Ένα μάθημα συνομιλίας περνά με απάντηση 1 έως 40 λέξεων.
- Ένα μάθημα agent περνά μια πλήρη ανταλλαγή με εργαλείο μόνο για ανάγνωση,
  `lookup_course_topic`: το μοντέλο πρέπει να καλέσει το εργαλείο, να χρησιμοποιήσει το σωστό όνομα και
  έγκυρα ορίσματα, η αναζήτηση πρέπει να εντοπίσει το θέμα και η τελική απάντηση πρέπει να
  χρησιμοποιεί το αποτέλεσμα.
- Το κείμενο σφάλματος της δοκιμής περιορίζεται στους 500 χαρακτήρες. Μπορεί να περιέχει τοπικές διαδρομές, γι' αυτό
  διαβάστε το πριν το κοινοποιήσετε.
- Ο προκαταρκτικός έλεγχος δεν καλεί ποτέ τις συναρτήσεις του SDK που κατεβάζουν ένα μοντέλο ή
  παρόχους εκτέλεσης, καταχωρίζουν ένα μοντέλο ή εκκινούν μια υπηρεσία web. Μια δοκιμή αποτυγχάνει αν
  κάποιο από αυτά τα ονόματα εμφανιστεί στον κώδικα.
- Η ζωντανή διαδρομή δεν έχει εκτελεστεί με πραγματικό SDK. Δείτε το τέλος αυτού του αρχείου.

### Κύκλος ζωής τοπικών μοντέλων

Δεν εντοπίστηκε πολιτική κύκλου ζωής ή απόσυρσης του Foundry Local. Καταγράψτε «δεν βρέθηκε ειδοποίηση
» μαζί με την ημερομηνία και τις πηγές που ελέγξατε στο αίτημα αλλαγής και
ελέγξτε ξανά πριν από τη δημοσίευση και κάθε μήνα. Ο προκαταρκτικός έλεγχος δεν μπορεί να το κάνει
για εσάς. Μπορεί μόνο να εντοπίσει ότι ένα ψευδώνυμο έπαψε να υπάρχει στον κατάλογο (`alias_missing`).

Ένα `phi-3` ψευδώνυμο προσθέτει την προειδοποίηση `older_family`: προτιμήστε μια νεότερη οικογένεια σε νέα
παραδείγματα. Αυτή είναι προτίμηση επικαιρότητας, όχι ειδοποίηση απόσυρσης, και μια προειδοποίηση
δεν αλλάζει ποτέ την απόφαση.

## Κανόνες και δοκιμές

Κάθε κανόνας, λόγος NOT EXECUTED και προειδοποίηση έχει μια δοκιμή με όνομα `test_` και τον
κωδικό του. Μια δοκιμή ελέγχου στο `tests/test_guards.py` αποτυγχάνει όταν αυτοί οι πίνακες και ο
κώδικας διαφωνούν.

### Κανόνες κύκλου ζωής

| Κανόνας | Τύπος | Τι σημαίνει | Δοκιμή |
|---|---|---|---|
| `inventory_incomplete` | μη επαληθευμένο | Λείπουν η διαδρομή δείγματος, το μοντέλο, η τοποθεσία ή ο τύπος ανάπτυξης. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | μη επαληθευμένο | Η έκδοση είναι κενή, latest, default ή auto, αντί να είναι η ακριβής έκδοση που εξετάστηκε. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | εξαιρείται | Η ανάπτυξη επιλύεται σε διαφορετική έκδοση από εκείνη που εξετάστηκε. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | εξαιρείται | Η πολιτική αναβάθμισης μπορεί να μεταφέρει την ανάπτυξη σε άλλη έκδοση. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | μη επαληθευμένο | Δεν έχει καταγραφεί πολιτική αναβάθμισης. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | μη επαληθευμένο | Δεν υπάρχει καταχώριση κύκλου ζωής για το μοντέλο και την έκδοση. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | μη επαληθευμένο | Οι καταχωρίσεις αφορούν άλλη τοποθεσία, επομένως δεν υπάρχουν τεκμηριωμένα στοιχεία για αυτήν. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | μη επαληθευμένο | Οι καταχωρίσεις αφορούν άλλον τύπο ανάπτυξης, επομένως δεν υπάρχουν τεκμηριωμένα στοιχεία για αυτόν. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | μη επαληθευμένο | Δύο καταχωρίσεις για την ίδια πλειάδα διαφωνούν ως προς το στάδιο ή τις ημερομηνίες. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | εξαιρείται | Το στάδιο είναι προεπισκόπηση. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | εξαιρείται | Το στάδιο είναι παλαιού τύπου. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | εξαιρείται | Το στάδιο είναι υπό κατάργηση, καταργημένο ή αποσυρμένο. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | μη επαληθευμένο | Το στάδιο δεν είναι γενικά διαθέσιμο και δεν είναι ένα από όσα γνωρίζει ο προκαταρκτικός έλεγχος (όπως το Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | μη επαληθευμένο | Η ημερομηνία κατάργησης λείπει ή δεν είναι έγκυρη ημερομηνία. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | μη επαληθευμένο | Η ημερομηνία απόσυρσης λείπει ή δεν είναι έγκυρη ημερομηνία. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | εξαιρείται | Η κατάργηση έχει οριστεί για την ημερομηνία αποκοπής ή νωρίτερα (μη επαληθευμένο όταν η ημερομηνία είναι κατώτατο όριο). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | εξαιρείται | Η απόσυρση έχει οριστεί για την ημερομηνία αποκοπής ή νωρίτερα (μη επαληθευμένο όταν η ημερομηνία είναι κατώτατο όριο). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | μη επαληθευμένο | Ένα κατώτατο όριο ισχύει μόνο για το δημόσιο νέφος και για μοντέλο που δεν έχει υποστεί fine-tuning. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | μη επαληθευμένο | Δεν υπάρχουν τεκμηριωμένα στοιχεία που να αναφέρουν από πού προέρχεται η ημερομηνία ενός ορόσημου. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | μη επαληθευμένο | Η καταχώριση δεν αναφέρει καμία πηγή. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | μη επαληθευμένο | Η ημερομηνία ελέγχου UTC λείπει, δεν είναι έγκυρη ημερομηνία ή είναι μεταγενέστερη της ημερομηνίας αναφοράς. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | μη επαληθευμένο | Ο έλεγχος είναι παλαιότερος από έναν ημερολογιακό μήνα σε σχέση με την ημερομηνία αναφοράς. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | εξαιρείται ή μη επαληθευμένο όταν η εξάρτηση είναι | Μια κρυφή εξάρτηση (βαθμολογητής, μοντέλο εργαλείου, ορισμός agent, δρομολογητής) δεν πέρασε τους ίδιους κανόνες. | `LifecycleRuleTests.test_ineligible_dependency` |

### Κύκλος ζωής: NOT EXECUTED

| Αιτία | Τύπος | Τι σημαίνει | Δοκιμή |
|---|---|---|---|
| `no_inventory` | δεν εκτελέστηκε | Η απογραφή δεν περιλαμβάνει κανένα δείγμα που έχει αποσταλεί, επομένως δεν ελέγχθηκε τίποτα. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | δεν εκτελέστηκε | Δεν υπάρχουν καταχωρίσεις κύκλου ζωής, επομένως δεν μπορούν να τεκμηριωθούν στοιχεία. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | δεν εκτελέστηκε | Τα δεδομένα κύκλου ζωής εξήχθησαν χωρίς σύνδεση· δεν αποτελούν τεκμήρια. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | δεν εκτελέστηκε | Λείπει ένα αρχείο δεδομένων, δεν είναι JSON UTF-8 ή έχει εσφαλμένη δομή. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Κανόνες Foundry Local

| Κανόνας | Τύπος | Τι σημαίνει | Δοκιμή |
|---|---|---|---|
| `python_version_unsupported` | απορρίφθηκε | Η Python βρίσκεται εκτός των εκδόσεων 3.11 έως 3.14, του εύρους του SDK που έχει καρφιτσωθεί. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | απορρίφθηκε | Το εγκατεστημένο foundry-local-sdk δεν είναι ακριβώς η καρφιτσωμένη έκδοση. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | απορρίφθηκε | Το ψευδώνυμο δεν υπάρχει στον κατάλογο. Δεν αντικαθίσταται από κανένα άλλο μοντέλο. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | απορρίφθηκε | Η εγγραφή ψευδωνύμου ή η παραλλαγή CPU δεν προέρχεται από την πηγή Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | απορρίφθηκε | Η άδεια λείπει ή δεν είναι apache-2.0 ή MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | απορρίφθηκε | Το ψευδώνυμο δεν έχει παραλλαγή CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | απορρίφθηκε | Η παραλλαγή CPU δεν αναφέρει μέγεθος λήψης. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | απορρίφθηκε | Ένα μάθημα agent απαιτεί κλήση εργαλείων και η σημαία του καταλόγου είναι false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | απορρίφθηκε | Ένα μάθημα agent απαιτεί κλήση εργαλείων και ο κατάλογος δεν έχει σημαία. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | απορρίφθηκε | Η δοκιμή εκτελέστηκε και το μοντέλο δεν την πέρασε, ό,τι κι αν λέει η σημαία. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: ΔΕΝ ΕΚΤΕΛΕΣΤΗΚΕ

| Αιτία | Τύπος | Τι σημαίνει | Δοκιμή |
|---|---|---|---|
| `sdk_not_installed` | δεν εκτελέστηκε | Το foundry-local-sdk δεν είναι εγκατεστημένο, επομένως δεν υπάρχει Foundry Local εδώ. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | δεν εκτελέστηκε | Δεν δόθηκαν δεδομένα καταλόγου. Δώστε και τα δύο αρχεία καταλόγου ή χρησιμοποιήστε --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | δεν εκτελέστηκε | Λείπει ένα αρχείο καταλόγου, δεν είναι έγκυρο JSON σε UTF-8 ή έχει λανθασμένη μορφή. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | δεν εκτελέστηκε | Δεν ζητήθηκε ζωντανή δοκιμή. Δώστε --live με την παραλλαγή αποθηκευμένη στην cache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | δεν εκτελέστηκε | Η παραλλαγή δεν βρίσκεται στην τοπική cache μοντέλων· αυτός ο προκαταρκτικός έλεγχος δεν πραγματοποιεί ποτέ λήψη. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | δεν εκτελέστηκε | Δεν ήταν δυνατό το άνοιγμα του ζωντανού περιβάλλοντος εκτέλεσης. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: προειδοποιήσεις

| Προειδοποίηση | Τύπος | Τι σημαίνει | Δοκιμή |
|---|---|---|---|
| `older_family` | προειδοποίηση | Η οικογένεια phi-3 είναι παλαιότερη· τα νέα δείγματα θα πρέπει να προτιμούν μια νεότερη οικογένεια. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | προειδοποίηση | Η δοκιμή ολοκληρώθηκε, αλλά το κλείσιμο του SDK απέτυχε. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Άλλες περιπτώσεις και οι δοκιμές τους

| Περίπτωση | Δοκιμή |
|---|---|
| Μια τεκμηριωμένη επιλέξιμη πλειάδα με ορόσημα που είναι και τα δύο μεταγενέστερα γίνεται αποδεκτή | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Ένα ορόσημο που συμπίπτει με το όριο απορρίπτεται | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Ένα κατώτερο όριο μία ημέρα μετά το όριο γίνεται αποδεκτό | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Αν οποιοδήποτε ορόσημο βρίσκεται εντός του χρονικού διαστήματος, το δείγμα απορρίπτεται | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Το όριο περικόπτεται στο τέλος του μήνα | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` έκδοση 2025-12-11 που αποσύρεται στις 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` έκδοση 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Μια κατάργηση που αναφέρεται μόνο σε υποσημείωση | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Κάθε fixture απόρριψης ενεργοποιεί τον δικό του κανόνα | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Ένας grader που έχει ήδη καταργηθεί απορρίπτει το δείγμα | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Μια εξαγωγή χωρίς έλεγχο ταυτότητας ΔΕΝ ΕΚΤΕΛΕΙΤΑΙ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Κάθε έκβαση κύκλου ζωής αναφέρει μηδενικές κλήσεις δικτύου | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Ένα μάθημα συνομιλίας γίνεται αποδεκτό μόνο μετά από επιτυχή δοκιμή | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Ένα μάθημα agent γίνεται αποδεκτό μόνο μετά από επιτυχή ανταλλαγή εργαλείων | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Ένα μηχάνημα χωρίς Foundry Local ΔΕΝ ΕΚΤΕΛΕΙΤΑΙ και δεν ανοίγεται τίποτα | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Μια ζωντανή εκτέλεση αφήνει ανέγγιχτη μια παραλλαγή που δεν βρίσκεται στην cache | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixtures

Όλα τα fixtures είναι offline JSON με ένα `description`. Κανένα δεν περιέχει tenant,
συνδρομή, όνομα deployment, κλειδί ή endpoint.

| Fixture | Περιεχόμενο |
|---|---|
| `lifecycle/records.json` | Εγγραφές κύκλου ζωής. Τα `gpt-5.2`, `gpt-4o-mini` και `mistral-document-ai-2512` περιέχουν τιμές που διαβάστηκαν από τον περιφερειακό κατάλογο μοντέλων και το χρονοδιάγραμμα απόσυρσης στις 2026-12-11 (η `gpt-5.2` κατάργηση αποτελεί κατώτερο όριο). Κάθε `example-*` εγγραφή είναι ΣΥΝΘΕΤΙΚΗ. |
| `lifecycle/records_unauthenticated.json` | Μια εξαγωγή που επιχειρήθηκε χωρίς σύνδεση. |
| `lifecycle/inventory_eligible.json` | ΣΥΝΘΕΤΙΚΑ δείγματα που γίνονται αποδεκτά στις 2026-12-11. |
| `lifecycle/inventory_regression.json` | Τα τρία δείγματα παλινδρόμησης, όλα απορριφθέντα στις 2026-12-11. |
| `lifecycle/inventory_rejections.json` | ΣΥΝΘΕΤΙΚΑ δείγματα που ενεργοποιούν το καθένα από έναν κανόνα. |
| `lifecycle/inventory_empty.json` | Χωρίς δείγματα: ΔΕΝ ΕΚΤΕΛΕΣΤΗΚΕ. |
| `foundry_local/aliases.json` | Η δομή του `foundry model list -o json`: εννέα εγγραφές αντιγραμμένες από πραγματική εξαγωγή και τρεις ΣΥΝΘΕΤΙΚΕΣ `example-*` εγγραφές για τους κανόνες πηγής, άδειας χρήσης και μεγέθους. |
| `foundry_local/variants.json` | Η δομή του `foundry model list --variants -o json`, με τον ίδιο διαχωρισμό πραγματικών και ΣΥΝΘΕΤΙΚΩΝ δεδομένων. |
| `foundry_local/environments.json` | Επώνυμοι συνδυασμοί Python και SDK, συμπεριλαμβανομένων των Python 3.15 και των SDK 2.5.0 και 1.2.4. Αυτές είναι περιγραφές, όχι πραγματικοί διερμηνευτές. |
| `foundry_local/probe_results.json` | Αποτελέσματα δοκιμών που χρησιμοποιήθηκαν ως ομοιώματα δοκιμών. Οι δύο αποτυχίες καταγράφηκαν από το SDK 2.5.0· τα σχήματα επιτυχίας και μη αποθηκευμένου στην cache δημιουργούνται τεχνητά. |

Οι διαδρομές στα αποθέματα είναι ενδεικτικές και δεν αντιστοιχούν σε αρχεία αυτού του αποθετηρίου.
Οι ημερομηνίες στις πραγματικές εγγραφές διαβάστηκαν στις 2026-12-11 και θα παλιώσουν: ανανεώστε
τες από τις πηγές προτού βασιστείτε σε αυτές για μια νέα απόφαση.

## Τι δεν επαληθεύτηκε

- Η ζωντανή δοκιμή Foundry Local δεν έχει εκτελεστεί με πραγματικό SDK. Οι δοκιμές
  την εκτελούν μόνο μέσω ενός πλαστού SDK (`tests/_fake_sdk.py`).
- Δεν έχει επαληθευτεί αν η αρχικοποίηση του SDK ή η καταχώριση του καταλόγου του προκαλεί
  αιτήματα δικτύου. Θεωρήστε το `--live` ως κάτι που ενδέχεται να χρησιμοποιεί το δίκτυο.
- Δεν έχει επαληθευτεί πώς αντιστοιχίζει ο κατάλογος του SDK την `Public` πηγή. Σε μία
  καταγεγραμμένη εκτέλεση, το SDK εμφάνισε 52 ψευδώνυμα ενώ το CLI εμφάνισε 53, χωρίς
  `deepseek-r1-1.5b`. Ένας ζωντανός κατάλογος αναφέρει αυτό το ψευδώνυμο ως `alias_missing` και μια
  εξαγωγή CLI ως `no_cpu_variant`. Και τα δύο απορρίπτονται.
- Οι μορφές εξόδου των `az cognitiveservices model list` και μιας εντολής που
  παραθέτει deployments δεν έχουν επαληθευτεί.
- Οι καταγεγραμμένες αποτυχίες χρησιμοποιούν το SDK 2.5.0, όχι την καρφιτσωμένη έκδοση 2.4.1. Η
  `lookup_course_topic` δοκιμή δεν έχει εκτελεστεί στην έκδοση 2.4.1.
- Θεωρείται ότι υπάρχει μία παραλλαγή CPU ανά ψευδώνυμο: η πρώτη που παρατίθεται.
- Μια ημερομηνία και ώρα χωρίς μετατόπιση ώρας ερμηνεύεται ως UTC.
- Οι δοκιμές προστατευτικών ελέγχων είναι προειδοποιητικοί μηχανισμοί, όχι αποδείξεις. Εξετάζουν εισαγωγές και ονόματα και
  δεν μπορούν να δείξουν ότι καμία διαδρομή κώδικα δεν φτάνει στο δίκτυο.
- Οι δοκιμές εκτελέστηκαν μόνο σε Windows, με Python 3.10 έως 3.15.2. Η περίπτωση Python 3.15
  του προκαταρκτικού ελέγχου Foundry Local ελέγχεται με περιγραφόμενο περιβάλλον,
  όχι με SDK σε πραγματικό διερμηνευτή 3.15, επειδή το καρφιτσωμένο SDK δεν
  υποστηρίζει την 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->