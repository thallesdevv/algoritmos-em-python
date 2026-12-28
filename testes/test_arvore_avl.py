import random
import unittest

from algoritmos.arvore_avl import ArvoreAVL


class TestArvoreAVL(unittest.TestCase):
    def verificar_equilibrio(self, arvore):
        """Confere, em todos os nós, a altura guardada e o equilíbrio."""

        def medir(no):
            if no is None:
                return 0
            esquerda, direita = medir(no.esquerda), medir(no.direita)
            self.assertLessEqual(abs(esquerda - direita), 1)
            self.assertEqual(no.altura, 1 + max(esquerda, direita))
            return no.altura

        medir(arvore._raiz)

    def test_percorre_em_ordem(self):
        arvore = ArvoreAVL([5, -2, 8, 0, -7])
        self.assertEqual(list(arvore), [-7, -2, 0, 5, 8])

    def test_arvore_vazia(self):
        arvore = ArvoreAVL()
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
        arvore = ArvoreAVL([4])
        self.assertEqual(arvore.minimo(), 4)
        self.assertEqual(arvore.maximo(), 4)
        self.assertEqual(arvore.altura(), 1)
        arvore.remover(4)
        self.assertEqual(list(arvore), [])
        self.assertTrue(arvore.inserir(9))
        self.assertEqual(list(arvore), [9])

    def test_quatro_casos_de_rotacao(self):
        for itens in ([3, 2, 1], [1, 2, 3], [3, 1, 2], [1, 3, 2]):
            with self.subTest(itens=itens):
                arvore = ArvoreAVL(itens)
                self.assertEqual(arvore._raiz.valor, 2)
                self.assertEqual(arvore.altura(), 2)
                self.assertEqual(list(arvore), [1, 2, 3])
                self.verificar_equilibrio(arvore)

    def test_entrada_ordenada_fica_balanceada(self):
        for itens in (range(1023), range(1022, -1, -1)):
            with self.subTest(itens=itens):
                arvore = ArvoreAVL(itens)
                self.assertEqual(arvore.altura(), 10)
                self.assertEqual(list(arvore), list(range(1023)))
                self.verificar_equilibrio(arvore)

    def test_ignora_duplicados(self):
        arvore = ArvoreAVL([3, 1, 3, 1])
        self.assertFalse(arvore.inserir(3))
        self.assertEqual(list(arvore), [1, 3])
        self.assertEqual(len(arvore), 2)

    def test_minimo_e_maximo(self):
        arvore = ArvoreAVL([5, -2, 8, 6])
        self.assertEqual(arvore.minimo(), -2)
        self.assertEqual(arvore.maximo(), 8)

    def test_remocao_rebalanceia(self):
        arvore = ArvoreAVL([2, 1, 3, 4])
        arvore.remover(1)
        self.assertEqual(arvore._raiz.valor, 3)
        self.assertEqual(arvore.altura(), 2)
        self.assertEqual(list(arvore), [2, 3, 4])

    def test_remocao_com_filho_equilibrado(self):
        arvore = ArvoreAVL([2, 1, 4, 3, 5])
        arvore.remover(1)
        self.assertEqual(list(arvore), [2, 3, 4, 5])
        self.verificar_equilibrio(arvore)

    def test_remove_raiz_com_dois_filhos(self):
        arvore = ArvoreAVL([5, 2, 10, 7, 12])
        arvore.remover(5)
        self.assertEqual(list(arvore), [2, 7, 10, 12])
        self.assertNotIn(5, arvore)
        self.verificar_equilibrio(arvore)

    def test_remover_ausente_nao_altera(self):
        arvore = ArvoreAVL([2, 1, 3])
        with self.assertRaises(ValueError):
            arvore.remover(4)
        self.assertEqual(list(arvore), [1, 2, 3])
        self.assertEqual(len(arvore), 3)

    def test_rejeita_nan(self):
        arvore = ArvoreAVL([1.0])
        with self.assertRaises(ValueError):
            arvore.inserir(float("nan"))
        self.assertEqual(len(arvore), 1)

    def test_strings(self):
        arvore = ArvoreAVL(["caio", "ana", "bia"])
        self.assertEqual(list(arvore), ["ana", "bia", "caio"])

    def test_operacoes_aleatorias_como_conjunto(self):
        gerador = random.Random(42)
        arvore, esperado = ArvoreAVL(), set()
        for _ in range(2000):
            valor = gerador.randint(-60, 60)
            if valor in esperado:
                arvore.remover(valor)
                esperado.remove(valor)
            else:
                self.assertTrue(arvore.inserir(valor))
                esperado.add(valor)
            self.assertEqual(list(arvore), sorted(esperado))
            self.assertEqual(len(arvore), len(esperado))
            self.verificar_equilibrio(arvore)


if __name__ == "__main__":
    unittest.main()
