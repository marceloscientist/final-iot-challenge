import machine

led_azul = machine.Pin(5, machine.Pin.OUT)


def ligar_led_azul():
    led_azul.on()

def desligar_led_azul():
    led_azul.off()

