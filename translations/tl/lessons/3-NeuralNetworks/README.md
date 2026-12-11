# Panimula sa mga Neural Network

![Buod ng nilalaman tungkol sa mga panimulang Neural Network sa isang doodle](../../../../translated_images/tl/ai-neuralnetworks.1c687ae40bc86e83.webp)

Gaya ng tinalakay natin sa panimula, isa sa mga paraan upang makamit ang katalinuhan ay sanayin ang isang **modelo ng computer** o isang **artipisyal na utak**. Mula noong kalagitnaan ng ika-20 siglo, sinubukan ng mga mananaliksik ang iba’t ibang matematikal na modelo, hanggang sa napatunayang lubos na matagumpay ang pamamaraang ito nitong mga nakaraang taon. Tinatawag na **mga neural network**.

> Minsan, tinatawag ang mga neural network na *Mga Artipisyal na Neural Network*, o ANN, upang ipahiwatig na mga modelo ang tinutukoy natin, hindi mga tunay na network ng mga neuron.

## Pagkatuto ng Makina

Bahagi ang mga neural network ng mas malawak na larangang tinatawag na **Pagkatuto ng Makina**, na naglalayong gumamit ng datos upang sanayin ang mga modelo ng computer na kayang lumutas ng mga problema. Malaking bahagi ng Artipisyal na Katalinuhan ang Pagkatuto ng Makina, gayunman, hindi natin tatalakayin sa kurikulum na ito ang klasikal na ML.

> Bisitahin ang hiwalay naming **[Pagkatuto ng Makina para sa mga Nagsisimula](http://github.com/microsoft/ml-for-beginners)** na kurikulum upang matuto pa tungkol sa klasikal na Pagkatuto ng Makina.

Sa Pagkatuto ng Makina, ipinapalagay natin na mayroon tayong ilang dataset ng mga halimbawa **X**, at mga katumbas na halaga ng output **Y**. Kadalasang mga N-dimensional na vector ang mga halimbawa na binubuo ng **mga feature**, at tinatawag na **mga label**.

Isasaalang-alang natin ang dalawang pinakakaraniwang problema sa pagkatuto ng makina:

* **Pag-uuri**, kung saan kailangan nating uriin ang isang input object sa dalawa o higit pang klase.
* **Regresyon**, kung saan kailangan nating hulaan ang isang numerong halaga para sa bawat input sample.

> Kapag kinakatawan bilang mga tensor ang mga input at output, isang matrix na may sukat na M&times;N ang input dataset, kung saan ang M ang bilang ng mga sample at ang N ang bilang ng mga feature. Ang mga output label na Y ay vector na may sukat na M.

Sa kurikulum na ito, magtutuon lamang tayo sa mga modelo ng neural network.

## Isang Modelo ng Neuron

Batay sa biyolohiya, alam natin na binubuo ang utak natin ng mga selulang neural (mga neuron), na bawat isa ay may maraming “input” (mga dendrite) at iisang “output” (axon). Kayang magdalá ng mga de-koryenteng signal ang mga dendrite at axon, at maaaring mag-iba ang antas ng kondaktibidad ng mga koneksyon sa pagitan ng mga ito—na kilala bilang mga synapse—at kinokontrol ito ng mga neurotransmitter.

![Modelo ng Neuron](../../../../translated_images/tl/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modelo ng Neuron](../../../../translated_images/tl/artneuron.1a5daa88d20ebe6f.webp)
----|----
Tunay na Neuron *([Larawan](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) mula sa Wikipedia)* | Artipisyal na Neuron *(Larawan ng May-akda)*

Kaya, naglalaman ang pinakasimpleng matematikal na modelo ng neuron ng ilang input na X<sub>1</sub>, ..., X<sub>N</sub> at isang output na Y, pati na rin ng sunod-sunod na weight na W<sub>1</sub>, ..., W<sub>N</sub>. Kinukuwenta ang output gaya ng sumusunod:

<img src="../../../../translated_images/tl/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

kung saan ang f ay isang di-linear na **activation function**.

> Inilarawan ang mga unang modelo ng neuron sa klasikong papel na [Isang lohikal na kalkulasyon ng mga ideyang likas sa aktibidad ng nerbiyos](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) ni Warren McCullock at Walter Pitts noong 1943. Iminungkahi ni Donald Hebb sa kaniyang aklat na “[Ang Organisasyon ng Pag-uugali: Isang Teoryang Neuropsikolohikal](https://books.google.com/books?id=VNetYrB8EBoC)” kung paano maaaring sanayin ang mga network na iyon.

## Sa Seksyong Ito

Sa seksyong ito, matututuhan natin ang tungkol sa:
* [Perceptron](03-Perceptron/README.md), isa sa mga pinakamaagang modelo ng neural network para sa pag-uuri sa dalawang klase
* [Mga multi-layer na network](04-OwnFramework/README.md) kasama ang isang katugmang notebook [kung paano bumuo ng sarili nating framework](04-OwnFramework/OwnFramework.ipynb)
* [Mga Framework ng Neural Network](05-Frameworks/README.md), kasama ang mga notebook na ito: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) at [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Sobrang pag-angkop](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->