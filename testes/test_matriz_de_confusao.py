import unittest

from algoritmos.matriz_de_confusao import (
    acuracia,
    f1,
    f1_macro,
    listar_classes,
    matriz_de_confusao,
    precisao,
    revocacao,
)


class TestMatrizDeConfusao(unittest.TestCase):
    def test_linha_e_real_e_coluna_e_prevista(self):
        matriz = matriz_de_confusao(["a", "a", "a"], ["b", "b", "a"], ["a", "b"])
        self.assertEqual(matriz, [[1, 2], [0, 0]])

    def test_tres_classes(self):
        reais = ["gato", "gato", "cao", "cao", "ave", "ave"]
        previstos = ["gato", "cao", "cao", "cao", "gato", "ave"]
        self.assertEqual(
            matriz_de_confusao(reais, previstos), [[1, 1, 0], [0, 2, 0], [1, 0, 1]]
        )

    def test_ordem_das_classes(self):
        self.assertEqual(listar_classes([2, -1, 2], [3, -1, 2]), [2, -1, 3])
        self.assertEqual(matriz_de_confusao([1, 1, 0], [1, 1, 0], [0, 1]), [[1, 0], [0, 2]])
        self.assertEqual(matriz_de_confusao([1, 1, 0], [1, 1, 0], [1, 0]), [[2, 0], [0, 1]])

    def test_classe_sem_amostras(self):
        self.assertEqual(matriz_de_confusao([0], [0], [0, 1]), [[1, 0], [0, 0]])

    def test_entrada_vazia(self):
        self.assertEqual(matriz_de_confusao([], []), [])
        self.assertEqual(matriz_de_confusao([], [], ["a"]), [[0]])

    def test_um_elemento(self):
        self.assertEqual(matriz_de_confusao(["a"], ["a"]), [[1]])

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            matriz_de_confusao([1, 0], [1])
        with self.assertRaises(ValueError):
            matriz_de_confusao([1], [1], [1, 1])
        with self.assertRaises(ValueError):
            matriz_de_confusao([1], [2], [1])
        with self.assertRaises(ValueError):
            matriz_de_confusao([2], [1], [1])


class TestMetricas(unittest.TestCase):
    def test_valores_conhecidos(self):
        # Classe 1: 6 acertos, 2 falsos positivos e 4 falsos negativos.
        matriz = [[8, 2], [4, 6]]
        self.assertAlmostEqual(acuracia(matriz), 0.7)
        self.assertAlmostEqual(precisao(matriz, 1), 6 / 8)
        self.assertAlmostEqual(revocacao(matriz, 1), 6 / 10)
        self.assertAlmostEqual(f1(matriz, 1), 2 / 3)

    def test_f1_e_media_harmonica(self):
        matriz = [[5, 1, 2], [3, 7, 0], [1, 4, 9]]
        for classe in range(3):
            p, r = precisao(matriz, classe), revocacao(matriz, classe)
            self.assertAlmostEqual(f1(matriz, classe), 2 * p * r / (p + r))

    def test_f1_macro_e_media_das_classes(self):
        matriz = [[8, 2], [4, 6]]
        self.assertAlmostEqual(f1_macro(matriz), (16 / 22 + 12 / 18) / 2)

    def test_acuracia_engana_com_classes_desbalanceadas(self):
        reais = ["legitimo"] * 99 + ["spam"]
        matriz = matriz_de_confusao(reais, ["legitimo"] * 100, ["legitimo", "spam"])
        self.assertAlmostEqual(acuracia(matriz), 0.99)
        self.assertEqual(revocacao(matriz, 1), 0.0)
        self.assertEqual(precisao(matriz, 1), 0.0)
        self.assertEqual(f1(matriz, 1), 0.0)
        self.assertLess(f1_macro(matriz), 0.5)

    def test_matriz_sem_amostras(self):
        for matriz in ([], [[0, 0], [0, 0]]):
            with self.assertRaises(ValueError):
                acuracia(matriz)
        with self.assertRaises(ValueError):
            f1_macro([])

    def test_posicao_invalida(self):
        for metrica in (precisao, revocacao, f1):
            for classe in (-1, 2):
                with self.assertRaises(ValueError):
                    metrica([[1, 0], [0, 1]], classe)


if __name__ == "__main__":
    unittest.main()
