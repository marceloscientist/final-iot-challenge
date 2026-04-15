import machine
import time
import dht
from wifi import conectar_wifi
from MQTTconnect import mqtt_conect
from atuadores import ligar_led_azul, desligar_led_azul
from comandos import tratar_comando,aplicar_estados

# WIFI
import wifi

try:
    rede = conectar_wifi()
    # só depois de conectado, iniciar MQTT
    # mqtt_connect()
except OSError as e:
    print("Erro de WiFi: - main.py:17", e)

# MQTT
client = mqtt_conect(callback=tratar_comando)



# ===== SENSOR =====
sensor = dht.DHT22(machine.Pin(4))
ldr = machine.ADC(machine.Pin(34))

# ===== ATUADORES =====
led_vermelho = machine.Pin(19, machine.Pin.OUT)
led_azul = machine.Pin(5, machine.Pin.OUT)



while True:
    try:
        client.publish("senai/iot/temp", str(temp))
        client.publish("senai/iot/luz", str(luz))
        client.publish("senai/iot/hum", str(hum))

        client.check_msg()

    except OSError as e:
        print("Erro de conexão MQTT: - main.py:43", e)
        conectar_wifi()
    except Exception as e:
        print("Erro geral: - main.py:46", e)

    sensor.measure()
    temp = sensor.temperature()
    hum = sensor.humidity()
    luz = ldr.read()


    print("Temp: - main.py:54", temp)
    print("Hum: - main.py:55", hum)
    print("Luz: - main.py:56", luz)

    # automação simples
    if luz < 2000:
        led_vermelho.on()
    else:
        led_vermelho.off()

    time.sleep(2)