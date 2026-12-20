# Verificador de compatibilidade do Python

Use esta pasta para responder a uma pergunta antes de alterar uma versão do Python em
no curso: **todos os arquivos de requisitos de uma trilha podem ser instalados a partir de wheels no
Python??**

O verificador consulta o resolvedor do pip. Ele nunca instala um pacote, nunca compila
nada a partir do código-fonte e nunca executa código de notebook. Assim, um laptop com uma única versão do Python
pode avaliar Python 3.11, 3.12, 3.13, 3.14 e 3.15 no Windows e
no Linux. A versão do Python de destino é apenas um número informado ao pip.

> **Rascunho para revisão do mantenedor.** Nada nesta pasta é executado na CI. O
> fluxo de trabalho em `ci-draft/` é mantido fora de `.github/` intencionalmente.

## O que há nesta pasta

| Caminho | Finalidade |
|---|---|
| `check_lane.py` | O verificador. Ele usa apenas a biblioteca padrão do Python. |
| `lanes.json` | Definições de trilhas, conjuntos de requisitos, plataformas e a lista de falhas esperadas. |
| `fixtures/` | Execuções do resolvedor registradas, para que os testes e `--from-fixtures` funcionem offline. |
| `tests/` | Testes unitários offline. Eles nunca iniciam o pip. |
| `ci-draft/lane-checks.yml` | Rascunho do fluxo de trabalho do GitHub Actions, não ativo. |

## Executar uma trilha

1. Na raiz do repositório, crie um pequeno ambiente para o verificador. Use
   Python 3.10 ou mais recente: os testes unitários passam no 3.10, 3.11, 3.12, 3.13, 3.14
   e 3.15, e versões anteriores não foram testadas. Não é necessário instalar o Python da trilha.
   .

   ```powershell
   python -m venv .venv-compat
   ```

   No Linux ou macOS, use `python3 -m venv .venv-compat`, e execute
   `./.venv-compat/bin/python` onde quer que os comandos abaixo mostrem
   `.\.venv-compat\Scripts\python.exe`. O verificador precisa da opção do pip `--report`
   e foi testado apenas com pip 26.1 e 26.3, então use pip 26 ou mais recente.

2. Verifique uma trilha ou todas:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Leia a linha de status de cada arquivo de requisitos ((veja a tabela abaixo)). O
   código de saída é `0` quando todos os arquivos são resolvidos ou representam uma falha esperada, `1`
   quando a verificação de uma trilha falha e `2` quando há algum problema com a ferramenta,
   o índice ou `lanes.json`. `2` não é evidência sobre a trilha: execute novamente.

O pip lê o índice de pacotes de **sua própria configuração do pip**. O verificador
não aceita uma opção de índice, nunca exibe o endereço do índice e nunca
o grava em um arquivo. Não adicione endereço de índice, token ou credencial a qualquer
arquivo desta pasta.

## Interpretar o resultado

| Status | Significado |
|---|---|
| `RESOLVES` | O pip encontrou um wheel para cada pacote nesta versão do Python e plataforma. |
| `NO WHEEL FOR <platform>` | Pelo menos um requisito não tem um wheel instalável. As linhas de bloqueio indicam o pacote, a versão e o motivo (por exemplo `Requires-Python`, nenhum wheel para esta tag ou apenas uma versão candidata). |
| `CONFLICT` | Todos os pacotes têm um wheel, mas não é possível atender a todos os pins ao mesmo tempo. Os pacotes em conflito são identificados. |
| `EXPECTED-FAIL` | O conjunto falha como `lanes.json` deveria, e o motivo é exibido. |
| `UNEXPECTED-PASS` | Um conjunto listado como falha esperada agora é resolvido. Remova-o de `expected_fail` e comemore. |
| `ERROR` | A ferramenta ou o índice teve um problema ((tempo limite, erro HTTP)). Execute novamente. |

A tabela de pacotes lista cada pacote resolvido com sua versão e tag do wheel.
Um `*` marca um pacote indicado no arquivo de requisitos. Os demais foram
incluídos como dependências.

Um bloqueio marcado como `(needed by <package>)` é uma dependência que o pip encontrou por meio de
outro pacote. A observação do pip sobre versões ignoradas não identifica o projeto ao qual
cada versão pertence, então o verificador não usa essa observação para esse tipo de bloqueio
nem para qualquer bloqueio encontrado em uma execução com vários requisitos. Ele informa
`no-wheel` a menos que o próprio pip diga que o pacote precisa de uma versão diferente do
Python. O verificador usa a observação apenas quando consulta o pip sobre um único requisito
isoladamente. Por isso `--no-diagnose`, que ignora essas execuções com um único requisito,
exibe um pacote cuja versão mais recente exige outra versão do Python como `no-wheel`.

Para obter o panorama completo de uma versão do Python, verifique diretamente um arquivo de requisitos:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Para preencher uma matriz com várias versões do Python e plataformas ((isso leva um tempo;
`--record` salva cada célula, e `--reuse` ignora as células que já foram salvas):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Use `--list` para ver cada conjunto de requisitos, plataforma e trilha.

## Como funciona

Para cada célula ((um conjunto de requisitos, uma versão do Python, uma plataforma)) o verificador executa

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

e lê o relatório JSON da saída do pip. Nada é instalado, e o
relatório ((que contém endereços de download)) é reduzido em memória, portanto esses
endereços nunca chegam a um arquivo.

- **Por que é rápido:** o índice fornece metadados dos pacotes, então o pip não
  baixa wheels grandes para resolvê-los.
- **Por que `--only-binary=:all:`:** o curso não deve compilar pacotes no laptop de um
  aluno. Um pacote que só tem uma versão de origem conta como "sem wheel".
- **Marcadores de ambiente:** o verificador informa ao pip quais `sys_platform`,
  `os_name` valores e similares se aplicam à plataforma de destino. Apenas os marcadores
  listados em `allowed_marker_overrides` podem ser substituídos.
- **Linhas ignoradas:** se o próprio marcador de uma linha for falso na versão de Python de destino (por
  exemplo `foundry-local-sdk>=2.5.0; python_version < "3.15"` verificado em 3.15),
  o pip ignora a linha sem nenhum erro. O verificador imprime um `note:` para cada
  linha ignorada, para que um marcador não possa ocultar acidentalmente a ausência de um wheel. Para fazer
  o pip falhar claramente, mantenha um limite inferior simples e não use o marcador.
- **Encontrar o responsável:** quando um arquivo inteiro falha, o verificador testa cada
  requisito isoladamente, remove os que falham e resolve novamente os demais.
  É assim que uma execução de trilha pode identificar vários bloqueios (e como um conflito real
  é diferenciado da ausência de um wheel).
- **Versões pré-lançamento:** se apenas uma versão pré-lançamento puder ser instalada, o status
  será `NO WHEEL` a menos que o conjunto peça `pre` em `lanes.json`.

### Plataformas

| Nome em `lanes.json` | Representa |
|---|---|
| `win_amd64` | Windows em x86-64. |
| `manylinux2014_x86_64` | Linux com a tag de wheel comum mais antiga. |
| `manylinux_2_28_x86_64` | Linux com uma versão atual do glibc. Use esta para as trilhas do Linux: NumPy 2.3 e versões posteriores publicam apenas `manylinux_2_27` e `manylinux_2_28` wheels, portanto `manylinux2014_x86_64` mostra falsos resultados de "sem wheel" para eles. |
| `macosx_14_0_arm64` | macOS em Apple silicon. |

## Alterar uma trilha

Tudo fica em `lanes.json`.

1. Para adicionar um conjunto de requisitos, adicione uma entrada em `requirement_sets`. Aponte-a
   para um arquivo (`"file": "requirements.txt"`), para a `pip:` lista de um arquivo conda
   (`"file": "environment.yml", "section": "pip"`)ou liste as linhas em linha
   (`"inline": ["numpy>=2"]`).
2. Para usá-lo em uma trilha, adicione seu nome à `sets`. Esses conjuntos devem ser resolvidos.
3. Para registrar um problema conhecido, mova o conjunto para `expected_fail` com os
   pacotes e um motivo de pelo menos uma frase:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Execute a trilha novamente. Quando um bloqueio for resolvido, você verá `UNEXPECTED-PASS`,
   , que é o sinal para atualizar `lanes.json` e o plano.

## Registrar as execuções para os testes

Os fixtures são as respostas do resolvedor com todos os endereços removidos. Para cada execução do pip,
um fixture mantém as linhas de requisito, o código de saída, o texto de erro do pip e
um relatório reduzido: nome do pacote, versão, nome do arquivo wheel e se ele foi
solicitado, removido ou limitado por `Requires-Python`. Ele nunca mantém um endereço de download
, um hash de arquivo, o endereço do índice ou um caminho local. Registre-os novamente
depois de alterar `lanes.json` ou um arquivo de requisitos:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Reproduza sem pip nem rede:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Um fixture está "desatualizado" quando as linhas de requisitos, a versão do Python, a
plataforma ou as substituições de marcadores foram alteradas. O verificador avisa em vez de
tentar adivinhar.

## Executar os testes

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Os testes são offline. Eles também verificam se nenhum arquivo distribuído contém uma URL,
um link de download, um hash de arquivo ou um caminho local.

## O que o verificador não pode dizer

- **Pacotes Conda.** `pytorch`, `torchvision` e `opencv` nos arquivos conda
  não são pacotes pip e não são verificados. O
  `conda-pins-proxy` conjunto apenas pergunta ao pip sobre os mesmos pins de versão
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` e assim por diante). As compilações conda
  são separadas, então trate esse conjunto como uma indicação, não como prova.
- **Se o código funciona.** Um conjunto resolvido ainda pode falhar na importação ou em tempo de
  execução. Use `etc/notebook-tests` para executar notebooks.
- **A realidade do upstream.** O resultado descreve o índice de pacotes que seu pip
  está configurado para usar. Pode haver um wheel mais recente em outro índice, e um índice
  pode estar atrasado em relação ao registro público.
- **CI pública.** Os runners hospedados pelo GitHub usam o registro público. Uma execução bem-sucedida
  lá mostra o que o registro público disponibiliza. Isso não prova que o índice
  em sua própria máquina disponibiliza os mesmos arquivos.
- **Pacotes instalados do Git.** Linhas de requisitos com URLs ou caminhos são
  recusadas intencionalmente, para que um arquivo de requisitos não possa direcionar o verificador a outro índice.

Se você interromper uma execução antes do fim, exclua a pasta `.compat-check-work` que ela deixar
para trás, ou escolha outro local com `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->