import random


def Adivina_el_numero(x):
   
   print("=====================================")
   print("Bienvenido al juego trata de acertar!")
   print("=====================================")
   
   print("Tu meta es adivinar el numero generado por la computadora")

   numero_aleatorio = random.randint(1, x)

   prediction = 0
   intentos = 0
   while prediction != numero_aleatorio:
      
      prediction = int(input(f"Adivina un numero entre 1 y {x}: "))
      intentos += 1

      if prediction < numero_aleatorio:
        print("El numero que digitaste es menor al deseado.")

      elif prediction > numero_aleatorio:
        print("El numero que digitaste es mayor que el deseado.")

      else:
        print(f"Felicitacines! Adivinaste el numero {numero_aleatorio} correctamente en {intentos} intentos.")


Adivina_el_numero(10)

    

    

   




