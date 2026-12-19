# Translations

Dem don complete all di translations of AI for Beginners automatically through [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) from di English source. Nobody dey translate lessons by hand for dis repository.

## Abeg no make manual changes

No create, edit, rename, move, or delete files for dese places:

- `translations/` and `translated_images/` for di root of di repository.
- Any oda folder wey dem name `translations`, wey include `etc/quiz-app/src/assets/translations/`. Dat folder still get di generated quiz data for English.
- Any file wey get language code for im name, like `README.ja.md`.

Di translator dey regenerate dese files from di English source, so any manual edit go get overwrite and di languages go begin differ. Dem go close any pull request wey change dem and point you to dis page.

## Wetin you fit do instead

| You find | Wetin to do |
|---|---|
| One mistake for an English lesson, notebook, assignment, or quiz question | Fix di English source with one pull request for here. Di translations go follow automatically. See [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Wrong or unnatural wording, bad formatting, or text wey no translate for one language | Open one issue for [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) and use di **Translation feedback** form. |
| One request for new language | Open one issue for Azure/co-op-translator and use di **Language support request** form. Di [languages wey dem support](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) dey listed there. |
| One quiz for di quiz app look wrong or no up to date | Edit di English source `etc/quiz-src/questions-en.txt` and mention am for di pull request, so one maintainer fit regenerate di quiz data. |

## Download di course without di translations

Di translations get most of di files for dis repository. To clone am without dem, use sparse checkout wey dey inside di "Multi-Language Support" section of di [README](../README.md).

Tank you for helping all learners, for every language.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->