import random
import unittest

from algoritmos.counting_sort import contar_ocorrencias, counting_sort


class TestCountingSort(unittest.TestCase):
    def test_ordena_lista_comum(self):
        self.assertEqual(counting_sort([4, 2, 2, 8, 3, 3, 1]), [1, 2, 2, 3, 3, 4, 8])

    def test_lista_vazia(self):
        self.assertEqual(counting_sort([]), [])

    def test_um_elemento(self):
        self.assertEqual(counting_sort([42]), [42])
        self.assertEqual(counting_sort([-7]), [-7])

    def test_dois_elementos(self):
        self.assertEqual(counting_sort([2, 1]), [1, 2])
        self.assertEqual(counting_sort([1, 2]), [1, 2])

    def test_duplicados(self):
        self.assertEqual(counting_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_todos_iguais(self):
        self.assertEqual(counting_sort([7] * 500), [7] * 500)

    def test_negativos(self):
        self.assertEqual(counting_sort([0, -5, 3, -1]), [-5, -1, 0, 3])
        self.assertEqual(counting_sort([-3, -10, -1]), [-10, -3, -1])

    def test_valores_grandes(self):
        self.assertEqual(
            counting_sort([1_000_005, 1_000_000, 1_000_002]),
            [1_000_000, 1_000_002, 1_000_005],
        )

    def test_ja_ordenada_e_invertida(self):
        self.assertEqual(counting_sort(list(range(1000))), list(range(1000)))
        self.assertEqual(
            counting_sort(list(range(1000, 0, -1))), list(range(1, 1001))
        )

    def test_decrescente(self):
        self.assertEqual(
            counting_sort([2, 9, -1, 5, 2], decrescente=True), [9, 5, 2, 2, -1]
        )

    def test_nao_modifica_entrada(self):
        original = [3, 1, 2]
        counting_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_aceita_tupla_e_gerador(self):
        self.assertEqual(counting_sort((3, 1, 2)), [1, 2, 3])
        self.assertEqual(counting_sort(x for x in [3, 1, 2]), [1, 2, 3])

    def test_aleatorios(self):
        gerador = random.Random(0)
        for _ in range(30):
            itens = [gerador.randint(-50, 50) for _ in range(gerador.randint(0, 80))]
            self.assertEqual(counting_sort(itens), sorted(itens))
            self.assertEqual(
                counting_sort(itens, decrescente=True), sorted(itens, reverse=True)
            )

    def test_contar_ocorrencias(self):
        self.assertEqual(contar_ocorrencias([3, 1, 3, 2], 1, 3), [1, 1, 2])
        self.assertEqual(contar_ocorrencias([5], 5, 5), [1])

    def test_none_invalido(self):
        with self.assertRaises(ValueError):
            counting_sort(None)

    def test_nao_inteiros_invalidos(self):
        for itens in ([1, 2.5], [1, "a"], [True, 0], [None]):
            with self.subTest(itens=itens):
                with self.assertRaises(ValueError):
                    counting_sort(itens)


if __name__ == "__main__":
    unittest.main()
