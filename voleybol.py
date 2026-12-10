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
arrayPendientes = [];
arrayFinalizados = [];
arrayTabla = [];


def menu(num):
        if num == 1:
            registrarEquipo()
        elif num == 2:
            consultarEquipos()
        elif num == 3:
            pendientesFinalizados()
        elif num == 4:
            registrarResultado()
        elif num == 5:
            modificarEquipo()
        elif num == 6:
            tabla()
        elif num == 7:
            resumen()


#1 Registrar equipos con nombre y cuota de inscripción
def registrarEquipo ():
    nombre = str(input("Ingrese nombre del equipo: "))
    cuota = float(input("Ingresar cuota de inscripción: "))
    arrayEquipo.append(nombre);
    arrayCuota.append(cuota);

#2 Consultar equipos y programar encuentros entre equipos distintos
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
            arrayPendientes.append(partido)       
        else:
            mostrarFinalizados += f"{partido}, \n"  
            arrayFinalizados.append(partido)
    print(f"Partidos pendientes:\n {mostrarPendientes}")
    print(f"Partidos finalizados:\n {mostrarFinalizados}")

#4 Registrar resultado en sets de un partido pendiente
def registrarResultado():
    equipoEditar = str(input("Ingresa el nombre o numero del equipo a registrar resultado en sets: "))
    subcadena = 'pendiente'
    equipoPendiente = []
    editar = ''
    partidosGanados=0
    partidosPerdidos=0
    for i,pendiente in enumerate(arrayPendientes):
        if equipoEditar in pendiente:
            pendientes = f"{pendiente}"
            equipoPendiente.append(pendientes)
            print(i, " : ",pendiente)

    par = int(input("Ingresa el numero del partido a registrar resultado o ingresa 00 para continuar con el registro: "))
    
    for ind, p in enumerate(equipoPendiente):        
        if par == ind:
            editar = p

    if len(editar) > 0:
        contador = 1
        puntos = 0
    while contador <= 5:
        resultado = int(input(f"Ingresa el resultado del partido {editar}: \n 1. 3-0, \n 2. 3-1, \n 3. 3-2 \n 4. 0-3\n 5. 1-3, \n 6.2-3\n"))
        contador+=1
        if resultado == 1 or resultado == 2:
            puntos += 3 
            print("gana 3 puntos")
        elif resultado == 3:
            puntos += 2 
            print("gana 2 puntos y el otro 1")
        elif resultado == 6:
            puntos += 1
            print("gana 1 punto")
    if puntos > 6:
        partidosGanados += 1
    else:
        partidosPerdidos += 1

    if subcadena in editar:
        nuevo = editar.replace("pendiente","finalizado")
        nuevos = f"Partido: {nuevo}, Puntos:{puntos}, Ganados: {partidosGanados}, Perdidos: {partidosPerdidos}"
        arrayFinalizados.append(nuevo)
        arrayPendientes.remove(editar)
        arrayTabla.append(nuevos)
  
   
#5 Modificar el nombre de un equipo, tambien en sus partidos, mosstrando antes y despues

def modificarEquipo():
    editar = 0
    nombre = ''
    modificado = str(input("Ingresa el nombre del equipo a modificar: "))
    n = str(input("Ingrese el nuevo nombre: "))
    for i,e in enumerate(arrayEquipo):
        if e == modificado:
            editar = i
    arrayEquipo[editar] = n

    for e in arrayPartidos:
        if modificado in e:
            nombre = e
        nombre.replace(modificado, n)

    for e in arrayPendientes:
        if modificado in e:
            nombre = e
        nombre.replace(modificado, n)
    for e in arrayFinalizados:
        if modificado in e:
            nombre = e
        nombre.replace(modificado, n)
    for e in arrayTabla:
        if modificado in e:
            nombre = e
        nombre.replace(modificado, n)
    print("Nombre del equipo antes: ", modificado, " ahora: ", n)

#6 Generar tabla con partidos jugados,ganados,perdidos,puntos y porcentaje de victorias.
def tabla():
    for i in arrayTabla:
        print(i)

#7 Resumen partidos pendientes,finalizados lideres y total recaudado por inscripciones.
def resumen():
    total=0    
    print(f"Partidos pendientes: ", arrayPendientes)
    print(f"Partidos finalizados: ", arrayFinalizados)
    for r in arrayCuota:
        total += r 
    print(f"Recaudo pos inscripciones: $", total )

 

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