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

    #
    def test_sumar_no_iguales(self):
        self.assertNotEqual(sumar(8, 2), 15)
