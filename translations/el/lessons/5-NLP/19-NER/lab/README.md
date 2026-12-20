# NER

Εργαστηριακή εργασία από το [Πρόγραμμα σπουδών AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Εργασία

Σε αυτό το εργαστήριο, πρέπει να εκπαιδεύσετε ένα μοντέλο αναγνώρισης ονομαστικών οντοτήτων για ιατρικούς όρους.

## Το σύνολο δεδομένων

Για να εκπαιδεύσουμε ένα μοντέλο NER, χρειαζόμαστε ένα σωστά επισημασμένο σύνολο δεδομένων με ιατρικές οντότητες. [σύνολο δεδομένων BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) περιέχει επισημασμένες οντότητες ασθενειών και χημικών ουσιών από περισσότερες από 1.500 εργασίες. Μπορείτε να κατεβάσετε το σύνολο δεδομένων αφού εγγραφείτε στον ιστότοπό τους.

Το σύνολο δεδομένων BC5CDR έχει την εξής μορφή:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Σε αυτό το σύνολο δεδομένων, οι δύο πρώτες γραμμές περιέχουν τον τίτλο και την περίληψη μιας εργασίας, ενώ στη συνέχεια παρατίθενται μεμονωμένες οντότητες, με τις θέσεις αρχής και τέλους τους μέσα στο τμήμα τίτλου και περίληψης. Εκτός από τον τύπο της οντότητας, λαμβάνετε και το αναγνωριστικό οντολογίας της οντότητας σε κάποια ιατρική οντολογία.

Θα χρειαστεί να γράψετε κώδικα Python για να το μετατρέψετε σε κωδικοποίηση BIO.

## Το δίκτυο

Μια πρώτη προσπάθεια για NER μπορεί να γίνει με τη χρήση ενός δικτύου LSTM, όπως στο παράδειγμά μας που είδατε κατά τη διάρκεια του μαθήματος. Ωστόσο, στις εργασίες NLP, [η αρχιτεκτονική transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))και συγκεκριμένα τα [γλωσσικά μοντέλα BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) παρουσιάζουν πολύ καλύτερα αποτελέσματα. Τα προεκπαιδευμένα μοντέλα BERT κατανοούν τη γενική δομή μιας γλώσσας και μπορούν να προσαρμοστούν σε συγκεκριμένες εργασίες με σχετικά μικρά σύνολα δεδομένων και χαμηλό υπολογιστικό κόστος.

Καθώς σκοπεύουμε να εφαρμόσουμε το NER σε ιατρικό πλαίσιο, είναι λογικό να χρησιμοποιήσουμε ένα μοντέλο BERT εκπαιδευμένο σε ιατρικά κείμενα. Η Microsoft Research κυκλοφόρησε ένα προεκπαιδευμένο μοντέλο με την ονομασία [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (παλαιότερα ονομαζόταν *PubMedBERT*; δείτε τη [δημοσίευση](https://arxiv.org/abs/2007.15779)). Προεκπαιδεύτηκε από την αρχή σε περιλήψεις από το αποθετήριο [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Το *de facto* πρότυπο για την εκπαίδευση μοντέλων transformer είναι η βιβλιοθήκη [Hugging Face Transformers](https://huggingface.co/) . Περιλαμβάνει επίσης ένα αποθετήριο προεκπαιδευμένων μοντέλων που συντηρούνται από την κοινότητα, μεταξύ των οποίων και το BiomedBERT. Για να φορτώσουμε και να χρησιμοποιήσουμε αυτό το μοντέλο, χρειαζόμαστε μόνο λίγες γραμμές κώδικα:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Αυτό μας δίνει το `model` ίδιο το μοντέλο, κατασκευασμένο για την εργασία ταξινόμησης token με χρήση `classes` του αριθμού των κλάσεων, καθώς και το `tokenizer` αντικείμενο που μπορεί να χωρίσει το κείμενο εισόδου σε tokens. Θα χρειαστεί να μετατρέψετε το σύνολο δεδομένων σε μορφή BIO, λαμβάνοντας υπόψη την τμηματοποίηση σε tokens του BiomedBERT. Μπορείτε να χρησιμοποιήσετε [αυτό το απόσπασμα κώδικα Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) ως πηγή έμπνευσης.

## Συμπέρασμα

Αυτή η εργασία είναι πολύ κοντά στην πραγματική εργασία που πιθανότατα θα χρειαστεί να κάνετε, αν θέλετε να αντλήσετε περισσότερες πληροφορίες από μεγάλους όγκους κειμένων φυσικής γλώσσας. Στην περίπτωσή μας, μπορούμε να εφαρμόσουμε το εκπαιδευμένο μοντέλο μας στο [σύνολο δεδομένων εργασιών που σχετίζονται με την COVID-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) και να δούμε ποιες πληροφορίες θα μπορέσουμε να αντλήσουμε. [Αυτή η ανάρτηση ιστολογίου](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) και [αυτή η εργασία](https://www.mdpi.com/2504-2289/6/1/4) περιγράφουν την έρευνα που μπορεί να γίνει σε αυτό το σώμα εργασιών χρησιμοποιώντας NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->