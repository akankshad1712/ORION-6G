package io.orion.control;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
public interface TelemetryRepository extends JpaRepository<TelemetryEvent, String> {
    List<TelemetryEvent> findTop200ByOrderByTimestampDesc();
}
