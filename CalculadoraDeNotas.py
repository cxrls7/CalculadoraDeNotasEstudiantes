print("---BIENVENIDO A LA CALCULADORA DE NOTAS---")
print()
print("Esta calculadora te ayudará a obtener el promedio de tus notas de examen.")
print()
print("Por favor, ingresa las notas de tus tres exámenes a continuación.")
print("Recuerda que las notas deben ser números decimales entre 0 y 10.")
print()

nota1 = float(input("Ingrese la nota del primer examen: "))
print()
nota2 = float(input("Ingrese la nota del segundo examen: "))
print()
nota3 = float(input("Ingrese la nota del tercer examen: "))
print()
# Calcular el promedio de las notas
promedio = (nota1 + nota2 + nota3) / 3
print()
# Mostrar el resultado al usuario
print("El promedio de tus notas es: ", promedio)
print()
print("¡Gracias por usar la calculadora de notas! ¡Sigue esforzándote en tus estudios!")