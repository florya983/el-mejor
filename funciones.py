
def validarRespuesta():
     respuesta=input("\n Elegi una opcion ")
     while respuesta!="1" and respuesta!="2":
             print("Invalido,seleccionar 1 o 2")
             respuesta=input(("\n Elegi una opcion "))
     return respuesta

def calcularMejorOpcion(maximo,Contadores,lista):
     for nombre,contador in Contadores.items():
             if contador>maximo:
                 maximo=contador
                 lista={nombre}
             elif contador==maximo:
                 lista.add(nombre)
     return maximo,lista
