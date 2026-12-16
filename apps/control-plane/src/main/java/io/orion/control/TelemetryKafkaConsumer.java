package io.orion.control;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Component;

@Component
public class TelemetryKafkaConsumer {
    private final ObjectMapper mapper;
    private final TelemetryRepository repository;
    public TelemetryKafkaConsumer(ObjectMapper mapper, TelemetryRepository repository) {
        this.mapper = mapper; this.repository = repository;
    }
    @KafkaListener(topics = "orion.telemetry.v1", groupId = "orion-control-plane")
    public void consume(String payload) throws Exception {
        TelemetryEvent event = mapper.readValue(payload, TelemetryEvent.class);
        if (event.getEventId() != null && !repository.existsById(event.getEventId())) repository.save(event);
    }
}
