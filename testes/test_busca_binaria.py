import unittest

from algoritmos.busca_binaria import busca_binaria


class TestBuscaBinaria(unittest.TestCase):
    def test_encontra_elemento(self):
        self.assertEqual(busca_binaria([1, 3, 5, 7, 9], 7), 3)

    def test_primeiro_e_ultimo(self):
        itens = [2, 4, 6, 8]
        self.assertEqual(busca_binaria(itens, 2), 0)
        self.assertEqual(busca_binaria(itens, 8), 3)

    def test_elemento_ausente(self):
        self.assertEqual(busca_binaria([1, 3, 5], 4), -1)

    def test_lista_vazia(self):
        self.assertEqual(busca_binaria([], 1), -1)

    def test_strings(self):
        self.assertEqual(busca_binaria(["ana", "bia", "caio"], "bia"), 1)


if __name__ == "__main__":
    unittest.main()
