import machine
from atuadores import (
    ligar_led_azul,desligar_led_azul
)

# Estados globais
estado_led_azul = False


def aplicar_estados():
    if estado_led_azul:
        ligar_led_azul()
    else:
        desligar_led_azul()

def tratar_comando(topic, msg):
    global estado_led_azul
    comando = msg.decode().replace(" ", "")  # remove espaços extras
    print("Comando recebido: - comandos.py:19", comando)

    # Agora cada comando faz toggle
    if comando == "LEDAZUL":
        estado_led_azul = not estado_led_azul

    aplicar_estados()

