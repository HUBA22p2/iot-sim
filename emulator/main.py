import json
import logging
import os
import time

import paho.mqtt.client as mqtt
from dotenv import load_dotenv

from sensor import generate_telemetry

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

load_dotenv()
def on_connect(client, userdata, flags, reason_code, properties):
    logger.info("Message by broker: %s", reason_code)

DEVICE_COUNT = 20
INTERVAL = float(os.getenv("INTERVAL"))
user = os.environ["MQTT_USER"]
password = os.environ["MQTT_PASSWORD"]


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(user, password)
client.on_connect = on_connect

client.connect("localhost", 1883)
client.loop_start()


try:
    while True:
        for i in range(DEVICE_COUNT):
            device_id = f"dev-{i}"
            topic = f"devices/{device_id}/telemetry"
            data = generate_telemetry(device_id)
            payload = json.dumps(data)
            client.publish(topic, payload)
            logger.info("Send в %s: %s", topic, payload)
            time.sleep(INTERVAL)
except KeyboardInterrupt:
    logger.info("Stopped")

loop_stop()
client.disconnect()


