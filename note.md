# monitoring
All monitoring test are running in docker
## Prometheus & Grafana
### prometheus 

1. when integrating fastapi with prometheus, it will expose a new endpoint /metrics
2. prometheus server will scrape this endpoint
3. the scraped data will be stored in Time Series Database

initialize an instrumentator in the fast api app
```py
instrumentator = Instrumentator()
instrumentator.instrument(app).expose(app)
```


self-defined metrics
```py
model_prediction_value = Histogram(
    'model_prediction_value',
    'Histogram of model prediction values',
    buckets=(10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 100)
)

prediction_counter = Counter(
    'model_predictions_total',
    'Total number of predictions made'
)
```

usage
```py
#every prediction
prediction_counter.inc()  # counter+=1
model_prediction_value.observe(predicted_value)  # record the prediction value
```
config
```yml
scrape_configs:
  - job_name: 'fastapi'
    static_configs:
      - targets: ['fastapi-app:8000', 'fastapi-test:8000']
    metrics_path: '/metrics'
```
### grafana
Add Prometheus as a data source (URL like http://prometheus:9090).

Use PromQL in dashboards, e.g. rate(model_predictions_total[5m]) to see prediction QPS.

Save dashboards and set alerts on key metrics (latency, error rate).
## OpenTelemetry instrumentation
```py
FastAPIInstrumentor.instrument_app(app)
```
This will create a span for each request, and a span will include;
- requesr start/end time
- path parameters
= status code

Traces are usually exported through an OTLP exporter
```py
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter

provider = TracerProvider()
processor = BatchSpanProcessor(OTLPSpanExporter(endpoint="http://jaeger:4318/v1/traces"))
provider.add_span_processor(processor)
```
OpenTelemetry will then send spans in batch to Jaeger.
## Jaeger
Open-source tool for distributed trace visualization and analysis

- Check duration of each span in a request flow.
- Service dependencies: Visualize how services interact.
- Span details: Inspect metadata like request headers, errors in spans.
- Access: Jaeger UI runs on default port 16686 (e.g., http://localhost:16686), where you can search traces by service name, time range, or trace ID.


