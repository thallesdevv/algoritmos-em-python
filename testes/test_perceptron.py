import unittest

from algoritmos.perceptron import contar_erros, prever, treinar

ENTRADAS_LOGICAS = [[0, 0], [0, 1], [1, 0], [1, 1]]


class TestPerceptron(unittest.TestCase):
    def test_aprende_funcoes_logicas_separaveis(self):
        for nome, rotulos in (
            ("E", [0, 0, 0, 1]),
            ("OU", [0, 1, 1, 1]),
            ("NAO-E", [1, 1, 1, 0]),
        ):
            with self.subTest(funcao=nome):
                pesos, vies = treinar(ENTRADAS_LOGICAS, rotulos)
                previstos = [prever(pesos, vies, x) for x in ENTRADAS_LOGICAS]
                self.assertEqual(previstos, rotulos)

    def test_xor_nao_e_separavel(self):
        rotulos = [0, 1, 1, 0]
        pesos, vies = treinar(ENTRADAS_LOGICAS, rotulos, epocas=100)
        self.assertGreater(contar_erros(pesos, vies, ENTRADAS_LOGICAS, rotulos), 0)

    def test_valores_negativos_e_amostras_novas(self):
        amostras = [[-3, -2], [-2, -4], [-1, -1], [2, 1], [3, 3], [1, 4]]
        pesos, vies = treinar(amostras, [0, 0, 0, 1, 1, 1])
        self.assertEqual(prever(pesos, vies, [-10, -10]), 0)
        self.assertEqual(prever(pesos, vies, [10, 10]), 1)

    def test_para_quando_converge(self):
        amostras, rotulos = [[-1], [1]], [0, 1]
        self.assertEqual(
            treinar(amostras, rotulos, epocas=2),
            treinar(amostras, rotulos, epocas=10_000),
        )

    def test_uma_amostra(self):
        for rotulo in (0, 1):
            with self.subTest(rotulo=rotulo):
                pesos, vies = treinar([[5]], [rotulo])
                self.assertEqual(prever(pesos, vies, [5]), rotulo)

    def test_amostras_duplicadas(self):
        amostras, rotulos = [[1], [1], [4], [4]], [0, 0, 1, 1]
        pesos, vies = treinar(amostras, rotulos)
        self.assertEqual(contar_erros(pesos, vies, amostras, rotulos), 0)

    def test_duplicadas_com_rotulos_contraditorios(self):
        amostras, rotulos = [[1], [1]], [0, 1]
        pesos, vies = treinar(amostras, rotulos, epocas=10)
        self.assertEqual(contar_erros(pesos, vies, amostras, rotulos), 1)

    def test_zero_epocas_mantem_pesos_nulos(self):
        self.assertEqual(treinar([[1, 2]], [0], epocas=0), ([0.0, 0.0], 0.0))

    def test_nao_modifica_os_dados(self):
        amostras, rotulos = [[-1], [1]], [0, 1]
        treinar(amostras, rotulos)
        self.assertEqual((amostras, rotulos), ([[-1], [1]], [0, 1]))

    def test_dados_invalidos(self):
        for amostras, rotulos in (
            ([], []),
            ([[1]], [0, 1]),
            ([[]], [0]),
            ([[1], [1, 2]], [0, 1]),
            ([[float("nan")]], [0]),
            ([[float("inf")]], [0]),
            ([[1]], [-1]),
        ):
            with self.subTest(amostras=amostras, rotulos=rotulos):
                with self.assertRaises(ValueError):
                    treinar(amostras, rotulos)

    def test_parametros_invalidos(self):
        for parametros in (
            {"taxa": 0},
            {"taxa": -1},
            {"taxa": float("nan")},
            {"epocas": -1},
        ):
            with self.subTest(parametros=parametros):
                with self.assertRaises(ValueError):
                    treinar([[1]], [1], **parametros)

    def test_previsao_com_dimensao_errada(self):
        with self.assertRaises(ValueError):
            prever([1.0, 2.0], 0.0, [1])


if __name__ == "__main__":
    unittest.main()
