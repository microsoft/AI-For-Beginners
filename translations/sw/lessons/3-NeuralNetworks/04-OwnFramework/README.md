# Utangulizi wa Mitandao ya Neva. Perceptron ya Tabaka Nyingi

Katika sehemu iliyotangulia, ulijifunza kuhusu modeli rahisi zaidi ya mtandao wa neva - perceptron ya tabaka moja, modeli ya uainishaji wa madarasa mawili ya mstari.

Katika sehemu hii tutapanua modeli hii na kuifanya mfumo unaoweza kubadilika zaidi, unaotuwezesha:

* kufanya **uainishaji wa madarasa mengi** pamoja na uainishaji wa madarasa mawili
* kutatua **matatizo ya urejeleaji** pamoja na uainishaji
* kutenganisha madarasa yasiyotenganishika kwa mstari

Pia tutaunda mfumo wetu wenyewe wa moduli katika Python, utakaotuwezesha kujenga usanifu tofauti wa mitandao ya neva.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Urasimishaji wa Kujifunza kwa Mashine

Hebu tuanze kwa kurasimisha tatizo la Kujifunza kwa Mashine. Tuseme tuna mkusanyiko wa data wa mafunzo **X** wenye lebo **Y**, na tunahitaji kujenga modeli *f* itakayotoa utabiri sahihi zaidi. Ubora wa utabiri hupimwa kwa kutumia **Kazi ya Hasara** &lagran;. Kazi zifuatazo za hasara hutumiwa mara nyingi:

* Kwa tatizo la urejeleaji, ambapo tunahitaji kutabiri nambari, tunaweza kutumia **kosa kamili** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, au **kosa la mraba** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Kwa uainishaji, tunaweza kupima **hasara ya 0-1**, sehemu ya utabiri usio sahihi. Kwa uainishaji wa kawaida wenye lebo moja, ni sawa na 1 ukiondoa usahihi. Ili kufanya mafunzo kwa kutumia mteremko wa gradient, badala yake hutumiwa kwa kawaida hasara inayoweza kutofautishwa, kama vile **hasara ya lojistiki** .

Kwa perceptron ya tabaka moja, kazi *f* ilifafanuliwa kama kazi ya mstari *f(x)=wx+b* (hapa *w* ni matriki ya uzani, *x* ni vekta ya vipengele vya ingizo, na *b* ni vekta ya upendeleo). Kwa usanifu tofauti wa mitandao ya neva, kazi hii inaweza kuwa na umbo changamano zaidi.

> Katika uainishaji, mara nyingi tunataka kupata uwezekano wa madarasa husika kama matokeo ya mtandao. Ili kubadilisha nambari za kiholela kuwa uwezekano (kwa mfano, ili kurekebisha matokeo), mara nyingi tunatumia **softmax** kazi &sigma;, na kazi *f* inakuwa *f(x)=&sigma;(wx+b)*

Katika ufafanuzi wa *f* hapo juu, *w* na *b* huitwa **vigezo** &theta;=⟨*w,b*⟩. Kwa kuzingatia mkusanyiko wa data ⟨**X**,**Y**⟩, tunaweza kukokotoa kosa la jumla katika mkusanyiko mzima wa data kama kazi ya vigezo &theta;.

> ✅ **Lengo la kufunza mtandao wa neva ni kupunguza kosa kwa kubadilisha vigezo &theta;**

## Uboreshaji kwa Mteremko wa Gradient

Kuna mbinu inayojulikana ya uboreshaji wa kazi inayoitwa **mteremko wa gradient**. Wazo ni kwamba tunaweza kukokotoa kitohozi (kinachoitwa katika hali ya vipimo vingi **gradient**) ya kazi ya hasara kuhusiana na vigezo, na kubadilisha vigezo ili kosa lipungue. Hili linaweza kurasimishwa kama ifuatavyo:

* Anzisha vigezo kwa thamani fulani za nasibu w<sup>(0)</sup>, b<sup>(0)</sup>
* Rudia hatua ifuatayo mara nyingi:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Wakati wa mafunzo, hatua za uboreshaji zinapaswa kukokotolewa kwa kuzingatia mkusanyiko mzima wa data (kumbuka kwamba hasara hukokotolewa kama jumla katika sampuli zote za mafunzo). Hata hivyo, katika hali halisi tunachukua sehemu ndogo za mkusanyiko wa data zinazoitwa **vijikundi vidogo**, na kukokotoa gradienti kwa kutumia sehemu ndogo ya data. Kwa kuwa sehemu hiyo huchukuliwa bila mpangilio kila mara, mbinu hii huitwa **mteremko wa gradient wa stakastiki** (SGD).

## Perceptron za Tabaka Nyingi na Uenezaji wa Kinyume

Mtandao wa tabaka moja, kama tulivyoona hapo juu, unaweza kuainisha madarasa yanayotenganishika kwa mstari. Ili kujenga modeli tajiri zaidi, tunaweza kuunganisha tabaka kadhaa za mtandao. Kihisabati, hii ingemaanisha kwamba kazi *f* ingekuwa na umbo changamano zaidi, na ingekokotolewa kwa hatua kadhaa:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Hapa, &alpha; ni **kazi ya kuwezesha isiyo ya mstari**, &sigma; ni kazi ya softmax, na vigezo &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoriti ya mteremko wa gradient ingebaki ileile, lakini ingekuwa vigumu zaidi kukokotoa gradienti. Kwa kutumia kanuni ya uenezaji wa kitohozi kwa mnyororo, tunaweza kukokotoa vitohozi kama ifuatavyo:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kanuni ya uenezaji wa kitohozi kwa mnyororo hutumiwa kukokotoa vitohozi vya kazi ya hasara kuhusiana na vigezo.

Kumbuka kwamba sehemu iliyo kushoto kabisa ya misemo hii yote ni ileile, kwa hiyo tunaweza kukokotoa vitohozi kwa ufanisi kuanzia kwenye kazi ya hasara na kwenda "kinyume" kupitia grafu ya ukokotozi. Ukokotozi huu wa gradient huitwa **uenezaji wa kinyume**, au 'backprop'; kisha kiboreshaji kama vile mteremko wa gradient hutumia gradienti kusasisha vigezo.

<img alt="compute graph" src="../../../../../translated_images/sw/ComputeGraphGrad.4626252c0de03507.webp"/>

> Picha na [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Tutachunguza backprop kwa undani zaidi katika mfano wa daftari letu.  

## Hitimisho

Katika somo hili, tumeunda maktaba yetu wenyewe ya mtandao wa neva, na tumeitumia kwa kazi rahisi ya uainishaji wa pande mbili.

## 🚀 Changamoto

Katika daftari linaloandamana na somo hili, utatekeleza mfumo wako mwenyewe wa kujenga na kufunza perceptron za tabaka nyingi. Utaweza kuona kwa undani jinsi mitandao ya kisasa ya neva inavyofanya kazi.

Nenda kwenye daftari la [OwnFramework](OwnFramework.ipynb) na ulifanyie kazi.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Mapitio na Kujisomea

Uenezaji wa kinyume ni algoriti inayotumiwa sana katika AI na ML, na inafaa kujifunza [kwa undani zaidi](https://wikipedia.org/wiki/Backpropagation)

## [Kazi ya Nyumbani](lab/README.md)

Katika maabara hii, unatakiwa kutumia mfumo uliouunda katika somo hili kutatua uainishaji wa tarakimu zilizoandikwa kwa mkono wa MNIST.

* [Maelekezo](lab/README.md)
* [Daftari](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->