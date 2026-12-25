import random
import unittest
from itertools import combinations

from algoritmos.par_de_pontos_mais_proximo import par_de_pontos_mais_proximo


def distancia_ao_quadrado(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


class TestParDePontosMaisProximo(unittest.TestCase):
    def test_caso_comum(self):
        pontos = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
        self.assertEqual(par_de_pontos_mais_proximo(pontos), ((2, 3), (3, 4)))

    def test_dois_pontos_saem_ordenados(self):
        self.assertEqual(par_de_pontos_mais_proximo([(5, 1), (0, 0)]), ((0, 0), (5, 1)))

    def test_par_dividido_entre_as_metades(self):
        pontos = [(0, 0), (1, 20), (9, 10), (10, 10), (18, 0), (19, 20)]
        self.assertEqual(par_de_pontos_mais_proximo(pontos), ((9, 10), (10, 10)))

    def test_pontos_repetidos(self):
        pontos = [(0, 0), (4, 4), (8, 1), (4, 4), (9, 9)]
        self.assertEqual(par_de_pontos_mais_proximo(pontos), ((4, 4), (4, 4)))

    def test_todos_iguais(self):
        self.assertEqual(par_de_pontos_mais_proximo([(1, 1)] * 10), ((1, 1), (1, 1)))

    def test_mesma_coordenada_x(self):
        pontos = [(0, 0), (0, 10), (0, 17), (0, 30), (0, 22)]
        self.assertEqual(par_de_pontos_mais_proximo(pontos), ((0, 17), (0, 22)))

    def test_negativos_e_decimais(self):
        pontos = [(-5.5, -5.0), (-5.0, -5.0), (0.0, 0.0), (3.5, -2.0)]
        self.assertEqual(par_de_pontos_mais_proximo(pontos), ((-5.5, -5.0), (-5.0, -5.0)))

    def test_inteiros_grandes_sao_exatos(self):
        grande = 10**20
        pontos = [(0, 0), (grande + 1, 0), (2 * grande + 1, 0), (4 * grande, 0)]
        self.assertEqual(
            par_de_pontos_mais_proximo(pontos), ((grande + 1, 0), (2 * grande + 1, 0))
        )

    def test_igual_a_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(300):
            limite = gerador.choice([5, 50, 1000])
            pontos = [
                (gerador.randint(-limite, limite), gerador.randint(-limite, limite))
                for _ in range(gerador.randint(2, 40))
            ]
            esperado = min(distancia_ao_quadrado(a, b) for a, b in combinations(pontos, 2))
            a, b = par_de_pontos_mais_proximo(pontos)
            self.assertEqual(distancia_ao_quadrado(a, b), esperado)
            self.assertIn((a, b), {tuple(sorted(par)) for par in combinations(pontos, 2)})

    def test_aceita_gerador_e_nao_altera_a_entrada(self):
        pontos = [(9, 9), (0, 0), (1, 0)]
        self.assertEqual(par_de_pontos_mais_proximo(p for p in pontos), ((0, 0), (1, 0)))
        par_de_pontos_mais_proximo(pontos)
        self.assertEqual(pontos, [(9, 9), (0, 0), (1, 0)])

    def test_menos_de_dois_pontos(self):
        for pontos in ([], [(1, 1)]):
            with self.subTest(pontos=pontos), self.assertRaises(ValueError):
                par_de_pontos_mais_proximo(pontos)

    def test_coordenadas_nao_finitas(self):
        for invalido in (float("nan"), float("inf")):
            with self.subTest(invalido=invalido), self.assertRaises(ValueError):
                par_de_pontos_mais_proximo([(0, 0), (invalido, 1)])


if __name__ == "__main__":
    unittest.main()
