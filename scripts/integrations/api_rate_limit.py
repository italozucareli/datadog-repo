import requests, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

url = "https://api.github.com/users/octocat"
response = requests.get(url)

limite_restante = int(response.headers.get('X-RateLimit-Remaining', 0))

with ApiClient(Configuration()) as api_client:
    api = MetricsApi(api_client)
    series = MetricSeries(
        metric="custom.api.ratelimit_remaining",
        type=MetricIntakeType.GAUGE,
        points=[MetricPoint(timestamp=int(time.time()), value=limite_restante)],
        tags=["api:github"]
    )
    api.submit_metrics(body=MetricPayload(series=[series]))