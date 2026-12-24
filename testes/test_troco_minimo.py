import unittest
from itertools import combinations_with_replacement

from algoritmos.troco_minimo import troco_minimo


def menor_quantidade_por_forca_bruta(moedas, valor):
    for quantidade in range(valor + 1):
        for combinacao in combinations_with_replacement(moedas, quantidade):
            if sum(combinacao) == valor:
                return quantidade
    return None


class TestTrocoMinimo(unittest.TestCase):
    def test_caso_comum(self):
        self.assertEqual(troco_minimo([5, 10, 25, 50, 100], 90), [50, 25, 10, 5])

    def test_estrategia_gulosa_falharia(self):
        self.assertEqual(troco_minimo([1, 3, 4], 6), [3, 3])

    def test_valor_zero(self):
        self.assertEqual(troco_minimo([1, 5], 0), [])
        self.assertEqual(troco_minimo([], 0), [])

    def test_sem_moedas(self):
        self.assertIsNone(troco_minimo([], 7))

    def test_troco_impossivel(self):
        self.assertIsNone(troco_minimo([5, 10], 3))
        self.assertIsNone(troco_minimo([4, 6], 9))

    def test_uma_moeda(self):
        self.assertEqual(troco_minimo([7], 7), [7])
        self.assertEqual(troco_minimo([7], 21), [7, 7, 7])

    def test_moedas_repetidas_e_fora_de_ordem(self):
        self.assertEqual(troco_minimo([10, 1, 5, 10, 1], 16), [10, 5, 1])

    def test_aceita_gerador(self):
        self.assertEqual(troco_minimo((moeda for moeda in (1, 3, 4)), 6), [3, 3])

    def test_nao_altera_a_entrada(self):
        moedas = [4, 1, 3]
        troco_minimo(moedas, 6)
        self.assertEqual(moedas, [4, 1, 3])

    def test_compara_com_forca_bruta(self):
        for moedas in ([1, 3, 4], [2, 5], [3, 7, 8], [4, 6]):
            for valor in range(19):
                with self.subTest(moedas=moedas, valor=valor):
                    esperado = menor_quantidade_por_forca_bruta(moedas, valor)
                    troco = troco_minimo(moedas, valor)
                    if esperado is None:
                        self.assertIsNone(troco)
                    else:
                        self.assertEqual(len(troco), esperado)
                        self.assertEqual(sum(troco), valor)
                        self.assertLessEqual(set(troco), set(moedas))

    def test_valor_negativo(self):
        with self.assertRaises(ValueError):
            troco_minimo([1, 5], -1)

    def test_moeda_invalida(self):
        for moedas in ([0, 1], [-5, 10]):
            with self.subTest(moedas=moedas), self.assertRaises(ValueError):
                troco_minimo(moedas, 10)


if __name__ == "__main__":
    unittest.main()
