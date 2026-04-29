import pyfiglet

titulo = pyfiglet.figlet_format("Byron")
print(titulo)

#Ejercicio #11 Link
#Bucles E11
#Byron Bolaj

word = input("Introduce una palabra: ")
for i in range(len(word)-1, -1, -1):
    print(word[i])
    