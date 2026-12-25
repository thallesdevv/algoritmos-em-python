import unittest
from collections import Counter

from algoritmos.codigo_de_huffman import (
    codificar,
    decodificar,
    gerar_codigos,
    montar_arvore,
)


class TestCodigoDeHuffman(unittest.TestCase):
    def test_exemplo_conhecido(self):
        bits, codigos = codificar("abracadabra")
        self.assertEqual(
            codigos, {"a": "0", "c": "100", "d": "101", "b": "110", "r": "111"}
        )
        self.assertEqual(bits, "01101110100010101101110")

    def test_tamanhos_do_exemplo_classico(self):
        frequencias = {"a": 45, "b": 13, "c": 12, "d": 16, "e": 9, "f": 5}
        codigos = gerar_codigos(frequencias)
        tamanhos = {simbolo: len(codigo) for simbolo, codigo in codigos.items()}
        self.assertEqual(tamanhos, {"a": 1, "b": 3, "c": 3, "d": 3, "e": 4, "f": 4})

    def test_ida_e_volta(self):
        textos = ["ab", "banana", "Olá, você! 😀", "linha 1\nlinha 2", "0110"]
        for texto in textos:
            with self.subTest(texto=texto):
                bits, codigos = codificar(texto)
                self.assertEqual(decodificar(bits, codigos), texto)

    def test_nenhum_codigo_e_prefixo_de_outro(self):
        codigos = gerar_codigos(Counter("o rato roeu a roupa do rei de roma"))
        for simbolo, codigo in codigos.items():
            for outro, outro_codigo in codigos.items():
                if simbolo != outro:
                    self.assertFalse(outro_codigo.startswith(codigo))

    def test_texto_vazio(self):
        self.assertEqual(codificar(""), ("", {}))
        self.assertEqual(decodificar("", {}), "")
        self.assertIsNone(montar_arvore({}))

    def test_um_unico_simbolo_repetido(self):
        bits, codigos = codificar("aaaa")
        self.assertEqual((bits, codigos), ("0000", {"a": "0"}))
        self.assertEqual(decodificar(bits, codigos), "aaaa")

    def test_frequencias_iguais_geram_codigos_de_mesmo_tamanho(self):
        codigos = gerar_codigos({"a": 1, "b": 1, "c": 1, "d": 1})
        self.assertEqual({len(codigo) for codigo in codigos.values()}, {2})

    def test_frequencia_invalida(self):
        for frequencia in (0, -1):
            with self.subTest(frequencia=frequencia):
                with self.assertRaises(ValueError):
                    gerar_codigos({"a": 2, "b": frequencia})

    def test_bits_invalidos(self):
        codigos = {"a": "0", "b": "10", "c": "11"}
        with self.assertRaises(ValueError):
            decodificar("012", codigos)
        with self.assertRaises(ValueError):
            decodificar("01", codigos)

    def test_codigo_desconhecido(self):
        with self.assertRaises(ValueError):
            decodificar("01", {"a": "0"})
        with self.assertRaises(ValueError):
            decodificar("0", {})


if __name__ == "__main__":
    unittest.main()
