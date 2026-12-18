import random
import unittest

from algoritmos.quick_sort import particionar, quick_sort


class TestQuickSort(unittest.TestCase):
    def test_ordena_lista_comum(self):
        self.assertEqual(quick_sort([10, 7, 8, 9, 1, 5]), [1, 5, 7, 8, 9, 10])

    def test_lista_vazia(self):
        self.assertEqual(quick_sort([]), [])

    def test_um_elemento(self):
        self.assertEqual(quick_sort([42]), [42])

    def test_dois_elementos(self):
        self.assertEqual(quick_sort([2, 1]), [1, 2])
        self.assertEqual(quick_sort([1, 2]), [1, 2])

    def test_duplicados(self):
        self.assertEqual(quick_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_todos_iguais(self):
        self.assertEqual(quick_sort([7] * 1000), [7] * 1000)

    def test_negativos(self):
        self.assertEqual(quick_sort([0, -5, 3, -1]), [-5, -1, 0, 3])

    def test_ja_ordenada_e_invertida(self):
        self.assertEqual(quick_sort(list(range(2000))), list(range(2000)))
        self.assertEqual(quick_sort(list(range(2000, 0, -1))), list(range(1, 2001)))

    def test_decrescente(self):
        self.assertEqual(quick_sort([2, 9, -1, 5], decrescente=True), [9, 5, 2, -1])

    def test_floats(self):
        self.assertEqual(quick_sort([2.5, -0.5, 1.0]), [-0.5, 1.0, 2.5])

    def test_strings(self):
        self.assertEqual(quick_sort(["caio", "ana", "bia"]), ["ana", "bia", "caio"])

    def test_nao_modifica_entrada(self):
        original = [3, 1, 2]
        quick_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_aceita_tupla_e_gerador(self):
        self.assertEqual(quick_sort((3, 1, 2)), [1, 2, 3])
        self.assertEqual(quick_sort(x for x in [3, 1, 2]), [1, 2, 3])

    def test_aleatorios(self):
        gerador = random.Random(0)
        for _ in range(30):
            itens = [gerador.randint(-50, 50) for _ in range(gerador.randint(0, 80))]
            self.assertEqual(quick_sort(itens), sorted(itens))
            self.assertEqual(
                quick_sort(itens, decrescente=True), sorted(itens, reverse=True)
            )

    def test_particionar(self):
        lista = [5, 1, 9, 5, 2, 5, 7]
        menor, maior = particionar(lista, 0, len(lista) - 1)
        self.assertEqual((menor, maior), (2, 4))
        self.assertTrue(all(x < 5 for x in lista[:menor]))
        self.assertTrue(all(x == 5 for x in lista[menor : maior + 1]))
        self.assertTrue(all(x > 5 for x in lista[maior + 1 :]))

    def test_none_invalido(self):
        with self.assertRaises(ValueError):
            quick_sort(None)

    def test_tipos_incomparaveis(self):
        with self.assertRaises(TypeError):
            quick_sort([1, "a"])


if __name__ == "__main__":
    unittest.main()
