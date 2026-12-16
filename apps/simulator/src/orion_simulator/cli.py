import argparse, json, os
from pathlib import Path
from .engine import generate_events

def main():
    parser = argparse.ArgumentParser(description="Generate deterministic ORION RAN-like telemetry")
    parser.add_argument("--cells", type=int, default=3)
    parser.add_argument("--steps", type=int, default=60)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--scenario", default="baseline")
    parser.add_argument("--out", default="telemetry.jsonl")
    parser.add_argument("--kafka", action="store_true", help="Publish to Kafka instead of writing JSONL")
    args = parser.parse_args()
    events = generate_events(args.cells, args.steps, args.seed, args.scenario)
    if args.kafka:
        from kafka import KafkaProducer
        bootstrap = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
        producer = KafkaProducer(bootstrap_servers=bootstrap, value_serializer=lambda v: json.dumps(v).encode())
        for event in events:
            producer.send("orion.telemetry.v1", event)
        producer.flush()
        producer.close()
        print(f"Published {len(events)} events to {bootstrap}")
    else:
        path = Path(args.out)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as stream:
            for event in events:
                stream.write(json.dumps(event) + "\n")
        print(f"Wrote {len(events)} events to {path}")

if __name__ == "__main__":
    main()
