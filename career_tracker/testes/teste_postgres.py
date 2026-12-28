from datetime import date
from pathlib import Path
import sys
import psycopg
import unittest
from unittest.mock import patch

# Adiciona a pasta do projeto à busca de módulos na execução direta.
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from career_tracker.candidaturas.postgres import cadastrar_candidatura, atualizar_status


def conect():
    return psycopg.connect(dbname="career_tracker_pg_teste")


class TestarPostGres(unittest.TestCase):
    # Prepara as tabelas e uma vaga para executar o teste em um banco vazio.
    @classmethod
    def setUpClass(cls):
        with conect() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS vagas (
                        id integer PRIMARY KEY
                    )
                """)
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS candidatura (
                        id integer PRIMARY KEY,
                        status varchar(10) NOT NULL,
                        vaga_id integer NOT NULL REFERENCES vagas(id),
                        data_candidatura date NOT NULL
                    )
                """)
                cursor.execute("""
                    INSERT INTO vagas (id)
                    VALUES (%s)
                    ON CONFLICT (id) DO NOTHING
                """, (1,))

    # Consulta o ID e o status em uma nova conexão com o banco de testes.
    def consultar_candidatura(self, id_candidatura):
        with conect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, status FROM candidatura WHERE id = %s",
                    (id_candidatura,),
                )
                return cursor.fetchone()

    # Remove a candidatura criada pelo teste.
    def remover_candidatura(self, id_candidatura):
        with conect() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM candidatura WHERE id = %s",
                    (id_candidatura,),
                )

    # Confere se o cadastro e a atualização persistem entre conexões.
    def test_cadastra_e_atualiza_status_da_mesma_candidatura(self):
        with conect() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT id FROM vagas ORDER BY id LIMIT 1")
                vaga = cursor.fetchone()
                self.assertIsNotNone(vaga, "Cadastre uma vaga no banco de testes.")
                vaga_id = vaga[0]

                cursor.execute("SELECT COALESCE(MAX(id), 0) + 1 FROM candidatura")
                id_candidatura = cursor.fetchone()[0]

        with patch("career_tracker.candidaturas.postgres.conectar", new=conect):
            cadastrar_candidatura("Enviada", id_candidatura, vaga_id, date.today())
            self.addCleanup(self.remover_candidatura, id_candidatura)

            self.assertEqual(
                self.consultar_candidatura(id_candidatura),
                (id_candidatura, "Enviada"),
            )

            resultado = atualizar_status("Entrevista", id_candidatura)
            self.assertEqual(resultado, 1)
            self.assertEqual(
                self.consultar_candidatura(id_candidatura),
                (id_candidatura, "Entrevista"),
            )


if __name__ == "__main__":
    unittest.main()
