# Translations

All translations of AI for Beginners are completed automatically by [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) from the English source. People do not translate lessons by hand in this repository.

## Please do not make manual changes

Do not create, edit, rename, move or delete files in these places:

- `translations/` and `translated_images/` at the repository root.
- Any other folder named `translations`, including `etc/quiz-app/src/assets/translations/`. That folder also holds the generated quiz data for English.
- Any file whose name carries a language code, such as `README.ja.md`.

The translator regenerates these files from the English source, so a manual edit is overwritten and the languages drift apart. A pull request that changes them is closed with a pointer to this page.

## What to do instead

| You found | What to do |
|---|---|
| A mistake in an English lesson, notebook, assignment or quiz question | Fix the English source in a pull request here. The translations follow automatically. See [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Wrong or unnatural wording, broken formatting or untranslated text in one language | Open an issue in [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) and use the **Translation feedback** form. |
| A request for a new language | Open an issue in Azure/co-op-translator and use the **Language support request** form. The [supported languages](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) are listed there. |
| A quiz in the quiz app looks wrong or out of date | Edit the English source `etc/quiz-src/questions-en.txt` and say so in the pull request, so a maintainer can regenerate the quiz data. |

## Download the course without the translations

The translations hold most of the files in this repository. To clone without them, use the sparse checkout in the "Multi-Language Support" section of the [README](../README.md).

Thank you for helping all learners, in every language.
