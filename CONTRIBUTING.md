# Contributing to AI for Beginners

Thank you for helping new learners. You can improve a lesson, fix a notebook, repair a link or make an explanation clearer. This guide explains how to propose a change and what reviewers look for. AI coding agents should also follow [AGENTS.md](./AGENTS.md).

## Before you start

**Contributor License Agreement (CLA).** Most contributions need a CLA that says you have the right to give us, and do give us, the rights to use your contribution. For details, visit <https://cla.opensource.microsoft.com>. When you open a pull request, a bot checks whether you need to sign and tells you what to do. You sign once for all repositories that use the Microsoft CLA.

**Code of Conduct.** This project follows the [Microsoft Open Source Code of Conduct](./CODE_OF_CONDUCT.md). Send questions or concerns to [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Questions and help.** See [SUPPORT.md](./SUPPORT.md). Report a security vulnerability privately, as [SECURITY.md](./SECURITY.md) describes. Do not open a public issue for it.

## Translations are generated automatically

> **Please do not edit translated files.** All translations are completed automatically by [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) from the English source. Manual changes to translations are not accepted, and the translator overwrites them.

- Do not add, edit, rename or delete anything in `translations/`, `translated_images/` or any other folder named `translations`.
- To fix a mistake that appears in every language, fix the English file in this repository. The translations update automatically.
- To report a problem in one language, such as wrong wording, broken formatting or untranslated text, or to ask for a new language, open an issue in [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- A pull request that changes translated files is closed with a pointer to this section.

More detail is in [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## What to contribute

Good contributions:

- Fix typos, grammar, and broken or moved links.
- Repair code that no longer runs because a library changed, a model was retired or a dataset moved.
- Explain a concept more clearly, or add alt text, descriptive link text and captions.
- Take on a topic from the "Looking for Contributions" list in [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Please open an issue and wait for a maintainer to reply before you start on a new lesson or project, a new dependency or tool, a change to the site, build or CI, or a rewrite that spans several lessons.

## Guidelines

### Keep it small and explain why

Make one logical change per pull request. Say what changed and why ("the link returned 404", "the notebook failed on the current Keras"). Reviewers read the description first. Link the issue it relates to.

### Make the code run

Run every notebook or script you change, from top to bottom, in a fresh environment, and say in the pull request what you ran. Use Python 3.11 or 3.12 (see [troubleshoot.md](./troubleshoot.md)). Label each check `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` or `NOT RUN`, name the command and the environment, and do not present a smoke run as a full run. [AGENTS.md](./AGENTS.md) defines the labels, and [etc/notebook-tests](./etc/notebook-tests/README.md) can run a notebook and save the evidence.

### Use current, supported models

Every model that a sample, exercise or lab asks a learner to use must not be deprecated, retired, legacy or in preview. Ideally it has at least six months of published availability left.

If you find a deprecated model, replace it. Then re-run and fix every code sample and exercise that used it, and update the text, outputs, screenshots and quiz questions that mention it. Run the [model preflight](./etc/model-preflight/README.md) and paste its record into the pull request. Mentions that are history, such as "GPT-3 appeared in 2020", keep their original names. The full rules are in [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Pin and sync dependencies

Pin packages to exact versions in the public registries (PyPI and npm). Keep `requirements.txt` and `.devcontainer/requirements.txt` identical. Binder has its own `binder/requirements.txt`. Explain any new dependency in the pull request, and never commit credentials or private package-source URLs.

### Quizzes

Edit the English quiz source, `etc/quiz-src/questions-en.txt`. Do not edit the generated JSON in `etc/quiz-app/src/assets/translations/`. Say in the pull request that the quiz source changed, so a maintainer can regenerate the JSON. Before you change the quiz app, run `npm run lint` in `etc/quiz-app`.

### Links, images and accessibility

Use relative links inside the repository and descriptive link text. Check that every link you add or keep still resolves. Give every image alt text that says what it shows.

### No secrets or personal data

Do not commit keys, tokens, endpoints, personal data or private package-source URLs, and check that notebook outputs do not contain them either.

## Pull request checklist

The [pull request template](./.github/PULL_REQUEST_TEMPLATE.md) has the same list.

- [ ] One logical change, and the description says why.
- [ ] English files only. No change under `translations/`, `translated_images/` or any other folder named `translations`.
- [ ] I ran every notebook or script I changed, and I say what ran and what did not.
- [ ] Every model in a changed sample is current. Where I replaced one, I re-ran everything that used it and attached the preflight record.
- [ ] Links work and images have alt text.
- [ ] Dependencies are pinned, and the two requirements files match.
- [ ] No secrets, endpoints or personal data.
- [ ] I added a line to [changelog.md](./changelog.md) if learners will notice the change.

## Editorial scope and third-party products

This course teaches ideas, not products. A lesson names a tool, library, model or service when it helps learners understand a concept or finish an exercise, and it links to the official documentation. Pull requests that promote a product, service, course, newsletter or personal project that a lesson does not need are out of scope, unless a maintainer agreed to them in an issue first. Do not add affiliate or tracking links.

## Review and automated checks

A maintainer reviews every pull request. Automated checks include CodeQL, a security scan of the notebooks, and security and browser tests for the quiz app. Dependabot proposes dependency updates. Changes under `.github/`, and to `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` and `CODE_OF_CONDUCT.md`, always need a maintainer's review.
