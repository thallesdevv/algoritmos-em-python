import unittest

from algoritmos.busca_exponencial import busca_exponencial


class TestBuscaExponencial(unittest.TestCase):
    def test_encontra_elemento(self):
        self.assertEqual(busca_exponencial([1, 3, 5, 7, 9, 11, 13], 11), 5)

    def test_primeiro_e_ultimo(self):
        itens = [2, 4, 6, 8, 10]
        self.assertEqual(busca_exponencial(itens, 2), 0)
        self.assertEqual(busca_exponencial(itens, 10), 4)

    def test_elemento_ausente(self):
        itens = [1, 3, 5, 7]
        self.assertEqual(busca_exponencial(itens, 4), -1)
        self.assertEqual(busca_exponencial(itens, 0), -1)
        self.assertEqual(busca_exponencial(itens, 99), -1)

    def test_lista_vazia(self):
        self.assertEqual(busca_exponencial([], 1), -1)

    def test_um_elemento(self):
        self.assertEqual(busca_exponencial([5], 5), 0)
        self.assertEqual(busca_exponencial([5], 6), -1)
        self.assertEqual(busca_exponencial([5], 4), -1)

    def test_duplicados_retorna_primeira_ocorrencia(self):
        self.assertEqual(busca_exponencial([1, 2, 2, 2, 3], 2), 1)
        self.assertEqual(busca_exponencial([4, 4, 4, 4], 4), 0)
        self.assertEqual(busca_exponencial([0, 1, 1, 1, 1, 1, 1, 1, 9], 9), 8)

    def test_negativos(self):
        self.assertEqual(busca_exponencial([-10, -5, 0, 5], -5), 1)
        self.assertEqual(busca_exponencial([-10, -5, 0, 5], -7), -1)

    def test_strings(self):
        self.assertEqual(busca_exponencial(["ana", "bia", "caio", "davi"], "davi"), 3)

    def test_todas_as_posicoes_em_lista_grande(self):
        itens = list(range(0, 3000, 3))
        for indice, valor in enumerate(itens):
            self.assertEqual(busca_exponencial(itens, valor), indice)
            self.assertEqual(busca_exponencial(itens, valor + 1), -1)

    def test_alvo_none(self):
        with self.assertRaises(ValueError):
            busca_exponencial([1, 2, 3], None)


if __name__ == "__main__":
    unittest.main()
