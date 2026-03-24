import random

words = {"programacion": ["python", "programa", "funcion"], 
         "datos": ["variable", "cadena", "entero"], 
         "estructuras": ["bucle", "lista"]}


print("Elija una de estas categorias: ")
for categorias in words:
  print(categorias)
cat = input()
lista = words[cat]
mezcladas = random.sample(lista, len(lista))

score = 6

print("¡Bienvenido al Ahorcado!")
print()

for word in mezcladas:

  guessed = []
  attempts = 6

  print("¡Nueva palabra")
  print()

  while attempts > 0:
  # Mostrar progreso: letras adivinadas y guiones para las que faltan
    progress = ""
    for letter in word:
      if letter in guessed:
        progress += letter + " "
      else:
        progress += "_ "

    # Verificar si el jugador ya adivinó la palabra completa
    print(progress)

    if "_" not in progress:
      print("¡Ganaste!")
      score += 6
      print (f"Tu puntaje fue de: {score}")
      break

    print(f"Intentos restantes: {attempts}")
    print(f"Letras usadas: {', '.join(guessed)}")

    letter = input("Ingresá una letra: ").lower()

    if len(letter) == 1 and letter.isalpha():
      if letter in guessed:
        print("Ya usaste esa letra.")
      elif letter in word:
        guessed.append(letter)
        print("¡Bien! Esa letra está en la palabra.")
      else:
        guessed.append(letter)
        attempts -= 1
        score -= 1
        print("Esa letra no está en la palabra.")
    else:
      print("Entrada no valida")

    print()
    
  else:
    print(f"¡Perdiste! La palabra era: {word}")
    print (f"Tu puntaje fue de: {score}")