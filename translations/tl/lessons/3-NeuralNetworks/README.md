# Panimula sa mga Neural Network

![Buod ng nilalaman tungkol sa mga Panimulang Neural Network sa isang doodle](../../../../translated_images/tl/ai-neuralnetworks.1c687ae40bc86e83.webp)

Gaya ng tinalakay natin sa panimula, isa sa mga paraan para makamit ang katalinuhan ay sanayin ang isang **modelo ng computer** o isang **artipisyal na utak**. Mula noong kalagitnaan ng ika-20 siglo, sumubok ang mga mananaliksik ng iba’t ibang modelong matematikal, hanggang sa mapatunayang lubhang matagumpay ang direksiyong ito nitong mga nakaraang taon. Ang ganitong mga modelong matematikal ng utak ay tinatawag na **mga neural network**.

> Kung minsan, tinatawag ang mga neural network na *Artificial Neural Networks*, o ANNs, upang ipahiwatig na mga modelo ang tinutukoy natin, hindi mga tunay na network ng mga neuron.

## Pagkatuto ng Makina

Bahagi ang mga Neural Network ng mas malawak na larangang tinatawag na **Pagkatuto ng Makina**, na naglalayong gumamit ng datos upang magsanay ng mga modelo ng computer na kayang lumutas ng mga problema. Malaking bahagi ng Artipisyal na Katalinuhan ang Pagkatuto ng Makina, gayunman, hindi natin tatalakayin sa kurikulum na ito ang klasikal na ML.

> Bisitahin ang hiwalay naming kurikulum na **[Pagkatuto ng Makina para sa mga Baguhan](http://github.com/microsoft/ml-for-beginners)** upang matuto pa tungkol sa klasikal na Pagkatuto ng Makina.

Sa Pagkatuto ng Makina, ipinapalagay nating mayroon tayong dataset ng mga halimbawang **X**, at mga katumbas na halagang output na **Y**. Madalas na mga vector na may N dimensiyon ang mga halimbawa, na binubuo ng **mga feature**, at tinatawag na **mga label**.

Tatalakayin natin ang dalawang pinakakaraniwang problema sa pagkatuto ng makina:

* **Pag-uuri**, kung saan kailangan nating uriin ang isang input na bagay sa dalawa o higit pang klase.
* **Regresyon**, kung saan kailangan nating hulaan ang numerong halaga para sa bawat isa sa mga input na sample.

> Kapag kinakatawan ang mga input at output bilang mga tensor, ang input dataset ay isang matrix na may sukat na M&times;N, kung saan ang M ang bilang ng mga sample at ang N ang bilang ng mga feature. Ang mga output label na Y ay isang vector na may sukat na M.

Sa kurikulum na ito, mga modelo ng neural network lamang ang pagtutuunan natin.

## Isang Modelo ng Neuron

Batay sa biyolohiya, alam nating binubuo ang utak natin ng mga selulang nerbiyos na (mga neuron), na bawat isa ay may maraming “input” na (mga dendrite) at iisang “output” na (axon). Nakapagdadaloy ng mga elektrikal na signal ang mga dendrite at axon, at maaaring mag-iba-iba ang antas ng kondaktibidad ng mga koneksiyon sa pagitan ng mga ito—na kilala bilang mga sinaps—at kinokontrol ito ng mga neurotransmitter.

![Modelo ng Neuron](../../../../translated_images/tl/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modelo ng Neuron](../../../../translated_images/tl/artneuron.1a5daa88d20ebe6f.webp)
----|----
Tunay na Neuron *([Larawan](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) mula sa Wikipedia)* | Artipisyal na Neuron *(Larawan ng May-akda)*

Samakatuwid, naglalaman ang pinakasimpleng modelong matematikal ng neuron ng ilang input na X<sub>1</sub>, ..., X<sub>N</sub> at output na Y, pati ng sunod-sunod na weight na W<sub>1</sub>, ..., W<sub>N</sub>. Kinakalkula ang output sa ganitong paraan:

<img src="../../../../translated_images/tl/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

kung saan ang f ay isang di-linear na **activation function**.

> Inilarawan ang mga unang modelo ng neuron sa klasikong papel na [A logical calculus of the ideas immanent in nervous activity](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) na isinulat nina Warren McCullock at Walter Pitts noong 1943. Iminungkahi ni Donald Hebb sa kaniyang aklat na “[The Organization of Behavior: A Neuropsychological Theory](https://books.google.com/books?id=VNetYrB8EBoC)” kung paano maaaring sanayin ang mga network na iyon.

## Sa Seksiyong Ito

Sa seksiyong ito, matututuhan natin ang tungkol sa:
* [Perceptron](03-Perceptron/README.md), isa sa mga pinakaunang modelo ng neural network para sa pag-uuri sa dalawang klase
* [Mga multilayer na network](04-OwnFramework/README.md) na may kalakip na notebook [kung paano gumawa ng sarili nating framework](04-OwnFramework/OwnFramework.ipynb)
* [Mga Framework ng Neural Network](05-Frameworks/README.md), kasama ang mga notebook na ito: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) at [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Sobrang pag-aangkop](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->