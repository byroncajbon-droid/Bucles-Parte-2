import pyfiglet

titulo = pyfiglet.figlet_format("Byron")
print(titulo)

#Ejercicio #12 Link
#Bucles E12
#Byron Bolaj

frase = input("Introduce una frase: ")
letra = input("Introduce una letra")
contador = 0
for i in frase:
    if i == letra:
        contador += 1
print("La letra '%s' aparece %2i veces en la frase '%s'." % (letra, contador, frase))