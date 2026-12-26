import random
import unittest

from algoritmos.k_vizinhos_mais_proximos import (
    classificar_knn,
    distancia_ao_quadrado,
    vizinhos_mais_proximos,
)


class TestKVizinhosMaisProximos(unittest.TestCase):
    def test_classifica_dois_grupos(self):
        pontos = [(1, 1), (1, 2), (2, 1), (8, 8), (8, 9), (9, 8)]
        rotulos = ["a", "a", "a", "b", "b", "b"]
        self.assertEqual(classificar_knn(pontos, rotulos, (0, 0)), "a")
        self.assertEqual(classificar_knn(pontos, rotulos, (10, 10)), "b")

    def test_maioria_vence_o_mais_proximo(self):
        pontos = [(0,), (2,), (3,)]
        rotulos = ["a", "b", "b"]
        self.assertEqual(classificar_knn(pontos, rotulos, (0,), k=1), "a")
        self.assertEqual(classificar_knn(pontos, rotulos, (0,), k=3), "b")

    def test_empate_na_votacao_escolhe_o_mais_proximo(self):
        pontos = [(5,), (1,), (2,), (4,)]
        rotulos = ["a", "b", "a", "b"]
        self.assertEqual(classificar_knn(pontos, rotulos, (0,), k=4), "b")

    def test_um_unico_ponto(self):
        self.assertEqual(classificar_knn([(3, 3)], ["unico"], (-7, 0), k=1), "unico")

    def test_coordenadas_negativas(self):
        self.assertEqual(distancia_ao_quadrado((-1, -2), (2, 2)), 25)
        self.assertEqual(vizinhos_mais_proximos([(5,), (-4,), (-1,)], (-3,), 2), [1, 2])

    def test_pontos_duplicados_seguem_o_indice(self):
        self.assertEqual(vizinhos_mais_proximos([(1, 1)] * 4, (0, 0), 3), [0, 1, 2])

    def test_igual_a_ordenar_todas_as_distancias(self):
        gerador = random.Random(42)
        for _ in range(50):
            pontos = [
                (gerador.randint(-9, 9), gerador.randint(-9, 9)) for _ in range(30)
            ]
            alvo = (gerador.randint(-9, 9), gerador.randint(-9, 9))
            k = gerador.randint(1, 30)
            esperado = sorted(
                range(30), key=lambda i: (distancia_ao_quadrado(pontos[i], alvo), i)
            )[:k]
            self.assertEqual(vizinhos_mais_proximos(pontos, alvo, k), esperado)

    def test_k_invalido(self):
        for k in (0, -1, 3):
            with self.subTest(k=k), self.assertRaises(ValueError):
                vizinhos_mais_proximos([(0,), (1,)], (0,), k)

    def test_sem_pontos(self):
        with self.assertRaises(ValueError):
            classificar_knn([], [], (0, 0), k=1)

    def test_dimensoes_diferentes(self):
        with self.assertRaises(ValueError):
            classificar_knn([(0, 0)], ["a"], (0, 0, 0), k=1)

    def test_quantidade_de_rotulos_diferente(self):
        with self.assertRaises(ValueError):
            classificar_knn([(0,), (1,)], ["a"], (0,), k=1)


if __name__ == "__main__":
    unittest.main()
