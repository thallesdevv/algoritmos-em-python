import json
import unittest

from visualizador import gerar_dados


class TestVisualizador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dados = gerar_dados.gerar()

    def test_animacao_de_ordenacao_termina_ordenada(self):
        for algoritmo in self.dados["ordenacao"]:
            for caso, gravacao in algoritmo["casos"].items():
                with self.subTest(algoritmo=algoritmo["id"], caso=caso):
                    itens = list(gravacao["entrada"])
                    for _, _, mudancas, _ in gravacao["passos"]:
                        for posicao, valor in mudancas:
                            itens[posicao] = valor
                    self.assertEqual(itens, sorted(gravacao["entrada"]))
                    self.assertEqual(itens, gravacao["resultado"])

    def test_merge_sort_nunca_perde_itens(self):
        merge = next(a for a in self.dados["ordenacao"] if a["id"] == "merge_sort")
        for gravacao in merge["casos"].values():
            itens = list(gravacao["entrada"])
            for _, _, mudancas, _ in gravacao["passos"]:
                for posicao, valor in mudancas:
                    itens[posicao] = valor
                self.assertEqual(sorted(itens), sorted(gravacao["entrada"]))

    def test_bubble_sort_invertida_faz_todas_as_comparacoes(self):
        bubble = next(a for a in self.dados["ordenacao"] if a["id"] == "bubble_sort")
        passos = bubble["casos"]["Invertida"]["passos"]
        self.assertEqual(passos[-1][3], 24 * 23 // 2)

    def test_buscas_encontram_o_alvo(self):
        for algoritmo in self.dados["busca"]:
            for caso, gravacao in algoritmo["casos"].items():
                with self.subTest(algoritmo=algoritmo["id"], caso=caso):
                    itens, alvo = gravacao["entrada"], gravacao["alvo"]
                    esperado = itens.index(alvo) if alvo in itens else -1
                    self.assertEqual(gravacao["resultado"], esperado)

    def test_arvore_mostra_todos_os_nos(self):
        for ordem in self.dados["arvore"]:
            gravacao = ordem["casos"][""]
            nos = [m[0] for passo in gravacao["passos"] for m in passo[2]]
            self.assertEqual(sorted(nos), sorted(gravacao["entrada"]))

    def test_dados_js_esta_atualizado(self):
        # Compara código, entradas e totais, mas não cada passo: a ordem exata
        # dos eventos de linha pode variar entre versões do Python.
        def resumir(dados):
            return [
                (a["id"], a["codigo"], caso, g["entrada"], g["passos"][-1][3])
                for grupo in dados.values()
                for a in grupo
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
