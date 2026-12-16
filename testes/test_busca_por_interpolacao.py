import unittest

from algoritmos.busca_por_interpolacao import busca_por_interpolacao


class TestBuscaPorInterpolacao(unittest.TestCase):
    def test_encontra_elemento(self):
        self.assertEqual(busca_por_interpolacao([10, 20, 30, 40, 50], 40), 3)

    def test_primeiro_e_ultimo(self):
        itens = [2, 4, 6, 8, 10]
        self.assertEqual(busca_por_interpolacao(itens, 2), 0)
        self.assertEqual(busca_por_interpolacao(itens, 10), 4)

    def test_elemento_ausente(self):
        itens = [1, 3, 5, 7]
        self.assertEqual(busca_por_interpolacao(itens, 4), -1)
        self.assertEqual(busca_por_interpolacao(itens, 0), -1)
        self.assertEqual(busca_por_interpolacao(itens, 99), -1)

    def test_lista_vazia(self):
        self.assertEqual(busca_por_interpolacao([], 1), -1)

    def test_um_elemento(self):
        self.assertEqual(busca_por_interpolacao([5], 5), 0)
        self.assertEqual(busca_por_interpolacao([5], 6), -1)

    def test_duplicados_retorna_primeira_ocorrencia(self):
        self.assertEqual(busca_por_interpolacao([1, 2, 2, 2, 3], 2), 1)
        self.assertEqual(busca_por_interpolacao([4, 4, 4, 4], 4), 0)

    def test_negativos_e_floats(self):
        self.assertEqual(busca_por_interpolacao([-10, -5, 0, 5], -5), 1)
        self.assertEqual(busca_por_interpolacao([0.5, 1.5, 2.5], 2.5), 2)

    def test_distribuicao_desigual(self):
        itens = [2**i for i in range(20)]
        for indice, valor in enumerate(itens):
            self.assertEqual(busca_por_interpolacao(itens, valor), indice)
        self.assertEqual(busca_por_interpolacao(itens, 3), -1)

    def test_lista_grande_uniforme(self):
        itens = list(range(0, 3000, 3))
        self.assertEqual(busca_por_interpolacao(itens, 2097), 699)
        self.assertEqual(busca_por_interpolacao(itens, 2098), -1)

    def test_valores_nao_numericos(self):
        with self.assertRaises(ValueError):
            busca_por_interpolacao(["a", "b", "c"], "b")
        with self.assertRaises(ValueError):
            busca_por_interpolacao(["a", "b", "c"], 1)


if __name__ == "__main__":
    unittest.main()
