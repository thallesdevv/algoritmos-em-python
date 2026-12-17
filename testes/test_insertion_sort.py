import random
import unittest

from algoritmos.insertion_sort import insertion_sort


class TestInsertionSort(unittest.TestCase):
    def test_ordena_lista_comum(self):
        self.assertEqual(insertion_sort([5, 2, 4, 6, 1, 3]), [1, 2, 3, 4, 5, 6])

    def test_lista_vazia(self):
        self.assertEqual(insertion_sort([]), [])

    def test_um_elemento(self):
        self.assertEqual(insertion_sort([42]), [42])

    def test_duplicados(self):
        self.assertEqual(insertion_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negativos(self):
        self.assertEqual(insertion_sort([0, -5, 3, -1]), [-5, -1, 0, 3])

    def test_ja_ordenada_e_invertida(self):
        self.assertEqual(insertion_sort([1, 2, 3, 4]), [1, 2, 3, 4])
        self.assertEqual(insertion_sort([4, 3, 2, 1]), [1, 2, 3, 4])

    def test_decrescente(self):
        self.assertEqual(
            insertion_sort([2, 9, -1, 5], decrescente=True), [9, 5, 2, -1]
        )

    def test_floats(self):
        self.assertEqual(insertion_sort([2.5, -0.5, 1.0]), [-0.5, 1.0, 2.5])

    def test_strings(self):
        self.assertEqual(
            insertion_sort(["caio", "ana", "bia"]), ["ana", "bia", "caio"]
        )

    def test_nao_modifica_entrada(self):
        original = [3, 1, 2]
        insertion_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_aceita_tupla_e_gerador(self):
        self.assertEqual(insertion_sort((3, 1, 2)), [1, 2, 3])
        self.assertEqual(insertion_sort(x for x in [3, 1, 2]), [1, 2, 3])

    def test_estavel(self):
        pares = [(2, "a"), (1, "b"), (2, "c"), (1, "d")]

        class Chave:
            def __init__(self, par):
                self.par = par

            def __lt__(self, outro):
                return self.par[0] < outro.par[0]

        ordenados = [c.par for c in insertion_sort(Chave(p) for p in pares)]
        self.assertEqual(ordenados, [(1, "b"), (1, "d"), (2, "a"), (2, "c")])

    def test_estavel_decrescente(self):
        pares = [(1, "a"), (2, "b"), (1, "c"), (2, "d")]

        class Chave:
            def __init__(self, par):
                self.par = par

            def __lt__(self, outro):
                return self.par[0] < outro.par[0]

        ordenados = [
            c.par for c in insertion_sort((Chave(p) for p in pares), decrescente=True)
        ]
        self.assertEqual(ordenados, [(2, "b"), (2, "d"), (1, "a"), (1, "c")])

    def test_aleatorios(self):
        gerador = random.Random(0)
        for _ in range(20):
            itens = [gerador.randint(-100, 100) for _ in range(gerador.randint(0, 30))]
            esperado = sorted(itens)
            self.assertEqual(insertion_sort(itens), esperado)

    def test_none_invalido(self):
        with self.assertRaises(ValueError):
            insertion_sort(None)

    def test_tipos_incomparaveis(self):
        with self.assertRaises(TypeError):
            insertion_sort([1, "a"])


if __name__ == "__main__":
    unittest.main()
