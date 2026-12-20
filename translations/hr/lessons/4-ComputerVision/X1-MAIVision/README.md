# Neobavezno: Generiranje i uređivanje slika pomoću MAI modela za slike

> **Status: testirano uživo na jednom modelu, uz ograničenja.** Dana 2026-12-11 `generate` i `edit` operacije, prijava putem Microsoft Entra ID-ja, provjere veličine, proračun za slike i poruke o pogreškama za pogrešan naziv implementacije i previše zahtjeva (429) testirani su na privatnoj testnoj implementaciji jednog MAI modela za slike. Prijava pomoću API ključa, pogreške filtra sadržaja, preusmjeravanja, JPEG i uređivanje više slika te veličine veće od 1,048,576 piksela nisu **testirani** uživo (samo su neki testirani na lokalnom lažnom poslužitelju). Taj testni model povlači se 2027-05-01, pa ne ispunjava šestomjesečno pravilo ovog tečaja; u ovoj se vježbi ne navodi zadani model niti se preporučuje neki model. Pogledajte [Prije početka](#before-you-start).

Ovo je **neobavezna** vježba u oblaku. Ostatak lekcija o viziji izvodi se na vašem računalu. Ova vježba poziva model koji se nalazi u oblaku, pa su potrebni Azure račun i implementirani model, a svaka slika se naplaćuje.

## Što ćete naučiti

- Kako zatražiti od modela za slike da **generira** sliku na temelju teksta.
- Kako zatražiti da **uredi** sliku koju mu zadate.
- Kako održati vježbu kratkom i jeftinom pomoću ugrađenog proračuna za slike.
- Kako odgovorno upotrebljavati generirane slike.

## Što MAI modeli za slike mogu, a što ne mogu

MAI modeli za slike primaju **tekst i slike, a kao izlaz daju sliku**. Stvaraju i uređuju slike.

Oni **ne** gledaju sliku i govore vam što je na njoj. Prema stranicama Microsoft Learn koje smo provjerili 2026-12-11, nijedan MAI model ne obavlja klasifikaciju slika, detekciju objekata ni segmentaciju. Zato lekcije o klasifikaciji, detekciji i segmentaciji u ovom odjeljku ostaju nepromijenjene. Svrha je tih lekcija naučiti kako ti modeli funkcioniraju.

## Prije početka

### Najprije provjerite životni ciklus modela

Dostupnost modela brzo se mijenja. Dana **2026-12-11** pronašli smo sljedeće:

| Obitelj modela | Što navodi Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Pretpregled, **povučeni 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Na rasporedu povlačenja navedeni su kao općenito dostupni [rasporedu povlačenja](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) uz povlačenje **2027-05-01**. Stranica [modela](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) naziva ih pretpregledom. Learn si ovdje proturječi. |
| MAI-Image-2.7, 2.7-Flash | Pretpregled. Još nisu navedeni u rasporedu povlačenja. |

Dakle, **nijedan MAI model za slike nije istodobno bio općenito dostupan i dovoljno daleko od povlačenja** kad je ova lekcija napisana. Otvorite raspored povlačenja, odaberite model koji je još dostupan i upotrijebite njegov naziv implementacije na mjestima u ovoj lekciji gdje piše `<your-deployment-name>`. Raspored je mjerodavan izvor, a ne ova tablica.

### Trošak

Svaka slika se naplaćuje. Nismo mogli iščitati aktualnu cijenu jer (stranica cijena za Azure učitava podatke pomoću skripti). Prije početka provjerite [stranicu cijena za Azure](https://azure.microsoft.com/pricing/) . U Microsoftovu primjeru navedeno je $0.05 po slici za MAI-Image-2.5, koji je povučen, stoga se nemojte oslanjati na taj podatak.

Bilježnica upotrebljava **5 slika** i zaustavlja se na **10**. Proračun mijenjajte samo ako razumijete trošak.

### Ograničenja brzine

Novi računi mogu imati niska ograničenja. Learn navodi 6 zahtjeva u minuti za modele 2.6 na razini 1 i 2 zahtjeva u minuti za modele 2.5, a razina 0 (besplatno) iznosi 0. Ako dobijete pogrešku „previše zahtjeva” (HTTP 429, kod `RateLimitReached`), pričekajte vrijeme navedeno u zaglavlju koje usluga šalje `retry-after-ms` zaglavlju (poruka prikazuje vrijeme u sekundama) pa pokušajte ponovno. Implementacija s vrlo malim kapacitetom često vraća ovu pogrešku, čak i za uzastopne pojedinačne zahtjeve. Kod namjerno ne pokušava ponovno umjesto vas kako nikad ne biste platili skriveni ponovni pokušaj. Zahtjev koji je vratio 429 nije proizveo sliku, pa se ne uračunava u vaš proračun za slike.

Tijekom testiranja uživo uočili smo još dvije stvari: pogrešan naziv implementacije vraća HTTP 404 s kodom `DeploymentNotFound`, a uređivanje vraća PNG čija veličina nije uvijek jednaka veličini ulazne slike (ulazna slika veličine 768 x 768 vraćena je kao slika veličine 1024 x 1024), stoga provjerite veličinu rezultata umjesto da je pretpostavite.

### Što vam je potrebno

- Azure pretplata i resurs Microsoft Foundry.
- Implementirani MAI model za slike. Za implementaciju je potrebna uloga kao što je Cognitive Services Contributor.
- Dozvola za pozivanje modela. Nismo uspjeli utvrditi koja je uloga ravnine podataka potrebna u Entra ID-ju, stoga se obratite vlasniku resursa.
- Python 3 (izvanmrežni testovi pokrenuti su u verziji 3.13).

## Postavljanje

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Postavite ove varijable okruženja. Bilježnica ih čita, ali ih nikad ne ispisuje.

| Varijabla | Značenje |
|---|---|
| `MAI_ENDPOINT` | Adresa vašeg resursa, primjerice `https://<resource>.services.ai.azure.com` (bez putanje na kraju) |
| `MAI_IMAGE_DEPLOYMENT` | Naziv koji ste dodijelili implementaciji. Zadana vrijednost ne postoji. |
| `MAI_API_KEY` | Neobavezno. Ako nije postavljena, kod se prijavljuje pomoću Microsoft Entra ID-ja. |

**Dajte prednost Entra ID-ju.** Koristi vašu prijavu (primjerice nakon `az login`) i nema tajne koju bi se moglo otkriti. Ključ upotrijebite samo ako morate, čuvajte ga u varijabli okruženja i nikad ga nemojte zalijepiti u bilježnicu ni pohraniti u repozitorij.

## Pokrenite vježbu

Otvorite [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) i pokrećite ćelije jednu po jednu. Vježba će:

1. Povezati se i provjeriti vaše postavke prije slanja bilo čega.
2. Generirati sliku šalice.
3. Urediti tu sliku.
4. Nacrtati grubu skicu pomoću Pillow-a i pretvoriti je u sliku.
5. Usporediti neodređeni upit s konkretnim.
6. Prikazati koliko vam je proračuna preostalo.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) je mali klijent čiji kod možete pročitati. Provjerava veličine slika **prije** slanja: svaka stranica mora imati najmanje 768 piksela, a ukupna veličina prema zadanim postavkama ne smije prelaziti 1,048,576 piksela (najstrože dokumentirano ograničenje, pa radi svugdje). Neki modeli dopuštaju veće slike; na kartici modela MAI Image 2.7 navedena je vrijednost 4,194,304. Možete proslijediti veće slike `Limits` ako ih vaš model podržava.

Za pokretanje izvanmrežnih testova (Azure nije potreban):

```bash
python -m unittest discover -s tests -v
```

## Odgovorno upotrebljavajte slike

Modeli za slike i dalje mogu stvarati štetne ili nepravedne slike, čak i uz Microsoftove sigurnosne filtre. Learn navodi nasilje, seksualni sadržaj, javne osobe i zaštitne znakove kao područja rizika.

- **Nemojte** generirati ni uređivati slike stvarnih osoba bez njihova pristanka ili s ciljem oponašanja neke osobe.
- **Nemojte** uređivati fotografije djece. Fotorealističko uređivanje maloljetnika blokirano je prema zadanim postavkama.
- **Nemojte** upotrebljavati osjetljive osobne podatke kao upite ili ulazne slike.
- Generirane osobe mogu odražavati pristranost u podacima za učenje. Pregledajte cijeli skup, a ne samo jednu sliku.
- **Navedite da je slika generirana umjetnom inteligencijom** kad je dijelite. U članku koji smo pročitali nismo pronašli opis ugrađenih podataka o podrijetlu ili vodenom žigu, stoga nemojte pretpostaviti da ih datoteka sama sadrži.

Ako filtar blokira zahtjev, kod pokreće iznimku `MAIContentFilterError`. Stvarni format pogreške nije dokumentiran, pa je kod prepoznaje prema poruci. Smatrajte to najboljom procjenom.

## Dodatna literatura

- [Implementacija i upotreba MAI modela za slike u Microsoft Foundryju](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Raspored povlačenja modela](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoftovi primjeri za AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (potražite `mai-image` mape)
- Povezane lekcije: [GAN-ovi](../10-GANs/README.md) i [višemodalne mreže](../../X-Extras/X1-MultiModal/README.md)

## Zadatak

Riješite [zadatak](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->