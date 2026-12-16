-- Initial ORION metadata schema (PostgreSQL)
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE scenarios (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL,
    version INTEGER NOT NULL DEFAULT 1,
    configuration JSONB NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE(name, version)
);

CREATE TABLE experiments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    scenario_id UUID NOT NULL REFERENCES scenarios(id),
    status TEXT NOT NULL CHECK (status IN ('CREATED','RUNNING','STOPPED','COMPLETED','FAILED')),
    seed BIGINT NOT NULL,
    git_commit TEXT,
    dataset_sha256 TEXT,
    started_at TIMESTAMPTZ,
    ended_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE network_cells (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    experiment_id UUID NOT NULL REFERENCES experiments(id) ON DELETE CASCADE,
    cell_code TEXT NOT NULL,
    region_code TEXT NOT NULL,
    capacity_mbps NUMERIC(12,3) NOT NULL CHECK (capacity_mbps > 0),
    UNIQUE(experiment_id, cell_code)
);

CREATE TABLE decisions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    experiment_id UUID NOT NULL REFERENCES experiments(id),
    decision_type TEXT NOT NULL,
    source_model_version TEXT,
    configuration_version BIGINT NOT NULL,
    proposed_action JSONB NOT NULL,
    status TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE executions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    decision_id UUID NOT NULL REFERENCES decisions(id),
    idempotency_key TEXT NOT NULL UNIQUE,
    status TEXT NOT NULL,
    before_state JSONB,
    after_state JSONB,
    failure_reason TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    completed_at TIMESTAMPTZ
);

CREATE TABLE audit_events (
    id BIGSERIAL PRIMARY KEY,
    actor_subject TEXT NOT NULL,
    experiment_id UUID REFERENCES experiments(id),
    event_type TEXT NOT NULL,
    payload JSONB NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_experiments_status ON experiments(status);
CREATE INDEX idx_decisions_experiment_created ON decisions(experiment_id, created_at DESC);
CREATE INDEX idx_audit_experiment_created ON audit_events(experiment_id, created_at DESC);
