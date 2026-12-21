import random
import unittest

from algoritmos.bucket_sort import bucket_sort


class TestBucketSort(unittest.TestCase):
    def test_ordena_floats_uniformes(self):
        self.assertEqual(
            bucket_sort([0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51]),
            [0.23, 0.25, 0.32, 0.42, 0.47, 0.51, 0.52],
        )

    def test_ordena_inteiros(self):
        self.assertEqual(
            bucket_sort([29, 25, 3, 49, 9, 37, 21, 43]),
            [3, 9, 21, 25, 29, 37, 43, 49],
        )

    def test_lista_vazia(self):
        self.assertEqual(bucket_sort([]), [])

    def test_um_elemento(self):
        self.assertEqual(bucket_sort([42]), [42])

    def test_todos_iguais(self):
        self.assertEqual(bucket_sort([7, 7, 7]), [7, 7, 7])

    def test_duplicados(self):
        self.assertEqual(bucket_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negativos(self):
        self.assertEqual(bucket_sort([0, -5, 3, -1.5]), [-5, -1.5, 0, 3])

    def test_decrescente(self):
        self.assertEqual(bucket_sort([2, 9, -1, 5], decrescente=True), [9, 5, 2, -1])

    def test_estavel(self):
        # 1 e 1.0 são iguais, mas distinguíveis pelo tipo.
        resultado = bucket_sort([1.0, 0, 1, 2, 1.0])
        self.assertEqual([type(x) for x in resultado], [int, float, int, float, int])
        resultado = bucket_sort([1.0, 0, 1, 2], decrescente=True)
        self.assertEqual([type(x) for x in resultado], [int, float, int, int])

    def test_quantidade_baldes(self):
        itens = [5, 3, 8, 1, 9, 2]
        for k in (1, 2, 3, 100):
            self.assertEqual(bucket_sort(itens, quantidade_baldes=k), [1, 2, 3, 5, 8, 9])

    def test_nao_modifica_entrada(self):
        original = [3, 1, 2]
        bucket_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_aceita_tupla_e_gerador(self):
        self.assertEqual(bucket_sort((3, 1, 2)), [1, 2, 3])
        self.assertEqual(bucket_sort(x for x in [3, 1, 2]), [1, 2, 3])

    def test_extremos_enormes(self):
        self.assertEqual(
            bucket_sort([1e308, -1e308, 0.0, 5e307]), [-1e308, 0.0, 5e307, 1e308]
        )
        self.assertEqual(bucket_sort([10**400, -(10**400), 1]), [-(10**400), 1, 10**400])

    def test_aleatorios(self):
        gerador = random.Random(0)
        for _ in range(30):
            itens = [
                gerador.uniform(-1000, 1000) for _ in range(gerador.randint(0, 300))
            ]
            self.assertEqual(bucket_sort(itens), sorted(itens))
            self.assertEqual(
                bucket_sort(itens, decrescente=True), sorted(itens, reverse=True)
            )

    def test_none_invalido(self):
        with self.assertRaises(ValueError):
            bucket_sort(None)

    def test_nao_numericos_invalidos(self):
        for itens in ([1, "a"], ["b", "a"], [True, False], [1, None]):
            with self.assertRaises(ValueError):
                bucket_sort(itens)

    def test_nan_e_infinito_invalidos(self):
        for itens in ([1.0, float("nan")], [float("inf"), 0.0]):
            with self.assertRaises(ValueError):
                bucket_sort(itens)

    def test_quantidade_baldes_invalida(self):
        for k in (0, -2, 1.5, True):
            with self.assertRaises(ValueError):
                bucket_sort([3, 1], quantidade_baldes=k)


if __name__ == "__main__":
    unittest.main()
