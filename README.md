# Projet 5 - Chaîne IoT (étape 1 : Docker Compose)

## Lancer
    docker compose up -d --build

## Vérifier
- Capteurs : `docker compose logs -f sensor`
- InfluxDB : http://localhost:8086 (admin / adminpassword123)
- Grafana  : http://localhost:3000 (admin / admin)

## Dashboard Grafana
Dashboards > New > Add visualization > datasource InfluxDB, requête Flux :

    from(bucket: "iot")
      |> range(start: v.timeRangeStart, stop: v.timeRangeStop)
      |> filter(fn: (r) => r._measurement == "sensor_data" and r._field == "temperature")

## Monter en charge
    docker compose up -d --scale sensor=10
