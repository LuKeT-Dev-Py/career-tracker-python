from pathlib import Path
import sys
import unittest

# Adiciona a pasta do projeto à busca de módulos na execução direta.
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from career_tracker.validacoes.status import validar_status, normalizar_status
from career_tracker.validacoes.cargo import preparar_cargo
from career_tracker.candidaturas.operacoes import (
    filtrar_candidaturas_por_status, resumir_candidaturas, selecao_valida,
)

class TestResumoCandidaturas(unittest.TestCase):
    # Confere se o resumo conta candidaturas da mesma empresa separadamente.
    def test_resumo_com_empresa_repetida(self):
        candidaturas = [
            {"empresa": "Acme", "cargo": "Estágio", "status": "enviada"},
            {"empresa": "Acme", "cargo": "Dev", "status": "entrevista"},
            {"empresa": "Beta", "cargo": "Suporte", "status": "recusada"},
        ]

        obtido = resumir_candidaturas(candidaturas)
        esperado = {"total": 3, "entrevistas": 1}
        self.assertEqual(obtido, esperado)


class TestSelecaoCandidatura(unittest.TestCase):
    # Testa o primeiro número aceito, o zero e uma posição acima do limite.
    def test_limites(self):
        self.assertEqual(selecao_valida(0, 2), False)
        self.assertEqual(selecao_valida(1, 2), True)
        self.assertEqual(selecao_valida(3, 2), False)


class TestFiltroCandidaturas(unittest.TestCase):
    # Confere se o filtro mantém a ordem das entrevistas.
    def test_filtra_entrevistas_na_ordem_original(self):
        candidatura= [{"empresa": "Aurora","cargo": "Dev Python","status": "entrevista"},
                      {"empresa": "Horizonte","cargo": "Dev SQL","status": "enviada"},
                      {"empresa": "Ipê","cargo": "Dev Juniot","status": "entrevista"}]

        esperado = [{"empresa": "Aurora", "cargo": "Dev Python", "status": "entrevista"},
                     {"empresa": "Ipê", "cargo": "Dev Juniot", "status": "entrevista"}]

        teste = filtrar_candidaturas_por_status(candidatura, ' ENTREVISTA ')
        self.assertEqual(teste, esperado)

    # Confere se o filtro devolve uma lista vazia quando não há resultados.
    def test_filtro_sem_correspondencia(self):
        candidatura= [{"empresa": "Aurora","cargo": "Dev Python","status": "entrevista"},
                      {"empresa": "Horizonte","cargo": "Dev SQL","status": "enviada"},]
        retorno = []
        teste = filtrar_candidaturas_por_status(candidatura, "recusada")
        self.assertEqual(teste, retorno)


class TestPrepararCargo(unittest.TestCase):
    # Testa a limpeza dos espaços e a rejeição de um cargo vazio.
    def test_limpa_texto_e_rejeita_cargo_em_branco(self):
        esperado1 = "Estágio Python"
        esperado2 = None
        teste1 = preparar_cargo(" Estágio Python")
        teste2 = preparar_cargo(" ")
        self.assertEqual(teste1, esperado1)
        self.assertEqual(teste2, esperado2)


class TestNormalizarStatus(unittest.TestCase):
    # Testa a limpeza e a validação do texto do status.
    def test_normaliza_status(self):
        esperado1 = 'entrevista'
        esperado2 = True
        teste1 = normalizar_status(' ENTREVISTA ')
        teste2 = validar_status(teste1)
        self.assertEqual(teste1, esperado1)
        self.assertEqual(teste2, esperado2)

    # Confere se o status em branco é rejeitado na validação.
    def test_rejeita_status_vazio(self):
        status = normalizar_status("")

        self.assertEqual(status, "")
        self.assertEqual(validar_status(status), False)

    # Confere se a validação rejeita um status fora das opções.
    def test_rejeita_status_invalido(self):
        status = normalizar_status("aguardadndo")

        self.assertEqual(status, "aguardadndo")
        self.assertEqual(validar_status(status), False)


if __name__ == "__main__":
    unittest.main()
