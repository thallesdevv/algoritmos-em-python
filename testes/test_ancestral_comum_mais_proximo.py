import random
import unittest

from algoritmos.ancestral_comum_mais_proximo import AncestralComum


class TestAncestralComum(unittest.TestCase):
    def setUp(self):
        self.lca = AncestralComum({1: [2, 3], 2: [4, 5], 3: [6], 5: [7, 8]}, 1)

    def test_nos_em_ramos_diferentes(self):
        self.assertEqual(self.lca.consultar(7, 6), 1)
        self.assertEqual(self.lca.consultar(4, 8), 2)

    def test_irmaos(self):
        self.assertEqual(self.lca.consultar(7, 8), 5)

    def test_um_no_e_ancestral_do_outro(self):
        self.assertEqual(self.lca.consultar(2, 8), 2)
        self.assertEqual(self.lca.consultar(8, 2), 2)
        self.assertEqual(self.lca.consultar(1, 7), 1)

    def test_mesmo_no(self):
        self.assertEqual(self.lca.consultar(5, 5), 5)

    def test_arvore_de_um_no(self):
        lca = AncestralComum({}, "raiz")
        self.assertEqual(lca.consultar("raiz", "raiz"), "raiz")
        self.assertEqual(lca.distancia("raiz", "raiz"), 0)

    def test_distancia(self):
        self.assertEqual(self.lca.distancia(7, 6), 5)
        self.assertEqual(self.lca.distancia(7, 8), 2)
        self.assertEqual(self.lca.distancia(1, 4), 2)

    def test_arvore_degenerada_profunda(self):
        lca = AncestralComum({i: [i + 1] for i in range(5000)}, 0)
        self.assertEqual(lca.consultar(5000, 1234), 1234)
        self.assertEqual(lca.distancia(5000, 0), 5000)

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for tamanho in (2, 3, 9, 40):
            pais = {no: gerador.randrange(no) for no in range(1, tamanho)}
            arvore = {}
            for no, pai in pais.items():
                arvore.setdefault(pai, []).append(no)
            lca = AncestralComum(arvore, 0)

            def caminho_ate_raiz(no):
                caminho = [no]
                while no in pais:
                    no = pais[no]
                    caminho.append(no)
                return caminho

            for u in range(tamanho):
                ancestrais = set(caminho_ate_raiz(u))
                for v in range(tamanho):
                    esperado = next(n for n in caminho_ate_raiz(v) if n in ancestrais)
                    self.assertEqual(lca.consultar(u, v), esperado)

    def test_no_inexistente(self):
        with self.assertRaises(ValueError):
            self.lca.consultar(1, 99)
        with self.assertRaises(ValueError):
            self.lca.distancia(99, 1)

    def test_no_com_dois_pais(self):
        with self.assertRaises(ValueError):
            AncestralComum({1: [2, 3], 2: [4], 3: [4]}, 1)

    def test_ciclo(self):
        with self.assertRaises(ValueError):
            AncestralComum({1: [2], 2: [1]}, 1)

    def test_no_inalcancavel(self):
        with self.assertRaises(ValueError):
            AncestralComum({1: [2], 3: [4]}, 1)


if __name__ == "__main__":
    unittest.main()
