import random
import unittest

from algoritmos.arvore_binaria_busca import ArvoreBinariaBusca


class TestArvoreBinariaBusca(unittest.TestCase):
    def test_percorre_em_ordem(self):
        arvore = ArvoreBinariaBusca([5, -2, 8, 0, -7])
        self.assertEqual(list(arvore), [-7, -2, 0, 5, 8])

    def test_arvore_vazia(self):
        arvore = ArvoreBinariaBusca()
        self.assertEqual(list(arvore), [])
        self.assertEqual(len(arvore), 0)
        self.assertEqual(arvore.altura(), 0)
        self.assertNotIn(1, arvore)
        with self.assertRaises(ValueError):
            arvore.minimo()
        with self.assertRaises(ValueError):
            arvore.maximo()
        with self.assertRaises(ValueError):
            arvore.remover(1)

    def test_um_elemento(self):
        arvore = ArvoreBinariaBusca([4])
        self.assertEqual(arvore.minimo(), 4)
        self.assertEqual(arvore.maximo(), 4)
        self.assertEqual(arvore.altura(), 1)
        arvore.remover(4)
        self.assertEqual(list(arvore), [])
        self.assertTrue(arvore.inserir(9))
        self.assertEqual(list(arvore), [9])

    def test_ignora_duplicados(self):
        arvore = ArvoreBinariaBusca([3, 1, 3, 1])
        self.assertFalse(arvore.inserir(3))
        self.assertEqual(list(arvore), [1, 3])
        self.assertEqual(len(arvore), 2)

    def test_busca(self):
        arvore = ArvoreBinariaBusca([50, 30, 70, 20, 40])
        for valor in (50, 30, 70, 20, 40):
            self.assertIn(valor, arvore)
        for valor in (10, 35, 60, 80):
            self.assertNotIn(valor, arvore)

    def test_minimo_e_maximo(self):
        arvore = ArvoreBinariaBusca([5, -2, 8, 6])
        self.assertEqual(arvore.minimo(), -2)
        self.assertEqual(arvore.maximo(), 8)

    def test_remove_folha(self):
        arvore = ArvoreBinariaBusca([5, 2, 8])
        arvore.remover(2)
        self.assertEqual(list(arvore), [5, 8])

    def test_remove_no_com_um_filho(self):
        arvore = ArvoreBinariaBusca([5, 2, 1, 8, 9])
        arvore.remover(2)
        arvore.remover(8)
        self.assertEqual(list(arvore), [1, 5, 9])
        self.assertEqual(arvore.altura(), 2)

    def test_remove_raiz_com_dois_filhos(self):
        arvore = ArvoreBinariaBusca([5, 2, 10, 7, 12, 8])
        arvore.remover(5)
        self.assertEqual(list(arvore), [2, 7, 8, 10, 12])
        self.assertNotIn(5, arvore)
        self.assertIn(8, arvore)

    def test_remove_quando_sucessor_e_filho_direto(self):
        arvore = ArvoreBinariaBusca([5, 2, 8, 9])
        arvore.remover(5)
        self.assertEqual(list(arvore), [2, 8, 9])

    def test_remover_ausente_nao_altera(self):
        arvore = ArvoreBinariaBusca([2, 1, 3])
        with self.assertRaises(ValueError):
            arvore.remover(4)
        self.assertEqual(list(arvore), [1, 2, 3])
        self.assertEqual(len(arvore), 3)

    def test_rejeita_nan(self):
        arvore = ArvoreBinariaBusca([1.0])
        with self.assertRaises(ValueError):
            arvore.inserir(float("nan"))
        self.assertEqual(len(arvore), 1)

    def test_strings(self):
        arvore = ArvoreBinariaBusca(["caio", "ana", "bia"])
        self.assertEqual(list(arvore), ["ana", "bia", "caio"])

    def test_entrada_ordenada_nao_estoura_recursao(self):
        arvore = ArvoreBinariaBusca(range(2000))
        self.assertEqual(arvore.altura(), 2000)
        self.assertEqual(list(arvore), list(range(2000)))
        arvore.remover(1999)
        self.assertEqual(arvore.maximo(), 1998)

    def test_operacoes_aleatorias_como_conjunto(self):
        gerador = random.Random(42)
        arvore, esperado = ArvoreBinariaBusca(), set()
        for _ in range(1000):
            valor = gerador.randint(-30, 30)
            if valor in esperado:
                arvore.remover(valor)
                esperado.remove(valor)
            else:
                self.assertTrue(arvore.inserir(valor))
                esperado.add(valor)
            self.assertEqual(list(arvore), sorted(esperado))
            self.assertEqual(len(arvore), len(esperado))


if __name__ == "__main__":
    unittest.main()
