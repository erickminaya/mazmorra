#tiene que haber un desafio aritmetico
#Tiene que recoger objetos, y luego ver si el usuariio lo tiene o no
from random import randint
acertijo = randint(1,12)
titulo = "mazmorra detroit"
ruta = 5
acertaste = ruta * acertijo
linterna = bool
mochila = bool

print(f"{"*"*len(titulo)}")
print(titulo)
print(f"{"*"*len(titulo)}")

print("""\n 
      bienvenido a esta historia, eres un soldado \n
      que tiene el deber de escapar de esta mazmorra \n
      y informar todo lo que viste, para evitar la extincion \n
      de la raza humana
      \n""")
print("""Te ocultas de los enemigos, y te relajas por un momento \n
y das un paso y haces ruido
\n""")

print("tienes que tomar una accion")
accion = input("""A - buscas un escondite rapido \n
B - te alejas lo mas rapido posible 
                \n""")

if accion == "A":
    print("te ocultaste detras de una roca y no te ven")
    print("seguiste caminando adelante y viste una linterna, cerca de los enemigos \n")
    print("te arriesgas a ir por la linterna")
    print("y perderlo todo \n")
    coger = input("te juegas tu vida (SI/NO)\n")
    if coger == "SI":
        linterna = True
        print("cogiste la linterna \n")
    else:
        print("No agarraste la linterna \n")

    print("seguimos adelante y vez dos rutas")
    print("un camino esta oscuro, el otro esta iluminado \n")
    print("cual es tu accion a tomar")
    camino = input("""A - tomar el camino iluminado\n
B - Tomar el camino oscuro
                   \n""")
    if camino == "A":
        print("te encontraste en una sala con 3 puertas, y un acertijo")
        print("""lo lees y dice\n
        si escapar quieres mi prueba debes resolver
        cuanto es\n""")
        print(ruta, " * ", acertijo)
        solucion = int(input("El resultado fue: "))
        if solucion == acertaste:
            print("Escapaste\n")
        else:
            print("moriste\n")
    elif camino == "B":
        print("Avanzas y no vez nada")
        if linterna == True:
            print("viste una ruta despejada, sobrevives")
        else:
            print("caiste en una trampa")
    else:
        print("te capturan")
elif accion == "B":
    print("avanzaste lo sufciente y no te atraparon")
    print("""mas adelante viste una mochila \n
    pero cerca habia una rata
          \n""")
    print("que curso eliges\n")
    elige = input("""A - te enfrentas a la rata y agarras la mochila \n
B - no te arriesgas 
                  \n""")
    if elige == "A":
        mochila = True
        print("agarraste la mochila y revisas el interior, encuentras suministros \n")
    else:
        print("Mejor decir aqui corrio que aqui murio \n")
    
    print("seguimos avanzando y caemos en una trampa")
    print("revisamos nuestro alrededor")
    if mochila == True:
        print("""recordamos que habia medicinas en la mochila \n
nos curamos y escapamos\n""")
    else:
        print ("no encuentras nada te capturan y mueres \n")
else:
    print("Demoraste en actuar moristes")



