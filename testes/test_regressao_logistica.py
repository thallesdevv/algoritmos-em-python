import unittest

from algoritmos.regressao_logistica import (
    prever_classe,
    prever_probabilidade,
    sigmoide,
    treinar,
)


class TestSigmoide(unittest.TestCase):
    def test_simetria(self):
        for z in (0.0, 0.5, 3.0, 10.0):
            self.assertAlmostEqual(sigmoide(z) + sigmoide(-z), 1.0)

    def test_extremos_nao_estouram(self):
        self.assertEqual(sigmoide(10_000), 1.0)
        self.assertEqual(sigmoide(-10_000), 0.0)


class TestRegressaoLogistica(unittest.TestCase):
    def test_separa_uma_caracteristica_com_negativos(self):
        amostras = [[-3], [-2], [-1], [1], [2], [3]]
        rotulos = [0, 0, 0, 1, 1, 1]
        pesos, vies = treinar(amostras, rotulos)
        self.assertEqual([prever_classe(pesos, vies, a) for a in amostras], rotulos)
        self.assertAlmostEqual(vies, 0.0)

    def test_porta_logica_e(self):
        amostras = [[0, 0], [0, 1], [1, 0], [1, 1]]
        rotulos = [0, 0, 0, 1]
        pesos, vies = treinar(amostras, rotulos, taxa=1.0, epocas=2000)
        self.assertEqual([prever_classe(pesos, vies, a) for a in amostras], rotulos)

    def test_primeira_epoca_calculada_a_mao(self):
        # Com pesos nulos a previsão é 0,5; os erros são 0,5 e -0,5.
        pesos, vies = treinar([[1], [3]], [0, 1], taxa=1.0, epocas=1)
        self.assertAlmostEqual(pesos[0], 0.5)
        self.assertAlmostEqual(vies, 0.0)

    def test_duplicados_convergem_para_a_proporcao(self):
        # Em cada grupo de amostras iguais, a probabilidade ótima é a
        # proporção de rótulos 1: 1/4 em x=0 e 3/4 em x=1.
        amostras = [[0]] * 4 + [[1]] * 4
        rotulos = [0, 0, 0, 1, 0, 1, 1, 1]
        pesos, vies = treinar(amostras, rotulos, taxa=1.0, epocas=2000)
        self.assertAlmostEqual(prever_probabilidade(pesos, vies, [0]), 0.25)
        self.assertAlmostEqual(prever_probabilidade(pesos, vies, [1]), 0.75)

    def test_uma_amostra(self):
        pesos, vies = treinar([[2]], [1])
        self.assertGreater(prever_probabilidade(pesos, vies, [2]), 0.9)

    def test_limiar(self):
        self.assertEqual(prever_classe([1.0], 0.0, [0]), 1)
        self.assertEqual(prever_classe([1.0], 0.0, [0], limiar=0.6), 0)

    def test_nao_altera_a_entrada(self):
        amostras, rotulos = [[1, 2], [3, 4]], [0, 1]
        treinar(amostras, rotulos, epocas=5)
        self.assertEqual(amostras, [[1, 2], [3, 4]])
        self.assertEqual(rotulos, [0, 1])

    def test_treino_com_entradas_invalidas(self):
        casos = [
            ([], [], {}),
            ([[1], [2]], [0], {}),
            ([[]], [0], {}),
            ([[1], [2, 3]], [0, 1], {}),
            ([[float("nan")]], [0], {}),
            ([[1]], [2], {}),
            ([[1]], [1], {"taxa": 0}),
            ([[1]], [1], {"epocas": -1}),
        ]
        for amostras, rotulos, opcoes in casos:
            with self.subTest(amostras=amostras, rotulos=rotulos, opcoes=opcoes):
                with self.assertRaises(ValueError):
                    treinar(amostras, rotulos, **opcoes)

    def test_previsao_com_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            prever_probabilidade([1.0], 0.0, [1, 2])
        with self.assertRaises(ValueError):
            prever_classe([1.0], 0.0, [1], limiar=1.5)


if __name__ == "__main__":
    unittest.main()
