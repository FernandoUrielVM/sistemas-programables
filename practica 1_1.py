import machine
import time

led=machine.Pin(2,machine.Pin.OUT)
led2 = machine.Pin(4,machine.Pin.OUT)

led.on()
led2.on()

led.value(0)
led.value(True)
led.value(False)
led.value(True)



while True:
    led.on()
    led2.on()
    time.sleep(0.25)
    led2.off()
    time.sleep(0.25)
    led.off()
    led2.on()
    time.sleep(0.25)
    led2.off()
    time.sleep(0.25)
