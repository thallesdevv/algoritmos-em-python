import unittest

from algoritmos.corte_de_haste import melhores_cortes, receita_maxima

PRECOS = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]


def receita_por_forca_bruta(precos, comprimento):
    if comprimento == 0:
        return 0
    return max(
        precos[pedaco - 1] + receita_por_forca_bruta(precos, comprimento - pedaco)
        for pedaco in range(1, min(comprimento, len(precos)) + 1)
    )


class TestCorteDeHaste(unittest.TestCase):
    def test_exemplo_classico(self):
        esperadas = [0, 1, 5, 8, 10, 13, 17, 18, 22, 25, 30]
        for comprimento, esperada in enumerate(esperadas):
            with self.subTest(comprimento=comprimento):
                self.assertEqual(receita_maxima(PRECOS, comprimento), esperada)

    def test_haste_vazia(self):
        self.assertEqual(receita_maxima(PRECOS, 0), 0)
        self.assertEqual(melhores_cortes([], 0), [])

    def test_um_unico_preco(self):
        self.assertEqual(receita_maxima([3], 4), 12)
        self.assertEqual(melhores_cortes([3], 4), [1, 1, 1, 1])

    def test_melhor_nao_cortar(self):
        self.assertEqual(melhores_cortes(PRECOS, 10), [10])

    def test_haste_maior_que_a_tabela(self):
        self.assertEqual(receita_maxima([1, 5, 8], 7), 18)
        self.assertEqual(melhores_cortes([1, 5, 8], 7), [2, 2, 3])

    def test_empate_prefere_pedacos_menores(self):
        self.assertEqual(melhores_cortes([2, 4, 6], 3), [1, 1, 1])

    def test_precos_zerados(self):
        self.assertEqual(receita_maxima([0, 0], 3), 0)
        self.assertEqual(sum(melhores_cortes([0, 0], 3)), 3)

    def test_cortes_somam_comprimento_e_receita(self):
        for comprimento in range(25):
            with self.subTest(comprimento=comprimento):
                cortes = melhores_cortes(PRECOS, comprimento)
                self.assertEqual(sum(cortes), comprimento)
                self.assertEqual(
                    sum(PRECOS[corte - 1] for corte in cortes),
                    receita_maxima(PRECOS, comprimento),
                )

    def test_compara_com_forca_bruta(self):
        for precos in ([4, 1, 9, 9], [2, 7, 3, 15, 16], [0, 3, 0, 5]):
            for comprimento in range(10):
                with self.subTest(precos=precos, comprimento=comprimento):
                    self.assertEqual(
                        receita_maxima(precos, comprimento),
                        receita_por_forca_bruta(precos, comprimento),
                    )

    def test_entradas_invalidas(self):
        for precos, comprimento in (([1, 2], -1), ([], 3), ([1, -2], 2)):
            for funcao in (receita_maxima, melhores_cortes):
                with self.subTest(funcao=funcao.__name__, precos=precos):
                    with self.assertRaises(ValueError):
                        funcao(precos, comprimento)


if __name__ == "__main__":
    unittest.main()
