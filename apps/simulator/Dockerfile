FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml .
COPY src src
RUN pip install --no-cache-dir .
CMD ["python", "-m", "orion_simulator.cli", "--cells", "3", "--steps", "30", "--scenario", "baseline", "--kafka"]
