import random
import unittest
from itertools import product

from algoritmos.burrows_wheeler import reverter, transformar


def transformar_pela_definicao(texto: str) -> str:
    """Monta a tabela de rotações; serve de referência para textos sem "\\0"."""
    completo = texto + "\0"
    rotacoes = sorted(completo[i:] + completo[:i] for i in range(len(completo)))
    return "".join(rotacao[-1] for rotacao in rotacoes)


class TestTransformar(unittest.TestCase):
    def test_exemplos_conhecidos(self):
        self.assertEqual(transformar("banana"), "annb$aa")
        self.assertEqual(transformar("abracadabra"), "ard$rcaaaabb")

    def test_texto_vazio(self):
        self.assertEqual(transformar(""), "$")

    def test_um_caractere(self):
        self.assertEqual(transformar("a"), "a$")

    def test_caracteres_repetidos(self):
        self.assertEqual(transformar("aaaa"), "aaaa$")

    def test_marcador_e_o_menor_mesmo_com_codigo_maior(self):
        self.assertEqual(transformar("banana", marcador="~"), "annb~aa")
        self.assertEqual(transformar("a b!", marcador="~"), "!ab~ ")

    def test_igual_a_definicao(self):
        gerador = random.Random(42)
        for _ in range(200):
            texto = "".join(gerador.choices("ab cç", k=gerador.randint(0, 30)))
            self.assertEqual(
                transformar(texto, marcador="\0"), transformar_pela_definicao(texto)
            )

    def test_marcador_presente_no_texto(self):
        with self.assertRaises(ValueError):
            transformar("custa R$ 10")

    def test_marcador_de_tamanho_invalido(self):
        for marcador in ("", "$$"):
            with self.subTest(marcador=marcador), self.assertRaises(ValueError):
                transformar("banana", marcador=marcador)


class TestReverter(unittest.TestCase):
    def test_exemplo_conhecido(self):
        self.assertEqual(reverter("annb$aa"), "banana")

    def test_somente_o_marcador(self):
        self.assertEqual(reverter("$"), "")

    def test_ida_e_volta(self):
        textos = ["", "a", "aaaa", "mississippi", "ação e reação", "a\nb\tc 😀"]
        for texto in textos:
            for marcador in ("$", "~", "\0"):
                with self.subTest(texto=texto, marcador=marcador):
                    transformada = transformar(texto, marcador)
                    self.assertEqual(reverter(transformada, marcador), texto)

    def test_aceita_somente_transformadas_validas(self):
        for tamanho in range(5):
            validas = {
                transformar("".join(letras)): "".join(letras)
                for letras in product("ab", repeat=tamanho)
            }
            for letras in product("ab$", repeat=tamanho + 1):
                candidata = "".join(letras)
                with self.subTest(candidata=candidata):
                    if candidata in validas:
                        self.assertEqual(reverter(candidata), validas[candidata])
                    else:
                        with self.assertRaises(ValueError):
                            reverter(candidata)

    def test_marcador_ausente_ou_repetido(self):
        for transformada in ("", "banana", "a$b$"):
            with self.subTest(transformada=transformada):
                with self.assertRaises(ValueError):
                    reverter(transformada)

    def test_marcador_de_tamanho_invalido(self):
        for marcador in ("", "$$"):
            with self.subTest(marcador=marcador), self.assertRaises(ValueError):
                reverter("annb$aa", marcador=marcador)


if __name__ == "__main__":
    unittest.main()
