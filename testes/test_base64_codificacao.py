import base64
import unittest

from algoritmos.base64_codificacao import codificar_base64, decodificar_base64


class TestBase64Codificacao(unittest.TestCase):
    def test_vetores_da_rfc_4648(self):
        vetores = {
            b"": "",
            b"f": "Zg==",
            b"fo": "Zm8=",
            b"foo": "Zm9v",
            b"foob": "Zm9vYg==",
            b"fooba": "Zm9vYmE=",
            b"foobar": "Zm9vYmFy",
        }
        for dados, texto in vetores.items():
            with self.subTest(dados=dados):
                self.assertEqual(codificar_base64(dados), texto)
                self.assertEqual(decodificar_base64(texto), dados)

    def test_usa_mais_e_barra(self):
        self.assertEqual(codificar_base64(b"\xfb\xff\xfe"), "+//+")
        self.assertEqual(decodificar_base64("+//+"), b"\xfb\xff\xfe")

    def test_preserva_bytes_nulos(self):
        for tamanho in range(1, 7):
            with self.subTest(tamanho=tamanho):
                dados = b"\x00" * tamanho
                self.assertEqual(decodificar_base64(codificar_base64(dados)), dados)

    def test_texto_com_acentos(self):
        dados = "ação e coração".encode("utf-8")
        self.assertEqual(decodificar_base64(codificar_base64(dados)), dados)

    def test_igual_a_biblioteca_padrao(self):
        todos = bytes(range(256))
        for tamanho in range(257):
            dados = todos[:tamanho]
            esperado = base64.b64encode(dados).decode("ascii")
            self.assertEqual(codificar_base64(dados), esperado)
            self.assertEqual(decodificar_base64(esperado), dados)

    def test_tamanho_invalido(self):
        for texto in ("Z", "Zg", "Zg=", "Zm9vY"):
            with self.subTest(texto=texto), self.assertRaises(ValueError):
                decodificar_base64(texto)

    def test_caractere_invalido(self):
        for texto in ("Zm9*", "Zm 9", "Zm9-", "Zmç="):
            with self.subTest(texto=texto), self.assertRaises(ValueError):
                decodificar_base64(texto)

    def test_preenchimento_no_lugar_errado(self):
        for texto in ("====", "Z===", "=Zm9", "Zg==Zm9v"):
            with self.subTest(texto=texto), self.assertRaises(ValueError):
                decodificar_base64(texto)

    def test_bits_finais_diferentes_de_zero(self):
        for texto in ("Zh==", "Zm9="):
            with self.subTest(texto=texto), self.assertRaises(ValueError):
                decodificar_base64(texto)


if __name__ == "__main__":
    unittest.main()
