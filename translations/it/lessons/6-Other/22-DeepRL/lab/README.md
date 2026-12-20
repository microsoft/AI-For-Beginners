# Addestrare Mountain Car a fuggire

Esercitazione di laboratorio dal [Curriculum AI per principianti](https://github.com/microsoft/ai-for-beginners).

## Attività

Il tuo obiettivo è addestrare un agente RL a controllare [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) in Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/it/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## L’ambiente

Mountain Car consiste in un’auto intrappolata in una valle. L’obiettivo è raggiungere la bandiera sulla collina a destra. Le azioni consistono nell’accelerare verso sinistra, accelerare verso destra o non accelerare. Le osservazioni sono la posizione e la velocità. Ogni passo ha una ricompensa di -1; un episodio termina al raggiungimento dell’obiettivo oppure viene troncato allo scadere del tempo limite.

## Notebook iniziale

Inizia il laboratorio aprendo [MountainCar.ipynb](MountainCar.ipynb)

## Cosa fare

Adatta il codice di CartPole della lezione a Mountain Car. Gymnasium fornisce a ogni ambiente la stessa interfaccia, ma il tuo algoritmo deve comunque adattarsi alle osservazioni, alle azioni, alle ricompense e alle condizioni di terminazione di ciascun ambiente. Mountain Car ha due osservazioni (posizione e velocità) e tre azioni, e le sue ricompense differiscono da quelle di CartPole.

Al termine, prova la tua policy addestrata in molti episodi distinti e confrontala con la baseline casuale del notebook. Annota i seed e le impostazioni, così che altri possano ripetere la tua esecuzione.

## Conclusione

Gymnasium fornisce a ogni ambiente la stessa interfaccia, quindi provare un algoritmo RL in un nuovo ambiente è spesso semplice. Devi comunque verificare che l’algoritmo sia adatto alle osservazioni, alle azioni e alle ricompense dell’ambiente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->