package io.orion.control;

import jakarta.persistence.*;
import jakarta.validation.constraints.*;
import java.time.Instant;

@Entity
@Table(name = "telemetry_event")
public class TelemetryEvent {
    @Id @Column(name="event_id", length=160)
    private String eventId;
    @NotBlank @Column(name="scenario_id", nullable=false) private String scenarioId;
    @NotBlank @Column(name="cell_id", nullable=false) private String cellId;
    @Column(name="event_timestamp", nullable=false) private Instant timestamp;
    @DecimalMin("0.0") @Column(name="throughput_mbps", nullable=false) private double throughputMbps;
    @DecimalMin("0.0") @Column(name="latency_ms", nullable=false) private double latencyMs;
    @DecimalMin("0.0") @DecimalMax("100.0") @Column(name="packet_loss_pct", nullable=false) private double packetLossPct;
    @DecimalMin("0.0") @DecimalMax("100.0") @Column(name="utilization_pct", nullable=false) private double utilizationPct;
    @Min(0) @Column(name="active_ues", nullable=false) private int activeUes;

    protected TelemetryEvent() {}
    public String getEventId(){return eventId;} public void setEventId(String v){eventId=v;}
    public String getScenarioId(){return scenarioId;} public void setScenarioId(String v){scenarioId=v;}
    public String getCellId(){return cellId;} public void setCellId(String v){cellId=v;}
    public Instant getTimestamp(){return timestamp;} public void setTimestamp(Instant v){timestamp=v;}
    public double getThroughputMbps(){return throughputMbps;} public void setThroughputMbps(double v){throughputMbps=v;}
    public double getLatencyMs(){return latencyMs;} public void setLatencyMs(double v){latencyMs=v;}
    public double getPacketLossPct(){return packetLossPct;} public void setPacketLossPct(double v){packetLossPct=v;}
    public double getUtilizationPct(){return utilizationPct;} public void setUtilizationPct(double v){utilizationPct=v;}
    public int getActiveUes(){return activeUes;} public void setActiveUes(int v){activeUes=v;}
}
