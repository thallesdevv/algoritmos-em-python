import random
import unittest

from algoritmos.tabela_esparsa import TabelaEsparsa


class TestTabelaEsparsa(unittest.TestCase):
    def test_minimo_em_intervalos(self):
        tabela = TabelaEsparsa([5, 2, 8, 1, 9, 3])
        self.assertEqual(tabela.minimo(0, 6), 1)
        self.assertEqual(tabela.minimo(0, 3), 2)
        self.assertEqual(tabela.minimo(4, 6), 3)

    def test_intervalo_de_um_elemento(self):
        valores = [7, 3, 9, 4]
        tabela = TabelaEsparsa(valores)
        for i, valor in enumerate(valores):
            self.assertEqual(tabela.minimo(i, i + 1), valor)

    def test_um_elemento(self):
        tabela = TabelaEsparsa([42])
        self.assertEqual(len(tabela), 1)
        self.assertEqual(tabela.minimo(0, 1), 42)

    def test_negativos_e_duplicados(self):
        tabela = TabelaEsparsa([-2, -2, 5, -7, 5, -7])
        self.assertEqual(tabela.minimo(0, 3), -2)
        self.assertEqual(tabela.minimo(0, 6), -7)

    def test_strings(self):
        tabela = TabelaEsparsa(["caio", "ana", "bia"])
        self.assertEqual(tabela.minimo(0, 3), "ana")
        self.assertEqual(tabela.minimo(2, 3), "bia")

    def test_nao_depende_da_lista_original(self):
        valores = [4, 1, 3]
        tabela = TabelaEsparsa(valores)
        valores[0] = -10
        self.assertEqual(tabela.minimo(0, 1), 4)
        self.assertEqual(tabela.minimo(0, 3), 1)

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(7)
        for tamanho in range(1, 35):
            valores = [gerador.randint(-50, 50) for _ in range(tamanho)]
            tabela = TabelaEsparsa(valores)
            for inicio in range(tamanho):
                for fim in range(inicio + 1, tamanho + 1):
                    self.assertEqual(
                        tabela.minimo(inicio, fim), min(valores[inicio:fim])
                    )

    def test_tabela_vazia(self):
        tabela = TabelaEsparsa([])
        self.assertEqual(len(tabela), 0)
        with self.assertRaises(ValueError):
            tabela.minimo(0, 0)

    def test_intervalos_invalidos(self):
        tabela = TabelaEsparsa([1, 2, 3])
        for inicio, fim in [(-1, 2), (0, 4), (2, 1), (1, 1)]:
            with self.subTest(inicio=inicio, fim=fim), self.assertRaises(ValueError):
                tabela.minimo(inicio, fim)


if __name__ == "__main__":
    unittest.main()
