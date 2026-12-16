CREATE TABLE IF NOT EXISTS telemetry_event (
    event_id VARCHAR(160) PRIMARY KEY,
    scenario_id VARCHAR(100) NOT NULL,
    cell_id VARCHAR(100) NOT NULL,
    event_timestamp TIMESTAMPTZ NOT NULL,
    throughput_mbps DOUBLE PRECISION NOT NULL CHECK (throughput_mbps >= 0),
    latency_ms DOUBLE PRECISION NOT NULL CHECK (latency_ms >= 0),
    packet_loss_pct DOUBLE PRECISION NOT NULL CHECK (packet_loss_pct BETWEEN 0 AND 100),
    utilization_pct DOUBLE PRECISION NOT NULL CHECK (utilization_pct BETWEEN 0 AND 100),
    active_ues INTEGER NOT NULL CHECK (active_ues >= 0),
    ingested_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_telemetry_cell_time
    ON telemetry_event (cell_id, event_timestamp DESC);

CREATE TABLE IF NOT EXISTS experiment (
    id BIGSERIAL PRIMARY KEY,
    scenario_id VARCHAR(100) NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'RECEIVED',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
