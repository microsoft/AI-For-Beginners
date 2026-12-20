# Utangulizi wa Mitandao ya Neva: Perceptron

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Mojawapo ya majaribio ya kwanza ya kutekeleza kitu kinachofanana na mtandao wa kisasa wa neva yalifanywa na Frank Rosenblatt wa Cornell Aeronautical Laboratory mwaka wa 1957. Utekelezaji huo wa maunzi uliitwa "Mark-1", na uliundwa kutambua maumbo ya msingi ya kijiometri, kama vile pembetatu, miraba na duara.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/sw/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/sw/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Picha [kutoka Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Picha ya ingizo iliwakilishwa na safu ya seli za kupokea mwanga yenye ukubwa wa 20x20, kwa hiyo mtandao wa neva ulikuwa na ingizo 400 na towe moja la mfumo wa jozi. Mtandao rahisi ulikuwa na neuroni moja, inayoitwa pia **kitengo cha mantiki cha kizingiti**. Uzani wa mtandao wa neva ulifanya kazi kama vidhibiti vya upinzani vilivyohitaji kurekebishwa kwa mikono wakati wa awamu ya mafunzo.

> ✅ Kidhibiti cha upinzani ni kifaa kinachomwezesha mtumiaji kurekebisha upinzani wa saketi.

> Gazeti la The New York Times liliandika kuhusu perceptron wakati huo: *kiinitete cha kompyuta ya kielektroniki ambacho [the Navy] kinatarajiwa kuwa na uwezo wa kutembea, kuzungumza, kuona, kuandika, kujizalisha na kutambua uwepo wake.*

## Muundo wa Perceptron

Tuseme tuna vipengele N katika muundo wetu; katika hali hiyo, vekta ya ingizo itakuwa vekta yenye ukubwa wa N. Perceptron ni muundo wa **uainishaji wa binari** yaani, inaweza kutofautisha kati ya makundi mawili ya data ya ingizo. Tutadhania kwamba kwa kila vekta ya ingizo x, towe la perceptron yetu litakuwa +1 au -1, kutegemea kundi. Towe litakokotolewa kwa kutumia fomula:

y(x) = f(w<sup>T</sup>x)

ambapo f ni kitendakazi cha kuwezesha cha hatua

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/sw/activation-func.b4924007c7ce7764.webp"/>

## Kufunza Perceptron

Ili kufunza perceptron tunahitaji kupata vekta ya uzani w inayoweka thamani nyingi katika makundi sahihi, yaani, inayotoa **kosa**. ndogo zaidi. Kosa hili E hufafanuliwa kwa kigezo cha **perceptron** kama ifuatavyo:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

ambapo:

* jumla huchukuliwa kwa pointi zile za data ya mafunzo i ambazo huwekwa katika kundi lisilo sahihi
* x<sub>i</sub> ni data ya ingizo, na t<sub>i</sub> ni -1 au +1 kwa mifano hasi na chanya, mtawalia.

Kigezo hiki huchukuliwa kuwa kitendakazi cha uzani w, na tunahitaji kukipunguza. Mara nyingi, mbinu inayoitwa **mteremko wa gradient** hutumika; tunaanza na uzani wa awali w<sup>(0)</sup>, kisha katika kila hatua tunasasisha uzani kulingana na fomula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Hapa &eta; ni kile kinachoitwa **kiwango cha ujifunzaji**, na &nabla;E(w) huashiria **gradient** ya E. Baada ya kukokotoa gradient, tunapata

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoriti katika Python inaonekana hivi:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Hitimisho

Katika somo hili, umejifunza kuhusu perceptron, ambao ni muundo wa uainishaji wa binari, na jinsi ya kuufunza kwa kutumia vekta ya uzani.

## 🚀 Changamoto

Ikiwa ungependa kujaribu kujenga perceptron yako mwenyewe, jaribu [marejeleo ya kijenzi cha Perceptron ya Wastani ya Madarasa Mawili](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) katika [muundaji wa Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Mapitio na Kujisomea

Ili kuona jinsi tunavyoweza kutumia perceptron kutatua tatizo rahisi pamoja na matatizo ya maisha halisi, na kuendelea kujifunza, nenda kwenye [daftari la Perceptron](Perceptron.ipynb) .

Hii hapa [makala ya kuvutia kuhusu perceptron](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) pia.

## [Kazi ya kufanya](lab/README.md)

Katika somo hili, tumetekeleza perceptron kwa kazi ya uainishaji wa binari, na tumeitumia kutofautisha tarakimu mbili zilizoandikwa kwa mkono. Katika zoezi hili la maabara, unatakiwa kutatua tatizo la uainishaji wa tarakimu kikamilifu, yaani, kubaini ni tarakimu ipi inayowezekana zaidi kuwakilishwa na picha fulani.

* [Maelekezo](lab/README.md)
* [Daftari](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->