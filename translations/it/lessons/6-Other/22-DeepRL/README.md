# Apprendimento per rinforzo profondo

L'apprendimento per rinforzo (RL) è considerato uno dei paradigmi fondamentali dell'apprendimento automatico, insieme all'apprendimento supervisionato e non supervisionato. Mentre nell'apprendimento supervisionato ci basiamo su un insieme di dati con risultati noti, l'RL si fonda sull' **apprendimento attraverso la pratica**. Per esempio, quando vediamo per la prima volta un videogioco, iniziamo a giocare anche senza conoscerne le regole e presto riusciamo a migliorare le nostre abilità semplicemente giocando e adattando il nostro comportamento.

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Per eseguire l'RL, servono:

* Un **ambiente** o **simulatore** che stabilisca le regole del gioco. Dovremmo poter eseguire esperimenti nel simulatore e osservarne i risultati.
* Una **funzione di ricompensa**, che indichi il successo del nostro esperimento. Nel caso dell'apprendimento di un videogioco, la ricompensa sarebbe il punteggio finale.

Un agente usa le ricompense per adattare il proprio comportamento nel corso di molti episodi, anche se i singoli episodi non devono necessariamente portare a un miglioramento. Alcuni ambienti forniscono un riscontro dopo ogni azione, mentre altri offrono ricompense rare o ritardate. Una singola ricompensa non rivela sempre quanto un'azione precedente abbia contribuito al risultato finale.

Durante l'RL, in genere eseguiamo molti esperimenti. In ogni esperimento, dobbiamo trovare un equilibrio tra seguire la strategia ottimale che abbiamo appreso finora (**sfruttamento**) ed esplorare nuovi stati possibili (**esplorazione**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) è il successore mantenuto di OpenAI Gym. Offre un'interfaccia comune per ambienti come CartPole e Mountain Car; alcuni ambienti richiedono pacchetti aggiuntivi. Consulta la [guida introduttiva](https://gymnasium.farama.org/introduction/basic_usage/) per la configurazione.

> I notebook CartPole qui sotto usano Gymnasium. Uno usa TensorFlow e due PyTorch. La visualizzazione opzionale richiede l' `classic-control` extra (`pip install "gymnasium[classic-control]"`) e uno schermo. I risultati dell'addestramento variano da un'esecuzione all'altra e potrebbe essere necessario addestrare ulteriormente l'agente prima che riesca a mantenere il palo in equilibrio.

## Bilanciamento del CartPole

Probabilmente avrete tutti visto dispositivi moderni per mantenere l'equilibrio, come il *Segway* o gli *hoverboard*. Questi dispositivi riescono a mantenersi automaticamente in equilibrio regolando le ruote in risposta a un segnale proveniente da un accelerometro o da un giroscopio. In questa sezione impareremo a risolvere un problema simile: bilanciare un palo. È simile alla situazione in cui un artista circense deve tenere in equilibrio un palo sulla mano, ma in questo caso il bilanciamento avviene solo in 1D.

Una versione semplificata del problema del bilanciamento è nota come problema del **CartPole** . Nel mondo CartPole abbiamo una piattaforma orizzontale che può spostarsi a sinistra o a destra e l'obiettivo è mantenere in equilibrio un palo verticale sulla piattaforma mentre si muove.

<img alt="a cartpole" src="../../../../../translated_images/it/cartpole.f52a67f27e058170.webp" width="200"/>

Per creare e usare questo ambiente, bastano un paio di righe di codice Python:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

È possibile accedere a ogni ambiente esattamente nello stesso modo:
* `env.reset()` avvia un episodio. Restituisce la prima osservazione e un `info` dizionario con informazioni aggiuntive.
* `env.step(action)` esegue un'azione e restituisce cinque valori: l'osservazione successiva, la ricompensa, `terminated`, `truncated` e `info`.
  * `terminated` indica `True` che l'attività ha raggiunto uno stato finale. In CartPole, ciò accade quando il palo si inclina troppo o il carrello si allontana troppo dal centro.
  * `truncated` indica `True` che un limite esterno, come il numero massimo di passi, interrompe l'episodio.
  * Entrambi i casi terminano l'episodio, quindi eseguiamo un ciclo finché `terminated or truncated`.

Perché ci sono due flag? Dopo il raggiungimento di un limite di tempo, il palo potrebbe continuare a restare in equilibrio, quindi un algoritmo di apprendimento può usare una propria stima della ricompensa ancora da ottenere. Apprendere usando una propria stima della ricompensa futura, invece di attendere le ricompense effettive, si chiama **bootstrap**. Dopo una caduta non si può più ottenere altro, quindi non c'è nulla da stimare. Ritroverete questa idea nei notebook actor-critic.

Questo esempio viene eseguito senza schermo e usa una strategia casuale, quindi non addestra un agente. Per visualizzarlo in una finestra, create un ambiente separato con `render_mode="human"`; il rendering richiede uno schermo compatibile e le dipendenze classic-control.

> Molti tutorial più datati sono stati scritti per versioni precedenti del pacchetto `gym` , in cui `step()` restituisce quattro valori. Se vedete `ValueError: too many values to unpack (expected 4)`, il codice si aspetta quattro valori; Gymnasium ne restituisce cinque, come mostrato sopra.

Nell'esempio qui sopra eseguiamo un'azione casuale a ogni passo, ed è per questo che l'esperimento dura pochissimo:

![CartPole senza bilanciamento](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

L'obiettivo di un algoritmo RL è addestrare un modello, la cosiddetta **politica** &pi; , che restituisce l'azione in risposta a un determinato stato. Possiamo anche considerare la politica come probabilistica: per esempio, per ogni stato *s* e azione *a* restituisce la probabilità &pi;(*a*|*s*) di dover scegliere *a* nello stato *s*.

## Algoritmo dei gradienti di policy

Il modo più immediato per modellare una politica consiste nel creare una rete neurale che riceva gli stati in ingresso e restituisca le azioni corrispondenti (o, più precisamente, le probabilità di tutte le azioni). In un certo senso, sarebbe simile a un normale problema di classificazione, con una differenza fondamentale: non sappiamo in anticipo quali azioni dovremmo scegliere a ogni passo.

L'idea è stimare queste probabilità. Per ogni passo calcoliamo il **ritorno scontato**: , cioè la ricompensa di quel passo più le ricompense future, ponderate con potenze successive di &gamma; (, per esempio 0,99). Pertanto, le ricompense più lontane nel futuro hanno un peso minore dal punto di vista di quel passo. L'aggiornamento della politica aumenta la probabilità delle azioni associate a ritorni più elevati.

> Per saperne di più sull'algoritmo dei gradienti di policy e vederlo in azione, consultate il [notebook di esempio](CartPole-RL-TF.ipynb).

## Algoritmo Actor-Critic

Una versione migliorata dell'approccio dei gradienti di policy è chiamata **Actor-Critic**. L'idea principale è addestrare la rete neurale affinché restituisca due elementi:

* La politica, che determina quale azione scegliere. Questa parte è chiamata **attore**
* La stima della ricompensa totale che possiamo aspettarci di ottenere in questo stato: questa parte è chiamata **critico**.

A differenza dei ruoli antagonisti in una [GAN](../../4-ComputerVision/10-GANs/README.md), attore e critico collaborano: il critico stima il ritorno atteso e contribuisce ad addestrare l'attore. Possono condividere alcuni livelli della rete.

Poiché conosciamo sia le ricompense cumulative effettive sia i risultati restituiti dal critico durante l'esperimento, è relativamente facile costruire una funzione di perdita che minimizzi la differenza tra questi valori. In questo modo otteniamo la **perdita del critico**. Possiamo calcolare la **perdita dell'attore** usando lo stesso approccio dell'algoritmo dei gradienti di policy.

Dopo aver eseguito uno di questi algoritmi, possiamo aspettarci che il nostro CartPole si comporti così:

![un CartPole in equilibrio](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL basato sui valori: Deep Q-Network (DQN)

I metodi basati sui gradienti di policy, incluso actor-critic, apprendono direttamente la **politica** . Un'altra famiglia di algoritmi RL apprende quanto sia **valorizzata** ciascuna azione e poi ricava la politica da questi valori.

L'elemento centrale è la **funzione Q** (Q sta per *qualità*). *Q*(*s*, *a*) è la ricompensa scontata totale che ci aspettiamo di raccogliere se scegliamo l'azione *a* nello stato *s*, e poi continuiamo a giocare nel miglior modo possibile. Se conoscessimo *Q*, , la politica sarebbe ovvia: in ogni stato basterebbe scegliere l'azione con il valore più alto:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Nella sezione Actor-Critic, il *critico* stimava il valore di uno **stato** *V*(*s*). La funzione Q è simile, ma stima il valore di una **coppia stato-azione**, , consentendoci così di scegliere tra le azioni senza un attore separato.

### L'equazione di Bellman

La funzione Q ha una bella proprietà ricorsiva. Il valore di scegliere l'azione *a* nello stato *s* è la ricompensa *r* che riceviamo subito, più il valore scontato della migliore azione nello stato successivo *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Qui &gamma; è lo stesso fattore di sconto usato per i gradienti di policy. Il **Q-learning** classico memorizza *Q* in una tabella (, con una riga per stato e una colonna per azione) e sposta ripetutamente ogni voce verso il membro destro di questa equazione. Il tasso di apprendimento &alpha; determina l'entità di ogni aggiornamento:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Una tabella funziona solo quando gli stati sono pochi. In CartPole lo stato è composto da 4 numeri continui, quindi gli stati sono infiniti. L'idea del **Deep Q-Network (DQN)** è sostituire la tabella con una rete neurale che riceve uno stato e restituisce un valore Q per ogni azione (: per CartPole, due valori: «spingi a sinistra» e «spingi a destra»). La addestriamo come un modello di regressione, con un obiettivo ricavato dall'equazione di Bellman:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Il notebook usa la **perdita di Huber** (`smooth_l1_loss` con la soglia predefinita pari a 1): è quadratica per errori piccoli e lineare per errori grandi, quindi gli errori occasionali di entità elevata hanno meno influenza rispetto all'errore quadratico. Solo `terminated` interrompe la ricompensa futura. Una troncatura dovuta al limite di tempo termina il ciclo dell'episodio, ma consente comunque di usare il bootstrap a partire dall'osservazione finale.

### Accorgimenti che rendono efficace DQN

Addestrare una rete sulle proprie predizioni è instabile, perché l'obiettivo continua a cambiare durante l'apprendimento e perché i passi consecutivi di un episodio sono fortemente correlati (a differenza degli esempi mescolati in un normale insieme di dati). L'algoritmo DQN, reso famoso dai [risultati di DeepMind sui giochi Atari](https://www.nature.com/articles/nature14236), usa tre elementi per affrontare questo problema:

* **Buffer di replay**. Memorizziamo ogni transizione (*s*, *a*, *r*, *s'*, *terminato*) in una memoria capiente e ci alleniamo su piccoli batch casuali estratti da essa. Questo riduce la correlazione tra gli esempi di un batch e ci permette di riutilizzare ogni esperienza più volte.
* **Rete target**. Manteniamo una seconda copia della rete, usata solo per calcolare gli obiettivi, e la aggiorniamo lentamente (copiando i pesi di tanto in tanto oppure fondendoli gradualmente a ogni passo). L'obiettivo resta invariato per un po', rendendo il problema di regressione molto più stabile.
* **&epsilon;Esplorazione epsilon-greedy**. Con probabilità &epsilon; scegliamo un'azione casuale; altrimenti scegliamo l'azione con il valore Q più alto. Iniziamo con &epsilon; un valore vicino a 1 (quindi prevalentemente **esplorazione**) e lo riduciamo gradualmente (per favorire sempre di più lo **sfruttamento**), esattamente l'equilibrio di cui abbiamo parlato all'inizio di questa lezione.

### Metodi basati sui valori e metodi basati sulla politica

| | **Basati sui valori** (Q-learning, DQN) | **Basati sulla politica** (Gradienti di policy, Actor-Critic) |
|---|---|---|
| Cosa apprende la rete | Il valore Q di ogni azione | La probabilità di ogni azione (e, per actor-critic, il valore dello stato) |
| Come scegliamo un'azione | Il valore Q più alto (la politica è *implicita*) | Campionamento dalla rete della politica (la politica è *esplicita*) |
| Spazio delle azioni | Solo azioni discrete (dobbiamo calcolare il massimo tra le azioni) | Azioni discrete o continue |
| Esplorazione | &epsilon;epsilon-greedy, aggiunta manualmente | Deriva dalla casualità intrinseca della politica |
| Riutilizzo dei dati | Elevato: le esperienze passate restano utili (tramite il buffer di replay) | Basso: in genere ogni esperienza viene usata per un solo aggiornamento |
| Punto debole tipico | Può essere instabile e sensibile agli iperparametri | Varianza elevata; sono necessari molti episodi |

**Quale dovresti scegliere?** DQN è un'opzione quando si dispone di un piccolo insieme di azioni discrete, come spingere il carrello CartPole a sinistra o a destra. Per azioni continue, come la coppia di un'articolazione robotica, si può usare un metodo basato sui gradienti di policy o actor-critic progettato per azioni continue. La tabella descrive queste implementazioni introduttive, non tutte le varianti di ciascun metodo.

## ✍️ Esercizi: gradienti di policy, Actor-Critic e DQN

Continua ad apprendere con i seguenti notebook:

* [RL in TensorFlow](CartPole-RL-TF.ipynb)
* [RL in PyTorch](CartPole-RL-PyTorch.ipynb)
* [Deep Q-Network (DQN) in PyTorch](CartPole-DQN-PyTorch.ipynb)

### Registro di esecuzione DQN

**ESECUZIONE COMPLETA, 12 dicembre 2026:** Tutte le 11 celle di codice sono state eseguite in un nuovo container Docker Linux senza accesso alla rete, con Python 3.12.16, PyTorch 2.15.0+cu132 (solo CPU), Gymnasium 1.4.0, NumPy 1.26.4 e Matplotlib 3.9.4. Il container aveva un limite di due CPU; PyTorch ha usato un solo thread CPU. Con seed di addestramento 0 sono stati eseguiti tutti i 400 episodi e i 46.301 passi nell'ambiente. L'addestramento è durato 83,2 secondi; l'intero notebook ha richiesto 89,688 secondi.

La media migliore su 20 episodi di addestramento del checkpoint selezionato è stata 282,4. In 10 episodi di valutazione separati (seed da 10000 a 10009), la policy greedy ha ottenuto una ricompensa media di 277,6, una deviazione standard di 60,3 e un intervallo da 188 a 420. La baseline casuale su 50 episodi (seed da 10000 a 10049) ha ottenuto una media di 20,2, una deviazione standard di 8,0 e un intervallo da 9 a 50. Il notebook include gli output reali e il grafico dell'addestramento. Questa esecuzione ha migliorato i risultati rispetto alle azioni casuali, ma non **ha** risolto CartPole entro il limite di 500 passi.

**NON ESEGUITO:** Esecuzione su GPU, rendering interattivo, altri sistemi operativi ed esperimenti facoltativi della sfida. Questi risultati descrivono un solo seed di addestramento: non garantiscono l'affidabilità su più seed né risultati analoghi su un altro computer.

## Altri compiti di RL

Oggi l'apprendimento per rinforzo è un campo di ricerca in rapida crescita. Ecco alcuni esempi interessanti di apprendimento per rinforzo:

* Insegnare a un computer a giocare ai **giochi Atari**. Un agente può usare le immagini dello schermo come osservazioni e una CNN per estrarne le caratteristiche; l'ambiente fornisce la ricompensa. Gli ambienti Atari richiedono il `ale-py` pacchetto separato; consulta la [guida all'installazione di Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Insegnare a un computer a giocare a giochi da tavolo come gli scacchi e il Go. Nel 2017, **AlphaZero** ha imparato da zero gli scacchi, lo shogi e il Go giocando contro se stesso e migliorando a ogni passo.
* Nel settore, l'RL viene usato per creare sistemi di controllo a partire da simulazioni. Microsoft Project Bonsai è stato realizzato a questo scopo, ma non è più disponibile (la cui pagina del prodotto è stata rimossa).

## Conclusione

Abbiamo presentato tre modi per addestrare agenti usando le ricompense: i gradienti di policy, l'apprendimento actor-critic e le Deep Q-Network. I risultati dipendono dall'ambiente, dall'algoritmo e dalle scelte casuali, quindi una sessione di addestramento non sempre ha successo. È normale nell'apprendimento per rinforzo: riprovare con più addestramento o impostazioni diverse fa parte del lavoro.

Per valutare correttamente un agente:

* Annota le versioni delle librerie, gli iperparametri, l'ambiente e i seed casuali che hai usato.
* Verifica la policy addestrata in episodi separati, usando seed che non hai impiegato durante l'addestramento.
* Confrontala con un agente che sceglie azioni casuali.
* Riporta la media e la variabilità dei ritorni su molti episodi e diverse sessioni di addestramento, non soltanto il punteggio migliore.

I seed rendono più facile ripetere un'esecuzione, ma i risultati possono comunque variare su hardware o software diversi.

Questo è solo l'inizio del tuo percorso nell'RL. La sfida e l'esercitazione qui sotto ti permettono di fare pratica; un corso dedicato è il modo migliore per approfondire.

## 🚀 Sfida

Esplora le applicazioni elencate nella sezione «Altri compiti di RL» e prova a implementarne una!

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Ripasso e studio autonomo

Approfondisci l'apprendimento per rinforzo classico nel nostro [Percorso didattico di Machine Learning per principianti](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Guarda [questo fantastico video](https://www.youtube.com/watch?v=qv6UVOQ0F44) che spiega come un computer può imparare a giocare a Super Mario.

## Esercitazione: [Addestra una Mountain Car](lab/README.md)

L'obiettivo di questa esercitazione è addestrare un agente in un ambiente Gymnasium diverso: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->