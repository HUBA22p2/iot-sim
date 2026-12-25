import argparse
import json
import logging
import os
import time

import paho.mqtt.client as mqtt
from dotenv import load_dotenv

from sensor import generate_telemetry

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def parse_args():
    parser = argparse.ArgumentParser(description="Sensor telemetry generator")
    parser.add_argument(
        "--devices", type=int, default=5, help="number of simulated devices"
    )
    parser.add_argument(
        "--interval", type=float, default=3, help="seconds between messages"
    )
    return parser.parse_args()


def on_connect(client, userdata, flags, reason_code, properties):
    logger.info("Message by broker: %s", reason_code)


def main():
    args = parse_args()
    load_dotenv()

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.username_pw_set(os.environ["MQTT_USER"], os.environ["MQTT_PASSWORD"])
    client.on_connect = on_connect

    client.connect("localhost", 1883)
    client.loop_start()

    try:
        while True:
            for i in range(args.devices):
                device_id = f"dev-{i}"
                topic = f"devices/{device_id}/telemetry"
                payload = json.dumps(generate_telemetry(device_id))
                client.publish(topic, payload)
                logger.info("Send to %s: %s", topic, payload)
                time.sleep(args.interval)
    except KeyboardInterrupt:
        logger.info("Stopped")
    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()