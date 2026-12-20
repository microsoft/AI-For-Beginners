# How to contribute to AI for Beginners

Tanks say you dey help new learners. You fit improve lesson, fix notebook, repair link or make explanation clear pass. Dis guide dey explain how to suggest change and wetin reviewers dey check. AI coding agents too suppose follow [AGENTS.md](./AGENTS.md).

## Before you start

**Contributor License Agreement (CLA).** Most contributions need CLA wey talk say you get right to give us the rights to use your contribution, and say you dey give us those rights. For more details, visit <https://cla.opensource.microsoft.com>. When you open pull request, bot go check whether you need sign am and go tell you wetin to do. You go sign once for all repositories wey dey use Microsoft CLA.

**Code of Conduct.** Dis project dey follow [Microsoft Open Source Code of Conduct](./CODE_OF_CONDUCT.md). Send questions or concerns to [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Questions and help.** See [SUPPORT.md](./SUPPORT.md). Report security vulnerability privately, as [SECURITY.md](./SECURITY.md) talk about. No open public issue about am.

## Translations dey generate automatically

> **Abeg no edit translated files.** All translations dey complete automatically by [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) from the English source. Dem no dey accept manual changes to translations, and translator go overwrite dem.

- No add, edit, rename or delete anything inside `translations/`, `translated_images/` or any other folder wey dem name `translations`.
- If you wan fix mistake wey dey show for every language, fix the English file for dis repository. Translations go update automatically.
- If you wan report problem for one language, like wrong wording, broken formatting or text wey dem never translate, or ask for new language, open issue for [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Dem go close pull request wey change translated files and point am to dis section.

You fit find more details for [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Wetin you fit contribute

Good contributions na:

- Fix typos, grammar, and links wey don break or move.
- Fix code wey no dey run again because library don change, dem retire model or dataset don move.
- Explain concept more clearly, or add alt text, descriptive link text and captions.
- Pick topic from the "Looking for Contributions" list for [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Abeg open issue and wait make maintainer reply before you start new lesson or project, new dependency or tool, change to the site, build or CI, or rewrite wey cover plenty lessons.

## Guidelines

### Make am small and explain why

Make one logical change for each pull request. Talk wetin change and why ("the link returned 404", "the notebook failed on the current Keras"). Reviewers go first read the description. Link the issue wey e relate to.

### Make the code run

Run every notebook or script wey you change from top to bottom for fresh environment, and talk for the pull request wetin you run. Use Python 3.11 or 3.12 (see [troubleshoot.md](./troubleshoot.md)). Label every check `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` or `NOT RUN`, name the command and environment, and no present smoke run as full run. [AGENTS.md](./AGENTS.md) dey define the labels, and [etc/notebook-tests](./etc/notebook-tests/README.md) fit run notebook and save the evidence.

### Use current models wey dem still dey support

Every model wey sample, exercise or lab ask learner to use no suppose be deprecated, retired, legacy or in preview. Ideally, e suppose get at least six months of published availability remain.

If you find deprecated model, replace am. Then run am again and fix every code sample and exercise wey use am, and update the text, outputs, screenshots and quiz questions wey mention am. Run the [model preflight](./etc/model-preflight/README.md) and paste the record inside the pull request. Mentions wey talk about history, like "GPT-3 appeared in 2020", go keep their original names. You fit find all the rules inside [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Pin and sync dependencies

Pin packages to exact versions for public registries (PyPI and npm). Make sure `requirements.txt` and `.devcontainer/requirements.txt` dey match. Binder get its own `binder/requirements.txt`. Explain any new dependency for the pull request, and no ever commit credentials or private package-source URLs.

### Quizzes

Edit the English quiz source, `etc/quiz-src/questions-en.txt`. No edit the generated JSON inside `etc/quiz-app/src/assets/translations/`. Talk for the pull request say the quiz source don change, so maintainer fit generate the JSON again. Before you change the quiz app, run `npm run lint` inside `etc/quiz-app`.

### Links, images and accessibility

Use relative links inside the repository and link text wey explain where e go. Check say every link wey you add or keep still dey work. Give every image alt text wey talk wetin e show.

### No secrets or personal data

No commit keys, tokens, endpoints, personal data or private package-source URLs, and check say notebook outputs no contain dem too.

## Pull request checklist

The [pull request template](./.github/PULL_REQUEST_TEMPLATE.md) get the same list.

- [ ] One logical change, and the description talk why.
- [ ] English files only. No change inside `translations/`, `translated_images/` or any other folder wey dem name `translations`.
- [ ] I run every notebook or script wey I change, and I talk wetin run and wetin no run.
- [ ] Every model for any sample wey I change na current one. If I replace one, I run everything wey use am again and attach the preflight record.
- [ ] Links dey work and images get alt text.
- [ ] Dependencies dey pinned, and the two requirements files match.
- [ ] No secrets, endpoints or personal data.
- [ ] I add one line to [changelog.md](./changelog.md) if learners go notice the change.

## Editorial scope and third-party products

Dis course dey teach ideas, no be products. Lesson go mention tool, library, model or service when e go help learners understand concept or finish exercise, and e go link to the official documentation. Pull requests wey dey promote product, service, course, newsletter or personal project wey lesson no need no dey within scope, unless maintainer don agree to am first inside issue. No add affiliate or tracking links.

## Review and automated checks

Maintainer dey review every pull request. Automated checks include CodeQL, security scan of the notebooks, and security and browser tests for the quiz app. Dependabot dey suggest dependency updates. Changes inside `.github/`, and to `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` and `CODE_OF_CONDUCT.md`, always need make maintainer review am.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->