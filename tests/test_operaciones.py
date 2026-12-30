"""
El AssertionError se utiliza para comprobar si hay algun error en las operaciones
para ello debemos estar colocados en la carpeta principal debemos posicionarnos utilizando
cd por el terminal de VSc y luego de estar alli, ejecutamos el comando (python -m tests.test_operaciones)

"""

# Unittest.
"""
unittest: Es una herramienta que viene incluida en Python. No necesitamos instalar nada adicional.

Nos permite:
- Agrupar pruebas dentro de clases.
- Ejecutar varias pruebas automáticamente.
- Identificar cuáles pasan y cuáles fallan.
- Obtener un resumen de los resultados.

Analicemos sus partes:
1. import unittest: importa la herramienta de pruebas.
2. class TestOperaciones: crea una clase para agrupar nuestras pruebas.
3. unittest.TestCase: indica que nuestra clase utilizará las funcionalidades de pruebas de unittest.
4. pass: significa que, por ahora, la clase está vacía.
"""
import unittest
from src.operaciones import sumar, restar, multiplicar, dividir


class TestOperaciones(unittest.TestCase):

    # Comprueba que la resta funcione correctamente.
    def test_restar(self):
        self.assertEqual(restar(5, 3), 2)

    # Comprueba que la suma funcione correctamente.
    def test_sumar(self):
        self.assertEqual(sumar(5, 5), 10)

    # Comprueba que la multiplicación funcione correctamente.
    def test_multiplicar(self):
        self.assertEqual(multiplicar(6, 4), 24)

    # Comprueba que la división funcione correctamente.
    def test_dividir(self):
        self.assertEqual(dividir(20, 4), 5)

    # Comprueba que dividir entre cero devuelva None.
    def test_dividir_entre_cero(self):
        self.assertIsNone(dividir(10, 0))

    # Comprueba la suma de dos números negativos.
    def test_sumar_negativos(self):
        self.assertEqual(sumar(-8, -4), -12)

    # Comprueba la suma de números decimales.
    def test_sumar_decimales(self):
        self.assertEqual(sumar(2.5, 3.5), 6.0)

    # Comprueba la resta utilizando números negativos.
    def test_restar_negativos(self):
        self.assertEqual(restar(-5, -3), -2)

    # Comprueba la división decimal con una precisión de seis posiciones.
    def test_dividir_decimales(self):
        self.assertAlmostEqual(dividir(7, 2), 3.5, places=6)

    # Comprueba que el resultado de una operacion no sea igual al valor que estamos comparando.
    def test_sumar_no_iguales(self):
        self.assertNotEqual(sumar(8, 2), 15)

    # Compruea que una condicion sea verdadera.
    def test_suma_es_positiva(self):
        self.assertTrue(sumar(8, 2) > 0)

    # Compruea que una condicion sea False.
    def test_suma_no_es_negativa(self):
        self.assertFalse(sumar(8, 2) < 0)

    # Comprueba qu un valor sea mayor que otro.
    def test_sumar_es_mayor(self):
        self.assertGreater(sumar(8, 2), 5)

    # Comprueba que el primer valor sea menor que el segundo.
    def test_restar_es_menor(self):
        self.assertLess(restar(5, 3), 5)

    # Comprueba que el primer valor sea mayor o igual al segundo.
    def test_suma_mayor_o_igual(self):
        self.assertGreaterEqual(sumar(5, 5), 10)

    # Comprueba que el primer valor sea menor o igual que el segundo.
    def test_resta_es_menor_o_igual(self):
        self.assertLessEqual(restar(5, 3), 2)

    # Comprueba si una operacion produce una excepcion.
    def test_error_divisor_por_cero(self):
        with self.assertRaises(ZeroDivisionError):
            10/0
