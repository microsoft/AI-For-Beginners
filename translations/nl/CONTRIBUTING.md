# Bijdragen aan AI for Beginners

Bedankt dat je nieuwe cursisten helpt. Je kunt een les verbeteren, een notebook repareren, een link herstellen of een uitleg verduidelijken. In deze handleiding lees je hoe je een wijziging voorstelt en waarop reviewers letten. AI-codeeragents moeten ook de richtlijnen in [AGENTS.md](./AGENTS.md).

## Voordat je begint

**Contributor License Agreement (CLA).** Voor de meeste bijdragen is een CLA nodig. Daarin staat dat je het recht hebt om ons de rechten op je bijdrage te verlenen en dat je dat ook doet. Ga voor meer informatie naar <https://cla.opensource.microsoft.com>. Wanneer je een pull request opent, controleert een bot of je moet ondertekenen en vertelt de bot wat je moet doen. Je ondertekent dit één keer voor alle repositories die de Microsoft CLA gebruiken.

**Gedragscode.** Dit project volgt de [Microsoft Open Source Code of Conduct](./CODE_OF_CONDUCT.md). Stuur vragen of opmerkingen naar [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Vragen en hulp.** Zie [SUPPORT.md](./SUPPORT.md). Meld een beveiligingslek privé, zoals [SECURITY.md](./SECURITY.md) beschrijft. Open hiervoor geen openbare issue.

## Vertalingen worden automatisch gegenereerd

> **Bewerk vertaalde bestanden niet.** Alle vertalingen worden automatisch gemaakt door [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) op basis van de Engelse brontekst. Handmatige wijzigingen aan vertalingen worden niet geaccepteerd en worden door de vertaler overschreven.

- Voeg niets toe aan, bewerk, hernoem of verwijder niets in `translations/`, `translated_images/` of een andere map met de naam `translations`.
- Los een fout die in elke taal voorkomt op door het Engelse bestand in deze repository aan te passen. De vertalingen worden automatisch bijgewerkt.
- Open een issue in [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Een pull request waarin vertaalde bestanden worden gewijzigd, wordt gesloten met een verwijzing naar dit gedeelte.

Meer informatie vind je in [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Wat je kunt bijdragen

Goede bijdragen zijn onder meer:

- Spel- en grammaticafouten en defecte of verplaatste links herstellen.
- Code repareren die niet meer werkt doordat een bibliotheek is gewijzigd, een model is uitgefaseerd of een dataset is verplaatst.
- Een concept duidelijker uitleggen of alternatieve tekst, beschrijvende linktekst en bijschriften toevoegen.
- Een onderwerp oppakken uit de lijst 'Looking for Contributions' in [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Open een issue en wacht op een reactie van een beheerder voordat je begint aan een nieuwe les of een nieuw project, een nieuwe afhankelijkheid of tool, een wijziging aan de site, build of CI, of een herschrijving die meerdere lessen omvat.

## Richtlijnen

### Houd wijzigingen klein en leg uit waarom

Voer één logische wijziging per pull request door. Beschrijf wat er is veranderd en waarom ('de link gaf een 404-fout', 'het notebook werkte niet met de huidige Keras-versie'). Reviewers lezen eerst de beschrijving. Verwijs naar de gerelateerde issue.

### Zorg dat de code werkt

Voer elk notebook of script dat je wijzigt van begin tot eind uit in een schone omgeving en vermeld in het pull request wat je hebt uitgevoerd. Gebruik Python 3.11 of 3.12 (zie [troubleshoot.md](./troubleshoot.md)). Geef elke controle een label `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` of `NOT RUN`, vermeld de opdracht en de omgeving en doe een snelle controle niet voor als een volledige uitvoering. [AGENTS.md](./AGENTS.md) beschrijft de labels, en [etc/notebook-tests](./etc/notebook-tests/README.md) kan een notebook uitvoeren en het bewijs opslaan.

### Gebruik actuele, ondersteunde modellen

Elk model dat een cursist voor een voorbeeld, oefening of lab moet gebruiken, mag niet verouderd, uitgefaseerd, legacy of in preview zijn. Idealiter is het nog minstens zes maanden algemeen beschikbaar.

Vervang een verouderd model als je er een aantreft. Voer vervolgens alle codevoorbeelden en oefeningen uit waarin het werd gebruikt, herstel ze indien nodig en werk de tekst, uitvoer, schermafbeeldingen en quizvragen bij waarin het wordt vermeld. Voer de [model preflight](./etc/model-preflight/README.md) uit en voeg het resultaat ervan toe aan het pull request. Vermeldingen in een historische context, zoals 'GPT-3 verscheen in 2020', behouden hun oorspronkelijke namen. De volledige regels staan in [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Zet afhankelijkheden vast en houd ze gesynchroniseerd

Zet pakketten vast op exacte versies in de openbare pakketregisters (PyPI en npm). Houd `requirements.txt` en `.devcontainer/requirements.txt` gelijk. Binder heeft een eigen `binder/requirements.txt`. Licht nieuwe afhankelijkheden toe in het pull request en commit nooit inloggegevens of URL's naar privépakketbronnen.

### Quizzen

Bewerk de Engelse quizbron, `etc/quiz-src/questions-en.txt`. Bewerk de gegenereerde JSON niet in `etc/quiz-app/src/assets/translations/`. Vermeld in het pull request dat de quizbron is gewijzigd, zodat een beheerder de JSON opnieuw kan genereren. Voer het volgende uit voordat je de quiz-app wijzigt: `npm run lint` in `etc/quiz-app`.

### Links, afbeeldingen en toegankelijkheid

Gebruik relatieve links binnen de repository en beschrijvende linktekst. Controleer of elke link die je toevoegt of behoudt nog werkt. Geef elke afbeelding alternatieve tekst die beschrijft wat erop te zien is.

### Geen geheimen of persoonsgegevens

Commit geen sleutels, tokens, eindpunten, persoonsgegevens of URL's naar privépakketbronnen en controleer ook of de uitvoer van notebooks deze niet bevat.

## Checklist voor pull requests

De [pull request-sjabloon](./.github/PULL_REQUEST_TEMPLATE.md) bevat dezelfde lijst.

- [ ] Eén logische wijziging, met uitleg waarom.
- [ ] Alleen Engelse bestanden. Geen wijzigingen in `translations/`, `translated_images/` of een andere map met de naam `translations`.
- [ ] Ik heb elk notebook of script dat ik heb gewijzigd uitgevoerd en vermeld wat wel en niet is uitgevoerd.
- [ ] Alle modellen in gewijzigde voorbeelden zijn actueel. Als ik een model heb vervangen, heb ik alles waarin het werd gebruikt opnieuw uitgevoerd en het preflight-resultaat bijgevoegd.
- [ ] Links werken en afbeeldingen hebben alternatieve tekst.
- [ ] Afhankelijkheden zijn vastgezet en de twee requirements-bestanden komen overeen.
- [ ] Geen geheimen, eindpunten of persoonsgegevens.
- [ ] Ik heb een regel toegevoegd aan [changelog.md](./changelog.md) als cursisten de wijziging zullen opmerken.

## Redactionele reikwijdte en producten van derden

Deze cursus leert ideeën, geen producten. Een les noemt een tool, bibliotheek, model of service wanneer dat cursisten helpt een concept te begrijpen of een oefening af te ronden, en verwijst naar de officiële documentatie. Pull requests waarin een product, service, cursus, nieuwsbrief of persoonlijk project wordt aangeprezen dat niet nodig is voor een les, vallen buiten de reikwijdte, tenzij een beheerder daar vooraf in een issue mee heeft ingestemd. Voeg geen affiliate- of trackinglinks toe.

## Review en automatische controles

Een beheerder reviewt elk pull request. Automatische controles omvatten CodeQL, een beveiligingsscan van de notebooks en beveiligings- en browsertests voor de quiz-app. Dependabot stelt updates van afhankelijkheden voor. Wijzigingen in `.github/`, en in `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` en `CODE_OF_CONDUCT.md`, vereisen altijd een review door een beheerder.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->