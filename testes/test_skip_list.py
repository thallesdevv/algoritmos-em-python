import random
import unittest

from algoritmos.skip_list import SkipList


class ContaComparacoes:
    """Inteiro que conta quantas vezes foi comparado com ``<``."""

    total = 0

    def __init__(self, numero):
        self.numero = numero

    def __lt__(self, outro):
        ContaComparacoes.total += 1
        return self.numero < outro.numero

    def __eq__(self, outro):
        return self.numero == outro.numero


class TestSkipList(unittest.TestCase):
    def conferir(self, lista):
        """Confere se cada nível liga, em ordem, exatamente os nós que o têm."""
        nos = []
        atual = lista._cabeca.proximos[0]
        while atual is not None:
            nos.append(atual)
            atual = atual.proximos[0]
        self.assertEqual(len(lista), len(nos))
        for anterior, seguinte in zip(nos, nos[1:]):
            self.assertLess(anterior.valor, seguinte.valor)
        niveis = len(lista._cabeca.proximos)
        self.assertEqual(
            niveis, max((len(no.proximos) for no in nos), default=1)
        )
        for nivel in range(niveis):
            ligados = []
            atual = lista._cabeca.proximos[nivel]
            while atual is not None:
                ligados.append(atual.valor)
                atual = atual.proximos[nivel]
            self.assertEqual(
                ligados, [no.valor for no in nos if len(no.proximos) > nivel]
            )

    def test_percorre_em_ordem(self):
        lista = SkipList([5, 2, 8, 1, 9, 3])
        self.assertEqual(list(lista), [1, 2, 3, 5, 8, 9])
        self.assertEqual(len(lista), 6)
        self.conferir(lista)

    def test_vazia(self):
        lista = SkipList()
        self.assertEqual(list(lista), [])
        self.assertEqual(len(lista), 0)
        self.assertNotIn(1, lista)
        self.assertEqual(lista.intervalo(0, 10), [])
        with self.assertRaises(ValueError):
            lista.remover(1)

    def test_um_elemento(self):
        lista = SkipList([7])
        self.assertIn(7, lista)
        lista.remover(7)
        self.assertEqual(list(lista), [])
        self.conferir(lista)
        self.assertTrue(lista.inserir(7))

    def test_duplicados_nao_sao_guardados(self):
        lista = SkipList([4, 4, 4])
        self.assertEqual(list(lista), [4])
        self.assertFalse(lista.inserir(4))
        self.assertEqual(len(lista), 1)

    def test_negativos_e_strings(self):
        self.assertEqual(list(SkipList([0, -5, 3, -1])), [-5, -1, 0, 3])
        self.assertEqual(
            list(SkipList(["caio", "ana", "bia"])), ["ana", "bia", "caio"]
        )

    def test_remove_primeiro_meio_e_ultimo(self):
        lista = SkipList([1, 2, 3, 4, 5])
        for valor in (1, 3, 5):
            lista.remover(valor)
            self.conferir(lista)
        self.assertEqual(list(lista), [2, 4])

    def test_remover_ausente_nao_altera(self):
        lista = SkipList([1, 3])
        with self.assertRaises(ValueError):
            lista.remover(2)
        self.assertEqual(list(lista), [1, 3])
        self.assertEqual(len(lista), 2)

    def test_nan_e_rejeitado(self):
        lista = SkipList([1.0])
        with self.assertRaises(ValueError):
            lista.inserir(float("nan"))
        self.assertEqual(list(lista), [1.0])

    def test_intervalo(self):
        lista = SkipList([10, 20, 30, 40, 50])
        self.assertEqual(lista.intervalo(20, 40), [20, 30, 40])
        self.assertEqual(lista.intervalo(30, 30), [30])
        self.assertEqual(lista.intervalo(-5, 100), [10, 20, 30, 40, 50])
        self.assertEqual(lista.intervalo(51, 60), [])
        with self.assertRaises(ValueError):
            lista.intervalo(40, 20)

    def test_busca_faz_poucas_comparacoes(self):
        lista = SkipList(map(ContaComparacoes, range(2000)), semente=1)
        ContaComparacoes.total = 0
        for numero in range(2000):
            self.assertIn(ContaComparacoes(numero), lista)
        self.assertLess(ContaComparacoes.total / 2000, 60)

    def test_semente_nao_muda_o_resultado(self):
        itens = [3, 1, 4, 5, 9, 2, 6]
        for semente in range(10):
            with self.subTest(semente=semente):
                lista = SkipList(itens, semente=semente)
                self.assertEqual(list(lista), [1, 2, 3, 4, 5, 6, 9])

    def test_operacoes_aleatorias_contra_conjunto(self):
        sorteio = random.Random(42)
        lista = SkipList(semente=42)
        esperado = set()
        for _ in range(1500):
            valor = sorteio.randint(-60, 60)
            if sorteio.random() < 0.5:
                self.assertEqual(lista.inserir(valor), valor not in esperado)
                esperado.add(valor)
            elif valor in esperado:
                lista.remover(valor)
                esperado.remove(valor)
            self.assertEqual(valor in lista, valor in esperado)
            self.assertEqual(list(lista), sorted(esperado))
            self.conferir(lista)


if __name__ == "__main__":
    unittest.main()
