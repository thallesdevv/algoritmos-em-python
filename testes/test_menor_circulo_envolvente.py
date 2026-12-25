import random
import unittest
from itertools import combinations
from math import dist, inf, nan, sqrt

from algoritmos.menor_circulo_envolvente import (
    _circulo_por_dois,
    _circulo_por_tres,
    menor_circulo_envolvente,
)


def raio_por_forca_bruta(pontos):
    """Menor raio entre todos os círculos definidos por 2 ou 3 pontos."""
    candidatos = [_circulo_por_dois(a, b) for a, b in combinations(pontos, 2)]
    candidatos += [_circulo_por_tres(*trio) for trio in combinations(pontos, 3)]
    return min(
        raio
        for centro, raio in candidatos
        if all(dist(centro, p) <= raio + 1e-7 for p in pontos)
    )


class TestMenorCirculoEnvolvente(unittest.TestCase):
    def verifica(self, pontos, centro_esperado, raio_esperado):
        centro, raio = menor_circulo_envolvente(pontos)
        self.assertAlmostEqual(centro[0], centro_esperado[0])
        self.assertAlmostEqual(centro[1], centro_esperado[1])
        self.assertAlmostEqual(raio, raio_esperado)

    def test_um_ponto(self):
        self.verifica([(3, -5)], (3, -5), 0)

    def test_dois_pontos_formam_diametro(self):
        self.verifica([(-3, 0), (3, 8)], (0, 4), 5)

    def test_quadrado(self):
        self.verifica([(0, 0), (2, 0), (2, 2), (0, 2)], (1, 1), sqrt(2))

    def test_triangulo_equilatero_usa_tres_pontos(self):
        pontos = [(0, 0), (2, 0), (1, sqrt(3))]
        self.verifica(pontos, (1, sqrt(3) / 3), 2 / sqrt(3))

    def test_triangulo_obtuso_usa_o_maior_lado(self):
        self.verifica([(0, 0), (10, 0), (5, 1)], (5, 0), 5)

    def test_pontos_internos_nao_alteram_o_circulo(self):
        pontos = [(-5, 0), (5, 0), (0, 1), (1, -2), (-3, 3)]
        self.verifica(pontos, (0, 0), 5)

    def test_colineares(self):
        self.verifica([(i, i) for i in range(-4, 5)], (0, 0), 4 * sqrt(2))

    def test_duplicados(self):
        self.verifica([(1, 1)] * 5, (1, 1), 0)
        self.verifica([(0, 0), (4, 0), (0, 0), (4, 0)], (2, 0), 2)

    def test_pontos_longe_da_origem(self):
        d = 1e6
        pontos = [(d, d), (d + 2, d), (d + 2, d + 2), (d, d + 2)]
        self.verifica(pontos, (d + 1, d + 1), sqrt(2))

    def test_nao_altera_a_entrada(self):
        pontos = [(0, 0), (4, 0), (2, 3), (1, 1)]
        copia = list(pontos)
        menor_circulo_envolvente(pontos)
        self.assertEqual(pontos, copia)

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(100):
            pontos = [
                (gerador.randint(-20, 20), gerador.randint(-20, 20))
                for _ in range(gerador.randint(2, 10))
            ]
            with self.subTest(pontos=pontos):
                centro, raio = menor_circulo_envolvente(pontos)
                self.assertTrue(all(dist(centro, p) <= raio + 1e-7 for p in pontos))
                self.assertAlmostEqual(raio, raio_por_forca_bruta(pontos))

    def test_sem_pontos(self):
        with self.assertRaises(ValueError):
            menor_circulo_envolvente([])

    def test_coordenadas_nao_finitas(self):
        for valor in (nan, inf, -inf):
            with self.subTest(valor=valor), self.assertRaises(ValueError):
                menor_circulo_envolvente([(0, 0), (valor, 1)])


if __name__ == "__main__":
    unittest.main()
