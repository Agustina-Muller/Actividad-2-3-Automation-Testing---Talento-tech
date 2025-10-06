def pedir_operacion():
    while True:  # se repite hasta que haya un return válido, se arma la lista, si hay algun número mal tira error y deja escribir nuevamente la operación
        tex = input("Ingrese operación -solo números y +,-,*,/-: ")
           
        operacion = tex.replace('+', ' + ').replace('-', ' - ').replace('*', ' * ').replace('/', ' / ').split()
        
        try:
            for i in range(0, len(operacion), 2):
                operacion[i] = float(operacion[i])
            return operacion 
        except ValueError:
            print(f"Error: '{operacion[i]}' no es un número válido. Probá de nuevo.\n")



def calcular(operacion): 
    #Recibe la lista de números y operadores y devuelve el resultado. 
    i = 1
    # primero * y /
    try:
        while i < len(operacion):
            if operacion[i] == '*':
                operacion[i-1] = operacion[i-1] * operacion[i+1]
                del operacion[i:i+2]
                #print(operación)
            elif operacion[i] == '/':
                operacion[i-1] = operacion[i-1] / operacion[i+1]
                del operacion[i:i+2]
                #print(operación)
            else:
                i += 2

        i = 1
        # luego + y -
        while i < len(operacion):
            if operacion[i] == '+':
                operacion[i-1] = operacion[i-1] + operacion[i+1]
                del operacion[i:i+2]
                #print(operación)
            elif operacion[i] == '-':
                operacion[i-1] = operacion[i-1] - operacion[i+1]
                del operacion[i:i+2]
                #print(operación)
            else:
                i += 2
        return operacion[0]
    except ZeroDivisionError:
        print("No se puede dividir por 0")
        return None


def salir():
    #Sale de la aplicación
    print(">>>Saliendo de la calculadora.<<<")
    quit()


def Visualmenu():
    #muestra el menu
    print("1.Realizar Operación")
    print("2.Salir de la Calculadora")


def ope_y_calcula():
    #se une la funcion de pedir la operacio y realizar la lista con la de calcular
    while True:
        OPERACION = pedir_operacion()
        resultado = calcular(OPERACION)
        if resultado is not None:
            print(f"El resultado es: {resultado}\n")
            break  # operación exitosa, termina el bucle
        else:
            print("Intentá de nuevo.\n")
    

   