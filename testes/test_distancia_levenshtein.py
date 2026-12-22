import unittest
from itertools import product

from algoritmos.distancia_levenshtein import distancia_levenshtein, listar_edicoes


def distancia_ingenua(origem, destino):
    """Definição recursiva direta, usada como referência em textos curtos."""
    if not origem or not destino:
        return len(origem) + len(destino)
    if origem[-1] == destino[-1]:
        return distancia_ingenua(origem[:-1], destino[:-1])
    return 1 + min(
        distancia_ingenua(origem[:-1], destino),
        distancia_ingenua(origem, destino[:-1]),
        distancia_ingenua(origem[:-1], destino[:-1]),
    )


def textos_curtos():
    return ["".join(t) for n in range(4) for t in product("ab", repeat=n)]


class TestDistanciaLevenshtein(unittest.TestCase):
    def test_exemplos_classicos(self):
        self.assertEqual(distancia_levenshtein("kitten", "sitting"), 3)
        self.assertEqual(distancia_levenshtein("saturday", "sunday"), 3)

    def test_uma_edicao_de_cada_tipo(self):
        self.assertEqual(distancia_levenshtein("gato", "pato"), 1)
        self.assertEqual(distancia_levenshtein("gato", "gatos"), 1)
        self.assertEqual(distancia_levenshtein("gato", "ato"), 1)

    def test_textos_vazios(self):
        self.assertEqual(distancia_levenshtein("", ""), 0)
        self.assertEqual(distancia_levenshtein("", "abc"), 3)
        self.assertEqual(distancia_levenshtein("abc", ""), 3)

    def test_textos_iguais(self):
        self.assertEqual(distancia_levenshtein("a", "a"), 0)
        self.assertEqual(distancia_levenshtein("python", "python"), 0)

    def test_nada_em_comum(self):
        self.assertEqual(distancia_levenshtein("abc", "xyzw"), 4)

    def test_caracteres_repetidos(self):
        self.assertEqual(distancia_levenshtein("aaaa", "aa"), 2)

    def test_diferencia_maiusculas_e_acentos(self):
        self.assertEqual(distancia_levenshtein("Ana", "ana"), 1)
        self.assertEqual(distancia_levenshtein("avó", "avô"), 1)

    def test_transposicao_custa_duas_edicoes(self):
        self.assertEqual(distancia_levenshtein("ab", "ba"), 2)

    def test_coincide_com_a_definicao_recursiva(self):
        for origem, destino in product(textos_curtos(), repeat=2):
            with self.subTest(origem=origem, destino=destino):
                self.assertEqual(
                    distancia_levenshtein(origem, destino),
                    distancia_ingenua(origem, destino),
                )


class TestListarEdicoes(unittest.TestCase):
    def test_edicoes_em_ordem(self):
        self.assertEqual(
            listar_edicoes("kitten", "sitting"),
            [("substituir", "k", "s"), ("substituir", "e", "i"), ("inserir", "", "g")],
        )

    def test_textos_vazios(self):
        self.assertEqual(listar_edicoes("", ""), [])
        self.assertEqual(
            listar_edicoes("", "ab"), [("inserir", "", "a"), ("inserir", "", "b")]
        )
        self.assertEqual(
            listar_edicoes("ab", ""), [("remover", "a", ""), ("remover", "b", "")]
        )

    def test_quantidade_de_edicoes_e_a_distancia(self):
        for origem, destino in product(textos_curtos(), repeat=2):
            with self.subTest(origem=origem, destino=destino):
                self.assertEqual(
                    len(listar_edicoes(origem, destino)),
                    distancia_levenshtein(origem, destino),
                )


if __name__ == "__main__":
    unittest.main()
