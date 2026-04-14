import machine
import time
import dht

# ===== SENSOR =====
sensor = dht.DHT22(machine.Pin(4))
ldr = machine.ADC(machine.Pin(34))

# ===== ATUADORES =====
led_vermelho = machine.Pin(19, machine.Pin.OUT)
led_azul = machine.Pin(5, machine.Pin.OUT)

# ===== LOOP =====
while True:
    sensor.measure()
    temp = sensor.temperature()
    hum = sensor.humidity()
    luz = ldr.read()

    print("Temp:", temp)
    print("Hum:", hum)
    print("Luz:", luz)

    # automação simples
    if luz < 2000:
        led_vermelho.on()
    else:
        led_vermelho.off()

    time.sleep(2)