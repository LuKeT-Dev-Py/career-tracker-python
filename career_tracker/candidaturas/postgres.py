import os

import psycopg


# Usa o banco configurado no ambiente ou o banco do laboratório.
def conectar():
    return psycopg.connect(dbname=os.getenv("PGDATABASE") or "career_tracker_pg_lab")


# Busca os IDs das vagas com o nome da empresa e o cargo.
def listar_vagas():
    with conectar() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT V.id, E.nome, V.cargo "
                "FROM vagas V LEFT JOIN empresa E ON V.empresa_id = E.id "
                "ORDER BY V.id"
            )
            return cursor.fetchall()


# Converte as linhas do banco em dicionários para a listagem e o filtro.
def _formatar_candidaturas(linhas):
    candidaturas = []
    for id_candidatura, status, vaga_id, cargo, empresa, data_candidatura in linhas:
        candidaturas.append({
            'ID_candidatura': id_candidatura,
            'status': status,
            'ID_vaga': vaga_id,
            'cargo': cargo,
            'empresa': empresa,
            'data_candidatura': data_candidatura.isoformat(),
        })
    return candidaturas


# Busca as candidaturas com o cargo da vaga e o nome da empresa.
def listar_candidaturas():
    with conectar() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT C.id, C.status, C.vaga_id, V.cargo, E.nome, C.data_candidatura "
                "FROM candidatura C "
                "LEFT JOIN VAGAS V "
                "ON C.vaga_id = V.id "
                "LEFT JOIN EMPRESA E "
                "ON V.empresa_id = E.id "
                "ORDER BY E.id"
                )
            return _formatar_candidaturas(cursor.fetchall())


# Busca no banco as candidaturas que têm o status informado.
def filtrar_por_status(status):
    with conectar() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT C.id, C.status, C.vaga_id, V.cargo, E.nome, C.data_candidatura "
                "FROM candidatura C "
                "LEFT JOIN vagas V ON C.vaga_id = V.id "
                "LEFT JOIN empresa E ON V.empresa_id = E.id "
                "WHERE C.status = %s ORDER BY C.id",
                (status,),
            )
            return _formatar_candidaturas(cursor.fetchall())

# Insere a candidatura e devolve o ID gerado pelo PostgreSQL.
def cadastrar_candidatura(status, vaga_id, data_candidatura):
    with conectar() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO candidatura (status, vaga_id, data_candidatura)
                VALUES (%s, %s, %s)
                RETURNING id
                """,
                (status, vaga_id, data_candidatura),
            )
            return cursor.fetchone()[0]

# Atualiza o status pelo ID e retorna quantas linhas foram afetadas.
def atualizar_status(status, id):
    with conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                         '''
                         UPDATE CANDIDATURA 
                         SET status = %s 
                         WHERE id = %s                         
                         ''',
                        (status, id)
                    )
                    return cursor.rowcount
