import unittest

from enmascarar import enmascarar


class TestEnmascarar(unittest.TestCase):

    def test_nombre_con_espacios(self):
        texto = 'nombre="Juan Carlos Perez"'
        resultado = enmascarar(texto)

        self.assertNotIn("Juan Carlos Perez", resultado)

    def test_diagnostico_con_espacios(self):
        texto = "dx=Diabetes tipo 2"
        resultado = enmascarar(texto)

        self.assertNotIn("Diabetes", resultado)
        self.assertNotIn("tipo 2", resultado)

    def test_documento(self):
        texto = "paciente_id=123456789"
        resultado = enmascarar(texto)

        self.assertNotIn("123456789", resultado)


if __name__ == "__main__":
    unittest.main()
