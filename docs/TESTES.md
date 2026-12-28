# Testes do Career Tracker

## Versão PostgreSQL em desenvolvimento (28/12/2026)

O [teste de integração](../career_tracker/testes/teste_postgres.py) usa `unittest`, Psycopg e um banco separado chamado `career_tracker_pg_teste`. Ele verifica:

1. Cadastro com status `Enviada`.
2. Leitura do registro em uma nova conexão.
3. Atualização pelo ID, com `rowcount = 1`.
4. Nova leitura em outra conexão, agora com status `Entrevista`.

O teste cria tabelas mínimas e uma vaga fictícia, redireciona a conexão por meio de `patch` para o banco exclusivo de teste e remove a candidatura criada ao final. Use um banco descartável, sem dados pessoais. O teste não equivale à cobertura completa do menu, dos filtros, dos erros de conexão ou de rollback.

### Como executar

Com PostgreSQL local funcionando e Psycopg instalado no interpretador Python, crie um banco vazio exclusivo para testes (não sobrescreva um banco existente). Na raiz do repositório:

```bash
sudo -u postgres createdb -O "$USER" career_tracker_pg_teste
python -B -m unittest -v career_tracker.testes.teste_postgres
```

Resultado local relatado pelo autor no VS Code em 28/12/2026:

```text
Ran 1 test in 0.031s
OK
```

[Commit da integração](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/6a61d0de4d1ad43ba6f0c6b825ff9527c3178c4d). O resultado se refere ao teste PostgreSQL executado localmente. A configuração da suíte e a reprodução em clone limpo serão validadas na V1.

## Suíte anterior e CI

Na fase JSON, a suíte reunia 22 testes em 6 classes: validação, filtro, resumo, seleção, persistência em arquivo e fluxos no terminal. O arquivo [test_persistencia.py](../career_tracker/testes/test_persistencia.py) ainda contém cenários da versão anterior, incluindo testes que executam o antigo menu e consultam JSON.

O [workflow de 28/12](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/52356847981) falhou com `ModuleNotFoundError: No module named 'career_tracker'` ao importar essa suíte. O comando do workflow e os cenários precisam acompanhar a nova estrutura e o armazenamento em PostgreSQL. Não se deve apresentar os 22 testes anteriores como testes aprovados da versão atual.

## Histórico de testes e autoria

- [Guia completo da fase JSON (23/12)](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/dd43857074ac3471b26f1e39e72c83c0d573553f/docs/TESTES.md): cenários, saídas e autoria dos testes naquela versão.
- [Análise guiada de testes](revisao-guiada-test_persistencia.md): registro de aprendizado.
- [README atual](../README.md): funcionalidades e preparação da versão PostgreSQL.
