# Operations guide

## Health checks
- API: `GET http://localhost:8080/actuator/health`
- Metrics: `GET http://localhost:8080/api/v1/metrics`
- Dashboard: `http://localhost:3000`

## Troubleshooting
- **Dashboard says waiting:** check `docker compose -f infra/docker-compose.yml logs control-plane` and confirm telemetry was produced.
- **Kafka unavailable:** inspect Kafka logs and restart the compose stack.
- **Database connection error:** wait for PostgreSQL health check; verify `.env` credentials.
- **Port conflict:** stop the process using the port or change the host-side port mapping.

## Reset
`docker compose -f infra/docker-compose.yml down -v` deletes local database and Kafka volumes. This is destructive to local test data.
