
from funciones import validarRespuesta
from funciones import calcularMejorOpcion
from funciones import validarContestacion


Opciones={
    "Sebastian":["Ir al cine", "Hacer deporte","Viajar"],
    "Raul":["Ir al cine", "Cocinar", "Leer"],
    "Andres":["Hacer deporte", "Viajar", "Bailar"],
    "Carlos":["Leer", "Escuchar musica", "Nadar"]
}
OpcionesF={
    "Carolina":["Ir al cine", "Hacer deporte","Viajar"],
    "Barbara":["Ir al cine", "Cocinar", "Leer"],
    "Andrea":["Hacer deporte", "Viajar", "Bailar"],
    "Tamara":["Leer", "Escuchar musica", "Nadar"]
}

Contadores={
    "Sebastian":0,
    "Raul":0,
    "Andres":0,
    "Carlos":0
}
ContadoresF={
    "Carolina":0,
    "Barbara":0,
    "Andrea":0,
    "Tamara":0
}

Hobbies=["Ir al cine", "Hacer deporte", "Cocinar","Viajar","Bailar","Leer","Escuchar musica","Nadar"]
if __name__ == "__main__":
    maximo=0
    lista=[]
    print("Bienvenidos!!!")
    print ("\n Mi nombre es Cupido y elegire a la mejor opcion como posible pareja para vos")
    print("\n Quieres conocer a hombres o mujeres?\n")
    contestacion=validarContestacion()
    print( "\n Para encontrar a tu crush responde a las siguientes preguntas")
    for opcion in Hobbies:
        print("\n Te gusta", opcion , "? ")
        print("\n 1.si")
        print("\n 2.no")
        respuesta=validarRespuesta()
        if respuesta=="2":
            continue
        if respuesta=="1":
            if contestacion=="hombres":
                for nombre, listaHobbies in Opciones.items():
                    if opcion in listaHobbies: 
                        Contadores[nombre]+=1
            if contestacion=="mujeres":
                for nombre, listaHobbies in OpcionesF.items():
                    if opcion in listaHobbies: 
                        ContadoresF[nombre]+=1
    if contestacion=="hombres":   
        maximo,lista=calcularMejorOpcion(maximo,Contadores,lista)
    else: 
        maximo,lista=calcularMejorOpcion(maximo,ContadoresF,lista)
    if maximo > 0:
        print("Cupido te ha flechado!!!, tu mejor opcion es:", lista)
    else:
        print("No hay flechazo esta vez")

