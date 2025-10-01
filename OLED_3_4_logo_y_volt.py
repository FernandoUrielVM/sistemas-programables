# Vera Muñoz Fernando Uriel
#  Código en el cual se muestra el logo de la universidad por tres segundos y
# después muestra una gráfica que muestra el voltaje que entra con el esp32

# Texto del desarrollador original
"""
OLED with MicroPython: Raspberry Pi Pico  and ESP8266
By: Sergio Andres Castaño Giraldo
site: https://controlautomaticoeducacion.com/micropython/
GitHub: https://github.com/sergioacg/MicroPython

Useful links:
# https://docs.micropython.org/en/latest/library/framebuf.html
# https://micropython-workshop.readthedocs.io/en/latest/pages/shields/oled.html
# http://javl.github.io/image2cpp/
"""

from machine import Pin, I2C, ADC
from utime import sleep_ms
from ssd1306 import SSD1306_I2C
import framebuf
import machine
from images import (logo)


def plot_time(yp, t, x, y, var = [0.0,3.3], vpts=[25, 16, 40], hpts = [25, 55, 112]):
    """"
    Graph function of the Cartesian plane in relation to time:
    by: Sergio Andres Castaño Giraldo
    
    plot_time(yp, t, x, y, var = [0.0,3.3], vpts=[25, 16, 40], hpts = [25, 55, 112]):

    yp: dependent variable
    t: time (used while the Cartesian plane is not complete)
    x: List of two positions of variable x, x[0] is the position in past x and x[1] position of current x.
    y: List of two positions of the variable y, y[0] is the position in y past and y[1] position of current x.
    var = [0.0,3.3]: Magnitude of the variable (default voltage)
    vpts = [25, 16, 40]: points on the vertical y axis.
    hpts = [25, 55, 112]: points on the vertical x axis.

    Example:
    #Global Variables
    t = 0
    y = [55, 55]
    x = [25, 25]
    #Function:
    volts = pot.read_u16 () * FACTOR
    t, x, y = plot_time (volts, t, x, y)
    sleep_ms (500)
    """
    #Dibuja los ejes
    oled.vline(vpts[0], vpts[1], vpts[2], 1) #x, y, h
    oled.hline(hpts[0], hpts[1], hpts[2], 1) #x, y, w
    oled.text(str(round(var[0],1)), vpts[0]-25, hpts[1]-5)
    oled.text(str(round(var[1],1)), vpts[0]-25, vpts[1])
    
    y[1] = int((yp-var[0])/(var[1]-var[0]) * (vpts[1]-hpts[1]) + hpts[1])
    if t < hpts[2] - hpts[0]:
        x[1] = x[0]+1
    else:
        x[1] = hpts[2]
    
    # dibuja una línea
    oled.line(x[0],y[0],x[1],y[1],1)
    oled.show()
    
    #actualiza los valores
    y[0] = y[1]
    x[0] = x[1]
    
    # Checa si la gráfica está completa si es el caso hace avanzar la gráfica para
    #continuar 
    if t > hpts[2] - hpts[0]:
        #Borra los primeros líneas de valores y
        oled.fill_rect(vpts[0],vpts[1],2,vpts[2],0)
        #Borra toda la escala del eje y
        oled.fill_rect(vpts[0]-25, vpts[1],vpts[0],vpts[2]+5,0)
        #desplaza el gráfico un píxel a la izquierda
        oled.scroll(-1,0)
        #Dibuja los ejes
        oled.vline(vpts[0], vpts[1], vpts[2], 1) #x, y, h
        oled.hline(hpts[0], hpts[1], hpts[2], 1) #x, y, w
        oled.text(str(round(var[0],1)), vpts[0]-25, hpts[1]-5)
        oled.text(str(round(var[1],1)), vpts[0]-25, vpts[1])
    else:
        #Dibuja nuevo valor
        t += 1
    
    return t,x,y
        



if __name__ == '__main__':
    
    WIDTH = 128
    HEIGHT = 64
    FACTOR = 3.3 / (65535)
    
    i2c = machine.SoftI2C(scl=machine.Pin(22), sda=machine.Pin(21))
    pot = ADC(34)
    
    oled = SSD1306_I2C(WIDTH, HEIGHT, i2c)
    
    
    buffer = bytearray(logo)
    
    fb = framebuf.FrameBuffer(buffer,WIDTH,HEIGHT,framebuf.MONO_HLSB)
    
    #Variables glovales
    t = 0
    y = [55, 55]
    x = [25, 25]
    
    #Muestra el logo 3 segundos
    oled.fill(0)
    oled.blit(fb,0,0)
    oled.show()
    sleep_ms(3000)
    oled.fill(0)
    
    # ciclo para dibujar la gráfica de voltaje
    while True:
        volts = pot.read_u16() * FACTOR
        t,x,y = plot_time(volts,t,x,y)
        oled.fill_rect(0,0,120,15,0)
        oled.text("Volts: ", 0, 0)
        oled.text(str(round(volts,1)), 52, 0)
        oled.show()
        sleep_ms(100)
        