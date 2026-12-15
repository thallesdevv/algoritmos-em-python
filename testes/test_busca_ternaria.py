import unittest

from algoritmos.busca_ternaria import busca_ternaria, maximo_unimodal


class TestBuscaTernaria(unittest.TestCase):
    def test_encontra_elemento(self):
        self.assertEqual(busca_ternaria([1, 3, 5, 7, 9, 11], 9), 4)

    def test_todos_os_elementos(self):
        itens = list(range(0, 40, 2))
        for indice, valor in enumerate(itens):
            self.assertEqual(busca_ternaria(itens, valor), indice)

    def test_elemento_ausente(self):
        itens = [1, 3, 5, 7]
        self.assertEqual(busca_ternaria(itens, 4), -1)
        self.assertEqual(busca_ternaria(itens, 0), -1)
        self.assertEqual(busca_ternaria(itens, 8), -1)

    def test_lista_vazia(self):
        self.assertEqual(busca_ternaria([], 1), -1)

    def test_um_elemento(self):
        self.assertEqual(busca_ternaria([42], 42), 0)
        self.assertEqual(busca_ternaria([42], 7), -1)

    def test_duplicados(self):
        itens = [1, 2, 2, 2, 3]
        self.assertEqual(itens[busca_ternaria(itens, 2)], 2)

    def test_negativos(self):
        self.assertEqual(busca_ternaria([-9, -4, -1, 0, 6], -4), 1)

    def test_strings(self):
        self.assertEqual(busca_ternaria(["ana", "bia", "caio"], "caio"), 2)


class TestMaximoUnimodal(unittest.TestCase):
    def test_parabola(self):
        x = maximo_unimodal(lambda x: -(x - 2) ** 2 + 3, -10, 10)
        self.assertAlmostEqual(x, 2, places=6)

    def test_maximo_na_borda(self):
        x = maximo_unimodal(lambda x: x, 0, 1)
        self.assertAlmostEqual(x, 1, places=6)

    def test_intervalo_degenerado(self):
        self.assertEqual(maximo_unimodal(lambda x: x, 3, 3), 3)

    def test_intervalo_invalido(self):
        with self.assertRaises(ValueError):
            maximo_unimodal(lambda x: x, 5, 1)

    def test_precisao_invalida(self):
        with self.assertRaises(ValueError):
            maximo_unimodal(lambda x: x, 0, 1, precisao=0)


if __name__ == "__main__":
    unittest.main()
