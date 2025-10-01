# Vera Muñoz Fernando Uriel
#  Este programa imprime un personajito en pantalla una cantidad
# de N veces más grande que el usuario indica

# importa cosas
import machine
import ssd1306
from time import sleep

# Método que imprime un cuadrado del tamaño y posición que indica
def pintar(x, y, c, n):
    for i in range(n):
        for j in range(n):
            oled.pixel(x*n+i, y*n+j, c)

# crea objetos
i2c = machine.SoftI2C(scl=machine.Pin(22), sda=machine.Pin(21))
pin = machine.Pin(16, machine .Pin.OUT)
pin.value(0)
 #Configura GPIO16 en bajo para resetear el OLED
pin.value(1)
 #Mientras que el OLED esté ejecutándose, GPIO16 debe estar en 1
oled_ancho = 128
oled_alto = 64
oled = ssd1306.SSD1306_I2C(oled_ancho, oled_alto, i2c)
oled.fill(0)
# input del usuario que indica cuanto se agranda el personaje
aumento = int(input("Ingrese el número de incremento: "))
# Matriz que contiene el diseño del persoonaje
ICONO = [ # Matriz de puntos
[ 0, 0, 1, 0, 0, 0, 1, 0, 0],
[ 0, 0, 1, 0, 0, 0, 1, 0, 0],
[ 0, 1, 1, 1, 1, 1, 1, 1, 0],
[ 1, 1, 0, 0, 1, 0, 0, 1, 1],
[ 1, 1, 1, 1, 1, 1, 1, 1, 1],
[ 1, 0, 1, 0, 0, 0, 1, 0, 1],
[ 1, 0, 1, 1, 1, 1, 1, 0, 1],
[ 0, 0, 1, 1, 0, 1, 1, 0, 0],
[ 0, 1, 1, 1, 0, 1, 1, 1, 0],
]
# For que llama al método que colorea cuadrados en lugar de pixeles
for y, fila in enumerate(ICONO): 
    for x, c in enumerate(fila):
        pintar(x, y, c, aumento)
oled.show()