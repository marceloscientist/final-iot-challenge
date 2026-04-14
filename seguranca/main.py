import machine
import time

# ===== SENSOR =====
pir = machine.Pin(13, machine.Pin.IN)

# ===== ATUADORES =====
led = machine.Pin(18, machine.Pin.OUT)
buzzer = machine.Pin(21, machine.Pin.OUT)

# ===== LOOP =====
while True:
    movimento = pir.value()

    print("Movimento:", movimento)

    if movimento:
        led.on()
        buzzer.on()
    else:
        led.off()
        buzzer.off()

    time.sleep(1)