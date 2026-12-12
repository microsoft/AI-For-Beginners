# Ανίχνευση κεφαλών με χρήση του συνόλου δεδομένων Hollywood Heads

Εργαστηριακή εργασία από το [Πρόγραμμα σπουδών AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Εργασία

Η καταμέτρηση των ανθρώπων σε ροή βίντεο από κάμερα παρακολούθησης είναι μια σημαντική εργασία, η οποία μας επιτρέπει να εκτιμήσουμε τον αριθμό των επισκεπτών σε καταστήματα, τις ώρες αιχμής σε ένα εστιατόριο κ.λπ. Για να επιλύσουμε αυτή την εργασία, πρέπει να μπορούμε να ανιχνεύουμε ανθρώπινες κεφαλές από διαφορετικές γωνίες. Για να εκπαιδεύσουμε ένα μοντέλο ανίχνευσης αντικειμένων ώστε να εντοπίζει ανθρώπινες κεφαλές, μπορούμε να χρησιμοποιήσουμε το [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Το σύνολο δεδομένων

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) περιλαμβάνει 369.846 ανθρώπινες κεφαλές, επισημειωμένες σε 224.740 καρέ ταινιών του Χόλιγουντ. Διατίθεται σε μορφή [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , όπου για κάθε εικόνα υπάρχει επίσης ένα αρχείο περιγραφής XML που μοιάζει με το εξής:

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

Σε αυτό το σύνολο δεδομένων υπάρχει μόνο μία κατηγορία αντικειμένων `head`, και για κάθε κεφαλή λαμβάνετε τις συντεταγμένες του πλαισίου οριοθέτησης. Μπορείτε να αναλύσετε XML χρησιμοποιώντας βιβλιοθήκες Python ή να χρησιμοποιήσετε [αυτή τη βιβλιοθήκη](https://pypi.org/project/pascal-voc/) για να χειριστείτε απευθείας τη μορφή PASCAL VOC.

## Εκπαίδευση ανίχνευσης αντικειμένων 

Μπορείτε να εκπαιδεύσετε ένα μοντέλο ανίχνευσης αντικειμένων με έναν από τους παρακάτω τρόπους:

* Χρησιμοποιώντας το [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) και το Python API του για να εκπαιδεύσετε προγραμματιστικά το μοντέλο στο cloud. Το Custom Vision δεν μπορεί να χρησιμοποιήσει περισσότερες από μερικές εκατοντάδες εικόνες για την εκπαίδευση του μοντέλου, επομένως ίσως χρειαστεί να περιορίσετε το σύνολο δεδομένων.
* Χρησιμοποιώντας το παράδειγμα από το [Εκπαιδευτικό πρόγραμμα Keras](https://keras.io/examples/vision/retinanet/) για να εκπαιδεύσετε ένα μοντέλο RetinaNet.
* Χρησιμοποιώντας την ενσωματωμένη μονάδα [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) του torchvision.
* Βελτιστοποιώντας έναν προεκπαιδευμένο ανιχνευτή από το torchvision, όπως περιγράφεται στο [Εκπαιδευτικό πρόγραμμα προσαρμογής ανίχνευσης αντικειμένων του TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Αυτός είναι ο ταχύτερος τρόπος για να πετύχετε καλό αποτέλεσμα σε ένα μικρό υποσύνολο του συνόλου δεδομένων· το [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) σημειωματάριο δείχνει πώς να φορτώσετε και να εκτελέσετε έναν τέτοιο ανιχνευτή.

## Συμπέρασμα

Η ανίχνευση αντικειμένων είναι μια εργασία που απαιτείται συχνά στη βιομηχανία. Παρόλο που υπάρχουν ορισμένες υπηρεσίες που μπορούν να χρησιμοποιηθούν για την εκτέλεση ανίχνευσης αντικειμένων, (όπως το [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), είναι σημαντικό να κατανοείτε πώς λειτουργεί η ανίχνευση αντικειμένων και να μπορείτε να εκπαιδεύετε τα δικά σας μοντέλα.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->