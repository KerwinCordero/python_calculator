from src.operaciones import sumar, restar, multiplicar, dividir

resultado = dividir(10, 5)
assert resultado == 2
print("Prueba superada!")


"""
El AssertionError se utiliza para comprobar si hay algun error en las operaciones 
para ello debemos estar colocados en la carpeta principal debemos posicionarnos utilizando
cd por el terminal de VSc y luego de estar alli, ejecutamos el comando (python -m tests.test_operaciones)

"""
