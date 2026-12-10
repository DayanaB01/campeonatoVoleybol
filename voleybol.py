import random
#Campeonato voleibol.
#Se juegan a 5 sets
#Gana el equipo que consigue 3 sets

#CONDICIONES
#RESULTADOS VALIDOS: 3-0,3-1,3-2    O    0-3,1-3,2-3
#GANADOR:
# 3 PUNTOS GANADOR EN 3-1,3-0
# 2 GANADOR EN 3-2 Y 1 PERDEDOR
# NO REPETIR RESULTADOS
arrayEquipo = [];
arrayCuota = [];
arrayPartidos = [];


def menu(num):
        if num == 1:
            registrarEquipo()
        elif num == 2:
            consultarEquipos()
        elif num == 3:
            pendientesFinalizados()
        elif num == 4:
            print("bike is Yamaha")
        elif num == 5:
            print("bike is Yamaha")
        elif num == 6:
            print("bike is Yamaha")
        elif num == 7:
            print("Please choose correct answer")


#1 Registrar equipos con nombre y cuota de inscripción
def registrarEquipo ():
    nombre = str(input("Ingrese nombre del equipo: "))
    cuota = float(input("Ingresar cuota de inscripción: "))
    arrayEquipo.append(nombre);
    arrayCuota.append(cuota);

#2 Consultar equipos y programar partidos
#la idea es que se ingrese x cantidad de equipos y de acuerdo a la cantidad aleatoriamente se organicen los partidos
def consultarEquipos ():
    for i, equipo in enumerate(arrayEquipo):
        print(" ",i,"Equipo: ",equipo)
        for e in arrayEquipo:
            if equipo != e:
                part= f"{equipo} vs {e}"
                print(f"{part}")
                partido = str(input("El partido anterior esta: pendiente/finalizado?: "))
                combinacion = f"{part} -> {partido}"
                arrayPartidos.append(combinacion)
                print(f"{combinacion}")


#3 Consultar partidos pendientes y finalizados

def pendientesFinalizados():
    subcadena = 'pendiente'
    mostrarPendientes = ''
    mostrarFinalizados = ''
    for partido in arrayPartidos:
        if subcadena in partido:
            mostrarPendientes += f"{partido}, \n"             
        else:
            mostrarFinalizados += f"{partido}, "  
            #print(f"Partidos finalizados: {partido}")
    print(f"Partidos pendientes: {mostrarPendientes}")
    print(f"Partidos finalizados: {mostrarFinalizados}")

#4 Registrar resultado en sets de un partido pendiente
#5 Modificar el nombre de un equipo, tambien en sus partidos, mosstrando antes y despues
#6 Generar tabla con partidos jugados,ganados,perdidos,puntos y porcentaje de victorias
#7 Resumen partidos pendientes,finalizados lideres y total recaudado por inscripciones.


msgMenu=f'Ingresa un número para ingresar al siguiente menú: \n \
                1: Registrar equipos con nombre y cuota de inscripción.\n \
                2: Consultar equipos y programar partidos\n \
                3: Consultar partidos pendientes y finalizados\n \
                4: Registrar resultado en sets de un partido pendiente\n \
                5: Modificar el nombre de un equipo\n \
                6: Generar tabla con partidos\n \
                7: Resumen partidos\n \
                0: Salir\n \
                '

num = int(input(msgMenu))

while num != 0:
    menu(num)
    num = int(input(msgMenu))