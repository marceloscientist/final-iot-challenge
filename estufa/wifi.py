# wifi.py
import time
import network

def conectar_wifi(ssid="Wokwi-GUEST", senha=""):
    wifi = network.WLAN(network.STA_IF)
    wifi.active(True)
    if not wifi.isconnected():
        print("Conectando ao WiFi... - wifi.py:9")
        wifi.connect(ssid, senha)

        # Timeout de 10 segundos
        for _ in range(10):
            if wifi.isconnected():
                break
            time.sleep(1)

    if wifi.isconnected():
        print("WiFi conectado! - wifi.py:19", wifi.ifconfig())
        return wifi
    else:
        raise OSError("Falha ao conectar ao Wi-Fi")