# Kuchangia katika AI for Beginners

Asante kwa kuwasaidia wanafunzi wapya. Unaweza kuboresha somo, kurekebisha notebook, kurekebisha kiungo au kufanya maelezo yaeleweke zaidi. Mwongozo huu unaeleza jinsi ya kupendekeza mabadiliko na mambo ambayo wakaguzi huzingatia. Mawakala wa usimbaji wa AI wanapaswa pia kufuata [AGENTS.md](./AGENTS.md).

## Kabla ya kuanza

**Mkataba wa Leseni ya Wachangiaji (CLA).** Michango mingi inahitaji CLA inayosema kwamba una haki ya kutupatia haki za kutumia mchango wako, na kwamba unatupatia haki hizo. Kwa maelezo zaidi, tembelea <https://cla.opensource.microsoft.com>. Unapofungua ombi la kuvuta, roboti hukagua kama unahitaji kusaini na kukuambia cha kufanya. Unasaini mara moja kwa hazina zote zinazotumia CLA ya Microsoft.

**Kanuni za Maadili.** Mradi huu unafuata [Kanuni za Maadili za Microsoft Open Source](./CODE_OF_CONDUCT.md). Tuma maswali au wasiwasi kwa [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Maswali na usaidizi.** Tazama [SUPPORT.md](./SUPPORT.md). Ripoti udhaifu wa usalama kwa njia ya faragha, kama inavyoelezwa katika [SECURITY.md](./SECURITY.md) . Usiufungue kama suala la umma.

## Tafsiri huzalishwa kiotomatiki

> **Tafadhali usihariri faili zilizotafsiriwa.** Tafsiri zote hukamilishwa kiotomatiki na [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) kutoka kwenye chanzo cha Kiingereza. Mabadiliko ya tafsiri yanayofanywa kwa mikono hayakubaliwi, na kitafsiri huyafuta na kuyaandika upya.

- Usiongeze, kuhariri, kubadilisha jina au kufuta chochote katika `translations/`, `translated_images/` au folda nyingine yoyote inayoitwa `translations`.
- Ili kurekebisha kosa linaloonekana katika lugha zote, rekebisha faili ya Kiingereza katika hazina hii. Tafsiri husasishwa kiotomatiki.
- Ili kuripoti tatizo katika lugha moja, kama vile maneno yasiyo sahihi, umbizo lililoharibika au maandishi ambayo hayajatafsiriwa, au kuomba lugha mpya, fungua suala katika [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Ombi la kuvuta linalobadilisha faili zilizotafsiriwa hufungwa na kuelekeza kwenye sehemu hii.

Maelezo zaidi yako katika [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Mambo ya kuchangia

Michango mizuri:

- Rekebisha makosa ya tahajia na sarufi, pamoja na viungo vilivyoharibika au vilivyohamishwa.
- Rekebisha msimbo ambao haufanyi kazi tena kwa sababu maktaba imebadilika, modeli imeondolewa au seti ya data imehamishwa.
- Eleza dhana kwa uwazi zaidi, au ongeza maandishi mbadala, maandishi ya kiungo yanayoeleza na maelezo mafupi.
- Shughulikia mada kutoka kwenye orodha ya "Inatafuta Michango" katika [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Tafadhali fungua suala na usubiri msimamizi ajibu kabla ya kuanza somo au mradi mpya, kuongeza utegemezi au zana mpya, kubadilisha tovuti, mchakato wa ujenzi au CI, au kuandika upya sehemu inayohusu masomo kadhaa.

## Miongozo

### Fanya mabadiliko yawe madogo na ueleze sababu

Fanya mabadiliko moja yenye mantiki kwa kila ombi la kuvuta. Eleza kilichobadilika na sababu yake ("kiungo kilirudisha 404", "notebook ilishindwa katika Keras ya sasa"). Wakaguzi husoma maelezo kwanza. Unganisha suala linalohusiana nayo.

### Hakikisha msimbo unafanya kazi

Tekeleza kila notebook au hati unayobadilisha, kuanzia mwanzo hadi mwisho, katika mazingira mapya, na ueleze kwenye ombi la kuvuta ulichotekeleza. Tumia Python 3.11 au 3.12 (tazama [troubleshoot.md](./troubleshoot.md)). Weka lebo kwa kila ukaguzi `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` au `NOT RUN`, taja amri na mazingira, na usiwasilishe jaribio la haraka kana kwamba ni utekelezaji kamili. [AGENTS.md](./AGENTS.md) inafafanua lebo hizo, na [etc/notebook-tests](./etc/notebook-tests/README.md) inaweza kutekeleza notebook na kuhifadhi ushahidi.

### Tumia modeli za sasa zinazoungwa mkono

Kila modeli ambayo sampuli, zoezi au maabara inamtaka mwanafunzi atumie haipaswi kuwa imepitwa na wakati, kuondolewa, ya zamani au ya majaribio. Ikiwezekana, iwe na angalau miezi sita ya upatikanaji uliotangazwa iliyosalia.

Ukikuta modeli iliyopitwa na wakati, ibadilishe. Kisha tekeleza tena na urekebishe kila sampuli ya msimbo na zoezi lililoitumia, na usasishe maandishi, matokeo, picha za skrini na maswali ya jaribio yanayoitaja. Tekeleza [model preflight](./etc/model-preflight/README.md) na ubandike rekodi yake kwenye ombi la kuvuta. Marejeo ya kihistoria, kama vile "GPT-3 ilionekana mwaka 2020", yabakize majina yake ya awali. Kanuni kamili ziko katika [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Bainisha na sawazisha utegemezi

Bainisha matoleo kamili ya vifurushi katika sajili za umma (PyPI na npm). Hakikisha `requirements.txt` na `.devcontainer/requirements.txt` vinafanana. Binder ina `binder/requirements.txt`yake yenyewe. Eleza utegemezi wowote mpya katika ombi la kuvuta, na usiwahi kuweka kitambulisho au URL za chanzo cha vifurushi vya faragha kwenye commit.

### Majaribio

Hariri chanzo cha jaribio la Kiingereza, `etc/quiz-src/questions-en.txt`. Usihariri JSON iliyozalishwa katika `etc/quiz-app/src/assets/translations/`. Eleza katika ombi la kuvuta kwamba chanzo cha jaribio kimebadilika, ili msimamizi aweze kuzalisha upya JSON. Kabla ya kubadilisha programu ya jaribio, tekeleza `npm run lint` katika `etc/quiz-app`.

### Viungo, picha na ufikivu

Tumia viungo vya njia linganishi ndani ya hazina na maandishi ya viungo yanayoeleza. Hakikisha kila kiungo unachoongeza au kuacha bado kinafunguka. Weka maandishi mbadala kwa kila picha yanayoeleza inachoonyesha.

### Hakuna siri wala data binafsi

Usiweke funguo, tokeni, vituo vya mwisho, data binafsi au URL za chanzo cha vifurushi vya faragha kwenye commit, na hakikisha matokeo ya notebook hayana vitu hivyo pia.

## Orodha ya ukaguzi wa ombi la kuvuta

Kiolezo cha [ombi la kuvuta](./.github/PULL_REQUEST_TEMPLATE.md) kina orodha hiyo hiyo.

- [ ] Mabadiliko moja yenye mantiki, na maelezo yanaeleza sababu.
- [ ] Faili za Kiingereza pekee. Hakuna mabadiliko katika `translations/`, `translated_images/` au folda nyingine yoyote inayoitwa `translations`.
- [ ] Nimetekeleza kila notebook au hati niliyobadilisha, na nimetaja kilichotekelezwa na kisichotekelezwa.
- [ ] Kila modeli katika sampuli iliyobadilishwa ni ya sasa. Nilipobadilisha modeli, nilitekeleza upya kila kitu kilichoitumia na kuambatisha rekodi ya preflight.
- [ ] Viungo vinafanya kazi na picha zina maandishi mbadala.
- [ ] Matoleo ya utegemezi yamebainishwa, na faili hizo mbili za mahitaji zinafanana.
- [ ] Hakuna siri, vituo vya mwisho wala data binafsi.
- [ ] Nimeongeza mstari katika [changelog.md](./changelog.md) ikiwa wanafunzi wataona mabadiliko hayo.

## Wigo wa uhariri na bidhaa za wahusika wengine

Kozi hii inafundisha mawazo, si bidhaa. Somo hutaja zana, maktaba, modeli au huduma pale tu inapowasaidia wanafunzi kuelewa dhana au kukamilisha zoezi, na huunganisha kwenye nyaraka rasmi. Maombi ya kuvuta yanayotangaza bidhaa, huduma, kozi, jarida au mradi binafsi ambao somo halihitaji hayamo ndani ya wigo, isipokuwa msimamizi alikubali kwanza katika suala. Usiongeze viungo vya ushirika au vya ufuatiliaji.

## Ukaguzi na ukaguzi otomatiki

Msimamizi hukagua kila ombi la kuvuta. Ukaguzi otomatiki unajumuisha CodeQL, uchanganuzi wa usalama wa notebook, na majaribio ya usalama na kivinjari ya programu ya jaribio. Dependabot hupendekeza masasisho ya utegemezi. Mabadiliko katika `.github/`, na kwa `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` na `CODE_OF_CONDUCT.md`, daima yanahitaji kukaguliwa na msimamizi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->