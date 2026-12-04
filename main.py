
Opciones={
    "Sebastian":["Ir al cine", "Hacer deporte","Viajar"],
    "Raul":["Ir al cine", "Cocinar", "Leer"],
    "Andres":["Hacer deporte", "Viajar", "Bailar"],
    "Carlos":["Leer", "Escuchar musica", "Nadar"]
}
Contadores={
    "Sebastian":0,
    "Raul":0,
    "Andres":0,
    "Carlos":0
}
maximo=0
lista=set()
Hobbies=["Ir al cine", "Hacer deporte", "Cocinar","Viajar","Bailar","Leer","Escuchar musica","Nadar"]
print("Bienvenidos!!!")
print ("\n Mi nombre es Cupido y elegire a la mejor opcion como posible pareja para vos")
print( "\n Para encontrar a tu crush responde a las siguientes preguntas")
for opcion in Hobbies:
    print("\n Te gusta", opcion , "? ")
    print("\n 1.si")
    print("\n 2.no")
    respuesta=input("\n Elegi una opcion ")
    while respuesta!="1" and respuesta!="2":
        print("Invalido,seleccionar 1 o 2")
        respuesta=input(("\n Elegi una opcion "))
    if respuesta=="1":
        for nombre, listaHobbies in Opciones.items():
            if opcion in listaHobbies: 
                Contadores[nombre]+=1
for nombre,contador in Contadores.items():
    if contador>maximo:
        maximo=contador
        lista={nombre}
    elif contador==maximo:
        lista.add(nombre)
if maximo>0:    
    print("Cupido te ha flechado!!!,tu mejor opcion es:",lista)
else: 
    print("No hay flechazo esta vez")
