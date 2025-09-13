# Calculadora de Área de Rectángulo
print("📐 Vamos a calcular el área de un rectángulo.")
lado1 = float(input("Ingresa la base: "))
lado2 = float(input("Ingresa la altura: "))
resultado = lado1 * lado2
print(f"El área es {resultado} unidades cuadradas.")

# Conversor de Temperatura
print("Convertidor de Celsius a Fahrenheit")
c = float(input("Temperatura en Celsius: "))
f = (9 * c / 5) + 32
print(f"{c}°C equivalen a {f}°F")

# Concatenación de Cadenas 
nombre = input("Escribe tu nombre: ")
apellido = input("Ahora tu apellido: ")
completo = f"{nombre} {apellido}"
print("Tu nombre completo es:", completo)

# Verificador de Número Par o Impar 
n = int(input("Introduce un número entero: "))
if n % 2 == 0:
    print("Es un número par.")
else:
    print("Es un número impar.") 

# Elegibilidad para Votar 
edad = int(input("¿Cuál es tu edad?: "))
if edad >= 18:
    print("Puedes votar.")
else:
    print(" No tienes edad suficiente para votar.")

    # Comparador de Números 
x = float(input("Primer valor: "))
y = float(input("Segundo valor: "))
if x > y:
    print("El primero es mayor.")
elif x < y:
    print("El segundo es mayor.")
else:
    print("Ambos son iguales.")

    # Operadores Lógicos 
valor = int(input("Escribe un número: "))
if 10 <= valor <= 20:
    print("Está dentro del rango permitido.")
else:
    print("Fuera del rango.")

# Verificación de Contraseña Simple 🔐
clave_correcta = "segura2025"
clave_usuario = input("Introduce tu contraseña: ")
if clave_usuario == clave_correcta:
    print(" Acceso permitido.")
else:
    print(" Contraseña incorrecta.")
 
 # calculadora de Descuento 
precio_original = float(input("Precio del producto: $"))
if precio_original > 100:
    preciofinal = precio_original * 0.85
else:
    preciofinal = precio_original
print(f"Precio con descuento: ${preciofinal:.2f}")

# Clasificador de Números 
num = float(input("Introduce un número: "))
if num > 0:
    print("Es positivo.")
elif num < 0:
    print("Es negativo.")
else:
    print("Es cero.")

# Año Bisiesto 
año = int(input("Introduce un año: "))
if año % 4 == 0 and (año % 100 != 0 or año % 400 == 0):
    print("Es un año bisiesto.")
else:
    print("No es bisiesto.")

    # Calculadora de Calificaciones 
nota = int(input("Nota (0-100): "))
if nota >= 90:
    print("Calificación: A")
elif nota >= 80:
    print("Calificación: B")
elif nota >= 70:
    print("Calificación: C")
elif nota >= 60:
    print("Calificación: D")
else:
    print("Calificación: F")

 # Verificador de Vocal o Consonante
letra = input("Escribe una letra: ").lower()
if letra in "aeiou":
    print("Es una vocal.")
else:
    print("Es una consonante.")
 #  Selección de Menú 
print("Menú:\n1. Hamburguesa\n2. Pizza\n3. Ensalada")
eleccion = input("Selecciona una opción (1-3): ")
if eleccion == "1":
    print(" Elegiste Hamburguesa.")
elif eleccion == "2":
    print(" Elegiste Pizza.")
elif eleccion == "3":
    print(" Elegiste Ensalada.")
else:
    print("Opción no válida.")

# Tipo de Triángulo 
l1 = float(input("Lado 1: "))
l2 = float(input("Lado 2: "))
l3 = float(input("Lado 3: "))
if l1 == l2 == l3:
    print("Triángulo equilátero.")
elif l1 == l2 or l2 == l3 or l1 == l3:
    print("Triángulo isósceles.")
else:
    print("Triángulo escaleno.")

# El Mayor de Tres Números
a = float(input("Número A: "))
b = float(input("Número B: "))
c = float(input("Número C: "))
mayor = a
if b > mayor:
    mayor = b
if c > mayor:
    mayor = c
print("El número mayor es:", mayor)

# Calculadora de IMC 
peso = float(input("Peso en kg: "))
altura = float(input("Altura en metros: "))
imc = peso / ("altura  2")
print(f"Tu IMC es {imc:.2f}")
if imc < 18.5:
    print("Bajo peso")
elif imc < 25:
    print("Peso normal")
elif imc < 30:
    print("Sobrepeso")
else:
    print("Obesidad")

# Costo de Envío 
zona = input("Zona de destino (A/B/C): ").upper()
peso = float(input("Peso del paquete (kg): "))
if zona == "A":
    tarifa = 10 if peso <= 5 else 20
elif zona == "B":
    tarifa = 15 if peso <= 5 else 25
elif zona == "C":
    tarifa = 20 if peso <= 5 else 30
else:
    tarifa = 0
print(f"Costo de envío: ${tarifa}")

# Resolución de Ecuación Cuadrática 
import math
a = float(input("Coeficiente a: "))
b = float(input("Coeficiente b: "))
c = float(input("Coeficiente c: "))
discriminante = b**2 - 4*a*c
if discriminante < 0:
    print("No hay soluciones reales.")
elif discriminante == 0:
    x = -b / (2*a)
    print("Una solución real:", x)
else:
    x1 = (-b + math.sqrt(discriminante)) / (2*a)
    x2 = (-b - math.sqrt(discriminante)) / (2*a)
    print("Dos soluciones reales:", x1, "y", x2)

# Juego: Piedra, Papel o Tijera
jugador1 = input("Jugador 1: piedra, papel o tijera: ").lower()
jugador2 = input("Jugador 2: piedra, papel o tijera: ").lower()
if jugador1 == jugador2:
    print("Empate.")
elif (jugador1 == "piedra" and jugador2 == "tijera") or \
     (jugador1 == "papel" and jugador2 == "piedra") or \
     (jugador1 == "tijera" and jugador2 == "papel"):
    print("Jugador 1 gana.")
else:
    print("Jugador 2 gana.")