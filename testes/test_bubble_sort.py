import random
import unittest

from algoritmos.bubble_sort import bubble_sort


class TestBubbleSort(unittest.TestCase):
    def test_ordena_lista_comum(self):
        self.assertEqual(bubble_sort([5, 1, 4, 2, 8]), [1, 2, 4, 5, 8])

    def test_lista_vazia(self):
        self.assertEqual(bubble_sort([]), [])

    def test_um_elemento(self):
        self.assertEqual(bubble_sort([42]), [42])

    def test_duplicados(self):
        self.assertEqual(bubble_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negativos(self):
        self.assertEqual(bubble_sort([0, -5, 3, -1]), [-5, -1, 0, 3])

    def test_ja_ordenada_e_invertida(self):
        self.assertEqual(bubble_sort([1, 2, 3, 4]), [1, 2, 3, 4])
        self.assertEqual(bubble_sort([4, 3, 2, 1]), [1, 2, 3, 4])

    def test_decrescente(self):
        self.assertEqual(bubble_sort([2, 9, -1, 5], decrescente=True), [9, 5, 2, -1])

    def test_strings(self):
        self.assertEqual(bubble_sort(["caio", "ana", "bia"]), ["ana", "bia", "caio"])

    def test_nao_modifica_entrada(self):
        original = [3, 1, 2]
        bubble_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_aceita_tupla(self):
        self.assertEqual(bubble_sort((3, 1, 2)), [1, 2, 3])

    def test_estavel(self):
        pares = [(2, "a"), (1, "b"), (2, "c"), (1, "d")]

        class Chave:
            def __init__(self, par):
                self.par = par

            def __lt__(self, outro):
                return self.par[0] < outro.par[0]

        ordenados = [c.par for c in bubble_sort(Chave(p) for p in pares)]
        self.assertEqual(ordenados, [(1, "b"), (1, "d"), (2, "a"), (2, "c")])

    def test_aleatorios(self):
        gerador = random.Random(0)
        for _ in range(20):
            itens = [gerador.randint(-100, 100) for _ in range(gerador.randint(0, 30))]
            esperado = sorted(itens)
            self.assertEqual(bubble_sort(itens), esperado)

    def test_none_invalido(self):
        with self.assertRaises(ValueError):
            bubble_sort(None)

    def test_tipos_incomparaveis(self):
        with self.assertRaises(TypeError):
            bubble_sort([1, "a"])


if __name__ == "__main__":
    unittest.main()
