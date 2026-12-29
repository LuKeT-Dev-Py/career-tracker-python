# Testes do Career Tracker

## V1 com PostgreSQL (29/12/2026)

A suíte atual tem **9 testes automatizados em 6 classes: 8 unitários e 1 de integração**. [Execução aprovada no GitHub Actions](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/52554436050) no [commit da V1](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/3d1ec63cdee89e20e28989a7dd63d8011f27f27a).

O [teste de integração](../career_tracker/testes/teste_postgres.py) usa `unittest`, Psycopg e um banco separado chamado `career_tracker_pg_teste`. Ele verifica:

1. Cadastro com status `Enviada` e obtenção do ID gerado pelo PostgreSQL.
2. Leitura do registro em uma nova conexão.
3. Atualização pelo ID, com `rowcount = 1`.
4. Nova leitura em outra conexão, agora com status `Entrevista`.

O teste usa as tabelas e vagas fictícias do [script de inicialização](../career_tracker/dados/inicializar.sql), redireciona a conexão por meio de `patch` para o banco exclusivo de teste e remove a candidatura criada ao final.

### Como executar

Com PostgreSQL local funcionando e Psycopg instalado no interpretador Python, crie um banco vazio exclusivo para testes (não sobrescreva um banco existente). Na raiz do repositório:

```bash
sudo -u postgres createdb -O "$USER" career_tracker_pg_teste
psql -v ON_ERROR_STOP=1 -d career_tracker_pg_teste -f career_tracker/dados/inicializar.sql
python -B -m unittest discover -v -s career_tracker/testes -t .
```

Resultado local relatado pelo autor no VS Code em 28/12/2026:

```text
Ran 1 test in 0.031s
OK
```

[Commit da integração](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/6a61d0de4d1ad43ba6f0c6b825ff9527c3178c4d). O resultado se refere ao teste PostgreSQL executado localmente. Esse resultado é o registro histórico do teste local da integração. A V1 foi validada em 29/12: o autor executou o programa a partir de um clone limpo, confirmou a persistência de um status alterado após reabrir e recusou uma entrada inválida.

## Testes unitários e CI

Os [testes unitários](../career_tracker/testes/test_regras.py) cobrem validação e normalização, seleção, filtro em memória e resumo de candidaturas.

O [workflow](../.github/workflows/tests.yml) instala as dependências fixadas, inicializa um PostgreSQL 16 isolado para os testes e executa a suíte a partir da raiz do repositório com Python 3.12. As credenciais fixas do workflow servem exclusivamente ao contêiner descartável de CI, não são credenciais pessoais nem de produção.

| Classe | Testes | Escopo |
| --- | ---: | --- |
| `TestResumoCandidaturas` | 1 | Resumo com empresas repetidas |
| `TestSelecaoCandidatura` | 1 | Limites de seleção |
| `TestFiltroCandidaturas` | 2 | Filtro em memória, ordem e ausência de resultados |
| `TestPrepararCargo` | 1 | Limpeza de cargo e recusa de campo vazio |
| `TestNormalizarStatus` | 3 | Normalização e rejeição de status vazio ou inválido |
| `TestarPostGres` | 1 | Cadastro e atualização persistentes em conexões separadas |

O teste automatizado do banco não cobre toda a navegação do programa, o filtro SQL ou todos os cenários de falha. A prova manual do clone limpo complementa a suíte.

### Registros de execução

- 29/12/2026: [GitHub Actions](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/52554436050) — 9 testes, `OK` (`Ran 9 tests in 0.031s`).
- 28/12/2026: teste de integração local relatado pelo autor no VS Code, conforme o registro acima.

## Histórico de testes e autoria

- [Guia completo da fase JSON (23/12)](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/dd43857074ac3471b26f1e39e72c83c0d573553f/docs/TESTES.md): cenários, saídas e autoria dos testes naquela versão.
- [Análise guiada de testes](revisao-guiada-test_persistencia.md): registro de aprendizado.
- [README atual](../README.md): funcionalidades e instruções para executar a V1.
