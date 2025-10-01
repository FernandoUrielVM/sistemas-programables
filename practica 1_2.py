 # FUNCIÓN PARA ESTABLECER LA CONEXIÓN WIFI (STATION)
import network
 # Importa el módulo network
def do_connect(ssid, password):
    wlan = network.WLAN(network.STA_IF)  # Instancia el objeto wlan para controlar 
    #la interfaz STA
    if not wlan.isconnected(): 
        wlan.active(True)  
        wlan.connect(ssid, password)  
        print('Conectando a la red', ssid + "...")

        while not wlan.isconnected():  
            pass
 # Si no existe conexión...
 # Activa la interfaz STA del ESP32
 # Inicia la conexión con el AP
 # ...si no se ha establecido la conexión...
 # ...repite el bucle...
    print('Configuración de red (IP/netmask/gw/DNS):', wlan.ifconfig())
 # Llamada a la función con los datos correspondientes
do_connect("Chocolate", "Pollo4444")
