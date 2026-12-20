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

### Quick Start
1. Copy `.env.example` to `.env` and set the passwords.
2. Start the stack: `docker compose up -d`.
3. Start the generator: `python emulator/main.py --devices 5`.
4. Open Grafana at `http://localhost:3000` (login/password from `.env`).
