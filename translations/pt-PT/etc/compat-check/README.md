# Verificador de compatibilidade com Python

Utilize esta pasta para responder a uma pergunta antes de alterar uma versão de Python
no curso: **é possível instalar a partir de wheels todos os ficheiros de requisitos de uma via
nessa versão de Python?**

O verificador consulta o resolvedor do pip. Nunca instala pacotes, nunca compila
nada a partir do código-fonte e nunca executa código de notebooks. Assim, um portátil com uma única versão de Python
pode avaliar Python 3.11, 3.12, 3.13, 3.14 e 3.15 no Windows e no
Linux. O Python de destino é apenas um número comunicado ao pip.

> **Rascunho para revisão pelos responsáveis.** Nada nesta pasta é executado em CI. O
> workflow em `ci-draft/` é mantido fora de `.github/` intencionalmente.

## Conteúdo desta pasta

| Caminho | Finalidade |
|---|---|
| `check_lane.py` | O verificador. Utiliza apenas a biblioteca padrão de Python. |
| `lanes.json` | Definições de vias, conjuntos de requisitos, plataformas e lista de falhas esperadas. |
| `fixtures/` | Execuções registadas do resolvedor, para que os testes e `--from-fixtures` funcionem offline. |
| `tests/` | Testes unitários offline. Nunca iniciam o pip. |
| `ci-draft/lane-checks.yml` | Rascunho de workflow do GitHub Actions, inativo. |

## Executar uma via

1. Na raiz do repositório, crie um pequeno ambiente para o verificador. Utilize
   Python 3.10 ou mais recente: os testes unitários passam nas versões 3.10, 3.11, 3.12, 3.13, 3.14
   e 3.15, e as versões anteriores não foram testadas. A versão de Python da via não precisa
   de estar instalada.

   ```powershell
   python -m venv .venv-compat
   ```

   No Linux ou macOS, utilize `python3 -m venv .venv-compat`, e execute
   `./.venv-compat/bin/python` onde quer que os comandos abaixo indiquem
   `.\.venv-compat\Scripts\python.exe`. O verificador precisa da opção `--report`
   do pip e foi testado apenas com o pip 26.1 e 26.3, pelo que deve utilizar o pip 26 ou mais recente.

2. Verifique uma via ou todas elas:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Leia a linha de estado de cada ficheiro de requisitos (consulte a tabela abaixo). O
   código de saída é `0` quando todos os ficheiros são resolvidos ou são falhas esperadas, `1`
   quando a verificação de uma via falhou, e `2` quando existe um problema com a ferramenta,
   o índice ou `lanes.json`. Um `2` não constitui evidência sobre a via: volte a executá-la.

O pip lê o índice de pacotes a partir da **sua própria configuração do pip**. O verificador
não aceita uma opção de índice, nunca apresenta o endereço do índice e nunca
o escreve num ficheiro. Não adicione endereços de índices, tokens ou credenciais a nenhum
ficheiro nesta pasta.

## Interpretar o resultado

| Estado | Significado |
|---|---|
| `RESOLVES` | O pip encontrou uma wheel para cada pacote nesta versão de Python e plataforma. |
| `NO WHEEL FOR <platform>` | Pelo menos um requisito não tem uma wheel instalável. As linhas de bloqueio indicam o pacote, a versão e o motivo (por exemplo `Requires-Python`, ausência de wheel para esta etiqueta ou existência apenas de uma versão candidata). |
| `CONFLICT` | Todos os pacotes têm uma wheel, mas as versões fixadas não podem ser todas satisfeitas em conjunto. Os pacotes em conflito são identificados. |
| `EXPECTED-FAIL` | O conjunto falha conforme `lanes.json` indica que deve falhar, e o motivo é apresentado. |
| `UNEXPECTED-PASS` | Um conjunto listado como falha esperada é agora resolvido. Remova-o de `expected_fail` e celebre. |
| `ERROR` | A ferramenta ou o índice teve um problema (tempo limite excedido, erro HTTP). Volte a executar. |

A tabela de pacotes lista cada pacote resolvido com a respetiva versão e etiqueta da wheel.
Um `*` assinala um pacote indicado no ficheiro de requisitos. Os restantes foram
incluídos como dependências.

Um bloqueio assinalado com `(needed by <package>)` é uma dependência que o pip encontrou através de
outro pacote. A nota do pip sobre versões ignoradas não identifica o projeto a que
cada versão pertence, pelo que o verificador não utiliza essa nota para esse tipo de bloqueio,
nem para qualquer bloqueio encontrado numa execução com vários requisitos. Indica
`no-wheel` a menos que o próprio pip diga que o pacote precisa de uma versão diferente de
Python. O verificador utiliza a nota apenas quando consulta o pip sobre um único requisito
isoladamente. É por isso que `--no-diagnose`, que ignora essas execuções de requisitos individuais,
apresenta um pacote cuja versão mais recente precisa de outra versão de Python como `no-wheel`.

Para obter uma visão completa de uma versão de Python, verifique diretamente um ficheiro de requisitos:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Para preencher uma matriz com várias versões de Python e plataformas (isto demora algum tempo;
`--record` guarda cada célula, e `--reuse` ignora as células já guardadas):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Utilize `--list` para ver todos os conjuntos de requisitos, plataformas e vias.

## Como funciona

Para cada célula (um conjunto de requisitos, uma versão de Python, uma plataforma) o verificador executa

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

e lê o relatório JSON da saída do pip. Nada é instalado, e o
relatório (que contém endereços de transferência) é reduzido em memória, pelo que esses
endereços nunca chegam a ser escritos num ficheiro.

- **Porque é pouco dispendioso:** o índice fornece metadados dos pacotes, pelo que o pip não
  transfere wheels grandes para os resolver.
- **Porquê `--only-binary=:all:`:** o curso não deve compilar pacotes no
  portátil de um formando. Um pacote que só tenha uma versão em código-fonte conta como «sem wheel».
- **Marcadores de ambiente:** o verificador indica ao pip quais os valores de `sys_platform`,
  `os_name` e outros semelhantes que se aplicam à plataforma de destino. Só os marcadores
  listados em `allowed_marker_overrides` podem ser substituídos.
- **Linhas ignoradas:** se o marcador de uma linha for falso na versão de Python de destino (por
  exemplo `foundry-local-sdk>=2.5.0; python_version < "3.15"` verificado em 3.15),
  o pip ignora a linha sem qualquer erro. O verificador apresenta um `note:` para cada
  linha ignorada, para que um marcador não possa ocultar acidentalmente uma wheel em falta. Para que
  o pip falhe de forma explícita, mantenha um limite inferior simples e não inclua o marcador.
- **Encontrar a causa:** quando um ficheiro inteiro falha, o verificador testa cada
  requisito isoladamente, remove os que falham e volta a resolver os restantes.
  É assim que uma única execução de uma via pode identificar vários bloqueios (e que um conflito real
  é distinguido de uma wheel em falta).
- **Versões candidatas:** se só for possível instalar uma versão preliminar, o estado
  é `NO WHEEL` a menos que o conjunto peça `pre` em `lanes.json`.

### Plataformas

| Nome em `lanes.json` | O que representa |
|---|---|
| `win_amd64` | Windows em x86-64. |
| `manylinux2014_x86_64` | Linux com a etiqueta de wheel comum mais antiga. |
| `manylinux_2_28_x86_64` | Linux com uma versão atual da glibc. Utilize esta para vias Linux: o NumPy 2.3 e versões posteriores publicam apenas wheels `manylinux_2_27` e `manylinux_2_28` , pelo que `manylinux2014_x86_64` apresenta resultados falsos de «sem wheel» para estes. |
| `macosx_14_0_arm64` | macOS em Apple silicon. |

## Alterar uma via

Tudo se encontra em `lanes.json`.

1. Para adicionar um conjunto de requisitos, adicione uma entrada em `requirement_sets`. Faça-a apontar
   para um ficheiro (`"file": "requirements.txt"`), para a lista `pip:` de um ficheiro conda
   (`"file": "environment.yml", "section": "pip"`), ou indique as linhas diretamente
   (`"inline": ["numpy>=2"]`).
2. Para o utilizar numa via, adicione o seu nome a `sets`da via. Esses conjuntos têm de ser resolvidos.
3. Para registar um problema conhecido, mova o conjunto para `expected_fail` com os
   pacotes e um motivo de pelo menos uma frase:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Execute novamente a via. Quando um bloqueio for resolvido, verá `UNEXPECTED-PASS`,
   o que indica que deve atualizar `lanes.json` e o plano.

## Registar as execuções para os testes

As fixtures são as respostas do resolvedor com todos os endereços removidos. Para cada execução do pip,
uma fixture guarda as linhas de requisitos, o código de saída, o texto de erro do pip e
um relatório reduzido: nome do pacote, versão, nome do ficheiro da wheel e se foi
pedido, retirado ou limitado por `Requires-Python`. Nunca guarda um endereço
de transferência, um hash de ficheiro, o endereço do índice ou um caminho local. Volte a registá-las
depois de alterar `lanes.json` ou um ficheiro de requisitos:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Reproduza sem pip nem rede:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Uma fixture está «desatualizada» quando as linhas de requisitos, a versão de Python, a
plataforma ou as substituições de marcadores foram alteradas. O verificador indica-o em vez de
fazer suposições.

## Executar os testes

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Os testes são offline. Verificam também que nenhum ficheiro incluído contém um URL, uma
ligação de transferência, um hash de ficheiro ou um caminho local.

## O que o verificador não lhe pode dizer

- **Pacotes conda.** `pytorch`, `torchvision` e `opencv` nos ficheiros conda
  não são pacotes pip e não são verificados. O
  `conda-pins-proxy` conjunto apenas consulta o pip sobre as mesmas versões fixadas
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` e assim por diante). As compilações conda
  são separadas, pelo que deve considerar esse conjunto uma indicação, não uma prova.
- **Se o código é executado.** Um conjunto resolvido pode ainda falhar na importação ou durante a
  execução. Utilize `etc/notebook-tests` para executar notebooks.
- **A realidade na origem.** O resultado descreve o índice de pacotes que o seu pip
  está configurado para utilizar. Pode existir uma wheel mais recente noutro índice, e um índice
  pode estar desatualizado em relação ao registo público.
- **CI público.** Os runners alojados no GitHub utilizam o registo público. Uma execução bem-sucedida
  nesse ambiente mostra o que o registo público fornece. Não prova que o índice
  na sua própria máquina forneça os mesmos ficheiros.
- **Pacotes instalados a partir de Git.** As linhas de requisitos com URLs ou caminhos são
  recusadas intencionalmente, para que um ficheiro de requisitos não possa enviar o verificador para outro índice.

Se interromper uma execução antes do fim, elimine a pasta `.compat-check-work` que esta
deixa, ou escolha outra localização com `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->