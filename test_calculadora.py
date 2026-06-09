
# test_calculadora.py

import unittest

from calculadora import dividir, multiplicar, somar, subtrair, potencia


class TestCalculadora(unittest.TestCase):
    """Classe de testes para as funções do arquivo calculadora.py."""

    def test_somar(self):
        """Testa se a função somar está funcionando corretamente."""
        self.assertEqual(somar(2, 3), 5)
        self.assertEqual(somar(-1, 1), 0)
        self.assertEqual(somar(0, 0), 0)

    def test_subtrair(self):
        """Testa se a função subtrair está funcionando corretamente."""
        self.assertEqual(subtrair(10, 5), 5)
        self.assertEqual(subtrair(5, 10), -5)
        self.assertEqual(subtrair(0, 0), 0)

    def test_multiplicar(self):
        """Testa se a função multiplicar está funcionando corretamente."""
        self.assertEqual(multiplicar(3, 4), 12)
        self.assertEqual(multiplicar(5, 0), 0)
        self.assertEqual(multiplicar(-2, 3), -6)


    def test_dividir(self):
        """Testa se a função dividir está funcionando corretamente."""
        self.assertEqual(dividir(10, 2), 5)
        self.assertEqual(dividir(9, 3), 3)
        self.assertEqual(dividir(5, 2), 2.5)

    def test_dividir_por_zero(self):
        """Testa se a divisão por zero gera erro."""
        with self.assertRaises(ZeroDivisionError):
            dividir(10, 0)

    
    def  test_potencia(self):
        self.assertEqual(potencia(2, 3), 8)
        self.assertEqual(potencia(5, 0), 1)
        self.assertEqual(potencia(10, 2), 100)

    def test_multiplicacao_inteiros_positivos(self):
        self.assertEqual(multiplicar(3, 5), 15)

    def test_multiplicacao_por_zero(self):
        self.assertEqual(multiplicar(7, 0), 0)

    def test_multiplicacao_numero_negativo(self):
        self.assertEqual(multiplicar(-4, 6), -24)

    def test_multiplicacao_dois_numeros_negativos(self):
        self.assertEqual(multiplicar(-3, -2), 6)

    def test_multiplicacao_ponto_flutuante(self):
        self.assertEqual(multiplicar(2.5, 4.0), 10.0)

    def test_multiplicacao_grande_magnitude(self):
        self.assertEqual(multiplicar(1000000, 2000000), 2000000000000)

    def test_multiplicacao_entrada_invalida_nao_numerica(self):
        with self.assertRaises(TypeError):
            multiplicar("3", "5")

    def test_divisao_exata(self):
        self.assertEqual(dividir(10, 2), 5)

    def test_divisao_decimal(self):
        self.assertEqual(dividir(5, 2), 2.5)

    def test_divisao_numero_negativo(self):
        self.assertEqual(dividir(-9, 3), -3)

    def test_divisao_zero_por_outro_numero(self):
        self.assertEqual(dividir(0, 5), 0)

    def test_divisao_por_zero(self):
        with self.assertRaises(ZeroDivisionError):
            dividir(10, 0)

    def test_divisao_dois_numeros_negativos(self):
        self.assertEqual(dividir(-8, -2), 4)


if __name__ == "__main__":
    unittest.main()
