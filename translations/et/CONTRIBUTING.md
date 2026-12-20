# AI for Beginnersi panustamine

Täname, et aitate uusi õppijaid. Saate õppetundi täiendada, märkmikku parandada, katkise lingi korda teha või selgitust arusaadavamaks muuta. See juhend selgitab, kuidas muudatust esitada ja millele ülevaatajad tähelepanu pööravad. AI-koodiagendid peaksid järgima ka [AGENTS.md](./AGENTS.md).

## Enne alustamist

**Kaasautori litsentsileping (CLA).** Enamiku panuste puhul on vaja CLA-d, millega kinnitate, et teil on õigus anda meile oma panuse kasutamise õigused ja et annate need meile. Lisateavet leiate lehelt <https://cla.opensource.microsoft.com>. Pull requesti avamisel kontrollib robot, kas peate lepingu allkirjastama, ja ütleb, mida teha. Allkirjastate lepingu üks kord kõigi Microsofti CLA-d kasutavate hoidlate jaoks.

**Käitumiskoodeks.** See projekt järgib [Microsoft Open Source Code of Conduct](./CODE_OF_CONDUCT.md). Küsimuste või murede korral kirjutage aadressile [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Küsimused ja abi.** Vaadake faili [SUPPORT.md](./SUPPORT.md). Teatage turbenõrkusest privaatselt, nagu kirjeldatakse failis [SECURITY.md](./SECURITY.md) . Ärge avage selle kohta avalikku probleemi.

## Tõlked luuakse automaatselt

> **Ärge muutke tõlgitud faile.** Kõik tõlked valmivad automaatselt tööriista abil [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) ingliskeelsest lähtetekstist. Tõlgete käsitsi muutmine pole lubatud ja tõlketööriist kirjutab need üle.

- Ärge lisage, muutke, nimetage ümber ega kustutage midagi kaustas `translations/`, `translated_images/` ega üheski muus samanimelises kaustas `translations`.
- Kui soovite parandada kõigis keeltes esinevat viga, parandage selle hoidla ingliskeelset faili. Tõlkeid värskendatakse automaatselt.
- Ühes keeles esinevast probleemist, näiteks valest sõnastusest, katkisest vormingust või tõlkimata tekstist teatamiseks või uue keele soovimiseks avage probleem hoidlas [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Tõlgitud faile muutva pull requesti sulgemisel viidatakse sellele jaotisele.

Lisateavet leiate failist [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Millele panustada

Head panused:

- Parandage kirjavead ja grammatikavead ning katkised või teisaldatud lingid.
- Parandage kood, mis enam ei tööta, sest teek on muutunud, mudeli kasutus on lõpetatud või andmestik on teisaldatud.
- Selgitage mõistet arusaadavamalt või lisage alternatiivtekst, kirjeldav lingitekst ja allkirjad.
- Võtke käsile teema loendist „Looking for Contributions“ failis [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Enne uue õppetunni või projekti, uue sõltuvuse või tööriista, saidi, järgu või CI muudatuse või mitut õppetundi hõlmava ümberkirjutamise alustamist avage probleem ja oodake hooldaja vastust.

## Juhised

### Hoidke muudatus väike ja selgitage selle põhjust

Tehke igas pull requestis üks loogiline muudatus. Kirjeldage, mida ja miks muutsite („link tagastas 404“, „märkmik ei töötanud praeguse Kerasiga“). Ülevaatajad loevad kõigepealt kirjeldust. Lisage link seotud probleemile.

### Veenduge, et kood töötab

Käivitage iga muudetud märkmik või skript värskes keskkonnas algusest lõpuni ning kirjutage pull requesti, mida käivitasite. Kasutage Python 3.11 või 3.12 (vt [troubleshoot.md](./troubleshoot.md)). Märgistage iga kontroll `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` või `NOT RUN`, nimetage käsk ja keskkond ning ärge esitage proovikäivitust täieliku käivitusena. [AGENTS.md](./AGENTS.md) määratleb märgistused ning [etc/notebook-tests](./etc/notebook-tests/README.md) saab märkmiku käivitada ja tõendid salvestada.

### Kasutage ajakohaseid ja toetatud mudeleid

Ükski mudel, mida näidis, harjutus või labor palub õppijal kasutada, ei tohi olla aegunud, kasutuselt kõrvaldatud, pärandmudel ega eelvaates. Ideaalis peaks avaldatud saadavusaega olema jäänud vähemalt kuus kuud.

Kui leiate aegunud mudeli, asendage see. Seejärel käivitage uuesti ja parandage kõik seda kasutanud koodinäited ja harjutused ning värskendage seda mainivat teksti, väljundeid, kuvatõmmiseid ja viktoriiniküsimusi. Käivitage [mudeli eelkontroll](./etc/model-preflight/README.md) ja lisage selle tulemus pull requesti. Ajaloolised mainimised, näiteks „GPT-3 ilmus 2020. aastal“, säilitavad algse nime. Täielikud reeglid leiate failist [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Kinnitage sõltuvuste versioonid ja hoidke need sünkroonis

Kinnitage pakettide täpsed versioonid avalikes registrites (PyPI ja npm)Hoidke `requirements.txt` ja `.devcontainer/requirements.txt` identsena. Binderil on oma `binder/requirements.txt`. Selgitage pull requestis kõiki uusi sõltuvusi ning ärge kunagi lisage hoidlasse mandaate ega privaatsete paketiallikate URL-e.

### Viktoriinid

Muutke viktoriini ingliskeelset lähteteksti `etc/quiz-src/questions-en.txt`. Ärge muutke loodud JSON-faili kaustas `etc/quiz-app/src/assets/translations/`. Öelge pull requestis, et viktoriini lähteteksti muudeti, et hooldaja saaks JSON-faili uuesti luua. Enne viktoriinirakenduse muutmist käivitage `npm run lint` keskkonnas `etc/quiz-app`.

### Lingid, pildid ja ligipääsetavus

Kasutage hoidla sees suhtelisi linke ja kirjeldavat lingiteksti. Kontrollige, et kõik lisatud või alles jäetud lingid töötavad. Lisage igale pildile alternatiivtekst, mis kirjeldab selle sisu.

### Saladusi ega isikuandmeid

Ärge lisage hoidlasse võtmeid, tokeneid, lõpp-punkte, isikuandmeid ega privaatsete paketiallikate URL-e, ning kontrollige, et neid poleks ka märkmike väljundites.

## Pull requesti kontroll-loend

Sama loend on ka failis [pull requesti mall](./.github/PULL_REQUEST_TEMPLATE.md) .

- [ ] Üks loogiline muudatus ja kirjelduses on selgitatud, miks.
- [ ] Ainult ingliskeelsed failid. Kaustas `translations/`, `translated_images/` ega üheski muus samanimelises kaustas pole muudatusi `translations`.
- [ ] Käivitasin kõik muudetud märkmikud või skriptid ning kirjeldasin, mis käivitati ja mis mitte.
- [ ] Kõik muudetud näidetes kasutatavad mudelid on ajakohased. Asendatud mudeli korral käivitasin uuesti kõik seda kasutanud osad ja lisasin eelkontrolli tulemuse.
- [ ] Lingid töötavad ja piltidel on alternatiivtekst.
- [ ] Sõltuvuste versioonid on kinnitatud ja kaks requirements-faili ühtivad.
- [ ] Pole saladusi, lõpp-punkte ega isikuandmeid.
- [ ] Lisasin faili rea [changelog.md](./changelog.md) kui õppijad muudatust märkavad.

## Toimetuslik ulatus ja kolmandate osapoolte tooted

See kursus õpetab ideid, mitte tooteid. Õppetunnis nimetatakse tööriista, teeki, mudelit või teenust siis, kui see aitab õppijatel mõistest aru saada või harjutust teha, ning lisatakse link ametlikule dokumentatsioonile. Pull requestid, millega reklaamitakse toodet, teenust, kursust, uudiskirja või isiklikku projekti, mida õppetund ei vaja, jäävad ulatusest välja, välja arvatud juhul, kui hooldaja on nendega enne probleemi kaudu nõustunud. Ärge lisage sidus- ega jälgimislinke.

## Ülevaatus ja automaatsed kontrollid

Hooldaja vaatab iga pull requesti üle. Automaatsete kontrollide hulka kuuluvad CodeQL, märkmike turbekontroll ning viktoriinirakenduse turbe- ja brauseritestid. Dependabot teeb ettepanekuid sõltuvuste värskendamiseks. Muudatused failis `.github/`, samuti muudatused failis `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` ja `CODE_OF_CONDUCT.md`vajavad alati hooldaja ülevaatust.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->