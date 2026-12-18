import random
import unittest

from algoritmos.radix_sort import ordenar_por_digito, radix_sort


class TestRadixSort(unittest.TestCase):
    def test_ordena_lista_comum(self):
        self.assertEqual(
            radix_sort([170, 45, 75, 90, 802, 24, 2, 66]),
            [2, 24, 45, 66, 75, 90, 170, 802],
        )

    def test_lista_vazia(self):
        self.assertEqual(radix_sort([]), [])

    def test_um_elemento(self):
        self.assertEqual(radix_sort([42]), [42])
        self.assertEqual(radix_sort([-7]), [-7])
        self.assertEqual(radix_sort([0]), [0])

    def test_duplicados(self):
        self.assertEqual(radix_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_todos_iguais(self):
        self.assertEqual(radix_sort([7] * 500), [7] * 500)

    def test_zeros(self):
        self.assertEqual(radix_sort([0, 0, 0]), [0, 0, 0])

    def test_negativos(self):
        self.assertEqual(radix_sort([0, -5, 3, -1]), [-5, -1, 0, 3])
        self.assertEqual(radix_sort([-3, -10, -1, -100]), [-100, -10, -3, -1])

    def test_valores_grandes(self):
        self.assertEqual(
            radix_sort([10**12, 5, 10**6 + 3, 999_999]),
            [5, 999_999, 10**6 + 3, 10**12],
        )

    def test_ja_ordenada_e_invertida(self):
        self.assertEqual(radix_sort(list(range(1000))), list(range(1000)))
        self.assertEqual(radix_sort(list(range(1000, 0, -1))), list(range(1, 1001)))

    def test_decrescente(self):
        self.assertEqual(
            radix_sort([2, 9, -1, 5, 2], decrescente=True), [9, 5, 2, 2, -1]
        )

    def test_outras_bases(self):
        itens = [329, 457, -657, 839, 436, 720, 355, 0]
        esperado = [-657, 0, 329, 355, 436, 457, 720, 839]
        for base in (2, 3, 16, 256, 1000):
            with self.subTest(base=base):
                self.assertEqual(radix_sort(itens, base=base), esperado)

    def test_nao_modifica_entrada(self):
        original = [3, 1, 2]
        radix_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_aceita_tupla_e_gerador(self):
        self.assertEqual(radix_sort((3, 1, 2)), [1, 2, 3])
        self.assertEqual(radix_sort(x for x in [3, 1, 2]), [1, 2, 3])

    def test_aleatorios(self):
        gerador = random.Random(0)
        for _ in range(30):
            itens = [
                gerador.randint(-10_000, 10_000)
                for _ in range(gerador.randint(0, 80))
            ]
            self.assertEqual(radix_sort(itens), sorted(itens))
            self.assertEqual(
                radix_sort(itens, decrescente=True), sorted(itens, reverse=True)
            )

    def test_ordenar_por_digito_estavel(self):
        self.assertEqual(ordenar_por_digito([170, 45, 75, 90], 1), [170, 90, 45, 75])
        self.assertEqual(ordenar_por_digito([21, 12, 11, 22], 10), [12, 11, 21, 22])

    def test_none_invalido(self):
        with self.assertRaises(ValueError):
            radix_sort(None)

    def test_nao_inteiros_invalidos(self):
        for itens in ([1, 2.5], [1, "a"], [True, 0], [None]):
            with self.subTest(itens=itens):
                with self.assertRaises(ValueError):
                    radix_sort(itens)

    def test_base_invalida(self):
        for base in (1, 0, -10, 2.0, True, "10"):
            with self.subTest(base=base):
                with self.assertRaises(ValueError):
                    radix_sort([3, 1, 2], base=base)


if __name__ == "__main__":
    unittest.main()
