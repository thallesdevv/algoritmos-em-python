import random
import unittest

from algoritmos.mochila_01 import mochila_01, valor_maximo


def forca_bruta(pesos, valores, capacidade):
    melhor = 0
    for mascara in range(2 ** len(pesos)):
        indices = [i for i in range(len(pesos)) if mascara >> i & 1]
        if sum(pesos[i] for i in indices) <= capacidade:
            melhor = max(melhor, sum(valores[i] for i in indices))
    return melhor


class TestMochila01(unittest.TestCase):
    def test_caso_comum(self):
        self.assertEqual(mochila_01([1, 3, 4, 5], [1, 4, 5, 7], 7), (9, [1, 2]))

    def test_escolha_gulosa_nao_e_otima(self):
        # O item 0 tem o melhor valor por peso, mas não faz parte da resposta.
        self.assertEqual(
            mochila_01([10, 20, 30], [60, 100, 120], 50), (220, [1, 2])
        )

    def test_sem_itens(self):
        self.assertEqual(mochila_01([], [], 10), (0, []))
        self.assertEqual(valor_maximo([], [], 10), 0)

    def test_um_item(self):
        self.assertEqual(mochila_01([5], [8], 5), (8, [0]))
        self.assertEqual(mochila_01([5], [8], 4), (0, []))

    def test_item_nao_se_repete(self):
        self.assertEqual(mochila_01([2], [3], 10), (3, [0]))
        self.assertEqual(valor_maximo([2], [3], 10), 3)

    def test_itens_duplicados(self):
        self.assertEqual(mochila_01([2, 2, 2], [3, 3, 3], 4)[0], 6)

    def test_todos_cabem(self):
        self.assertEqual(mochila_01([1, 2, 3], [4, 5, 6], 6), (15, [0, 1, 2]))

    def test_capacidade_zero(self):
        self.assertEqual(mochila_01([1, 2], [4, 5], 0), (0, []))

    def test_peso_zero(self):
        self.assertEqual(mochila_01([0, 1], [4, 5], 0), (4, [0]))
        self.assertEqual(valor_maximo([0, 1], [4, 5], 0), 4)

    def test_valor_negativo_nunca_e_escolhido(self):
        self.assertEqual(mochila_01([1, 1], [-3, 2], 5), (2, [1]))

    def test_entradas_invalidas(self):
        for funcao in (mochila_01, valor_maximo):
            with self.subTest(funcao=funcao.__name__):
                with self.assertRaises(ValueError):
                    funcao([1, 2], [3], 5)
                with self.assertRaises(ValueError):
                    funcao([1], [3], -1)
                with self.assertRaises(ValueError):
                    funcao([-1], [3], 5)

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(100):
            n = gerador.randint(0, 8)
            pesos = [gerador.randint(0, 10) for _ in range(n)]
            valores = [gerador.randint(0, 20) for _ in range(n)]
            capacidade = gerador.randint(0, 30)
            with self.subTest(pesos=pesos, valores=valores, capacidade=capacidade):
                esperado = forca_bruta(pesos, valores, capacidade)
                total, indices = mochila_01(pesos, valores, capacidade)
                self.assertEqual(total, esperado)
                self.assertEqual(valor_maximo(pesos, valores, capacidade), esperado)
                self.assertEqual(sum(valores[i] for i in indices), total)
                self.assertLessEqual(sum(pesos[i] for i in indices), capacidade)


if __name__ == "__main__":
    unittest.main()
