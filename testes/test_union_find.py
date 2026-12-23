import random
import unittest

from algoritmos.union_find import UnionFind


class TestUnionFind(unittest.TestCase):
    def test_vazio(self):
        grupos = UnionFind()
        self.assertEqual(len(grupos), 0)
        self.assertEqual(grupos.quantidade_de_conjuntos(), 0)

    def test_um_elemento(self):
        grupos = UnionFind([-7])
        self.assertEqual(grupos.encontrar(-7), -7)
        self.assertTrue(grupos.conectados(-7, -7))
        self.assertFalse(grupos.unir(-7, -7))
        self.assertEqual(grupos.tamanho(-7), 1)

    def test_elementos_comecam_isolados(self):
        grupos = UnionFind([1, 2, 3])
        self.assertEqual(grupos.quantidade_de_conjuntos(), 3)
        self.assertFalse(grupos.conectados(1, 2))

    def test_uniao_e_transitiva(self):
        grupos = UnionFind("abcde")
        self.assertTrue(grupos.unir("a", "b"))
        self.assertTrue(grupos.unir("c", "d"))
        self.assertFalse(grupos.conectados("a", "d"))
        self.assertTrue(grupos.unir("b", "c"))
        self.assertTrue(grupos.conectados("a", "d"))
        self.assertFalse(grupos.conectados("a", "e"))
        self.assertEqual(grupos.tamanho("d"), 4)
        self.assertEqual(grupos.quantidade_de_conjuntos(), 2)

    def test_uniao_repetida_nao_altera(self):
        grupos = UnionFind([1, 2])
        self.assertTrue(grupos.unir(1, 2))
        self.assertFalse(grupos.unir(2, 1))
        self.assertEqual(grupos.tamanho(1), 2)
        self.assertEqual(grupos.quantidade_de_conjuntos(), 1)

    def test_itens_duplicados(self):
        grupos = UnionFind([1, 1, 2])
        self.assertEqual(len(grupos), 2)
        self.assertEqual(grupos.quantidade_de_conjuntos(), 2)

    def test_adicionar_existente_preserva_conjunto(self):
        grupos = UnionFind([1, 2])
        grupos.unir(1, 2)
        self.assertFalse(grupos.adicionar(2))
        self.assertTrue(grupos.adicionar(3))
        self.assertTrue(grupos.conectados(1, 2))
        self.assertEqual(grupos.quantidade_de_conjuntos(), 2)

    def test_elemento_desconhecido(self):
        grupos = UnionFind([1])
        for operacao in (
            lambda: grupos.encontrar(9),
            lambda: grupos.tamanho(9),
            lambda: grupos.unir(1, 9),
            lambda: grupos.conectados(9, 1),
        ):
            with self.assertRaises(ValueError):
                operacao()
        self.assertEqual(len(grupos), 1)

    def test_nan_e_rejeitado(self):
        with self.assertRaises(ValueError):
            UnionFind([1.0, float("nan")])

    def test_compressao_de_caminho(self):
        grupos = UnionFind(range(4))
        grupos._pai = {0: 0, 1: 0, 2: 1, 3: 2}
        self.assertEqual(grupos.encontrar(3), 0)
        self.assertEqual(grupos._pai, {0: 0, 1: 0, 2: 0, 3: 0})

    def test_compara_com_conjuntos_ingenuos(self):
        gerador = random.Random(42)
        grupos = UnionFind(range(40))
        esperado = {item: {item} for item in range(40)}
        for _ in range(60):
            a, b = gerador.randrange(40), gerador.randrange(40)
            separados = esperado[a] is not esperado[b]
            self.assertEqual(grupos.unir(a, b), separados)
            if separados:
                uniao = esperado[a] | esperado[b]
                for item in uniao:
                    esperado[item] = uniao
            for x in range(40):
                self.assertEqual(grupos.tamanho(x), len(esperado[x]))
                self.assertEqual(grupos.conectados(a, x), x in esperado[a])
            distintos = {id(conjunto) for conjunto in esperado.values()}
            self.assertEqual(grupos.quantidade_de_conjuntos(), len(distintos))


if __name__ == "__main__":
    unittest.main()
