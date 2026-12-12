## What does this change, and why?

<!-- Make one logical change per pull request. Link the issue it relates to. Write "Relates to #123" unless the change fully resolves the issue. -->

## Lessons and files affected

<!-- For example: lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb -->

## How did you check it?

<!-- Label each check EXECUTED-FULL, EXECUTED-SMOKE, STATIC-ONLY or NOT RUN. Give the command, the operating system, the Python version and the versions of the key packages. Say what you did not run. -->

## Models

<!-- If a changed sample, exercise or lab uses a model, list it with its exact version, the provider's lifecycle source, the date you checked, and the preflight record from etc/model-preflight. If you replaced a deprecated model, list every sample and exercise you re-ran. Write "No models" if none apply. -->

## Checklist

- [ ] One logical change, and the description says why.
- [ ] English files only. I did not change `translations/`, `translated_images/` or any other folder named `translations`. Translations are generated automatically by [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator), and feedback about a language goes to [its issues](https://github.com/Azure/co-op-translator/issues/new/choose).
- [ ] I ran every notebook or script I changed, and I said above what ran and what did not.
- [ ] Every model in a changed sample is current: not deprecated, retired, legacy or in preview, and ideally available for at least six months. Where I replaced a model, I re-ran and fixed every sample and exercise that used it.
- [ ] Links work and images have alt text.
- [ ] Dependencies are pinned, and `requirements.txt` and `.devcontainer/requirements.txt` match.
- [ ] No secrets, endpoints, personal data or private package-source URLs.
- [ ] If I changed `etc/quiz-src/questions-en.txt`, I said so, so a maintainer can regenerate the quiz data.
- [ ] I added a line to `changelog.md` if learners will notice the change.
