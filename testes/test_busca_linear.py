import unittest

from algoritmos.busca_linear import busca_linear, busca_linear_todas


class TestBuscaLinear(unittest.TestCase):
    def test_encontra_elemento_em_lista_desordenada(self):
        self.assertEqual(busca_linear([4, 2, 9, 7], 9), 2)

    def test_primeiro_e_ultimo(self):
        itens = [5, 8, 1, 3]
        self.assertEqual(busca_linear(itens, 5), 0)
        self.assertEqual(busca_linear(itens, 3), 3)

    def test_elemento_ausente(self):
        self.assertEqual(busca_linear([1, 3, 5], 4), -1)

    def test_lista_vazia(self):
        self.assertEqual(busca_linear([], 1), -1)
        self.assertEqual(busca_linear_todas([], 1), [])

    def test_um_elemento(self):
        self.assertEqual(busca_linear([7], 7), 0)
        self.assertEqual(busca_linear([7], 8), -1)

    def test_duplicados_retorna_primeira_ocorrencia(self):
        self.assertEqual(busca_linear([2, 6, 6, 6], 6), 1)

    def test_negativos(self):
        self.assertEqual(busca_linear([-3, -1, -7], -7), 2)

    def test_strings_e_tuplas(self):
        self.assertEqual(busca_linear(["ana", "bia", "caio"], "caio"), 2)
        self.assertEqual(busca_linear((1, 2, 3), 2), 1)

    def test_todas_as_ocorrencias(self):
        self.assertEqual(busca_linear_todas([1, 3, 1, 5, 1], 1), [0, 2, 4])
        self.assertEqual(busca_linear_todas([1, 3, 5], 2), [])


if __name__ == "__main__":
    unittest.main()
