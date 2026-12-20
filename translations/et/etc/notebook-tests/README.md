# Märkmike taasesitatav käivitamine

See käivitaja aitab kaastöölistel näidata, millised märkmiku lahtrid tegelikult käivitati, kasutades
millist lähtekoodi versiooni ja Pythoni keskkonda. See salvestab käivitatud märkmike koopiad
ja JSON-aruande, asendamata algseid märkmikke.

Edukas käivitamine ei tõenda mudeli kvaliteeti. Vaadake üle õpieesmärgid,
hindamismeetod ja mõõdetud tulemused ning käivitamisaruanne.
Tõlkekaustad jäetakse alati välja.

## Valmistage ette eraldatud keskkond

Kasutage Pythoni versiooni, mida toetab läbivaadatav õppetund. Virtuaalne
keskkond hoiab selle paketid teistest õppetundidest ja teie süsteemi
Pythonist eraldi. Paigaldage esmalt õppetunniga ühilduvad sõltuvused ja seejärel selle kausta
käivitustööriistad.

Näiteks PowerShellis hoidla juurkaustast:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Paigaldamiseks kasutage oma organisatsiooni heakskiidetud paketiallikat või marsruutimise ümbrist.
Ärge lisage sisemiste paketikanalite URL-e ega mandaate requirements-failidesse.
Käivitaja ei paigalda pakette ega laadi PR-i koodi teie eest alla.

Käivitustööriistad ei sisalda PyTorchi, TensorFlow'd, andmestikke ega mudelite kaalusid.
Kasutage iga ühildumatu sõltuvuste kogumi jaoks eraldi keskkonda. Ärge ühendage
TensorFlow ja PyTorchi õppetundide keskkondi lihtsalt selleks, et käivitada kõik komplektid ühe
käsuga.

## Käivitage terve märkmik

Vaadake esmalt märkmiku kood üle: selle käivitamine võib alla laadida andmeid, luua faile
õppetunni kataloogis ja pääseda ligi teie keskkonnale. Käivitaja ei ole liivakast.
Iga märkmik saab uue kerneli, mis kasutab sama Pythoni käivitatavat faili, millega käivitaja käivitati,
olenemata märkmikku salvestatud kerneli nimest.

Lähtejuur võib olla see töökeskkonna koopia või eraldi koopia täpselt sellest PR-i
versioonist. Valige uus tõendite kataloog **väljaspool** seda töökoopia kataloogi:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Kasutage `--notebook` rohkem kui üks kord, et käivitada mitu märkmikku. Või valige
üks eelmääratletud komplekt:

| Komplekt | Lähtekoodi katvus | Seotud PR |
|---|---|---|
| `nlp` | Seitse NLP PyTorchi märkmikku, sealhulgas GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorchi NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightningu sissejuhatus | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensimi manused | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Need komplektid määravad teed, mitte heakskiidetud või ühendatud teostused. Valitud koopiast
puuduv märkmik põhjustab selgesõnalise tõrke, mitte ei jää vahele.
Suunake `--root` lisanduse testimisel vastavale läbivaadatud PR-i koopiale.
Hoidke käivitusskript sellel harul ja käivitage see eraldi lähtekoodi suhtes:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` on piir sekundites **lahtri kohta**, sealhulgas treeningu/allalaadimise
lahtrite jaoks. Tõrke või ajalõpu korral väljub käsk nullist erineva koodiga ja säilitab
osaliselt käivitatud märkmiku. Olemasolevaid tõendite katalooge ei kirjutata kunagi üle.
Märkmiku sildid, näiteks `skip-execution` või `raises-exception` ei peida tõrkeid.

## Kasutage proovikäivituse tulemusi ausalt

Proovikäivitus käivitab vaid mõned esimesed mittetühjad koodilahtrid. See võib kiiresti esile tuua
impordi- või seadistusvea, kuid ei tõenda, et treening,
hindamine või hilisemad harjutused toimivad.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Aruandes on kirjas `smoke_passed`, mitte kunagi `passed`, isegi kui märkmik on proovikäivituse piirangust lühem
. Täielik käivitus ei aktsepteeri kunagi `--max-cells`. Kumbki režiim ei
kirjuta mudeleid vaikselt ümber, vähenda ajastute arvu ega asenda kättesaamatuid varasid.

## Tõlgendage tõendeid

Lugege `report.json` koos käivitatud märkmikega, mis asuvad kataloogis `notebooks/`.
Aruanded sisaldavad Giti versiooni ja muudatuste lippu, lähtekoodi SHA-256 räside loendit, Pythoni
käivitatava faili/versiooni, paigaldatud pakettide versioone, soovitud juhuarvuseemet,/seadet, lahtrite arvu, kulunud aega, sõltuvuste ühilduvust ja käivitamisvigu.
lahtrite arvu, kulunud aega, sõltuvuste ühilduvust ja käivitamisvigu.

Käivitaja kustutab enne käivitamist salvestatud väljundid, nõuab, et `pip check` läbiks,
kasutab vaikimisi CPU jaoks nähtavaid CUDA seadeid ning määrab enne iga märkmikku seemne Pythonis ja kõigis paigaldatud
NumPy/ja `--device auto` säilitamaks oma
keskkonna GPU nähtavust ning `--seed` algse seemne muutmiseks. Märkmiku
kood võib neid seadeid muuta; dokumenteerige selle käitumine. Ainuüksi juhuarvuseemned ei taga
samasuguseid tulemusi eri riistvara, paketiversioonide või andmestike korral.

Taasesitatavuse tagamiseks kasutage puhast töökoopiat ja säilitage ühilduva keskkonna
spetsifikatsioon ning versioonide loend. Muudatuste lipp hoiatab, et
ainult sissekandega ei saa lähtekoodi taastoota: säilitage ka läbivaadatud paiga.
Pakettide loend sisaldab nimesid ja/versioone, mitte privaatsete registrite URL-e.
Käivitatud väljundid ja veateated võivad siiski sisaldada tundlikku teavet;
vaadake artefaktid enne jagamist üle.

Kasutage läbivaadatud kaastööde puhul järgmisi lisakontrolle:

| Valdkond | Lisaks edukale käivitamisele kontrollitavad tõendid |
|---|---|
| NLP sõltuvused | Toetatud Pythoni versioon, puhas sõltuvuste lahendamine, tegelikult kasutatud mudelid ja vahele jäetud eeltreenitud vektorite allalaadimised. Muudetud või osaline käivitus ei ole muutmata täielik käivitus. |
| DQN | Treeningu/hindamistasud, episoodide arv, seeme ja mõõdetud CPU käitusaeg. Ärge järeldage erandite puudumisest, et mudel koondub. |
| NER | Vigaste/või orvuks jäänud BIO-siltide järjepidev käsitlemine olemi dekoodris ja hindamises; väike selgesõnaline näide ning hoitavate andmete olemitaseme skoorid. |
| Lightning | Tegelikud treeningu-, valideerimis- ja testimistsükli kutsed; logija/joonistamise väljund. `trainer.fit(...)` ei käivita testimistsüklit. |
| Gensim | Ainult tundmatuid sõnu sisaldavad artiklid, tühjad partiid ja võrdluste jaoks eraldi algsed manused. |

Käivitaja salvestab toimunu; see ei kinnita automaatselt nende
teaduslike kontrollide läbimist ega kuuluta toetamata paketikooslusi ohutuks.

## Testige käivitustööriistu

Käivitaja testid käivitavad ajutistes Giti hoidlates pisikesi genereeritud märkmikke.
Täiendavad õppetunni loogika testid laadivad tegelikud definitsioonid PyTorchi
sissejuhatuse ja geneetiliste algoritmide märkmikest, kasutades vajaduse korral
kergekaalulisi tensorite asendusi. Need vajavad käivitustööriistade sõltuvusi, kuid mitte ML-pakette,
andmestikke ega mudelite allalaadimisi.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Testid hõlmavad lähtekoodi säilitamist, interpretaatori/töökataloogi valikut,
uusi kerneliinstansse, nähtavaid lahtritõrkeid ja ajalõppe, puuduvaid märkmikke, selgesõnalist
proovikäivituse aruandlust, sõltuvuskonflikte ja välistatud teid.
Õppetunni kontrollid hõlmavad parameetrite/gradientide uuendusi, N-kuningannade tagasijälitusega lahendamist ja
PyTorchi segmenteerimismudelite väljundit. Viimase puhul loetakse märkmiku lähtekoodi ja kontrollitakse, et mudelid tagastaksid toorskoorid, nagu eeldavad kadu ja
maski lävend. Need ei tõenda PyTorchi tegelikku käivitamist ega
treeningu koondumist.
treeningu koondumist.

NLP abifunktsioonide ja NER-i regressioonitestid vajavad lisaks õppetunni sõltuvustest NumPyt,
kuid mitte PyTorchi, TensorFlow'd, andmestikke ega mudelite allalaadimisi:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Need laadivad tegelikud abifunktsioonid ja märkmiku ettevalmistuse/hindamise
lahtrid. Kerged raamistike asendused kontrollivad valimikaaluga kadusid, tundmatuid
tokeneid, hoitavate lausete jaotusi ning polsterdusmaske; raamistiku täielik käivitamine
jääb eraldi valideerimissammuks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->