import redis, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

r = redis.Redis(host='10.0.0.8', port=6379, db=0)
fila_tamanho = r.llen("fila_emails_pendentes")

with ApiClient(Configuration()) as api_client:
    api = MetricsApi(api_client)
    series = MetricSeries(
        metric="custom.redis.queue_length",
        type=MetricIntakeType.GAUGE,
        points=[MetricPoint(timestamp=int(time.time()), value=fila_tamanho)],
        tags=["queue:emails"]
    )
    api.submit_metrics(body=MetricPayload(series=[series]))