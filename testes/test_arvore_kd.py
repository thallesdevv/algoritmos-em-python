import random
import unittest

from algoritmos.arvore_kd import ArvoreKD


def distancia(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


class TestArvoreKD(unittest.TestCase):
    def test_vizinho_mais_proximo(self):
        arvore = ArvoreKD(2, [(2, 3), (5, 4), (9, 6), (4, 7), (8, 1), (7, 2)])
        self.assertEqual(arvore.vizinho_mais_proximo((9, 2)), (8, 1))
        self.assertEqual(arvore.vizinho_mais_proximo((5, 4)), (5, 4))

    def test_arvore_vazia(self):
        arvore = ArvoreKD(2)
        self.assertEqual(len(arvore), 0)
        self.assertEqual(list(arvore), [])
        self.assertNotIn((0, 0), arvore)
        self.assertEqual(arvore.buscar_regiao((0, 0), (1, 1)), [])
        with self.assertRaises(ValueError):
            arvore.vizinho_mais_proximo((0, 0))

    def test_um_ponto(self):
        arvore = ArvoreKD(3, [(1, 2, 3)])
        self.assertEqual(arvore.vizinho_mais_proximo((-50, 0, 99)), (1, 2, 3))
        self.assertEqual(arvore.distancia_ao_vizinho((1, 2, 5)), 2.0)

    def test_pontos_repetidos_contam_uma_vez(self):
        arvore = ArvoreKD(2, [(1, 1)] * 2000)
        self.assertEqual(len(arvore), 1)
        self.assertFalse(arvore.inserir((1, 1)))
        self.assertEqual(len(arvore), 1)

    def test_coordenadas_empatadas(self):
        pontos = [(0, y) for y in range(50)] + [(x, 0) for x in range(1, 50)]
        arvore = ArvoreKD(2, pontos)
        self.assertCountEqual(arvore, pontos)
        for ponto in pontos:
            self.assertIn(ponto, arvore)
        self.assertNotIn((1, 1), arvore)

    def test_inserir(self):
        arvore = ArvoreKD(2)
        for ponto in [(3, 3), (1, 5), (3, 1), (-2, -4)]:
            self.assertTrue(arvore.inserir(ponto))
            self.assertIn(ponto, arvore)
        self.assertEqual(len(arvore), 4)
        self.assertEqual(arvore.vizinho_mais_proximo((-3, -3)), (-2, -4))

    def test_insercao_em_ordem_nao_estoura_a_recursao(self):
        arvore = ArvoreKD(1)
        for valor in range(1500):
            arvore.inserir((valor,))
        self.assertEqual(len(list(arvore)), 1500)
        self.assertEqual(arvore.vizinho_mais_proximo((1499.4,)), (1499,))
        self.assertEqual(len(arvore.buscar_regiao((10,), (19,))), 10)

    def test_regiao_inclui_bordas(self):
        arvore = ArvoreKD(2, [(0, 0), (2, 2), (2, 3), (-1, 1)])
        self.assertCountEqual(
            arvore.buscar_regiao((0, 0), (2, 2)), [(0, 0), (2, 2)]
        )
        self.assertEqual(arvore.buscar_regiao((2, 3), (2, 3)), [(2, 3)])

    def test_confere_com_forca_bruta(self):
        gerador = random.Random(42)
        for dimensoes in (1, 2, 3):
            def sortear():
                return tuple(gerador.randint(-15, 15) for _ in range(dimensoes))

            pontos = [sortear() for _ in range(120)]
            arvore = ArvoreKD(dimensoes, pontos[:60])
            for ponto in pontos[60:]:
                arvore.inserir(ponto)
            self.assertCountEqual(arvore, set(pontos))
            for _ in range(100):
                a, b = sortear(), sortear()
                with self.subTest(dimensoes=dimensoes, a=a, b=b):
                    vizinho = arvore.vizinho_mais_proximo(a)
                    self.assertIn(vizinho, pontos)
                    self.assertEqual(
                        distancia(vizinho, a), min(distancia(p, a) for p in pontos)
                    )
                    minimo = tuple(map(min, a, b))
                    maximo = tuple(map(max, a, b))
                    esperado = {
                        p
                        for p in pontos
                        if all(i <= v <= s for i, v, s in zip(minimo, p, maximo))
                    }
                    self.assertCountEqual(
                        arvore.buscar_regiao(minimo, maximo), esperado
                    )

    def test_entradas_invalidas(self):
        for dimensoes in (0, -1, 1.5, True):
            with self.subTest(dimensoes=dimensoes), self.assertRaises(ValueError):
                ArvoreKD(dimensoes)
        with self.assertRaises(ValueError):
            ArvoreKD(2, [(1, 2), (1, 2, 3)])
        arvore = ArvoreKD(2, [(1, 2)])
        with self.assertRaises(ValueError):
            arvore.inserir((float("nan"), 0))
        with self.assertRaises(ValueError):
            arvore.vizinho_mais_proximo((1,))
        with self.assertRaises(ValueError):
            arvore.buscar_regiao((3, 0), (1, 5))


if __name__ == "__main__":
    unittest.main()
