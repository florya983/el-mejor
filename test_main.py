
import unittest
from unittest.mock import patch
from funciones import validarRespuesta
from funciones import calcularMejorOpcion 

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

     def test_resultado_mejor_opcion(self):
        Contadores={
             "Sebastian":2,
             "Raul":3,
             "Andres":0,
             "Carlos":0
        }
        maximo=0
        lista=[]
        resultadoEsperado=(3,["Raul"])
        resultado=calcularMejorOpcion(maximo,Contadores,lista)
        self.assertEqual(resultado,resultadoEsperado)

      def test_resultado_dos_coincidencias(self):
        Contadores={
             "Sebastian":3,
             "Raul":0,
             "Andres":0,
             "Carlos":3
        }
        maximo=0
        lista=[]
        resultadoEsperado=(3,["Sebastian","Carlos"])
        resultado=calcularMejorOpcion(maximo,Contadores,lista)
        self.assertEqual(resultado,resultadoEsperado)

     def test_sin_resultado(self):
         Contadores={
             "Sebastian":0,
             "Raul":0,
             "Andres":0,
             "Carlos":0
         }
         maximo=0
         lista=[]
         resultadoEsperado=(0,[])
         resultado=calcularMejorOpcion(maximo,Contadores,lista)
         self.assertEqual(resultado,resultadoEsperado)

    def test_diccionario_vacio(self):
        Contadores={}
        maximo=0
        lista=[]
        resultadoEsperado=(0,[])
        resultado=calcularMejorOpcion(maximo,Contadores,lista)
        self.assertEqual(resultado,resultadoEsperado) 

    def test_resultado_tres_coincidencias(self):
        Contadores={
             "Sebastian":3,
             "Raul":3,
             "Andres":3,
             "Carlos":2
        }
        maximo=0
        lista=[]
        resultadoEsperado=(3,["Sebastian","Raul","Andres"])
        resultado=calcularMejorOpcion(maximo,Contadores,lista)
        self.assertEqual(resultado,resultadoEsperado)

    def test_resultado_coincidencia_mayor(self):
        Contadores={
             "Sebastian":2,
             "Raul":3,
             "Andres":4,
             "Carlos":1
        }
        maximo=0
        lista=[]
        resultadoEsperado=(4,["Andres"])
        resultado=calcularMejorOpcion(maximo,Contadores,lista)
        self.assertEqual(resultado,resultadoEsperado) 

    def test_validacion_respuesta_hombres(self):
        with patch("builtins.input", side_effect=["omvre","hombres"]):
            resultado=validarContestacion()
        esperado="hombres"
        self.assertEqual(resultado,esperado)

    def test_validacion_respuesta_mujeres(self):
        with patch("builtins.input", side_effect=["1","mujeres"]):
            resultado=validarContestacion()
        esperado="mujeres"
        self.assertEqual(resultado,esperado)

    def test_unica_respuesta_valida_hombres(self):
        with patch("builtins.input", return_value="hombres"):
            resultado=validarContestacion()
        esperado="hombres"
        self.assertEqual(resultado,esperado)  

    def test_unica_respuesta_valida_mujeres(self):
        with patch("builtins.input", return_value="mujeres"):
            resultado=validarContestacion()
        esperado="mujeres"
        self.assertEqual(resultado,esperado)  
    
   

if __name__ == "__main__":
    unittest.main()
