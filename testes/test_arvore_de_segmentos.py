import operator
import random
import unittest

from algoritmos.arvore_de_segmentos import ArvoreDeSegmentos


class TestArvoreDeSegmentos(unittest.TestCase):
    def test_soma_minimo_e_maximo(self):
        valores = [5, 2, 8, 1, 9, 3]
        self.assertEqual(ArvoreDeSegmentos(valores, operator.add).consultar(1, 5), 20)
        self.assertEqual(ArvoreDeSegmentos(valores, min).consultar(0, 3), 2)
        self.assertEqual(ArvoreDeSegmentos(valores, max).consultar(0, 4), 8)

    def test_atualizar_muda_as_consultas(self):
        arvore = ArvoreDeSegmentos([4, 7, 1, 6], min)
        arvore.atualizar(2, 10)
        self.assertEqual(arvore.consultar(0, 4), 4)
        self.assertEqual(arvore.consultar(2, 3), 10)

    def test_um_elemento(self):
        arvore = ArvoreDeSegmentos([42], max)
        self.assertEqual(arvore.consultar(0, 1), 42)
        arvore.atualizar(0, -3)
        self.assertEqual(arvore.consultar(0, 1), -3)

    def test_negativos_e_duplicados(self):
        arvore = ArvoreDeSegmentos([-2, -2, 5, -7, 5], min)
        self.assertEqual(arvore.consultar(0, 3), -2)
        self.assertEqual(arvore.consultar(0, 5), -7)

    def test_funcao_nao_comutativa_mantem_a_ordem(self):
        texto = "segmentos"
        arvore = ArvoreDeSegmentos(texto, operator.add)
        for inicio in range(len(texto)):
            for fim in range(inicio + 1, len(texto) + 1):
                self.assertEqual(arvore.consultar(inicio, fim), texto[inicio:fim])

    def test_nao_altera_a_lista_original(self):
        valores = [1, 2, 3]
        ArvoreDeSegmentos(valores, max).atualizar(0, 99)
        self.assertEqual(valores, [1, 2, 3])

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(7)
        for tamanho in range(1, 20):
            valores = [gerador.randint(-50, 50) for _ in range(tamanho)]
            somas = ArvoreDeSegmentos(valores, operator.add)
            minimos = ArvoreDeSegmentos(valores, min)
            for _ in range(30):
                indice, novo = gerador.randrange(tamanho), gerador.randint(-50, 50)
                valores[indice] = novo
                somas.atualizar(indice, novo)
                minimos.atualizar(indice, novo)
                inicio = gerador.randrange(tamanho)
                fim = gerador.randint(inicio + 1, tamanho)
                self.assertEqual(somas.consultar(inicio, fim), sum(valores[inicio:fim]))
                self.assertEqual(minimos.consultar(inicio, fim), min(valores[inicio:fim]))

    def test_arvore_vazia(self):
        arvore = ArvoreDeSegmentos([], min)
        self.assertEqual(len(arvore), 0)
        with self.assertRaises(ValueError):
            arvore.consultar(0, 0)
        with self.assertRaises(ValueError):
            arvore.atualizar(0, 1)

    def test_entradas_invalidas(self):
        arvore = ArvoreDeSegmentos([1, 2, 3], min)
        for inicio, fim in [(-1, 2), (0, 4), (2, 1), (1, 1)]:
            with self.subTest(inicio=inicio, fim=fim), self.assertRaises(ValueError):
                arvore.consultar(inicio, fim)
        for indice in (-1, 3):
            with self.subTest(indice=indice), self.assertRaises(ValueError):
                arvore.atualizar(indice, 0)


if __name__ == "__main__":
    unittest.main()
