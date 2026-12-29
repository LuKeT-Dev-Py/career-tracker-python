# Histórico de evolução

## 29/12/2026 — Career Tracker V1

- [Versão validada](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/3d1ec63cdee89e20e28989a7dd63d8011f27f27a): persistência PostgreSQL com Psycopg, consultas parametrizadas, cadastro associado a uma vaga e atualização de status pelo ID da candidatura.
- PostgreSQL passou a gerar IDs com `GENERATED ALWAYS AS IDENTITY`; o `INSERT` retorna o ID com `RETURNING id`. O script [`migrar_id_candidatura.sql`](career_tracker/dados/migrar_id_candidatura.sql) adapta o esquema anterior preservando os registros e inicializando a sequência acima do maior ID existente.
- Script [`inicializar.sql`](career_tracker/dados/inicializar.sql) cria o esquema relacional, empresas e vagas fictícias em banco vazio. A conexão aceita `PGDATABASE` e a dependência Psycopg está fixada em `requirements.txt`.
- Suíte da V1 com **9 testes em 6 classes (8 unitários e 1 de integração)**; [GitHub Actions aprovado](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/52554436050), utilizando PostgreSQL 16 e Python 3.12.
- O autor relatou execução sem erros seguindo o README em clone limpo, cadastro, alteração de status, persistência após reabrir e recusa de status inválido sem criar novo registro. A documentação desta entrega foi alinhada com apoio de IA; código e testes do commit validado foram preservados.

## Atualização de 28/12/2026 — integração PostgreSQL

- [Integração publicada pelo autor](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/6a61d0de4d1ad43ba6f0c6b825ff9527c3178c4d): o programa principal passou a cadastrar, listar, filtrar e atualizar status no PostgreSQL por meio do Psycopg e de consultas parametrizadas.
- Cadastro associado a uma vaga existente e edição pelo ID real da candidatura; a data é preenchida no cadastro. A geração de IDs pelo banco fica para a V1.
- A organização passou a usar `config/`, `candidaturas/postgres.py` e `testes/teste_postgres.py`; o JSON deixa de ser o armazenamento ativo do menu.
- O teste de integração com um banco separado verificou cadastro e atualização em conexões distintas. O autor relatou `Ran 1 test in 0.031s` e `OK` no VS Code. A [execução do CI](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/52356847981) falhou na importação da suíte anterior; a adaptação fica para a V1.
- Documentação e perfil atualizados com apoio de IA para refletir a integração, sem alterações de código, testes ou configurações do projeto. Os registros anteriores descrevem a fase JSON.

## Atualização de 23/12/2026

- O autor [reorganizou os módulos em pastas com auxílio de IA](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/fdac5082ff4b27657fb868c6e31ac36e2fa7c354): `configuracao/` centraliza caminhos e importações, `dados/` guarda o JSON local e `testes/` reúne a suíte; `candidaturas/` e `validacoes/` mantêm suas responsabilidades.
- Por padrão, o arquivo de candidaturas fica em `dados/`. Se existir apenas no caminho antigo, ao lado de `main.py`, continua sendo utilizado; se ambos existirem, o arquivo de `dados/` tem prioridade. Não há migração automática dos dados.
- O comando atual é `python3 -B -m unittest -v testes.test_persistencia` dentro de `career_tracker/`. [GitHub Actions: execução aprovada](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/51409181279); a suíte permanece com 22 testes em 6 classes e a aplicação continua usando JSON.
- O assistente conferiu os 22 testes com Python 3.12.16 e, em cópias temporárias, os caminhos novo e legado, a prioridade quando ambos existem e a recusa de JSON malformado. A revisão de documentação não alterou código, testes ou dados.

## Atualização de 22/12/2026

- O autor [documentou o fluxo de persistência e acrescentou um teste de integração](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/0f2abf4074f640e9d25e0d93fc825836356c9aac) que percorre o menu do filtro por status, confere a candidatura exibida no trecho da consulta e verifica que o conteúdo do JSON permanece idêntico ao original.
- [GitHub Actions: execução aprovada](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/51152675676). A suíte passou a reunir 22 testes em 6 classes. A aplicação continua usando JSON; não houve alteração da lógica do programa.

## Atualização de 17/12/2026

- O autor [ampliou o teste de integração da edição](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/2a1bb55f15c57fe2865ee1f263725027916999d1) para verificar que um status inválido gera aviso, permite uma nova tentativa e que o status válido subsequente é persistido sem alterar a outra candidatura.
- [GitHub Actions: execução aprovada](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/50143165709). A suíte permanece com 21 testes em 6 classes; a alteração amplia a cobertura de um teste existente, sem mudar a lógica da aplicação.

## Atualização de 11/12/2026

- O autor [corrigiu a exibição do nome das empresas](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/267a2dfcd23ebedf7958d6c0b55a0ce92c41575c): a listagem e a prévia da edição preservam a grafia cadastrada. Por exemplo, `IBM` não vira `Ibm`. A gravação em JSON e a formatação do status não mudaram.

## Atualização de 07/12/2026

- A [refatoração da validação de cargo](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/b98c20c28bf97d18068ab717f43e66296f21a8cb) centralizou em `preparar_cargo()` a regra usada no cadastro e na edição. A função remove espaços no início e no fim e retorna `None` quando o cargo fica em branco. O comportamento do menu foi mantido.

## Atualizações de 30/11 a 02/12/2026

- Adicionado o [filtro de candidaturas por status](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/5997895239c379eebce12bf0d6cac12606e17681).
- O autor adicionou um [teste](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/ceb733cde98f9a1d70f8725c678ebd940915b974) que verifica a normalização do status consultado e a ordem dos resultados. A suíte passou a reunir nove testes em quatro classes.
- A opção [`2 - Filtrar por status`](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/b0b14087a367d1060a8f689946eaa6f12a8cbefb) passou a integrar o primeiro menu. A consulta não altera o arquivo JSON.

## Atualizações após a v0.1.0: estado em 27/11/2026

### Evolução na branch principal

- Menus separados para cadastrar e escolher se deseja editar.
- Testes concentrados em `career_tracker/test_persistencia.py`; os antigos `teste.py` e `conferir_carregamento.py` já não fazem parte do código atual.
- Teste de resumo com empresa repetida acrescentado em [23/11](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/dbdf986510c59a8e0849eacae6984530b83c8162).
- Teste de limites da seleção acrescentado em [27/11](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/2d73dc3d3a689ba4bc1974d352d4c66ef7956d20).
- A suíte atual reúne oito testes em três classes.

### Revisão da documentação em 27/11

- README reorganizado com funcionalidades, instruções para os dois menus e demonstração de persistência.
- Referências de execução corrigidas para os arquivos que existem atualmente.
- Novo [índice da documentação](docs/README.md) e [guia dos testes](docs/TESTES.md).
- Participação da IA e registros de execução do autor e do assistente identificados separadamente.
- Planejamento de análise de novembro mantido como histórico, sem presumir conclusão da revisão integral.
- O assistente executou os oito testes atuais com Python 3.12.14; todos passaram. Também conferiu a demonstração do README em uma cópia temporária.

Esta revisão publica somente documentação. Código, testes, dados, configurações e registros das versões anteriores são preservados; não há uma nova versão funcional.

## v0.1.0: 03/11/2026

O programa principal recupera as candidaturas na abertura. Cadastro e edição usam o mesmo arquivo JSON e preservam os registros entre sessões.

### Implementado pelo autor

- Leitura automática e resumo dos dados salvos ao abrir o programa principal.
- Menu inicial para cadastrar uma nova candidatura ou continuar com os dados recuperados.
- Gravação de cadastros e edições no mesmo arquivo, com caminho baseado na pasta do programa.
- Função para contar candidaturas e entrevistas, com teste de lista vazia em `teste.py`.

### Ajustes da publicação

- Validação da estrutura do JSON e mensagens para falhas de leitura e gravação.
- Gravação por arquivo temporário antes da substituição do JSON anterior.
- Opção de saída na tela de edição e regras para o Git ignorar os arquivos de dados locais.
- README com instruções e demonstração do ciclo de recuperação.
- Sete testes aprovados com Python 3.12.14, incluindo recuperação em novas sessões, entradas inválidas e preservação do arquivo em uma falha de gravação simulada.

Veja o [registro técnico desta versão](docs/2026-11-03-persistencia-json.md) e a [v0.0.6 preservada](https://github.com/LuKeT-Dev-Py/career-tracker-python/tree/historico/v0.0.6-prototype).

## v0.0.6-prototype: 21/10/2026

Gravação JSON no programa principal, leitura em conferência independente e contagem de entrevistas. A recuperação automática na inicialização ainda está pendente.

### Implementado no código do autor

- `salvar_candidaturas(lista, caminho)` com `json.dump()`, UTF-8, `ensure_ascii=False` e indentação.
- Gravação de `candidaturas_treino.json` após o cadastro das duas candidaturas e após edições válidas de empresa, cargo ou status.
- `carregar_candidaturas(caminho)` com `json.load()`, utilizada em `conferir_carregamento.py`.
- Contagem de candidaturas com `len()` e de entrevistas com `contar_entrevistas()`.
- Tratamento de `FileNotFoundError` e `json.JSONDecodeError` no script de conferência.
- `CAMINHO_CONFERENCIA` baseado na pasta de `configuracoes.py`, independente da pasta atual do terminal.
- `modulos.py` para reunir as importações do principal.
- Remoção do `import sys` sem uso e da impressão final inalcançável do contador no principal.

### Documentação desta publicação

- README atualizado para descrever gravação, leitura separada, instruções de uso, caminhos, exemplos, verificações e pendências atuais.
- [Registro técnico de 21/10](docs/2026-10-21-json-parcial.md) com comparação desde a v0.0.5, os seis commits de código do autor e critérios para concluir a recuperação no principal.
- Análise de 22 cenários: 17 confirmaram funcionalidades e 5 reproduziram limitações; nove arquivos Python compilados sem avisos de sintaxe.
- Os testes de análise foram executados pelo assistente em diretórios temporários, sem modificar a lógica ou os dados do autor.

### Limites reproduzidos

- O principal começa com uma lista vazia, sem carregar o JSON anterior, e o sobrescreve ao concluir dois novos cadastros.
- Gravação e conferência usam arquivos diferentes: `candidaturas_treino.json` na pasta atual do terminal e `candidaturas_laboratorio.json` na pasta do projeto.
- JSON interpretável sem a chave `status` gera `KeyError` não tratado.
- O resumo de entrevistas é calculado apenas após o cadastro inicial.
- Falha de gravação no principal não é tratada; destino que seja um diretório provoca `IsADirectoryError`.

### Preservado e próxima etapa

- Nove arquivos Python e seis commits do autor entre 13 e 21/10, sem reescrever ou substituir seu código.
- A `v0.0.5-prototype` completa na branch `historico/v0.0.5-prototype`, a partir do [commit de publicação](https://github.com/LuKeT-Dev-Py/career-tracker-python/tree/51c74c363daef7df67187d392ac487ac9f75d5d5).
- Branches, documentos, imagem e seções anteriores deste CHANGELOG.
- Próxima etapa: unificar caminho, carregar na inicialização, preservar registros entre execuções e tratar erros no fluxo principal.

Este marco registra uma integração parcial do JSON. A divulgação de persistência concluída deve aguardar a conferência do ciclo de salvar, encerrar, reabrir e recuperar os mesmos dados.

## v0.0.5-prototype: 08/10/2026

Cadastro, listagem e edição em memória, conforme o código enviado pelo autor em `career_tracker(6).zip`.

### Concluído e corrigido

- Edição de empresa, cargo e status da candidatura selecionada.
- Função `selecao_valida(numero, quantidade)` para verificar a faixa antes de acessar a lista.
- Conversão da escolha para o índice com `indice = alteracao - 1`, preservando o outro registro.
- Bloco de empresa executado somente quando esse campo é escolhido.
- Comparação de conteúdo com `==` para reconhecer o campo status.
- Normalização e validação do novo status antes de atualizar o dicionário.
- Rejeição de campo desconhecido sem alteração de dados.
- Novas tentativas para valores vazios e status inválido na edição.
- Listagem atualizada e continuidade do fluxo após editar qualquer um dos três campos.
- Mensagem de lista vazia na abertura, antes do primeiro cadastro.
- Orientação do campo de edição coerente com as palavras aceitas: empresa, cargo e status.

### Documentação e verificação

- README completo com execução, exemplo da segunda candidatura, estrutura dos módulos, conceitos, limitações e histórico.
- [Registro técnico de 08/10](docs/2026-10-08-edicao-validada.md) com comparação entre versões, relato do autor sobre a correção do índice, 10 cenários e resultados.
- Os 10 cenários executados pelo assistente passaram, incluindo preservação de dados em tentativas inválidas e alterações consecutivas.
- Os seis arquivos Python foram compilados sem avisos de sintaxe.
- A revisão considerou atendida a etapa de cadastro, listagem e edição em memória da trilha, com a explicação do bug apresentada pelo autor.

### Preservado e limites

- Os seis arquivos Python do ZIP final foram mantidos integralmente; eles são iguais aos da versão imediatamente anterior revisada.
- A versão parcial `v0.0.4-wip` foi preservada na branch `historico/v0.0.4-wip` e no [commit original](https://github.com/LuKeT-Dev-Py/career-tracker-python/tree/6c4e772cbdb3d15ba458eae8672a06865f669ded).
- As branches históricas anteriores, documentos, imagem e commits permanecem disponíveis.
- As seções anteriores deste CHANGELOG foram mantidas sem alteração como registros de suas respectivas datas.
- Não há persistência, exclusão, menu geral ou comando próprio de saída. O cadastro permanece limitado a dois registros.
- Contador, capitalização e trechos redundantes seguem como ajustes futuros.

A continuação prevista para 08/10 foi publicada com os fluxos de edição concluídos nos cenários verificados. Essa conclusão se refere à etapa em memória; a aplicação continua em evolução.

## v0.0.4-wip: 07/10/2026

**Versão parcial. Está prevista para 08/10/2026 a publicação da versão completa das funcionalidades que ficaram em aberto nesta etapa, conforme o planejamento informado pelo autor.**

### Implementado no cadastro e na listagem

- Campo cargo, com remoção de espaços nas extremidades e repetição da pergunta quando vazio.
- Cadastro de duas candidaturas por execução, definido no código.
- Lista de dicionários com empresa, cargo e status, mantida somente na memória do programa.
- Novas tentativas para entradas inválidas de empresa e status.
- Exibição do cargo junto de empresa e status e listagem numerada na entrada do fluxo de edição.
- Tratamento de `ValueError` na conversão do número da candidatura para inteiro.

### Em desenvolvimento

- Edição de empresa com problemas no índice e na posição do bloco de atualização.
- Edição de cargo e status com marcadores `# Proximo` e `...`.
- Validação da faixa do número da candidatura e comparação do campo status.
- Rejeição de campos inválidos antes de qualquer atualização, revisão do contador e definição da saída do fluxo.

### Documentação e análise

- README explica o estado parcial, as funcionalidades disponíveis, os erros conhecidos e a publicação completa prevista para 08/10/2026.
- [Registro técnico da etapa](docs/2026-10-07-cadastro-memoria-edicao-parcial.md) inclui comparação com a v0.0.3, explicações dos conceitos, 12 cenários verificados e critérios para a continuação.
- As verificações confirmaram o cadastro e reproduziram os problemas da edição, incluindo alteração do registro errado e `IndexError`. A comparação com `is` gera `SyntaxWarning`. A edição não é apresentada como concluída.

### Preservado

- Código enviado pelo autor em `career_tracker(4)(1).zip`, sem correção da lógica nesta publicação.
- Versão anterior completa na branch `historico/v0.0.3-prototype` e no [commit anterior](https://github.com/LuKeT-Dev-Py/career-tracker-python/tree/acbe8e93f87165fcee5a6ea1877c718cb45b8bac).
- Versões v0.0.1 e v0.0.2, READMEs anteriores, imagem original, registros de estudo e histórico de commits.
- Seções anteriores deste CHANGELOG, mantidas como registro das versões anteriores.

Não há persistência entre execuções. A previsão de conclusão refere-se às pendências desta etapa, não aos planos de banco de dados e outros recursos futuros.

## v0.0.3-prototype: 02/10/2026

Normalização de entradas e organização das condições, conforme o código enviado pelo autor em `career_tracker(3).zip`.

### Adicionado

- `limpar_empresa(nome)` em `validacoes/empresa.py`, com `nome.strip()`.
- `normalizar_status(texto)` em `validacoes/status.py`, com `texto.strip().lower()`.
- [Registro técnico da etapa](docs/2026-10-02-normalizacao-entradas.md), com explicações, comparação entre versões, estrutura dos commits e resultados das verificações.

### Alterado

- `main.py` atribui os valores limpos e normalizados antes de validar e exibir.
- Status com espaços em branco nas extremidades passam a ser aceitos quando correspondem a `enviada`, `entrevista` ou `recusada` após a normalização.
- A limpeza da empresa passa a afetar também o valor exibido.
- Condições aninhadas substituídas por `if not`/`elif not`/`else`, mantendo a prioridade da validação da empresa.
- Mensagens com acentos: `Empresa inválida.` e `Status inválido.`.
- README atualizado para a versão atual, com funcionalidades, execução, estrutura, evolução e limitações.

### Preservado

- `v0.0.2-prototype` completa na branch `historico/v0.0.2-prototype` e no [commit anterior](https://github.com/LuKeT-Dev-Py/career-tracker-python/tree/53d5d972f688c8e726a503bd8505a98105176579).
- `v0.0.1-prototype`, documentação dos exercícios 4 e 5, imagem original e todos os commits anteriores.
- Regra dos três status permitidos, rejeição de empresa vazia e lógica de exibição com `capitalize()`.
- As seções anteriores deste CHANGELOG, mantidas como registro daquelas versões.

### Verificação e limites

O assistente executou 8 casos das funções novas e 17 do programa completo. Os 25 casos passaram; os 17 cenários de execução também foram comparados com a versão anterior. A sintaxe dos arquivos Python foi verificada. A matriz está no registro técnico; essas verificações não representam exercícios adicionais do autor nem uma suíte de testes incluída no repositório.

Os caches `__pycache__` e `.pyc` do ZIP não foram publicados. O programa ainda recebe uma candidatura por execução, sem persistência, menu ou edição. A exibição continua alterando a capitalização de nomes como `IBM` para `Ibm`.

## v0.0.2-prototype — 28/09/2026

Prática de validação de entradas, exercícios 4 e 5.

### Adicionado

- `validacoes/empresa.py` com `empresa_preenchida(nome)`, usando `bool(nome.strip())`.
- Registro dos exercícios, análise técnica e resultados da verificação em [docs/2026-09-28-validacao-empresa.md](docs/2026-09-28-validacao-empresa.md).

### Alterado

- `main.py` verifica a empresa antes do status e só exibe a candidatura quando ambas as validações passam.
- A mensagem genérica `Erro` foi substituída por `Empresa invalida.` ou `Status invalido.`.
- README atualizado para descrever as funcionalidades e limitações atuais.

### Preservado

- Versão anterior completa na branch `historico/v0.0.1-prototype` e no [commit original](https://github.com/LuKeT-Dev-Py/career-tracker-python/tree/302f336d9bad881d148e4f9ebde75057ddf67b95).
- [README da primeira versão](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/302f336d9bad881d148e4f9ebde75057ddf67b95/README.md), mantido sem alterações.
- Validador de status, função de exibição, arquivos `__init__.py`, imagem original e demais arquivos anteriores.
- Histórico de commits, sem reescrita.

### Verificação

Executados localmente 5 casos da função de validação e 10 casos do programa completo. Todos passaram. A matriz de resultados está no registro da prática. As verificações desta atualização foram executadas pelo assistente; não representam novos exercícios respondidos pelo autor.

## v0.0.1-prototype — 24/09/2026

Primeira versão publicada, preservada como registro de aprendizado.

- Entrada de empresa e status pelo terminal.
- Status aceitos: `enviada`, `entrevista` e `recusada`.
- Conversão da entrada do status para minúsculas.
- Exibição da candidatura válida; mensagem `Erro` para status inválido.
- Separação em módulos de validação e exibição.
- Empresa vazia ainda era aceita; não havia persistência.

Consulte o [README original](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/302f336d9bad881d148e4f9ebde75057ddf67b95/README.md) para todas as informações daquela versão.
