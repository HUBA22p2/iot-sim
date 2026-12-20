# IoT-Sim — IoT Device Network Emulator

A platform for simulating a fleet of virtual sensors, collecting telemetry, and monitoring without using real hardware.

### Technology Stack
A platform for simulating a fleet of virtual sensors, collecting telemetry, and monitoring without real hardware.

### Tech Stack
- **Emulator:** Python 3.11, paho-mqtt, asyncio
- **Infrastructure:** Docker, Docker Compose, Eclipse Mosquitto, InfluxDB 2.x, Grafana
- **CI/CD & Ops:** GitHub Actions, Bash, Docker Hub

### Repository Structure
- `/emulator` — Python sensor generator code and Dockerfile
- `/deploy` — docker-compose, Telegraf/Mosquitto configs
- `/grafana` — dashboard and alert provisioning
- `/scripts` — utilities for backup and network configuration

### Quick Start
1. Copy `.env.example` to `.env` and set the passwords.
2. Start the stack: `docker compose up -d`.
3. Start the generator: `python emulator/main.py --devices 5`.
4. Open Grafana at `http://localhost:3000` (login/password from `.env`).
8fdeec9 (added cd delpoy to README)
- `/deploy` — Docker Compose configurations, Telegraf/Mosquitto configs
- `/grafana` — Dashboard and alert provisioning
- `/scripts` — Backup and network setup utilities

### Quick Start
1. `cd ./deploy`
2. Copy `.env.example` to `.env`, set passwords and generate INFLUXDB_INIT_TOKEN (openssl rand -hex 32).
3. Start the stack: `docker compose up -d`.
4. Run the generator: `python ../emulator/main.py --devices 5`.
5. Open Grafana at `http://localhost:3000` (username/password from `.env`).

### How to Add a Password File to Mosquitto
Run all commands from /deploy  
1. Create the password file:
   `docker run --rm -it -v "$(pwd)/mosquitto/config:/mosquitto/config" eclipse-mosquitto:2.0.23 mosquitto_passwd -c /mosquitto/config/passwd iot_user`
2. Make sure the file is not committed to Git:
   `git check-ignore -v mosquitto/config/passwd .env`
3. Update the config: 
  1) uncomment `password_file /mosquitto/config/passwd`
  2) set `allow_anonymous` to `false`
4. Restart service using the `docker compose restart mosquitto`
5. Verify with mosquitto_pub -u iot_user -P ...  and an anonymous attempt that should fail
