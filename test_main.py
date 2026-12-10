
import unittest
from unittest.mock import patch
from funciones import validarRespuesta

class TestElMejor(unittest.TestCase):
    def test_ingreso_valido(self):
        with patch("builtins.input", return_value="1"):
             resultado=validarRespuesta()
        esperado="1"
        self.assertEqual(resultado,esperado)

     def test_ingreso_valido_dos(self):
        with patch("builtins.input",return_value="2"):
             resultado=validarRespuesta()
        esperado="2"
        self.assertEqual(resultado,esperado)

    def test_ingreso_invalido_numero(self):
        with patch("builtins.input",side_effect=["5","1"]):
            resultado=validarRespuesta()
        esperado="1"
        self.assertEqual(resultado,esperado)

    def test_ingreso_invalido_numero_letra(self):
        with patch("builtins.input",side_effect=["ab","3","2"]):
            resultado=validarRespuesta()
        esperado="2"
        self.assertEqual(resultado,esperado)
    

if __name__ == "__main__":
    unittest.main()
