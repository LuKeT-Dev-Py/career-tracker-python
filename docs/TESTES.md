# Testes do Career Tracker

## Versão PostgreSQL em desenvolvimento (28/12/2026)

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

[Commit da integração](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/6a61d0de4d1ad43ba6f0c6b825ff9527c3178c4d). O resultado se refere ao teste PostgreSQL executado localmente. A configuração da suíte e a reprodução em clone limpo serão validadas na V1.

## Testes unitários e CI

Os [testes unitários](../career_tracker/testes/test_regras.py) cobrem validação e normalização, seleção, filtro em memória e resumo de candidaturas.

O [workflow](../.github/workflows/tests.yml) prepara o banco de testes e executa a suíte completa a partir da raiz do repositório.

## Histórico de testes e autoria

- [Guia completo da fase JSON (23/12)](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/dd43857074ac3471b26f1e39e72c83c0d573553f/docs/TESTES.md): cenários, saídas e autoria dos testes naquela versão.
- [Análise guiada de testes](revisao-guiada-test_persistencia.md): registro de aprendizado.
- [README atual](../README.md): funcionalidades e preparação da versão PostgreSQL.
