# Mwongozo wa Kujifunza

Mwongozo huu unakusaidia kupanga jinsi utakavyofuata kozi ya AI for Beginners. Unaonyesha pa kuanzia, cha kufanya katika kila somo, muda wa kupanga, na jinsi ya kujua kuwa uko tayari kwa hatua inayofuata. Hauchukui nafasi ya masomo. Ukurasa na daftari la kila somo hubaki kuwa chanzo cha uhakika.

Ukaguzi wa viungo: viungo katika mwongozo huu vilikaguliwa tarehe 11 Desemba 2026.

Kurasa zinazohusiana: [README ya kozi](./README.md), [mwongozo wa utatuzi wa matatizo](./troubleshoot.md), na [mwongozo wa usanidi](./lessons/0-course-setup/setup.md).

## Yaliyomo

- [Chagua njia yako](#choose-your-path)
- [Kabla ya kuanza](#before-you-begin)
- [Njia ya kujifunza](#learning-path)
- [Vidokezo vya kujifunza](#study-tips)
- [Endelea kujifunza](#keep-learning)
- [Matatizo ya kawaida](#common-problems)

## Chagua njia yako

Chagua mstari unaokufaa zaidi. Unaweza kubadilisha njia wakati wowote.

| Ikiwa wewe ni... | Anzia hapa | Kisha |
| -- | -- | -- |
| Mgeni katika AI | [Somo la 1](./lessons/1-Intro/README.md), kisha fuata [Njia ya kujifunza](#learning-path) kwa mpangilio | Fanya somo moja kwa wakati. Jibu maswali ya majaribio na utumie daftari moja kwa kila somo. |
| Una muda mchache | Njia ya [haraka](#fast-track) hapa chini | Rudi baadaye kwenye masomo uliyoyaruka. |
| Tayari una uelewa mzuri wa ujifunzaji wa mashine | [Tayari unajua ML?](#already-know-ml) hapa chini | Pitia kwa haraka masomo unayoyajua. Simama na ufanye daftari ambazo ni mpya kwako. |
| Huna GPU au akaunti ya wingu | [Hakuna GPU, hakuna akaunti ya wingu](#no-gpu-no-cloud-account) hapa chini | Anza kwenye kompyuta yako. Huhitaji akaunti ili kuanza. |
| Kuchagua kati ya TensorFlow na PyTorch | [TensorFlow au PyTorch?](#tensorflow-or-pytorch) hapa chini | Chagua moja na uitumie kuendelea. |
| Una hamu ya kujua kuhusu modeli za lugha zinazopangishwa | [Modeli za ndani au zinazopangishwa](#local-or-hosted-ai-models) hapa chini | Maliza masomo ya msingi kwanza. Modeli zinazopangishwa si za lazima. |

### Mgeni katika AI

1. Soma sehemu ya mwongozo huu inayoitwa [Kabla ya kuanza](#before-you-begin) .
2. Mazoezi ya hiari ya kujipasha moto: [mifano inayofaa kwa wanaoanza](./examples/README.md) ni programu fupi zinazojitegemea. Angalia ukurasa huo ili kuona toleo la Python linalohitajika. Daftari za kozi zinahitaji Python 3.11 au 3.12.
3. Fuata [Njia ya kujifunza](#learning-path) kuanzia Somo la 1. Kozi imepangwa kuchukua wiki 12, ikiwa na takribani masomo mawili kwa wiki, lakini unaweza kwenda polepole zaidi.

### Njia ya haraka

Mfuatano huu hudumisha mada moja katika kozi nzima: misingi ya mitandao ya neva, kuona kwa kompyuta, maandishi, modeli za lugha na maadili. Unaruka somo la alama, somo la kutengeneza mfumo wako mwenyewe na masomo ya baadaye ya kuona kwa kompyuta.

| Mpangilio | Somo | Kwa nini limo kwenye njia ya haraka |
| -- | -- | -- |
| 1 | [Somo la 1: Utangulizi na Historia ya AI](./lessons/1-Intro/README.md) | Hutoa msamiati wa kuelewa kila kitu kingine. |
| 2 | [Somo la 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Modeli yako ya kwanza inayoweza kufunzwa. |
| 3 | [Somo la 5: Utangulizi wa Mifumo na Kufitisha Kupita Kiasi](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Hutambulisha mfumo unaouchagua na kufitisha kupita kiasi. |
| 4 | [Somo la 7: Mitandao ya Neva ya Convolution](./lessons/4-ComputerVision/07-ConvNets/README.md) | Wazo kuu lililo nyuma ya modeli za kisasa za picha. |
| 5 | [Somo la 8: Mitandao Iliyofunzwa Awali na Uhamishaji wa Ujifunzaji](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Miradi mingi huanza kwa kutumia tena modeli zilizopo. |
| 6 | [Somo la 13: Uwakilishaji wa Maandishi](./lessons/5-NLP/13-TextRep/README.md) | Jinsi maandishi yanavyogeuzwa kuwa nambari. |
| 7 | [Somo la 14: Embeddings](./lessons/5-NLP/14-Embeddings/README.md) | Maneno kama vekta. |
| 8 | [Somo la 16: Mitandao ya Neva Inayojirudia](./lessons/5-NLP/16-RNN/README.md) | Modeli za mfuatano. |
| 9 | [Somo la 18: Transformers](./lessons/5-NLP/18-Transformers/README.md) | Muundo ulio nyuma ya modeli za sasa za lugha. |
| 10 | [Somo la 20: Modeli Kubwa za Lugha Zilizofunzwa Awali](./lessons/5-NLP/20-LangModels/README.md) | Kutumia modeli ya lugha iliyofunzwa awali. |
| 11 | [Somo la 24: Maadili ya AI na AI Inayowajibika](./lessons/7-Ethics/README.md) | Usiruke hili. |

Makadirio ya muda wa mfuatano mzima: takribani saa 12 hadi 21, bila maabara. Makadirio yamefafanuliwa katika [Kabla ya kuanza](#before-you-begin).

### Tayari unajua ML?

Unaweza kujiunga na kozi katikati. Masomo yanajengwa juu ya mawazo katika Sehemu ya III (mitandao ya neva), kwa hiyo pitia kwa haraka Masomo ya 3 hadi 5 kwanza. Somo la 5 linaonyesha daftari za mifumo, ili uweze kuelewa haraka mtindo wa TensorFlow au PyTorch wa kozi.

| Lengo lako | Anzia | Maelezo |
| -- | -- | -- |
| Uoni wa kompyuta | [Somo la 7: Mitandao ya Neva ya Convolution](./lessons/4-ComputerVision/07-ConvNets/README.md) | Somo la 6 linahusu uchakataji wa picha kwa OpenCV. Lifanye ikiwa hujawahi kutumia OpenCV. |
| Uchakataji wa lugha asilia | [Somo la 13: Uwakilishaji wa Maandishi](./lessons/5-NLP/13-TextRep/README.md) | Soma [README ya sehemu ya NLP](./lessons/5-NLP/README.md) kwanza. Inaeleza tahadhari kuhusu maktaba. |
| Modeli za lugha | [Somo la 18: Transformers](./lessons/5-NLP/18-Transformers/README.md), kisha [Somo la 20](./lessons/5-NLP/20-LangModels/README.md) | Somo la 14 na Somo la 16 hutoa maarifa ya msingi yanayofaa. |
| Ujifunzaji wa kuimarisha, algoriti za kijeni au mawakala | [Sehemu ya VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Masomo haya kwa kiasi kikubwa hayategemei masomo mengine. |

### Hakuna GPU, hakuna akaunti ya wingu

Unaweza kufuata kozi nzima kwenye kompyuta yako mwenyewe. Ukurasa wa [Jinsi ya kuendesha msimbo](./lessons/0-course-setup/how-to-run.md) unasema unaweza kuifuata bila akaunti ya Azure, usajili au ufunguo wa API ya modeli.

- Anza na masomo ya mwanzo. Yanatumia mifano midogo.
- Masomo ya baadaye ya uoni wa kompyuta na NLP hufunza modeli kubwa zaidi. Maandishi ya somo yanasema baadhi ya kazi “haziwezi kutatuliwa kwa urahisi kwenye CPU” (Somo la 8), na README ya sehemu ya NLP inapendekeza GPU kwa modeli kubwa. Mafunzo yanapokuwa polepole, tumia chaguo dogo (tazama [Vidokezo vya kujifunza](#study-tips)) au soma matokeo yaliyohifadhiwa ya daftari badala ya kulitekeleza tena.
- Kwenye Windows asilia, TensorFlow 2.11 na matoleo ya baadaye hayatumii GPU za CUDA. Ukurasa wa jinsi ya kuendesha unapendekeza WSL2, Linux au kuendesha kwenye CPU.
- Binder huzuia baadhi ya ufikiaji wa wavuti, kwa hiyo daftari zinazopakua seti za data au modeli zinaweza kushindwa kufanya kazi humo.
- Kuna chaguo za GPU za bure, kama Google Colab, lakini huzihitaji ili kuanza.

### TensorFlow au PyTorch?

Masomo mengi hutoa matoleo yote mawili ya daftari. Somo la 5 linasema unaweza kuchagua mfumo unaopendelea na kupitia daftari zinazolingana nao pekee. Hata hivyo, soma angalau toleo moja lote, kwa sababu daftari pia yanaeleza nadharia.

| Somo | Kilichopo |
| -- | -- |
| 2, 3, 4, 6, 21 | Hakuna mgawanyo wa PyTorch au TensorFlow. Daftari hizi haziingizi mojawapo ya mifumo hiyo. |
| 5 | PyTorch, TensorFlow yenye Keras (kiwango cha chini), na Keras (kiwango cha juu). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Daftari moja la PyTorch na daftari moja la TensorFlow. |
| 8 | Uhamishaji wa ujifunzaji wa PyTorch na TensorFlow. Daftari la “Adversarial Cat” linatumia TensorFlow pekee. |
| 11 | Daftari mbili zinazofundisha mambo tofauti. La TensorFlow linaeleza mbinu rahisi ya kuweka vigae na urejeleaji wa kisanduku cha mipaka katika Keras. La PyTorch huunda IoU, ukandamizaji usio wa kiwango cha juu zaidi na Average Precision, kisha huendesha kitambua kilichofunzwa awali. Soma yote mawili. |
| 19 | TensorFlow pekee. |
| 20 | PyTorch pekee. |
| 23, 24 | Hakuna mfumo. Somo la 23 linatumia NetLogo. Somo la 24 ni la kusoma. |

Angalia ukurasa wa somo kabla ya kusakinisha chochote. Kwa mfano, masomo ya NLP yana faili moja ya requirements kwa daftari za PyTorch na nyingine kwa daftari za TensorFlow, na daftari la utambuzi wa huluki zilizopewa majina la TensorFlow linahitaji seti ya data utakayopakua kwanza kutoka Kaggle.

### Modeli za AI za ndani au zinazopangishwa

Hii inalingana na sehemu ya “Chagua njia yako” katika [README ya kozi](./README.md).

| | Njia ya ndani (anzia hapa) | Njia inayopangishwa (si ya lazima) |
| -- | -- | -- |
| Mahali modeli inapoendeshwa | Kwenye kompyuta yako | Katika mradi wako mwenyewe wa Microsoft Foundry |
| Unachohitaji | Hakuna akaunti ya Azure, usajili au ufunguo wa API | Usajili wa Azure na kuingia kwa kutumia Microsoft Entra ID |
| Gharama | Vifaa vyako mwenyewe | Matumizi yanaweza kugharimu pesa |
| Nani anayedhibiti modeli | Wewe | Huduma. Huondoa modeli kulingana na ratiba iliyochapishwa. |

Masomo ya msingi hayahitaji njia inayopangishwa. Daftari la mfano la Somo la 20 huendesha modeli ndani ya kompyuta. Masomo ya modeli zinazopangishwa ni ya hiari: [maabara ya modeli ya picha ya MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) inahitaji akaunti ya Azure, hugharimu pesa kwa kila picha na haijajaribiwa dhidi ya huduma inayotumika. Ukijaribu modeli inayopangishwa, angalia [ratiba ya kuondolewa](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kwanza, kisha tazama somo ili kupata modeli ya sasa.

## Kabla ya kuanza

### Unachohitaji kujua

- **Misingi ya Python.** Unapaswa kuweza kusoma hati fupi za msimbo: vigeu, vitanzi, vitendakazi na orodha. Huhitaji kuwa mtaalamu.
- **Hisabati ya kiwango cha shule.** Wastani, uwezekano rahisi na wazo la grafu vinatosha kuanza. Masomo yataeleza mengine kadiri yanavyoendelea, ikiwemo kushuka kwa gradient.
- **Udadisi.** Utabadilisha msimbo na kuona kitakachotokea.

Kozi hii haifundishi hisabati ya kina. README inapendekeza kitabu cha kiada kuhusu hilo.

### Sanidi kompyuta yako

1. Soma [Kuanza na Mtaala Huu](./lessons/0-course-setup/setup.md).
2. Fuata [Jinsi ya kuendesha msimbo](./lessons/0-course-setup/how-to-run.md). Njia ya ndani hutumia miniconda na mazingira yanayoitwa `ai4beg`.
3. Tumia Python 3.11 au 3.12. Mwongozo wa [utatuzi wa matatizo](./troubleshoot.md) unasema matoleo yaliyobainishwa ya Keras, TensorFlow na Gensim hayasakinishwi kwenye matoleo ya zamani au mapya zaidi ya Python.
4. Weka vitegemezi vya masomo visivyooana katika mazingira tofauti, kama ukurasa wa jinsi ya kuendesha unavyoshauri.

Ukipendelea kutosakinisha chochote kwa sasa, unaweza kusoma masomo kwenye GitHub na kutazama matokeo yaliyohifadhiwa katika daftari.

### Maana ya viwango katika mwongozo huu

Masomo hayajipangi katika viwango. Mwongozo huu hutumia lebo tatu kusaidia kupanga:

| Lebo | Maana |
| -- | -- |
| Mwanzo | Kwa kiasi kikubwa ni kusoma na kufanya mabadiliko madogo kwenye msimbo. Huendeshwa haraka kwenye kompyuta mpakato. |
| Wastani | Unafunza modeli au kufanya kazi na seti kubwa zaidi ya data. Tarajia kusubiri. |
| Juu | Maktaba za ziada, vipakuliwa vikubwa au GPU husaidia sana. |

### Kuhusu makadirio ya muda

Nyakati zote katika mwongozo huu ni makadirio ya kupanga, si ahadi. Ni vipindi vinavyokadiriwa kulingana na kiasi cha usomaji na idadi ya daftari katika somo. Yanadhania kuwa:

- Kusoma ukurasa wa somo na kujibu maswali ya majaribio: dakika 20 hadi 40.
- Kufanya kazi na daftari moja: dakika 45 hadi 90.
- Maabara: ongeza saa 1 hadi 3.

Hayajumuishi usanidi, upakuaji wa seti za data na modeli, wala uendeshaji mrefu wa mafunzo. Muda wako hutegemea vifaa vyako.

### Maswali ya majaribio

Kila somo lina jaribio la kabla ya mhadhara na la baada ya mhadhara. Hayana athari kubwa kwenye alama. Jaribio la kwanza hukuandaa kwa mada, na la pili hukusaidia kuikumbuka. Majaribio yote yako katika [programu ya majaribio ya mtandaoni](https://ff-quizzes.netlify.app/), na kila somo lina kiungo cha jaribio lake. Unaweza pia kuendesha programu ya majaribio ndani ya kompyuta yako kutoka kwenye `etc/quiz-app` folda, kama [README ya kozi](./README.md#quizzes) inavyoeleza.

### Gharama zinazoweza kutozwa

- Kozi ya msingi kwenye kompyuta yako mwenyewe haihitaji huduma ya kulipia.
- Njia za modeli zinazopangishwa ni za hiari na zinaweza kutoza kwenye usajili wako wa Azure. Maabara ya picha ya MAI hugharimu pesa kwa kila picha.
- Kompyuta za GPU za wingu (kwa mfano, mashine pepe za Azure) zinaweza pia kukutoza. Angalia bei na uzime mashine unapomaliza.

## Njia ya kujifunza

Njia hii hufuata sehemu za kozi. Katika kila jedwali, “Fanya hivi” huorodhesha shughuli kutoka kwenye folda ya somo. Vipengee vilivyowekwa alama **Hiari** au **Ziada** vinaweza kurukwa.

Kwa kila somo, utaratibu katika [hatua za kujisomea](./lessons/0-course-setup/setup.md) hufaa:

1. Fanya jaribio la kabla ya somo.
2. Soma ukurasa wa somo.
3. Endesha daftari na ujaribu changamoto iliyomo.
4. Fanya jaribio la baada ya somo.
5. Fanya maabara au kazi ya darasani, ikiwa ipo.

### Hatua ya 1: Misingi (Masomo ya 1 na 2)

**Lengo:** Elewa AI ni nini, jinsi ilivyokua, na jinsi AI ya kisimbooliki inavyowakilisha maarifa.

**Maandalizi:** Huhitaji kusanidi chochote ili kusoma Somo la 1. Somo la 2 lina madaftari, kwa hiyo kamilisha [usanidi](#set-up-your-computer) kwanza.

| Mpangilio | Somo | Fanya hivi | Mifumo | Muda unaokadiriwa |
| -- | -- | -- | -- | -- |
| 1 | [Utangulizi na Historia ya AI](./lessons/1-Intro/README.md) | Majaribio, usomaji, changamoto. Kazi ya darasani (si lazima): [Game Jam](./lessons/1-Intro/assignment.md), insha fupi. | Hakuna | Dakika 20 hadi 40, pamoja na takriban saa 1 kwa insha |
| 2 | [Uwakilishi wa Maarifa na Mifumo ya Kitaalamu](./lessons/2-Symbolic/README.md) | Majaribio, usomaji. Madaftari: [Wanyama](./lessons/2-Symbolic/Animals.ipynb) (mfumo wa kitaalamu), [Ontolojia ya Familia](./lessons/2-Symbolic/FamilyOntology.ipynb), [Grafu ya Dhana](./lessons/2-Symbolic/MSConceptGraph.ipynb). Kazi ya darasani (si lazima): [Unda Ontolojia](./lessons/2-Symbolic/assignment.md). | Hakuna | Saa 2 hadi 4 kwa madaftari yote matatu |

**Kipimo cha maendeleo.** Uko tayari kuendelea pale unapoweza:

- Kueleza tofauti kati ya AI dhaifu na AI imara, na kuelezea Jaribio la Turing.
- Kutofautisha mkabala wa juu-chini na mkabala wa chini-juu wa AI.
- Kueleza tofauti kati ya uelekezaji wa mbele na uelekezaji wa nyuma katika mfumo wa kitaalamu.
- Kueleza ontolojia ni nini na kutoa mfano mdogo.

### Hatua ya 2: Mitandao ya neva (Masomo ya 3 hadi 5)

**Lengo:** Jenga mtandao wa neva kwa mkono, kisha uone jinsi mifumo inavyorahisisha kazi. Jifunze kutambua ulinganifu kupita kiasi.

**Maandalizi:** Python na Jupyter vinafanya kazi kwenye kompyuta yako. Chagua TensorFlow au PyTorch sasa.

| Mpangilio | Somo | Fanya hivi | Mifumo | Muda unaokadiriwa |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Majaribio, usomaji, [daftari la Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Maabara: [uainishaji wa madarasa mengi](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Daftari moja | Saa 1 hadi 2, maabara + saa 1 hadi 3 |
| 4 | [Perceptron ya Tabaka Nyingi na Kuunda Mfumo Wetu Wenyewe](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Majaribio, usomaji, [daftari la OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Maabara: [MNIST ukitumia mfumo wako mwenyewe](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Daftari moja | Saa 1 hadi 2, maabara + saa 1 hadi 3 |
| 5 | [Utangulizi wa Mifumo na Ulinganifu Kupita Kiasi](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Majaribio, usomaji. Chagua mojawapo: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow yenye Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), au [Keras (ya kiwango cha juu)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Maabara: [uainishaji kwa kutumia PyTorch au TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | Saa 1.5 hadi 3, maabara + saa 1 hadi 3 |

Muhtasari wa [sehemu](./lessons/3-NeuralNetworks/README.md) unaeleza mfano wa neuroni. Ikiwa unataka kwenda haraka, Somo la 5 linasema unaweza kuruka madaftari ya kiwango cha chini na kwenda moja kwa moja kwenye la kiwango cha juu.

**Kipimo cha maendeleo.** Uko tayari kuendelea pale unapoweza:

- Kuelezea neuroni bandia kama pembejeo, uzani na kitendakazi cha uamilisho.
- Kueleza kwa maneno yako mwenyewe kazi ya kushuka kwa gradient na uenezaji wa kosa kurudi nyuma.
- Kufundisha modeli kwa tarakimu za MNIST na kuripoti usahihi wake.
- Kueleza jinsi ya kutambua ulinganifu kupita kiasi na kutaja njia moja ya kuupunguza.

### Hatua ya 3: Maono ya kompyuta (Masomo ya 6 hadi 12, pamoja na ya ziada)

**Lengo:** Kufanya kazi na picha: kuzichakata, kuziainisha, kuzalisha, kutafuta vitu ndani yake na kuweka lebo kwenye pikseli.

**Maandalizi:** Uwe umefikia kiwango cha Kipimo cha maendeleo cha Hatua ya 2. Madaftari kadhaa hapa hupakua seti za data au modeli zilizofunzwa awali.

| Mpangilio | Somo | Fanya hivi | Mifumo | Muda unaokadiriwa |
| -- | -- | -- | -- | -- |
| 6 | [Utangulizi wa Maono ya Kompyuta. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Daftari la OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Maabara: [kutambua mwendo kwa kutumia mtiririko wa macho](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | Saa 1 hadi 2, maabara + saa 1 hadi 3 |
| 7 | [Mitandao ya Neva ya Konvolusheni](./lessons/4-ComputerVision/07-ConvNets/README.md) | Daftari moja: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) au [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Usomaji: [usanifu wa CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Maabara: [nyuso za wanyama vipenzi](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | Saa 1 hadi 2, maabara + saa 1 hadi 3 |
| 8 | [Mitandao Iliyofunzwa Awali na Uhamishaji wa Mafunzo](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Daftari moja: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) au [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Usomaji: [Mbinu za Mafunzo](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Ziada: [Paka Mpinzani](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Maabara: [wanyama vipenzi wa Oxford](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | Saa 1.5 hadi 3, maabara + saa 1 hadi 3 |
| 9 | [Visimbuaji Kiotomatiki na VAEs](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Daftari moja: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) au [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Kazi ya darasani ni jukumu lililo mwishoni mwa daftari la TensorFlow. | PyTorch, TensorFlow | Saa 1 hadi 2 |
| 10 | [Mitandao Zalishi Pinzani na Uhamishaji wa Mtindo](./lessons/4-ComputerVision/10-GANs/README.md) | Daftari moja: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) au [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Hiari: [Uhamishaji wa Mtindo](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | Saa 1.5 hadi 3 |
| 11 | [Utambuzi wa Vitu](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Madaftari yote mawili yanafundisha mambo tofauti: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) na [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Maabara: [utambuzi wa vichwa](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | Saa 1 hadi 2 kwa kila daftari, maabara + saa 1 hadi 3 |
| 12 | [Ugawaji wa Kisemantiki. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Daftari moja: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) au [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Maabara: [ugawaji wa mwili](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), unaohitaji upakuaji wa seti ya data kwa mkono kutoka Kaggle. | PyTorch, TensorFlow | Saa 1 hadi 2, maabara + saa 1 hadi 3 |
| Hiari | [Zalisha na hariri picha ukitumia modeli ya picha ya MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Daftari la MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Huendeshwa kwenye seva pangishi, huhitaji akaunti ya Azure, hugharimu pesa kwa kila picha, na haijathibitishwa moja kwa moja. Tazama somo kwa modeli ya sasa. | Modeli inayopangishwa | Saa 1 hadi 2, pamoja na usanidi wa Azure |
| Ziada | [Mitandao ya Miundo Mingi, CLIP na VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Daftari la CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Tazama somo | Saa 1 hadi 2 |

Vidokezo vya hatua hii:

- Somo la 15 pia linatoa [mafunzo ya Word2Vec na FastText kwa kutumia Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Hufunza vekta zako mwenyewe na kuzilinganisha katika kiainishaji cha habari. Tumia [mahitaji tofauti](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) pamoja na Python 3.11 au 3.12.
- Faili ya [README ya Somo la 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) inasema sehemu ya VAE ya daftari la TensorFlow hutumia API za zamani ambazo Keras 3 haitumii, na inaelekeza kwenye mfano wa Keras badala yake.
- Faili ya [README ya Somo la 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) inaashiria makala za YOLO kuwa za kihistoria. Zisome ili kujifunza mawazo yaliyomo.
- Maabara ya MAI huunda na kuhariri picha. Haiziainishi wala kuzitambua, kwa hiyo haichukui nafasi ya Masomo ya 7 hadi 12.

**Kipimo cha maendeleo.** Uko tayari kuendelea pale unapoweza:

- Kupakia picha kwa kutumia OpenCV na kutumia kichujio au operesheni rahisi.
- Kueleza kazi ya vichujio katika mtandao wa konvolusheni na kueleza usanifu wa piramidi ni nini.
- Kueleza uhamishaji wa mafunzo na kutumia mtandao uliofunzwa awali kama kichimbaji cha vipengele.
- Kueleza jinsi jenereta na kibagua zinavyofunzwa kupingana.
- Kufafanua IoU na ukandamizaji usio wa kiwango cha juu, na kueleza ugawaji unaongeza nini kwenye utambuzi.

### Hatua ya 4: Uchakataji wa lugha asilia (Masomo ya 13 hadi 20)

**Lengo:** Geuza matini kuwa nambari, jifunze vipachiko vya maneno, kisha songa kutoka mitandao rejeshi hadi transfoma na modeli za lugha.

**Maandalizi:** Soma [README ya sehemu ya NLP](./lessons/5-NLP/README.md) kabla ya kusakinisha chochote. Inaeleza tahadhari kuhusu maktaba na vidokezo vya kumbukumbu ya GPU. Inasema faili za mahitaji za masomo ni za zamani na hazipaswi kusakinishwa bila kuzibadilisha.

| Mpangilio | Somo | Fanya hivi | Mifumo | Muda unaokadiriwa |
| -- | -- | -- | -- | -- |
| 13 | [Uwakilishaji wa Matini. BoW na TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Daftari moja: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) au [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Kazi ya darasani: [madaftari](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | Saa 1 hadi 2 |
| 14 | [Vipachiko. Word2Vec na GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Daftari moja: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) au [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Kazi ya darasani: [madaftari](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | Saa 1 hadi 2 |
| 15 | [Uundaji wa Modeli ya Lugha](./lessons/5-NLP/15-LanguageModeling/README.md) | Daftari moja la CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) au [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Maabara: [funza modeli ya skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | Saa 1 hadi 2, maabara + saa 1 hadi 3 |
| 16 | [Mitandao ya Neva Rejeshi](./lessons/5-NLP/16-RNN/README.md) | Daftari moja: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) au [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Kazi ya darasani: [madaftari](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | Saa 1 hadi 2 |
| 17 | [Mitandao Rejeshi Zalishi](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Daftari moja: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) au [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Maabara: [uzalishaji wa matini kwa kiwango cha neno](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | Saa 1 hadi 2, maabara + saa 1 hadi 3 |
| 18 | [Transfoma na BERT](./lessons/5-NLP/18-Transformers/README.md) | Daftari moja: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) au [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Kazi ya darasani: [tazama somo](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | Saa 1 hadi 2 |
| 19 | [Utambuzi wa Huluki Zilizopewa Majina](./lessons/5-NLP/19-NER/README.md) | [Daftari la NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Maabara: [huluki za kitabibu](./lessons/5-NLP/19-NER/lab/README.md), ambayo huhitaji seti ya data utakayopakua baada ya kujisajili. | TensorFlow pekee | Saa 1 hadi 2, maabara + saa 1 hadi 3 |
| 20 | [Modeli Kubwa za Lugha Zilizofunzwa Awali](./lessons/5-NLP/20-LangModels/README.md) | [Daftari la GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Huendesha modeli kwenye kompyuta yako. Njia ya kutumia seva pangishi iliyo kwenye somo ni ya hiari. | PyTorch pekee | Saa 1 hadi 2 |

Vidokezo vya hatua hii:

- Somo la 20 linataja modeli kadhaa kama historia. Zinaonyesha jinsi nyanja hii ilivyokua. Kwa modeli ya sasa inayopangishwa, tazama somo na ratiba ya kusitishwa kwa matumizi inayounganisha.
- README ya sehemu ya NLP inapendekeza GPU kwa miundo mikubwa, na inatoa vidokezo vya kushughulikia matatizo ya kumbukumbu ya GPU.

**Tathmini ya hatua.** Uko tayari kuendelea unapoweza:

- Kubadilisha sentensi kuwa vekta ya bag-of-words au TF-IDF na kueleza kwa nini TF-IDF hupunguza uzito wa maneno yanayotumika sana.
- Kueleza maana ya word embedding na kutumia embeddings zilizofunzwa awali.
- Kueleza jinsi seli ya recurrent, na LSTM, zinavyokumbuka maneno yaliyotangulia.
- Kueleza self-attention kwa muhtasari na jinsi BERT inavyotofautiana na mtandao wa recurrent.
- Kueleza perplexity hupima nini, na tofauti kati ya modeli ya ndani na modeli iliyopangishwa.

### Hatua ya 5: Mbinu nyingine (Masomo ya 21 hadi 23)

**Lengo:** Kuchunguza mbinu zilizo nje ya mkondo mkuu wa mitandao ya neva: mageuzi, ujifunzaji kwa zawadi na makundi ya mawakala.

**Mahitaji ya awali:** Masomo ya 21 na 23 yanahitaji maarifa machache kutoka hatua zilizotangulia. Somo la 22 linajengwa juu ya masomo ya mitandao ya neva.

| Mpangilio | Somo | Fanya hivi | Mifumo | Muda unaokadiriwa |
| -- | -- | -- | -- | -- |
| 21 | [Algoriti za Kijenetiki](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Daftari la algoriti za kijenetiki](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Zoezi: [Mlinganyo wa Diophantine](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Daftari moja | Saa 1 hadi 2 |
| 22 | [Ujifunzaji wa Kina wa Kuimarisha](./lessons/6-Other/22-DeepRL/README.md) | Daftari moja la CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) au [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Maabara: [funza Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | Saa 1.5 hadi 3, maabara saa 1 hadi 3 zaidi |
| 23 | [Mifumo ya Mawakala Wengi](./lessons/6-Other/23-MultiagentSystems/README.md) | Usomaji na modeli za NetLogo. Zoezi: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Hakuna | Saa 1 hadi 2 |

Somo la 22 linatumia Gymnasium. Baada ya kujaribu daftari la policy-gradient au actor-critic, lilinganishe na [Deep Q-Networks katika PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), ambayo hujifunza thamani ya kila kitendo. Tenga muda wa ziada kwa vipindi vyake 400 vya mafunzo. Kuchora mazingira kwenye skrini kunahitaji maktaba za ziada na kifaa cha kuonyesha. Matokeo ya jaribio moja lenye mbegu iliyowekwa hayathibitishi kutegemewa katika majaribio mengi.

**Tathmini ya hatua.** Uko tayari kuendelea unapoweza:

- Kueleza hatua za algoriti ya kijenetiki: kundi, uteuzi, kuvuka na mabadiliko.
- Kueleza kwa maneno yako mwenyewe maana ya sera na zawadi katika ujifunzaji wa kuimarisha.
- Kuendesha mazingira ya Gymnasium na kueleza kile ambacho wakala hutazama na kufanya.
- Kueleza modeli ya NetLogo huiga nini na ina mipaka gani.

### Hatua ya 6: Maadili (Somo la 24)

**Lengo:** Kujifunza kanuni za AI inayowajibika na kwa nini ni muhimu kwa unachounda.

**Mahitaji ya awali:** Maandishi ya somo yanasema kwamba kufikia hatua hii unakaribia kumaliza kozi, kwa hiyo linafaa zaidi kuwa somo la mwisho. Unaweza kulisoma mapema ukipenda.

| Mpangilio | Somo | Fanya hivi | Mifumo | Muda unaokadiriwa |
| -- | -- | -- | -- | -- |
| 24 | [Maadili ya AI na AI Inayowajibika](./lessons/7-Ethics/README.md) | Maswali ya kujipima, usomaji na njia ya Microsoft Learn iliyounganishwa kwa ajili ya kujisomea. | Hakuna | Dakika 20 hadi 40 |

**Tathmini ya hatua.** Uko tayari kumaliza kozi unapoweza:

- Kutaja kanuni sita za AI inayowajibika zilizo kwenye somo na kutoa mfano wa kila moja.
- Kueleza kwa nini kusawazisha data pekee hakuhakikishi usawa.
- Kutaja zana mbili kutoka Responsible AI Toolbox.

## Vidokezo vya kujifunza

1. **Anzisha upya na uendeshe zote.** Kabla ya kuamini daftari, anzisha upya kernel na uendeshe kila kisanduku kuanzia mwanzo. Ukurasa wa jinsi ya kuendesha unapendekeza hili, kwa sababu matokeo ya zamani hayaonyeshi kama msimbo wa sasa unafanya kazi.
2. **Badilisha jambo moja kwa wakati.** Daftari nyingi zina changamoto zinazokuomba kurekebisha msimbo. Badilisha mpangilio mmoja, uendeshe, kisha uandike kilichobadilika.
3. **Weka kumbukumbu ya kujifunza.** Baada ya kila somo, andika mistari mitatu: ulichojifunza, kilichokuchanganya, na unachotaka kujaribu baadaye.
4. **Fanya maswali ya kujipima.** Jaribio la kwanza hukuambia cha kuzingatia. La pili huonyesha ulichokumbuka.
5. **Chagua mfumo mmoja.** Masomo yanasema unaweza kufuata mfumo mmoja. Kubadilisha katikati hufanya ulinganisho kuwa mgumu.
6. **Tumia chaguo dogo zaidi ikiwa mafunzo yanakwenda polepole.** Mwongozo wa utatuzi wa matatizo unapendekeza kutumia data ya sampuli, na README ya NLP inapendekeza ukubwa mdogo wa minibatch kumbukumbu inapoisha. Soma matokeo yaliyohifadhiwa kwenye daftari ikiwa huwezi kusubiri.
7. **Soma kabla ya kuendesha.** Kagua msimbo kabla ya kuuendesha, na usipakie madaftari au faili za modeli kutoka vyanzo usivyoviamini.
8. **Tenga mazingira.** Ikiwa somo linahitaji toleo tofauti la maktaba, tengeneza mazingira mapya. Usiboreshe kila kitu kwenye mazingira ya kozi yako.

## Endelea kujifunza

### Microsoft Learn

README ya kozi inaunganisha moduli na mikusanyo hii:

- [Mkusanyo wa Microsoft Learn wa kozi hii](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Utangulizi wa maono ya kompyuta kwa kutumia TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Utangulizi wa uchakataji wa lugha asilia kwa kutumia TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Kubali kanuni na mbinu za AI inayowajibika](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Anza kutumia programu na mawakala wa AI kwenye Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Tengeneza programu za AI zalishi katika Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Mitaala mingine

README ya kozi inaorodhesha kozi zinazohusiana kutoka kwa timu hiyo hiyo. Hizi ni hatua nzuri zinazofuata:

| Ikiwa unataka kujifunza... | Jaribu |
| -- | -- |
| Ujifunzaji wa kawaida wa mashine | [ML kwa Wanaoanza](https://aka.ms/ml-beginners) |
| Kufanya kazi na data | [Sayansi ya Data kwa Wanaoanza](https://aka.ms/datascience-beginners) |
| Programu za AI zalishi | [AI Zalishi kwa Wanaoanza](https://github.com/microsoft/generative-ai-for-beginners) |
| Mawakala | [Mawakala wa AI kwa Wanaoanza](https://github.com/microsoft/ai-agents-for-beginners) |
| Itifaki ya Muktadha wa Modeli | [MCP kwa Wanaoanza](https://github.com/microsoft/mcp-for-beginners) |

Tazama sehemu ya "Mitaala Mingine" katika [README ya kozi](./README.md) kwa orodha kamili.

### Jumuiya

- Jiunge na [seva ya Discord ya Microsoft Foundry](https://discord.gg/nTYy5BXMWG) ili kukutana na wanafunzi wengine.
- Uliza maswali kuhusu bidhaa katika [Jukwaa la Wasanidi Programu la Microsoft Foundry](https://aka.ms/foundry/forum).
- Jiunge na [majadiliano ya kozi](https://github.com/microsoft/AI-For-Beginners/discussions) au [fungua tatizo](https://github.com/microsoft/AI-For-Beginners/issues) ukipata kosa.

## Matatizo ya kawaida

Maelezo haya yanapatikana katika [mwongozo wa utatuzi wa matatizo](./troubleshoot.md). Anzia hapo ili upate hatua za kufuata.

| Ukiona... | Soma |
| -- | -- |
| `ModuleNotFoundError` au hitilafu za import, au toleo lisilo sahihi la Python | Matatizo ya Mazingira ya Python (kipengee cha 2) |
| `jupyter: command not found` | Jupyter Haijasakinishwa (kipengee cha 3) |
| Migongano ya matoleo au maonyo kuhusu vifurushi visivyooana | Migongano ya Matoleo ya Vitegemezi (kipengee cha 4) |
| Mipangilio inayokosekana au `KeyError` kwa mpangilio fulani | Vigeu vya Mazingira Havijawekwa (kipengee cha 5) |
| Daftari lisilofunguka | Daftari Halifunguki au Kuendeshwa (kipengee cha 6) |
| Kernel inakufa au kuwashwa upya, au kumbukumbu inaisha | Kernel Inaanguka au Kuganda (kipengee cha 7) |
| Madaftari yanayoendesha polepole | Madaftari Yanayoendesha Polepole (kipengee cha 8) |
| Kloning inashindwa | Hifadhi-tawi Haijaklonishwa Vizuri (kipengee cha 1) |

Bado umekwama? Tafuta katika [matatizo yaliyopo](https://github.com/microsoft/AI-For-Beginners/issues) kwanza, kisha fungua tatizo jipya ukiweka jina la somo na ujumbe kamili wa hitilafu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->