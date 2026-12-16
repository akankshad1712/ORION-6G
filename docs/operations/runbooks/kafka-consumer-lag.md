# Runbook: consumer lag (planned streaming phase)

1. Confirm producer rate and consumer lag trend.
2. Check consumer health and recent restarts.
3. Inspect processing latency and database write errors.
4. Verify partition assignment and rebalance activity.
5. Scale consumers only up to the partition count and available resources.
6. If malformed messages are blocking progress, inspect the dead-letter queue.
7. Record incident start, impact, mitigation and recovery time.

This runbook is a design artifact until Kafka is integrated.
