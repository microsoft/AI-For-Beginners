# Como contribuir com AI for Beginners

Agradecemos por ajudar novos alunos. Você pode aprimorar uma lição, corrigir um notebook, consertar um link ou tornar uma explicação mais clara. Este guia explica como propor uma alteração e o que os revisores procuram. Agentes de codificação com IA também devem seguir [AGENTS.md](./AGENTS.md).

## Antes de começar

**Contrato de Licença de Contribuidor (CLA).** A maioria das contribuições exige um CLA, que declara que você tem o direito de nos conceder — e de fato nos concede — os direitos de usar sua contribuição. Para saber mais, acesse <https://cla.opensource.microsoft.com>. Ao abrir uma solicitação de pull request, um bot verifica se você precisa assinar e informa o que fazer. Você assina uma única vez para todos os repositórios que usam o CLA da Microsoft.

**Código de Conduta.** Este projeto segue o [Código de Conduta de Código Aberto da Microsoft](./CODE_OF_CONDUCT.md). Envie dúvidas ou preocupações para [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Dúvidas e ajuda.** Consulte [SUPPORT.md](./SUPPORT.md). Denuncie vulnerabilidades de segurança em particular, conforme descrito em [SECURITY.md](./SECURITY.md) . Não abra uma issue pública para isso.

## As traduções são geradas automaticamente

> **Não edite os arquivos traduzidos.** Todas as traduções são feitas automaticamente por [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) a partir do texto-fonte em inglês. Alterações manuais nas traduções não são aceitas, e o tradutor as sobrescreve.

- Não adicione, edite, renomeie nem exclua nada em `translations/`, `translated_images/` ou em qualquer outra pasta chamada `translations`.
- Para corrigir um erro que aparece em todos os idiomas, corrija o arquivo em inglês neste repositório. As traduções serão atualizadas automaticamente.
- Para relatar um problema em um idioma, como uma redação incorreta, formatação quebrada ou texto não traduzido, ou para solicitar um novo idioma, abra uma issue em [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Uma solicitação de pull request que altere arquivos traduzidos será encerrada com um link para esta seção.

Mais detalhes estão em [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## O que contribuir

Boas contribuições:

- Corrigir erros de digitação e gramática, além de links quebrados ou que foram movidos.
- Corrigir código que deixou de funcionar porque uma biblioteca mudou, um modelo foi descontinuado ou um conjunto de dados foi movido.
- Explicar um conceito com mais clareza ou adicionar texto alternativo, texto descritivo para links e legendas.
- Trabalhar em um tópico da lista "Looking for Contributions" em [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Abra uma issue e aguarde a resposta de um mantenedor antes de começar uma nova lição ou projeto, adicionar uma dependência ou ferramenta, alterar o site, o processo de build ou a CI, ou reescrever várias lições.

## Diretrizes

### Mantenha a alteração pequena e explique o motivo

Faça uma alteração lógica por solicitação de pull request. Diga o que mudou e por quê ("o link retornou 404", "o notebook falhou na versão atual do Keras"). Os revisores leem primeiro a descrição. Inclua um link para a issue relacionada.

### Faça o código funcionar

Execute cada notebook ou script alterado do início ao fim em um ambiente limpo e informe na solicitação de pull request o que você executou. Use Python 3.11 ou 3.12 (consulte [troubleshoot.md](./troubleshoot.md)). Identifique cada verificação `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` ou `NOT RUN`, informe o comando e o ambiente e não apresente uma execução rápida de verificação como se fosse uma execução completa. [AGENTS.md](./AGENTS.md) define as identificações, e [etc/notebook-tests](./etc/notebook-tests/README.md) pode executar um notebook e salvar as evidências.

### Use modelos atuais e com suporte

Todos os modelos que uma amostra, exercício ou laboratório pedir que o aluno use devem estar sem status de descontinuação, aposentados, legados ou em versão prévia. O ideal é que ainda tenham pelo menos seis meses de disponibilidade anunciada.

Se encontrar um modelo descontinuado, substitua-o. Em seguida, execute novamente e corrija cada exemplo de código e exercício que o utilizava, e atualize o texto, as saídas, as capturas de tela e as perguntas do questionário que o mencionam. Execute a [pré-verificação do modelo](./etc/model-preflight/README.md) e cole o registro dela na solicitação de pull request. Menções históricas, como "GPT-3 surgiu em 2020", mantêm os nomes originais. As regras completas estão em [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Fixe e sincronize as dependências

Fixe os pacotes em versões exatas nos registros públicos (PyPI e npm). Mantenha `requirements.txt` e `.devcontainer/requirements.txt` idênticos. O Binder tem seu próprio `binder/requirements.txt`. Explique qualquer nova dependência na solicitação de pull request e nunca faça commit de credenciais ou URLs de fontes privadas de pacotes.

### Questionários

Edite o código-fonte do questionário em inglês, `etc/quiz-src/questions-en.txt`. Não edite o JSON gerado em `etc/quiz-app/src/assets/translations/`. Informe na solicitação de pull request que o código-fonte do questionário foi alterado, para que um mantenedor possa gerar o JSON novamente. Antes de alterar o aplicativo do questionário, execute `npm run lint` em `etc/quiz-app`.

### Links, imagens e acessibilidade

Use links relativos dentro do repositório e textos descritivos para os links. Verifique se todos os links que você adicionar ou mantiver continuam funcionando. Adicione a cada imagem um texto alternativo que descreva o que ela mostra.

### Nenhum segredo ou dado pessoal

Não faça commit de chaves, tokens, endpoints, dados pessoais ou URLs de fontes privadas de pacotes, e verifique também se as saídas dos notebooks não contêm esses dados.

## Lista de verificação da solicitação de pull request

O [modelo de solicitação de pull request](./.github/PULL_REQUEST_TEMPLATE.md) contém a mesma lista.

- [ ] Uma alteração lógica, com o motivo explicado na descrição.
- [ ] Somente arquivos em inglês. Nenhuma alteração em `translations/`, `translated_images/` ou em qualquer outra pasta chamada `translations`.
- [ ] Executei todos os notebooks ou scripts que alterei e informei o que foi executado e o que não foi.
- [ ] Todos os modelos nas amostras alteradas são atuais. Quando substituí um modelo, executei novamente tudo o que o utilizava e anexei o registro da pré-verificação.
- [ ] Os links funcionam e as imagens têm texto alternativo.
- [ ] As dependências estão fixadas, e os dois arquivos de requisitos correspondem.
- [ ] Nenhum segredo, endpoint ou dado pessoal.
- [ ] Adicionei uma linha a [changelog.md](./changelog.md) se os alunos perceberem a alteração.

## Escopo editorial e produtos de terceiros

Este curso ensina ideias, não produtos. Uma lição menciona uma ferramenta, biblioteca, modelo ou serviço quando isso ajuda os alunos a entender um conceito ou concluir um exercício, e inclui um link para a documentação oficial. Solicitações de pull request que promovam um produto, serviço, curso, boletim informativo ou projeto pessoal desnecessário para a lição estão fora do escopo, a menos que um mantenedor tenha concordado com isso primeiro em uma issue. Não adicione links de afiliados nem links de rastreamento.

## Revisão e verificações automatizadas

Um mantenedor revisa cada solicitação de pull request. As verificações automatizadas incluem o CodeQL, uma verificação de segurança dos notebooks e testes de segurança e de navegador para o aplicativo do questionário. O Dependabot propõe atualizações de dependências. Alterações em `.github/`, e em `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` e `CODE_OF_CONDUCT.md`, sempre precisam da revisão de um mantenedor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->