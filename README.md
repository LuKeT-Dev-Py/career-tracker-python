# Career Tracker

Aplicação de terminal em Python para organizar candidaturas a vagas. Na versão atual, o programa consulta e registra candidaturas em um banco **PostgreSQL**, usando o driver **Psycopg** e consultas SQL parametrizadas.

É meu projeto principal de estudo em Python. Começou com registros em memória, evoluiu para JSON e agora integra um banco relacional. O histórico registra minhas implementações e as contribuições feitas com apoio de IA.

**Em desenvolvimento (Passo 9 concluído; preparação da V1) · Python 3.12+ · PostgreSQL · Psycopg · unittest**

[Como executar](#como-executar) · [Testes](#testes) · [Estrutura do projeto](#organização-do-código) · [Demonstração](#demonstração-cadastrar-editar-e-recuperar)

## Funcionalidades

- Listar candidaturas e apresentar o total e o número de entrevistas.
- Cadastrar uma candidatura associada a uma vaga existente, com data atual e status `Enviada`, `Entrevista` ou `Recusada`.
- Filtrar candidaturas por status diretamente no banco, com consultas parametrizadas.
- Atualizar somente o status de uma candidatura, utilizando seu ID real no banco.
- Normalizar e validar entradas do menu e informar quando uma seleção ou um status não é válido.
- Recuperar os dados gravados em uma nova execução.

## Como executar

A aplicação usa `career_tracker_pg_lab` por padrão. Defina `PGDATABASE` para usar outro banco. Os exemplos abaixo usam um PostgreSQL local com um papel correspondente ao usuário do sistema.

Com Linux, PostgreSQL e Python 3.12+, use o [script de inicialização](career_tracker/dados/inicializar.sql) em um banco vazio. Ele cria as tabelas, carrega empresas e vagas fictícias e deixa a tabela de candidaturas vazia para o primeiro cadastro pelo menu.

```bash
git clone https://github.com/LuKeT-Dev-Py/career-tracker-python.git
cd career-tracker-python

# Com PostgreSQL ativo e um papel correspondente ao usuário local:
sudo -u postgres createdb -O "$USER" career_tracker_pg_lab
psql -v ON_ERROR_STOP=1 -d career_tracker_pg_lab -f career_tracker/dados/inicializar.sql

python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m career_tracker.main
```

O `requirements.txt` fixa a versão do Psycopg para instalações em ambientes novos.

Em Debian ou Ubuntu, se `pg_isready` indicar que o PostgreSQL não está respondendo, consulte `pg_lsclusters`. Se o cluster estiver `down`, inicie-o com `sudo pg_ctlcluster <versão> <nome> start`, substituindo a versão e o nome pelos valores exibidos.

### Validar o cadastro em um banco separado

Na raiz do repositório, com o PostgreSQL ativo e o ambiente `.venv` preparado, crie e inicialize um banco novo:

```bash
sudo -u postgres createdb -O "$USER" career_tracker_pg_validacao
psql -v ON_ERROR_STOP=1 -d career_tracker_pg_validacao -f career_tracker/dados/inicializar.sql
PGDATABASE=career_tracker_pg_validacao .venv/bin/python -m career_tracker.main
```

### Atualizar um banco com o esquema anterior

Se `candidatura.id` já existe como uma coluna inteira sem identidade, a migração abaixo preserva as candidaturas e configura o próximo ID acima dos existentes. Execute-a uma vez no banco antigo que deseja atualizar. O exemplo usa `career_tracker_pg_lab`.

```bash
psql -v ON_ERROR_STOP=1 -d career_tracker_pg_lab <<'SQL'
BEGIN;
ALTER TABLE candidatura ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY;
SELECT setval(
    pg_get_serial_sequence('candidatura', 'id'),
    GREATEST(COALESCE(MAX(id)::bigint, 0) + 1, 1),
    false
)
FROM candidatura;
COMMIT;
SQL
```

### Navegação no terminal

1. O programa carrega as candidaturas do banco e exibe o resumo.
2. No menu **Cadastro e consulta**, escolha `1` para cadastrar, `2` para filtrar por status ou `0` para seguir à edição.
3. Ao cadastrar, escolha o ID de uma vaga exibida e informe o status. A data é preenchida automaticamente.
4. No menu **Edição de status**, escolha `1` para atualizar ou `0` para encerrar.
5. Para editar, informe o ID real da candidatura e o novo status. Pressione Enter sem informar um ID para encerrar.

### Filtrar por status

Escolha `2` no menu de cadastro e consulta e informe, por exemplo, ` ENTREVISTA `. A entrada é normalizada, validada e enviada como parâmetro da consulta SQL. O filtro retorna candidaturas com esse status, ordenadas por ID da candidatura. Se não encontrar nenhuma, o programa avisa e volta ao menu.

## Demonstração: cadastrar, editar e recuperar

Na base fictícia inicial, cadastre uma candidatura em uma vaga existente (por exemplo, a vaga 10) com status `Enviada`. Anote o ID exibido pelo programa.

Escolha a edição, informe esse mesmo ID e altere seu status para `Entrevista`. Encerre a sessão e execute o programa novamente. O resultado esperado é encontrar a nova candidatura com o mesmo ID e o status atualizado.

O teste de integração abaixo verifica especificamente a persistência do cadastro e da atualização em conexões distintas. O fluxo do menu foi conferido pelo autor durante o Passo 9; a reprodução completa em clone limpo será conferida na V1.

## Armazenamento e modelo relacional

```mermaid
erDiagram
    EMPRESA ||..o{ VAGAS : oferece
    VAGAS ||..o{ CANDIDATURA : recebe
```

- `EMPRESA`: nome e ID da empresa.
- `VAGAS`: cargo, ID da vaga e referência à empresa.
- `CANDIDATURA`: ID da candidatura, status, data e referência à vaga.

Em [candidaturas/postgres.py](career_tracker/candidaturas/postgres.py), as consultas utilizam `JOIN` para recuperar empresa e cargo. `INSERT` e `UPDATE` utilizam parâmetros separados da instrução SQL; a atualização usa `WHERE id = %s`. O uso do contexto da conexão confirma transações bem-sucedidas e desfaz alterações pendentes quando ocorre uma exceção.

O PostgreSQL gera o ID de cada candidatura. O `INSERT` usa `RETURNING id` para obter o valor exibido no menu.

## Testes

[![Status dos testes automáticos na main](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/workflows/tests.yml/badge.svg?branch=main&event=push)](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/workflows/tests.yml?query=branch%3Amain)

### Teste em destaque

O [teste de integração com PostgreSQL](career_tracker/testes/teste_postgres.py) utiliza um banco separado, `career_tracker_pg_teste`. Ele cadastra uma candidatura fictícia com status `Enviada`, consulta o registro em uma nova conexão, atualiza o status para `Entrevista` e confirma a alteração em outra conexão. Também verifica se o `UPDATE` afetou exatamente uma linha.

**Execução local relatada pelo autor em 28/12/2026, no VS Code:**

```text
Ran 1 test in 0.031s
OK
```

### Como executar os testes

Com o mesmo interpretador que possui o Psycopg, prepare um banco exclusivamente de testes e execute a partir da raiz do repositório:

```bash
sudo -u postgres createdb -O "$USER" career_tracker_pg_teste
psql -v ON_ERROR_STOP=1 -d career_tracker_pg_teste -f career_tracker/dados/inicializar.sql
python -B -m unittest discover -v -s career_tracker/testes -t .
```

O teste usa uma vaga fictícia carregada pelo script e remove a candidatura que criou ao final.

A suíte reúne testes unitários de regras e um teste de integração com PostgreSQL. Veja [o guia de testes](docs/TESTES.md).

## Organização do código

```text
career_tracker/
├── __init__.py
├── main.py
├── candidaturas/
│   ├── operacoes.py
│   └── postgres.py
├── config/
│   └── modulos.py
├── dados/
│   └── inicializar.sql
├── testes/
│   ├── test_regras.py
│   └── teste_postgres.py
└── validacoes/
```

| Arquivo | Responsabilidade |
| --- | --- |
| [main.py](career_tracker/main.py) | Menus, consulta inicial, seleção de vagas e edição por ID. |
| [candidaturas/postgres.py](career_tracker/candidaturas/postgres.py) | Conexão, listagens, consulta por status, cadastro e atualização parametrizados. |
| [candidaturas/operacoes.py](career_tracker/candidaturas/operacoes.py) | Exibição, resumo e funções auxiliares; contém funções da fase JSON. |
| [config/modulos.py](career_tracker/config/modulos.py) | Importações utilizadas pelo programa principal. |
| [validacoes/](career_tracker/validacoes) | Regras de validação e normalização. |
| [testes/](career_tracker/testes) | Testes unitários de regras e teste de integração com PostgreSQL. |

## Uso de IA e acompanhamento dos testes

O projeto é desenvolvido como prática de Python e SQL. Utilizo IA como apoio à revisão, à organização da documentação e à análise de testes. Os cenários do filtro que escrevi na fase JSON continuam registrados no [histórico do projeto](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/dd43857074ac3471b26f1e39e72c83c0d573553f/README.md#teste-em-destaque); a [análise guiada dos testes](docs/revisao-guiada-test_persistencia.md) preserva os registros dessa etapa. O teste PostgreSQL foi executado localmente pelo autor, com apoio à implementação e revisão.

## Escopo e próximos passos

O programa atende ao uso local e individual, com cadastro de uma candidatura por sessão em uma vaga existente e atualização de status. Cadastro/edição de empresas e vagas não fazem parte do menu atual. A V1 será marcada após a revisão da suíte, CI e conferência em clone limpo.

## Documentação e histórico

- [Commit da integração PostgreSQL](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/6a61d0de4d1ad43ba6f0c6b825ff9527c3178c4d).
- [Índice da documentação](docs/README.md) e [CHANGELOG](CHANGELOG.md).
- [Guia de testes](docs/TESTES.md).
- [Estudos SQL com MySQL e PostgreSQL](https://github.com/LuKeT-Dev-Py/estudos-sql).
- [README da versão JSON](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/dd43857074ac3471b26f1e39e72c83c0d573553f/README.md), incluindo suas demonstrações e verificações anteriores. Esses exemplos são históricos, não o fluxo da versão atual.

Autor do projeto: [João Antônio Pires de Campos](https://github.com/LuKeT-Dev-Py).
