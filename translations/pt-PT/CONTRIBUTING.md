# Contribuir para AI for Beginners

Obrigado por ajudar novos alunos. Pode melhorar uma lição, corrigir um notebook, reparar uma ligação ou tornar uma explicação mais clara. Este guia explica como propor uma alteração e o que os revisores procuram. Os agentes de programação com IA também devem seguir [AGENTS.md](./AGENTS.md).

## Antes de começar

**Acordo de Licença de Contribuidor (CLA).** A maioria das contribuições requer um CLA, que declara que tem o direito de nos conceder — e nos concede — os direitos de utilizar a sua contribuição. Para mais informações, visite <https://cla.opensource.microsoft.com>. Quando abre um pull request, um bot verifica se precisa de assinar e indica-lhe o que deve fazer. Só precisa de assinar uma vez para todos os repositórios que utilizam o Microsoft CLA.

**Código de Conduta.** Este projeto segue o [Microsoft Open Source Code of Conduct](./CODE_OF_CONDUCT.md). Envie dúvidas ou preocupações para [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Perguntas e ajuda.** Consulte [SUPPORT.md](./SUPPORT.md). Comunique uma vulnerabilidade de segurança em privado, conforme descrito em [SECURITY.md](./SECURITY.md) . Não abra uma issue pública para esse efeito.

## As traduções são geradas automaticamente

> **Não edite ficheiros traduzidos.** Todas as traduções são concluídas automaticamente pelo [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) a partir da versão inglesa. Não são aceites alterações manuais às traduções, e o tradutor substitui-as.

- Não adicione, edite, mude o nome nem elimine nada em `translations/`, `translated_images/` ou qualquer outra pasta com o nome `translations`.
- Para corrigir um erro que aparece em todos os idiomas, corrija o ficheiro inglês neste repositório. As traduções são atualizadas automaticamente.
- Para comunicar um problema num idioma, como uma formulação incorreta, formatação danificada ou texto por traduzir, ou para pedir um novo idioma, abra uma issue em [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Um pull request que altere ficheiros traduzidos será fechado com uma referência a esta secção.

Pode encontrar mais informações em [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## O que pode contribuir

Boas contribuições:

- Corrija erros ortográficos e gramaticais, bem como ligações danificadas ou alteradas.
- Repare código que deixou de funcionar devido a alterações numa biblioteca, à descontinuação de um modelo ou à mudança de localização de um conjunto de dados.
- Explique um conceito com maior clareza ou adicione texto alternativo, texto descritivo às ligações e legendas.
- Escolha um tema da lista «Looking for Contributions» em [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Abra uma issue e aguarde a resposta de um responsável pela manutenção antes de começar uma nova lição ou projeto, adicionar uma dependência ou ferramenta, alterar o site, o processo de compilação ou o CI, ou reescrever várias lições.

## Orientações

### Mantenha a alteração pequena e explique o motivo

Faça uma alteração lógica por pull request. Indique o que mudou e porquê («a ligação devolvia um erro 404», «o notebook falhou na versão atual do Keras»). Os revisores leem primeiro a descrição. Inclua uma ligação à issue relacionada.

### Garanta que o código é executado

Execute cada notebook ou script que alterar, do início ao fim, num ambiente novo, e indique no pull request o que executou. Utilize Python 3.11 ou 3.12 (consulte [troubleshoot.md](./troubleshoot.md)). Identifique cada verificação `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` ou `NOT RUN`, indique o comando e o ambiente, e não apresente uma execução de teste rápido como se fosse uma execução completa. [AGENTS.md](./AGENTS.md) define as identificações e [etc/notebook-tests](./etc/notebook-tests/README.md) pode executar um notebook e guardar os resultados como prova.

### Utilize modelos atuais e suportados

Nenhum modelo que uma amostra, exercício ou laboratório peça aos alunos para utilizar pode estar obsoleto, descontinuado, ser legado ou estar em pré-visualização. Idealmente, deve ter pelo menos seis meses de disponibilidade anunciada.

Se encontrar um modelo obsoleto, substitua-o. Em seguida, volte a executar e corrija todas as amostras de código e exercícios que o utilizavam, e atualize o texto, os resultados, as capturas de ecrã e as perguntas do questionário que o mencionem. Execute a [verificação preliminar do modelo](./etc/model-preflight/README.md) e inclua o respetivo registo no pull request. As menções históricas, como «GPT-3 surgiu em 2020», mantêm os nomes originais. As regras completas estão em [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Fixe e sincronize as dependências

Fixe as versões exatas dos pacotes nos repositórios públicos (PyPI e npm). Mantenha `requirements.txt` e `.devcontainer/requirements.txt` idênticos. O Binder tem o seu próprio `binder/requirements.txt`. Explique qualquer nova dependência no pull request e nunca submeta credenciais nem URLs de origens privadas de pacotes.

### Questionários

Edite o código-fonte do questionário em inglês, `etc/quiz-src/questions-en.txt`. Não edite o JSON gerado em `etc/quiz-app/src/assets/translations/`. Indique no pull request que o código-fonte do questionário foi alterado, para que um responsável pela manutenção possa voltar a gerar o JSON. Antes de alterar a aplicação do questionário, execute `npm run lint` em `etc/quiz-app`.

### Ligações, imagens e acessibilidade

Utilize ligações relativas dentro do repositório e texto descritivo nas ligações. Verifique se todas as ligações que adicionar ou mantiver continuam a funcionar. Adicione a cada imagem um texto alternativo que descreva o que mostra.

### Sem segredos nem dados pessoais

Não submeta chaves, tokens, pontos finais, dados pessoais nem URLs de origens privadas de pacotes, e verifique também se os resultados dos notebooks não os contêm.

## Lista de verificação do pull request

O [modelo de pull request](./.github/PULL_REQUEST_TEMPLATE.md) contém a mesma lista.

- [ ] Uma alteração lógica, com o motivo explicado na descrição.
- [ ] Apenas ficheiros em inglês. Nenhuma alteração em `translations/`, `translated_images/` ou qualquer outra pasta com o nome `translations`.
- [ ] Executei todos os notebooks ou scripts que alterei e indiquei o que foi e o que não foi executado.
- [ ] Todos os modelos nas amostras alteradas são atuais. Se substituí algum, voltei a executar tudo o que o utilizava e anexei o registo da verificação preliminar.
- [ ] As ligações funcionam e as imagens têm texto alternativo.
- [ ] As dependências estão fixadas e os dois ficheiros de requisitos coincidem.
- [ ] Sem segredos, pontos finais nem dados pessoais.
- [ ] Adicionei uma linha a [changelog.md](./changelog.md) se os alunos forem notar a alteração.

## Âmbito editorial e produtos de terceiros

Este curso ensina ideias, não produtos. Uma lição menciona uma ferramenta, biblioteca, modelo ou serviço quando isso ajuda os alunos a compreender um conceito ou a concluir um exercício, e inclui uma ligação à documentação oficial. Os pull requests que promovam um produto, serviço, curso, boletim informativo ou projeto pessoal de que a lição não necessite estão fora do âmbito, a menos que um responsável pela manutenção tenha concordado com isso previamente numa issue. Não adicione ligações de afiliados nem de rastreamento.

## Revisão e verificações automatizadas

Um responsável pela manutenção revê todos os pull requests. As verificações automatizadas incluem o CodeQL, uma análise de segurança dos notebooks e testes de segurança e do browser para a aplicação do questionário. O Dependabot propõe atualizações de dependências. As alterações em `.github/`, e em `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` e `CODE_OF_CONDUCT.md`, requerem sempre a revisão de um responsável pela manutenção.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->