import requests, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

url = "https://seusite.com.br"
palavra_chave = "Bem-vindo à plataforma"

try:
    html = requests.get(url, timeout=5).text
    status = 1 if palavra_chave in html else 0
except:
    status = 0

with ApiClient(Configuration()) as api_client:
    api = MetricsApi(api_client)
    series = MetricSeries(
        metric="custom.web.content_present",
        type=MetricIntakeType.GAUGE,
        points=[MetricPoint(timestamp=int(time.time()), value=status)],
        tags=[f"url:{url}"]
    )
    api.submit_metrics(body=MetricPayload(series=[series]))