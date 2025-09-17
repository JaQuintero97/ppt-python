ganador = False 

nombre1 = input("Como se llamara el jugador 1: ")
nombre2 = input("Como se llamara el jugador 2: ")
contador1 = 1
contador2 = 1
  


while not ganador:
    
   
    jugador1 = input('Hola ' + nombre1 + ' , que quieres jugar? (piedra - papel - tijeras): ')
    jugador2 = input('Hola ' + nombre2 + ' , que quieres jugar? (piedra - papel - tijeras): ')

    condicion1 = jugador1 == "piedra" and jugador2 == 'tijeras'
    condicion2 = jugador1 == 'papel' and jugador2 == 'piedra'
    condicion3 = jugador1 == 'tijeras' and jugador2 == 'papel'

    if jugador1 == jugador2:
        print('Ha sido un empate')
    elif condicion1 or condicion2 or condicion3:
        print('Ha ganado ' + nombre1)
        contador1 += 1
    else: 
        print('Ha ganado ' + nombre2)
        contador2 += 1

    if contador1 == 3:
        print('Ha ganado ' + nombre1)
        ganador = True
    elif contador2 == 3:
        print('Ha ganado ' + nombre2)
        ganador = True