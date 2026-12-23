
def validarRespuesta():
     respuesta=input("\n Elegi una opcion \n")
     while respuesta!="1" and respuesta!="2":
        print("Invalido,seleccionar 1 o 2")
        respuesta=input(("\n Elegi una opcion \n"))
     return respuesta

def calcularMejorOpcion(maximo,Contadores,lista):
    if Contadores:
         for nombre,contador in Contadores.items():
            if contador>maximo:
                maximo=contador
                lista=[nombre]  
            elif contador==maximo and contador!=0:
                lista.append(nombre)
    return maximo,lista

def validarContestacion():
     contestacion=input("\n Elegi una opcion \n")
     while contestacion!="mujeres" and contestacion!="hombres":
        print("Invalido,debes elegir hombres o mujeres")
        contestacion=input(("\n Elegi una opcion \n"))
     return contestacion


