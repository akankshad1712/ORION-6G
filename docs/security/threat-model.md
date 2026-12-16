# Threat model

## Assets
- Experiment integrity and reproducibility metadata
- Model artifacts and policy configuration
- User identities and role assignments
- Decision and execution audit history

## Threats and mitigations
| Threat | Mitigation |
|---|---|
| Unauthorized policy execution | OIDC + role checks + approval gate |
| Stale recommendation | Configuration version check |
| Malformed telemetry | Schema validation and quarantine |
| Duplicate event | Idempotency key / event ID |
| Secret leakage | Environment variables, secret manager in deployment |
| Audit tampering | Append-only application semantics; external immutable storage is future work |
| Model poisoning | Dataset provenance, model review and evaluation gates |

The initial local prototype is not production-hardened. Do not expose it to the public internet with default credentials.
