import json, os, random, socket, ssl, time
import paho.mqtt.client as mqtt

HOST = os.getenv("MQTT_HOST", "localhost")
PORT = int(os.getenv("MQTT_PORT", "8883"))
INTERVAL = float(os.getenv("PUBLISH_INTERVAL", "2"))
USER = os.getenv("MQTT_USER")
PASSWORD = os.getenv("MQTT_PASSWORD")
CA_CERT = os.getenv("MQTT_CA_CERT", "/etc/mosquitto/certs/ca.crt")
SENSOR_ID = os.getenv("SENSOR_ID", socket.gethostname())

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=SENSOR_ID)
if PORT == 8883:
    client.tls_set(ca_certs=CA_CERT, cert_reqs=ssl.CERT_REQUIRED,
                   tls_version=ssl.PROTOCOL_TLS_CLIENT)
if USER:
    client.username_pw_set(USER, PASSWORD)

while True:
    try:
        client.connect(HOST, PORT)
        break
    except (OSError, ssl.SSLError) as e:
        print(f"Connexion impossible ({e}), nouvelle tentative...", flush=True)
        time.sleep(2)

client.loop_start()
temp, hum = random.uniform(18, 28), random.uniform(40, 60)
while True:
    temp += random.uniform(-0.3, 0.3)
    hum += random.uniform(-1, 1)
    payload = {"temperature": round(temp, 2), "humidity": round(hum, 2)}
    client.publish(f"sensors/{SENSOR_ID}/data", json.dumps(payload))
    print(SENSOR_ID, payload, flush=True)
    time.sleep(INTERVAL)