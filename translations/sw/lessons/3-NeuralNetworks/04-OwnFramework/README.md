# Utangulizi wa Mitandao ya Neva. Perceptron ya Tabaka Nyingi

Katika sehemu iliyotangulia, ulijifunza kuhusu modeli rahisi zaidi ya mtandao wa neva — perceptron ya tabaka moja, modeli ya uainishaji wa makundi mawili iliyo ya mstari.

Katika sehemu hii tutapanua modeli hii kuwa mfumo unaoweza kubadilika zaidi, utakaotuwezesha:

* kutekeleza **uainishaji wa makundi mengi** pamoja na uainishaji wa makundi mawili
* kutatua **matatizo ya urejeshi** pamoja na uainishaji
* kutenganisha makundi yasiyotenganishika kwa mstari

Pia tutaunda mfumo wetu wa moduli katika Python utakaotuwezesha kujenga usanifu mbalimbali wa mitandao ya neva.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Urasimishaji wa Kujifunza kwa Mashine

Tuanze kwa kurasimisha tatizo la Kujifunza kwa Mashine. Tuseme tuna seti ya data ya mafunzo **X** yenye lebo **Y**, na tunahitaji kujenga modeli *f* itakayotoa ubashiri sahihi zaidi. Ubora wa ubashiri hupimwa kwa kutumia **Kazi ya hasara** &lagran;. Kazi zifuatazo za hasara hutumika mara nyingi:

* Kwa tatizo la urejeshi, tunapohitaji kutabiri nambari, tunaweza kutumia **kosa kamili** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, au **kosa la mraba** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Kwa uainishaji, tunatumia **hasara ya 0-1** (ambayo kimsingi ni sawa na **usahihi** wa modeli), au **hasara ya lojistiki**.

Kwa perceptron ya tabaka moja, kazi *f* ilifafanuliwa kama kazi ya mstari *f(x)=wx+b* (hapa *w* ni matriksi ya uzani, *x* ni vekta ya vipengele vya ingizo, na *b* ni vekta ya upendeleo). Kwa usanifu mbalimbali wa mitandao ya neva, kazi hii inaweza kuwa na umbo changamano zaidi.

> Katika uainishaji, mara nyingi tunataka kupata uwezekano wa makundi husika kama matokeo ya mtandao. Ili kubadilisha nambari zozote kuwa uwezekano (kwa mfano, ili kurekebisha matokeo), mara nyingi tunatumia kazi ya **softmax** inayoitwa &sigma;, na kazi *f* inakuwa *f(x)=&sigma;(wx+b)*

Katika ufafanuzi wa *f* hapo juu, *w* na *b* huitwa **vigezo** &theta;=⟨*w,b*⟩. Kwa kupewa seti ya data ⟨**X**,**Y**⟩, tunaweza kukokotoa kosa la jumla katika seti nzima ya data kama kazi ya vigezo &theta;.

> ✅ **Lengo la mafunzo ya mtandao wa neva ni kupunguza kosa kwa kubadilisha vigezo &theta;**

## Uboreshaji kwa Kushuka kwa Gradient

Kuna mbinu inayojulikana ya uboreshaji wa kazi inayoitwa **kushuka kwa gradient**. Wazo ni kwamba tunaweza kukokotoa kitohozi (kinachoitwa **gradienti**) katika hali ya vipimo vingi, cha kazi ya hasara kuhusiana na vigezo, na kubadilisha vigezo kwa namna ambayo kosa litapungua. Hili linaweza kurasimishwa kama ifuatavyo:

* Anzisha vigezo kwa thamani nasibu w<sup>(0)</sup>, b<sup>(0)</sup>
* Rudia hatua ifuatayo mara nyingi:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Wakati wa mafunzo, hatua za uboreshaji zinapaswa kukokotolewa kwa kuzingatia seti nzima ya data (kumbuka kuwa hasara hukokotolewa kwa kujumlisha thamani za sampuli zote za mafunzo). Hata hivyo, katika hali halisi tunatumia sehemu ndogo za seti ya data zinazoitwa **vikundi vidogo vya data**, na kukokotoa gradienti kwa kutumia sehemu ndogo ya data. Kwa kuwa sehemu hiyo huchaguliwa bila mpangilio kila mara, mbinu hii huitwa **kushuka kwa gradienti ya stokastiki** (SGD).

## Perceptron za Tabaka Nyingi na Uenezaji wa Nyuma

Mtandao wa tabaka moja, kama tulivyoona hapo juu, unaweza kuainisha makundi yanayotenganishika kwa mstari. Ili kujenga modeli yenye uwezo zaidi, tunaweza kuunganisha tabaka kadhaa za mtandao. Kihisabati, hii inamaanisha kuwa kazi *f* ingekuwa na umbo changamano zaidi, na ingekokotolewa kwa hatua kadhaa:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Hapa, &alpha; ni **kazi ya kuwezesha isiyo ya mstari**, &sigma; ni kazi ya softmax, na vigezo ni &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoriti ya kushuka kwa gradienti ingebaki vilevile, lakini ingekuwa vigumu zaidi kukokotoa gradienti. Kwa kutumia kanuni ya utohozi wa mnyororo, tunaweza kukokotoa vitohozi kama ifuatavyo:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kanuni ya utohozi wa mnyororo hutumika kukokotoa vitohozi vya kazi ya hasara kuhusiana na vigezo.

Kumbuka kwamba sehemu iliyo kushoto kabisa katika milinganyo hii yote ni ileile, kwa hivyo tunaweza kukokotoa vitohozi kwa ufanisi tukianzia kwenye kazi ya hasara na kufuata grafu ya ukokotoaji "kurudi nyuma". Hivyo, mbinu ya kufundisha perceptron ya tabaka nyingi huitwa **uenezaji wa nyuma**, au 'backprop'.

<img alt="compute graph" src="../../../../../translated_images/sw/ComputeGraphGrad.4626252c0de03507.webp"/>

> Picha na [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Tutajadili uenezaji wa nyuma kwa undani zaidi katika mfano wetu wa daftari la mazoezi.  

## Hitimisho

Katika somo hili, tumejenga maktaba yetu ya mtandao wa neva, na tumeitumia kwa kazi rahisi ya uainishaji wa vipimo viwili.

## 🚀 Changamoto

Katika daftari la mazoezi linaloambatana na somo hili, utatekeleza mfumo wako mwenyewe wa kujenga na kufundisha perceptron za tabaka nyingi. Utaweza kuona kwa undani jinsi mitandao ya kisasa ya neva inavyofanya kazi.

Nenda kwenye [OwnFramework](OwnFramework.ipynb) daftari la mazoezi na ulifanyie kazi.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Mapitio na Kujisomea

Uenezaji wa nyuma ni algoriti inayotumika sana katika AI na ML, na inafaa kujifunza [kwa undani zaidi](https://wikipedia.org/wiki/Backpropagation)

## [Kazi ya ziada](lab/README.md)

Katika zoezi hili la maabara, unatakiwa kutumia mfumo uliouunda katika somo hili kutatua tatizo la uainishaji wa tarakimu zilizoandikwa kwa mkono la MNIST.

* [Maelekezo](lab/README.md)
* [Daftari la mazoezi](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->