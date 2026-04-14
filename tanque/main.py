import machine
import time
import dht

# ===== SENSOR =====
pot = machine.ADC(machine.Pin(34))
sensor = dht.DHT22(machine.Pin(4))

# ===== ATUADORES =====
led_alerta = machine.Pin(19, machine.Pin.OUT)
led_bomba = machine.Pin(5, machine.Pin.OUT)

#==== LOOP =====
while True:
    nivel = pot.read()
    
    sensor.measure()
    temp = sensor.temperature()

    print("Nivel:", nivel)
    print("Temp:", temp)

    if nivel > 3000:
        led_alerta.on()
    else:
        led_alerta.off()

    time.sleep(2)