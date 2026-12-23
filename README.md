# Career Tracker

Aplicação de terminal em Python para organizar candidaturas a vagas. Permite cadastrar empresa, cargo e status, consultar os registros e atualizar uma candidatura conforme o processo seletivo avança. Os dados ficam em um arquivo JSON local e são recuperados na próxima execução.

É meu projeto principal de estudo em Python. Começou com registros em memória e evoluiu para persistência entre sessões, tratamento de erros, organização modular e testes automatizados. O histórico registra minhas implementações e as contribuições feitas com apoio de IA.

**Em desenvolvimento · Python 3.12+ · JSON · unittest**

[Ver os testes](#testes) · [Como executar](#como-executar) · [Estrutura do projeto](#organização-do-código) · [Ver o filtro no terminal](#filtrar-por-status)

## Testes

[![Status dos testes automáticos na main](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/workflows/tests.yml/badge.svg?branch=main&event=push)](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/workflows/tests.yml?query=branch%3Amain)

A suíte tem **22 testes automatizados em 6 classes**, com `unittest`. Ela verifica tanto funções isoladas quanto fluxos do programa no terminal.

- **Persistência:** cadastro, edição e recuperação em novas execuções. Os testes também verificam que um JSON inválido não é sobrescrito e que uma falha ao substituir o arquivo preserva os dados anteriores.
- **Regras do programa:** resumo de candidaturas, limites da seleção e filtro por status.
- **Validação de cargo:** um [teste unitário que escrevi](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/e77e5683412eb274ec1b14a11956f8ee7fe41824/career_tracker/test_persistencia.py#L150-L157) verifica se `preparar_cargo()` remove o espaço inicial de um cargo válido e retorna `None` quando recebe só um espaço.

### Teste em destaque

Escrevi um teste em que a lista tem três candidaturas: **Aurora (entrevista)**, **Horizonte (enviada)** e **Ipê (entrevista)**. Ao passar ` ENTREVISTA `, a função deve devolver **Aurora e Ipê, nessa ordem**. Um único caso pega três erros: não normalizar a entrada, incluir um status diferente e reordenar o resultado.

Também escrevi um [teste para quando o filtro não encontra nenhuma candidatura](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/3713f94b4f9c69f5db8d2d7b7dec054ce882cde9/career_tracker/test_persistencia.py#L211-L216): com uma candidatura enviada e outra em entrevista, buscar por `recusada` deve retornar `[]`.

Os dois testes chamam a função diretamente. A [demonstração no terminal](#filtrar-por-status) mostra o filtro no menu, mas não faz parte desses dois testes automatizados.

[Ver o teste que escrevi](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/3713f94b4f9c69f5db8d2d7b7dec054ce882cde9/career_tracker/test_persistencia.py#L200-L209) · [Ver o commit](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/ceb733cde98f9a1d70f8725c678ebd940915b974)

### Como executar os testes

Na pasta `career_tracker`, rode a suíte completa:

```bash
python3 -B -m unittest -v testes.test_persistencia
```

Para executar só o teste em destaque:

```bash
python3 -B -m unittest -v testes.test_persistencia.TestFiltroCandidaturas.test_filtra_entrevistas_na_ordem_original
```

No Windows, use `py` no lugar de `python3`. Os testes de integração usam arquivos fictícios em diretórios temporários e não alteram o JSON de uso pessoal.

O [guia de testes](docs/TESTES.md) detalha os cenários e os registros de execução. A [seção sobre uso de IA](#uso-de-ia-e-acompanhamento-dos-testes) separa minhas contribuições das do assistente.

## Funcionalidades

- Cadastrar candidaturas com os status `enviada`, `entrevista` ou `recusada`.
- Listar os registros, filtrar candidaturas por status e editar empresa, cargo ou status da candidatura escolhida.
- Recuperar os dados ao abrir e salvar cadastros e edições no mesmo arquivo.
- Mostrar o total de candidaturas e de entrevistas na abertura.
- Rejeitar campos vazios, status inválidos e seleções inexistentes ou não numéricas.
- Informar problemas de leitura e preservar o JSON anterior se a substituição do arquivo falhar.

## Como executar

Requer **Python 3.12 ou superior**. O projeto usa somente a biblioteca padrão, sem instalação de dependências externas.

```bash
git clone https://github.com/LuKeT-Dev-Py/career-tracker-python.git
cd career-tracker-python/career_tracker
python3 main.py
```

No Windows, dentro da mesma pasta, use `py main.py` ou `python main.py`, conforme sua instalação. Confira a versão do interpretador com `py --version` ou `python --version`.

### Navegação no terminal

1. Na abertura, confira os registros recuperados. No primeiro uso, o programa informa que ainda não há arquivo.
2. No primeiro menu, digite `1` para cadastrar, `2` para filtrar por status ou `0` para continuar sem cadastrar. Se não houver registros e você escolher `0`, a sessão é encerrada.
3. No segundo menu, digite `1` para editar ou `0` para encerrar sem editar.
4. Na edição, escolha o número da candidatura e informe o campo por extenso: `empresa`, `cargo` ou `status`.
5. Digite o novo valor. O programa salva a alteração e mostra a listagem atualizada. Na próxima seleção de candidatura, `0` encerra a sessão.

Uma entrada como ` ENTREVISTA ` é normalizada para `entrevista`. Valores inválidos geram uma nova tentativa antes da atualização do registro.

#### Filtrar por status

Escolha `2` no primeiro menu e digite `enviada`, `entrevista` ou `recusada`. Entradas como ` ENTREVISTA ` são aceitas: o programa remove os espaços nas pontas e ignora a diferença entre maiúsculas e minúsculas. O resultado mantém a ordem original dos registros. Se não houver candidaturas com o status informado, o programa avisa e volta ao menu. A consulta não altera os registros nem grava no JSON.

![Saída do filtro por status no terminal: duas candidaturas em entrevista](docs/filtro-por-status.png)

*Saída de uma execução real com dados fictícios: a opção `2` encontra duas candidaturas em entrevista.*

## Demonstração: salvar, encerrar e recuperar

Em uma instalação sem registros, escolha `1` no primeiro menu e cadastre os dados fictícios **Acme / Estágio Python / enviada**. No segundo menu, escolha `1` para editar. Selecione a candidatura `1`, o campo `status` e informe `entrevista`. Saia com `0` na próxima seleção.

Execute `python3 main.py` novamente. A abertura apresenta:

```text
=== Candidaturas recuperadas ===
Total de candidaturas: 1
Candidaturas em entrevista: 1

Empresa: Acme | Cargo: Estágio Python | Status: Entrevista
```

Para apenas consultar e encerrar, escolha `0` nos dois menus. Se optar por cadastrar em uma próxima sessão, o novo registro será acrescentado aos anteriores.

## Armazenamento dos dados

O programa lê e grava `career_tracker/dados/candidaturas_treino.json`. O caminho é definido a partir da pasta do código; iniciar o script de outro diretório não muda o destino. Esse arquivo é local, é criado durante o uso e está no `.gitignore`.

- **Caminho** — `configuracao/configuracoes.py` define `CAMINHO_CANDIDATURAS` para `candidaturas_treino.json` na pasta `dados/`.
- **Leitura na abertura** — `main.py` chama `carregar_candidaturas()` de `candidaturas/operacoes.py`, que abre o arquivo com `open()` e lê o JSON com `json.load()`.
- **Gravação após uma edição válida** — `main.py` atualiza a lista e chama `gravar_alteracoes()`, que passa a lista e o caminho para `salvar_candidaturas()` de `candidaturas/operacoes.py`. A função grava com `json.dump()` em um arquivo temporário e substitui o JSON com `os.replace()`.

O JSON contém uma lista de objetos com `empresa`, `cargo` e `status`. O conteúdo `[]` é uma lista vazia válida. Arquivos sem conteúdo, malformados ou com registros incompatíveis são recusados antes de qualquer gravação. Para salvar, o programa escreve em um arquivo temporário e depois substitui o anterior.

Se o JSON ainda estiver ao lado de `main.py`, o programa continua usando esse arquivo até você movê-lo para `dados/`. Se houver um arquivo nos dois locais, o arquivo de `dados/` tem prioridade. O programa não combina os dois arquivos nem migra os dados automaticamente. Antes de mover um arquivo antigo, confira seu conteúdo e mantenha uma cópia de segurança.

**Verificação em 23/12/2026:** o assistente conferiu cadastro e reabertura em cópias temporárias com dados fictícios. O primeiro cadastro criou o JSON em `dados/`; com somente o arquivo antigo, o programa gravou nele; com os dois arquivos presentes, gravou em `dados/` e preservou o antigo sem alterações.


### Demonstração: recusar JSON malformado

**Use uma cópia separada, sem dados pessoais.** Em um terminal Linux, clone o repositório em uma pasta nova:

```bash
git clone https://github.com/LuKeT-Dev-Py/career-tracker-python.git career-tracker-json-demo
cd career-tracker-json-demo/career_tracker
printf '{' > dados/candidaturas_treino.json
python3 main.py
echo $?
cat dados/candidaturas_treino.json
```

**Resultado esperado antes da execução:** o programa avisa `O arquivo está vazio ou contém JSON inválido.`, encerra antes de mostrar o menu (código de saída `1`) e mantém o arquivo contendo somente `{`, sem sobrescrevê-lo.

**Resultado conferido pelo assistente em 18/12/2026 (Python 3.12.16, antes da reorganização dos diretórios):** os três comportamentos foram confirmados; o arquivo permaneceu com exatamente um byte (`{`). A demonstração foi repetida em 23/12/2026 na nova estrutura, com o mesmo resultado.


## Organização do código

A reorganização de 23/12 separa configurações, dados locais, operações de candidaturas, regras de validação e testes. Isso facilita encontrar e revisar cada parte sem misturar o código com os registros pessoais.

```text
career_tracker/
├── main.py                  # Entrada e menus
├── candidaturas/            # Operações e persistência JSON
├── configuracao/            # Caminhos e importações
├── dados/                   # Arquivos JSON locais (ignorados pelo Git)
├── testes/                  # Testes unitários e de integração
└── validacoes/              # Regras de entrada
```

| Arquivo | Responsabilidade |
| --- | --- |
| [main.py](career_tracker/main.py) | Recuperação inicial, menus, cadastro e edição. |
| [candidaturas/operacoes.py](career_tracker/candidaturas/operacoes.py) | Leitura e gravação JSON, validação da estrutura, seleção, resumo e filtro por status. |
| [configuracao/configuracoes.py](career_tracker/configuracao/configuracoes.py) | Caminho do arquivo de candidaturas. |
| [configuracao/modulos.py](career_tracker/configuracao/modulos.py) | Importações utilizadas pelo programa principal. |
| [dados/](career_tracker/dados) | Arquivo JSON local de candidaturas. |
| [testes/test_persistencia.py](career_tracker/testes/test_persistencia.py) | Testes com `unittest`, incluindo execuções do programa em subprocessos. |
| [validacoes/](career_tracker/validacoes) | Limpeza do nome da empresa, [validação de cargo](career_tracker/validacoes/cargo.py) e normalização e validação do status. |

## Uso de IA e acompanhamento dos testes

Os seis testes iniciais de persistência foram acrescentados pelo assistente de IA na [publicação de 03/11/2026](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/e851996796d1500a02c6471bf24cbeae7cdca8b0). A IA também auxiliou em ajustes e verificações do projeto. Depois, a suíte recebeu testes de resumo e seleção. O autor acrescentou os testes do filtro: [normalização e ordem](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/ceb733cde98f9a1d70f8725c678ebd940915b974) e [busca sem correspondência](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/42a7e71955c158e26737b945f5afa37f32bc54d0).

Já estudei a base de `unittest` e sigo acompanhando o arquivo. Uma execução bem-sucedida não comprova, por si só, a revisão completa da suíte. O [registro da análise guiada](docs/revisao-guiada-test_persistencia.md) mantém o planejamento original e os avanços documentados, sem presumir a conclusão da leitura.

## Escopo e próximos passos

O programa atende ao uso local e individual. Ainda permite cadastrar apenas uma nova candidatura por sessão; para registrar outra, é necessário reabrir. O resumo é calculado na abertura. O nome da empresa mantém a grafia cadastrada na listagem e na prévia da edição (por exemplo, `IBM` permanece `IBM`).

Exclusão e um menu para vários cadastros na mesma sessão são melhorias futuras. O armazenamento atual é JSON local; não há integração com banco de dados nesta versão.

## Documentação e histórico

- [Índice da documentação](docs/README.md): orientações atuais e registros de evolução.
- [CHANGELOG](CHANGELOG.md): marcos e alterações posteriores.
- [Guia dos testes](docs/TESTES.md): cobertura e evidências de execução.

Autor do projeto: [João Antônio Pires de Campos](https://github.com/LuKeT-Dev-Py).
