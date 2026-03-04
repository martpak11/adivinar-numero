from random import randint
number = str(randint(1,100))
def ask():
    question = input('en 5 intentos prueba a ver si eres capaz de adivinar el número del 1 al 100')
    if question == number:
        print('Felicidades ganaste!')
        return
    for a in range (2):
        question = input('en 5 intentos prueba a ver si eres capaz de adivinar el número del 1 al 100')
        if question == number:
            print('Felicidades, ganaste!')
            return
    if question != number:
        help = input('Quieres ayuda?')
        if help == 'si':
            print('El segundo digito es:', number[1])
            question = input('en 5 intentos prueba a ver si eres capaz de adivinar el número del 1 al 100')
            if question != number:
                question = input('en 5 intentos prueba a ver si eres capaz de adivinar el número del 1 al 100')
        else:
            question = input('en 5 intentos prueba a ver si eres capaz de adivinar el número del 1 al 100')
            if question != number:
                question = input('en 5 intentos prueba a ver si eres capaz de adivinar el número del 1 al 100')
    if question == number:
        print('Felicidades, ganaste!')
        return
    else:
        print('Perdiste, mejor suerte la proxima')
        print('El número era:', number)
        return



ask()
