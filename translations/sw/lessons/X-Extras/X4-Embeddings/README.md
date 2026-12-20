# Linganisha Embeddings kwa Kutumia Modeli ya Ndani

Karibu! Nyongeza hii ya hiari inaambatana na [somo la 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Inakupa nafasi ya kujaribu **modeli ya embedding** (modeli inayobadilisha sentensi kuwa orodha ya nambari) kwenye kompyuta yako mwenyewe, ukitumia Foundry Local. Njia inayohitajika haihitaji akaunti, ufunguo wala malipo, na hakuna modeli inayopakuliwa hadi ukikubali.

Utalilinganisha njia mbili za kupima jinsi sentensi mbili zinavyofanana. Ya kwanza ni **mfuko wa maneno** wa kawaida unaohesabu maneno yanayofanana pekee. Ya pili ni modeli halisi ya embedding. Zote zitapimwa kwa maswali 20 ya kubuniwa kuhusu usaidizi wa kozi, ili uweze kujionea mahali ambapo kila moja hushindwa.

Hakuna somo jingine linalotegemea hili, kwa hiyo unaweza kuliruka sasa na kurudi wakati wowote upendapo.

## Utajifunza nini

* Jinsi ya kubadilisha maandishi kuwa vekta kwa modeli ya ndani ya embedding, na jinsi vekta ya nambari 1024 inavyoonekana
* Jinsi ya kupima kufanana kwa maandishi mawili kwa kutumia **ufanano wa kosaini**
* Jinsi ya kutengeneza kipimo cha msingi cha mfuko wa maneno kwa mistari michache ya Python, ili kuwe na kitu cha kulinganisha modeli ya embedding nacho
* Jinsi ya kupima mbinu kwa kutumia **jirani wa karibu zaidi, ukiondoa kipengee kimoja kwa zamu**, na kwa nini alama inahitaji *kigawo cha jumla* (“15 kati ya 20”, si asilimia pekee)
* Jinsi ya kuchunguza jibu moja lisilo sahihi mwenyewe na kuamua nani alikosea: mbinu, lebo au data

## Maneno machache

| Neno | Maana yake hapa |
|---|---|
| embedding | orodha ya nambari zinazowakilisha maana ya maandishi, iliyoundwa na modeli |
| vekta | orodha yoyote ya nambari; hapa, nambari 1024 za embedding na hesabu za maneno 232 za mfuko wa maneno |
| ufanano wa kosaini | nambari kati ya -1 na 1 inayoonyesha jinsi vekta mbili zinavyoelekea upande mmoja; nambari kubwa zaidi humaanisha kufanana zaidi |
| mfuko wa maneno | kuhesabu mara ngapi kila neno linatokea na kupuuza mpangilio |
| jirani wa karibu zaidi | kipengee kingine *kingine* kipengee |
| kuondoa kipengee kimoja kwa zamu | kila swali hulinganishwa na mengine 19, kamwe halijilinganishwi lenyewe |
| lebo sahihi | jibu tuliloamua kuwa sahihi kabla mbinu yoyote haijaona swali |
| kigawo cha jumla | jumla ambayo alama huhesabiwa kati yake: katika “15 kati ya 20”, kigawo cha jumla ni 20 |
| jina mbadala | jina fupi la modeli katika katalogi ya Foundry Local |

## Kabla ya Kuanza

| Unachohitaji | Maelezo |
|---|---|
| Python | 3.11 hadi 3.14, kiwango kilichobainishwa na SDK iliyofungwa kwenye toleo maalum |
| Nafasi ya diski | takriban MB 300 kwa vifurushi vya Python, pamoja na MB 495 za kupakua modeli (ilitumia MB 511 kwenye diski katika jaribio letu) |
| Kumbukumbu | hati ilitumia takriban GB 1.6 kwa kiwango cha juu zaidi katika jaribio letu (MB 1556) |
| Muda | tenga dakika chache. Katika majaribio yetu, kuweka embedding kwa sentensi 36 kwenye CPU kulichukua sekunde 32 hadi 53, na hati nzima ilichukua sekunde 37 hadi 58 huku modeli ikiwa tayari imepakuliwa |
| Akaunti, ufunguo au malipo | hakuna |
| Ilijaribiwa kwenye | kompyuta mpakato ya Windows 11 x64, huku modeli ikiendeshwa kwenye CPU (tazama Tofauti za Majukwaa) |

Ikiwa bado hujaweka Python kwa ajili ya kozi, anza na [Jinsi ya kuendesha msimbo](../../0-course-setup/how-to-run.md).

## Sakinisha

Fungua kituo kwenye folda hii (`lessons/X-Extras/X4-Embeddings`) na uunde **mazingira pepe**, folda binafsi ya vifurushi.

Kwenye Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Kwenye macOS au Linux (tulijaribu amri za Windows pekee):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` ina mstari mmoja: `foundry-local-sdk==2.4.1; python_version < "3.15"`. `==` hufunga toleo moja kimakusudi: ndilo toleo tulilojaribu, na [somo la X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) linaeleza kwa nini toleo jipya zaidi si bora moja kwa moja. Hatukujaribu maabara hii kwa SDK 2.5.0. Alama `python_version < "3.15"` huzuia pip kwenye Python isiyoungwa mkono na SDK, kisha hati husimama na kutoa ujumbe ulio wazi. Kifurushi ni `foundry-local-sdk`; kifurushi kinachoitwa `foundry-local` ni kitu tofauti.

## Kagua Kabla ya Kupakua

Modeli ni faili kubwa, kwa hiyo maabara hii haipakui chochote kwa siri. Kwanza, angalia modeli zinazopatikana kwenye katalogi yako (hii haipakui chochote):

```powershell
python 01_compare_embeddings.py --list
```

*Mfano wa uendeshaji wa 2026-12-12, kompyuta mpakato ya Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Tumia ndogo zaidi. Modeli ya 8b ni kubwa zaidi ya mara kumi, na hatukuiendesha. Hakuna jina mbadala chaguomsingi kimakusudi: unachagua modeli.

Kisha endesha hati kwa kutumia jina mbadala. Ikiwa modeli haipo na hukuidhinisha, itaonyesha maelezo, kusema kuwa hakuna kilichopakuliwa na kusimama kwa msimbo wa kutoka 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Ili kuidhinisha, ongeza alama. Upakuaji hufanyika mara moja:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Dokezo kuhusu ukaguzi wa modeli wa kozi

Kozi ina [ukaguzi wa awali wa modeli](../../../etc/model-preflight/README.md) unaokagua modeli kabla somo halijaaitumia. Kwa `qwen3-embedding-0.6b` ulikubali maelezo ya katalogi (lahaja ya CPU, MB 495, `apache-2.0`, chanzo cha umma), lakini uchunguzi wake wa moja kwa moja unaweza tu kujaribu modeli ya gumzo au modeli ya kuita zana. Haikuweza kuchunguza modeli ya embedding, na haipakui kamwe. Kwa hiyo, ukaguzi wa moja kwa moja wa maabara hii ni maabara yenyewe: hati hii hukataa modeli ambayo kazi yake si `embeddings` au ambayo leseni yake si `apache-2.0` au `mit`, nasi tuliendesha mara moja kwa modeli halisi (tazama Tulichojaribu).

## Hatua ya 1: Kisia Kwanza

Fungua `support_questions.json`. Ina maswali 20 ya kubuniwa, kila moja likiwa na lebo sahihi: `setup`, `notebook`, `concept`, `ethics` au `other`. Kwa mfano, “Kuna tofauti gani kati ya overfitting na underfitting?” ni `concept`.

Kabla ya kuendesha chochote, andika kisio lako: kati ya maswali 20, ni mangapi yatakuwa na jirani wa karibu zaidi mwenye *lebo* ileile, kwa mfuko wa maneno na kwa modeli ya embedding? Kisha endesha maabara na ulinganishe.

## Hatua ya 2: Iendeshe

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Hati hufanya mambo matano, kwa mpangilio huu:

1. huchapisha maelezo ya modeli na kuyakagua;
2. huweka embedding kwa maswali 20 na sentensi 16 kutoka `pairs.json` katika ombi moja, na kuchapisha umbo na muda;
3. huunda vekta ya mfuko wa maneno kwa maandishi yaleyale (msamiati wa maneno 232);
4. kwa kila swali, hupata swali lake lenye ufanano mkubwa zaidi *jingine* kwa kila mbinu, na hukagua lebo sahihi;
5. huchapisha alama ya kila mbinu, jedwali la jozi na maswali ya kukagua.

Chaguo muhimu: `--limit 10` hutumia maswali 10 ya kwanza pekee (alama basi huhesabiwa kati ya 10), na `--results-json out.json` huhifadhi alama na muda, bila vekta.

*Mfano wa uendeshaji (dondoo), kompyuta mpakato ya Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Katika majaribio manne kwenye kompyuta ileile, alama zote mbili zilikuwa sawa (7 kati ya 20 na 15 kati ya 20); muda pekee ndio uliobadilika. Huu ni **jaribio** moja dogo: tazama Mipaka ya Uaminifu.

## Hatua ya 3: Maana Ileile au Maneno Yale Yale?

`pairs.json` ina jozi 8 za sentensi za kubuniwa. Nne zina maana inayofanana na maneno machache yanayofanana (`same_meaning`), na nne zina maneno yanayofanana lakini si maana inayofanana (`shared_words`). Hati huchapisha ufanano wa kosaini wa kila jozi kwa mbinu zote mbili:

| Jozi | Aina | Mfuko wa maneno | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Kwa jozi nne za `same_meaning` embedding ilitoa thamani ya juu kuliko mfuko wa maneno kila mara. Kwa p05 na p06, mfuko wa maneno ulitoa thamani ya juu zaidi, ingawa maana zinatofautiana. Chunguza p07 na p08 kwa makini: embedding iliipa p07 alama ya 0.964, ambayo ni kubwa kwa jozi tuliyoipa lebo ya *kutokuwa* na maana inayofanana. Haya ni matokeo yanayostahili kuchunguzwa, si kufichwa: fungua `pairs.json` na uamue ikiwa jozi, lebo yetu au modeli ndiyo yenye kosa. Pia kumbuka kuwa thamani za kosaini za modeli tofauti huwa katika mizani tofauti, kwa hiyo 0.6 kutoka modeli moja haimaanishi sawa na 0.6 kutoka nyingine.

## Hatua ya 4: Chunguza Kosa Moja Mwenyewe

Katika jaribio letu, mbinu ya embedding ilikuwa na makosa 5: q03↔q04, q06, q08 na q10. Kwa mfano, q03 (“Kuna tofauti gani kati ya overfitting na underfitting?”, lebo sahihi `concept`) ilikuwa na q04 (“Je, seti ya mafunzo inayowakilisha baadhi ya makundi kwa kiwango kidogo inaweza kusababisha matokeo yasiyo ya haki jinsi gani?”, lebo sahihi `ethics`) kama jirani wake wa karibu zaidi, kwa kosaini ya 0.581, na q04 nayo ilielekeza kwa q03. Maswali yote mawili yanahusu jinsi modeli inavyojifunza kutoka kwenye data, kwa hiyo msomaji anaweza kupinga lebo hizo.

Chagua kosa moja lako na ujiulize maswali matatu: je, *modeli* imekosea, je, *lebo* inaweza kujadiliwa, au je, *data* ni ndogo mno kiasi cha kuzuia mbinu kupata jirani bora zaidi? Andika sentensi moja kwa kila swali. La kwanza pekee ndilo kosa la modeli.

## Jinsi ya Kusoma Matokeo

* **Alama ni hesabu inayotolewa kwa kigawo cha jumla.** “15 kati ya 20” humaanisha kuwa maswali 15 kati ya 20 yalikuwa na jirani wa karibu zaidi mwenye lebo ileile.
* **Kila `ERR` safu** huonyesha swali, jirani wake wa karibu zaidi na kosaini. Kagua lebo sahihi ya jirani.
* **Hati huishia kwa onyo kimakusudi:** ni jaribio moja kwenye seti ndogo sana, na halionyeshi ni mbinu ipi iliyo bora.

## Mazoezi

1. **Badilisha msamiati.** Katika `embedding_tools.py`, tafuta `tokenize` na uifanye iondoe maneno `the`, `a`, `is`, `how` na `i`. Endesha majaribio ya nje ya mtandao kisha maabara. Je, alama ya mfuko wa maneno ilibadilika? Ripoti pamoja na kigawo chake cha jumla.
2. **Andika jozi mpya.** Ongeza jozi ya tisa kwenye `pairs.json` ambayo unatarajia mfuko wa maneno ukosee na embedding ipate jibu sahihi. Endesha maabara. Je, kisio lako lilikuwa sahihi?
3. **Vuruga lebo.** Nakili `support_questions.json` kwenye faili mpya, badilisha lebo moja sahihi unayoona inaweza kujadiliwa, kisha endesha kwa kutumia `--questions your-file.json`. Alama ilibadilikaje, na hilo linakuambia nini kuhusu alama ya vipengee 20?
4. **Tumia `--limit`.** Endesha kwa kutumia `--limit 10`. Kwa nini alama inayotolewa kati ya 10 haiwezi kulinganishwa na alama inayotolewa kati ya 20?
5. **Jaribu modeli nyingine.** Ikiwa una nafasi ya diski ya MB 5773, endesha `--list` kisha jina mbadala la 8b kwa kutumia `--consent-download`. Linganisha *aina* za makosa. Usilinganishe kamwe vekta kutoka modeli moja na vekta kutoka modeli nyingine.

## Mipaka ya Uaminifu

* **Maswali 20 ni machache mno kwa kipimo linganishi.** Jibu moja sahihi zaidi au pungufu hubadilisha alama kwa asilimia 5. Waandishi walewale waliandika maswali na lebo zake.
* **Jaribio moja halithibitishi chochote kuhusu mbinu ipi iliyo bora.** Matokeo yanahusu modeli hii, data hii na kompyuta hii.
* **Mfuko wa maneno hapa ndio kipimo cha msingi rahisi zaidi kinachowezekana.** Kipimo bora zaidi cha msingi (kwa mfano, kinachozipa maneno adimu uzito) kingeweza kufanya vizuri zaidi, lakini hatukukijaribu.
* **Vekta kutoka modeli tofauti haziwezi kulinganishwa** kwa sababu nambari zake zina maana tofauti.
* **Data za kubuni pekee.** Usibandike ujumbe halisi wa wanafunzi au taarifa zozote za siri kwenye modeli isipokuwa uwe na ruhusa ya kufanya hivyo. Vidokezo hubaki kwenye kompyuta yako, kwa sababu hati hii haitumii muunganisho wa mtandao kupachika maandishi. Kupakua modeli hutumia mtandao, na SDK bado inaweza kuwasiliana na mtandao kwa ajili ya vipengele vyake yenyewe. Hatukukagua trafiki ya mtandao.
* **Angalia leseni.** Maabara inakubali tu modeli ambazo metadata yake inasema `apache-2.0` au `mit`. Metadata ni dai la mchapishaji.

## Gharama na Usalama

| Kipengee | Unachoweza kutarajia |
|---|---|
| Pesa | hakuna. Hakuna akaunti, ufunguo au huduma inayopangishwa |
| Upakuaji | mara moja, takriban MB 495 kwa `qwen3-embedding-0.6b` (takriban MB 511 kwenye diski katika jaribio letu) |
| Kumbukumbu | takriban GB 1.6 katika kiwango cha juu zaidi katika jaribio letu |
| Muda wa CPU | sekunde 32 hadi 53 kupachika sentensi 36 katika majaribio yetu manne |
| Mahali modeli imehifadhiwa | kwenye folda ya akiba iliyopewa jina la maabara: `.ai-for-beginners-x4` kwenye folda yako ya mtumiaji, usipopitisha `--cache-dir` |
| Jinsi ya kuifuta | funga programu yoyote inayoitumia, kisha ufute folda hiyo. Kwenye Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. Kwenye macOS au Linux: `rm -rf ~/.ai-for-beginners-x4`. Kagua njia kwanza, kwa sababu ukifuta hutaweza kutendua kitendo hicho |

## Utatuzi wa Matatizo

| Unachokiona | Sababu | Cha kufanya |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Au pip huchapisha `Ignoring foundry-local-sdk: markers ...` | Toleo lako la Python ni jipya zaidi ya matoleo yanayotumika na SDK | Unda mazingira pepe kwa Python 3.11 hadi 3.14 kisha usakinishe tena |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK haipo kwenye mazingira yanayoendesha hati | Sakinisha mahitaji kwenye mazingira hayo |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Jina la utani limeandikwa vibaya, au katalogi yako hailiorodheshi | Tekeleza `--list` na unakili jina la utani kutoka humo. Hakuna kilichopakuliwa |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Hii ni hatua ya kutoa idhini, si hitilafu | Kubali kwa kutumia `--consent-download` |
| `cached: False` ingawa tayari umepakua modeli | SDK ilitafuta kwenye folda tofauti | Ongeza `--cache-dir <folder with your downloaded models>` |
| Uendeshaji huchukua dakika moja au zaidi | Kupachika kwenye CPU ni polepole, na kompyuta iliyo na shughuli nyingi huwa polepole zaidi | Subiri, na ufunge programu usizohitaji |
| Alama zako zinatofautiana na mifano | Toleo tofauti la SDK, faili za modeli au maunzi | Linganisha nambari *na vigawanyo vyake* na aina za makosa |

## Tofauti za Majukwaa

Foundry Local inatumika kwenye Windows, macOS (Apple silicon) na Linux, kulingana na nyaraka za Microsoft. **Tuliendesha maabara hii kwenye kompyuta mpakato ya Windows 11 x64, huku modeli ikiendeshwa kwenye CPU.** Hatukuiendesha kwenye macOS au Linux, na hatukutumia matoleo ya GPU au NPU. Maabara inaomba kwa makusudi toleo la CPU, ili kila mwanafunzi apate aina ileile ya uendeshaji.

Ukurasa wa Microsoft Learn "Tengeneza upachikaji wa vekta za maandishi kwa Foundry Local" unaonyesha njia inayoonekana kuwa mpya zaidi ya kusoma upachikaji wa vekta (sifa `embedding.dimensions` ya). Sifa hiyo haipo kwenye SDK 2.4.1 iliyobandikwa, kwa hiyo maabara hii husimbua nambari ghafi yenyewe, katika `01_compare_embeddings.py`. Ukihamia kwenye SDK mpya zaidi, endesha majaribio ya nje ya mtandao na maabara tena.

## Tuliyojaribu na Tusiyojaribu

| Kitu | Jinsi | Hali |
|---|---|---|
| Hesabu, mfuko wa maneno, jirani wa karibu zaidi, uwekaji alama, uumbizaji, adapta ya SDK yenye SDK bandia, mtiririko wa idhini, nyaraka | Majaribio ya nje ya mtandao, bila SDK wala modeli: `python -W error -m unittest discover -s tests`, kwenye Windows 11 x64 | Yaliendeshwa: majaribio 70 yalifaulu kwenye Python 3.11.18, 3.12.16, 3.13.14 na 3.14.10 |
| Modeli halisi | Hati, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: majaribio manne, la kwanza likiwa na upakuaji | Yaliendeshwa |
| `--list`, jina la utani lisilojulikana na tawi la idhini (folda ya akiba tupu, hakuna kilichopakuliwa) | Python 3.13.14 | Yaliendeshwa |
| Modeli ya 8b | | **Haikuendeshwa** |
| macOS, Linux, GPU na NPU | | **Haikuendeshwa** |
| SDK 2.5.0 | | **Haikuendeshwa** |
| Amri za bash katika README hii | | **Haikuendeshwa** |
| Ukaguzi wa awali wa kozi kwenye modeli hii | Ukaguzi wa katalogi ulifaulu; ukaguzi wa moja kwa moja hautumiki kwa modeli ya upachikaji wa vekta (tazama dokezo hapo juu) | Imeendeshwa kwa sehemu |

## Endesha Majaribio ya Nje ya Mtandao

```powershell
python -W error -m unittest discover -s tests
```

Hayahitaji SDK wala modeli, na huchukua chini ya sekunde moja.

## Hatua Zinazofuata

Ukitaka kujaribu modeli inayopangishwa badala yake, tazama [nyenzo ya ziada ya Microsoft Foundry](../X3-Foundry/README.md). Njia hiyo inahitaji usajili wa Azure na inaweza kugharimu pesa, na maabara hii haitegemei huduma hiyo. Ili kuendesha modeli ndogo ya mazungumzo ndani ya kompyuta yako, tazama [nyenzo ya ziada ya Foundry Local](../X2-FoundryLocal/README.md).

## Faili Zilizopo kwenye Folda Hii

| Faili | Ni nini |
|---|---|
| `README.md` | Maabara hii |
| `01_compare_embeddings.py` | Hati ya mstari wa amri na adapta ya Foundry Local |
| `embedding_tools.py` | Msimbo saidizi: kosaini, mfuko wa maneno, jirani wa karibu zaidi, uwekaji alama, uumbizaji |
| `support_questions.json` | Maswali 20 ya kubuni pamoja na lebo zake sahihi (faili sawa na iliyo kwenye X2) |
| `pairs.json` | Jozi 8 za sentensi za kubuni |
| `requirements.txt` | SDK iliyobandikwa |
| `tests/test_tools.py` | Majaribio ya nje ya mtandao ya msimbo saidizi na data |
| `tests/test_lab.py` | Majaribio ya nje ya mtandao ya hati, kwa kutumia SDK bandia |
| `tests/test_docs.py` | Majaribio ya nje ya mtandao yanayohakikisha README hii na msimbo vinaendana |

## Marejeleo

* [Tengeneza upachikaji wa vekta za maandishi kwa Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Foundry Local ni nini?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Marejeleo ya SDK ya Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Somo la 14: Upachikaji wa vekta](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->