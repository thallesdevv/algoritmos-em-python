import unittest

from algoritmos.arvore_de_fenwick import ArvoreDeFenwick


class TestArvoreDeFenwick(unittest.TestCase):
    def test_todos_os_intervalos(self):
        for tamanho in range(18):
            valores = [(i * 7) % 11 - 5 for i in range(tamanho)]
            arvore = ArvoreDeFenwick(valores)
            for inicio in range(tamanho + 1):
                for fim in range(inicio, tamanho + 1):
                    with self.subTest(tamanho=tamanho, inicio=inicio, fim=fim):
                        self.assertEqual(
                            arvore.soma_intervalo(inicio, fim),
                            sum(valores[inicio:fim]),
                        )

    def test_atualizacoes_em_cada_posicao(self):
        valores = [4, 4, -2, 0, 9, 1, 3]
        arvore = ArvoreDeFenwick(valores)
        for indice in range(len(valores)):
            delta = 5 - 3 * indice
            arvore.adicionar(indice, delta)
            valores[indice] += delta
            for quantidade in range(len(valores) + 1):
                self.assertEqual(
                    arvore.soma_prefixo(quantidade), sum(valores[:quantidade])
                )

    def test_arvore_vazia(self):
        arvore = ArvoreDeFenwick()
        self.assertEqual(len(arvore), 0)
        self.assertEqual(arvore.soma_prefixo(0), 0)
        with self.assertRaises(ValueError):
            arvore.adicionar(0, 1)

    def test_um_elemento(self):
        arvore = ArvoreDeFenwick([7])
        arvore.adicionar(0, -10)
        self.assertEqual(arvore.soma_intervalo(0, 1), -3)

    def test_nao_altera_a_lista_original(self):
        valores = [1, 2, 3, 4]
        arvore = ArvoreDeFenwick(valores)
        arvore.adicionar(1, 5)
        self.assertEqual(valores, [1, 2, 3, 4])

    def test_aceita_gerador(self):
        arvore = ArvoreDeFenwick(i * i for i in range(5))
        self.assertEqual(arvore.soma_prefixo(5), 30)

    def test_indices_invalidos(self):
        arvore = ArvoreDeFenwick([1, 2, 3])
        for indice in (-1, 3):
            with self.subTest(indice=indice), self.assertRaises(ValueError):
                arvore.adicionar(indice, 1)
        for quantidade in (-1, 4):
            with self.subTest(quantidade=quantidade), self.assertRaises(ValueError):
                arvore.soma_prefixo(quantidade)
        for inicio, fim in ((2, 1), (-1, 2), (0, 4)):
            with self.subTest(inicio=inicio, fim=fim), self.assertRaises(ValueError):
                arvore.soma_intervalo(inicio, fim)


if __name__ == "__main__":
    unittest.main()
