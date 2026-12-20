# Pagsasanay sa Mountain Car para Makatakas

Takdang-aralin sa laboratoryo mula sa [Kurikulum ng AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Gawain

Layunin mong sanayin ang isang RL agent na kontrolin ang [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) sa Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/tl/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Ang Kapaligiran

Binubuo ang Mountain Car ng kotse na nakulong sa loob ng lambak. Layunin nitong marating ang bandila sa burol sa kanan. Ang mga aksiyon ay bumilis pakaliwa, bumilis pakanan, o huwag bumilis. Ang mga obserbasyon ay posisyon at bilis. May gantimpalang -1 sa bawat hakbang; nagtatapos ang isang episode kapag narating ang layunin, o napuputol ito kapag naabot ang takdang limitasyon ng oras.

## Panimulang Notebook

Simulan ang laboratoryo sa pagbukas ng [MountainCar.ipynb](MountainCar.ipynb)

## Mga Dapat Gawin

Iangkop ang code ng CartPole mula sa aralin para sa Mountain Car. Pare-pareho ang interface ng bawat environment sa Gymnasium, pero kailangan pa ring umangkop ang algorithm mo sa mga obserbasyon, aksiyon, gantimpala, at kondisyon ng pagtatapos ng bawat environment. May dalawang obserbasyon ang Mountain Car (posisyon at bilis) at tatlong aksiyon, at naiiba ang mga gantimpala nito sa mga gantimpala ng CartPole.

Kapag natapos ka na, subukan ang sinanay mong policy sa maraming magkakahiwalay na episode at ihambing ito sa random na baseline mula sa notebook. Itala ang mga seed at setting mo para maulit ng iba ang pagtakbo mo.

## Pangunahing Aral

Pare-pareho ang interface ng bawat environment sa Gymnasium, kaya madalas ay madaling subukan ang isang RL algorithm sa bagong environment. Kailangan mo pa ring tiyaking angkop ang algorithm sa mga obserbasyon, aksiyon, at gantimpala ng environment.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->