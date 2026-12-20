# Introduzione alla visione artificiale

[Visione artificiale](https://wikipedia.org/wiki/Computer_vision) è una disciplina che mira a consentire ai computer di acquisire una comprensione di alto livello delle immagini digitali. È una definizione piuttosto ampia, perché *comprendere* può significare molte cose diverse, tra cui individuare un oggetto in un'immagine (**rilevamento degli oggetti**)capire cosa sta succedendo (**rilevamento degli eventi**)descrivere un'immagine a parole o ricostruire una scena in 3D. Esistono anche compiti specifici relativi alle immagini di persone: stima dell'età e delle emozioni, rilevamento e identificazione dei volti e stima della posa 3D, per citarne alcuni.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Uno dei compiti più semplici della visione artificiale è la **classificazione delle immagini**.

La visione artificiale è spesso considerata un ramo dell'IA. Oggi la maggior parte dei compiti di visione artificiale viene risolta usando reti neurali. In questa sezione scopriremo di più sul tipo speciale di reti neurali usato per la visione artificiale: le [reti neurali convoluzionali](../07-ConvNets/README.md).

Tuttavia, prima di fornire l'immagine a una rete neurale, in molti casi è utile applicare alcune tecniche algoritmiche per migliorarla.

Sono disponibili diverse librerie Python per l'elaborazione delle immagini:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** può essere usato per leggere/e scrivere diversi formati di immagine. Supporta anche ffmpeg, uno strumento utile per convertire i fotogrammi video in immagini.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (conosciuta anche come PIL) è un po' più potente e supporta anche alcune operazioni di manipolazione delle immagini, come la trasformazione graduale, la regolazione della palette e altro ancora.
* **[OpenCV](https://opencv.org/)** è una potente libreria di elaborazione delle immagini scritta in C++, diventata lo *de facto* standard per l'elaborazione delle immagini. Dispone di una comoda interfaccia Python.
* **[dlib](http://dlib.net/)** è una libreria C++ che implementa molti algoritmi di apprendimento automatico, compresi alcuni algoritmi di visione artificiale. Dispone anche di un'interfaccia Python e può essere usata per compiti complessi come il rilevamento dei volti e dei punti di riferimento facciali.

## OpenCV

[OpenCV](https://opencv.org/) è considerato lo *de facto* standard per l'elaborazione delle immagini. Contiene molti algoritmi utili, implementati in C++. È possibile usare OpenCV anche da Python.

Un buon punto di partenza per imparare OpenCV è [questo corso Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). Nel nostro programma non ci proponiamo di imparare OpenCV, ma di mostrarti alcuni esempi di come e quando può essere usato.

### Caricamento delle immagini

In Python, le immagini possono essere rappresentate comodamente da array NumPy. Ad esempio, le immagini in scala di grigi di 320x200 pixel vengono memorizzate in un array 200x320, mentre le immagini a colori delle stesse dimensioni hanno forma 200x320x3 (per i 3 canali di colore). Per caricare un'immagine, puoi usare il codice seguente:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Tradizionalmente, OpenCV usa la codifica BGR (Blu-Verde-Rosso) per le immagini a colori, mentre gli altri strumenti Python usano la più tradizionale codifica RGB (Rosso-Verde-Blu). Per visualizzare correttamente l'immagine, devi convertirla nello spazio colore RGB, scambiando le dimensioni dell'array NumPy oppure chiamando una funzione di OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

La stessa `cvtColor` funzione può essere usata per eseguire altre trasformazioni dello spazio colore, come convertire un'immagine in scala di grigi o nello spazio colore HSV (Tonalità-Saturazione-Valore) .

Puoi anche usare OpenCV per caricare un video fotogramma per fotogramma: un esempio è disponibile nell'esercitazione [Notebook OpenCV](OpenCV.ipynb).

### Elaborazione delle immagini

Prima di fornire un'immagine a una rete neurale, potresti voler applicare diversi passaggi di pre-elaborazione. OpenCV può fare molte cose, tra cui:

* **Ridimensionare** l'immagine usando `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Sfocare** l'immagine usando `im = cv2.medianBlur(im,3)` oppure `im = cv2.GaussianBlur(im, (3,3), 0)`
* Modificare la **luminosità e il contrasto** dell'immagine si può fare manipolando gli array NumPy, come descritto [in questa nota su Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Applicando la [sogliatura](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) chiamando le `cv2.threshold`/`cv2.adaptiveThreshold` funzioni, spesso preferibili alla regolazione della luminosità o del contrasto.
* Applicando diverse [trasformazioni](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) all'immagine:
    - **[Le trasformazioni affini](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** possono essere utili se devi combinare rotazione, ridimensionamento e inclinazione dell'immagine e conosci le posizioni di origine e di destinazione di tre punti nell'immagine. Le trasformazioni affini mantengono parallele le rette parallele.
    - **[Le trasformazioni prospettiche](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** possono essere utili quando conosci le posizioni di origine e di destinazione di 4 punti nell'immagine. Ad esempio, se scatti una foto di un documento rettangolare con la fotocamera di uno smartphone da una certa angolazione e vuoi ottenere un'immagine rettangolare del documento stesso.
* Comprendere il movimento all'interno dell'immagine usando il **[flusso ottico](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Esempi di utilizzo della visione artificiale

Nel nostro [Notebook OpenCV](OpenCV.ipynb), presentiamo alcuni esempi di come la visione artificiale può essere usata per svolgere compiti specifici:

* **Pre-elaborazione della fotografia di un libro Braille**. Vedremo come usare la sogliatura, il rilevamento delle caratteristiche, la trasformazione prospettica e le manipolazioni NumPy per separare i singoli simboli Braille, così da poterli classificare in seguito con una rete neurale.

![Immagine Braille](../../../../../translated_images/it/braille.341962ff76b1bd70.webp) | ![Immagine Braille pre-elaborata](../../../../../translated_images/it/braille-result.46530fea020b03c7.webp) | ![Simboli Braille](../../../../../translated_images/it/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Immagine tratta da [OpenCV.ipynb](OpenCV.ipynb)

* **Rilevamento del movimento in un video tramite la differenza tra fotogrammi**. Se la videocamera è fissa, i fotogrammi acquisiti dovrebbero essere molto simili tra loro. Poiché i fotogrammi sono rappresentati come array, basta sottrarre gli array di due fotogrammi consecutivi per ottenere la differenza tra i pixel, che dovrebbe essere ridotta nei fotogrammi statici e aumentare in presenza di un movimento significativo nell'immagine.

![Immagine dei fotogrammi video e delle relative differenze](../../../../../translated_images/it/frame-difference.706f805491a0883c.webp)

> Immagine tratta da [OpenCV.ipynb](OpenCV.ipynb)

* **Rilevamento del movimento tramite flusso ottico**. [Il flusso ottico](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) ci consente di capire come si spostano i singoli pixel nei fotogrammi video. Esistono due tipi di flusso ottico:

   - **Flusso ottico denso** calcola il campo vettoriale che indica, per ogni pixel, dove si sta spostando
   - **Flusso ottico sparso** si basa sull'individuazione di alcune caratteristiche distintive nell'immagine (ad es. i bordi), tracciandone poi la traiettoria da un fotogramma all'altro.

![Immagine del flusso ottico](../../../../../translated_images/it/optical.1f4a94464579a83a.webp)

> Immagine tratta da [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Notebook di esempio: OpenCV [prova OpenCV in azione](OpenCV.ipynb)

Facciamo alcuni esperimenti con OpenCV esplorando il [Notebook OpenCV](OpenCV.ipynb)

## Conclusione

A volte, compiti relativamente complessi, come il rilevamento del movimento o delle punte delle dita, possono essere risolti esclusivamente con la visione artificiale. È quindi molto utile conoscere le tecniche di base della visione artificiale e ciò che possono fare librerie come OpenCV.

## 🚀 Sfida

Guarda [questo video](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) della serie AI Show per scoprire il progetto Cortic Tigers e come hanno realizzato una soluzione basata su blocchi per rendere accessibili a tutti i compiti di visione artificiale tramite un robot. Cerca informazioni su altri progetti simili che aiutano i nuovi utenti a entrare in questo campo.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Ripasso e studio individuale

Leggi di più sul flusso ottico [in questo ottimo tutorial](https://learnopencv.com/optical-flow-in-opencv/).

## [Compito](lab/README.md)

In questo laboratorio, acquisirai un video con gesti semplici e il tuo obiettivo sarà estrarre i movimenti verso l'alto,/il basso,/a sinistra e/a destra usando il flusso ottico.

<img src="../../../../../translated_images/it/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->