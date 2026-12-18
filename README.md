# IoT-Sim — IoT Device Network Emulator

A platform for simulating a fleet of virtual sensors, collecting telemetry, and monitoring without using real hardware.

### Technology Stack
- **Emulator:** Python 3.11, paho-mqtt, asyncio
- **Infrastructure:** Docker, Docker Compose, Eclipse Mosquitto, InfluxDB 2.x, Grafana
- **CI/CD & Ops:** GitHub Actions, Bash, Docker Hub

### Repository Structure
- `/emulator` — Python sensor generator code and Dockerfile
- `/deploy` — docker-compose, Telegraf/Mosquitto configs
- `/grafana` — dashboard and alert provisioning
- `/scripts` — utilities for backup and network configuration

HEAD
### Quick Start
1. Copy `.env.example` to `.env` and set the passwords.
2. Start the stack: `docker compose up -d`.
3. Start the generator: `python emulator/main.py --devices 5`.
4. Open Grafana at `http://localhost:3000` (login/password from `.env`).
8fdeec9 (added cd delpoy to README)

### How to add password file to mosquitto
1. Create file for passwords
mosquitto_passwd -c mosquitto/config/passwd iot_user
2. Don't push file in git
git check-ignore -v mosquitto/config/passwd .env
3. Change config. Change parameter "allow_anonymous" to false
4. Create file mosquitto/config/passwd and set strong password into this file(min 8 characters)
4. Add parametr password_file /mosquitto/config/passwd
5. Restart and check
docker compose up -d --force-recreate mosquitto
docker compose logs mosquitto
