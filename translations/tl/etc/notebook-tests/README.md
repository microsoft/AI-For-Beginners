# Pagpapatakbo ng notebook na maaaring ulitin

Tinutulungan ng runner na ito ang mga kontribyutor na ipakita kung aling mga cell ng notebook ang aktuwal na pinatakbo, gamit ang
kung aling rebisyon ng source at kapaligiran ng Python. Nagse-save ito ng mga kopya ng notebook na naisagawa na
at isang ulat na JSON nang hindi pinapalitan ang mga source notebook.

Hindi patunay ng kalidad ng modelo ang matagumpay na pagpapatakbo. Suriin ang mga layunin sa pagkatuto,
paraan ng pagsusuri at mga nasukat na resulta, pati na rin ang ulat
ng pagpapatakbo. Palaging hindi isinasama ang mga folder ng pagsasalin.

## Maghanda ng nakahiwalay na kapaligiran

Gamitin ang bersyon ng Python na sinusuportahan ng araling sinusuri mo. Pinananatiling hiwalay ng isang virtual
environment ang mga package nito sa iba pang aralin at sa system
Python mo. I-install muna ang mga dependency na tugma sa aralin, saka ang mga tool ng
harness mula sa folder na ito.

Halimbawa, mula sa root ng repository sa PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Gamitin ang aprubadong source ng package o routing wrapper ng iyong organisasyon para sa mga pag-install.
Huwag maglagay ng mga URL o kredensyal ng panloob na package feed sa mga requirements file.
Hindi nag-i-install ng mga package o nagda-download ng PR code para sa iyo ang runner.

Hindi kasama sa mga tool ng harness ang PyTorch, TensorFlow, mga dataset o timbang ng modelo.
Gumamit ng hiwalay na environment para sa bawat stack ng mga hindi magkatugmang dependency. Huwag pagsamahin
ang mga environment ng araling TensorFlow at PyTorch para lang patakbuhin ang lahat ng suite sa iisang
command.

## Magpatakbo ng buong notebook

Suriin muna ang code ng notebook: maaaring mag-download ng data, gumawa ng mga file sa
direktoryo ng aralin at mag-access sa iyong environment ang pagpapatakbo nito. Hindi sandbox ang runner.
Bawat notebook ay magkakaroon ng bagong kernel na gumagamit ng parehong executable ng Python na naglunsad sa
runner, anuman ang naka-save na pangalan ng kernel ng notebook.

Maaaring ang source root ay ang checkout na ito o isang hiwalay na checkout ng eksaktong rebisyon ng PR
Pumili ng bagong direktoryo ng ebidensya **sa labas** ng checkout na iyon:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Gamitin `--notebook` nang higit sa isang beses para magpatakbo ng maraming notebook. Maaari ring pumili ng
isang paunang itinakdang suite:

| Suite | Saklaw ng source | Kaugnay na PR |
|---|---|---|
| `nlp` | Pitong notebook ng NLP PyTorch, kasama ang GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Panimula sa Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Mga embedding ng Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Tinutukoy ng mga suite na ito ang mga path, hindi ang mga implementasyong naaprubahan o naisama. Ang notebook na
wala sa napiling checkout ay malinaw na magdudulot ng pagkabigo sa halip na laktawan.
Ituro `--root` sa naaangkop na checkout ng PR na nasuri kapag sumusubok ng dagdag na nilalaman.
Panatilihin ang script ng harness sa branch na ito at patakbuhin ito gamit ang hiwalay na source na iyon:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` ay limitasyon sa mga segundo **bawat cell**, kasama ang pagsasanay/at pag-download
ng mga cell. Magiging nonzero ang exit code ng command kapag nagkaroon ng error o lumampas sa takdang oras, at pananatilihin nito ang
bahagyang naisagawang notebook. Hindi kailanman ino-overwrite ang mga umiiral na direktoryo ng ebidensya.
Hindi nagtatago ng mga pagkabigo ang mga tag ng notebook gaya ng `skip-execution` o `raises-exception` .

## Tapat na gamitin ang mga resulta ng smoke test

Ang smoke run ay nagpapatakbo lamang ng unang ilang hindi bakanteng code cell. Mabilis nitong matutukoy ang
error sa pag-import o pag-setup, ngunit hindi nito pinatutunayan na gumagana ang pagsasanay,
pagsusuri o mga susunod na ehersisyo.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Nakasaad sa ulat ang `smoke_passed`, hindi kailanman `passed`, kahit mas maikli ang notebook
kaysa sa limitasyon ng smoke run. Hindi kailanman tinatanggap ng buong run ang `--max-cells`. Hindi rin
tahimik na pinapalitan ng alinmang mode ang mga modelo, binabawasan ang mga epoch o pinapalitan ang mga asset na hindi available.

## Unawain ang ebidensya

Basahin ang `report.json` kasama ng mga naisagawang notebook sa ilalim ng `notebooks/`.
Kasama sa mga ulat ang rebisyon ng Git at flag kung may hindi naka-commit na pagbabago, mga SHA-256 hash ng source, bersyon ng
executable ng Python,/mga bersyon ng naka-install na package, hiniling na seed,/device, at bilang ng mga cell,
lumipas na oras, pagkakatugma ng mga dependency at mga error sa pagpapatakbo.

Inaalis ng runner ang mga naka-save na output bago magpatakbo, hinihinging matagumpay na makapasa ang `pip check` at gumagamit ito ng mga default na setting ng CUDA na nagpapakita ng CPU,
at nagtatakda ng seed para sa Python at anumang naka-install na package ng
NumPy at/PyTorch bago ang bawat notebook. Gamitin ang `--device auto` para mapanatili ang
pagkakita ng GPU sa iyong environment at ang `--seed` para baguhin ang panimulang seed. Maaaring i-override ng code ng notebook
ang mga setting na iyon; idokumento ang gawi nito. Hindi sapat ang mga random seed lamang para
garantiyahan ang magkaparehong resulta sa iba't ibang hardware, bersyon ng package o dataset.

Para sa reproduksibilidad, gumamit ng malinis na checkout at panatilihin ang detalye ng katugmang environment
pati na rin ang talaan ng mga bersyon. Babala ang flag ng pagbabago na nagsasabing
hindi kayang buuing muli ng commit lamang ang source: panatilihin din ang patch na sinuri.
Mga pangalan/at bersyon, hindi mga URL ng pribadong registry, ang nilalaman ng mga talaan ng package.
Maaari pa ring maglaman ng sensitibong impormasyon ang mga naisagawang output at mensahe ng error;
suriin ang mga artifact bago ibahagi ang mga ito.

Gamitin ang mga karagdagang pagsusuring ito para sa mga kontribusyong sinuri:

| Bahagi | Ebidensyang susuriin bukod sa matagumpay na pagpapatakbo |
|---|---|
| Mga dependency ng NLP | Suportadong bersyon ng Python, malinis na paglutas ng dependency, aktuwal na mga modelong ginamit, at anumang hindi isinamang pag-download ng mga paunang sinanay na vector. Hindi katumbas ng buong pagpapatakbo na walang pagbabago ang binago o bahagyang pagpapatakbo. |
| DQN | Mga gantimpala sa pagsasanay/at pagsusuri, bilang ng episode, seed at nasukat na runtime sa CPU. Huwag ipagpalagay na nagtagpo ang modelo dahil lang walang naganap na exception. |
| NER | Pare-parehong paghawak sa mga di-wastong/o naulilang BIO tag sa pagitan ng entity decoder at pagsusuri; isang maliit at tahasang halimbawa kasama ang mga score sa antas ng entity mula sa mga hindi ginamit sa pagsasanay. |
| Lightning | Aktuwal na mga pagtawag sa training, validation at test loop; output ng logger/at pag-plot. `trainer.fit(...)` Hindi nito sinusubok ang test loop. |
| Gensim | Mga artikulong puro hindi kilalang salita, walang laman na batching at magkakahiwalay na paunang embedding para sa bawat paghahambing. |

Itinatala ng runner ang nangyari; hindi nito awtomatikong pinatutunayan ang mga
pang-agham na pagsusuring ito o ipinahahayag na ligtas ang mga hindi suportadong kumbinasyon ng package.

## Subukan ang harness

Nagpapatakbo ang mga pagsusuri ng runner ng maliliit na ginawang notebook sa mga pansamantalang Git repository.
Naglo-load ang mga karagdagang pagsusuri sa lohika ng aralin ng mga aktuwal na depinisyon mula sa mga notebook ng panimula sa
PyTorch at genetic algorithms, gamit ang magagaan na pamalit sa tensor
kung kinakailangan. Kailangan ng mga ito ang mga dependency ng harness, ngunit hindi ng mga ML package,
dataset o pag-download ng modelo.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Sinasaklaw ng mga pagsusuri ang pagpapanatili ng source at pagpili ng/gumaganang direktoryo ng interpreter,
mga bagong kernel, nakikitang pagkabigo at timeout ng cell, nawawalang notebook, tahasang
pag-uulat ng smoke test, mga salungatan ng dependency at mga hindi isinamang path.
Sinasaklaw ng mga pagsusuri sa aralin ang mga update sa gradient ng parameter,/backtracking ng N-queens at
output ng mga modelo ng segmentation ng PyTorch. Para sa huli, binabasa nila ang source ng
notebook at tinitingnan kung nagbabalik ang mga modelo ng mga hilaw na score, gaya ng inaasahan ng loss at
threshold ng mask. Hindi pinatutunayan ng mga ito na aktuwal na tumatakbo ang PyTorch o na nagtatagpo
ang pagsasanay.

Nangangailangan din ang mga regression test ng NLP helper at NER ng NumPy mula sa mga dependency ng aralin,
ngunit hindi ng PyTorch, TensorFlow, mga dataset o pag-download ng modelo:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Nilo-load ng mga ito ang aktuwal na helper function at mga cell ng paghahanda/at pagsusuri
ng notebook. Sinusuri ng magagaan na pamalit sa framework ang mga loss na tinitimbang ayon sa sample, mga hindi kilalang
token, paghahati ng mga pangungusap para sa held-out set at mga padding mask; hiwalay na hakbang sa pagpapatunay pa rin ang buong pagpapatakbo ng framework.
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->