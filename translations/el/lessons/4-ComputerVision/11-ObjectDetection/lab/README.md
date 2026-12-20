# Ανίχνευση κεφαλιών με χρήση του συνόλου δεδομένων Hollywood Heads

Εργαστηριακή εργασία από το [Πρόγραμμα σπουδών AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Εργασία

Η καταμέτρηση των ανθρώπων στη ροή βίντεο από κάμερα παρακολούθησης είναι μια σημαντική εργασία που μας επιτρέπει να εκτιμήσουμε τον αριθμό των επισκεπτών σε καταστήματα, τις ώρες αιχμής σε ένα εστιατόριο κ.λπ. Για να επιλύσουμε αυτή την εργασία, πρέπει να μπορούμε να ανιχνεύουμε ανθρώπινα κεφάλια από διαφορετικές γωνίες. Για να εκπαιδεύσουμε ένα μοντέλο ανίχνευσης αντικειμένων ώστε να ανιχνεύει ανθρώπινα κεφάλια, μπορούμε να χρησιμοποιήσουμε το [Σύνολο δεδομένων Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Το σύνολο δεδομένων

[Σύνολο δεδομένων Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) περιέχει 369.846 ανθρώπινα κεφάλια με επισημειώσεις σε 224.740 καρέ ταινιών του Χόλιγουντ. Παρέχεται σε μορφή [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , όπου για κάθε εικόνα υπάρχει επίσης ένα αρχείο περιγραφής XML που μοιάζει ως εξής:

```xml
<annotation>
	<folder>HollywoodHeads</folder>
	<filename>mov_021_149390.jpeg</filename>
	<source>
		<database>HollywoodHeads 2015 Database</database>
		<annotation>HollywoodHeads 2015</annotation>
		<image>WILLOW</image>
	</source>
	<size>
		<width>608</width>
		<height>320</height>
		<depth>3</depth>
	</size>
	<segmented>0</segmented>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>201</xmin>
			<ymin>1</ymin>
			<xmax>480</xmax>
			<ymax>263</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>3</xmin>
			<ymin>4</ymin>
			<xmax>241</xmax>
			<ymax>285</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
</annotation>
```

Σε αυτό το σύνολο δεδομένων υπάρχει μόνο μία κατηγορία αντικειμένων `head`, και για κάθε κεφάλι λαμβάνετε τις συντεταγμένες του πλαισίου οριοθέτησης. Μπορείτε να αναλύσετε XML χρησιμοποιώντας βιβλιοθήκες Python ή να χρησιμοποιήσετε [αυτή τη βιβλιοθήκη](https://pypi.org/project/pascal-voc/) για να χειριστείτε απευθείας τη μορφή PASCAL VOC.

## Εκπαίδευση ανίχνευσης αντικειμένων 

Μπορείτε να εκπαιδεύσετε ένα μοντέλο ανίχνευσης αντικειμένων με έναν από τους παρακάτω τρόπους:

* Χρησιμοποιήστε το παράδειγμα από το [Εκπαιδευτικό πρόγραμμα Keras](https://keras.io/examples/vision/retinanet/) για να εκπαιδεύσετε ένα μοντέλο RetinaNet.
* Χρησιμοποιήστε το μοντέλο [RetinaNet του torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Βελτιστοποιήστε έναν προεκπαιδευμένο ανιχνευτή από το torchvision, όπως περιγράφεται στο [Εκπαιδευτικό πρόγραμμα βελτιστοποίησης ανίχνευσης αντικειμένων του TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Το σημειωματάριο [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) δείχνει πώς να φορτώσετε και να εκτελέσετε έναν προεκπαιδευμένο ανιχνευτή.

Το Azure Custom Vision ήταν μια ακόμη επιλογή στο cloud, αλλά η Microsoft θα το αποσύρει στις 25 Σεπτεμβρίου 2028. Δείτε τις [οδηγίες μετάβασης](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) αν το χρησιμοποιείτε ήδη. Οι παραπάνω τοπικές προσεγγίσεις δεν απαιτούν συνδρομή στο cloud.

## Συμπέρασμα

Η ανίχνευση αντικειμένων απαιτείται συχνά στη βιομηχανία. Η κατανόηση του τρόπου λειτουργίας της σάς βοηθά να αξιολογείτε και να εκπαιδεύετε μοντέλα για τα δικά σας δεδομένα.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->