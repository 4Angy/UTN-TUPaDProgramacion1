from os.path import split


def ejercicio1 ():
    print ('Hola mundo')
def ejercicio2 ():
    nombreUsuario = input ('¿Como te llamas? ')
    print(f'Hola,{nombreUsuario}!!')
def ejercicio3 ():
    nombreUsuario = input ('¿Como te llamas? ')
    print(f'Hola,{nombreUsuario}!!')
    apellidoUsuario = input ('Ingresa tu apellido: ')
    edadUsuario = input ('Ingresa tu edad: ')
    residenciaUsuario = input ('Ingresa tu residencia: ')
    print(f'El usuario se llama {nombreUsuario} {apellidoUsuario}, vive en {residenciaUsuario} y tiene {edadUsuario} años de edad')
def ejercicio4 ():
    radioCirculo = input ('Ingresa tu radio circulo: ')
    areaCirculo = radioCirculo * 3,14 ** 2
    perimetroCirculo = 2 * 3,15 * radioCirculo
    print(f'El area del circulo es: {areaCirculo} y el perimetro es: {perimetroCirculo} ')
def ejercicio5 ():
    segundosIngresados = int(input('Ingresa los segundos a convertir: '))
    horasConvertidas = segundosIngresados // 60
    print(f'{segundosIngresados} segundos equivalen a ,aproximadamente, {round(horasConvertidas,2)} horas')
def ejercicio6 ():
    numeroAMultiplicar = int (input('Ingresa un numero para ver su tabla de multiplicar: '))
    for i in range(1,11):
        print(i * numeroAMultiplicar)
def ejercicio7 ():
    while True:
        try:
            primerNumAOperar, segundoNumAOperar = map (int ,input ('Ingresa dos números (distintos de 0), separados por un espacio para ver sus operaciones: ')).split(
            " ")
            multiplicacionEj7 = primerNumAOperar * segundoNumAOperar
            sumaEj7 = primerNumAOperar + segundoNumAOperar
            restaEj7 = primerNumAOperar - segundoNumAOperar
            divisionEj7 = primerNumAOperar // segundoNumAOperar

            #Verifica que los numeros ingresados sean distintos de 0

            if primerNumAOperar != 0 and segundoNumAOperar != 0:
                print(f"Los numeros {primerNumAOperar} y {segundoNumAOperar} ... \n multiplicados son: {multiplicacionEj7} \n sumados son: {sumaEj7} \n divididos son: {divisionEj7} \n restados son: {restaEj7}")
                break
            if primerNumAOperar or segundoNumAOperar == 0:
                print (' Alguno o ambos operandos es 0, intentá nuevamente con otro número ')

        #Para cualquier otro tipo de error
        except ValueError:
            print('Error: Verifica que ingresaste bien los numeros separados por un espacio ( ) e intenta nuevamente. \n')
def ejercicio8 ():
    while True:
        try:
            peso , altura = map(float ,input('Ingresa tu peso y altura ,separados por un espacio y usando punto, para calcular tu indice de masa corporal: ').split(" "))

            masaCorporal = peso / (altura ** 2)
            print(f'Tu indice de masa corporal es de: {round(masaCorporal)}')
            break

        except ValueError:
                print ('Error, intenta nuevamente')

def ejercicio9 ():
    while True:
        try:
            temperaturaCelsius = float(input ('Ingresa la temperatura en Celsius para ver su equivalente en Fahrenheit : '))
            temperaturaFahrenheit = temperaturaCelsius * 9 / 5 + 32
            print('La temperatura ingresada en Fahrenheit es de: ',temperaturaFahrenheit)
            break
        #en caso de error..
        except ValueError:
            print('Error, intenta nuevamente')


def ejercicio10 ():
    while True:
        try:
            primerNumeroPromedio , segundoNumeroPromedio , tercerNumeroPromedio = map (int ,input ('Ingresa 3 números ,separados por un espacio, para ver su promedio').split(" "))
            promedioNumeros = (primerNumeroPromedio + segundoNumeroPromedio + tercerNumeroPromedio) / 3
            print('El promedio de los 3 numeros ingresado es: ',promedioNumeros)
        #en caso de error..
        except ValueError:
            print('Error, intenta nuevamente')
def ejercicio0 ():
    print('Saliendo..')

while True:
    try:
        nroEjercicio = input('\n ----------------------   ¿Que ejercicio deseas ver? ( o pulsa 0 para salir)   ---------------------------\n')

        if nroEjercicio == '1':
            ejercicio1()
        if nroEjercicio == '2':
            ejercicio2()
        if nroEjercicio == '3':
            ejercicio3()
        if nroEjercicio == '4':
            ejercicio4()
        if nroEjercicio == '5':
            ejercicio5()
        if nroEjercicio == '6':
            ejercicio6()
        if nroEjercicio == '7':
            ejercicio7()
        if nroEjercicio == '8':
            ejercicio8()
        if nroEjercicio == '9':
            ejercicio9()
        if nroEjercicio == '10':
            ejercicio10()
        if nroEjercicio == '0':
            ejercicio0()
            break
        #en caso de error..
    except ValueError:
            print('Error, verifica que sea un ejercicio e intenta nuevamente')