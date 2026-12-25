import argparse
import json
import logging
import os
import sys
import threading
import time

import paho.mqtt.client as mqtt
from dotenv import load_dotenv
from sensor import generate_telemetry

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

CONNECT_TIMEOUT = 10
broker_answered = threading.Event()


def parse_args():
    parser = argparse.ArgumentParser(description="Sensor telemetry generator")
    parser.add_argument(
        "--devices", type=int, default=5, help="number of simulated devices"
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=5,
        help="seconds between messages of each device",
    )
    parser.add_argument("--host", default=os.getenv("MQTT_HOST", "localhost"))
    parser.add_argument("--port", type=int, default=os.getenv("MQTT_PORT", "1883"))
    args = parser.parse_args()
    if args.devices < 1 or args.interval <= 0:
        parser.error("--devices must be at least 1 and --interval greater than 0")

    return args


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code.is_failure:
        logger.error("Broker refused the connection: %s", reason_code)
        client.disconnect()
    else:
        logger.info("Connected to the broker")
    broker_answered.set()


def connect(host, port):
    user = os.getenv("MQTT_USER")
    password = os.getenv("MQTT_PASSWORD")
    if not user or not password:
        logger.error("Set MQTT_USER and MQTT_PASSWORD in emulator/.env")
        sys.exit(1)

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.username_pw_set(user, password)
    client.on_connect = on_connect

    try:
        client.connect(host, port)
    except OSError as error:
        logger.error("Cannot connect to %s:%s: %s", host, port, error)
        sys.exit(1)

    client.loop_start()
    if not broker_answered.wait(CONNECT_TIMEOUT):
        logger.error("No answer from the broker in %s seconds", CONNECT_TIMEOUT)
        sys.exit(1)
    if not client.is_connected():
        sys.exit(1)
    return client


def publish_telemetry(client, device_id):
    topic = f"devices/{device_id}/telemetry"
    payload = json.dumps(generate_telemetry(device_id))
    info = client.publish(topic, payload, qos=1)
    if info.rc == mqtt.MQTT_ERR_SUCCESS:
        logger.info("Send to %s: %s", topic, payload)
    else:
        logger.warning("Failed to send to %s: %s", topic, mqtt.error_string(info.rc))


def main():
    load_dotenv()
    args = parse_args()
    client = connect(args.host, args.port)

    try:
        while True:
            started = time.monotonic()
            for i in range(args.devices):
                publish_telemetry(client, f"dev-{i}")
            time.sleep(max(0, args.interval - (time.monotonic() - started)))
    except KeyboardInterrupt:
        logger.info("Stopped")
    finally:
        client.disconnect()
        client.loop_stop()


if __name__ == "__main__":
    main()