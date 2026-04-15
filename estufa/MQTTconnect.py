from umqtt.simple import MQTTClient
import time

TOPIC_CMD = "senai/iot/cmd/irrigar"  # Definição do tópico de comando

def mqtt_conect(callback=None):
    client_id = "esp30-" + str(time.ticks_ms())
    broker = "test.mosquitto.org"
    port = 1883
    client = MQTTClient(client_id, broker, port=port, keepalive=60)

    if callback:
        client.set_callback(callback)

    while True:
        try:
            print("Conectando ao MQTT... - MQTTconnect.py:17")
            client.connect()
            print("MQTT Conectado! - MQTTconnect.py:19")

            if callback:
                client.subscribe(TOPIC_CMD)
                print("Inscrito em: - MQTTconnect.py:23", TOPIC_CMD)

            break  # Sai do loop após conectar com sucesso
        except Exception as e:
            print("Falha ao conectar, tentando novamente... - MQTTconnect.py:27", e)
            time.sleep(2)

    return client