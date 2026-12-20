# Pag-aambag sa AI for Beginners

Salamat sa pagtulong sa mga bagong mag-aaral. Maaari kang magpahusay ng isang aralin, mag-ayos ng notebook, magkumpuni ng link o gawing mas malinaw ang paliwanag. Ipinapaliwanag ng gabay na ito kung paano magmungkahi ng pagbabago at kung ano ang hinahanap ng mga tagasuri. Dapat ding sumunod ang mga AI coding agent sa [AGENTS.md](./AGENTS.md).

## Bago ka magsimula

**Kasunduan sa Lisensya ng Contributor (CLA).** Kailangan ng CLA para sa karamihan ng mga kontribusyon. Nakasaad dito na may karapatan kang ibigay sa amin, at ibinibigay mo nga sa amin, ang mga karapatang gamitin ang iyong kontribusyon. Para sa mga detalye, bisitahin ang <https://cla.opensource.microsoft.com>. Kapag nagbukas ka ng pull request, titingnan ng bot kung kailangan mong pumirma at sasabihin nito sa iyo kung ano ang gagawin. Isang beses ka lang pipirma para sa lahat ng repository na gumagamit ng Microsoft CLA.

**Alituntunin ng Pag-uugali.** Sinusunod ng proyektong ito ang [Microsoft Open Source Code of Conduct](./CODE_OF_CONDUCT.md). Ipadala ang mga tanong o alalahanin sa [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Mga tanong at tulong.** Tingnan ang [SUPPORT.md](./SUPPORT.md). Iulat nang pribado ang kahinaan sa seguridad, gaya ng inilalarawan sa [SECURITY.md](./SECURITY.md) . Huwag magbukas ng pampublikong isyu tungkol dito.

## Awtomatikong ginagawa ang mga pagsasalin

> **Huwag i-edit ang mga isinaling file.** Awtomatikong ginagawa ang lahat ng pagsasalin ng [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) mula sa pinagmulang tekstong Ingles. Hindi tinatanggap ang mga manu-manong pagbabago sa mga pagsasalin, at papalitan ng translator ang mga ito.

- Huwag magdagdag, mag-edit, magpalit ng pangalan o magtanggal ng anuman sa `translations/`, `translated_images/` o sa anumang iba pang folder na ang pangalan ay `translations`.
- Para itama ang pagkakamaling lumilitaw sa lahat ng wika, ayusin ang Ingles na file sa repository na ito. Awtomatikong ia-update ang mga pagsasalin.
- Para mag-ulat ng problema sa isang wika, gaya ng maling pananalita, sirang pag-format o tekstong hindi naisalin, o para humiling ng bagong wika, magbukas ng isyu sa [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Isasara ang pull request na nagbabago ng mga isinaling file at ituturo sa bahaging ito.

May higit pang detalye sa [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Mga maaaring iambag

Mahuhusay na kontribusyon ang:

- Pagwawasto ng mga typo, gramatika, at mga sirang link o link na nailipat.
- Pagkukumpuni ng code na hindi na gumagana dahil nagbago ang isang library, itinigil ang isang modelo o inilipat ang isang dataset.
- Pagpapalinaw ng isang konsepto, o pagdaragdag ng alt text, mapaglarawang teksto ng link at mga caption.
- Pumili ng paksang nasa listahang "Looking for Contributions" sa [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Magbukas muna ng isyu at hintaying sumagot ang isang maintainer bago magsimula sa bagong aralin o proyekto, bagong dependency o tool, pagbabago sa site, build o CI, o muling pagsulat na sumasaklaw sa ilang aralin.

## Mga alituntunin

### Panatilihing maliit at ipaliwanag kung bakit

Gumawa ng isang lohikal na pagbabago sa bawat pull request. Sabihin kung ano ang nagbago at kung bakit ("nagbalik ng 404 ang link", "bumagsak ang notebook sa kasalukuyang Keras"). Binabasa muna ng mga tagasuri ang paglalarawan. I-link ang kaugnay na isyu.

### Tiyaking gumagana ang code

Patakbuhin mula simula hanggang dulo ang bawat notebook o script na babaguhin mo, sa isang bagong environment, at sabihin sa pull request kung ano ang pinatakbo mo. Gumamit ng Python 3.11 o 3.12 (tingnan ang [troubleshoot.md](./troubleshoot.md)). Lagyan ng label ang bawat pagsusuri `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` o `NOT RUN`, at tukuyin ang command at environment. Huwag ipakita ang smoke run na para bang kumpletong run ito. [AGENTS.md](./AGENTS.md) nagtatakda ng mga label, at [etc/notebook-tests](./etc/notebook-tests/README.md) ay makapagpapatakbo ng notebook at makapagtatabi ng ebidensiya.

### Gumamit ng kasalukuyan at sinusuportahang mga modelo

Hindi dapat deprecated, retired, legacy o nasa preview ang anumang modelong ipinagagamit sa mag-aaral ng isang halimbawa, ehersisyo o lab. Hangga't maaari, dapat ay may hindi bababa sa anim na buwan pang natitirang pampublikong availability nito.

Kung makakita ka ng deprecated na modelo, palitan ito. Pagkatapos, muling patakbuhin at ayusin ang bawat code sample at ehersisyong gumamit nito, at i-update ang teksto, output, screenshot at mga tanong sa quiz na bumabanggit dito. Patakbuhin ang [model preflight](./etc/model-preflight/README.md) at ilagay ang tala nito sa pull request. Panatilihin ang orihinal na pangalan sa mga pagbanggit sa kasaysayan, gaya ng "lumitaw ang GPT-3 noong 2020". Nasa [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### I-pin at i-synchronize ang mga dependency

I-pin ang mga package sa mga eksaktong bersyon sa mga pampublikong registry (PyPI at npm). Panatilihing `requirements.txt` at `.devcontainer/requirements.txt` magkapareho. May sarili ang Binder na `binder/requirements.txt`. Ipaliwanag sa pull request ang anumang bagong dependency, at huwag kailanman mag-commit ng mga kredensyal o pribadong URL ng pinagmumulan ng package.

### Mga quiz

I-edit ang pinagmulang Ingles ng quiz, `etc/quiz-src/questions-en.txt`. Huwag i-edit ang nabuong JSON sa `etc/quiz-app/src/assets/translations/`. Sabihin sa pull request na binago ang pinagmulang quiz para magawa uli ng maintainer ang JSON. Bago baguhin ang quiz app, patakbuhin ang `npm run lint` sa `etc/quiz-app`.

### Mga link, larawan at accessibility

Gumamit ng mga relative link sa loob ng repository at mapaglarawang teksto ng link. Tiyaking gumagana pa rin ang bawat link na idaragdag o pananatilihin mo. Lagyan ng alt text ang bawat larawan na nagsasabi kung ano ang ipinapakita nito.

### Walang lihim o personal na datos

Huwag mag-commit ng mga key, token, endpoint, personal na datos o pribadong URL ng pinagmumulan ng package. Tiyakin ding wala ang mga ito sa output ng notebook.

## Checklist para sa pull request

Nasa [template ng pull request](./.github/PULL_REQUEST_TEMPLATE.md) ang kaparehong listahan.

- [ ] Isang lohikal na pagbabago, at ipinapaliwanag ng paglalarawan kung bakit.
- [ ] Mga Ingles na file lamang. Walang pagbabago sa ilalim ng `translations/`, `translated_images/` o sa anumang iba pang folder na ang pangalan ay `translations`.
- [ ] Pinatakbo ko ang bawat notebook o script na binago ko, at sinasabi ko kung ano ang tumakbo at kung ano ang hindi.
- [ ] Kasalukuyan ang bawat modelo sa binagong sample. Kung may pinalitan ako, muli kong pinatakbo ang lahat ng gumamit dito at ikinabit ang tala ng preflight.
- [ ] Gumagana ang mga link at may alt text ang mga larawan.
- [ ] Naka-pin ang mga dependency, at magkatugma ang dalawang requirements file.
- [ ] Walang lihim, endpoint o personal na datos.
- [ ] Nagdagdag ako ng linya sa [changelog.md](./changelog.md) kung mapapansin ng mga mag-aaral ang pagbabago.

## Saklaw ng editoryal na nilalaman at mga produktong third-party

Mga ideya, hindi produkto, ang itinuturo ng kursong ito. Bumabanggit ang isang aralin ng tool, library, modelo o serbisyo kapag nakatutulong ito sa mga mag-aaral na maunawaan ang isang konsepto o matapos ang isang ehersisyo, at naglalagay ito ng link sa opisyal na dokumentasyon. Hindi saklaw ng proyekto ang mga pull request na nagpo-promote ng produkto, serbisyo, kurso, newsletter o personal na proyekto na hindi kailangan ng aralin, maliban kung sumang-ayon muna rito ang isang maintainer sa isang isyu. Huwag magdagdag ng mga affiliate o tracking link.

## Pagsusuri at mga awtomatikong pagsusuri

Sinusuri ng maintainer ang bawat pull request. Kabilang sa mga awtomatikong pagsusuri ang CodeQL, pag-scan sa seguridad ng mga notebook, at mga pagsusuri sa seguridad at browser para sa quiz app. Nagmumungkahi ang Dependabot ng mga update sa dependency. Ang mga pagbabago sa ilalim ng `.github/`, at sa `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` at `CODE_OF_CONDUCT.md`, ay palaging nangangailangan ng pagsusuri ng maintainer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->