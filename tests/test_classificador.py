import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from classificador import SEM_CLASSIFICACAO, classificar, normalizar, pontuar


class TestNormalizar(unittest.TestCase):
    def test_remove_acentos_e_caixa(self):
        self.assertEqual(normalizar("Conexão NÃO"), "conexao nao")

    def test_none_e_vazio(self):
        self.assertEqual(normalizar(None), "")
        self.assertEqual(normalizar(""), "")


class TestClassificar(unittest.TestCase):
    def test_rede(self):
        categoria, confianca, _ = classificar("Sem acesso à rede, VPN caiu")
        self.assertEqual(categoria, "Rede")
        self.assertGreater(confianca, 50)

    def test_acesso(self):
        categoria, _, _ = classificar("Esqueci minha senha e o login bloqueou")
        self.assertEqual(categoria, "Acesso")

    def test_hardware(self):
        categoria, _, _ = classificar("A impressora e o monitor pararam")
        self.assertEqual(categoria, "Hardware")

    def test_software(self):
        categoria, _, _ = classificar("O sistema está lento e travando")
        self.assertEqual(categoria, "Software")

    def test_sem_palavra_chave_nao_chuta(self):
        categoria, confianca, _ = classificar("Preciso de ajuda com uma dúvida")
        self.assertEqual(categoria, SEM_CLASSIFICACAO)
        self.assertEqual(confianca, 0.0)

    def test_texto_vazio(self):
        categoria, confianca, _ = classificar("")
        self.assertEqual(categoria, SEM_CLASSIFICACAO)
        self.assertEqual(confianca, 0.0)

    def test_confianca_entre_0_e_100(self):
        _, confianca, _ = classificar("rede vpn internet senha login")
        self.assertGreaterEqual(confianca, 0)
        self.assertLessEqual(confianca, 100)


class TestPontuar(unittest.TestCase):
    def test_todas_categorias_presentes(self):
        self.assertEqual(
            set(pontuar("rede")),
            {"Rede", "Acesso", "Hardware", "Software"},
        )


if __name__ == "__main__":
    unittest.main()
