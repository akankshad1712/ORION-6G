package io.orion.control;

import jakarta.validation.Valid;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.*;

@RestController
@RequestMapping("/api/v1")
@CrossOrigin(origins = "*")
public class TelemetryController {
    private final TelemetryRepository repository;
    public TelemetryController(TelemetryRepository repository) { this.repository = repository; }

    @PostMapping("/telemetry")
    public ResponseEntity<Map<String,Object>> ingest(@Valid @RequestBody TelemetryEvent event) {
        if (event.getEventId() == null || event.getEventId().isBlank() ||
            event.getTimestamp() == null || event.getCellId() == null || event.getScenarioId() == null) {
            return ResponseEntity.badRequest().body(Map.of("status","REJECTED","reason","missing required fields"));
        }
        boolean exists = repository.existsById(event.getEventId());
        if (!exists) repository.save(event);
        return ResponseEntity.ok(Map.of("status", exists ? "DUPLICATE_IGNORED" : "ACCEPTED", "eventId", event.getEventId()));
    }

    @GetMapping("/telemetry")
    public List<TelemetryEvent> recent() { return repository.findTop200ByOrderByTimestampDesc(); }

    @GetMapping("/metrics")
    public Map<String,Object> metrics() {
        List<TelemetryEvent> rows = repository.findTop200ByOrderByTimestampDesc();
        if (rows.isEmpty()) return Map.of("samples",0,"cells",0,"avgUtilizationPct",0,"avgLatencyMs",0,"avgThroughputMbps",0);
        double util = rows.stream().mapToDouble(TelemetryEvent::getUtilizationPct).average().orElse(0);
        double latency = rows.stream().mapToDouble(TelemetryEvent::getLatencyMs).average().orElse(0);
        double throughput = rows.stream().mapToDouble(TelemetryEvent::getThroughputMbps).average().orElse(0);
        long cells = rows.stream().map(TelemetryEvent::getCellId).distinct().count();
        return Map.of("samples",rows.size(),"cells",cells,"avgUtilizationPct",round(util),"avgLatencyMs",round(latency),"avgThroughputMbps",round(throughput));
    }
    @GetMapping("/experiments")
    public List<Map<String,Object>> experiments() {
        return repository.findTop200ByOrderByTimestampDesc().stream()
          .map(e -> Map.<String,Object>of("scenarioId",e.getScenarioId(),"cellId",e.getCellId(),"timestamp",e.getTimestamp()))
          .toList();
    }
    private double round(double v) { return Math.round(v * 100.0) / 100.0; }
}
