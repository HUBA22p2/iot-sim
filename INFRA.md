1. **Requirements**: Docker Engine ≥20.10, Docker Compose ≥2.0.
2. **Cloning**:
   bash
   git clone https://github.com/yourorg/iot-sim.git
   cd iot-sim
   
3. **Environment setup**:
   bash
   cp .env.example .env   # set passwords and tokens
   
4. **Starting the stack**:
   bash
   docker compose up -d
   
   - Mosquitto: `1883` (MQTT), `9001` (WebSocket)
   - InfluxDB: `8086`
   - Grafana: `3000`
   - Telegraf: `8125` (statsd) and a connection to MQTT
5. **Verification**:
   - `docker compose ps` – all services are `Up`.
   - Logs: `docker compose logs -f <service>`.
   - Open Grafana at `http://localhost:3000` and make sure the InfluxDB datasource is present.
6. **Stopping and cleanup**:
   bash
   docker compose down --volumes --remove-orphans
   
7. **Folder structure**:
   - `/emulator` – generator code, Dockerfile (owner: Nikita).
   - `/deploy` – `docker-compose.yml`, Mosquitto and Telegraf configs (owner: Lyokha).
   - `/grafana` – provisioning of dashboards and alerts (owner: Kirill).
   - `/scripts` – backup, network utils (owner: Kirill).
8. **Infrastructure rules**:
   - Everything is deployed via `docker-compose`.
   - Pin image versions (e.g. `eclipse-mosquitto:2.0.15`).
   - Configs live in the repository, data lives in named volumes (`mosquitto_data`, `influxdb_data`, `grafana_data`).
   - No manual changes on the host after `docker compose up`.
