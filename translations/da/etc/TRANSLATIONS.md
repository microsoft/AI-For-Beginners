# Oversættelser

Alle oversættelser af AI for Beginners udføres automatisk af [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) ud fra den engelske kilde. Ingen oversætter lektionerne manuelt i dette repository.

## Foretag ikke manuelle ændringer

Opret, rediger, omdøb, flyt eller slet ikke filer på disse placeringer:

- `translations/` og `translated_images/` i roden af repositoryet.
- Enhver anden mappe med navnet `translations`, herunder `etc/quiz-app/src/assets/translations/`. Denne mappe indeholder også de genererede quizdata for engelsk.
- Enhver fil, hvis navn indeholder en sprogkode, f.eks. `README.ja.md`.

Oversætteren genskaber disse filer ud fra den engelske kilde, så en manuel redigering bliver overskrevet, og sprogene kommer ud af sync. En pull request, der ændrer dem, lukkes med en henvisning til denne side.

## Hvad du kan gøre i stedet

| Du fandt | Hvad du skal gøre |
|---|---|
| En fejl i en engelsk lektion, notesbog, opgave eller quizspørgsmål | Ret den engelske kilde i en pull request her. Oversættelserne følger automatisk med. Se [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Forkert eller unaturlig formulering, ødelagt formatering eller ikke-oversat tekst på ét sprog | Opret en sag i [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) og brug formularen **Feedback om oversættelser** . |
| En anmodning om et nyt sprog | Opret en sag i Azure/co-op-translator, og brug formularen **Anmodning om sprogunderstøttelse** . De [understøttede sprog](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) er angivet der. |
| En quiz i quizappen ser forkert eller forældet ud | Rediger den engelske kilde `etc/quiz-src/questions-en.txt` og nævn det i pull requesten, så en vedligeholder kan genskabe quizdataene. |

## Download kurset uden oversættelserne

Oversættelserne udgør størstedelen af filerne i dette repository. Hvis du vil klone det uden dem, skal du bruge sparse checkout i afsnittet "Multi-Language Support" i [README](../README.md).

Tak, fordi du hjælper alle elever på alle sprog.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->