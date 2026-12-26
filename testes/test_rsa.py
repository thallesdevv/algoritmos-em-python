import unittest

from algoritmos.rsa import (
    chaves_a_partir_de_primos,
    cifrar,
    cifrar_texto,
    decifrar,
    decifrar_texto,
    eh_provavel_primo,
    gerar_chaves,
    inverso_modular,
)


class TestRsa(unittest.TestCase):
    def test_exemplo_classico(self):
        publica, privada = chaves_a_partir_de_primos(61, 53, 17)
        self.assertEqual(publica, (3233, 17))
        self.assertEqual(privada, (3233, 2753))
        self.assertEqual(cifrar(65, publica), 2790)
        self.assertEqual(decifrar(2790, privada), 65)

    def test_ida_e_volta_com_todas_as_mensagens(self):
        publica, privada = chaves_a_partir_de_primos(11, 17, 3)
        cifras = [cifrar(m, publica) for m in range(187)]
        self.assertEqual(len(set(cifras)), 187)
        self.assertEqual([decifrar(c, privada) for c in cifras], list(range(187)))

    def test_primalidade_confere_com_divisoes_sucessivas(self):
        for numero in range(-3, 2000):
            esperado = numero > 1 and all(
                numero % d for d in range(2, int(numero**0.5) + 1)
            )
            self.assertEqual(eh_provavel_primo(numero), esperado, numero)

    def test_primalidade_de_numeros_grandes(self):
        self.assertTrue(eh_provavel_primo(2**127 - 1))
        self.assertFalse(eh_provavel_primo((2**61 - 1) * (2**89 - 1)))
        # Número de Carmichael sem fatores primos pequenos: 211 * 421 * 631.
        self.assertFalse(eh_provavel_primo(56052361))

    def test_inverso_modular(self):
        for valor in range(1, 101):
            self.assertEqual(valor * inverso_modular(valor, 101) % 101, 1)
        self.assertEqual(inverso_modular(-1, 7), 6)

    def test_inverso_modular_inexistente(self):
        for valor, modulo in [(2, 4), (0, 5), (3, 1), (3, 0)]:
            with self.subTest(valor=valor, modulo=modulo):
                with self.assertRaises(ValueError):
                    inverso_modular(valor, modulo)

    def test_chaves_geradas(self):
        for bits in (32, 33, 64, 257, 512):
            with self.subTest(bits=bits):
                publica, privada = gerar_chaves(bits)
                self.assertEqual(publica[0].bit_length(), bits)
                self.assertEqual(publica[0], privada[0])
                for mensagem in (0, 1, 123456, publica[0] - 1):
                    cifra = cifrar(mensagem, publica)
                    self.assertEqual(decifrar(cifra, privada), mensagem)

    def test_texto_ida_e_volta(self):
        publica, privada = gerar_chaves(128)
        for texto in ("", "a", "\0\0zeros\0", "Olá, coração! 🐍" * 10):
            with self.subTest(texto=texto):
                blocos = cifrar_texto(texto, publica)
                self.assertEqual(decifrar_texto(blocos, privada), texto)

    def test_texto_com_menor_modulo_aceito(self):
        publica, privada = chaves_a_partir_de_primos(257, 263, 3)
        self.assertEqual(publica[0].bit_length(), 17)
        blocos = cifrar_texto("ação", publica)
        self.assertEqual(len(blocos), 6)
        self.assertEqual(decifrar_texto(blocos, privada), "ação")

    def test_bloco_sem_marcador(self):
        publica, privada = chaves_a_partir_de_primos(1009, 1013, 5)
        for valor in (0, 1, 0x0241):
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    decifrar_texto([cifrar(valor, publica)], privada)

    def test_primos_ou_expoente_invalidos(self):
        casos = [(7, 7, 5), (8, 11, 3), (11, 1, 3), (11, 17, 1), (11, 17, 160),
                 (11, 17, 5)]
        for p, q, e in casos:
            with self.subTest(p=p, q=q, e=e):
                with self.assertRaises(ValueError):
                    chaves_a_partir_de_primos(p, q, e)

    def test_valores_fora_do_intervalo(self):
        for valor in (-1, 3233):
            with self.assertRaises(ValueError):
                cifrar(valor, (3233, 17))
            with self.assertRaises(ValueError):
                decifrar(valor, (3233, 2753))

    def test_chave_pequena_demais(self):
        with self.assertRaises(ValueError):
            gerar_chaves(31)
        with self.assertRaises(ValueError):
            cifrar_texto("oi", (3233, 17))


if __name__ == "__main__":
    unittest.main()
