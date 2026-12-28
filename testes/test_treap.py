import random
import unittest

from algoritmos.treap import Treap


class TestTreap(unittest.TestCase):
    def conferir(self, treap):
        """Confere as prioridades e os tamanhos; retorna a altura da árvore."""

        def visitar(no):
            if no is None:
                return 0, 0
            for filho in (no.esquerda, no.direita):
                if filho is not None:
                    self.assertLessEqual(filho.prioridade, no.prioridade)
            tamanho_esquerda, altura_esquerda = visitar(no.esquerda)
            tamanho_direita, altura_direita = visitar(no.direita)
            tamanho = 1 + tamanho_esquerda + tamanho_direita
            self.assertEqual(no.tamanho, tamanho)
            return tamanho, 1 + max(altura_esquerda, altura_direita)

        return visitar(treap._raiz)[1]

    def test_percorre_em_ordem(self):
        treap = Treap([5, 2, 8, 1, 9, 3])
        self.assertEqual(list(treap), [1, 2, 3, 5, 8, 9])
        self.assertEqual(len(treap), 6)
        self.conferir(treap)

    def test_vazia(self):
        treap = Treap()
        self.assertEqual(list(treap), [])
        self.assertEqual(len(treap), 0)
        self.assertNotIn(1, treap)
        with self.assertRaises(ValueError):
            treap.k_esimo(1)
        with self.assertRaises(ValueError):
            treap.remover(1)

    def test_um_elemento(self):
        treap = Treap([7])
        self.assertEqual(treap.k_esimo(1), 7)
        treap.remover(7)
        self.assertEqual(list(treap), [])
        self.assertTrue(treap.inserir(7))

    def test_duplicados_nao_sao_guardados(self):
        treap = Treap([4, 4, 4])
        self.assertEqual(list(treap), [4])
        self.assertFalse(treap.inserir(4))
        self.assertEqual(len(treap), 1)

    def test_negativos_e_strings(self):
        self.assertEqual(list(Treap([0, -5, 3, -1])), [-5, -1, 0, 3])
        self.assertEqual(list(Treap(["caio", "ana", "bia"])), ["ana", "bia", "caio"])

    def test_remover_ausente_nao_altera(self):
        treap = Treap([1, 3])
        with self.assertRaises(ValueError):
            treap.remover(2)
        self.assertEqual(list(treap), [1, 3])

    def test_nan_e_rejeitado(self):
        treap = Treap([1.0])
        with self.assertRaises(ValueError):
            treap.inserir(float("nan"))
        self.assertEqual(list(treap), [1.0])

    def test_k_esimo(self):
        treap = Treap([50, 10, 40, 20, 30])
        self.assertEqual(
            [treap.k_esimo(k) for k in range(1, 6)], [10, 20, 30, 40, 50]
        )
        for k in (-1, 0, 6):
            with self.subTest(k=k), self.assertRaises(ValueError):
                treap.k_esimo(k)

    def test_entrada_ordenada_fica_balanceada(self):
        treap = Treap(range(2000), semente=1)
        self.assertEqual(list(treap), list(range(2000)))
        self.assertLess(self.conferir(treap), 50)

    def test_semente_nao_muda_o_resultado(self):
        itens = [3, 1, 4, 5, 9, 2, 6]
        for semente in range(10):
            with self.subTest(semente=semente):
                self.assertEqual(
                    list(Treap(itens, semente=semente)), [1, 2, 3, 4, 5, 6, 9]
                )

    def test_operacoes_aleatorias_contra_conjunto(self):
        sorteio = random.Random(42)
        treap = Treap(semente=42)
        esperado = set()
        for _ in range(1500):
            valor = sorteio.randint(-60, 60)
            if sorteio.random() < 0.5:
                self.assertEqual(treap.inserir(valor), valor not in esperado)
                esperado.add(valor)
            elif valor in esperado:
                treap.remover(valor)
                esperado.remove(valor)
            self.assertEqual(valor in treap, valor in esperado)
            self.assertEqual(list(treap), sorted(esperado))
            self.conferir(treap)


if __name__ == "__main__":
    unittest.main()
