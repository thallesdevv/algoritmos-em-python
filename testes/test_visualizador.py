import json
import unittest

from visualizador import gerar_dados


class TestVisualizador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dados = gerar_dados.gerar()

    def test_animacao_de_ordenacao_termina_ordenada(self):
        for algoritmo in self.dados["ordenacao"]["algoritmos"]:
            for caso, gravacao in algoritmo["casos"].items():
                with self.subTest(algoritmo=algoritmo["id"], caso=caso):
                    itens = list(gravacao["entrada"])
                    for _, _, mudancas, *_ in gravacao["passos"]:
                        for posicao, valor in mudancas:
                            itens[posicao] = valor
                    self.assertEqual(itens, sorted(gravacao["entrada"]))
                    self.assertEqual(itens, gravacao["resultado"])

    def test_merge_sort_nunca_perde_itens(self):
        merge = next(a for a in self.dados["ordenacao"]["algoritmos"] if a["id"] == "merge_sort")
        for gravacao in merge["casos"].values():
            itens = list(gravacao["entrada"])
            for _, _, mudancas, *_ in gravacao["passos"]:
                for posicao, valor in mudancas:
                    itens[posicao] = valor
                self.assertEqual(sorted(itens), sorted(gravacao["entrada"]))

    def test_bubble_sort_invertida_faz_todas_as_comparacoes(self):
        bubble = next(a for a in self.dados["ordenacao"]["algoritmos"] if a["id"] == "bubble_sort")
        passos = bubble["casos"]["Invertida"]["passos"]
        self.assertEqual(passos[-1][3], 24 * 23 // 2)

    def test_buscas_encontram_o_alvo(self):
        for algoritmo in self.dados["busca"]["algoritmos"]:
            for caso, gravacao in algoritmo["casos"].items():
                with self.subTest(algoritmo=algoritmo["id"], caso=caso):
                    itens, alvo = gravacao["entrada"], gravacao["alvo"]
                    esperado = itens.index(alvo) if alvo in itens else -1
                    self.assertEqual(gravacao["resultado"], esperado)

    def test_arvore_mostra_todos_os_nos(self):
        for ordem in self.dados["arvore"]["algoritmos"]:
            gravacao = ordem["casos"][""]
            nos = [m[0] for passo in gravacao["passos"] for m in passo[2]]
            self.assertEqual(sorted(nos), sorted(gravacao["entrada"]))

    def test_toda_comparacao_aparece_destacada(self):
        for algoritmo in self.dados["ordenacao"]["algoritmos"]:
            for caso, gravacao in algoritmo["casos"].items():
                with self.subTest(algoritmo=algoritmo["id"], caso=caso):
                    passos = gravacao["passos"]
                    for passo, seguinte in zip(passos, passos[1:]):
                        comparou = seguinte[3] > passo[3]
                        self.assertEqual(bool(passo[5]), comparou)

    def test_bubble_sort_compara_vizinhos(self):
        bubble = self.dados["ordenacao"]["algoritmos"][0]
        for gravacao in bubble["casos"].values():
            for passo in gravacao["passos"]:
                if passo[5]:
                    i = passo[1][1]
                    self.assertEqual(passo[5], [i, i + 1])

    def test_licoes_dizem_a_verdade(self):
        def totais(grupo, caso):
            algoritmos = self.dados[grupo]["algoritmos"]
            return {a["id"]: a["casos"][caso]["passos"][-1][3] for a in algoritmos}

        t = totais("ordenacao", "Embaralhada")
        self.assertEqual(min(t, key=t.get), "merge_sort")
        self.assertLess(t["insertion_sort"], t["quick_sort"])
        repetidos = totais("ordenacao", "Muitos repetidos")
        self.assertLess(repetidos["quick_sort"], t["quick_sort"])
        quase = totais("ordenacao", "Quase ordenada")
        self.assertEqual(min(quase, key=quase.get), "insertion_sort")
        self.assertEqual(quase["selection_sort"], t["selection_sort"])
        invertida = totais("ordenacao", "Invertida")
        self.assertEqual(invertida["bubble_sort"], invertida["insertion_sort"])
        self.assertEqual(min(invertida, key=invertida.get), "merge_sort")
        meio = totais("busca", "No meio")
        self.assertEqual(min(meio, key=meio.get), "busca_ternaria")
        comeco = totais("busca", "No começo")
        self.assertEqual(min(comeco, key=comeco.get), "busca_linear")
        ausente = totais("busca", "Não existe")
        self.assertEqual(ausente["busca_linear"], 32)

    def test_contagem_nao_inclui_as_explicacoes(self):
        fim = self.dados["busca"]["algoritmos"][0]["casos"]["Perto do fim"]
        self.assertEqual(fim["passos"][-1][3], fim["resultado"] + 1)

    def test_dados_js_esta_atualizado(self):
        # Compara código, entradas e totais, mas não cada passo: a ordem exata
        # dos eventos de linha pode variar entre versões do Python.
        def resumir(dados):
            return [
                (a["id"], a["codigo"], caso, g["entrada"], g["passos"][-1][3])
                for grupo in dados.values()
                for a in grupo["algoritmos"]
                for caso, g in a["casos"].items()
            ]

        texto = gerar_dados.DESTINO.read_text(encoding="utf-8")
        gravado = json.loads(texto.split("window.DADOS=", 1)[1].rstrip(";\n"))
        # Passa pelo JSON para que tuplas e listas fiquem iguais.
        atual = json.loads(json.dumps(self.dados))
        self.assertTrue(
            resumir(gravado) == resumir(atual),
            "rode: python -m visualizador.gerar_dados",
        )


if __name__ == "__main__":
    unittest.main()
