import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

# Adiciona a pasta do projeto à busca de módulos na execução direta.
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from career_tracker.validacoes.status import validar_status, normalizar_status
from career_tracker.validacoes.cargo import preparar_cargo
from career_tracker.candidaturas.operacoes import (
    salvar_candidaturas, resumir_candidaturas, selecao_valida, filtrar_candidaturas_por_status,
)

class TestPersistencia(unittest.TestCase):
    # Copia o projeto para uma pasta temporária usada pelo teste.
    def setUp(self):
        pasta = TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.raiz = Path(pasta.name)
        self.projeto = self.raiz / "career_tracker"
        origem = Path(__file__).resolve().parents[1]
        for arquivo in origem.rglob("*.py"):
            destino = self.projeto / arquivo.relative_to(origem)
            destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(arquivo, destino)
        self.arquivo = self.projeto / "dados" / "candidaturas_treino.json"
        self.arquivo.parent.mkdir(exist_ok=True)

    # Executa o menu na cópia do projeto e captura a saída.
    def rodar(self, *entradas):
        return subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(self.projeto / "main.py")],
            input="\n".join(entradas) + "\n" if entradas else "",
            text=True,
            encoding="utf-8",
            capture_output=True,
            cwd=self.raiz,
            timeout=5,
        )

    # Confere os dados que o cadastro gravou no arquivo.
    def test_cadastro_grava_no_json(self):
        resultado = self.rodar("1", "São João", "Estágio", " ENVIADA ", "0")

        esperado = [{"empresa": "São João", "cargo": "Estágio", "status": "enviada"}]
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(json.loads(self.arquivo.read_text(encoding="utf-8")), esperado)
        self.assertFalse((self.raiz / self.arquivo.name).exists())

    # Confere se um novo cadastro mantém o registro anterior.
    def test_cadastro_preserva_candidatura_anterior(self):
        anterior = {"empresa": "São João", "cargo": "Estágio", "status": "enviada"}
        self.arquivo.write_text(json.dumps([anterior]), encoding="utf-8")

        resultado = self.rodar("1", "Beta", "Dev Python", "enviada", "0")

        esperado = [anterior, {"empresa": "Beta", "cargo": "Dev Python", "status": "enviada"}]
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(json.loads(self.arquivo.read_text(encoding="utf-8")), esperado)

    # Confere se a alteração escolhida aparece no arquivo salvo.
    def test_edicao_atualiza_candidatura(self):
        anterior = {"empresa": "São João", "cargo": "Estágio", "status": "enviada"}
        outra = {"empresa": "Beta", "cargo": "Dev Python", "status": "enviada"}
        self.arquivo.write_text(json.dumps([anterior, outra]), encoding="utf-8")

        resultado = self.rodar(
            "0",                        # continuar sem cadastrar
            "1", "1", "empresa", "Acme",
            "1", "cargo", "Estágio Python",
            "1", "status", "em análise", " Entrevista ",
            "0",                        # encerrar a edição
        )

        esperado = [
            {"empresa": "Acme", "cargo": "Estágio Python", "status": "entrevista"},
            outra,
        ]
        self.assertIn("Status inválido. Tente novamente.", resultado.stdout)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(json.loads(self.arquivo.read_text(encoding="utf-8")), esperado)

    # Confere se o menu exibe as candidaturas carregadas.
    def test_abertura_recupera_candidaturas(self):
        candidaturas = [
            {"empresa": "Acme", "cargo": "Estágio Python", "status": "entrevista"},
            {"empresa": "Beta", "cargo": "Dev Python", "status": "enviada"},
        ]
        salvo = json.dumps(candidaturas)
        self.arquivo.write_text(salvo, encoding="utf-8")

        resultado = self.rodar("0", "0")

        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn("Candidaturas recuperadas", resultado.stdout)
        self.assertIn("Total de candidaturas: 2", resultado.stdout)
        self.assertIn("Candidaturas em entrevista: 1", resultado.stdout)
        self.assertIn("Empresa: Acme | Cargo: Estágio Python | Status: Entrevista", resultado.stdout)
        self.assertEqual(self.arquivo.read_text(encoding="utf-8"), salvo)

    # Confere o resultado do filtro e compara o arquivo antes e depois.
    def test_filtro_por_status_preserva_json(self):
        candidaturas = [
            {"empresa": "Acme", "cargo": "Estágio Python", "status": "entrevista"},
            {"empresa": "Beta", "cargo": "Dev Python", "status": "enviada"},
        ]
        conteudo_original = json.dumps(candidaturas)
        self.arquivo.write_text(conteudo_original, encoding="utf-8")

        resultado = self.rodar("2", " ENTREVISTA ", "0", "0")

        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn(
            "Candidaturas encontradas: 1\n"
            "Empresa: Acme | Cargo: Estágio Python | Status: Entrevista\n"
            "\n=== Menu ===",
            resultado.stdout,
        )
        self.assertEqual(self.arquivo.read_text(encoding="utf-8"), conteudo_original)

    # Confere se sair sem cadastrar mantém o diretório sem o arquivo.
    def test_primeiro_uso_sem_cadastro_nao_cria_arquivo(self):
        resultado = self.rodar("0")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertFalse(self.arquivo.exists())

    # Confere se o menu aceita e preserva uma lista vazia.
    def test_lista_vazia_valida_e_preservada(self):
        self.arquivo.write_text("[]", encoding="utf-8")
        resultado = self.rodar("0")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn("Total de candidaturas: 0", resultado.stdout)
        self.assertEqual(self.arquivo.read_text(encoding="utf-8"), "[]")

    # Confere a mensagem de erro e se o conteúdo original foi preservado.
    def verificar_arquivo_invalido(self, conteudo, mensagem, codificacao="utf-8"):
        self.arquivo.write_text(conteudo, encoding=codificacao)

        resultado = self.rodar()

        self.assertEqual(resultado.returncode, 1)
        self.assertIn(mensagem, resultado.stdout)
        self.assertNotIn("Traceback", resultado.stderr)
        self.assertEqual(self.arquivo.read_text(encoding=codificacao), conteudo)

    # Testa o aviso e a preservação de arquivos que o leitor JSON rejeita.
    def test_json_vazio_ou_malformado_e_preservado(self):
        for conteudo in ("", "{invalido"):
            with self.subTest(conteudo=conteudo):
                self.verificar_arquivo_invalido(conteudo, "JSON inválido")

    # Testa o aviso e a preservação de arquivos com estrutura inválida.
    def test_json_com_dados_invalidos_e_preservado(self):
        casos = (
            ("null", "lista de candidaturas"),
            ("[1]", "objeto JSON"),
            ('[{"empresa":"Acme","cargo":"Dev"}]', "campo 'status'"),
            ('[{"empresa":"Acme","cargo":"Dev","status":"outro"}]', "status inválido"),
        )
        for conteudo, mensagem in casos:
            with self.subTest(conteudo=conteudo):
                self.verificar_arquivo_invalido(conteudo, mensagem)

    # Confere o tratamento de um arquivo que não pode ser lido em UTF-8.
    def test_arquivo_com_codificacao_invalida_e_preservado(self):
        conteudo = '[{"empresa":"São João","cargo":"Dev","status":"enviada"}]'
        self.verificar_arquivo_invalido(conteudo, "Não foi possível ler", codificacao="latin-1")

    # Confere os avisos para entradas fora das opções do menu.
    def test_menu_rejeita_opcoes_invalidas(self):
        resultado = self.rodar("texto", "4", "0")

        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn("Digite um valor inteiro", resultado.stdout)
        self.assertIn("Digite os valores 1, 2 ou 0", resultado.stdout)

    # Tenta selecionar uma candidatura fora dos limites da lista.
    def test_selecao_invalida_nao_altera_candidatura(self):
        salvo = '[{"empresa":"Acme","cargo":"Dev","status":"enviada"}]'
        self.arquivo.write_text(salvo, encoding="utf-8")

        resultado = self.rodar(
            "0",  # continuar sem cadastrar
            "1",  # abrir a edição
            "2",  # selecionar uma candidatura inexistente
            "0",  # encerrar
        )

        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn("Digite um valor valido para quantidade de vagas cadastradas.", resultado.stdout)
        self.assertEqual(self.arquivo.read_text(encoding="utf-8"), salvo)

    # Confere se uma escolha de campo inválida preserva a candidatura.
    def test_campo_invalido_nao_altera_candidatura(self):
        salvo = '[{"empresa":"Acme","cargo":"Dev","status":"enviada"}]'
        self.arquivo.write_text(salvo, encoding="utf-8")

        resultado = self.rodar(
            "0",      # continuar sem cadastrar
            "1",      # abrir a edição
            "1",      # escolher a primeira candidatura
            "outro",  # informar um campo inválido
            "0",      # encerrar
        )

        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn("Valor invalido.", resultado.stdout)
        self.assertEqual(self.arquivo.read_text(encoding="utf-8"), salvo)

    # Simula uma falha ao substituir o JSON e confere o arquivo anterior.
    def test_falha_na_substituicao_mantem_o_arquivo_anterior(self):
        self.arquivo.write_text("[]", encoding="utf-8")
        with patch("career_tracker.candidaturas.operacoes.os.replace", side_effect=PermissionError("sem acesso")):
            with self.assertRaises(PermissionError):
                salvar_candidaturas([{"empresa": "Acme"}], self.arquivo)
        self.assertEqual(self.arquivo.read_text(encoding="utf-8"), "[]")
        self.assertFalse(list(self.arquivo.parent.glob(".*.tmp")))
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
