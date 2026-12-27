import math
import unittest

from algoritmos.tf_idf import (
    buscar,
    frequencia_dos_termos,
    frequencia_inversa,
    separar_termos,
    tf_idf,
)


class TestTfIdf(unittest.TestCase):
    def test_separa_termos_com_acentos_e_pontuacao(self):
        self.assertEqual(separar_termos("Ação, reação!"), ["ação", "reação"])

    def test_frequencias_somam_um(self):
        frequencias = frequencia_dos_termos(["a", "b", "a", "c", "a"])
        self.assertAlmostEqual(frequencias["a"], 0.6)
        self.assertAlmostEqual(sum(frequencias.values()), 1.0)

    def test_idf_conta_documentos_e_nao_ocorrencias(self):
        idf = frequencia_inversa([["a", "a", "a"], ["b"], ["b"]])
        self.assertAlmostEqual(idf["a"], math.log(3))
        self.assertAlmostEqual(idf["b"], math.log(3 / 2))

    def test_pesos_calculados_a_mao(self):
        pesos = tf_idf(["sol sol mar", "mar lua", "lua"])
        self.assertAlmostEqual(pesos[0]["sol"], 2 / 3 * math.log(3))
        self.assertAlmostEqual(pesos[0]["mar"], 1 / 3 * math.log(3 / 2))
        self.assertAlmostEqual(pesos[1]["lua"], 1 / 2 * math.log(3 / 2))

    def test_termo_em_todos_os_documentos_tem_peso_zero(self):
        for pesos in tf_idf(["o gato", "o rato", "o pato"]):
            self.assertEqual(pesos["o"], 0.0)

    def test_um_documento(self):
        self.assertEqual(tf_idf(["sol mar"]), [{"sol": 0.0, "mar": 0.0}])

    def test_documento_vazio_nao_tem_pesos(self):
        pesos = tf_idf(["", "sol"])
        self.assertEqual(pesos[0], {})
        self.assertAlmostEqual(pesos[1]["sol"], math.log(2))

    def test_sem_documentos(self):
        with self.assertRaises(ValueError):
            tf_idf([])
        with self.assertRaises(ValueError):
            buscar("sol", [])


class TestBuscar(unittest.TestCase):
    def test_ordena_por_relevancia(self):
        documentos = ["sol e mar", "sol sol", "chuva", "sol e chuva e vento"]
        self.assertEqual(buscar("SOL", documentos), [1, 0, 3])

    def test_termo_raro_pesa_mais(self):
        documentos = ["gato comum", "gato raro", "gato comum", "peixe"]
        self.assertEqual(buscar("gato raro", documentos)[0], 1)

    def test_empate_mantem_a_ordem(self):
        self.assertEqual(buscar("sol", ["sol a", "b", "sol c"]), [0, 2])

    def test_termo_ausente(self):
        self.assertEqual(buscar("neve", ["sol", "mar"]), [])

    def test_consulta_sem_termos(self):
        for consulta in ("", "  ", "?!"):
            with self.subTest(consulta=consulta), self.assertRaises(ValueError):
                buscar(consulta, ["sol", "mar"])


if __name__ == "__main__":
    unittest.main()
