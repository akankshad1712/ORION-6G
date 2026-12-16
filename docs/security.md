# Security notes

This repository is for local development only.

- Change all default credentials before exposing any service.
- Do not expose PostgreSQL or Kafka to untrusted networks.
- Add OAuth2/OIDC, role-based access control and service identity before multi-user use.
- Add TLS for all service-to-service and browser/API traffic.
- Validate event schemas at the ingestion boundary.
- Add payload size limits, rate limits, audit retention and secret management.
- Treat model output as advisory and require a deterministic policy gate before simulated actions.
