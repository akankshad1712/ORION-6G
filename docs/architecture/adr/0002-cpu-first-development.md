# ADR-0002: CPU-first local development

- Status: Accepted
- Decision: The initial vertical slice must run without CUDA or a discrete GPU.
- Rationale: The developer environment has 8 GB RAM and Intel integrated graphics.
- Consequences: Keep datasets small, use deterministic synthetic scenarios, avoid running the full service fleet simultaneously, and treat GPU simulation as optional cloud work.
